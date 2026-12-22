**What this changes and why:**

**Kind of change** (tick one):
- [ ] Tooling or documentation
- [ ] Intake: new material in INTAKE/raw/ (outside review, other AI reply, human coding), frozen with `python3 tools/freeze_raw.py .`
- [ ] Correction to a claim, with the issue it closes

**Checks:** `sh tools/ci_check.sh` passes locally (the same script runs in CI).

Please don't edit generated files by hand (results/, provenance/claim_status.json, records/, crosscheck/ batches): change the input or the tool and rerun. Don't change a file under INTAKE/raw/ once it's frozen. The author reviews and merges every change; see CONTRIBUTING.md.
