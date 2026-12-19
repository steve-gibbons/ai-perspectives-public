# Candidate book list for a book-scale Brin pilot run


Built 2026-12-19. 43 candidates published 2023 to 2026 (one edition-edge case: Lennox's 2024 updated edition of a 2020 book). Machine-readable copy: book_candidates.json.

## How the ranking works

Formula: score = C + 2*M + P + S + 0.5*A, where C = log10(1+citations)/log10(1+808) (the highest count found, Digital Empires), 0 when citations are n/a; M = number of claims in other corpus sources that name the book or its author (capped at 3); P = 1 for a confirmed major prize, shortlist, or major bestseller/best-of list; S = 1 if a text public stand-in in the author's own voice was found (full text, excerpt, sample, author essay or summary, interview transcript or text Q&A), 0.5 if only talks, podcasts or third-party coverage, 0 if none; A = 1 if the author already has a source in the 31-source corpus.

Why these weights: corpus mentions get double weight because a book that other corpus authors already argue with is the most useful for Q4 (criticisms of each other). The citation term is log-scaled and capped at 1 so that one heavily cited academic book cannot swamp everything. The 0.5 for an author already in the corpus rewards books that deepen an existing source rather than adding an unconnected one; drop it if you want the list to favour new voices.

Sources of each signal:

- Citations: Consensus search (index built on Semantic Scholar and OpenAlex), queried 2026-12-19. Semantic Scholar API and Scite were not reachable from this session; Google Scholar not tried. For each book the highest-cited record whose title is the book was taken; review records sometimes carry the book's citations, and those are flagged in citations_note in the JSON. Treat counts under about 20 as noise, and compare only within rough categories (academic presses get indexed better than trade books).
- Corpus mentions: Regex over claim, quote, target and evidence_offered fields of all 488 claims in extractions/*.json for each title and author surname; hits checked by hand; false hits (B3-11 'supremacy', A5-15 'Nvidia analysts') excluded.
- Prize or list: only what a search result or fetched page showed. 'None found in searches' means I did not see one, not that none exists. Empire of AI's accolades come from the author's own site.
- Public stand-ins: links I saw in search results or fetched. Publisher sample PDFs and excerpts are the best feedstock; interviews are second best because the author restates the argument in their own words. I skipped links that looked like pirated full texts.

## Ranked table

| Rank | Title | Author | Year | Viewpoint | Citations | Corpus mentions | Other signal | Best public stand-in | Score |
|---|---|---|---|---|---|---|---|---|---|
| 1 | If Anyone Builds It, Everyone Dies | Eliezer Yudkowsky and Nate Soares | 2025 | Safety / x-risk (MIRI); halt frontier development | n/a | 1 (E7-09); author in corpus: B5 | NYT bestseller list (per LessWrong announcement) | [Official free online supplement, per chapter](https://ifanyonebuildsit.com/resources) | 4.50 |
| 2 | The Coming Wave | Mustafa Suleyman with Michael Bhaskar | 2023 | Lab insider (DeepMind co-founder, Microsoft AI); containment | 73 | 1 (C6-10); author in corpus: E6 | none found in searches | [Publisher excerpt (PRH Higher Ed)](https://penguinrandomhousehighereducation.com/2025/05/12/excerpt-from-the-coming-wave/) | 4.14 |
| 3 | AI Snake Oil | Arvind Narayanan and Sayash Kapoor | 2024 | Skeptic / 'normal technology' (Princeton CS) | 148 | 0; author in corpus: C1 | Nature Best Book of the Year (per Princeton UP) | [Princeton SPIA excerpt](https://spia.princeton.edu/news/excerpt-princeton-spia-ai-experts-separate-hype-substance-new-book) | 3.25 |
| 4 | Taming Silicon Valley | Gary Marcus | 2024 | Skeptic of LLMs, pro-regulation (cognitive scientist) | 76 | 0; author in corpus: C2 | New Yorker Best Books of 2024 (per publisher page) | [MIT Press excerpt](https://issuu.com/mitpress/docs/marcus_valley_excerpt) | 3.15 |
| 5 | Empire of AI | Karen Hao | 2025 | Investigative journalism; AI industry as extractive empire | 309 | 0 | Instant NYT bestseller; NYT, FT, Economist best book of the year (per author's site) | [MIT Technology Review conversation](https://www.technologyreview.com/2025/07/09/1119784/inside-openais-empire-a-conversation-with-karen-hao/amp/) | 2.86 |
| 6 | Power and Progress | Daron Acemoglu and Simon Johnson | 2023 | Economists (MIT, Nobel 2024); steer technology toward workers | 192 (review record) | 0; author in corpus: D1 | none found in searches (authors won the 2024 economics Nobel, per a review) | [Authors' MIT project page](https://shapingwork.mit.edu/power-and-progress) | 2.29 |
| 7 | The AI Con | Emily M. Bender and Alex Hanna | 2025 | Skeptic / critical linguistics and sociology; anti-hype | 63 (review record) | 0; author in corpus: C4 | none found in searches | [Publisher sample PDF (Penguin UK)](https://cdn.penguin.co.uk/dam-assets/books/9781847928610/9781847928610-sample.pdf) | 2.12 |
| 8 | Digital Empires | Anu Bradford | 2023 | Law and policy (Columbia, Finnish-born); US vs EU vs China regulation | 808 | 0 | none found in searches | [Author essay, Knight Institute](https://knightcolumbia.org/research/after-the-fall-of-the-american-digital-empire) | 2.00 |
| 9 | Supremacy | Parmy Olson | 2024 | Journalism (UK, Bloomberg); OpenAI vs DeepMind race | n/a | 0 | FT & Schroders Business Book of the Year 2024 | [Author's Next Big Idea Club summary](https://nextbigideaclub.com/magazine/ais-journey-good-intentions-supremacy-exploitation-bookbite/51659/) | 2.00 |
| 10 | The Reverse Centaur's Guide to Life After AI | Cory Doctorow | 2026 | Science fiction writer's nonfiction; labor-side critic of AI business models | n/a | 0 | 'Instant New York Times bestseller' (retailer listing) | [Democracy Now interview](https://democracynow.org/2026/6/25/reverse_centaur_doctorow) | 2.00 |
| 11 | The Thinking Machine | Stephen Witt | 2025 | Journalism; Nvidia, Jensen Huang and compute | n/a | 0 | FT & Schroders Business Book of the Year 2025 | [Fortune interview](https://fortune.com/2025/12/19/nvidia-jensen-huang-book-thinking-machine-stephen-witt-interview/) | 2.00 |
| 12 | Co-Intelligence | Ethan Mollick | 2024 | Business school / practitioner; augmentation at work | 615 | 0 | Publisher 'Best Seller' label only | [Author's Next Big Idea Club summary](https://nextbigideaclub.com/magazine/new-rules-co-existing-artificial-intelligence-bookbite/61944/) | 1.96 |
| 13 | What Is Intelligence? | Blaise Agüera y Arcas | 2025 | Lab scientist (Google) / philosophy of mind; intelligence as prediction | 8 | 0; author in corpus: C6 | none found in searches | Corpus source C6 (Noema essay with Manyika) | 1.83 |
| 14 | Blood in the Machine | Brian Merchant | 2023 | Labor history / tech journalism; Luddites and AI | 81 | 0 | none found in searches | [Merchant op-ed, Boston Globe](https://www.bostonglobe.com/2023/09/25/opinion/brian-merchant-luddites/) | 1.66 |
| 15 | The Singularity Is Nearer | Ray Kurzweil | 2024 | Techno-optimist futurist (Google); merge with AI | 78 (review record) | 0 (D1-14 set aside pending its quote check) | none found in searches | [Publisher sample PDF (Penguin UK)](https://cdn.penguin.co.uk/dam-assets/books/9781847928290/9781847928290-sample.pdf) | 1.65 |
| 16 | AI: Unexplainable, Unpredictable, Uncontrollable | Roman V. Yampolskiy | 2024 | Safety / x-risk (academic); control may be impossible | 71 | 0 | none found in searches | [University of Louisville Q&A](https://louisville.edu/news/qa-uofl-ai-safety-expert-says-artificial-superintelligence-could-harm-humanity) | 1.64 |
| 17 | Nexus | Yuval Noah Harari | 2024 | Historian (Israel); information networks, AI as agent | 51 | 0 | none found in searches | [Publisher sample PDF (Penguin UK)](https://cdn.penguin.co.uk/dam-assets/books/9781529933611/9781529933611-sample.pdf) | 1.59 |
| 18 | AIlien Minds | David Brin | 2026 | Science fiction writer's nonfiction; reciprocal accountability among AIs | n/a | 0; author in corpus: E7 | none found in searches | [Author's book page](https://davidbrin.com/ailienminds.html) | 1.50 |
| 19 | Code Dependent | Madhumita Murgia | 2024 | Journalism (FT, UK/India); AI's effects on workers and marginalised people worldwide | n/a | 0 | Shortlisted, Women's Prize for Non-Fiction 2024 | [Women's Prize conversation](https://womensprize.com/in-conversation-with-madhumita-murgia/) | 1.50 |
| 20 | Plurality | Audrey Tang and E. Glen Weyl | 2024 | Pluralist / digital democracy (Taiwan) | n/a | 0; author in corpus: E5 | none found in searches | [Full book, free online (open licence)](https://plurality.net/) | 1.50 |
| 21 | AI Needs You | Verity Harding | 2024 | Policy (UK, ex-DeepMind); lessons from space race, IVF, internet | 23 | 0 | Behavioral Scientist notable book (per Princeton UP); minor | [1Password blog interview](https://1password.com/blog/ai-ethics-verity-harding-interview) | 1.47 |
| 22 | The Eye of the Master | Matteo Pasquinelli | 2023 | Marxist social history of AI (Italy); labour as the template for AI | 537 | 0 | none found in searches | [Verso editor's letter](https://www.versobooks.com/en-gb/blogs/news/the-eye-of-the-master-a-letter-from-the-editor) | 1.44 |
| 23 | The Technological Republic | Alexander C. Karp and Nicholas W. Zamiska | 2025 | Defense-tech CEO (Palantir); hard power, state-tech alliance | 17 (review record) | 0 | none found in searches | [Publisher sample PDF (Penguin UK)](https://cdn.penguin.co.uk/dam-assets/books/9781847928528/9781847928528-sample.pdf) | 1.43 |
| 24 | The AI Mirror | Shannon Vallor | 2024 | Philosopher (Edinburgh); AI reflects and narrows human virtue | 12 (review record) | 0 | none found in searches | [SSIR excerpt](https://ssir.org/articles/entry/the-ai-mirror-shannon-vallor) | 1.38 |
| 25 | Superagency | Reid Hoffman and Greg Beato | 2025 | Investor / accelerationist-lite; iterative deployment | 8 | 0 | none found in searches | [NPR interview transcript](https://www.npr.org/transcripts/nx-s1-5168916) | 1.33 |
| 26 | The Worlds I See | Fei-Fei Li | 2023 | Lab scientist memoir (Stanford, ImageNet); human-centered AI | 5 (review record) | 0 | none found in searches | [NPR interview transcript](https://www.npr.org/transcripts/1198908536) | 1.27 |
| 27 | Genesis: Artificial Intelligence, Hope, and the Human Spirit | Henry Kissinger, Eric Schmidt, Craig Mundie | 2024 | Statesman plus tech executives; geopolitics and strategy | 66 | 0 | none found in searches | [LSE event recording](https://www.lse.ac.uk/lse-player/genesis-artificial-intelligence-hope-and-the-human-spirit) | 1.13 |
| 28 | How to Think About AI | Richard Susskind | 2025 | Legal technologist (UK, Oxford); process vs outcome thinking | 29 | 0 | none found in searches | [Oxford Martin book talk video](https://www.oxfordmartin.ox.ac.uk/videos/how-to-think-about-ai) | 1.01 |
| 29 | AI Valley | Gary Rivlin | 2025 | Journalism; Silicon Valley money race | n/a | 0 | none found in searches | [NPR interview transcript](https://www.npr.org/transcripts/nx-s1-5332234) | 1.00 |
| 30 | Against the Machine | Paul Kingsnorth | 2025 | Religious / anti-modern (Orthodox Christian, Ireland); AI as culmination of 'the Machine' | 0 | 0 | none found in searches | [Audible interview](https://www.audible.com/blog/interview-paul-kingsnorth-against-the-machine) | 1.00 |
| 31 | Brave New Words | Sal Khan | 2024 | Education entrepreneur (Khan Academy); AI tutors | n/a | 0 | none found in searches | [TED talk transcript](https://www.ted.com/talks/sal_khan_how_ai_could_save_not_destroy_education/transcript) | 1.00 |
| 32 | Deep Utopia | Nick Bostrom | 2024 | Philosopher (Sweden/UK); meaning in a solved world | n/a | 0 | none found in searches | [Faster, Please! Q&A](https://fasterplease.substack.com/p/life-in-an-ai-utopia-a-quick-q-and) | 1.00 |
| 33 | Faking It | Toby Walsh | 2023 | AI professor (Australia); AI as imitation | n/a | 0 | none found in searches | [Author essay, Festival of Dangerous Ideas](https://medium.com/festival-of-dangerous-ideas/faking-it-ai-must-be-deceptive-eefcc8cca815) | 1.00 |
| 34 | Four Battlegrounds | Paul Scharre | 2023 | National security (CNAS); US-China AI competition | n/a | 0 | none found in searches | [CFR podcast](https://www.cfr.org/podcasts/artificial-intelligence-and-great-power-competition-paul-scharre) | 1.00 |
| 35 | Mastering AI | Jeremy Kahn | 2024 | Journalism (Fortune); balanced risks-and-benefits guide | n/a | 0 | none found in searches | [Fortune excerpt](https://fortune.com/2024/07/10/outsourcing-our-writing-to-chatgpt-may-diminish-our-critical-thinking/) | 1.00 |
| 36 | The Mind's Mirror | Daniela Rus and Gregory Mone | 2024 | Lab scientist (MIT CSAIL director); robotics optimist | n/a | 0 | none found in searches | [Porchlight excerpt](https://www.porchlightbooks.com/blogs/excerpts/an-excerpt-from-i-the-minds-mirror-i) | 1.00 |
| 37 | The Optimist | Keach Hagey | 2025 | Biography of Sam Altman (WSJ reporter) | n/a | 0 | none found in searches | [TechCrunch interview](https://techcrunch.com/2025/06/01/sam-altman-biographer-keach-hagey-explains-why-the-openai-ceo-was-born-for-this-moment) | 1.00 |
| 38 | The Scaling Era: An Oral History of AI, 2019-2025 | Dwarkesh Patel (with Gavin Leech) | 2025 | Lab insiders in their own words (edited podcast interviews) | n/a | 0 | none found in searches | [Stripe Press book page](https://stripe.press/scaling) | 1.00 |
| 39 | Unmasking AI | Joy Buolamwini | 2023 | Algorithmic justice (MIT, Algorithmic Justice League); bias and harms | n/a | 0 | none found in searches | [NPR Fresh Air transcript](https://www.npr.org/transcripts/1215529902) | 1.00 |
| 40 | The Atomic Human | Neil D. Lawrence | 2024 | ML professor (Cambridge, UK); what remains distinctly human | 21 | 0 | none found in searches | [Author's own talk slides](https://inverseprobability.com/slides/2024-03-12-the-atomic-human-st-andrews.slides.html) | 0.96 |
| 41 | These Strange New Minds | Christopher Summerfield | 2025 | Neuroscientist and AI researcher (Oxford, UK AISI); how LLMs work | 18 | 0 | none found in searches | [Nautilus piece](https://nautil.us/ai-has-already-run-us-over-the-cliff-1217080) | 0.94 |
| 42 | The New Empire of AI | Rachel Adams | 2024 | Global South (South Africa); AI and global inequality | n/a | 0 | none found in searches | [UCT Ethics Lab article](https://health.uct.ac.za/ethics-lab/articles/2025-03-20-global-empire-ai-whose-world-being-made) | 0.50 |
| 43 | 2084 and the AI Revolution (updated and expanded edition) | John C. Lennox | 2024 | Religious (Christian apologist, Oxford mathematician) | 26 (2020 ed.) | 0 | none found in searches | [Author's site book page](https://johnlennox.org/?p=8129) | 0.49 |

More stand-in links per book are in book_candidates.json (field public_standins).

## Coverage by viewpoint group

- Lab/industry insiders and optimists: 11 (The Coming Wave; The Singularity Is Nearer; What Is Intelligence?; The Technological Republic; Superagency; The Worlds I See; Genesis: Artificial Intelligence, Hope, and the Human Spirit; Brave New Words; The Mind's Mirror; The Scaling Era: An Oral History of AI, 2019-2025; These Strange New Minds)
- Safety / x-risk: 3 (If Anyone Builds It, Everyone Dies; AI: Unexplainable, Unpredictable, Uncontrollable; Deep Utopia)
- Skeptics and critics: 6 (AI Snake Oil; Taming Silicon Valley; The AI Con; The Reverse Centaur's Guide to Life After AI; Faking It; Unmasking AI)
- Economics, labor, US policy: 6 (Power and Progress; Digital Empires; Co-Intelligence; Blood in the Machine; AI Needs You; Four Battlegrounds)
- Non-US, pluralist, philosophy, religion, SF: 11 (Nexus; AIlien Minds; Code Dependent; Plurality; The Eye of the Master; The AI Mirror; How to Think About AI; Against the Machine; The Atomic Human; The New Empire of AI; 2084 and the AI Revolution (updated and expanded edition))
- Journalism and industry history: 6 (Empire of AI; Supremacy; The Thinking Machine; AI Valley; Mastering AI; The Optimist)
## How sensitive the ranking is

The corpus-mention term was driven by only three cross-source hits (E7-09 on Yudkowsky and Soares, C6-10 on Suleyman, D1-14 on Kurzweil-style forecasts, now set aside pending its quote check, so it no longer counts), so it lifts the first two books a lot. If you drop the corpus terms (M and A) and rank on citations, prizes and stand-ins alone, the top of the list becomes: Empire of AI, AI Snake Oil, Taming Silicon Valley, then a tie among If Anyone Builds It, Digital Empires, Supremacy, The Reverse Centaur's Guide and The Thinking Machine, then Co-Intelligence and Power and Progress. Both orderings are defensible; the first favours books that plug into arguments already in the corpus, the second favours books with outside standing.

Many books tie at 1.0 because they have no citation record, no prize found and a good stand-in. Their relative order within that tie is alphabetical and means nothing.

## Coverage gaps

Viewpoints with few books:
- Safety and x-risk has only three books (Yudkowsky and Soares, Yampolskiy, Bostrom), and Bostrom's is about utopia rather than risk. The safety voices most present in the corpus (Hinton, Bengio, the AI 2027 authors) have not written recent trade books, so their positions can only enter through essays and reports.
- Chinese perspectives are missing. I found no recent English-language book by a mainland Chinese author on the AI boom; Kai-Fu Lee's AI 2041 (2021) falls outside the window. China appears only through Western authors (Bradford, Scharre, Karp) and through corpus source E3.
- The Global South is thin: Rachel Adams (South Africa) and Madhumita Murgia (UK/India) only.
- Organized labor has no book of its own. Merchant and Doctorow write sympathetically, but the union voice is only in corpus source D6 (AFL-CIO).
- Pro-growth economists are missing. Acemoglu and Johnson anchor the cautious side; I found no recent book by an economist arguing for very large AI growth effects (the corpus has none either, apart from secondhand references in D1).
- Religion is represented only by Christian authors (Lennox, Kingsnorth), plus the Vatican's Antiqua et nova in the corpus. No Jewish, Islamic, Buddhist or Hindu book turned up.
- Science fiction writers' nonfiction: Brin and Doctorow only. Ted Chiang has essays and interviews but no book.
- Several major lab leaders (Amodei, Altman, Hassabis, Hinton) have no recent books; the books about them are journalism (Hao, Olson, Hagey) or oral history (Patel), which puts their views through a second pair of hands.

Books with weak or no public stand-in (score S below 1):
- No author-voiced stand-in found: 2084 and the AI Revolution (only the author's book page and a review).
- Only talks, podcasts or third-party coverage found: Code Dependent, The Eye of the Master, Genesis, How to Think About AI, The Atomic Human, These Strange New Minds, The New Empire of AI. For these a book-scale run would need the text itself or a reader's summary, and a summary adds one more layer of interpretation.
- The strongest feedstock is Plurality, whose full text is free online under an open licence. Publisher sample PDFs (Penguin UK) exist for The AI Con, The Singularity Is Nearer, Nexus and The Technological Republic, and there are official excerpts for The Coming Wave, Taming Silicon Valley, AI Snake Oil, The Mind's Mirror, The AI Mirror and Mastering AI. If Anyone Builds It has a large free online supplement organized chapter by chapter.

Data caveats:
- Citation counts are noisy. Several come from review records that the index seems to have merged with the book (flagged "review record"). Trade books from big publishers are often missing from the index altogether, which is why so many entries read n/a. Do not read n/a as "uncited".
- Publication years come from publisher pages, reviews and search snippets; I did not open every copyright page.
- Some author-voiced links (interviews) were seen only as search-result titles, not fetched, so their exact content is unverified.
