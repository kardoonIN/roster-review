# Roster Review

Can a warning help someone spot a changed student ID without stopping a valid import? This browser study compares manual review with assisted review using fictional records. It measures time and mistakes across 16 decisions. It cannot check real spreadsheets or establish that a warning improves performance by itself.

## Try it

Download the repository ZIP, extract it and open **Review.html**. Choose order A for a solo walkthrough. Try practice, then compare the ID for each seat with its original and any approved change. For example, if 007 becomes 7 without approval, stop the import. Check your missed changes at the end.

Open **Analyze.html** to read saved JSON summaries. See the [quick start](QUICKSTART.md) for accessible display settings, study order and device checks. Keep exports private. Never post participant records in issues.

## Contribute

For a reproducible report include the browser, viewport, study order, layout, fictional input and expected decision. Suggestions for keyboard and screen-reader access are welcome. This is an experimental snapshot with no demonstrated adoption.

From this directory, with Python 3 and Chromium installed on Linux, run

    python -m pip install playwright
    CHROME=/usr/bin/chromium python verify_access.py

Expect three passes at 320, 390 and 1280 pixels. The test checks simulated workflows, not human performance. MIT licensed.
