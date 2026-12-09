# Tracker and report

## Tracker columns (keep this order)

`Date Found | Company | Role | Location | Base Comp | Verdict | Status | Applied On | Next Step | Link | Notes | Last Updated | Source | Who made the action`

- **Date Found:** YYYY-MM-DD the role first appeared.
- **Verdict:** "Queued" (passed the screen) or "Screened out".
- **Status** (Queued rows only): New, Applied, Not applied, Filled, awaiting code, Closed, Interviewing, Offer, Rejected, Withdrawn. Nothing that passes screening should be left at New at the end of a run.
- **Applied On:** YYYY-MM-DD, only when Status = Applied.
- **Next Step:** what the owner must do, naming the exact missing item ("Apply yourself if interested: the form asks for citizenship status"). Use "Retry next run: <reason>" only for blockers that can change (form failure, browser outage, unfinished run).
- **Link:** the employer's own posting URL, preferred over aggregators.
- **Notes:** start with "Track: <A/B>." then the date source ("Greenhouse first_published 2026-01-15"), what happened ("Confirmation page seen"), guessed answers and fit risks.
- **Source:** where the role was found.
- **Who made the action:** for example "Claude (scheduled run)".
- **One company per row.** Several roles at the same company may share a row only when they share a blocker (for example, a Workday portal).

## Writing to the Google Sheet from a browser

The Drive connector can download the sheet but usually cannot edit it. Write through the browser signed in to the owner's Google account:

1. Re-download the sheet as CSV immediately before writing, to find the true last row and the row numbers of backlog rows.
2. Open the sheet. Click the Name Box (top-left cell reference; take a screenshot to find it), type the target cell (for example `A1500` or `I1200`), and press Enter.
3. Put tab-separated rows on the clipboard with `navigator.clipboard.writeText(tsv)` in `javascript_tool`, then press Cmd+V (Ctrl+V on Windows).
4. Rules: typing a Tab character into a cell does not move to the next cell, so always paste. No value may start with `=`, `+` or `-`, and no cell may contain a tab or newline. A filter on the sheet is fine for appending below the last row, but **before pasting over existing rows, confirm none of them is hidden by the filter** (row numbers must be contiguous in the screenshot).
5. To update backlog rows in place, paste a contiguous block (for example `I1200:L1230`) that re-pastes unchanged rows with their current values.
6. Re-download the sheet and diff it against the pre-write copy: confirm the new rows are present and that only the intended rows changed.
7. If Google shows a sign-in or "Verify it's you" page, do not sign in. Put the rows in the report under "Tracker rows not written (sign-in needed)".
8. Never create a copy of the tracker or a substitute file.

## Report email

Send once, after all applications, from the account the profile names. When sending through Gmail in the browser:

1. Open `https://mail.google.com/mail/u/0/?view=cm&fs=1&to=<email>&su=<URL-encoded subject>` and confirm the page title shows the right account.
2. Gmail enforces Trusted Types. In `javascript_tool`:

   ```js
   window.__pol = trustedTypes.createPolicy('cc'+Date.now(), {createHTML: s => s});
   const b = document.querySelector('div[aria-label="Message Body"][contenteditable=true]');
   b.focus(); b.innerHTML = window.__pol.createHTML(HTML);
   b.dispatchEvent(new Event('input', {bubbles: true}));
   ```

3. Take a screenshot to confirm the rendered body and "Draft saved", click Send, and confirm the "Message sent" toast.

**Subject:** `<N applied> of <M eligible> applied — <company names>`.

**Body (HTML, inline CSS only, table layout, max width about 640px, no images, neutral palette with one accent colour):**

1. One opening paragraph: how many applied and confirmed, by track, the backlog outcome, and a tracker link with the row range.
2. **APPLIED (n):** one card per role. Card = a full-width status row using the `bgcolor` attribute (`<td bgcolor="#2e7d4f">APPLIED — confirmation received · PM</td>`), the company and title as a link to the posting, location and pay on one line, and one or two sentences on what the owner should know (fit, risks, culture read, prior applications at that company).
3. **NOT APPLIED — waiting for you (n):** one card per role with the exact blocker and the direct link.
4. Account-portal roles: a compact list (company, titles, location, link).
5. Backlog outcome.
6. Answers that were guesses.
7. Things forms revealed that postings hid (application caps, citizenship questions, missing cover-letter fields).
8. A short restatement of the standing answers used.
9. Sources swept, and sources skipped or failed, in one line.
10. Tracker and folder links again.

If a run applies to nothing, send a two-line email. If the run is scheduled, also send a phone notification whose first sentence is the headline ("12 of 40 applied today: ...") and whose remainder says what needs the owner.
