# Brief: Mohammed's own recorded acts against each ruling of the Open Letter to al-Baghdadi

## The person's ask (voice, 2026-12-19)
"Point 13, they said it is forbidden in Islam to force people to convert. However, we know that Muhammad himself forced people to convert. For instance Abu Sufyan, or he sent Khalid ibn al-Walid to a tribe and gave them 3 days to convert; if they did not convert they should be fought. So take everything Muhammad did and compare it to this letter."
Later rule (person): every book quote must LINK to the exact page of that book, and to the specific quote.

## What to produce
For every ruling in your assigned range: Mohammed's own recorded acts and orders (sira, maghazi, hadith) that bear on it, BOTH those that contradict the letter AND those that support it. The person wants the truth by the tradition's own standards (ilzam), not a one-sided brief. Where the person's own example turns out weaker or different than they think, say so plainly.

Use the islamic-critical-scholarship skill: read /root/.claude/skills/synced/bc5d4a20-290f-4522-8b77-47ff4ac705d6_f5d40e50-5e3a-4290-a508-198ea74e1d48/islamic-critical-scholarship/SKILL.md sections 3, 5, 6 first and follow them (accuracy floor, voice, sources). Extract q.py from it with the awk line given there.

## Entry format (one per event)
### <n>. <plain title of the event>
- **Letter ruling touched:** point number(s) of the 24-point summary and/or body section, with the letter's words (English; Arabic only where it differs in force).
- **What the source records:** the Arabic shahid (exact text from the page, shahid in bold) + English translation BY MEANING (person's rule: accurate meaning, not word for word; idioms rendered as they read in English). Each quote is followed by its link.
- **Chain and grade:** collection and number (al-Bukhari: Fath number plus al-Bugha number where they differ); who in the chain; grade with the critic named (al-Albani, Shu'ayb al-Arna'ut, al-Tirmidhi himself, Ibn Hajar, etc.) and the opposing grade if any. For Ibn Ishaq: name his informant (haddathani X / unnamed / no isnad). Flag hedges (za'amu, balaghani).
- **How the jurists read it:** where the schools cite the event (e.g. the Mughni using it as proof), and the best reply a defender of the letter would give, read from a book, not invented (if constructed, say "constructed").
- **Bearing:** contradicts the letter / supports the letter / mixed, in one sentence.

End your file with: a summary table (Event | Source and number | Grade (critic) | Letter point | Bearing); a "Sources" list of every URL; a "Not verified" list (anything you could not read on a page is left OUT of entries and listed here).

## Links (person's rule)
Every quotation links to the exact Shamela page that holds it, with a text fragment pointing at the quote:
`https://shamela.ws/book/<book>/<page>#:~:text=<percent-encoded exact run of 3-8 words copied from that page's HTML>`
Fetch the page with `curl -s https://shamela.ws/book/<book>/<page>` (shamela.ws works from the shell, no WebFetch quota needed), copy the run of words EXACTLY as it appears in the HTML (with its vowels), and percent-encode it (python3 -c 'import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))' "..."). Check the run appears exactly once in the page's text. If a quote comes only from an OpenITI file, still find its Shamela page (the file name's Shamela id + search) and link it; if impossible, write "page link pending" and list it under Not verified.
Useful Shamela book ids already used in the project: Ibn Hisham al-Sira 23833; Bukhari (Bugha numbering) 735; Abu Dawud (Arna'ut ed.) 117359; Ibn Sa'd al-Tabaqat 1686; al-Mughni 8463; Tabari tafsir 43. Find others by search (WebSearch "<exact Arabic phrase> shamela.ws") or the Shamela site.

## Project work to REUSE (cite, do not redo; do not contradict without saying why)
- /mnt/project-files/audit/Letter_to_Baghdadi_audit.md Part C (line ~661 on: Badr captives, Mecca execution list, Ka'b, Abu Rafi', Asma', Kinana, Banu al-Mustaliq, freeing slaves, etc.) and Finding 1 (jihad), Finding 2 (prisoners), Finding 10 (slavery). Review corrections: /mnt/project-files/audit/review-parts-D-E-F.md.
- /mnt/project-files/executive-summary/executive-summary-24-points.md: one section per point (Point 1 ... Point 24) and section 13A (schools on forced conversion); review-executive-summary.md governs where they differ.
- /mnt/project-files/asbab-al-nuzul/asbab-al-nuzul-findings.md (verse occasions; 2:256 dating).
- /mnt/project-files/classical-quotes/classical-quotes-audit.md.
- The letter: English /mnt/project-files/annotated-letter/source/en_text.md (24-point summary under "@section summary", body sections "@section s1".."s24"); Arabic /mnt/project-files/annotated-letter/source/ar/p01-11.txt ... p34-44.txt.
Where an event is already fully sourced there, you may re-use its quotation and link (re-check the link on the page and add the text fragment) and say "from audit Part C".

## Voice
Mohammed by name; no "the Prophet", no blessing formulas, no honorifics; "the Qur'an says"; no em dashes; "sahih" is a grade by a named critic. Plain, exact, unsoftened translation (darb = beating, ijbar = forcing). Arabic inside quotations is never altered (it may contain formulas; leave them).

## Mechanics
- Network: shamela.ws, github.com (OpenITI), archive.org reachable; WebFetch is rate-limited (~100/hour shared by all agents), so prefer curl for Shamela pages. OpenITI: `git clone --depth 1 --filter=blob:none --sparse https://github.com/OpenITI/0300AH` etc. into /home/user/oiti-<yourname>/ (your own dir).
- /mnt/project-files is a network share: write only your own output file, use full paths, never search the whole tree, re-read your file ~10 s after writing to confirm it saved.
- Return a summary under 300 words: the strongest contradicting and supporting precedents, and anything that corrects the person's examples.
