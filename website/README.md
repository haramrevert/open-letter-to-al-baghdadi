# Website version of the refutation

`dist/index.html` is the whole site in one offline file: the 24 rulings as index, one entry per claim, the letter side by side, and reference pages.

- Baseline: `../annotated-letter` (commit 80306e6, 223 notes). The build only reads it. Do not edit it for the website.
- `content/topics.py`: topics, claims, verdicts and which baseline notes belong to each claim. The build stops if a note is missing or used twice.
- `content/jihad.py`: the merged topic. It takes passages from the baseline word for word and drops repeats.
- `python3 check_merge.py [-v]`: checks that no Arabic quotation or book link was lost in the merge; `-v` lists the sentences left out.
- `python3 build_site.py`: writes `dist/index.html` and reports dead links and any baseline book link missing from the site.

Merged so far: jihad. The other topics are grouped by claim and still hold the original notes.
