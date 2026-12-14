"""One public UI command/Stop for the exact source this VPN test tuned.

Never cancels a recording, retunes, touches other UI or replays unknown input.
"""
import argparse,importlib.util,json,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('commission',ROOT/'scripts/commission-mobile.py')
C=importlib.util.module_from_spec(s);s.loader.exec_module(C);cfg=C.configuration()
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--ownership-report',type=Path,required=True)
p.add_argument('--operation',choices=('Back','TV','stop'),required=True);a=p.parse_args()
base=((ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-121')).resolve();path=a.ownership_report.resolve(strict=True)
if path.parent!=base or path.is_symlink():p.error('Exact active owning VPN report required')
owned=json.loads(path.read_text(encoding='utf-8'));identity='123c8282e1ee'
if owned.get('action')!='live-7.1' or not owned.get('intent') or not owned.get('receipt',{}).get('accepted'):
    raise RuntimeError('No qualified owned tune intent')
mid=owned.get('nativeAfter',{}).get('media',{}).get('mediaFileId')
def mcp(action,**v):return C.request(cfg,'/v1/control',dict(action=action,**v),mcp=True,timeout=15)
if C.activity(cfg).get('connectedClientCount')!=0 or mcp('ui.list').get('contexts')!=[identity]:
    raise RuntimeError('Other client ownership; preserve it')
state=mcp('ui.state',context=identity)
if not mid or (state.get('media') or {}).get('mediaFileId')!=mid:raise RuntimeError('Owned live source changed; no input')
media=C.request(cfg,'/SageTVWebPlayer/api/media?id='+str(mid))
if media.get('channelNumber')!='7.1':raise RuntimeError('Reviewed live channel changed')
out=base/(time.strftime('%Y%m%dT%H%M%SZ',time.gmtime())+'-owned-live-'+a.operation+'.json')
report=dict(intent=True,mediaId=mid,operation=a.operation,before=state,recordingCancelled=False)
with out.open('x',encoding='utf-8') as stream:json.dump(report,stream,indent=2)
report['receipt']=mcp('media.control',context=identity,operation='stop') if a.operation=='stop' else mcp('ui.command',context=identity,command=a.operation)
out.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(dict(accepted=report['receipt'].get('accepted'),report=str(out))))
