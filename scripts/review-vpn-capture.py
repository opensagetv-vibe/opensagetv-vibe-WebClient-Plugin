"""Generate a bounded contact sheet of an owned completed VPN HDMI capture.

No automatic playback PASS, OCR timestamp assumption or phone input.
"""
import argparse,json,subprocess,tomllib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];BRIDGE=ROOT.parent/'ESP32-IOS-Bridge'
p=argparse.ArgumentParser(description=__doc__);p.add_argument('report',type=Path);a=p.parse_args()
path=a.report.resolve(strict=True);base=((ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-121')).resolve()
if path.parent!=base or path.is_symlink():p.error('Exact task-owned WEB-121 report required')
r=json.loads(path.read_text(encoding='utf-8'));video=Path(r.get('video','')).resolve(strict=True)
if not r.get('captureCompleted') or video.parent!=base or video.stem!=path.stem or video.is_symlink():
    p.error('Require matching completed task-owned capture')
out=path.with_name(path.stem+'-contact.png')
ffmpeg=tomllib.loads((BRIDGE/'config/toolbox.local.toml').read_text(encoding='utf-8'))['capture']['ffmpeg']
subprocess.run([ffmpeg,'-hide_banner','-nostdin','-n','-loglevel','error','-i',str(video),
                '-an','-vf','fps=1/2,scale=640:360,tile=4x3','-frames:v','1','-update','1',str(out)],
               capture_output=True,check=True,timeout=25)
print(json.dumps(dict(contactSheet=str(out),frameSpacingSeconds=2,visualReviewRequired=True,automaticPass=False)))
