# Roster Review 6

Open **Review.html** in a browser. For a private local server on a computer with Python, run this command in the extracted folder.

    python -m http.server 3000 --bind 127.0.0.1

Open http://127.0.0.1:3000/Review.html on that computer. Keep exports outside the served folder. Close the server with Ctrl+C.

## Read comfortably

Open **Display** on any page for larger text and high contrast. Choose **Match rows by seat** before beginning if following reordered rows is difficult. Both IDs appear together with their original record positions. The setting stays fixed through both rounds and resets when the session is cleared. Display preferences stay on the current page only.

Use Tab and Shift+Tab to move, Space to toggle a box, arrow keys to choose an order, Enter to activate a button and Escape to leave a dialog. Try practice before the timed lists. Breaks between lists are untimed. Changing settings or switching apps during a list affects the measured time.

## Review and analysis

After 16 decisions expand **Review missed changes and extra stops** to see any mistakes. Saving is optional. Clearing the page does not delete an exported file.

Open **Analyze.html**. Choose all the session files together or paste the original compact JSON exports one per line. Only use study data. Clipboard managers may retain copies. Clear removes pasted input and results from the page.

Matched rows can change the difficulty. The analyzer rejects batches combining layouts. For the eight-person pilot choose a consistent layout, offer the same practice and use two sessions each in orders A through D. The default export stays compatible with earlier files. A matched export adds a layout field and needs this analyzer. Do not combine results from different app editions.

**Device.html** runs fictional compatibility checks over HTTP.

## Verification

The developer tests use Python Playwright. Run verify_access.py for the display controls, matched layout, error explanations, mixed-batch rejection and paste fallback. The default browser is Chromium. Set ENGINES=webkit for Playwright WebKit. When Playwright's WebKit offline switch prevents local file reads the analyzer test blocks network requests with routing instead.
