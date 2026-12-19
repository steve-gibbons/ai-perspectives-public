"""Mark claims that haven't passed the quote check wherever the write-ups cite them.

The role write-ups (disagreements, assumptions, history, research versus
commentary, speculative comparison) are now rebuilt from quote-checked claims
only, so this should find nothing; it stays as a guard. This marks every cited claim ID whose
gate is 'set_aside' with a dagger (for example D1-07†) and adds a note at the
top of each file, so a reader can see which statements rest on unchecked
claims. Idempotent: rerun after the quote check changes; daggers on claims that
have since passed are removed.

Usage: python3 tools/mark_set_aside.py <repo_root>
"""
import json, os, re, sys
root = sys.argv[1] if len(sys.argv) > 1 else "."
st = json.load(open(os.path.join(root, "provenance", "claim_status.json")))
aside = {c for c, v in st.items() if v["gate"] == "set_aside"}
FILES = ["disagreements", "assumptions", "history", "research_vs_commentary", "speculative_comparison"]
# PREDICTION_RULES.md (tools/prediction_rules_md.py) and book_candidates.md name held-out claims deliberately, in their own sections.
NOTE = ("> Claim IDs marked † have not yet passed the quote check (no supporting passage confirmed on the source page; "
        "mostly PDF sources awaiting a saved copy). They are left out of every count. Statements that rest only on † claims are unchecked. "
        "Marks are added by tools/mark_set_aside.py.\n\n")
tok = re.compile(r"\b([A-F]\d{1,2}-\d{2})(†?)")
for name in FILES:
    p = os.path.join(root, "results", name + ".md")
    if not os.path.exists(p): continue
    t = open(p, encoding="utf-8").read().replace(NOTE, "")
    t = tok.sub(lambda m: m.group(1) + ("†" if m.group(1) in aside else ""), t)
    n = len(set(m.group(1) for m in tok.finditer(t) if m.group(1) in aside))
    if n:
        lines = t.split("\n", 1)
        t = lines[0] + "\n\n" + NOTE + (lines[1].lstrip("\n") if len(lines) > 1 else "")
    open(p, "w", encoding="utf-8").write(t)
    print(f"{name}: {n} set-aside claims marked")
