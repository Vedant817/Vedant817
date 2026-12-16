"""Optional Playwright smoke checks for dist/ or a supplied public URL."""

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

url = sys.argv[1] if len(sys.argv) > 1 else Path("dist/index.html").resolve().as_uri()
with sync_playwright() as runner:
    browser = runner.chromium.launch(channel="chrome")
    for width in (1280, 375, 320):
        page = browser.new_page(
            viewport={"width": width, "height": 900}, has_touch=width < 500
        )
        errors = []
        page.on("pageerror", lambda err, errors=errors: errors.append(str(err)))
        page.goto(url)
        page.wait_for_function("typeof ready !== 'undefined' && ready")
        assert page.locator("#balloon").is_hidden()
        assert page.locator("#quest a").get_attribute("href") == page.evaluate(
            "(stats.quest||stats.latest).url"
        )
        page.click("#talk")
        assert "�" not in page.locator("dialog").inner_text()
        page.keyboard.press("Escape")
        assert page.evaluate("document.body.scrollWidth <= innerWidth")
        if width < 500:
            start = page.locator("#viewport").evaluate("el=>el.scrollLeft")
            touch = page.context.new_cdp_session(page)
            for x in range(230, 49, -15):
                touch.send(
                    "Input.dispatchTouchEvent",
                    {
                        "type": "touchStart" if x == 230 else "touchMove",
                        "touchPoints": [{"x": x, "y": 369}],
                    },
                )
                page.wait_for_timeout(20)
            touch.send(
                "Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []}
            )
            page.wait_for_function(
                "start=>document.querySelector('#viewport').scrollLeft>start+70",
                arg=start,
                timeout=4000,
            )
            page.wait_for_timeout(450)
            page.evaluate("camera()")
        assert page.evaluate("""()=>{const start={...actor};
          const ok=stops.every(s=>{actor.x=s.x;actor.y=s.y+10;
          return stops.every(z=>pathTo(z.x,z.y+10)!==null)});
          Object.assign(actor,start);return ok;}""")
        page.keyboard.down("a")
        page.wait_for_timeout(230)
        page.keyboard.up("a")
        assert page.evaluate("actor.x<274")
        if width == 1280:
            page.locator(".sign").nth(1).click()
        else:
            page.locator("#jump").tap()
        page.wait_for_selector("dialog[open]", timeout=8000)
        page.keyboard.press("Escape")
        page.click("#motion")
        for i in range(7):
            page.click("#pack")
            page.locator(".badge").nth(i).click()
            page.wait_for_selector("dialog[open] .action")
            assert page.locator("#title").inner_text() == page.evaluate(
                f"stops[{i}].name"
            )
            if 1 <= i <= 5:
                correct = [1, 0, 1, 0, 1][i - 1]
                page.locator(".option").nth(1 - correct).click()
                assert page.locator(".trial [role=status]").inner_text()
                assert not page.locator(".trial.won").count()
                page.locator(".option").nth(correct).click()
                page.wait_for_selector(".trial.won")
            page.keyboard.press("Escape")
        page.reload()
        page.wait_for_function("typeof ready !== 'undefined' && ready")
        assert page.evaluate("earned.size===5")
        assert page.locator("#count").inner_text() == "7/7"
        page.click("#pack")
        page.click(".flight")
        previews = set()
        for season, phase in zip(
            ["winter", "autumn", "monsoon", "spring"],
            ["dusk", "night", "day", "dawn"],
            strict=True,
        ):
            page.select_option("[name=season]", season)
            page.select_option("[name=phase]", phase)
            page.click(".weather button:first-of-type")
            page.wait_for_selector("dialog", state="hidden")
            assert page.locator("#time").inner_text().startswith(season + " · " + phase)
            assert page.evaluate("art.map.src.endsWith(weather.season+'.png')")
            assert page.evaluate("document.body.scrollWidth <= innerWidth")
            previews.add(page.locator("canvas").screenshot())
            page.click("#balloon")
        assert len(previews) == 4
        page.click(".weather button[type=button]")
        page.wait_for_selector("dialog", state="hidden")
        assert page.locator("#time").inner_text().endswith("in India")
        page.locator("#viewport").focus()
        page.keyboard.press("Enter")
        page.wait_for_selector("dialog[open]")
        page.keyboard.press("Escape")
        page.click("#music")
        assert page.locator("#music").get_attribute("aria-pressed") == "true"
        page.click("#music")
        page.click("#listTab")
        page.wait_for_selector("#portfolio article")
        assert page.locator("article").count() == 7
        assert page.evaluate("document.body.scrollWidth <= innerWidth")
        page.click("#mapTab")
        page.wait_for_selector("#viewport")
        page.evaluate("location.hash='quest'")
        page.wait_for_function(
            "Math.abs(document.querySelector('#quest').getBoundingClientRect().top)<2"
        )
        assert not errors, errors
        print(
            width,
            "routes, badges, summit, weather, quest, inventory, persistence, audio and portfolio passed",
        )
        page.close()
    page = browser.new_page(reduced_motion="reduce")
    page.goto(url)
    page.wait_for_function("typeof ready !== 'undefined' && ready")
    viewport = page.locator("#viewport")
    before = viewport.screenshot()
    page.wait_for_timeout(500)
    assert viewport.screenshot() == before
    page.click("#motion")
    page.wait_for_timeout(500)
    assert viewport.screenshot() != before
    print("Reduced motion holds the scene still, animation resumes on request")
    browser.close()
