# Shortlist from the second Dec 23 screen: non-Western, Global South and women's voices

Status: proposed. On the author's "Count and screen" (Dec 23, 2026). Nothing here is collected or extracted. The rules applied are the draft selection rules (SOURCE-SELECTION.proposed.md, unsigned). The hit-by-hit screen is SCREEN-2026-12-23b.md; the count it answers is results/DEMOGRAPHIC_SPREAD.md.

## The answer

Every commentator group is at draft rule 6's cap of 8, and draft rule 14 drops a source only when it fails rules 1 to 4, which none of the 40 does. So **under the draft rules as written, a swap is not available: the only way in is a higher cap** (or a change to rule 14). That is the author's call when signing the rules.

Five candidates pass every draft rule that can be checked now and sit in an approved stream, and a sixth (Mitchell's own newsletter post) needs a screen of its own. Four add a base outside North America and Europe.

| # | candidate | base | stream | Q | group | gender entry | to check before collecting |
|---|---|---|---|---|---|---|---|
| 1 | Mohamed El Louadi and Emna Ben Romdhane, "Will Humanity Be Rendered Obsolete by AI?" (arXiv, Oct 2025) | Tunisia | 2 labeled preprint (HTML) | 1,2,4 | B or E | kept in the private working repository | none found; it criticizes B7 and B1 by name, which helps Q4 |
| 2 | Debjani Ghosh (NITI Aayog) with host Nidhi Singh, "India's AI Ambitions and the Road to Viksit Bharat" (Carnegie India podcast, Jul 2, 2026) | India | 3 host transcript | 1,2,3,4 | D or E | kept in the private working repository | the transcript is marked machine-made and possibly wrong, so each quote needs the audio or a corrected text before it counts |
| 3 | Rajeev Sangal, "Why India Needs an AI Vision and Strategy" (IIIT Hyderabad blog, May 22, 2026) | India | 1 institutional site | 1,2,4 | E | kept in the private working repository | none found |
| 4 | Anye Nyamnjoh and Scott Timcke, "The stories shaping Africa's AI future" (University of Cape Town EthicsLab, Jul 23, 2026) | South Africa | 1 institutional site | 1,4 | C or E | kept in the private working repository | rule 5: first published in *Africa Is a Country* (a magazine); the authors' institution's copy is the stream-1 edition |
| 5 | Janet Vertesi, danah boyd, Alex Taylor and Benjamin Shestakofsky, "Reckoning with the Political Economy of AI" (arXiv, Apr 17, 2026) | United States and United Kingdom | 2 labeled preprint (HTML) | 1,3,4 | C or D | kept in the private working repository | partly fills POLITICAL_SPREAD's anti-monopoly gap |
| 6 | Melanie Mitchell, her newsletter post "On AI and 'Jagged Intelligence'" (Jun 9, 2026) | United States | 1 author blog | to screen | C | kept in the private working repository | the screen found the Yale Review edition (magazine, outside the streams, Q 1,3,4); the newsletter post is the stream-1 edition and was not opened |

**Alternates in the streams:** Kumar Sujeet Singh Kanhaiya, India's AI policy critique (Preprints.org, Jun 24, 2026; affiliation and base not stated); Amit Jain, "The State of AI in Africa" (NTU, Singapore, Feb 24, 2026; Q1,2); the AI Now Institute's *Artificial Power* summary (Jun 3, 2025; an organization, so no gender entry; fills the anti-monopoly gap); Kim Piaget and colleagues, "Women and AI: 4 questions" (WEF staff, Jun 18, 2026; genders not checked).

## Held or out, and why

| work | reason |
|---|---|
| UNDP Africa posts (Naab and Nyoni, Sep and Oct 2026) | UN system: would count as one voice with E2 (same organization) |
| Google's Africa blog post (Murito, Feb 2026) | a third Google source (with A6 and C6) breaks draft rule 8 |
| Narayanan and Mitchell, CITP transcript (Apr 2025) | half of it is C1's and C7's voice; Mitchell's own post (#6) is cleaner |
| Fudan, CAICT and CIIS-CAICT governance reports (2026, Chinese) | PDFs (rule 5 until an HTML edition is found), and the two state institutes need a same-government tie to E3 recorded |
| Journal articles and a thesis from Iraq, Argentina, Venezuela, Brazil and the UK (Ahmed, Etcheverry, Miranda Delgado, Mahle, Yilma and Wodajo) | PDFs (rule 5) and outside the four streams as journal articles; each passes rule 2 |
| Guest pieces on another organization's site: Doumba (Gabon, on Brookings), Lemos (Brazil, on WEF), Melatagia Yonta (Cameroon, on AFD), Salehi (on GSMA), Dash (on IMD) | not the author's own or their institution's site, so outside stream 1 as drafted |
| Fei-Fei Li and John Etchemendy, HAI (2019) | rule 4: before the 2023 window |
| NCAER essay, UC Davis series essay, The Compute Rebellion, HASTAC review | rule 3: no named author on the page |
| City, University of London repository PDF; Grupo GEN law blog | not read: the first refused automated fetches, the second failed to load; neither was retried another way |

## What the screen shows about the streams

Of 219 hits, **101 are newspaper, magazine or news-site pages**, outside the four approved streams. That is where most of the non-Western commentary in reach is: signed columns and essays by a Colombian legislator (Alejandro Toro, Bulletin of the Atomic Scientists, Dec 17, 2026), Indian scholars (Chiranjib Sen, The India Forum; Ashutosh Varshney, ThePrint), two Chinese policy figures (Ren Xianliang, People's Tribune; Li Yan of CICIR, Globe), a Tunisian academic in Arabic (Alaa Eddine Hamidi, Al Jazeera Blogs), and writers in Mexico and Brazil (Jorge Gaviño, La Crónica; Igor Freitas Elawar, Le Monde Diplomatique Brasil; Francisco Gaetani and Virgilio Almeida, Valor Econômico). The same holds for women's voices: Sara Goudarzi (the Bulletin's editor; "her" in the publisher's bio) and Mitchell's Yale Review essay are both magazine pages. Their tags are in the screen. **Approving signed op-eds and magazine essays as a stream would open most of this pool**; that is the author's decision, and the streams stay as approved until then.

The generic women's query (`women AI researchers essay future of AI 2026`) mostly found pieces about women in AI, not by women about AI. The four seeded queries, which name women known to write on AI's direction (Mitchell, Whittaker, Fei-Fei Li, Chowdhury and Crawford), found more, but a seeded query reflects whom Claude already knew and is not a sample. Meredith Whittaker's 2026 statements appear only in news coverage and conference summaries; her own text was not found in the streams.

## Sources in other languages: how quotes would be handled

The quote gate (tools/check_quotes.py) confirms a claim by finding its supporting passage on the source page. For a source read in a language other than English:

1. **The passage is kept in the original language,** exactly as on the page, so the gate matches the page itself. The English claim beside it is marked as Claude's translation in the span note.
2. **A second reading checks the translation:** a person who reads the language, or a second model from another family, confirms that the English claim says what the passage says. Until then the claim is "evidence-only", not counted.
3. **The 50-word limit** is counted in the original. For Chinese, which has no spaces, a limit in characters is needed (about 100 characters would be close to 50 English words); this is a draft for the author to set.
4. **Matching** must cope with right-to-left text and with Chinese without word breaks: the gate's whitespace and punctuation handling has to be tested on one such source before it is trusted.
5. **An issuer's own English edition is preferred** where it exists (as for E1 and E3), because then no translation of ours stands between the source and the quote. All six candidates above are in English; only the outside-the-streams pages and the Chinese think-tank reports would need this.

## Settings (to rerun the screen the same way)

**Searches.** Fourteen queries, run Dec 23, 2026 with Claude's web search tool in standard mode, first page of results only, recorded in hits-2026-12-23b.json in rank order: nine for bases and languages (Africa, India and Latin America in English; then Chinese, Hindi, Arabic, Spanish, Portuguese and Swahili), one generic women's query, and four seeded with names, marked as seeded. The Swahili query returned no page in Swahili. The five political candidates still awaiting the author's answer (Ball, Thierer, Stoller, the Institute for Family Studies and Nilekani) were not searched, and none turned up on its own.

**Stage 1, by address** (tools/prescreen.py; the code is the authority): the first screen's classes, plus three new ones:

- **outside the streams:** pages on newspaper, magazine, news-agency and news sites (the host list is in the code). Applied to the first screen too, this moved three of its hits: the Yale Review folio and the AOL copy of Karen Hao's excerpt (both answer one question) and The Nation's open letter, which had been an alternate for B or E. The first screen's picks are unchanged.
- **not read:** set by hand when a page refused or failed the fetch.
- **mirror** now also covers document-sharing copies (academia.edu, Scribd), language-version reposts of English posts, and copies on a brokerage's or repository's server; **not a work** covers exam-prep summaries, a course lecture, abstract records and profile pages; **index** covers archive, author, topic and paged listing addresses; **coverage** now includes university news reports about a talk.

**Stage 2.** Each remaining work's first page was read through Claude's fetch tool, which reports which of Q1 to Q4 the author answers in their own voice; Claude corrected three readings where a proposal aimed at growth rather than at limiting harm, or only posed questions (Sangal, NCAER, El Louadi and Ben Romdhane, all for Q3). The fetch tool's readings lean generous: all 44 works it read pass rule 2, so the rule did little filtering here, and the stream and other rules did the rest.

**Filters,** in the first screen's order: zero-question drop, draft rule 2, linked voices (every author name checked against sources.csv and provenance/linked_voices.csv), two per organization, then rules 1, 3, 4, 5 and 7 from the first page. Plus the stream check above.

**To rerun:** run the fourteen queries, save the hits as candidates/screen/hits-DATE.json, tag the works in tags-DATE.json, then `python3 tools/prescreen.py . DATE`. CI reruns both screens on every commit.
