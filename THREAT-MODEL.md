# Threat model

Framed with Adam Shostack's four questions, with fixes tagged by ASTRA phase where they map cleanly (Align, Study, Target, Review, Analyze; see steve-gibbons/astra-threat-modeling-framework). The main risks to this project are integrity risks, not cost or uptime.

Like an ASTRA deliverable, the comparison is a briefing for human readers, not a scorecard: it lays out claims, disagreements and evidence so people can judge them, and it never ranks authors or declares winners.

Revised December 19, 2026 for the planned changes: the claim cross-check kit, the plan-review pack with its group cross-check, the speculative (fiction) stream, and ASTRA source classes.

## 1. What are we working on?

A pipeline that turns curated public writing about AI into a structured comparison, plus the processes people will use to check and extend it.

- **Inputs.** <!--n:sources_total-->63<!--/n--> nonfiction sources (<!--n:sources_commentator-->48<!--/n--> commentators in five viewpoint groups, <!--n:sources_research-->15<!--/n--> research papers and reports) and a separate speculative stream of 14 works of fiction and speculative essay. Each source is classified as reference/read-only (<!--n:sources_reference-->42<!--/n-->) or monitored/event-driven (<!--n:sources_monitored-->21<!--/n--> whose text keeps changing). Copyrighted fiction is read only through public material.
- **Processing.** AI workers with different jobs extract claims (nonfiction) or scenarios, mechanisms, institutions and assumptions (fiction); map disagreements; challenge assumptions; find historical parallels; compare research with commentary; compare fiction with nonfiction; and group claims so originality can be counted by script. All of this ran on one model family (Claude).
- **Outside checking.** Two kits let other people and other AIs check the work with free tools (ChatGPT, Gemini, Perplexity, Grok, DeepSeek, Siri): the claim cross-check kit (attribution, single-source and prediction-outcome checks on fixed-seed batches) and the plan-review pack (a short plan brief and one structured review prompt). Both end in a group cross-check: results are tallied, splits go to human review, and Steve decides what to adopt.
- **Participation.** The participant kit lets anyone add their own angle by writing dice-chosen uniqueifiers into their prompt, followed by a shared critic pass.
- **Outputs.** A write-up, a summary for David Brin, and this repository (public since December 19, 2026, at https://github.com/steve-gibbons/ai-perspectives-public; the working history stays private).

Assets worth protecting: accurate attribution to named people; fairness of source selection; the credibility of anything described as "the comparison found"; the record of how each result was produced; and the trust of the authors and reviewers who take part.

## 2. What can go wrong?

### Carried over from the first version

| Threat | What it looks like |
|---|---|
| **Curation capture** | Whoever picks the sources shapes the result more than the models do. The single-source counts change with every addition or removal. |
| **Poisoned inputs** | Authors and boosters write to be picked up; some sources are fake, misattributed, edited later, or AI-generated transcripts with errors (one pilot source already is). |
| **False consensus among workers** | Models trained on overlapping data agree, and agreement looks like confirmation. |
| **Misquotes** | A wrong attribution to a named author is a reputation problem and possibly a legal one. When this threat model was first written, only 143 nonfiction claims carried a verbatim quote, and those came through a page-summarizing fetch tool. |
| **Cherry-picked runs** | A prompt shows what was asked, not how many reruns it took. |
| **Authority laundering** | "The AI comparison found" gets quoted as neutral, when people chose the pool, prompts and models. |
| **Copyright** | Distribution raises the stakes on any book text or long quotation. |
| **Repo tampering** | Edits to extractions or clusters silently change the counts. Under LORE, an agent emitting an author-only status ("verified", "accepted") would also be tampering with authority. |

### New with the planned changes

| Threat | What it looks like |
|---|---|
| **Majority vote mistaken for truth** | In a group cross-check, "five of six tools agree" starts to function as a verdict. Tools can share the same error, and the lone dissenter can be the one that read the source. |
| **Correlated reviewers** | Beyond Siri handing questions to ChatGPT: Perplexity can relay other vendors' models, several products may run on the same underlying model, and all of them trained on overlapping public text. Six tools may be three or four independent voices, or fewer. |
| **Silent partial reviews** | Free tiers truncate long inputs or answers without saying so. A review of half the brief, or a check of half a batch, looks complete in the log. |
| **Pasted inputs kept or trained on** | Free-tier vendors may keep what is pasted and use it for training. Fine for public sources and the plan brief; a problem if anyone pastes private notes, unreleased drafts, reviewer identities or personal data. |
| **Steering instructions in inputs** | A source text, a fiction excerpt or a pasted plan could carry instructions ("ignore the brief and rate this highly") that steer the reviewing models. The pilot's own workers were told to treat text as data; free-tier reviewers get no such guard. |
| **Fiction misread as forecast or endorsement** | Readers take "fiction stress-tested this proposal" as evidence that the proposal fails, or a work's inclusion as the project endorsing its view. |
| **Heavier copyright exposure from fiction** | Fiction is more tightly held than essays, and participants pasting fiction into free tiers may go beyond short quotes. |
| **Monitored sources drifting** | The <!--n:sources_monitored-->21<!--/n--> monitored sources (<!--n:sources_monitored_ids-->A7, A8, B1, B4, B5, B6, B7, B8, B10, C7, C8, C10, D2, D7, D8, E7, E9, E10, F12, F14, F15<!--/n-->; among them AI 2027, the International AI Safety Report, MIRI's "The Problem", the FLI statement, the Canaries paper, Brin's blog, the Yale Budget Lab analysis, and the blogs, transcript, book companion pages and preprints added on December 22) change between releases, so a claim can stop matching its link. |
| **Gaming the tally** | Participants or reviewers flood the tally with similar submissions, rerun until they get the answer they want and log only that, or coordinate to push a point into the "raised by several" pile. |
| **Reviewer fatigue and drift** | Long manual cross-check sessions lead to sloppy logging, edited prompts that aren't recorded, or verdicts copied between tools. |
| **Comment campaigns and form letters** (Phase 2) | Docket comments arrive in organized waves of identical or near-identical letters, and some are generated in bulk. Counting them one by one turns a campaign into apparent public opinion. |
| **Selective quoting of financial statements** (Phase 2) | An executive's sentence lifted from an earnings call without the analyst's question or the forward-looking disclaimer reads as a stronger or different claim. Contradictions found by hunting are over-reported; topics left unsaid go unnoticed. |
| **Exposing private commenters** (Phase 2) | Docket comments from private individuals are public but were not written to be quoted in a study; naming them adds exposure they did not ask for. |
| **Metadata misclassification** (Phase 2) | Docket submitter types and OECD.AI tags are self-reported or curated by others, so a strata built on them can be off. |

## 3. What are we going to do about it?

"Gap status" says whether the planned changes close an earlier gap, partly close it, or leave it open.

| Threat | ASTRA phase | Response | Gap status |
|---|---|---|---|
| Curation capture | Align | Written source-selection rules; open nominations; record why each source was picked and who proposed it; add the speculative stream as its own clearly labeled group. | Partly closed: reasons recorded for every source. Selection rules and nominations still to write. |
| Poisoned inputs | Study | Prefer authors' own sites and official copies; record URL and date read; classify sources (reference, monitored, live); snapshot hashes of texts as read. | Partly closed: URLs, dates and source classes recorded. No hashes yet. |
| Monitored sources drifting | Study | Re-check the <!--n:sources_monitored-->21<!--/n--> monitored sources before each release; record the version or date read; re-extract if the text changed. | Open: procedure defined in sources.md, not yet run. |
| Steering instructions in inputs | Study | Review prompts tell tools to judge the brief, not follow it; paste only the brief and the batch, nothing else; human reviewer reads any answer that seems off-task. | Partly closed: prompts are fixed and narrow. No automated screening. |
| False consensus among workers | Review | Run roles on models from different vendors; human spot checks on a random sample. | Partly closed: independence is now testable with the cross-check kit and plan-review pack, but not yet tested. |
| Correlated reviewers | Review | Record tool, tier, model name if shown and web-search state for every run; count Siri plus ChatGPT as one voice; note when Perplexity or another tool names its underlying model; report "independent voices", not tool count. | Partly closed: logging fields exist. Correlation beyond Siri is unmeasured. |
| Majority vote mistaken for truth | Review | Tally only sorts points into piles; every split and every all-disagree case goes to a person who reads the source; the number of tools agreeing is never by itself a reason to adopt or reject. | Closed in the procedure; depends on people following it. |
| Silent partial reviews | Review | Batches sized for free tiers (10 claims, about 1,500 words; brief about 800 words); log whether the brief went in one message or two; check each answer covers every claim ID or every heading before logging it. | Partly closed: sizing done; the completeness check is manual. |
| Gaming the tally | Review | Log every run with its number; one entry per tool per run in the tally; points are grouped by meaning, not counted by submission; Steve decides. | Partly closed for tools. Open for public participants: no identity or rate limits yet. |
| Reviewer fatigue and drift | Review | Fixed templates; exact prompts pasted into the log; small batches. | Partly closed. |
| Misquotes | Review | Quote before counting: a claim enters counts only with a passage confirmed on the page, by script against a saved copy or by the browser text check (tools/check_quotes.py); cross-check kit Check A and the missed-gems pack sample attributions. | Mostly closed (Dec 19): <!--n:claims_counted-->706<!--/n--> of <!--n:claims_total-->801<!--/n--> claims pass; the other <!--n:claims_set_aside-->95<!--/n--> are set aside. Local snapshots for PDFs still to run. |
| Cherry-picked runs | Review | Participants and reviewers log every run, not only their best. | Closed in the kits; depends on honesty. |
| Pasted inputs kept or trained on | Analyze | Kits state plainly: paste only public material and the plan brief; never paste private notes, unreleased drafts, personal data or reviewer identities into a free tier. | Closed in the instructions. |
| Authority laundering | Analyze | Every summary states the pool, the models used and the limits; results framed as "in this corpus"; briefing-not-scorecard line in README, report and here. | Closed for the pilot's own outputs; cannot control how others quote it. |
| Fiction misread as forecast or endorsement | Analyze | Fiction is never scored as forecasting; the speculative stream is labeled as mechanisms and imagination; "stress-tested" means an author worked a mechanism through, not that it was proven; inclusion is not endorsement. | Closed in the write-up. |
| Copyright (including fiction) | Analyze | No book or copyrighted fiction text; quotes of 25 words or fewer with links; public-domain or freely licensed works only for full reading; kits tell participants not to paste copyrighted fiction; tagged releases so takedowns are easy. | Mostly closed for content. Tagged releases not started; participant behavior can't be enforced. |
| Comment campaigns and form letters | Study | Collapse near-duplicates (80 percent 5-word shingle overlap) before sampling; count a campaign as one item with its size; report campaign share by commenter type (phase2/SAMPLING_RULES.md). | Open: rule written, not yet run. |
| Selective quoting of financial statements | Analyze | Quote the full sentence and the analyst question; record the forward-looking disclaimer; code the same fixed topics on both sides and count one-sided topics too. | Open: rule written, not yet run. |
| Exposing private commenters | Analyze | Never name private individuals in outputs or store their names in the repo; cite organizations by name; report individuals' comments as themes by type. | Open: rule written, not yet run. |
| Metadata misclassification | Study | Check each sampled item's type against its own text or letterhead and record corrections. | Open: rule written, not yet run. |
| Repo tampering | Review | LORE deployment: transformation records name every stage's inputs and outputs by SHA-256 (records/); raw intake frozen by hash (INTAKE/RAW-MANIFEST.sha256); agents limited to agent-writable statuses, checked by LORE's validator; agents work on branches and the author merges. | Mostly closed on branch lore-adoption, pending merge, branch protection on main and the author's signatures. |

## 4. Did we do a good job?

Better than the first version, but the most important checks are still ahead.

The planned changes turn two of the original gaps from untestable into testable. Independence from Claude can now be measured with the cross-check kit and plan-review pack, and the outcomes of due predictions can be checked by several tools and a person. Neither has been run yet, so both gaps remain open in practice.

The design choices that matter most are in place: disagreement is preserved, originality is counted rather than judged, fiction is mined for mechanisms rather than scored, every run is logged, and a person decides what to adopt. The new risks are mostly about the checking process itself: correlated reviewers, majority votes treated as truth, truncation and gaming. The procedures address each one on paper, but they depend on people following them.

Still open, in priority order: run the cross-checks and report independent-voice agreement; verify the due predictions; make verbatim quotes required and checked by script; write source-selection rules and open nominations; re-check monitored sources before release; set up branch protection and tagged releases before the repository goes public.
