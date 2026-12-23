# Agent 4 (oversight) instructions

Read BRIEF.md first. Agents 1-3 and a "missing points" agent are done:
- 01-items.json (5,469 items) / 01-items.md (anomalies)
- 02-sources-<SUB>.json (12 files; Agent 2 source checks)
- 03-application-<SUB>.json (12 files; Agent 3 issues with proposed_change) and 03-hadith-<SUB>.json
- 05-missing-points.md
Work only in your private scratch folder /home/user/w4-<ROLE>/. Read every page you rely on with `python3 shc.py page <book> <page>`. Make NO edits to the page, json or reports.

Your job is to catch what Agents 2 and 3 got wrong or missed. Agents sometimes overstate, misread pages, contradict one another (e.g. Agent 2 said Bidāya 5/292 lacked a quote; Agent 3 re-read it and found it there), or propose wording that introduces new errors (softening, apologetics, unsupported claims, wrong voice). The person's rules: every book quote linked to its exact page; translate for meaning (check word by word, then the whole sentence); classical words defined by classical lexicons, not modern usage; flag when a quote belongs to another scholar the author quotes and the author's own view differs; no edits before approval.
