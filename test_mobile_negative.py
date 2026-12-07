"""Mobile numeric answer regression. Run with Python + Playwright + Chromium."""
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

HTML = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
MOCK = '<script>window.__store={};Object.defineProperty(window,"localStorage",{value:{getItem:k=>window.__store[k]??null,setItem:(k,v)=>window.__store[k]=v,removeItem:k=>delete window.__store[k]}});</script>'

def exercise(browser, platform, silent, expected_mode):
    ua = ("Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 "
          "(KHTML, like Gecko) Chrome/131.0.0.0 Mobile Safari/537.36"
          if platform == "android" else
          "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
          "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
    page = browser.new_page(viewport={"width": 360, "height": 740}, is_mobile=True,
                            has_touch=True, user_agent=ua)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    # Explicitly control API presence; Chromium emulation is not a real OS keyboard.
    vk = '<script>Object.defineProperty(navigator,"virtualKeyboard",{value:' + (
        '{hide(){}}' if silent else 'undefined') + ', configurable:true});</script>'
    page.set_content(HTML.replace("<script>", MOCK + vk + "<script>", 1))
    for form, positive in [(0, "7"), (1, "5")]:
        page.evaluate("(form)=>{state=null;start('diagnostic',form);state.ids=['1-2','2-0','0-0','1-1'];state.pos=0;save();renderQ()}", form)
        field = page.locator("#answer")
        minus = page.locator("#toggleMinus")
        expect(minus).to_be_visible()
        expect(field).to_have_attribute("data-keyboard-mode", expected_mode)
        expect(field).to_have_class("answer answer-ready")
        if silent:
            expect(field).to_have_attribute("inputmode", "none")
            expect(field).to_be_focused()
        else:
            expect(field).to_have_attribute("inputmode", expected_mode)
            expect(page.locator(".qprompt")).to_be_focused()
        field.tap()
        expect(field).to_have_attribute("inputmode", expected_mode)
        expect(field).to_be_focused()
        minus.tap()
        expect(field).to_have_value("-")
        expect(field).to_be_focused()
        page.keyboard.type(positive)
        expect(field).to_have_value("-" + positive)
        assert page.evaluate("load().answers['1-2'].value") == "-" + positive
        minus.tap()
        expect(field).to_have_value(positive)
        minus.tap()
        expect(field).to_have_value("-" + positive)
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
        field.press("Enter")
        expect(field).to_have_class("answer answer-ready")
        expect(field).to_have_attribute("inputmode", "none" if silent else expected_mode)
        field.tap()
        field.fill("3")
        minus.tap()
        expect(field).to_have_value("-3")
        page.click("#prev")
        expect(field).to_have_value("-" + positive)
        page.click("#next")
        expect(field).to_have_value("-3")
        page.click("#next")
        expect(field).to_have_attribute("data-keyboard-mode", "text")
        expect(minus).to_have_count(0)
        page.click("#next")
        expect(field).to_have_count(0)
        expect(minus).to_have_count(0)
    assert not errors, errors
    page.close()

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
    exercise(browser, "android", True, "numeric")
    exercise(browser, "android", False, "numeric")
    exercise(browser, "ios", False, "text")
    print("PASS: mobile focus policy, keyboard mode, sign toggle and navigation in Chromium emulation")
    browser.close()
