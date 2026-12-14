import unittest,tempfile,sys
from pathlib import Path
from unittest.mock import MagicMock,patch
from types import SimpleNamespace
from windows_encoder_evidence import progress_directory,WindowsEncoderEvidence
class OwnedWindowsPaths(unittest.TestCase):
    def test_bounded_closed_segment_window_is_read_only(self):
        value=object.__new__(WindowsEncoderEvidence);value.token='a'*32
        value._process=MagicMock(return_value={'command':'ffmpeg -progress C:/Temp/'+value.token+'/progress.log out.ts'})
        value._powershell=MagicMock(return_value={'packets':[{'size':123}]})
        self.assertEqual(value.packets(segment_count=5),[{'size':123}])
        command=value._powershell.call_args.args[0]
        self.assertIn('$files[(-5-1)..-2]',command)
        self.assertIn('ReparsePoint',command)
        for forbidden in ('Stop-Process','Set-Content','Remove-Item','Invoke-Expression'):self.assertNotIn(forbidden,command)
        for count in (0,6,-1,True,'5'):
            with self.assertRaises(ValueError):value.packets(segment_count=count)
    def test_native_listener_absence_is_fixed_port_and_read_only(self):
        value=object.__new__(WindowsEncoderEvidence);value.client=object();value._powershell=MagicMock(return_value={'listeners':[]})
        self.assertEqual(value.provider_listener185(),{'listeners':[]})
        command=value._powershell.call_args.args[0]
        self.assertIn('Get-NetTCPConnection -State Listen',command)
        self.assertIn('$_.LocalPort -eq 31910',command)
        for forbidden in ('Stop-Process','Set-','Remove-','Invoke-'):self.assertNotIn(forbidden,command)
        del value.client
        with self.assertRaises(ValueError):value.provider_listener185()

    def test_native_host_observer_is_read_only_and_closed_to_other_enrollment(self):
        value=object.__new__(WindowsEncoderEvidence);value.client=object();value._powershell=MagicMock(return_value={'status':{},'children':[]})
        self.assertEqual(value.runtime_status185(),{'status':{},'children':[]})
        command=value._powershell.call_args.args[0]
        self.assertIn('--mim-status',command);self.assertIn('ParentProcessId',command)
        self.assertNotIn('Set-Content',command);self.assertNotIn('Stop-Process',command)
        del value.client
        with self.assertRaises(ValueError):value.runtime_status185()
    def test_quoted_native_owner(self):
        token='a'*32
        self.assertEqual(progress_directory('ffmpeg -progress "C:\\Windows\\Temp\\sagetv-webplayer-hls\\'+token+'\\progress.log" -f segment out.ts',token),'C:\\Windows\\Temp\\sagetv-webplayer-hls\\'+token)
    def test_unquoted_native_owner(self):
        token='b'*32
        self.assertEqual(progress_directory('ffmpeg -progress C:/Temp/'+token+'/progress.log out.ts',token),'C:\\Temp\\'+token)
    def test_unrelated_or_ambiguous_refused(self):
        for command in ('ffmpeg out.ts','ffmpeg -progress relative/progress.log','ffmpeg -progress C:/Temp/'+('b'*32)+'/progress.log','ffmpeg -progress C:/Temp/../'+('a'*32)+'/progress.log'):
            with self.assertRaises(ValueError):progress_directory(command,'a'*32)
    def test_invalid_token_refused(self):
        with self.assertRaises(ValueError):progress_directory('ffmpeg -progress C:/Temp/x/progress.log','../x')
    def test_native185_uses_explicit_enrollment_and_reject_trust(self):
        with tempfile.TemporaryDirectory() as directory:
            parent=Path(directory);root=parent/'projects/web';root.mkdir(parents=True)
            (parent/'projects/opensagetv-vibe-android-client').mkdir()
            config=parent/'workspace/opensagetv-vibe-android-client/persistent/config';config.mkdir(parents=True)
            path=config/'firetv.toml'
            initial='[servers.windows_fixed]\naddress="192.168.10.185"\nstock=true\nwindows_ssh_username="fixture-user"\nwindows_ssh_password="fixture-secret"\n'
            path.write_text(initial)
            client=MagicMock();reject=object()
            fake=SimpleNamespace(SSHClient=lambda:client,RejectPolicy=lambda:reject)
            with patch.dict(sys.modules,paramiko=fake):
                with WindowsEncoderEvidence(root,'a'*32,'windows_fixed') as evidence:
                    self.assertIs(evidence.connection,client.get_transport())
                client.load_system_host_keys.assert_called_once()
                client.set_missing_host_key_policy.assert_called_once_with(reject)
                client.connect.assert_called_once_with('192.168.10.185',port=22,username='fixture-user',password='fixture-secret',look_for_keys=False,allow_agent=False,timeout=12)
                client.close.assert_called_once()
                for changed in (initial.replace('185','175'),initial.replace('stock=true','stock=false'),initial+'server_platform="linux-wsl2"\n'):
                    path.write_text(changed)
                    with self.assertRaises(ValueError):WindowsEncoderEvidence(root,'a'*32,'windows_fixed')
                self.assertEqual(client.connect.call_count,1)
                with self.assertRaises(ValueError):WindowsEncoderEvidence(root,'a'*32,'production')
    def test_native185_auth_failure_closes_only_its_connection(self):
        with tempfile.TemporaryDirectory() as directory:
            parent=Path(directory);root=parent/'projects/web';root.mkdir(parents=True)
            (parent/'projects/opensagetv-vibe-android-client').mkdir()
            config=parent/'workspace/opensagetv-vibe-android-client/persistent/config';config.mkdir(parents=True)
            (config/'firetv.toml').write_text('[servers.windows_fixed]\naddress="192.168.10.185"\nstock=true\nwindows_ssh_username="x"\nwindows_ssh_password="y"\n')
            client=MagicMock();client.connect.side_effect=RuntimeError('fixture refusal')
            fake=SimpleNamespace(SSHClient=lambda:client,RejectPolicy=object)
            with patch.dict(sys.modules,paramiko=fake):
                with self.assertRaisesRegex(RuntimeError,'fixture refusal'):WindowsEncoderEvidence(root,'a'*32,'windows_fixed')
                client.close.assert_called_once()
if __name__=='__main__':unittest.main()
