"""
Tour 01 — Launch a browser and navigate
========================================

The "hello world" of Playwright. After this script you'll understand the four
moving parts that EVERY Playwright script is built from:

    Playwright  ->  Browser  ->  Page  ->  (you do things to the page)

Run it:
    python tour/01_launch_and_navigate.py

Watch it happen in a real window (needs a display):
    HEADED=1 python tour/01_launch_and_navigate.py
"""

import os
from pathlib import Path

# `sync_playwright` is the entry point to the *synchronous* API. Each call reads
# top-to-bottom like normal blocking code — no async/await. (Playwright also has
# an async API, `playwright.async_api`; see the README for when you'd want it.)
from playwright.sync_api import sync_playwright

# Where screenshots go. We compute it relative to THIS file so the script works
# no matter which directory you run it from.
SHOTS = Path(__file__).resolve().parent.parent / "screenshots"
SHOTS.mkdir(exist_ok=True)

# Headless = no visible window (the default, and what CI uses). Set HEADED=1 in
# the environment to pop open a real Chromium window and watch the automation.
# This same two-line toggle appears in every tour script.
HEADLESS = not os.environ.get("HEADED")


def main() -> None:
    # `sync_playwright()` is a context manager: it starts the Playwright driver
    # process on enter and shuts it down on exit. Always use the `with` form so
    # it cleans up even if something throws.
    with sync_playwright() as p:
        # `p.chromium` is a BrowserType. `.launch()` starts an actual browser
        # process. (You could also use `p.firefox` or `p.webkit`.)
        browser = p.chromium.launch(headless=HEADLESS)

        # A Page is a single tab. Almost everything you do happens on a Page.
        page = browser.new_page()

        # Navigate. `goto` waits for the page's "load" event by default before
        # returning, so the next lines see a loaded page.
        page.goto("https://playwright.dev/")

        # Read some state back off the page.
        print("Title:", page.title())
        print("URL:  ", page.url)

        # Save a full snapshot of what the browser sees. `full_page=True`
        # captures the entire scrollable page, not just the viewport.
        shot = SHOTS / "01_playwright_home.png"
        page.screenshot(path=str(shot), full_page=True)
        print("Screenshot saved to:", shot)

        # Close the browser process. The `with` block would do this for
        # Playwright itself, but closing the browser explicitly is good form.
        browser.close()


if __name__ == "__main__":
    main()
