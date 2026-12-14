"""Read-only source assignments + actual HDHR tuner state before VPN live tests.

No property/tuner/container writes, restart, recording cancellation or tune.
"""
import importlib.util,json,re,shlex,time
from pathlib import Path
from urllib.request import urlopen
ROOT=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('commission',ROOT/'scripts/commission-mobile.py')
C=importlib.util.module_from_spec(s);s.loader.exec_module(C);cfg=C.configuration()
report=dict(passed=False,readOnly=True,servers={})
with C.ssh(cfg) as client:
    for label,name in (('stock175','sagetvopen-sagetv-server-java11'),('stock232',cfg['unraid_container_name'])):
        data=json.loads(C.remote(client,'docker inspect '+shlex.quote(name)))[0]
        roots=[m['Source'] for m in data['Mounts'] if m['Destination']=='/opt/sagetv']
        if len(roots)!=1:raise RuntimeError('Unknown source-property mount; do not tune')
        with client.open_sftp() as files:
            with files.open(roots[0]+'/server/Sage.properties','rb') as stream:
                lines=stream.read().decode('utf-8',errors='replace').splitlines()
        encoders={}
        for line in lines:
            match=re.fullmatch(r'mmc/encoders/(-?\d+)/(.*)=(.*)',line)
            if not match:continue
            key,field,value=match.groups();row=encoders.setdefault(key,dict(providers=[]))
            if field in ('capture_device_name','video_capture_device_name'):row['name']=value
            elif field.endswith('/provider_id') or field=='provider_id':row['providers'].append(value)
        active=[v for v in encoders.values() if any(p not in ('0','') for p in v['providers'])]
        report['servers'][label]=active
with urlopen('http://192.168.10.48/status.json',timeout=8) as response:
    tuners=json.load(response)
report['tuners']=[{k:r.get(k) for k in ('Resource','VctNumber','TargetIP','NetworkRate')} for r in tuners]
stock=report['servers']['stock175'];test=report['servers']['stock232']
free=[t for t in tuners if t.get('Resource')=='tuner3' and not t.get('VctNumber') and not t.get('TargetIP')]
report['passed']=bool(stock and len(test)==1 and '10703705-3' in test[0].get('name','') and
    all('10703705-3' not in r.get('name','') for r in stock) and len(free)==1)
folder=(ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-121');folder.mkdir(parents=True,exist_ok=True)
path=folder/(time.strftime('%Y%m%dT%H%M%SZ',time.gmtime())+'-vpn-tuner-guard.json')
with path.open('x',encoding='utf-8') as stream:json.dump(report,stream,indent=2)
print(json.dumps(dict(passed=report['passed'],sources=report['servers'],report=str(path))))
raise SystemExit(0 if report['passed'] else 1)
