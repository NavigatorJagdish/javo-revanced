"""Publication protection must reject secrets without exposing their values."""
import importlib.util
from pathlib import Path
import unittest

SPEC = importlib.util.spec_from_file_location('source_policy', Path(__file__).resolve().parents[1]/'infrastructure/scripts/public_source_policy.py')
policy = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(policy)

class PublicSourcePolicyTests(unittest.TestCase):
    def test_private_locations_and_configuration(self):
        for name in ['inputs/brief.txt', 'assets/references/original.png', 'private/plan.txt',
                     'apps/core/.env.production', 'apps/core/.npmrc', '.ssh/id_ed25519',
                     'apps/core/credentials.json', 'apps/core/release.p12', '../outside.txt']:
            with self.subTest(name=name):
                self.assertIsNotNone(policy.private_path_reason(name))

    def test_licensed_source_and_public_certificates_remain_available(self):
        for name in ['apps/core/src/main/java/org/microg/tools/Ui.java',
                     'apps/core/src/main/java/example/build/Builder.java',
                     'apps/core/LICENSE', 'apps/core/res/raw/root_ca.pem',
                     'assets/logos/javo.svg', 'docs/BUILDING.md']:
            with self.subTest(name=name):
                self.assertIsNone(policy.private_path_reason(name))

    def test_selected_credentials_are_detected(self):
        samples = [('ghp_' + 'A'*36, 'github-token'),
                   ('github_' + 'pat_' + 'B'*50, 'github-token'),
                   ('AK' + 'IA' + 'C'*16, 'aws-access-key'),
                   ('1/' + '/' + 'D'*45, 'google-refresh-token'),
                   ('-----BEGIN ' + 'OPENSSH PRIVATE KEY-----', 'private-key')]
        for value, category in samples:
            with self.subTest(category=category):
                self.assertIn(category, policy.secret_markers(value.encode()))

    def test_utf16_key_and_public_certificate(self):
        key = '-----BEGIN ' + 'PRIVATE KEY-----'
        self.assertIn('private-key', policy.secret_markers(key.encode('utf-16')))
        self.assertEqual([], policy.secret_markers(b'-----BEGIN CERTIFICATE-----'))

    def test_findings_contain_categories_without_secret_values(self):
        value = 'ghp_' + 'Z'*36
        output = str(policy.secret_markers(value.encode()))
        self.assertNotIn(value, output)
        self.assertIn('github-token', output)

if __name__ == '__main__':
    unittest.main()
