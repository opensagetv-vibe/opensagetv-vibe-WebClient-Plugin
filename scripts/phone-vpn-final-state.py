"""Read-only stock/owned-live/bridge reconciliation after the VPN field run.

No input, Stop, preference write, network change or inspector. The bridge
keeper must already have been explicitly disabled. No decoder/profile proof
is invented when Safari inspection is unavailable over the VPN.
"""
import importlib.util,json,shlex,sys,tomllib
from datetime import datetime,timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];BRIDGE=ROOT.parent/'ESP32-IOS-Bridge'
sys.path.insert(0,str(BRIDGE/'tools/native_inspector'))
from ios_toolbox import Toolbox
from firmware_keep_awake import configure
s=importlib.util.spec_from_file_location('commission',ROOT/'scripts/commission-mobile.py')
C=importlib.util.module_from_spec(s);s.loader.exec_module(C);cfg=C.configuration()
report=dict(utc=datetime.now(timezone.utc).isoformat(),passed=False,readOnly=True,
            phoneInspectionAvailable=False,phoneProfileByteComparison='Unavailable over VPN; no preferences changed',
            decoderReleased='Unverified in browser; stock media/activity and encoders checked separately')
report['activity']=C.activity(cfg)
report['uiContexts']=C.request(cfg,'/v1/control',dict(action='ui.list'),mcp=True).get('contexts')
report['phoneState']=C.request(cfg,'/v1/control',dict(action='ui.state',context='123c8282e1ee'),mcp=True)
with C.ssh(cfg) as client:
 name=shlex.quote(cfg['unraid_container_name'])
 checked=C.remote(client,'docker exec -w /opt/sagetv/server '+name+' sha256sum -c /usr/local/share/sagetv-stock/protected.sha256')
 report['protectedStockFilesVerified']=checked.count(': OK')
 rows=C.remote(client,'docker exec '+name+' ps -eo pid,comm').splitlines()
 report['encoderProcesses']=[r.strip() for r in rows if r.split() and r.split()[-1] in ('ffmpeg','ffmpeg.real','ffmpeg-mim','SageTVTranscoder')]
box=Toolbox(tomllib.loads((BRIDGE/'config/toolbox.local.toml').read_text(encoding='utf-8')))
try:report['bridge']=configure(box)
finally:box.close()
report['passed']=bool(report['protectedStockFilesVerified']==20 and not report['encoderProcesses'] and
 report['activity'].get('recordingCount')==0 and report['activity'].get('connectedClientCount')==0 and
 report['uiContexts']==['123c8282e1ee'] and not report['phoneState'].get('fullyLoaded') and
 report['bridge'].get('firmwareKeepAwakeEnabled') is False and report['bridge'].get('activeInputSessions')==0)
folder=ROOT/'../../workspace/opensagetv-vibe-WebClient-Plugin/output/results/WEB-121';folder.mkdir(parents=True,exist_ok=True)
out=folder/(datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')+'-VPN_FINAL_STATE.json')
with out.open('x',encoding='utf-8') as stream:json.dump(report,stream,indent=2)
print(json.dumps(dict(passed=report['passed'],stock=report['protectedStockFilesVerified'],encoders=len(report['encoderProcesses']),
                     recordings=report['activity'].get('recordingCount'),keeper=report['bridge'].get('firmwareKeepAwakeEnabled'),report=str(out))))
raise SystemExit(0 if report['passed'] else 1)
