# Phase-2 role prompts

Each role was a separate AI worker. All received the shared rules (10-role-shared-rules.md) and the full corpus of extractions. Their instructions, condensed to the substance:

## Claim clusterer (feeds the originality count)
Cluster every claim in groups A to E by meaning. Two claims share a cluster only if they assert substantially the same proposition (same direction, same object). Opposite positions go in different clusters. Granularity: a cluster label is one specific sentence, not a topic. Every claim in exactly one cluster; singletons are expected. Do not let an author's fame or wording style affect clustering. Output clusters.json and validate that every claim id appears exactly once.
Then tools/originality.py counts distinct sources per cluster. No model judges originality.

## Assumption challenger
Do not summarize; dig out what authors take for granted. Identify the 10 to 15 most load-bearing unstated or lightly defended assumptions. For each: state it; which sources rely on it; which challenge it; what changes if it is false; how well the corpus defends it. Flag shared blind spots (assumptions held by sources that otherwise disagree sharply) and assumptions no one questions. Be even-handed across groups.

## Historical parallels finder
List the analogies the authors invoke, and where the same analogy argues opposite things. For 8 to 12 central claims, offer the most relevant parallels the authors did not use, with what happened, how it bears on the claim, and the limits of the analogy. Keep history conservative and flag contested accounts. Note where history suggests a forecast is over- or under-confident.

## Disagreement mapper and prediction tracker
Preserve conflict; never resolve it. Map the 10 to 14 sharpest contested propositions with sources for, against and in between, what evidence would settle each, and a minority view to keep visible. Tabulate who criticizes whom. Register every prediction with a normalized horizon and a concrete check; for predictions already due, say what happened only if quickly checkable, otherwise "not checked".

## Research-versus-commentary checker
For each recurring empirical question in the corpus, list which commentator claims the papers support, complicate or contradict, and what research does not settle.

## Book-list builder
Find 35 to 45 recent AI books across viewpoints. Gather citation counts where reachable (never guess), mentions in the corpus, prizes or lists, and public stand-ins (author essays, excerpts, talks, interviews). Rank with a transparent stated formula.
