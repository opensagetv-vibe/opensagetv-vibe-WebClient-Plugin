"""One ordered stock MCP fixture action during bounded actual HDMI capture.

Review current HDMI/foreground first. No input/command retry, inspector,
new recording, preference change or calibrated latency claim. API receipt and
actual captured pictures are separate; a capture is NOT an automatic PASS.
"""
import argparse,importlib.util,json,subprocess,time,tomllib
from datetime import datetime,timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];BRIDGE=ROOT.parent/'ESP32-IOS-Bridge'
s=importlib.util.spec_from_file_location('commission',ROOT/'scripts/commission-mobile.py')
C=importlib.util.module_from_spec(s);s.loader.exec_module(C);cfg=C.configuration()
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--action',choices=('watch','seek-30','seek-60','pause','play','fullscreen','live-7.1'),required=True)
p.add_argument('--seconds',type=int,choices=range(8,31),default=16)
a=p.parse_args();identity='123c8282e1ee'
def mcp(action,**v):return C.request(cfg,'/v1/control',dict(action=action,**v),mcp=True,timeout=15)
activity=C.activity(cfg)
if activity.get('recordingCount')!=0 or activity.get('connectedClientCount')!=0 or mcp('ui.list').get('contexts')!=[identity]:
    raise RuntimeError('Require exact phone only and no recordings')
native=mcp('ui.state',context=identity)
if a.action!='watch' or native.get('fullyLoaded'):
    if (native.get('media') or {}).get('mediaFileId')!=20905:raise RuntimeError('Preserve non-owned content')
if mcp('media.resolve_exact_path',path='/var/media/OpenSageTV_Vibe_Tests/VibeCaptionTest-1080i-CEA608-90s-2s.ts').get('mediaFileId')!=20905:
    raise RuntimeError('Canonical fixture identity changed')
if a.action=='live-7.1':
    import sys
    guarded=subprocess.run([sys.executable,str(ROOT/'scripts/phone-live-tuner-guard.py')],capture_output=True,text=True,timeout=20)
    if guarded.returncode or json.loads(guarded.stdout).get('passed') is not True:raise RuntimeError('Dedicated live tuner not qualified; no tune')
    guide=C.request(cfg,'/SageTVWebPlayer/api/guide?hours=2')
    air=[r for r in guide.get('airings',[]) if r.get('channelNumber')=='7.1' and r.get('currentlyAiring')]
    if len(air)!=1 or air[0].get('manualRecord'):raise RuntimeError('Reviewed live channel unavailable; no tune')
stamp=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
folder=(ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-121');folder.mkdir(parents=True,exist_ok=True)
path=folder/(stamp+'-vpn-'+a.action+'.json');video=path.with_suffix('.mp4');log=path.with_suffix('.ffmpeg.log')
report=dict(action=a.action,route='Operator-confirmed cellular/VPN',physicalHDMI=True,
            initialSourceMediaId=20905,requestedChannel='7.1' if a.action=='live-7.1' else None,
            passed=False,visualReviewRequired=True,inputReplayed=False,
            nativeBefore=native,video=str(video),syntheticStockApiSetup=True)
capture=tomllib.loads((BRIDGE/'config/toolbox.local.toml').read_text(encoding='utf-8'))['capture']
process=None
def save():
    path.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
try:
    with log.open('xb') as stream:
        began=time.monotonic()
        process=subprocess.Popen([capture['ffmpeg'],'-hide_banner','-nostdin','-n','-loglevel','error',
          '-f','dshow','-rtbufsize','256M','-vcodec','mjpeg','-video_size','1920x1080','-framerate','30',
          '-i','video='+capture.get('video_device','USB Video'),'-t',str(a.seconds),
          '-c:v','libx264','-preset','ultrafast','-pix_fmt','yuv420p','-an',str(video)],stdout=subprocess.DEVNULL,stderr=stream)
        time.sleep(2)
        if process.poll() is not None:raise RuntimeError('Capture unavailable; no control sent')
        report['intent']=True;report['intentAfterCaptureLaunchSeconds']=time.monotonic()-began;save()
        if a.action=='watch':receipt=mcp('media.watch',context=identity,media_id=20905,wait_ms=0)
        elif a.action=='live-7.1':receipt=mcp('channel.tune',context=identity,channel='7.1')
        elif a.action.startswith('seek-'):receipt=mcp('media.seek',context=identity,target_ms=int(a.action.split('-')[1])*1000)
        elif a.action=='fullscreen':receipt=mcp('ui.command',context=identity,command='TV')
        else:receipt=mcp('media.control',context=identity,operation=a.action)
        report['receipt']=receipt;report['receiptAfterCaptureLaunchSeconds']=time.monotonic()-began;save()
        if process.wait(timeout=a.seconds+15)!=0:raise RuntimeError('Capture failed after control; do not replay')
    probe=subprocess.run([str(Path(capture['ffmpeg']).with_name('ffprobe.exe')),'-v','error',
        '-show_entries','format=duration:stream=nb_frames','-of','json',str(video)],capture_output=True,text=True,check=True,timeout=10)
    measured=json.loads(probe.stdout)
    report['captureDurationSeconds']=float(measured.get('format',{}).get('duration',0))
    report['captureFrames']=sum(int(x.get('nb_frames',0)) for x in measured.get('streams',[]))
    if report['captureDurationSeconds']<a.seconds-1.5 or report['captureFrames']<(a.seconds-1.5)*20:
        raise RuntimeError('Short HDMI capture after control; retain receipt, no control replay')
    report['nativeAfter']=mcp('ui.state',context=identity)
    report['captureCompleted']=True
except Exception as error:
    report.update(errorType=type(error).__name__,error=str(error)[:220] if isinstance(error,RuntimeError) else 'Observation unavailable; no replay')
finally:
    if process and process.poll() is None:process.terminate();process.wait(timeout=5)
    save()
print(json.dumps(dict(captured=report.get('captureCompleted',False),visualReviewRequired=True,report=str(path),video=str(video))))
raise SystemExit(0 if report.get('captureCompleted') else 1)
