"""
Tour 04 — Forms and login
==========================

Filling out a form is the bread and butter of browser automation. We log into
"the-internet", a site built specifically for automation practice. The login
page even prints the valid credentials on screen:
    username: tomsmith
    password: SuperSecretPassword!

We fill the two fields, submit, and read back the green success banner.

Run it:
    python tour/04_forms_and_login.py
"""

import os
from pathlib import Path
from playwright.sync_api import sync_playwright

SHOTS = Path(__file__).resolve().parent.parent / "screenshots"
SHOTS.mkdir(exist_ok=True)
HEADLESS = not os.environ.get("HEADED")

USERNAME = "tomsmith"
PASSWORD = "SuperSecretPassword!"


def main() -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=HEADLESS)
        page = browser.new_page()
        page.goto("https://the-internet.herokuapp.com/login")

        # `get_by_label` finds an input by its associated <label> text — the
        # same way a sighted user maps "Username" to the box next to it. This is
        # preferred over CSS like "#username" because it tests the real UX.
        page.get_by_label("Username").fill(USERNAME)
        page.get_by_label("Password").fill(PASSWORD)

        # Submit by clicking the button. (We could also call
        # `page.get_by_role("textbox", ...).press("Enter")`.)
        page.get_by_role("button", name="Login").click()

        # After login the site redirects and shows a flash message in a green
        # banner (id="flash"). Read its text. `.strip()` trims whitespace; the
        # banner also contains an "x" close link whose text we drop.
        flash = page.locator("#flash").text_content() or ""
        flash = flash.replace("×", "").strip()
        print("Flash message:", flash)
        print("Logged in?    ", "secure area" in flash.lower())
        print("Landed on URL:", page.url)

        page.screenshot(path=str(SHOTS / "04_logged_in.png"))
        browser.close()


if __name__ == "__main__":
    main()
