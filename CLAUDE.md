# Claude instructions

Read `AGENTS.md` first: it decides the mode (setup, daily run, report only, backlog only), and points to `SKILL.md` for the full routine.

Claude-specific notes:

- In claude.ai or a cloud scheduled task, run the scripts in the workspace shell. Use the browser named in `config/profile.md` (Claude in Chrome or the built-in browser) for forms, the tracker and Gmail. Copy CVs and cover-letter PDFs to `/mnt/user-data/outputs/` before uploading them through the browser.
- Load the browser tools in one ToolSearch call before the first browser step, and close the tabs the run opened at the end.
- In an unattended scheduled run, nobody reads the chat. The report email and one phone notification are how results reach the owner.
- In Claude Code, run `claude -p "Run the job-search-autopilot skill in daily-run mode"` from this directory, or install the folder as a skill.
