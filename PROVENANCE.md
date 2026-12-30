# Provenance: this is a curated public release

This repository is a curated public export of a private working repository, made by one governed transformation (`tools/make_public_export.py`), with clean single-commit history. The private working history is not included.

| Field | Value |
|---|---|
| Transformation | TR-PUBLIC-EXPORT-001 |
| Source commit (private) | `464c2a828f2f11024094a363b5826e1953750cc1` |
| Exported | 2026-12-30 |
| Custody | the private working repository (not publicly resolvable) |

## Withheld

The raw outside AI reviews of the plan, because vendors' terms on publishing outputs differ. The collated points are in review/GROUP-EVAL-INPUT.md. Also any saved full copies of sources (INTAKE/raw/sources/, INTAKE/raw/retrieved/ and their text in INTAKE/normalized/sources/), because the publishers hold the rights; the quote-check results they produced are in provenance/snapshot_results.json. Hashes, for verification by anyone with access to the private repository:

| SHA-256 | File |
|---|---|
| `130bcec0978d5637c1f7173c96d9fea8a24a8f8b50d0617702e84dca6ec745d7` | outside-reviews/chatgpt-gpt6-20261219-run1.md |
| `d05af19775ac2d5601980a58b22a2783296f1466a4eec1f21fce916f352b508b` | outside-reviews/claude-opus-5-5-20261219-run1.md |
| `c322653add1bd56a080fd3c1d0273a7e8bd34777e37986f3965522d65688df01` | outside-reviews/copilot-handoff-version.md |
| `2a64e6ffa9bdba3ae7bfad87ef7ba5b5446bcd60db46ce17da2b8fa1cbafb180` | outside-reviews/deepseek-20261219-run1.md |
| `60ba561ee270dc10da6c604d280d092d97df7373b87a38ec9ca0ddda66b80274` | outside-reviews/duckai-gpt6luna-20261219-run1.md |
| `6354e0d454570918916a97704290550ed44b432e3abcf9117609f42d22b00e37` | outside-reviews/gemini-20261219-run1.md |
| `8a2cd05275d0f9a5db8b2c73ddce593f820adf50711d0b3706b2bb398f684150` | outside-reviews/grok-4-5-20261219-run1.md |
| `68a1046f1ea88d931c96e9eefbcf4546e8abc40216492cb738edc944d6bf49c1` | outside-reviews/m365-copilot-gpt6-20261219-run1.md |
| `e29228f8d254675e87ad1544b73c4adc391b693b960a99ddb1287f86546fa3a8` | outside-reviews/perplexity-20261219-run1.md |
| `1f2f6df7f6d960927bece47b99c1e50d716695b42f88e70850d65a5e9b826375` | outside-reviews/round2/round2-paste-20261220.md |
| `d0c673094f71a369d7b0b8ae114d81db916522a16ed25fc1c6c2889bc5f5e8cf` | outside-reviews/siri-20261219-no-response.md |

## Kept from the public repository

Two outside reviews that the author published here himself on Dec 26, 2026 (INTAKE/raw/outside-reviews/2026-12-26-grok-plan-review.md and 2026-12-26-grok-evaluations.md) are kept as published, with their lines in INTAKE/RAW-MANIFEST.sha256, and are not withheld. The published preliminary update (releases/PRELIMINARY-UPDATE-2026-12-29.md) is kept in its published form, with its note on the numbers brought up to date for this refresh.

## Also left out of this release

- STEVE-TODO.md: the author's own working list of open items.
- releases/v0.1-NOTES.md: draft release notes for a v0.1 tag that has not been made; their counts describe an earlier corpus.
- The gender entries for named authors (the `gender` and `gender_evidence` columns of provenance/author_attributes.csv), on the author's choice (Dec 30, 2026). In this copy, tools/demographic_spread.py and tools/order_sensitivity.py skip gender when those columns are absent, so results/DEMOGRAPHIC_SPREAD.md and results/ORDER_SENSITIVITY.md show base and language only; the per-person gender notes in candidates/screen/SHORTLIST-2026-12-23b.md and the gender count in candidates/BATCH3-COLLECTED-2026-12-23.md were removed too. The private working repository keeps them.

## Genericized

Working-folder paths were made repo-relative, app message IDs were removed from decision records (the author's words and dates are kept), and an internal tool name in the worker prompts was replaced with a description. Files changed this way:

- DECISION-HANDS-MODE.proposed.md
- HANDS-MODE-LOG.md
- prompts/00-extractor-brief.md
- prompts/10-role-shared-rules.md
- prompts/30-speculative-extractor-brief.md
- records/CAPABILITY-HANDS-MODE-001.yaml

The transformation records in records/ were regenerated after these changes, so their hashes describe this release.
