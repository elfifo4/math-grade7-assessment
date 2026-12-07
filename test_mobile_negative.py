"""Mobile numeric answer regression. Run with Python + Playwright + Chromium."""
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

HTML = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
MOCK = '<script>window.__store={};Object.defineProperty(window,"localStorage",{value:{getItem:k=>window.__store[k]??null,setItem:(k,v)=>window.__store[k]=v,removeItem:k=>delete window.__store[k]}});</script>'

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
    page = browser.new_page(viewport={"width": 360, "height": 740}, is_mobile=True, has_touch=True)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.set_content(HTML.replace("<script>", MOCK + "<script>", 1))
    for form, positive in [(0, "7"), (1, "5")]:
        page.evaluate("(form)=>{state=null;start('diagnostic',form);state.ids=['1-2','2-0','0-0','1-1'];state.pos=0;save();renderQ()}", form)
        field = page.locator("#answer")
        minus = page.locator("#toggleMinus")
        expect(minus).to_be_visible()
        expect(field).to_have_attribute("inputmode", "decimal")
        expect(field).to_be_focused()
        minus.tap()
        expect(field).to_have_value("-")
        expect(field).to_be_focused()
        page.keyboard.type(positive)
        expect(field).to_have_value("-" + positive)
        assert page.evaluate("state.answers['1-2'].value") == "-" + positive
        assert page.evaluate("load().answers['1-2'].value") == "-" + positive
        minus.tap()
        expect(field).to_have_value(positive)
        minus.tap()
        expect(field).to_have_value("-" + positive)
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
        field.press("Enter")
        expect(field).to_be_focused()
        field.fill("3")
        minus.tap()
        expect(field).to_have_value("-3")
        page.click("#prev")
        expect(field).to_have_value("-" + positive)
        page.click("#next")
        expect(field).to_have_value("-3")
        page.click("#next")
        expect(field).to_have_attribute("inputmode", "text")
        expect(minus).to_have_count(0)
        page.click("#next")
        expect(field).to_have_count(0)
        expect(minus).to_have_count(0)
    assert not errors, errors
    print("PASS: mobile minus entry, sign toggle, persistence, focus, Enter, coordinates and multiple choice")
    browser.close()
