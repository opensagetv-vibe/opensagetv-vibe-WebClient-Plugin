"""Read-only MCP rate capability/recording preflight for a configured server alias."""
import argparse
import importlib.util
import json
import sys
import time
import tomllib
from pathlib import Path

sys.dont_write_bytecode=True
from amd185_growing_rate import request

ROOT=Path(__file__).resolve().parents[2]
CONFIG=ROOT.parent/'workspace/opensagetv-vibe-android-client/persistent/config/firetv.toml'

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('alias')
    args=parser.parse_args()
    servers=tomllib.loads(CONFIG.read_text(encoding='utf-8'))['servers']
    assert args.alias in servers
    server=servers[args.alias]
    base=server['core_mcp_base_url'].rstrip('/')
    auth='Bearer '+server['core_mcp_token']
    mcp=lambda action,**kw:request(base,auth,'/v1/control',{'action':action,**kw})
    activity=mcp('server.activity')
    guide_error=''
    try:guide=mcp('guide.current',offset='0',limit='50')
    except __import__('urllib.error',fromlist=['HTTPError']).HTTPError as unavailable:
        guide_error=unavailable.read().decode('utf-8','replace')[:300]
        guide={'viewableChannelCount':-1,'channels':[]}
    now=int(time.time()*1000)
    airings=[{'channel':c['number'],'name':c['name'],'airingId':a['airingId'],'title':a['title'],
        'checkpoint':a['checkpoint'],'remainingMs':a['endMs']-now} for c in guide['channels']
        for a in c['currentAirings'] if a['endMs']-now>600000]
    spec=importlib.util.spec_from_file_location('commission',ROOT/'opensagetv-vibe-WebClient-Plugin/scripts/commission-mobile.py')
    commission=importlib.util.module_from_spec(spec);spec.loader.exec_module(commission)
    commissioned=commission.configuration(args.alias)
    with commission.ssh(commissioned) as host:
        container=commissioned['unraid_container_name']
        assert container and all(c.isalnum() or c in '-_' for c in container)
        _,stdout,stderr=host.exec_command('docker exec -w /opt/sagetv/server '+container+
            ' sha256sum -c .sagetv-gpu-stock/protected.sha256',timeout=20)
        protected=stdout.read().decode('utf-8','replace').splitlines()
        protected_error=stderr.read().decode('utf-8','replace')
        protected_exit=stdout.channel.recv_exit_status()
        expected=commission.remote(host,'docker exec '+container+
            ' grep -E "(Sage.jar|  ffmpeg$)" /opt/sagetv/server/.sagetv-gpu-stock/protected.sha256')
        actual=commission.remote(host,'docker exec -w /opt/sagetv/server '+container+
            ' sha256sum Sage.jar ffmpeg')
        raw=commission.remote(host,'docker exec '+container+
            ' /opt/sagetv/server/plugins/SageTVFFmpegPlugin/runtime/ffmpeg_MIM --mim-capabilities')
    caps=json.loads(raw)
    result={'alias':args.alias,'activity':activity,'protected':{'exit':protected_exit,
        'notOk':[line for line in protected if not line.endswith(': OK')],
        'okCount':sum(line.endswith(': OK') for line in protected),'error':protected_error.strip(),
        'expected':expected.splitlines(),'actual':actual.splitlines()},
        'viewableChannelCount':guide['viewableChannelCount'],'guideError':guide_error,'longAirings':airings[:12],
        'pluginVersion':mcp('plugin.inspect',plugin_id='sagetvffmpegpluginlinux')['installedVersion'],
        'webVersion':mcp('plugin.inspect',plugin_id='sagetvwebplayer')['installedVersion'],
        'selectedBackend':caps.get('selectedBackend'),'platform':caps.get('platform'),
        'rateRevisions':{k:v for k,v in caps.items() if k.startswith('runtimeBitrate')},
        'backends':{k:{'usable':v.get('usable'),'devicePresent':v.get('devicePresent')} for k,v in caps.get('backends',{}).items() if isinstance(v,dict)}}
    print(json.dumps(result))

if __name__=='__main__':main()
