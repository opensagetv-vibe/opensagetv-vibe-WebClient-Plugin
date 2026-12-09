"""Real browser/default persistence UI; synthetic server, not media timing proof."""
import importlib.util
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('fixture', ROOT / 'tests/browser-vibe-display-smoke.py')
fixture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture)


def expose(main):
    before, after = main.rsplit('})();', 1)
    return before + 'window.DEFAULT_TEST={load:loadStreaming,params:qualifiedTransportParams};\n})();' + after


with sync_playwright() as pw:
    for engine in ('chromium', 'webkit'):
        browser = getattr(pw, engine).launch(headless=True, **(
            {'executable_path': '/usr/local/bin/vibe-chromium', 'args': ['--no-sandbox']}
            if engine == 'chromium' else {}))
        context, page, errors = fixture.load(browser, ROOT / 'src/main/webapp', main_transform=expose)
        try:
            page.locator('#settingsToggle').click()
            page.locator('#settings-tab-transcoding').click()
            assert page.locator('#stream_player').input_value() == 'mpegts'
            assert page.locator('#maxBufferSeconds').input_value() == '30'
            assert page.locator('#unifiedGraphics').is_checked()
            assert 'Continuous HTTP' in page.locator('#stream_player option:checked').inner_text()
            result = page.evaluate('''async()=>{
              const key='sagetvWebStreaming.v1',saved=TEST.storage.getItem(key),rows=[];
              try{
                delete TEST.saved[key];
                rows.push((await DEFAULT_TEST.params(DEFAULT_TEST.load())).stream_player);
                for(const player of ['auto','hls','native','mpegts','websocket']){
                  TEST.storage.setItem(key,JSON.stringify({player,videoKbps:4000,encoder:'qsv'}));
                  const loaded=DEFAULT_TEST.load();
                  if(loaded.player!==player||loaded.videoKbps!==4000||loaded.encoder!=='qsv')throw Error('saved choice overwritten: '+player);
                }
                TEST.storage.setItem(key,JSON.stringify({adaptiveQuality:true,videoKbps:4000}));
                rows.push((await DEFAULT_TEST.params(DEFAULT_TEST.load())).stream_player);
                TEST.storage.setItem(key,'{broken');
                rows.push(DEFAULT_TEST.load().player);
                return rows;
              }finally{if(saved===null)delete TEST.saved[key];else TEST.storage.setItem(key,saved);}
            }''')
            assert result == ['mpegts', 'hls', 'mpegts'], result
            assert not errors, errors
            print('PASS', engine, 'new/default HTTP TS; saved choices; adjusted HLS; malformed profile recovery')
        finally:
            context.close()
            browser.close()
