from playwright.sync_api import sync_playwright
from pathlib import Path
import os,json
with sync_playwright() as pw:
    for engine in os.environ.get('ENGINES','chromium').split():
        e=getattr(pw,engine)
        b=e.launch(executable_path=os.getenv('CHROME','/usr/bin/chromium') if engine=='chromium' else e.executable_path)
        for width in [320,390,1280]:
            page=b.new_page(viewport={'width':width,'height':800},offline=True)
            page.set_default_timeout(4000)
            def fit():
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth && [...document.querySelectorAll(".sheet")].every(s=>s.scrollWidth<=s.clientWidth)'),(width,page.title())
            def load(name):
                page.set_content(Path(name+'.html').read_text())
                page.click('.prefs')
                page.check('#big')
                page.check('#ink')
                if name=='Review':page.check('#paired')
                page.click('#done')
                fit()
            load('Review')
            page.click('.start')
            page.click('.prefs')
            assert page.is_disabled('#paired')
            page.keyboard.press('Escape')
            for i in range(16):
                page.get_by_text('Show list',exact=True).click()
                fit()
                assert page.locator('main tbody tr').count()==10
                page.locator('main .choice').first.click()
            page.click('summary')
            assert page.locator('.learn li').count()==10
            fit()
            with page.expect_download() as dl:
                page.get_by_text('Save results',exact=True).click()
            raw=dl.value.path().read_bytes()
            data=json.loads(raw)
            assert data.pop('layout')=='paired'
            page.close()
            page=b.new_page(viewport={'width':width,'height':800},offline=True)
            if engine=='webkit':
                page.context.set_offline(False)
                page.route('**/*',lambda route:route.abort())
            load('Analyze')
            def payload(content,name='session.json'):
                return dict(name=name,mimeType='application/json',buffer=content)
            page.set_input_files('#files',[payload(raw),payload(json.dumps(data).encode(),'other.json')])
            page.get_by_text('Different layouts',exact=False).wait_for(timeout=3000)
            assert page.is_disabled('#save')
            page.set_input_files('#files',payload(raw))
            page.get_by_text('Matched by seat',exact=False).wait_for(timeout=3000)
            page.click('#paste summary')
            page.fill('#raw',raw.decode())
            page.click('#readText')
            page.locator('#out').filter(has_text='Matched by seat').wait_for()
            assert not page.input_value('#raw')
            page.click('#out summary')
            fit()
            page.close()
            page=b.new_page(viewport={'width':width,'height':800},offline=True)
            load('Device')
            page.close()
            print(engine,width,'passed')
        b.close()
