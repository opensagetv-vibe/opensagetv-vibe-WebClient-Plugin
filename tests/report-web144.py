"""Compact WEB-144 passive phase/candidate evidence; no playback controls."""
import hashlib,json,math,statistics
from pathlib import Path
from playback_measurement import event_to_picture

ROOT=Path(__file__).resolve().parents[1]
ACTIVE=(ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-144')
rows=[];sources=[]
for path in sorted(ACTIVE.glob('*-installed-playback.json')):
    if path.is_symlink():raise ValueError('Refuse linked evidence')
    data=json.loads(path.read_text())
    sources.append({'path':str(path),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
                    'passed':data.get('passed',False),'error':data.get('error'),
                    'finalActivity':data.get('finalActivity'),'finalSocketState':data.get('finalSocketState')})
    for original in data.get('rows',[]):
        row={key:original.get(key) for key in ('engine','mode','latencyTrial','actual','firstPictureWallMs','picturePhases',
             'startupWallMs','firstFrameMs','startupTiming','producerTiming','workerRequested','passed','failure','seeks',
             'explicitBeforeWatchLibraryWarmMs','vendorResources')}
        row['eventToPictureMs']=event_to_picture(row)
        for seek in row.get('seeks') or []:seek['eventToPictureMs']=event_to_picture(seek)
        row.update(report=path.name,completePass=bool(data.get('passed') and row.get('passed')))
        rows.append(row)

def distribution(values):
    values=[v for v in values if isinstance(v,(int,float)) and not isinstance(v,bool) and math.isfinite(v)]
    return {'n':len(values),'minMs':round(min(values),2),'medianMs':round(statistics.median(values),2),'maxMs':round(max(values),2)} if values else None

groups=[]
for engine,mode,trial in sorted({(r['engine'],r['mode'],r['latencyTrial']) for r in rows}):
    selected=[r for r in rows if (r['engine'],r['mode'],r['latencyTrial'])==(engine,mode,trial) and r['completePass']]
    seeks=[s for r in selected for s in r.get('seeks') or []]
    groups.append({'engine':engine,'mode':mode,'trial':trial,'passedRows':len(selected),
       'startupControlToPicture':distribution([r['firstPictureWallMs'] for r in selected]),
       'startupEventToPicture':distribution([r['eventToPictureMs'] for r in selected]),
       'seekControlToPicture':distribution([s.get('firstPictureWallMs') for s in seeks]),
       'seekEventToPicture':distribution([s.get('eventToPictureMs') for s in seeks]),
       'bufferedSeekControlToPicture':distribution([s.get('firstPictureWallMs') for s in seeks if s.get('inOldDecoderBuffer') is True]),
       'unbufferedSeekControlToPicture':distribution([s.get('firstPictureWallMs') for s in seeks if s.get('inOldDecoderBuffer') is False])})

report={'task':'WEB-144','physicalPhone':False,'installedDefaultsChanged':False,
        'sources':sources,'rows':rows,'groups':groups,
        'boundary':'Control to real video-frame callback, plus same-browser start-event to callback. Neither equals Android OPENURL/FLUSH or physical HDMI.'}
if not sources:raise ValueError('No active evidence; preserve the completed compact report after raw retirement')
target=ROOT/'../../workspace/opensagetv-vibe-WebClient-Plugin/output/results/WEB-144/COMPARISON.json'
target.parent.mkdir(parents=True,exist_ok=True)
target.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'sources':len(sources),'groups':groups},indent=2))
