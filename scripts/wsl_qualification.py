"""Explicit Windows-hosted Linux test transport, not a playback dependency.

Keep Windows SSH enrollment but execute Linux diagnostics in the dedicated WSL
distribution. Never use a native-Windows encoder/process or MCP oracle here.
"""
import importlib.util
from pathlib import Path

def validate_target(cfg):
    amd=cfg.get('qualification_profile')=='amd176'
    nv=cfg.get('qualification_profile')=='nv172'
    allowed=('192.168.10.172',) if nv else ('192.168.10.176','192.168.10.172') if amd else ('192.168.10.226',)
    if cfg.get('address') not in allowed or (cfg.get('server_platform'),cfg.get('unraid_container_name')) != (
            'linux-wsl2','sagetv226-wsl') or (amd or nv) and cfg.get('stock') is not True:
        raise RuntimeError('Exact commissioned WSL identity required')

def connection_configuration(cfg,enrolled):
    validate_target(cfg)
    if enrolled.get('host')!='192.168.10.226' or enrolled.get('stock') is not True:
        raise RuntimeError('Preserve original enrolled Windows SSH identity')
    value=dict(enrolled)
    if cfg.get('qualification_profile') in ('amd176','nv172'):value['host']=cfg['address']
    return value

class WslQualification:
    _vibe_wsl_qualification = True

    def __init__(self, cfg):
        validate_target(cfg)
        owner=Path(__file__).resolve().parents[2]/'sagetvopen-sagetv-server-java11-gpu'
        if not owner.is_dir():owner=Path('/workspace/container')
        path=owner/'scripts/commission-wsl226.py'
        spec=importlib.util.spec_from_file_location('wsl226_commission',path)
        self.helper=importlib.util.module_from_spec(spec);spec.loader.exec_module(self.helper)
        transport=self.helper.windows()
        self.connection=transport.connect(connection_configuration(cfg,transport.configuration()))
        self.connection.set_keepalive(15)

    def remote(self, command):
        script='set -euo pipefail\ntest "${WSL_DISTRO_NAME:-}" = SageTV-GPU\n'+command+'\n'
        code,out,error=self.helper.remote_bash(self.connection,script,timeout=90)
        if code:raise RuntimeError('WSL Linux diagnostic failed: '+error[-1200:])
        return out

    def close(self):self.connection.close()
    def __enter__(self):return self
    def __exit__(self,*args):self.close()
