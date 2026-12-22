#!/usr/bin/env python3
"""Render public release manifests without changing local-install manifests."""
from pathlib import Path
import hashlib
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]

def validate_platform_descriptors(linux_text, windows_text):
    linux = ET.fromstring(linux_text)
    windows = ET.fromstring(windows_text)
    assert linux.findtext('Identifier') == 'sagetvwebplayer'
    assert windows.findtext('Identifier') == 'sagetvwebplayerwindows'
    assert linux.findtext('OS') == 'Linux'
    assert windows.findtext('OS') == 'Windows'
    assert linux.findtext('Version') == windows.findtext('Version')
    assert linux.findtext('Package/MD5') == windows.findtext('Package/MD5')
    assert linux.findtext('Package/Location') == windows.findtext('Package/Location')
    linux_deps = [item.text for item in linux.findall('Dependency/Plugin')]
    windows_deps = [item.text for item in windows.findall('Dependency/Plugin')]
    assert 'SageTVFFmpegPluginLinux' in linux_deps
    assert 'SageTVFFmpegPluginWinx64' in windows_deps
    assert 'SageTVFFmpegPluginLinux' not in windows_deps
    assert 'SageTVFFmpegPluginWinx64' not in linux_deps

def public_descriptor(text, version, digest):
    root = ET.fromstring(text)
    assert root.findtext('Version') == version
    assert root.findtext('Package/MD5') == digest
    old = f'https://local.invalid/sagetv-webplayer-{version}.zip'
    url = ('https://github.com/opensagetv-vibe/opensagetv-vibe-WebClient-Plugin/'
           f'releases/download/v{version}/sagetv-webplayer-{version}.zip')
    location = root.findtext('Package/Location')
    assert location in (old, url), 'Unexpected package destination'
    if location == old:
        assert text.count(old) == 1
        text = text.replace(old, url)
    assert ET.fromstring(text).findtext('Package/Location') == url
    return text


def main():
    version = (ROOT / 'VERSION').read_text().strip()
    source = ROOT / '../../workspace/opensagetv-vibe-WebClient-Plugin/output/dist/local-install/SageTVPluginsDev.d'
    package = source / f'sagetv-webplayer-{version}.zip'
    digest = hashlib.md5(package.read_bytes()).hexdigest()
    public = ROOT / '../../workspace/opensagetv-vibe-WebClient-Plugin/output/dist/public-release'
    public.mkdir(parents=True, exist_ok=True)
    descriptors = {}
    for name in ('sagetv-webplayer.xml', 'sagetv-webplayer-windows.xml'):
        text = (source / name).read_text(encoding='utf-8')
        text = public_descriptor(text, version, digest)
        descriptors[name] = text
    validate_platform_descriptors(descriptors['sagetv-webplayer.xml'],
                                  descriptors['sagetv-webplayer-windows.xml'])
    for name, text in descriptors.items():
        (public / name).write_text(text, encoding='utf-8', newline='\n')
    assets = [ROOT / '../../workspace/opensagetv-vibe-WebClient-Plugin/output/dist/SageTVWebPlayer.war', package,
              public / 'sagetv-webplayer.xml', public / 'sagetv-webplayer-windows.xml']
    (public / 'SHA256SUMS').write_text(''.join(
        hashlib.sha256(path.read_bytes()).hexdigest() + '  ' + path.name + '\n'
        for path in assets), encoding='ascii')
    print('PASS public manifests, package MD5 and release SHA256SUMS')


if __name__ == '__main__':
    main()
