"""Public descriptor generation preserves exact release identity and package hash."""
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('public_package', ROOT / 'scripts/package-public-plugin.py')
P = importlib.util.module_from_spec(spec)
spec.loader.exec_module(P)

class PublicPackageTests(unittest.TestCase):
    version = '3.4.1'
    digest = 'a' * 32
    url = 'https://github.com/opensagetv-vibe/opensagetv-vibe-WebClient-Plugin/releases/download/v3.4.1/sagetv-webplayer-3.4.1.zip'
    def descriptor(self, location):
        return '<SageTVPlugin><Version>3.4.1</Version><Package><MD5>' + self.digest + '</MD5><Location>' + location + '</Location></Package></SageTVPlugin>'
    def test_placeholder_becomes_exact_release(self):
        result = P.public_descriptor(self.descriptor('https://local.invalid/sagetv-webplayer-3.4.1.zip'), self.version, self.digest)
        self.assertIn(self.url, result)
    def test_canonical_public_location_is_idempotent(self):
        text = self.descriptor(self.url)
        self.assertEqual(text, P.public_descriptor(text, self.version, self.digest))
    def test_other_destination_version_or_digest_refuses(self):
        for text in (self.descriptor('https://example.com/other.zip'), self.descriptor(self.url).replace('<Version>3.4.1', '<Version>3.4.0'), self.descriptor(self.url).replace(self.digest, 'b' * 32)):
            with self.assertRaises(AssertionError):
                P.public_descriptor(text, self.version, self.digest)

if __name__ == '__main__':
    unittest.main()
