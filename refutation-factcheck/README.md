# Four-stage fact-check of the refutation (20 Dec 2026)

The annotated side-by-side page (the "end product") was checked in four stages:

1. Agent 1 extracted every item on the page: 5,469 (1,082 quotes, 429 letter quotes, 1,412 citations, 486 Arabic terms, 1,764 claims, 296 verdicts). `work/01-items.json`
2. Agent 2 (12 workers) checked every quote, citation and claim against the original source, read on the exact page. `work/02-sources-*.json`
3. Agent 3 (12 workers) checked application in context, speaker (author vs the scholar he quotes), translation, classical lexicons, verdicts and symmetry. `work/03-application-*.json`, hadith data `work/03-hadith-*.json`
4. Agent 4 (5 workers) re-read every serious finding on the page, checked logical consistency across the whole page, and audited coverage. `work/04-*`

An extra agent listed strong points against the letter that the page does not make yet (`work/05-missing-points.md`).

Nothing on the page has been changed. The results for approval:
- `proposed-changes.md`: 429 checked changes, 24 consistency fixes, redline and build fixes
- `minor-changes.md`: 1,225 small link and wording fixes, to approve as a block
- `missing-points.md`: points against the letter not yet on the page
- `pc-check-list.md`: 282 sources that can only be opened from a PC
- `hadith-commentary-plan.md` + `work/04-hadith-merged.json`: commentary links, chapter titles and collectors' remarks for the next step
- `source-cache-manifest.tsv`: the 7,403 source pages read during the check (copies saved on the PC)
