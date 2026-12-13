# How young can you get a grant?

A 50-state map (plus DC) of the youngest age at which a young person can sign a grant agreement that binds them, and the conditions around it. It was made for the Grantmaking 50x hackathon to help funders reach teenage applicants without legal guesswork.

## What it shows

- **Interactive map and picker:** pick a state to see its age of majority, its routes to a binding agreement, its bank-account rule, UTMA hand-over age, nonprofit director rules and a link to each statute read.
- **Charts:** how many states allow a binding agreement at each age, and which conditions they attach.
- **Letter generator:** a draft letter to a state legislator asking for a specific, one-line statutory change. It starts out addressed to the chair of the committee that handles contract law in each chamber, with their official contact details (`docs/legislators.json`, read from legislature sites on December 13, 2026; many chairs change in January 2027), and can add how many other states already do what the letter asks.
- **Federal overlays:** the [kiddie tax](https://www.irs.gov/taxtopics/tc553), the [private-foundation rules on grants to individuals](https://www.law.cornell.edu/uscode/text/26/4945) and [COPPA](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-C/part-312) for under-13s.

The headline: a young person can sign a binding grant agreement at any age in 7 states, from 14 with court approval in California, at 16 in 24 states, at 17 in Wyoming and only at 18 in the other 18. Idaho, Montana, North Dakota, Oklahoma and South Dakota could make youth grant agreements binding with a one-line statute.

## What the changes could unlock

A rough estimate, not a forecast: if every state let 14- to 17-year-olds sign their own project grant agreements with a parent’s consent, about $5.3 million a year more might reach them, with a range of $180,000 to $85 million. Only the population figures (Census Bureau, July 1, 2024) are measured; the share of young people with fundable projects, the share funded, the average grant and the share of the shortfall caused by state law are assumptions, set out on the map page and in `build/unlock.py`. State law is probably a smaller lever than funders’ own age rules.

## The caveat that matters most

No state bars paying a minor through a parent or a UTMA custodian. The law is not a hard blocker. What varies is how young someone can receive and control the money themselves, and sign an agreement they can’t undo. Funder terms, payment platforms and school-board policy often require 18+ regardless of state law.

This is research, not legal advice. Statutes change; check currency before relying on any row.

## Call for legal reviewers

I built this map quickly from statute text, and it needs people who read law to check it. If you’re a lawyer, a law student, a law librarian or anyone at home in state codes, your help would make it trustworthy.

Ways to help:

- **Check a state you know:** compare its file in `research/` with the statutes it links, and say what’s wrong, missing or out of date.
- **Fill a known gap:** start with the gaps listed under “Method and confidence”, or any field rated “medium” or “low”.
- **Flag what I missed:** a court-approval route, an emancipation rule, a banking rule or a recent amendment that changes a state’s youngest age.

To send a correction, [open a legal review issue](https://github.com/donjguido/50-state-map-of-the-youngest-age-to-receive-grant-money/issues/new?template=legal-review.md), or open a pull request that edits the state’s JSON file. Please include the statute or case, its pinpoint, and a link to the page you read.

### Verified by a human

Each state shows a “Verified by a human” mark once a person has checked its entry and confirmed it. To confirm a state, use the “Confirm it on GitHub” link on that state, or [open a confirmation](https://github.com/donjguido/50-state-map-of-the-youngest-age-to-receive-grant-money/issues/new?template=confirm-state.md), and say who you are, your background, the statutes you checked and whether the entry is right. After reading it, the maintainer flips the switch in `docs/verified.json`. Your name appears on the map only if you say it may.

## Repository layout

| Path | What it is |
|---|---|
| `docs/` | The map page (`index.html`), the data it reads, `verified.json`, which records which states a person has confirmed, and `legislators.json`, the committee chairs and their official contact details. Static: no build step, no server code. |
| `research/` | One JSON file per jurisdiction with the statute text summarized, citations, links and a confidence rating, plus `SPEC.md`, the research brief each file follows. |
| `build/derive.py` | Turns `research/*.json` into `build/rows.json`: the youngest binding age, routes and the welcome score. |
| `build/unlock.py` | Builds `docs/unlock.json`, the rough per-state estimate of money a law change could unlock. |
| `build/xlsx.py` | Builds the workbook from `rows.json`, `federal.json` and `method.txt`. Needs `openpyxl`. |
| `build/method.txt` | How to read the data, the scoring weights, confidence levels and known gaps. |
| `Youth-grant-age-map-50-states.xlsx` | The workbook with a state drop-down, the full table, federal overlays and method. |

## Viewing it

The page loads its data with `fetch`, so open it through a local server, not straight from the file:

```
cd docs
python3 -m http.server 8000
```

Then open http://localhost:8000. If the repository is made public, GitHub Pages can serve it from the `docs/` folder.

## Rebuilding

```
python3 build/derive.py
python3 build/xlsx.py
```

## Method and confidence

Research was done on December 13, 2026, by reading state code pages: official legislature sites first, then law.justia.com, FindLaw, LII or similar statute pages. Every link in the data is a page that was opened and read. “High” means statute text read; “medium” means partial text or an official guide; “low” means not verified, with the link left blank. Each state’s overall confidence is the lowest of its five main fields.

Known gaps: LLC rules were not researched. Contract-exception lists are incomplete for WI, WV and WY. The California nonprofit director rule, the Mississippi nonprofit act, and the DC and Wyoming bank statutes were not verified. Louisiana’s UTMA age of 22 and Mississippi’s of 18 come from the text read but are unusual, so verify them first.

The welcome score’s weights are judgment calls, set out in `build/method.txt`. Change them and the middle of the ranking moves; the top and bottom stay put.
