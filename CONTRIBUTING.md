# Contributing

Thanks for helping. This project compares public writing about AI, so the most useful contributions are corrections, missed claims, better sources and independent checks by people or other AI tools.

## Ways to help

| You want to | Do this |
|---|---|
| Report a misquote or misattribution | Open an issue with the **Misquote or misattribution** template. See CORRECTIONS.md for what happens next. |
| Point out a claim the extraction missed | Open an issue with the **Missed claim** template. |
| Suggest a source | Open an issue with the **Nominate a source** template. Nominations are read against phase2/SAMPLING_RULES.md. |
| Check claims yourself | Use the coding sheet in human_check/CODING_GUIDE.md and send your filled sheet as an issue or pull request. |
| Run another AI tool over the corpus | Use the packs in kit/OTHER_AI_PACKS.md (extraction, missed gems, blind re-clustering) and send the tool's whole reply. |
| Change the tooling | Open a pull request. `sh tools/ci_check.sh` must pass. |

## How contributions are treated

- Everything from outside the project, human or AI, lands in `INTAKE/raw/` exactly as received, is frozen by SHA-256, and carries no authority by itself. A claim enters the counts only when its passage is confirmed on the source page by the mechanical quote check.
- Generated files are rebuilt by the tools, never edited by hand. CI reruns every generator and fails if a committed file doesn't reproduce.
- Quotes stay short: 50 words at most from a nonfiction source, 25 from fiction or a book.
- The project follows LORE (the `lore/` submodule). Its rules for statuses, intake and decision records apply; see AGENTS.md.
- The author, Steve Gibbons, decides what is merged, what enters the corpus and what is published.
