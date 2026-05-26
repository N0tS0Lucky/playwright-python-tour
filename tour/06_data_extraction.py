"""
Tour 06 — Data extraction (scraping a table into structured data)
=================================================================

Putting it together: navigate to a page with a data table, walk its rows, and
turn the HTML into a clean list of dicts — then save it as JSON. This is the
shape of most real scraping jobs.

The page has two demo tables; we read the first one (id="table1"), which has
columns: Last Name, First Name, Email, Due, Web Site.

Run it:
    python tour/06_data_extraction.py

Output:
    screenshots/people.json   (the scraped rows)
"""

import os
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

OUT = Path(__file__).resolve().parent.parent / "screenshots"
OUT.mkdir(exist_ok=True)
HEADLESS = not os.environ.get("HEADED")


def main() -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=HEADLESS)
        page = browser.new_page()
        page.goto("https://the-internet.herokuapp.com/tables")

        table = page.locator("#table1")

        # Read the header cells once to use as dict keys. `.all_text_contents()`
        # gives us every <th>'s text as a list.
        headers = [h.strip() for h in table.locator("thead th").all_text_contents()]
        # The last column is an "Action" column with links — keep only data cols.
        data_headers = headers[:5]

        rows = []
        # `table.locator("tbody tr")` is a locator over ALL body rows. We ask how
        # many there are with `.count()` and index into them with `.nth(i)`.
        body_rows = table.locator("tbody tr")
        for i in range(body_rows.count()):
            cells = body_rows.nth(i).locator("td")
            # Pair each header with the matching cell's text.
            values = [c.strip() for c in cells.all_text_contents()][:5]
            rows.append(dict(zip(data_headers, values)))

        out_file = OUT / "people.json"
        out_file.write_text(json.dumps(rows, indent=2))

        print(f"Scraped {len(rows)} rows. Columns: {data_headers}")
        print("First row:", rows[0] if rows else "(none)")
        print("Saved to: ", out_file)

        browser.close()


if __name__ == "__main__":
    main()
