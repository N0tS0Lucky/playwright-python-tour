"""
Tour 02 — Locators: how you find things on a page
=================================================

A *locator* is Playwright's way of pointing at an element. The key idea:
a locator is LAZY. Creating one (`page.get_by_role(...)`) finds nothing yet — it
just describes "the element(s) matching this". Playwright re-resolves it against
the live page each time you act on it. That's what makes Playwright robust on
pages that change as they load.

Playwright pushes you toward "user-facing" locators (by role, text, label) over
brittle CSS/XPath, because they survive redesigns and read like a human would
describe the element.

Run it:
    python tour/02_locators.py
"""

import os
from playwright.sync_api import sync_playwright

HEADLESS = not os.environ.get("HEADED")


def main() -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=HEADLESS)
        page = browser.new_page()
        page.goto("https://playwright.dev/")

        # --- Recommended: user-facing locators --------------------------------

        # by ROLE: "the link whose accessible name is 'Get started'". Roles come
        # from the accessibility tree (button, link, heading, ...). This is the
        # locator Playwright recommends reaching for first.
        get_started = page.get_by_role("link", name="Get started")
        print("Found 'Get started' link?  ", get_started.count() == 1)

        # by ROLE for a heading, then read its text. `.first` picks the first
        # match when a locator could resolve to several elements.
        hero_heading = page.get_by_role("heading").first
        print("First heading text:        ", hero_heading.text_content())

        # by TEXT: matches elements containing this text (substring, case-insensitive).
        tagline = page.get_by_text("Any browser", exact=False)
        print("'Any browser' visible?     ", tagline.first.is_visible())

        # --- CSS selectors still work when you need them ----------------------

        # `page.locator(css)` takes a CSS selector. Here: every <a> in the navbar.
        nav_links = page.locator("nav a")
        print("Navbar link count:         ", nav_links.count())

        # `.all_text_contents()` returns the text of EVERY match as a list —
        # handy for scraping or asserting on a set of elements at once.
        print("Navbar link labels:        ", nav_links.all_text_contents())

        # --- Chaining narrows a search to within another locator -------------

        # Find the <nav>, then the links *inside it*. Chaining (`.locator(...)`
        # on a locator) scopes the inner search to the outer element.
        navbar = page.locator("nav").first
        first_nav_link = navbar.locator("a").nth(0)  # `.nth(i)` is 0-indexed
        print("First navbar link text:    ", first_nav_link.text_content())

        browser.close()


if __name__ == "__main__":
    main()
