"""Regression test for browser history with the app's local storage mocked.
Run with Python, Playwright and Chromium: python test_navigation.py.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
url='about:blank'
html=Path(__file__).with_name('index.html').read_text(encoding='utf-8')
mock='<script>window.__store={};Object.defineProperty(window,"localStorage",{value:{getItem:k=>window.__store[k]??null,setItem:(k,v)=>window.__store[k]=v,removeItem:k=>delete window.__store[k]}});</script>'
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844})
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda d:d.accept())
    page.set_content(html.replace('<script>',mock+'<script>',1));expect(page.locator('h1')).to_have_text('מוכנים לחנוכה?')
    page.click('#start'); first=page.url; assert first.endswith('/question/1') and '/diagnostic/' in first
    page.click('#unknown');assert page.url==first
    page.click('#next'); second=page.url;assert second.endswith('/question/2')
    page.go_back();expect(page.locator('#unknown')).to_have_class('soft');assert page.url==first
    page.go_forward();expect(page.locator('.qprompt')).to_be_visible();assert page.url==second
    page.evaluate('state=null;restoreRoute()');assert page.url==second;expect(page.locator('.qprompt')).to_be_visible()
    page.click('#homeBtn');assert page.url==url;expect(page.locator('h1')).to_have_text('מוכנים לחנוכה?')
    page.go_back();expect(page.locator('.qprompt')).to_be_visible();assert page.url==second
    page.go_forward();expect(page.locator('h1')).to_have_text('מוכנים לחנוכה?')
    page.click('#resume');assert page.url==second
    page.click('#finish'); report=page.url;assert report.endswith('/report');expect(page.locator('.score')).to_have_text('0%')
    page.go_back();expect(page.locator('.qprompt')).to_be_visible();assert page.url==second
    page.go_forward();expect(page.locator('.score')).to_have_text('0%');assert page.url==report
    page.evaluate('state=null;restoreRoute()');expect(page.locator('.score')).to_have_text('0%')
    page.click('#target');practice=page.url;assert '/practice/' in practice and practice.endswith('/question/1')
    page.go_back();expect(page.locator('h1')).to_have_text('מוכנים לחנוכה?');assert page.url==url
    expect(page.locator('[role=status]')).to_contain_text('אינה שמורה')
    page.go_forward();expect(page.locator('.qprompt')).to_be_visible();assert page.url==practice
    page.evaluate("location.hash='#/diagnostic/not-a-session/question/1'");expect(page.locator('h1')).to_have_text('מוכנים לחנוכה?');assert page.url==url
    # Deterministic sequence: text, text, then multiple choice.
    page.evaluate("start('diagnostic',0);state.ids=['1-0','1-2','1-1'];state.pos=0;save();renderQ()")
    expect(page.locator('#answer')).to_be_focused()
    page.keyboard.type('-6')
    page.click('#next');expect(page.locator('#answer')).to_be_focused()
    page.click('#prev');expect(page.locator('#answer')).to_be_focused()
    expect(page.locator('#answer')).to_have_value('-6')
    page.go_back();expect(page.locator('#answer')).to_be_focused()
    page.click('#next');expect(page.locator('.qprompt')).to_be_focused()
    page.go_back();expect(page.locator('#answer')).to_be_focused()
    page.go_forward();expect(page.locator('.qprompt')).to_be_focused()
    # Enter advances only for a non-blank answer; zero is a valid input.
    page.evaluate("state.ids=['1-0','1-2'];state.pos=0;state.answers={};state.finished=false;save();renderQ()")
    first=page.url
    page.locator('#answer').press('Enter');assert page.url==first
    page.locator('#answer').fill('   ')
    page.locator('#answer').press('Enter');assert page.url==first
    page.locator('#answer').fill('0')
    page.locator('#answer').press('Enter');assert page.url.endswith('/question/2')
    expect(page.locator('#answer')).to_be_focused()
    page.go_back();expect(page.locator('#answer')).to_have_value('0')
    page.locator('#answer').press('Enter');assert page.url.endswith('/question/2')
    page.locator('#answer').fill('-7')
    page.locator('#answer').press('Enter');assert page.url.endswith('/report')
    expect(page.locator('.score')).to_be_visible()
    assert not errors,errors
    print('PASS: Chromium in-memory storage navigation, answer history, restore, home, resume, report, practice, stale links')
    browser.close()
