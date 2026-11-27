"""In-memory learning model inspired by a real deployment gate; no external I/O.

Not a deployer: this omits process locks, durable writes, Docker, pg_dump,
pg_restore, image pulls and timeouts. A backup flag never proves restorability.
"""
from dataclasses import dataclass, field
import json
import re


class Rejected(ValueError):
    pass


@dataclass
class Deployment:
    latest_run: int = 0
    latest_sha: str = ''
    current_sha: str = ''
    recovery_required: bool = False
    phase: str = 'idle'
    backups: list[str] = field(default_factory=list)

    def require(self, condition, message):
        if not condition:
            raise Rejected(message)

    def begin(self, sha, run):
        self.require(not self.recovery_required, 'Administrator recovery required')
        self.require(self.phase in ('idle', 'healthy', 'failed-before-migration'),
                     'Another attempt is active')
        self.require(isinstance(sha, str) and re.fullmatch(r'[a-f0-9]{40}', sha),
                     'Expected full commit SHA')
        self.require(type(run) is int and 1 <= run <= 999999999, 'Invalid run number')
        self.require(run >= self.latest_run and
                     (run != self.latest_run or sha == self.latest_sha),
                     'Stale or conflicting run')
        # Source records ordering after Compose validation and before image pulls.
        # This model assumes configuration was already validated by the caller.
        self.latest_run, self.latest_sha = run, sha
        self.phase = 'preparing'

    def backup_completed(self, archive_id):
        self.require(self.phase == 'preparing', 'Backup is out of order')
        self.require(isinstance(archive_id, str) and re.fullmatch(r'[a-z0-9-]{1,64}', archive_id),
                     'Invalid synthetic backup identifier')
        self.require(archive_id not in self.backups, 'Backup identifier already used')
        # Synthetic IDs only; source validates a complete dump before retention.
        self.backups = (self.backups + [archive_id])[-3:]
        self.phase = 'backed-up'

    def start_migration(self):
        self.require(self.phase == 'backed-up', 'Complete backup required')
        # The lock precedes migration, so an interruption leaves recovery required.
        self.recovery_required = True
        self.phase = 'migrating'

    def finish(self, migration_ok, health_ok):
        self.require(self.phase == 'migrating', 'No migration is active')
        self.require(type(migration_ok) is bool and type(health_ok) is bool,
                     'Expected explicit check results')
        if not (migration_ok and health_ok):
            self.phase = 'needs-recovery'
            return
        self.current_sha = self.latest_sha
        self.recovery_required = False
        self.phase = 'healthy'

    def fail_before_migration(self):
        self.require(self.phase in ('preparing', 'backed-up'), 'Migration may have started')
        self.phase = 'failed-before-migration'


def demo():
    state = Deployment()
    state.begin('a' * 40, 1)
    state.backup_completed('snapshot-one')
    state.start_migration()
    state.finish(migration_ok=True, health_ok=True)
    print(json.dumps({'phase': state.phase, 'recovery_required': state.recovery_required}))
    state.begin('b' * 40, 2)
    state.backup_completed('snapshot-two')
    state.start_migration()
    state.finish(migration_ok=False, health_ok=False)
    print(json.dumps({'phase': state.phase, 'recovery_required': state.recovery_required}))


if __name__ == '__main__':
    demo()
