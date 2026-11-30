from pathlib import Path
from playwright.sync_api import sync_playwright
URL='http://localhost:8765/'
HTML=Path(__file__).with_name('index.html').read_text()
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844})
    errors=[]; page.on('pageerror',lambda error:errors.append(str(error)))
    # The sandbox disallows navigation; supply the exact HTML in a blank page.
    # Substitute in-memory Storage only for the browser test.
    page.set_content(HTML.replace('<script>','<script>window.__store={};Object.defineProperty(window,"localStorage",{value:{getItem:k=>window.__store[k]??null,setItem:(k,v)=>window.__store[k]=v,removeItem:k=>delete window.__store[k]}});</script><script>',1))
    assert page.locator('h1').inner_text()=='מוכנים לחנוכה?'
    for form in [0,1]:
        assert page.evaluate(f'bank({form}).length')==48
        assert page.evaluate(f'new Set(bank({form}).map(q=>q.id)).size')==48
        assert page.evaluate(f'bank({form}).every(q=>q.kind!=="choice"||q.opts.includes(q.answer))')
    page.click('#start')
    assert page.evaluate('state.ids.length')==48
    for i in range(48):
        q=page.evaluate('questions()[state.pos]')
        if q['kind']=='choice':
            page.locator('[data-choice]').filter(has_text=q['answer']).all()
            idx=page.evaluate('q=>shuffleSeed(q.opts,q.id,state.form).indexOf(q.answer)',q)
            page.click(f'[data-choice="{idx}"]')
        elif q['kind']=='point':
            page.locator(f'[data-point="{q["answer"]}"]').click()
        else:page.fill('#answer',q['answer'])
        if i==10:
            page.click('#homeBtn');page.click('#resume')
            assert page.evaluate('state.pos')==10
        page.click('#next')
    assert page.locator('.score').inner_text()=='100%'
    assert page.locator('.reportline').count()==6
    assert page.evaluate('summarize(questions(),state.answers).every(g=>g.ok===8)')
    page.click('#retry'); assert page.evaluate('state.form')==1
    page.click('#unlearned');page.click('#next');page.click('#unknown')
    page.on('dialog',lambda d:d.accept());page.click('#finish')
    assert 'אין בסיס למסקנה כוללת' in page.locator('.panel .notice').first.inner_text()
    assert page.locator('.score').inner_text()=='0%'
    page.click('#target');assert page.evaluate('state.mode')=='practice'
    page.click('#hint');assert page.locator('#hintBox').is_visible()
    q=page.evaluate('questions()[state.pos]')
    if q['kind']=='choice':
        idx=page.evaluate('q=>shuffleSeed(q.opts,q.id,state.form).indexOf(q.answer)',q);page.click(f'[data-choice="{idx}"]')
    else:page.fill('#answer',q['answer'])
    page.click('#check');assert 'נכון!' in page.locator('#liveFeedback').inner_text()
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.click('#homeBtn');page.screenshot(path='/tmp/math7-home.png',full_page=True)
    assert not errors, errors
    print('PASS: both forms validated; 48 correct answers, SVG point click, home/resume (mocked storage), 100% report, partial report, alternative practice, hint, feedback, mobile layout, no JS errors')
    browser.close()
