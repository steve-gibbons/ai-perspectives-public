# Group evaluation input: outside review of the AI perspectives plan

Prepared December 19, 2026. (The reviews themselves are in INTAKE/raw/outside-reviews/.) Eight AI tools were given the same handoff text (review/HANDOFF.md) and asked to review the plan. Seven answered; Siri did not. A fresh Claude reviewer, given only the handoff text, was added at Steve's request. Each answer is saved unedited in review/responses/. Decisions (adopt, adapt, reject, later) are left blank for Steve.

## How voices are counted

| Reviewer | Model it named | Counted as |
|---|---|---|
| Duck.ai | gpt-6-luna | OpenAI voice (sample 1 of 3) |
| M365 Copilot | GPT-6 reasoning model | OpenAI voice (sample 2 of 3) |
| ChatGPT | GPT-6 | OpenAI voice (sample 3 of 3) |
| Gemini | Gemini, version not disclosed | independent voice |
| DeepSeek | DeepSeek, version unknown | independent voice |
| Grok | Grok 4.5 | independent voice |
| Perplexity | unknown; used no tools | independent voice (may relay another vendor's model) |
| Claude | Claude Opus 5.5 | weaker voice: same family as the pilot |
| Siri | no response | not counted |

That gives five independent voices (OpenAI, Gemini, DeepSeek, Grok, Perplexity), plus Claude as a weaker sixth. "Several" means two or more independent voices. Agreement is a reason to look closely, never proof: all of these models share training data, and Perplexity's underlying model is unknown. The unsigned block that Copilot produced is a word-for-word copy of the handoff (all 1,101 words match; only quote marks, bullets and line breaks differ), so it is filed as review/responses/copilot-handoff-version.md and not tallied.

## The headline: one first change, near-unanimous

Asked for the single change to make first, every independent voice pointed at the same gap: **no claim should be counted until it has a verbatim quote and a saved source span, checked by script.** ChatGPT, Duck.ai, Gemini, DeepSeek, Grok and Perplexity all named it (Gemini and Perplexity add: replace the summarizing fetch with saved full-text snapshots). Copilot (OpenAI) and Claude chose a close variant: validate extraction first against a human-coded sample. The two are complementary, so the open question is order, not whether.

This is already a planned fix in THREAT-MODEL.md and TODO.md. The reviewers' point is that it should come before anything else, including scaling, cross-vendor reruns and sending the work out.

## Top points raised by all five independent voices

1. **Quote-first provenance** (P01): verbatim quote and saved source span for every claim before counting.
2. **Validate extraction** (P02): a human-coded gold set, with measured recall, quote accuracy and grouping agreement, before scaling.
3. **Rarity is not originality** (P03): call them "single-source claims", and judge novelty and usefulness separately.
4. **Test independence where it matters** (P05): run extraction and clustering, not just review, on other model families and report where they diverge.
5. **Pre-register prediction resolution** (P07): freeze wording and set metric, threshold, deadline and resolution source in advance.

Also raised by all five: the hand-picked sample needs a frozen sampling protocol (P06); "fiction came first, uncredited" implies influence without evidence (P08); shared premises may be read as truth or be clustering artifacts (P09).

## All points

| # | Point | Raised by | Voices | Pile | Already covered? |
|---|---|---|---|---|---|
| P01 | Quote-first provenance: every claim needs a verbatim quote and saved source span, checked by script, before it enters any count; replace summarizing fetch with saved full-text snapshots | Duck.ai, Gemini, DeepSeek, Grok, Perplexity, ChatGPT, M365 Copilot | 5 | several | covered (planned): THREAT-MODEL Misquotes; TODO follow-ups. Reviewers want it done first, before scaling or more reviews |
| P02 | Extraction was never validated: build a human-coded gold set (about 50 claims) and measure recall, quote accuracy and grouping agreement before scaling | Duck.ai, DeepSeek, M365 Copilot, Perplexity, ChatGPT, Grok, Gemini, Claude | 5 + Claude | several | partly covered: THREAT-MODEL human spot checks. No gold set or error rate yet |
| P03 | Single-source is rarity, not useful originality: rename to 'single-source claims' and judge novelty and usefulness separately with a human rubric | Duck.ai, Gemini, DeepSeek, M365 Copilot, Perplexity, ChatGPT, Grok, Claude | 5 + Claude | several | not covered: write-up still says 'originality candidates' |
| P04 | The 250-of-488 figure depends on clustering granularity and sample size: report it as a range across thresholds and two vendors, with a baseline | Gemini, M365 Copilot, Perplexity, Claude, Duck.ai, Grok | 4 + Claude | several | not covered |
| P05 | Independence must be tested at extraction and clustering, not only at review: run both on at least two other model families and report divergence; role separation is not independence | DeepSeek, Grok, Perplexity, Gemini, M365 Copilot, ChatGPT, Duck.ai | 5 | several | partly covered: TODO Gap 2 re-run slice C on a non-Claude model |
| P06 | Hand-picked sources: publish and freeze a sampling protocol (population, inclusion rules, viewpoint assignment) before analysis | Duck.ai, Grok, ChatGPT, DeepSeek, Perplexity, Gemini | 5 | several | covered (planned): THREAT-MODEL Curation capture; TODO selection rules |
| P07 | Prediction tracker lacks resolution rules: freeze original wording, set metric, threshold, deadline and resolution source in advance; split vague from falsifiable | Duck.ai, Gemini, DeepSeek, Grok, Perplexity, ChatGPT, M365 Copilot, Claude | 5 + Claude | several | partly covered: TODO Gap 1 verifies outcomes; no pre-set criteria |
| P08 | 'Fiction came first, uncredited' implies influence or priority without evidence; resemblance may be convergence | Duck.ai, Gemini, DeepSeek, M365 Copilot, Grok, Perplexity, ChatGPT, Claude | 5 + Claude | several | not covered: report and Doc use 'mostly uncredited' |
| P09 | Shared premises and consensus may be read as truth or deep agreement, and may be artifacts of one model family's clustering | Duck.ai, Gemini, DeepSeek, M365 Copilot, Grok, Perplexity, ChatGPT, Claude | 5 + Claude | several | partly covered: write-up frames them as findings to test |
| P10 | Fiction compared at uneven depth: classics read in full, modern works only through interviews and synopses; split or standardize | Gemini, Grok, Perplexity, DeepSeek | 4 | several | covered as a known limit; remedy not applied |
| P11 | Transparency 'consensus' may be agreement on a word, or a selection or model artifact | DeepSeek, M365 Copilot, Grok, Perplexity, Claude | 4 + Claude | several | not covered |
| P12 | Unequal units: long texts, prolific authors and larger groups contribute more claims; needs weighting or sensitivity checks | Duck.ai, M365 Copilot, Perplexity, ChatGPT | 2 | several | not covered |
| P13 | The 14 propositions and the map are framing choices that can manufacture opposition, imply symmetry, or be taken as the whole debate | M365 Copilot, DeepSeek, Grok, Perplexity, ChatGPT, Duck.ai | 4 | several | not covered |
| P14 | Corpus taken for the whole debate: absences in 41 texts read as absences in the literature | Duck.ai, Grok, Perplexity, Claude | 3 + Claude | several | partly covered: 'in this corpus' framing |
| P15 | The codebook is a curation lever: who writes the five questions, role prompts, clustering threshold and critic labels; define a claim ontology and preregister the schema | Claude, ChatGPT, DeepSeek | 2 + Claude | several | not covered |
| P16 | Slicing by camp with labels assigned before extraction builds the categories into the results; hide camp labels during extraction | Gemini, Duck.ai, Claude | 2 + Claude | several | not covered |
| P17 | Scaling via author or publisher contributions brings self-selection and promotional bias; verification may not scale | Gemini, DeepSeek, Perplexity, M365 Copilot | 4 | several | not covered |
| P18 | Gaming: authors write for the metric (rhetorical novelty) or flood the corpus with distinct-looking claims | Gemini, ChatGPT | 2 | several | partly covered: THREAT-MODEL Poisoned inputs, Gaming the tally |
| P19 | The human collector is a single point of failure: publish raw reviews, mapping rules and a reason for every decision | DeepSeek, Grok | 2 | several | partly covered: GROUP_CROSS_CHECK asks for reasons |
| P20 | Participant kit: dice-chosen variety can be mistaken for robustness; add a fixed core corpus and prompt arm as a control | Duck.ai, DeepSeek, Perplexity, Gemini | 4 | several | not covered (see contradiction C1) |
| P21 | Errors nobody disputes survive and spread: one extraction error becomes a cluster, a disagreement and a headline | M365 Copilot, DeepSeek | 2 | several | not covered |
| P22 | Reputational harm to named people; give authors a right of reply before publication | Perplexity, Claude, ChatGPT | 2 + Claude | several | not covered |
| P23 | Authors' views change over 2023 to 2026; older claims shown as current positions | ChatGPT, Claude | 1 + Claude | one | not covered |
| P24 | Research papers and commentary are different evidence tiers; the checker can look more conclusive than it is | Duck.ai, Gemini | 2 | several | partly covered: research shown as its own stream |
| P25 | Pre-training contamination: models backfill claims from memory of famous authors, especially from partial texts | Gemini | 1 | one | not covered |
| P26 | Prompt and role leakage between sequential workers | Grok | 1 | one | not covered |
| P27 | Model-version instability undermines reproducibility of clusters and counts | Perplexity | 1 | one | not covered |
| P28 | Dependence between sources: authors borrow from each other or react to the same events, inflating apparent consensus | Duck.ai | 1 | one | not covered |
| P29 | An accurate quote can still mislead without its surrounding context or hypothetical framing | ChatGPT | 1 | one | not covered |
| P30 | Adversarial review of headline findings: try to falsify each against primary sources | M365 Copilot | 1 | one | not covered |
| P31 | Copyright and licensing workflow for book-scale full text is unclear | Gemini | 1 | one | partly covered: THREAT-MODEL Copyright |
| P32 | Conflict of interest: Brin proposed the project, is a commentator, and has a novel in the fiction stream; 'fiction came first' flatters him | Claude | 0 + Claude | one (Claude only) | not covered |
| P33 | Safety-tuned models may soften positions they are tuned against, distorting some camps more than others | Claude | 0 + Claude | one (Claude only) | not covered |
| P34 | Translation and English-only reading misattribute non-US voices | Claude | 0 + Claude | one (Claude only) | not covered |
| P35 | Short public texts rarely carry sustained cross-criticism, so question 4 results may not transfer to books | Claude | 0 + Claude | one (Claude only) | not covered |
| P36 | Free-tier truncation mis-tallied as criticism or agreement; reviewer correlation through shared training data | Grok, Gemini, ChatGPT, Perplexity, Duck.ai | 4 | several | covered: THREAT-MODEL Silent partial reviews, Correlated reviewers |

## Contradictions and tensions

- **C1. Participant kit.** Grok lists the dice-chosen participant kit as something to keep. Duck.ai, DeepSeek, Perplexity and Gemini warn its variety can be mistaken for robustness or gamed by re-rolling, and suggest a fixed control arm (P20).
- **C2. "Originality candidates."** Grok wants single-source claims kept "as candidates." Every other reviewer asks to drop the word originality (P03).
- **C3. Modern fiction.** Gemini suggests dropping modern fiction that can't be read in full, or splitting it out; Grok, Perplexity and DeepSeek flag the uneven depth; ChatGPT, Copilot, Duck.ai and Claude want the fiction stream kept as a separate source of mechanisms (P10).
- **C4. Order of the first change.** Quote-first provenance (five voices) versus validate extraction against people first (Copilot, Claude). Compatible, but one has to go first.
- **C5. The disagreements map.** Every reviewer says keep disagreement visible, while Copilot, DeepSeek, Grok, Perplexity and ChatGPT warn that the 14 propositions themselves are framing choices (P13).

## What reviewers said to keep

- **Preserve disagreement; no verdicts, no ranking of authors:** all eight.
- **Role separation:** Gemini, DeepSeek, Copilot, Grok, ChatGPT.
- **Fiction mined for mechanisms, not forecasts:** Duck.ai, Copilot, ChatGPT, Claude.
- **Provenance and run logging:** Duck.ai, DeepSeek, Perplexity.
- **Mechanical counting kept apart from model judgment:** Perplexity, Claude.
- **Tracking premises opposing camps share:** Gemini.

## Notes on the reviews themselves

- Every reviewer stayed within the brief and said it could not see the underlying data, prompts or outputs.
- Perplexity's answer ends with an empty "Sources" heading; it says it used no tools.
- Claude's review is the only one to raise the conflict of interest around Brin (P32) and uneven fidelity from safety tuning (P33). Both are single-voice points from the same model family as the pilot, so treat them with extra care, in either direction.
- The three OpenAI-family samples varied in emphasis but not in substance; Copilot was the one OpenAI sample to choose a different first change.

## For Steve to decide

The tally sheet with an empty decision column is review/responses/TALLY.csv. A suggested order to work through it: P01 and P02 first (they gate everything else), then P03, P08 and P11 (wording changes to the write-up and Doc that cost little), then P05, P06 and P07 (protocol work before any book-scale run).
