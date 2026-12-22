# Baselines

`phase1-baseline-2026-12-22.json` is the Phase 1 baseline: every headline count from results/STATUS.json and the SHA-256 of the data files behind them, as of December 22, 2026 (468 of 571 claims counted; 255 of 408 commentator claims single-source, 62 percent). It includes the International AI Safety Report's claims, which passed that day.

Later runs compare against it rather than against whatever the repository says that week:

```
python3 tools/baseline.py . --compare phase1-baseline-2026-12-22
```

A baseline file is never overwritten; a new one gets a new label. Prose (REPORT.md and the write-ups) is not frozen. A git tag with the same label is the author's to make.
