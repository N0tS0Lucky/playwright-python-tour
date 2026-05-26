"""
Tour 05 — Auto-waiting and web-first assertions
===============================================

This is the script that explains *why* Playwright scripts have no `sleep()`s.

The page at /dynamic_loading/1 hides an element, and only reveals it ~5 seconds
after you click "Start". A naive Selenium-style script would need a manual wait.
Playwright handles it two ways:

  1. ACTIONS auto-wait. `locator.click()` waits for the element to be actionable.
  2. ASSERTIONS auto-retry. `expect(locator).to_be_visible()` keeps polling until
     it's true (or times out). This is the "web-first assertion" — you assert the
     state you expect, and Playwright waits for the page to get there.

If an assertion fails, the script raises and exits non-zero — which is exactly
how this doubles as a test.

Run it:
    python tour/05_waiting_and_assertions.py
    echo "exit code: $?"   # 0 = all assertions passed
"""

import os
from pathlib import Path

# `expect` is the assertion helper. Note it's imported from sync_api alongside
# sync_playwright.
from playwright.sync_api import sync_playwright, expect

SHOTS = Path(__file__).resolve().parent.parent / "screenshots"
SHOTS.mkdir(exist_ok=True)
HEADLESS = not os.environ.get("HEADED")


def main() -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=HEADLESS)
        page = browser.new_page()
        page.goto("https://the-internet.herokuapp.com/dynamic_loading/1")

        # The target text lives in #finish, which starts hidden.
        finish = page.locator("#finish")

        # Assert it is NOT visible yet. `expect(...).not_to_be_visible()` polls
        # briefly to confirm. Note: NO sleep, NO manual wait.
        expect(finish).not_to_be_visible()
        print("Before click: hidden element is correctly not visible.")

        # Click "Start". This kicks off a ~5s loading spinner on the site.
        page.get_by_role("button", name="Start").click()

        # Now the key line: assert the text becomes visible. Playwright RETRIES
        # this assertion (default timeout 5s, bump it for slow content) until the
        # spinner finishes and #finish appears. We never told it how long to wait.
        expect(finish).to_be_visible(timeout=15_000)

        # Assert the exact text. `to_have_text` also auto-retries — and note it
        # normalizes surrounding whitespace, so the markup's padding doesn't
        # matter. (`.text_content()` below returns the raw text, padding and all,
        # which is why we `.strip()` it just for a tidy print.)
        expect(finish).to_have_text("Hello World!")
        print("After click:  revealed text =", (finish.text_content() or "").strip())
        print("All assertions passed.")

        page.screenshot(path=str(SHOTS / "05_revealed.png"))
        browser.close()


if __name__ == "__main__":
    main()
