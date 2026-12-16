"""Explicit Linux test custody must not inherit native Windows or Unraid."""
import importlib.util
from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import Mock

root=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('wsl',root/'scripts/wsl_qualification.py')
wsl=importlib.util.module_from_spec(spec);spec.loader.exec_module(wsl)

class WslContracts(unittest.TestCase):
    def test_returned_host_uses_existing_no_replay_control_pool(self):
        source=(root/'tests/installed-websocket.py').read_text()
        self.assertIn('if nativeWindows or a.amd_linux225 or nv172:',source)
        self.assertIn('controlPool=CommissionControl(cfg);C.request=controlPool.request',source)
        self.assertIn('commissionRequest=C.request',source)
        self.assertIn("loan=commissionRequest(C.configuration('vibe')",source)
    def test_returned_nvidia_keeps_original_ssh_pin_and_explicit_linux_scope(self):
        original=dict(host='192.168.10.226',stock=True,host_key_sha256='enrolled')
        cfg=dict(address='192.168.10.172',stock=True,qualification_profile='nv172',server_platform='linux-wsl2',unraid_container_name='sagetv226-wsl')
        selected=wsl.connection_configuration(cfg,original)
        self.assertEqual(selected['host'],'192.168.10.172');self.assertEqual(selected['host_key_sha256'],'enrolled')
        self.assertEqual(original['host'],'192.168.10.226')
        for key,value in [('address','192.168.10.232'),('stock',False),('qualification_profile',''),('server_platform','native-windows')]:
            with self.assertRaises(RuntimeError):wsl.validate_target(dict(cfg,**{key:value}))
    def test_vaapi_encode_only_requires_explicit_wsl_scope_and_actual_process(self):
        source=(root/'tests/installed-websocket.py').read_text()
        self.assertIn("assert not a.expect_encode_only or a.run_wsl226 and a.hardware_encoder=='vaapi'",source)
        self.assertIn("row['producerTiming']['hardwareDecode'] is (not a.expect_encode_only)",source)
        self.assertIn("'-refs 1' in actualCommand",source)
        self.assertIn("'h264_vaapi' if a.hardware_encoder=='vaapi' else 'h264_nvenc'",source)

    def test_native_browser_comparison_never_retargets_the_linux_server(self):
        source=(root/'tests/installed-websocket.py').read_text()
        guard="assert not a.native_windows_browser or os.name=='nt' and (a.run_stock232 and a.task=='WEB-175' or a.run_wsl226 and a.task==('WEB-164' if a.amd_wsl176 else 'WEB-162') or a.run_windows185 and a.task=='WEB-163' or a.run_windows176 and a.task=='WEB-164')"
        self.assertIn(guard,source)
        self.assertLess(source.index(guard),source.index('C.configuration('))
        self.assertIn("'browserHost':'native Windows' if a.native_windows_browser else 'unified Linux'",source)
        self.assertIn("'C:/Program Files/Google/Chrome/Application/chrome.exe' if a.native_windows_browser else '/usr/local/bin/vibe-chromium'",source)

    def test_target_identity(self):
        good=dict(address='192.168.10.226',server_platform='linux-wsl2',unraid_container_name='sagetv226-wsl')
        wsl.validate_target(good)
        for key,value in [('address','192.168.10.232'),('server_platform','windows'),('unraid_container_name','production')]:
            with self.assertRaises(RuntimeError):wsl.validate_target(dict(good,**{key:value}))

    def test_amd_enrollment_is_explicit_and_preserves_original_fingerprint(self):
        cfg=dict(address='192.168.10.176',stock=True,server_platform='linux-wsl2',unraid_container_name='sagetv226-wsl',qualification_profile='amd176')
        original=dict(host='192.168.10.226',stock=True,sshFingerprint='preserved',username='enrolled')
        value=wsl.connection_configuration(cfg,original)
        self.assertEqual(value,dict(original,host='192.168.10.176'))
        self.assertEqual(original['host'],'192.168.10.226')
        moved=wsl.connection_configuration(dict(cfg,address='192.168.10.172'),original)
        self.assertEqual(moved,dict(original,host='192.168.10.172'))
        with self.assertRaises(RuntimeError):wsl.validate_target(dict(cfg,address='192.168.10.172',qualification_profile=''))
        for key,changed in [('address','192.168.10.185'),('stock',False),('qualification_profile',''),('server_platform','native-windows'),('unraid_container_name','production')]:
            with self.assertRaises(RuntimeError):wsl.connection_configuration(dict(cfg,**{key:changed}),original)
        with self.assertRaises(RuntimeError):wsl.connection_configuration(cfg,dict(original,host='192.168.10.176'))

    def test_linux_dispatch_and_exact_exit(self):
        adapter=object.__new__(wsl.WslQualification)
        adapter.connection=Mock()
        adapter.helper=SimpleNamespace(remote_bash=Mock(return_value=(0,'linux evidence','')))
        self.assertEqual(adapter.remote('docker inspect sagetv226-wsl'),'linux evidence')
        args=adapter.helper.remote_bash.call_args
        self.assertIn('WSL_DISTRO_NAME',args.args[1])
        self.assertEqual(args.kwargs['timeout'],90)
        adapter.helper.remote_bash.return_value=(9,'partial','exact native failure')
        with self.assertRaisesRegex(RuntimeError,'exact native failure'):adapter.remote('false')
        adapter.close();adapter.connection.close.assert_called_once()

if __name__=='__main__':unittest.main()
