"""Portable policy/protocol tests; Docker/Caddy calls are mocked, never real."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import MagicMock, patch

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('mcp_server', ROOT / 'server.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
DIGEST = 'ghcr.io/example/demo@sha256:' + 'a' * 64


class ServerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.state = Path(self.temp.name)
        (self.state / 'apps').mkdir()
        self.patch = patch.object(m, 'STATE', self.state)
        self.patch.start()
        self.policy = json.loads((ROOT / 'policy.example.json').read_text())
        self.b = m.Broker(self.policy, 'mcp-codex')
        self.create = {'app': 'codex-demo', 'frontend': DIGEST, 'backend': DIGEST,
                       'frontend_port': 8080, 'backend_port': 8080}

    def tearDown(self):
        self.patch.stop()
        self.temp.cleanup()

    def seed(self):
        with patch.object(self.b, 'docker', return_value=''), patch.object(self.b, 'wait_health'), patch.object(self.b, 'health', return_value={'frontend': True, 'backend': True}):
            self.b.invoke('app_create', self.create)
        return self.b.load('codex-demo')

    def test_protocol_negotiation_and_listing(self):
        reply, ready = m.dispatch(self.b, {'jsonrpc': '2.0', 'id': 1, 'method': 'initialize', 'params': {'protocolVersion': '2025-11-25'}}, False)
        self.assertTrue(ready)
        self.assertEqual(reply['result']['protocolVersion'], '2025-11-25')
        listing, _ = m.dispatch(self.b, {'jsonrpc': '2.0', 'id': 2, 'method': 'tools/list'}, ready)
        self.assertEqual(len(listing['result']['tools']), 10)
        early, _ = m.dispatch(self.b, {'jsonrpc': '2.0', 'id': 3, 'method': 'tools/list'}, False)
        self.assertEqual(early['error']['code'], -32600)
        reply, _ = m.dispatch(self.b, {'jsonrpc': '2.0', 'method': 'notifications/initialized'}, ready)
        self.assertIsNone(reply)

    def test_tool_errors_are_mcp_results(self):
        with patch.object(self.b, 'call', side_effect=m.Rejected('Blocked')):
            reply, _ = m.dispatch(self.b, {'jsonrpc': '2.0', 'id': 4, 'method': 'tools/call', 'params': {'name': 'app_create'}}, True)
        self.assertTrue(reply['result']['isError'])
        self.assertEqual(reply['result']['content'][0]['text'], 'Blocked')

    def test_permissions_and_injection(self):
        for name in ('../escape', 'claude-demo', 'mealapi', 'codex-demo;id', 'codex-../x'):
            with self.subTest(name=name), self.assertRaises(m.Rejected):
                self.b.app_path(name)
        for value in ('alpine:latest', DIGEST + ';id', 'ghcr.io/attacker/demo@sha256:' + 'a'*64):
            with self.subTest(image=value), self.assertRaises(m.Rejected):
                self.b.image(value)
        with self.assertRaises(m.Rejected):
            self.b.invoke('app_create', dict(self.create, privileged=True))
        self.b.grants['tools'] = ['app_list']
        with self.assertRaises(m.Rejected):
            self.b.invoke('app_create', self.create)
        with self.assertRaises(m.Rejected):
            m.Broker(self.policy, 'mealapi-deploy')

    def test_create_template_and_identity_isolation(self):
        path, data = self.seed()
        compose = json.loads((path / 'compose.json').read_text())
        self.assertTrue(compose['networks']['app']['internal'])
        for service in compose['services'].values():
            self.assertTrue(service['ports'][0].startswith('127.0.0.1:'))
            self.assertEqual(service['cap_drop'], ['ALL'])
            self.assertNotIn('volumes', service)
            self.assertEqual(service['user'], '10001:10001')
        self.assertFalse((path / 'needs-recovery.json').exists())
        self.assertEqual(self.b.invoke('app_list', {})['apps'], ['codex-demo'])
        other = m.Broker(self.policy, 'mcp-claude')
        self.assertEqual(other.invoke('app_list', {})['apps'], [])
        with self.assertRaises(m.Rejected):
            other.load('codex-demo')
        with self.assertRaises(m.Rejected):
            self.b.invoke('app_create', self.create)

    def test_port_and_quota_bounds(self):
        for port in (True, 80, 65536, '8080'):
            with self.subTest(port=port), self.assertRaises(m.Rejected):
                self.b.invoke('app_create', dict(self.create, backend_port=port))
        self.seed()
        self.b.grants['max_apps'] = 1
        with self.assertRaises(m.Rejected):
            self.b.invoke('app_create', dict(self.create, app='codex-second'))

    def test_failed_new_app_reserves_port_and_blocks_mutation(self):
        with patch.object(self.b, 'docker', side_effect=[m.Rejected('pull failed'), '']), self.assertRaises(m.Rejected):
            self.b.invoke('app_create', self.create)
        path, _ = self.b.load('codex-demo')
        self.assertTrue((path / 'needs-recovery.json').is_file())
        with self.assertRaises(m.Rejected):
            self.b.invoke('app_restart', {'app': 'codex-demo'})

    def test_failed_deploy_rolls_back_images_and_checks_health(self):
        path, old = self.seed()
        new = dict(old, frontend=DIGEST.replace('a'*64, 'b'*64))
        with patch.object(self.b, 'docker', return_value=''), patch.object(self.b, 'wait_health', side_effect=[m.Rejected('unhealthy'), None]) as health:
            with self.assertRaisesRegex(m.Rejected, 'previous images restored'):
                self.b.deploy(path, new, old)
            self.assertEqual(health.call_count, 2)
        self.assertEqual(json.loads((path / 'app.json').read_text()), old)
        self.assertEqual(json.loads((path / 'compose.json').read_text())['services']['frontend']['image'], old['frontend'])
        self.assertFalse((path / 'needs-recovery.json').exists())

    def test_failed_rollback_requires_administrator(self):
        path, old = self.seed()
        with patch.object(self.b, 'docker', return_value=''), patch.object(self.b, 'wait_health', side_effect=m.Rejected('unhealthy')):
            with self.assertRaisesRegex(m.Rejected, 'rollback failed'):
                self.b.deploy(path, old, old)
        self.assertTrue((path / 'needs-recovery.json').exists())

    def test_dns_and_publication_fail_closed(self):
        plan = self.b.invoke('publication_plan', {'hostname': 'demo.example.org'})
        self.assertFalse(plan['dns_changed'])
        self.assertFalse(plan['hostname_approved'])
        for hostname in ('localhost', '*.example.org', 'x.example.org\n{', 'https://x.example.org'):
            with self.assertRaises(m.Rejected):
                self.b.hostname(hostname)
        self.b.grants['hostnames'] = ['demo.example.org']
        with self.assertRaisesRegex(m.Rejected, 'disabled'):
            self.b.invoke('route_set', {'hostname': 'demo.example.org', 'app': 'codex-demo', 'target': 'frontend'})

    def test_redirect_and_external_mealapi_do_not_deploy(self):
        self.seed()
        self.policy['publication_enabled'] = True
        self.b.grants['hostnames'] = ['demo.example.org']
        self.b.grants['redirect_hostnames'] = ['www.example.org']
        args = {'hostname': 'demo.example.org', 'app': 'codex-demo', 'target': 'redirect', 'redirect_hostname': 'evil.example.org'}
        with self.assertRaises(m.Rejected):
            self.b.invoke('route_set', args)
        with patch.object(self.b, 'save_routes') as save:
            result = self.b.invoke('route_set', dict(args, redirect_hostname='www.example.org'))
            self.assertFalse(result['external_https_verified'])
            self.assertIn('redir https://www.example.org{uri} 302', self.b.routes(save.call_args.args[0]))
        self.policy['external_apps'] = {'mealapi': {'backend_loopback_port': 18080}}
        self.b.grants['external_apps'] = ['mealapi']
        opener = MagicMock()
        opener.open.return_value.__enter__.return_value.status = 200
        with patch.object(self.b, 'save_routes') as save, patch.object(self.b, 'docker', side_effect=AssertionError('Must not deploy')), patch.object(m.urllib.request, 'build_opener', return_value=opener):
            self.b.invoke('route_set', {'hostname': 'demo.example.org', 'app': 'mealapi', 'target': 'backend'})
            self.assertIn('reverse_proxy 127.0.0.1:18080', self.b.routes(save.call_args.args[0]))
        with self.assertRaises(m.Rejected):
            self.b.invoke('app_deploy', {'app': 'mealapi', 'frontend': DIGEST, 'backend': DIGEST})

    def test_audit_contains_no_raw_arguments(self):
        audit = self.state / 'audit.jsonl'
        with patch.object(m, 'AUDIT', audit):
            self.b.audit('app_create', {'secret': 'DO-NOT-LOG'}, 'failed', 'test')
        self.assertNotIn('DO-NOT-LOG', audit.read_text())
        self.assertEqual(json.loads(audit.read_text())['actor'], 'mcp-codex')

    def test_proxy_validation_failure_restores_file(self):
        target = self.state / 'include.caddy'
        target.write_text('# previous\n')
        with patch.object(m, 'CADDY_INCLUDE', target), patch.object(m, 'run', side_effect=[m.Rejected('invalid'), '']):
            with self.assertRaisesRegex(m.Rejected, 'previous file restored'):
                self.b.save_routes({})
        self.assertEqual(target.read_text(), '# previous\n')
        self.assertFalse((self.state / 'proxy-needs-recovery.json').exists())

    def test_proxy_requires_import_and_saves_verified_state(self):
        target = self.state / 'include.caddy'
        target.write_text('# previous\n')
        routes = {'demo.example.org': {'owner': 'mcp-codex', 'app': 'codex-demo',
                                     'target': 'redirect', 'redirect_hostname': 'www.example.org'}}
        with patch.object(m, 'CADDY_INCLUDE', target), patch.object(m, 'run', side_effect=['', '{}', '']):
            with self.assertRaisesRegex(m.Rejected, 'previous file restored'):
                self.b.save_routes(routes)
        adapted = json.dumps({'match': [{'host': ['demo.example.org']}]})
        with patch.object(m, 'CADDY_INCLUDE', target), patch.object(m, 'run', side_effect=['', adapted, '']):
            self.b.save_routes(routes)
        self.assertEqual(json.loads((self.state / 'routes.json').read_text()), routes)
        self.assertFalse((self.state / 'proxy-needs-recovery.json').exists())

    def test_proxy_failed_rollback_retains_recovery_marker(self):
        target = self.state / 'include.caddy'
        target.write_text('# previous\n')
        with patch.object(m, 'CADDY_INCLUDE', target), patch.object(m, 'run', side_effect=m.Rejected('reload failed')):
            with self.assertRaisesRegex(m.Rejected, 'rollback reload failed'):
                self.b.save_routes({})
        self.assertTrue((self.state / 'proxy-needs-recovery.json').exists())


if __name__ == '__main__':
    unittest.main()
