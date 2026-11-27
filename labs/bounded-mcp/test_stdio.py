"""Exercise the real stream loop in a child process, using a temporary fake host.

The test harness alone substitutes POSIX identity/locking on Windows. Production
has no bypass flags or environment variables to change policy or executable paths.
"""
import subprocess
import sys
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parent


class StdioTest(unittest.TestCase):
    def test_process_round_trip(self):
        bootstrap = r'''
import importlib.util, json, os, pathlib, sys, tempfile, types
spec = importlib.util.spec_from_file_location('broker', sys.argv[1])
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
with tempfile.TemporaryDirectory() as directory:
    p = pathlib.Path(directory)
    (p / 'apps').mkdir()
    m.STATE = p
    m.AUDIT = p / 'audit.jsonl'
    m.CONFIG = pathlib.Path(sys.argv[1]).with_name('policy.example.json')
    m.os.geteuid = lambda: 0
    os.environ['SUDO_USER'] = 'mcp-codex'
    if os.name == 'nt':
        sys.modules['fcntl'] = types.SimpleNamespace(LOCK_EX=1, LOCK_NB=2, flock=lambda *args: None)
    m.main()
'''
        result = subprocess.run([sys.executable, str(ROOT / 'probe.py'), '--',
                                 sys.executable, '-c', bootstrap, str(ROOT / 'server.py')],
                                capture_output=True, text=True, timeout=30)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('MCP stdio OK', result.stdout)


if __name__ == '__main__':
    unittest.main()
