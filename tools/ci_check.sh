#!/bin/sh
# Everything CI checks, runnable locally: sh tools/ci_check.sh
# 1. The pre-commit checks (frozen intake, sources, status counts, records, LORE validator).
# 2. Reproducibility: rerun every deterministic generator and fail if any tracked file changes.
#    A change means someone edited a generated file by hand, or committed without rerunning.
set -e
[ -f lore/TOOLS/lore_validate.py ] || { echo "lore/ submodule missing: git submodule update --init"; exit 1; }
sh tools/hooks/pre-commit
python3 tools/check_quotes.py . >/dev/null
python3 tools/single_source.py . >/dev/null
python3 tools/status_counts.py . --write >/dev/null
python3 tools/linked_voices.py . >/dev/null
python3 tools/prediction_verdicts.py . >/dev/null
python3 tools/job_board.py . >/dev/null
python3 tools/prediction_rules_md.py . >/dev/null
python3 tools/mark_set_aside.py . >/dev/null
python3 tools/make_other_ai_packs.py . >/dev/null
python3 tools/make_recluster_pack.py . >/dev/null
python3 tools/compare_clusters.py . >/dev/null
python3 tools/pool_sensitivity.py . >/dev/null
python3 tools/prediction_log.py . >/dev/null
python3 tools/make_contested_audit.py . >/dev/null
python3 tools/demographic_spread.py . >/dev/null
python3 tools/order_sensitivity.py . >/dev/null
python3 tools/recluster_onepass.py . >/dev/null
for f in candidates/screen/hits-*.json; do [ -f "$f" ] && python3 tools/prescreen.py . "$(basename "$f" .json | sed 's/^hits-//')" >/dev/null; done
for f in candidates/screen/oped-*.json; do [ -f "$f" ] && python3 tools/oped_screen.py . "$(basename "$f" .json | sed 's/^oped-//')" >/dev/null; done
python3 tools/make_digest.py . >/dev/null
python3 tools/lore_records.py . >/dev/null
if ! git diff --quiet || [ -n "$(git status --porcelain --untracked-files=normal -- . ':!.lore-build')" ]; then
  echo "Generated files differ from what is committed:"; git status --short -- . ':!.lore-build'; git diff --stat
  exit 1
fi
echo "ci: all checks passed, generated files reproduce"
