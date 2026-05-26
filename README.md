# Playwright Python Demo — A Guided Tour

A tiny, self-documenting project that teaches **how Playwright works** in Python.
It's not a real app — it's a sequence of short, heavily-commented scripts you read
in order, each demonstrating one concept and building on the last.

## What is Playwright?

Playwright is a library for **driving a real browser from code** — launching
Chromium/Firefox/WebKit, navigating pages, clicking, typing, and reading what's on
screen. People use it for two big things: **end-to-end testing** of web apps, and
**browser automation / scraping**. This tour focuses on the automation building
blocks, which are the same primitives the testing side is built on.

## Project structure

```
playwright-demo/
├── README.md            <- you are here
├── requirements.txt     <- the one dependency: playwright
├── .gitignore
├── tour/                <- read these in order, 01 → 06
│   ├── 01_launch_and_navigate.py
│   ├── 02_locators.py
│   ├── 03_interactions.py
│   ├── 04_forms_and_login.py
│   ├── 05_waiting_and_assertions.py
│   └── 06_data_extraction.py
└── screenshots/         <- created when you run a script (PNGs + scraped JSON)
```

The scripts are deliberately **self-contained**: every one opens the browser with
the same `with sync_playwright() as p:` boilerplate. That repetition is on purpose —
seeing the full lifecycle each time helps it stick, and you can run any script on
its own.

## Prerequisites

- Python 3.x (developed against 3.14).

## Setup

```bash
git clone https://github.com/N0tS0Lucky/playwright-python-tour.git
cd playwright-python-tour

# 1. Isolated environment (keeps dependencies project-local; the venv ships its own pip)
python3 -m venv .venv
source .venv/bin/activate

# 2. Install the library
pip install -r requirements.txt

# 3. Install the browser binaries Playwright drives.
#    Use Playwright's OWN installer (this one), NOT the separate `playwright-cli`
#    JS tool. This downloads Chromium the first time (skipped if already cached).
playwright install chromium
```

## Running the tour

With the venv activated, run the scripts in order:

```bash
python tour/01_launch_and_navigate.py
python tour/02_locators.py
python tour/03_interactions.py
python tour/04_forms_and_login.py
python tour/05_waiting_and_assertions.py
python tour/06_data_extraction.py
```

Each prints what it's doing; visual results (screenshots, scraped `people.json`)
land in `screenshots/`.

### Headed vs headless

By default the browser runs **headless** (no window) — reliable and needs no
display. To actually *watch* it drive the browser, set `HEADED=1` (requires a
graphical display):

```bash
HEADED=1 python tour/03_interactions.py
```

Every script reads this toggle, so it works on all of them.

## The walkthrough — what each script teaches

Read the file, then run it. The "look for" notes point at the key API calls.

| # | File | Concept | Look for |
|---|------|---------|----------|
| 01 | `01_launch_and_navigate.py` | The lifecycle: Playwright → Browser → Page | `sync_playwright()`, `chromium.launch()`, `new_page()`, `page.goto()`, `page.screenshot()` |
| 02 | `02_locators.py` | Locators — how you point at elements | `get_by_role`, `get_by_text`, `get_by_label`, `page.locator(css)`, chaining, `.count()`, `.nth()` |
| 03 | `03_interactions.py` | Clicking & navigating; an SPA-render gotcha | `.click()`, link navigation, `page.go_back()`/`go_forward()`, `page.keyboard.press()` |
| 04 | `04_forms_and_login.py` | Filling and submitting a form | `get_by_label().fill()`, reading a result banner |
| 05 | `05_waiting_and_assertions.py` | **Auto-waiting** + web-first assertions | `expect(locator).to_be_visible()`, `to_have_text()` — and the *absence* of any `sleep()` |
| 06 | `06_data_extraction.py` | Scraping a table into structured data | iterating `locator.nth(i)`, `all_text_contents()`, writing JSON |

**The single most important idea** is in script 05: Playwright *auto-waits*. Actions
wait for elements to be ready, and `expect(...)` assertions retry until the page
reaches the expected state. That's why you'll never see a `time.sleep()` here.

## Bonus tools worth knowing

- **Codegen** — record your clicks and have Playwright write the script for you:
  ```bash
  playwright codegen https://playwright.dev
  ```
- **`slow_mo`** — slow every action down so you can follow along (pair with `HEADED=1`):
  ```python
  browser = p.chromium.launch(headless=False, slow_mo=1000)  # 1s between actions
  ```
- **Trace viewer** — record a trace and step through it with a timeline + DOM
  snapshots. See the Playwright docs for `context.tracing.start(...)`.

## Sync vs async

These scripts use the **synchronous** API (`playwright.sync_api`) — it reads like
ordinary top-to-bottom code, which is best for learning. Playwright also offers an
**async** API (`playwright.async_api`, `await page.goto(...)`) for when you're inside
an asyncio app or driving many pages concurrently. The concepts are identical; only
the `await`s differ.
