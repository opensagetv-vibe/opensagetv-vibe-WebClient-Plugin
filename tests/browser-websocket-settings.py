"""Production WebSocket preference/negotiation UI, synthetic provider; not media proof."""
import importlib.util,os,json,time
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1];OUT=Path(os.environ.get('SAGETV_ARTIFACT_DIR',(ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-135')));OUT.mkdir(parents=True,exist_ok=True)
s=importlib.util.spec_from_file_location('fixture',ROOT/'tests/browser-vibe-display-smoke.py');F=importlib.util.module_from_spec(s);s.loader.exec_module(F)
def expose(main):
 before,after=main.rsplit('})();',1);return before+'window.WS_TEST={params:qualifiedTransportParams};\n})();'+after
rows=[]
with sync_playwright() as pw:
 for engine in ('chromium','webkit'):
  browser=getattr(pw,engine).launch(headless=True,**({'executable_path':'/usr/local/bin/vibe-chromium','args':['--no-sandbox']} if engine=='chromium' else {}))
  for size in ((1440,900),(393,852)):
   c,p,errors=F.load(browser,ROOT/'src/main/webapp',size=size,main_transform=expose)
   try:
    p.locator('#settingsToggle').click();p.locator('#settings-tab-transcoding').click()
    assert p.locator('#stream_player option[value=websocket]').count()==1
    p.locator('#stream_player').select_option('websocket')
    result=p.evaluate('''async()=>{
      const old=window.fetch;let supported=true,count=0;
      window.fetch=async(url,options)=>String(url).includes('/socket/capabilities')?(count++,new Response(JSON.stringify(supported?{webSocketMediaRevision:1,byteResume:true}:{}),{status:200})):old(url,options);
      const input={...SageMiniStreaming.DEFAULTS,player:'websocket'},saved=JSON.stringify(TEST.saved),rows=[];
      try{
       rows.push((await WS_TEST.params(input)).stream_player);supported=false;
       rows.push((await WS_TEST.params(input)).stream_player);
       try{await WS_TEST.params({...input,allowFallback:false});throw Error('strict falsely accepted');}catch(e){if(e.message==='strict falsely accepted')throw e;rows.push('strict-refused');}
       rows.push((await WS_TEST.params({...input,adaptiveQuality:true})).stream_player);
       return{rows,capsRequests:count,settingsUnchanged:JSON.stringify(TEST.saved)===saved};
      }finally{window.fetch=old;}
    }''')
    assert result['rows']==['websocket','hls','strict-refused','hls'],result
    assert result['settingsUnchanged'] and result['capsRequests']==3,result
    assert not errors,errors
    rows.append({'engine':engine,'viewport':size,'result':result})
   finally:c.close()
  browser.close()
(OUT/(time.strftime('%Y%m%dT%H%M%SZ',time.gmtime())+'-settings.json')).write_text(json.dumps({'passed':True,'synthetic':True,'rows':rows},indent=2))
print('PASS WebSocket supported/missing/strict/adjusted-fallback preference negotiation in both engines')
