"""Production compact diagnostics DOM, synthetic media observations; no phone claim."""
import importlib.util,json,os,time
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
OUT=Path(os.environ.get('SAGETV_ARTIFACT_DIR',(ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-134')));OUT.mkdir(parents=True,exist_ok=True)
stamp=time.strftime('%Y%m%dT%H%M%SZ',time.gmtime());rows=[]
spec=importlib.util.spec_from_file_location('fixture',ROOT/'tests/browser-vibe-display-smoke.py');F=importlib.util.module_from_spec(spec);spec.loader.exec_module(F)
seam="""window.STATS_TEST={bars:updateDiagnosticGauges,update:updateStats,rate:bufferRateSampler};\n"""
def expose(main):
 before,after=main.rsplit('})();',1);return before+seam+'})();'+after
with sync_playwright() as pw:
 for engine in ('chromium','webkit'):
  browser=getattr(pw,engine).launch(headless=True,**({'executable_path':'/usr/local/bin/vibe-chromium','args':['--no-sandbox']} if engine=='chromium' else {}))
  for size in ((1440,900),(852,393),(393,852),(320,568)):
   c,p,errors=F.load(browser,ROOT/'src/main/webapp',settings={'showStats':False,'showStatsInfo':False},size=size,main_transform=expose)
   try:
    p.locator('#remoteToggle').click()
    # Phone gear reveals existing independent adjacent controls.
    if not p.locator('#remoteStats').is_visible():p.locator('#phoneToolsToggle').click()
    p.locator('#remoteStats').click();assert p.locator('#statsGauges').is_visible() and p.locator('#stats').is_hidden()
    p.locator('#remoteStatsInfo').click();assert p.locator('#statsGauges').is_visible() and p.locator('#stats').is_visible()
    p.locator('#remoteStats').click();assert p.locator('#statsGauges').is_hidden() and p.locator('#stats').is_visible()
    p.locator('#remoteStats').click()
    assert p.locator('#remoteStatsInfo').get_attribute('aria-pressed')=='true'
    p.evaluate('STATS_TEST.update()');assert 'Buffer Rate:' in p.locator('#stats').inner_text()
    snap={'id':'owned','firstFrameMs':1,'ahead':9.9,'bufferTargetSeconds':20,'statusAgeMs':0,'localTimeSeconds':10,'status':{'hlsSeconds':30,'streamSettings':{'effective':{'videoTargetKbps':3750}}}}
    anchors=[];network_anchors=[]
    for value in (9.9,19.9,0.1):
     snap['ahead']=value
     snap['network']={'recent':{'act':value,'avg':99.9,'peak':10000,'method':'synthetic layout only'}}
     measured=p.evaluate('''s=>{STATS_TEST.bars(s);const r=document.querySelector('#statsGauges [data-measurement=health]'),v=r.querySelector('small');return{text:v.textContent,x:v.getBoundingClientRect().x,width:v.getBoundingClientRect().width,font:getComputedStyle(v).fontFamily,bar:r.querySelector('meter').getBoundingClientRect().width,overflow:document.documentElement.scrollWidth>innerWidth}}''',snap)
     assert not measured['overflow'],measured
     assert measured['bar']<=80.1,measured
     anchors.append(measured)
     net=p.evaluate('''s=>{STATS_TEST.bars(s);const r=document.querySelector('#statsGauges [data-measurement=network]'),v=r.querySelector('small'),b=v.getBoundingClientRect();return{text:v.textContent,x:b.x,width:b.width,right:b.right,screen:innerWidth,bar:r.querySelector('meter').getBoundingClientRect().width}}''',snap)
     assert 'ACT:' in net['text'] and 'AVG:' in net['text'] and 'PEAK:' in net['text'],net
     assert net['right']<=net['screen'] and net['bar']<=48.1,net
     network_anchors.append(net)
    assert max(v['x'] for v in anchors)-min(v['x'] for v in anchors)<.1
    assert len({v['width'] for v in anchors})==1
    assert 'mono' in anchors[0]['font'].lower()
    assert len({v['x'] for v in network_anchors})==1 and len({v['width'] for v in network_anchors})==1
    p.screenshot(path=str(OUT/(stamp+'-'+engine+'-'+str(size[0])+'-compact.png')))
    assert not errors,errors
    rows.append({'engine':engine,'viewport':size,'independentModes':True,'anchors':anchors,'networkAnchors':network_anchors})
   finally:c.close()
  browser.close()
(OUT/(stamp+'-compact-stats.json')).write_text(json.dumps({'passed':True,'synthetic':True,'rows':rows},indent=2))
print('PASS both-engine compact statistics layouts/independent modes/monospace anchors (8 rows)')
