"""Regression checks for the publication guard, using synthetic fixtures only."""
import unittest
from check import sensitive


class PublicationGuardTests(unittest.TestCase):
    def test_documentation_addresses_and_digest_fixtures_are_allowed(self):
        for value in ('192.0.2.10', '198.51.100.20', '203.0.113.30',
                      '127.0.0.1', '0.0.0.0', 'ghcr.io/example/app@sha256:' + 'a' * 64):
            with self.subTest(value=value):
                self.assertEqual(sensitive(value), [])

    def test_non_documentation_address_is_rejected(self):
        value = '.'.join(('10', '20', '30', '40'))
        self.assertIn('non-documentation IPv4', sensitive(value))

    def test_key_material_and_credential_url_are_rejected(self):
        fixtures = (
            ('-----BEGIN ' + 'OPENSSH PRIVATE KEY-----', 'private key'),
            ('ghp_' + 'X' * 36, 'GitHub credential'),
            ('ssh-ed25519 ' + 'A' * 44, 'SSH identity'),
            ('https://' + 'user:example-secret@' + 'example.org', 'credential URL'),
        )
        for value, expected in fixtures:
            with self.subTest(expected=expected):
                self.assertIn(expected, sensitive(value))

    def test_personal_paths_are_rejected_without_rejecting_config_words(self):
        self.assertIn('personal Windows path', sensitive('C:' + '/Users/' + 'example/private'))
        self.assertIn('personal Linux path', sensitive('/home/' + 'personal/private'))
        self.assertEqual(sensitive('password token credentials.json /etc/homelab-mcp/policy.json'), [])


if __name__ == '__main__':
    unittest.main()
