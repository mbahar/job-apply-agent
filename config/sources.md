# Source catalog

Sweep every source marked DAILY on every run and WEEKLY sources once a week (for example, on Mondays). Delete sources that do not fit your field and add your own. In the report, name the sources swept and any that failed or were skipped, in one line.

Access types: **API** is a public JSON endpoint with dates (most reliable). **HTML** is a server-rendered page parsable without a browser. **BROWSER** needs a real browser. **APPLY-BLOCKED** means listings are public but applying there needs an account, so apply on the employer's own board instead.

## 1. Employer applicant-tracking boards (primary source; the only trustworthy dates)

| Cadence | System | Access | Endpoint and date field |
|---|---|---|---|
| DAILY | Greenhouse | API | `boards-api.greenhouse.io/v1/boards/{org}/jobs` — `first_published`; add `/{id}?questions=true` for the form |
| DAILY | Ashby | API | `api.ashbyhq.com/posting-api/job-board/{org}?includeCompensation=true` — `publishedAt`, structured pay. Send a User-Agent header or it returns 403. |
| DAILY | Lever | API | `api.lever.co/v0/postings/{org}?mode=json` — `createdAt` |
| DAILY | Workable | API | `apply.workable.com/api/v3/accounts/{org}/jobs` — `published_on` |
| WEEKLY | Workday, iCIMS, Taleo, Eightfold, SuccessFactors, Phenom | BROWSER | Usually require an account; list these roles for the owner. |

**Company list:** grow it every run from Greenhouse, Ashby and Lever links found in the tracker, the VC boards and the aggregators (`scripts/build_slugs.py`). Add employers you specifically want to watch here:

- Greenhouse slugs: {{e.g. stripe, figma, ...}}
- Ashby slugs: {{...}}
- Lever slugs: {{...}}

## 2. VC portfolio job boards (startup and scale-up roles)

Getro-powered boards embed their jobs in `__NEXT_DATA__` (`props.pageProps.initialState.jobs.found`, `createdAt` in epoch seconds) and accept `?q=`. `scripts/getro_sweep.py` covers these:

jobs.accel.com, jobs.generalcatalyst.com, jobs.khoslaventures.com, jobs.insightpartners.com, jobs.thrivecap.com, jobs.menlovc.com, jobs.craftventures.com, jobs.signalfire.com, jobs.svangel.com, jobs.techstars.com, jobs.luxcapital.com, jobs.greycroft.com, jobs.lererhippeau.com, jobs.firstmark.com, jobs.sapphireventures.com, jobs.scalevp.com, jobs.8vc.com, jobs.nyca.com, jobs.ggvc.com, jobs.dcvc.com, jobs.primary.vc, jobs.trueventures.com, jobs.headline.com, jobs.summitpartners.com, plus regional boards near you: {{e.g. jobs.upfront.com, jobs.m13.co}}

| Cadence | Board | Access |
|---|---|---|
| DAILY | a16z (jobs.a16z.com/jobs?q=) | HTML, embedded data with `posted_at` |
| DAILY | Sequoia, Lightspeed, Bessemer, First Round, Kleiner Perkins, Felicis, Greylock | BROWSER (client-rendered) |

## 3. Aggregators and startup boards

| Cadence | Source | Access and notes |
|---|---|---|
| DAILY | LinkedIn guest search: `linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search?keywords=...&location=...&f_TPR=r172800&start=0` | HTML from the cloud, no sign-in; `scripts/linkedin_guest.py`. Read-only. |
| DAILY | LinkedIn saved searches in the owner's signed-in browser: {{paste URLs}} | BROWSER, read-only. `get_page_text` may be blocked; read `document.body.innerText` while scrolling, because the list renders a few cards at a time. |
| DAILY | Wellfound role pages (`/role/r/{role}`, `/role/l/{role}/{city}`) | `__NEXT_DATA__` apolloState; often 403 from the cloud, so use the browser. APPLY-BLOCKED. |
| DAILY | Built In (national, remote, city sites) | HTML; dates unreliable. APPLY-BLOCKED. |
| DAILY | Y Combinator jobs (`ycombinator.com/jobs/role/product-manager`, `/engineering-manager`, location variants) | HTML (Inertia `data-page` JSON); relative ages only. |
| DAILY | Gmail job-alert emails from the last two days | Gmail search; verify each on the employer's board. |
| WEEKLY | Welcome to the Jungle, Remote Rocketship, TrueUp, Lenny's Jobs, Mind the Product, Levels.fyi | Mixed HTML/BROWSER |
| MONTHLY | Hacker News "Ask HN: Who is hiring?" (find via `hacker-news.firebaseio.com/v0/user/whoishiring.json`) | API; read comments all month. |
| CROSS-CHECK | Indeed, Glassdoor, Dice | Dates and relevance unreliable; never apply there. |

## 4. Notes from experience

- The Greenhouse/Ashby/Lever sweep plus the Getro boards produce the most volume with real dates.
- Many LinkedIn "new" listings at large companies point to Workday or similar portals that need an account. Record them for the owner in one row per company rather than spending run time on them.
- Smaller companies often show pay on Wellfound or Ashby that the LinkedIn listing hides.
