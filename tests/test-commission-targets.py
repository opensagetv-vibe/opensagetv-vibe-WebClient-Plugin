"""Explicit225 qualification must never silently retarget existing232 tools."""
import importlib.util,os,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('commission',ROOT/'scripts/commission-mobile.py')
C=importlib.util.module_from_spec(spec);spec.loader.exec_module(C)
class Targets(unittest.TestCase):
    def test_returned_nvidia_alias_requires_exact_stock_native_or_wsl_profile(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'test.toml'
            for alias,platform in [('windows_nv172','native-windows'),('windows_nv172_wsl','linux-wsl2')]:
                initial='[servers.'+alias+']\naddress="192.168.10.172"\nstock=true\nqualification_profile="nv172"\nserver_platform="'+platform+'"\nunraid_container_name="sagetv226-wsl"\nweb_base_url="http://192.168.10.172:8080"\n'
                p.write_text(initial)
                with patch.dict(os.environ,SAGETV_TEST_CONFIG=str(p)):
                    self.assertEqual(C.configuration(alias)['qualification_profile'],'nv172')
                    for changed in (initial.replace('stock=true','stock=false'),initial.replace('nv172"','other"'),initial.replace('192.168.10.172','192.168.10.232'),initial.replace(platform,'other')):
                        p.write_text(changed)
                        with self.assertRaises(RuntimeError):C.configuration(alias)
    def test_native_intel185_is_explicit_stock_and_separate_from_wsl(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'test.toml'
            initial='[servers.vibe]\naddress="192.168.10.232"\nweb_base_url="http://192.168.10.232:8080"\nweb_username="fixture-user"\nweb_password="fixture-secret"\n[servers.windows_fixed]\naddress="192.168.10.185"\nstock=true\nweb_base_url=""\n'
            p.write_text(initial)
            with patch.dict(os.environ,SAGETV_TEST_CONFIG=str(p)):
                value=C.configuration('windows_fixed')
                self.assertEqual(value['server_platform'],'native-windows')
                self.assertEqual(value['web_base_url'],'http://192.168.10.185:8080')
                self.assertEqual(value['web_username'],'fixture-user')
                self.assertEqual(value['web_password'],'fixture-secret')
                self.assertEqual(p.read_text(),initial)
                self.assertEqual(C.configuration()['address'],'192.168.10.232')
                for changed in (initial.replace('stock=true','stock=false'),
                                initial+'server_platform="linux-wsl2"\n',
                                initial.replace('192.168.10.185','192.168.10.175'),
                                initial.replace('web_base_url=""','web_base_url="http://192.168.10.226:8080"')):
                    p.write_text(changed)
                    with self.assertRaises(RuntimeError):C.configuration('windows_fixed')
    def test_explicit_targets_and_default(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'test.toml'
            p.write_text('[servers.vibe]\naddress="192.168.10.232"\nweb_base_url="http://192.168.10.232:8080"\n[servers.ubuntu_gpu]\naddress="192.168.10.225"\nweb_base_url="http://192.168.10.225:8080"\n')
            with patch.dict(os.environ,SAGETV_TEST_CONFIG=str(p)):
                self.assertEqual(C.configuration()['address'],'192.168.10.232')
                self.assertEqual(C.configuration('ubuntu_gpu')['address'],'192.168.10.225')
                p.write_text(p.read_text()+'[servers.windows_rtx]\naddress="192.168.10.226"\nweb_base_url="http://192.168.10.226:8080"\n')
                self.assertEqual(C.configuration('windows_rtx')['address'],'192.168.10.226')
                p.write_text(p.read_text()+'[servers.windows_wsl]\naddress="192.168.10.226"\nweb_base_url="http://192.168.10.226:8080"\nserver_platform="linux-wsl2"\nunraid_container_name="sagetv226-wsl"\n')
                self.assertEqual(C.configuration('windows_wsl')['server_platform'],'linux-wsl2')
                p.write_text(p.read_text().replace('linux-wsl2','windows'))
                with self.assertRaises(RuntimeError):C.configuration('windows_wsl')
                p.write_text(p.read_text().replace('192.168.10.226','192.168.10.185'))
                with self.assertRaises(RuntimeError):C.configuration('windows_rtx')
                with self.assertRaises(RuntimeError):C.configuration('production')
                p.write_text(p.read_text().replace('192.168.10.225','192.168.10.175'))
                with self.assertRaises(RuntimeError):C.configuration('ubuntu_gpu')
if __name__=='__main__':unittest.main()
