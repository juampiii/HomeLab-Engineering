import unittest
from state_machine import Deployment, Rejected


class DeploymentTests(unittest.TestCase):
    def ready(self):
        state = Deployment(current_sha='c' * 40)
        state.begin('a' * 40, 7)
        state.backup_completed('backup-seven')
        return state

    def test_migration_requires_complete_backup(self):
        state = Deployment()
        state.begin('a' * 40, 1)
        with self.assertRaises(Rejected):
            state.start_migration()
        self.assertEqual(state.current_sha, '')

    def test_success_records_version_after_both_checks(self):
        state = self.ready()
        state.start_migration()
        self.assertTrue(state.recovery_required)
        state.finish(True, True)
        self.assertEqual(state.current_sha, 'a' * 40)
        self.assertFalse(state.recovery_required)

    def test_migration_or_health_failure_preserves_previous_and_blocks(self):
        for migration, health in ((False, False), (False, True), (True, False)):
            with self.subTest(migration=migration, health=health):
                state = self.ready()
                state.start_migration()
                state.finish(migration, health)
                self.assertEqual(state.current_sha, 'c' * 40)
                self.assertTrue(state.recovery_required)
                with self.assertRaises(Rejected):
                    state.begin('b' * 40, 8)

    def test_interruption_after_migration_start_stays_locked(self):
        state = self.ready()
        state.start_migration()
        with self.assertRaises(Rejected):
            state.fail_before_migration()
        with self.assertRaises(Rejected):
            state.begin('a' * 40, 7)

    def test_ordering_survives_failure_before_migration(self):
        state = self.ready()
        state.fail_before_migration()
        with self.assertRaises(Rejected):
            state.begin('b' * 40, 6)
        with self.assertRaises(Rejected):
            state.begin('b' * 40, 7)
        state.begin('a' * 40, 7)  # Source permits rerun of the same SHA/run.
        self.assertEqual(state.phase, 'preparing')

    def test_only_three_completed_synthetic_backups_remain(self):
        state = Deployment()
        for run in range(1, 6):
            state.begin('a' * 40, run)
            state.backup_completed(f'backup-{run}')
            state.start_migration()
            state.finish(True, True)
        self.assertEqual(state.backups, ['backup-3', 'backup-4', 'backup-5'])

    def test_rejects_invalid_or_ambiguous_requests(self):
        for sha, run in (('main', 1), ('a' * 40, True), ('a' * 40, 0),
                         ('a' * 40, 1000000000), ('a' * 40 + ';id', 1)):
            with self.subTest(sha=sha, run=run), self.assertRaises(Rejected):
                Deployment().begin(sha, run)
        state = self.ready()
        state.start_migration()
        with self.assertRaises(Rejected):
            state.finish('yes', True)
        self.assertTrue(state.recovery_required)

    def test_rejects_parallel_attempt_and_out_of_order_completion(self):
        state = Deployment()
        with self.assertRaises(Rejected):
            state.finish(True, True)
        state.begin('a' * 40, 1)
        with self.assertRaises(Rejected):
            state.begin('b' * 40, 2)
        self.assertEqual(state.latest_run, 1)


if __name__ == '__main__':
    unittest.main()
