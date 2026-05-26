"""
Tour 03 — Interactions: clicking, navigating, the keyboard
==========================================================

Now we *do* things: click links, move through the docs, walk the browser history
forward and back, and drive the keyboard. Notice there are no `sleep()` calls
anywhere. Every action (`click`, `press`) auto-waits for the element to be
ready — visible, enabled, and stable — before acting. This "auto-waiting" is the
subject of tour 05.

(Typing into form fields with `.fill()` is shown in tour 04, on a login form.)

Run it:
    python tour/03_interactions.py
"""

import os
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

SHOTS = Path(__file__).resolve().parent.parent / "screenshots"
SHOTS.mkdir(exist_ok=True)
HEADLESS = not os.environ.get("HEADED")


def main() -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=HEADLESS)
        page = browser.new_page()
        page.goto("https://playwright.dev/")

        # --- A click that triggers navigation --------------------------------

        # Click the "Get started" link. `click` auto-waits for the link to be
        # actionable, then waits out the navigation it triggers. After this
        # returns, we're on the docs intro page.
        page.get_by_role("link", name="Get started").click()
        print("After 'Get started':", page.url)

        # --- Following a link in the docs sidebar ----------------------------

        # The docs left sidebar has a stable set of links. Click "Writing tests".
        # `exact=True` avoids matching longer names that merely contain the text.
        page.get_by_role("link", name="Writing tests", exact=True).click()
        print("After sidebar click:", page.url)

        # This is a single-page app: the click swaps page content *client-side*,
        # so the URL updates instantly but the new <h1> renders a moment later.
        # Reading `.text_content()` right away would catch the OLD heading. The
        # fix is a web-first assertion that WAITS for the heading to become what
        # we expect — a small taste of tour 05. `level=1` pins it to the page's
        # <h1>, ignoring sidebar/section headings.
        heading = page.get_by_role("heading", level=1)
        expect(heading).to_have_text("Writing tests")
        print("Page heading:       ", heading.text_content())

        # --- Walking the browser history ------------------------------------

        # `go_back` / `go_forward` are exactly the browser's back/forward buttons.
        page.go_back()
        print("After go_back:      ", page.url)
        page.go_forward()
        print("After go_forward:   ", page.url)

        # --- Driving the keyboard --------------------------------------------

        # `page.keyboard` sends keys to whatever has focus on the page. "End"
        # scrolls to the bottom of the document — a quick way to show keyboard
        # control. (`locator.press("Enter")` sends a key to a specific element.)
        page.keyboard.press("End")
        page.screenshot(path=str(SHOTS / "03_scrolled_to_bottom.png"))
        print("Pressed End and captured a screenshot of the page bottom.")

        browser.close()


if __name__ == "__main__":
    main()
