# Job Search Autopilot (Claude skill template)

A Claude skill that runs a daily job search from start to finish. It searches employer job boards (Greenhouse, Ashby, Lever, Workable), VC portfolio job boards and LinkedIn; screens roles against your rules; applies on the employer's own site with a tailored cover note; records every role in a Google Sheet tracker; and emails you one report.

It was built for senior product-management and engineering-management searches, but the titles, filters and sources are all configurable.

## Setup

1. Fill in every `{{PLACEHOLDER}}` in `config/profile.md` (your details, standing form answers, CV file IDs, screening rules, tracker sheet and browser).
2. Prune or extend `config/sources.md`.
3. Edit the target-title patterns in `scripts/common.py`.
4. Create a Google Sheet with `templates/tracker_header.csv` as the header row and put its ID in the profile.
5. Zip the folder (or use the `.skill` package), add it as a skill in Claude, do one supervised run, then schedule it.

See `SKILL.md` for the full daily routine.

## Safety limits built in

The skill never creates accounts on job sites, never signs in or enters emailed codes, never solves CAPTCHAs, never answers citizenship or export-control questions unless you provide the answer, and never falsely certifies that an application was written without AI. Roles that hit one of these limits are listed in the report for you to finish yourself.

## Requirements

Claude with a browser tool signed in to your Google account (for applying, the tracker and the report email), Google Drive access, and Python 3 with `requests`, `aiohttp` and `reportlab` for the scripts.

## License

MIT
