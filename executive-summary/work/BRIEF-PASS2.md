# Pass 2: translations by meaning, and exact page links

The person's project-wide rule (their words): "be careful with your translation and accurately translate the meaning rather than a direct word for word translation."
Also: link every book quote to its exact Shamela page.

You own ONE file (named in your prompt). Edit it in place; touch no other file. /mnt/project-files is a network mount: re-read your file ~10 s after writing.

## A. Translations
For every English rendering of Arabic in your file (translation lines under quotes, glosses in table cells, translations of the letter's own Arabic):
- Re-read the Arabic and render the MEANING in natural English, not word for word. Keep precision and keep it unsoftened (ḍarb = beating, ijbār = forcing). Keep real ambiguity ambiguous.
- Typical faults (see /mnt/project-files/classical-quotes/work/translation-fixes.md for worked examples): «لم ... إلا» double negatives rendered literally; dropped restriction of «إنما»; «ينبغي» (usually "should", sometimes "must" in fiqh: judge by context); «ابتداءً» ("on its own initiative / unprovoked", not "initially"); «فلعله» (= "it is likely that", not "perhaps he"); narrator-grading terms (ثقة، صدوق، لين، منكر الحديث: give the technical sense); «ضرب العنق» = beheading/execution by the sword, not "striking the neck"; «وجه» = "a valid reading/view"; «قيل» = "a reported view"; «الأصح/الأظهر/المذهب» = the school's layer terms, explained once; untranslated last sentences of a cut.
- Keep the bold shāhid matched in both languages. Do not alter the Arabic.
- Keep a list of every change: quote id, old English, new English, reason (one line).

## B. Page links
Every quotation from a book must carry a link to its exact page: shamela.ws/book/<id>/<n>. Where your file says "page link pending" or gives only a book link or an OpenITI path:
- Book id: from the OpenITI filename (…Shamela00NNNNN… → NNNNN) or `q.py meta`. Check the edition matches.
- Page id: shamela URLs use a running page number <n>, not vol/page. Find it by fetching pages with curl (`curl -s https://shamela.ws/book/<id>/<n> | sed 's/<[^>]*>//g'`), reading the printed volume/page label on the page, and narrowing by bisection. Then confirm that a distinctive phrase of the quote (strip harakat) is on that page; if the quote spans two pages, link both.
- WebSearch with an exact Arabic phrase plus "shamela.ws" is a fallback.
- If no page can be confirmed, leave "page link pending" and list it.
Keep request volume polite (no parallel bursts; brief sleeps).

## Return
Append to the end of your file a section "## Pass 2 log (translations by meaning, page links)" with the change list and the links still pending. Re-run `python3 /home/user/tools/q.py verify <your file>` (from /home/user/oiti) and report the score. Return a summary under 150 words.
