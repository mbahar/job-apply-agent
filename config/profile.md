# Candidate profile and standing instructions

Fill in every `{{PLACEHOLDER}}`. The daily run reads this file first and treats it as the source of truth. Anything left blank becomes a guess, and every guess is listed in the report.

---

## 1. Identity and contact

| Field | Value |
|---|---|
| Legal first name | {{FIRST_NAME}} |
| Legal last name | {{LAST_NAME}} |
| Preferred first name on forms | {{PREFERRED_NAME — or "same as legal"}} |
| Email for applications | {{EMAIL}} |
| Phone | {{PHONE, e.g. (555) 123-4567}} — country {{United States +1}} |
| City, state, ZIP, country | {{CITY}}, {{STATE}}, {{ZIP}}, {{COUNTRY}} |
| Street address (only when a form requires it) | {{STREET_ADDRESS}} |
| LinkedIn URL | {{https://www.linkedin.com/in/...}} |
| Website / GitHub / portfolio | {{optional}} |
| Pronouns (only if a form requires them) | {{optional}} |

## 2. Current role and background

| Field | Value |
|---|---|
| Current company | {{CURRENT_COMPANY}} |
| Current title | {{CURRENT_TITLE}} |
| Education | {{SCHOOL}}, {{DEGREE}}, {{FIELD}}, {{START_YEAR}}–{{END_YEAR}} |
| Years of people management | {{e.g. 6}} |
| Former employers to watch for ("have you worked here before?") | {{list}} |

### Career facts the run may use in cover notes and essays

List only true, checkable facts. The run will not use anything that is not here or on the CV.

- {{e.g. "At Acme (2021–2024) led the payments platform; grew volume from $X to $Y."}}
- {{...}}
- Things the run must NOT claim: {{e.g. "no direct cybersecurity product ownership", "no healthcare background"}}

## 3. CV files

| Track | Drive file name | Drive file ID | Notes |
|---|---|---|---|
| {{Track A, e.g. Product}} | {{Name_CV_PM.pdf}} | {{FILE_ID}} | Current |
| {{Track B, e.g. Engineering management}} | {{Name_CV_EM.pdf}} | {{FILE_ID}} | Current |
| Stale versions (never upload) | {{names / IDs}} | | |

Drive folder for job-search files: {{FOLDER_ID}}

If a form asks for past job titles on Track B, use these titles: {{optional title mapping per track}}

## 4. Standing form answers

| Question | Answer |
|---|---|
| Legally authorized to work in {{COUNTRY}} | {{Yes/No}} |
| Require sponsorship now or in future | {{Yes/No}} |
| Citizenship / permanent residency / export-control "U.S. person" | {{Leave blank to send these roles to the owner, or give the exact answer the owner wants used}} |
| 18 or older | Yes |
| Willing to relocate | {{e.g. "Yes, anywhere in California"}} |
| Hybrid / in-office days | {{e.g. "Yes, up to 4 days a week within relocation area"}} |
| Travel | {{e.g. "Yes, up to quarterly"}} |
| Salary expectation | {{e.g. "Top of the posted band; with no band, one number at the top of the estimate"}} |
| Notice period / start date | {{e.g. "Two weeks"}} |
| How did you hear about us | {{e.g. "The source where the role was found; LinkedIn otherwise"}} |
| Arbitration agreements, privacy acknowledgments | {{accept / ask}} |
| Voluntary EEO self-identification (gender, race, veteran, disability, orientation) | {{e.g. "Decline every one; choose the 'I don't wish to answer' option when required"}} |
| Demographic-data consent checkbox that a form makes required | {{check / leave role for owner}} |
| SMS and marketing opt-ins | {{No}} |
| Optional AI-interview, recording or note-taker consents | {{opt in / opt out}} |
| "May we consider you for other roles?" | {{Yes/No}} |
| Restrictive agreements (non-compete) | {{None}} |
| Relatives at the company / government-official referral | {{No}} |
| Anything else | Best guess, submit, and list it in the report as a guess. |

## 5. Screening rules

**Target tracks and titles**

- Track A: {{e.g. Principal / Staff / Lead / Group Product Manager; Director / Head / VP of Product at companies under ~200 people; Founding PM}}
- Track B: {{e.g. Engineering Manager, Senior EM, Director/Head of Engineering at startups}}
- Mix target: {{e.g. "At least two or three startup Director/Head roles per run when they exist"}}

**Hard filters (fail any one = screened out)**

- Location: {{e.g. "Remote within the US, or on-site/hybrid anywhere in California"}}
- Base pay floor: {{e.g. $200,000}}. A range topping out at or below the floor is out. No posted range is not a rejection.
- Excluded employers (including subsidiaries): {{list}}
- Excluded industries: {{e.g. gambling, alcohol, tobacco ...}}
- Excluded disciplines: {{e.g. program/project management, product marketing, product ops, design, IT/business systems}}

**Flags for the report, not filters:** {{e.g. "culture risk: political or cutthroat cultures"}}

**Companies already in process (never apply):** {{list with role}}

**Per-company application caps:** {{e.g. "Company X: 2 applications per 60 days"}}

## 6. Tracker, report and notifications

| Setting | Value |
|---|---|
| Tracker Google Sheet name | {{Job Search Tracker}} |
| Tracker file ID | {{SHEET_ID}} |
| Report email to | {{EMAIL}} |
| Report must be sent from | {{the owner's own Gmail via the browser, or a connector account}} |
| Phone notification | {{yes for runs with results / never}} |

## 7. Browser

| Setting | Value |
|---|---|
| Primary browser (always-on machine) | {{name and deviceId}} |
| Fallback browser | {{name and deviceId, or "none — report instead"}} |
| Signed in to Google as | {{account}} |
| Cleanup rule | {{e.g. "close the window the run opened, never quit the browser"}} |

## 8. Standing instructions log

Record new instructions here with the date, newest last, so future runs follow them. Examples of the kind of rule that belongs here:

- {{YYYY-MM-DD: "No queuing: every role that passes screening is applied to in the same run."}}
- {{YYYY-MM-DD: "No limit on applications per run."}}
- {{YYYY-MM-DD: "Never create copies of the tracker."}}
