"""Read-only current release metadata consistency; no publication or field PASS."""
import hashlib
import json
from pathlib import Path
import sys
import unittest
import xml.etree.ElementTree as ET
import zipfile

EXACT = '--exact-artifacts' in sys.argv
if EXACT:
    sys.argv.remove('--exact-artifacts')

ROOT = Path(__file__).resolve().parents[1]


class BuildInfoTests(unittest.TestCase):
    def setUp(self):
        self.info = json.loads((ROOT / 'BUILD_INFO.json').read_text(encoding='utf-8'))
        self.package = ROOT / '../../workspace/opensagetv-vibe-WebClient-Plugin/output/dist/local-install/SageTVPluginsDev.d'

    def test_version_and_development_boundary(self):
        self.assertEqual(self.info['version'], (ROOT / 'VERSION').read_text().strip())
        self.assertEqual('2026-12-14', self.info['release_date'])
        self.assertIn(self.info['phase'], ('STOCK-SERVER-BETA-QUALIFIED-SCOPES-RELEASED', 'UNRELEASED-SCOPED-HOST-QUALIFIED', 'UNRELEASED-IMPLEMENTATION-IN-PROGRESS'))

    def test_clean_ci_has_verified_real_provider_dependency(self):
        workflow = (ROOT / '.github/workflows/repository-checks.yml').read_text()
        self.assertIn('releases/download/v0.1.42/SageTVFFmpegPlugin-jar-0.1.42.zip', workflow)
        self.assertIn('aaa17e87e58e5b5a546cb8651ed68a30fb64e2db62ed26dc30b58115331473fe', workflow)
        self.assertIn('sha256sum --check --strict', workflow)
        self.assertIn('SAGETV_FFMPEG_PLUGIN_JAR: ${{ runner.temp }}', workflow)
        helper = (ROOT / 'scripts/prepare-process-control-tests.sh').read_text()
        self.assertIn('cd ../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/manual/test-classes', helper)
        self.assertNotIn('cd ../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/manual/classes', helper)

    def test_current_artifact_hashes(self):
        paths = {'war_sha256': ROOT / '../../workspace/opensagetv-vibe-WebClient-Plugin/output/dist/SageTVWebPlayer.war',
                 'local_installer_sha256': self.package / ('sagetv-webplayer-' + self.info['version'] + '.zip'),
                 'plugin_xml_sha256': self.package / 'sagetv-webplayer.xml',
                 'plugin_xml_windows_sha256': self.package / 'sagetv-webplayer-windows.xml'}
        for key, path in paths.items():
            self.assertRegex(self.info[key], r'^[a-f0-9]{64}$')
            if EXACT:
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), self.info[key], key)
        package = paths['local_installer_sha256']
        md5 = hashlib.md5(package.read_bytes()).hexdigest()
        self.assertRegex(self.info['local_installer_md5'], r'^[a-f0-9]{32}$')
        if EXACT:
            self.assertEqual(md5, self.info['local_installer_md5'])
        # The committed hashes identify the commissioned build, not arbitrary
        # compiler output. CI's Java11 must validate its OWN embedded WAR/XML.
        with zipfile.ZipFile(package) as archive:
            self.assertEqual(archive.read('jetty/webapps/SageTVWebPlayer.war'), paths['war_sha256'].read_bytes())
        for name in ('sagetv-webplayer.xml', 'sagetv-webplayer-windows.xml'):
            self.assertEqual(ET.parse(self.package / name).findtext('Package/MD5'), md5)

    def test_epoch_and_manifest_version(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location('field_candidate', ROOT / 'scripts/field_candidate.py')
        field = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(field)
        self.assertEqual('v=' + self.info['version'] + '-' + self.info['asset_versions']['playback'], field.playback_revision(ROOT))
        self.assertEqual(self.info['asset_versions']['playback'], self.info['passive_playback_asset_revision'])
        values = dict(line.split('=', 1) for line in (ROOT / 'release.properties').read_text().splitlines() if '=' in line)
        self.assertEqual(int(values['SOURCE_DATE_EPOCH']), self.info['source_date_epoch'])
        for name in ('sagetv-webplayer.xml', 'sagetv-webplayer-windows.xml'):
            manifest = ET.parse(self.package / name)
            self.assertEqual(manifest.findtext('Version'), self.info['version'])
            provider = 'SageTVFFmpegPluginWinx64' if 'windows' in name else 'SageTVFFmpegPluginLinux'
            dependency = next(d for d in manifest.findall('Dependency') if d.findtext('Plugin') == provider)
            platform = 'WINDOWS' if 'windows' in name else 'LINUX'
            self.assertEqual(dependency.findtext('MinVersion'), values.get('FFMPEG_PLUGIN_'+platform+'_MIN_VERSION', values['FFMPEG_PLUGIN_VERSION']))
            self.assertEqual(dependency.findtext('MinVersion'), '0.1.42')


if __name__ == '__main__':
    unittest.main()
