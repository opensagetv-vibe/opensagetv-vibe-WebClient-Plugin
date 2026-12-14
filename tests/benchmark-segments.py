"""Paced, stream-copy HLS/GOP publication experiment on owned WEB-136 sample."""
import argparse,hashlib,json,subprocess,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];OUT=(ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-136')
p=argparse.ArgumentParser();p.add_argument('--sample',required=True);a=p.parse_args()
sample=(ROOT/a.sample).resolve();assert sample.is_relative_to(OUT.resolve()) and sample.is_file() and not sample.is_symlink()
stamp=time.strftime('%Y%m%dT%H%M%SZ',time.gmtime());report={'componentOnly':True,'physicalPhone':False,'sampleSha256':hashlib.sha256(sample.read_bytes()).hexdigest(),'rows':[]}
frames=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_frames','-show_entries','frame=key_frame,best_effort_timestamp_time','-of','json',str(sample)]))['frames']
keys=[float(f['best_effort_timestamp_time']) for f in frames if f.get('key_frame') and 'best_effort_timestamp_time' in f]
report['keyframeIntervalsSeconds']=[round(y-x,3) for x,y in zip(keys,keys[1:])]
for seconds in (0.5,1,2):
 folder=OUT/(stamp+'-hls-'+str(seconds));folder.mkdir();playlist=folder/'stream.m3u8';began=time.monotonic()
 command=['ffmpeg','-hide_banner','-loglevel','error','-nostdin','-re','-i',str(sample),'-map','0:v:0','-map','0:a:0','-c','copy','-t','6','-muxdelay','0','-muxpreload','0','-f','hls','-hls_time',str(seconds),'-hls_list_size','0','-hls_flags','independent_segments+temp_file','-hls_segment_filename',str(folder/'seg_%03d.ts'),str(playlist)]
 proc=subprocess.Popen(command,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE);first=None
 try:
  deadline=began+12
  while proc.poll() is None and time.monotonic()<deadline:
   if first is None and playlist.exists() and '#EXTINF:' in playlist.read_text():first=round((time.monotonic()-began)*1000)
   time.sleep(.01)
  if proc.poll() is None:raise RuntimeError('Bounded packaging deadline')
  error=proc.stderr.read().decode();assert proc.returncode==0,error
  text=playlist.read_text();durations=[float(s[8:].split(',')[0]) for s in text.splitlines() if s.startswith('#EXTINF:')]
  report['rows'].append({'requestedSeconds':seconds,'firstPlaylistMs':first,'actualDurationsSeconds':durations,'independentFlag':'#EXT-X-INDEPENDENT-SEGMENTS' in text,'endList':'#EXT-X-ENDLIST' in text,'exit':proc.returncode})
 finally:
  if proc.poll() is None:proc.terminate();proc.wait(timeout=3)
report['completed']=True;path=OUT/(stamp+'-segments.json');path.write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
