# Front doors: ways for readers to ask questions of the pilot

**Status: candidate.** A proposal for the author, written Dec 31, 2026. Built so far: the Copilot instructions file (option 1) and the digest (option 2). The rest waits for the author's choice.

The pilot's findings sit in a repository, and most readers won't browse one. A "front door" lets someone ask a plain-language question ("Who disagrees about job losses?", "How was single-source counted?") and get an answer drawn from the committed files, with the file it came from. GitHub Copilot is one front door, but it needs a GitHub account with Copilot, which would shut some readers out. So this file compares a few.

## What every front door must keep

Whatever the door, the answers should follow the same rules as `.github/copilot-instructions.md`: answer only from committed files and name them; say when something isn't in the repository; call findings candidate; keep disagreements and limits visible; never rank authors; keep quotes within 50 words (nonfiction) and 25 (fiction and books); and, for public readers, never reveal or rebuild what `PROVENANCE.md` lists as withheld.

## Options

### 1. GitHub Copilot Chat on github.com (set up in this change)

- **Who can use it:** anyone signed in to GitHub with a Copilot plan. GitHub lists a Free plan at $0 with "limited chat and agent usage" and lists github.com as a supported environment for it ([GitHub Copilot plans](https://github.com/features/copilot/plans)); the monthly chat allowance isn't stated there.
- **How it works:** Copilot Chat on github.com reads `.github/copilot-instructions.md` when the reader attaches the repository to the conversation, and lists the file among the response's references. It doesn't read `AGENTS.md` or path-specific instruction files; Copilot's cloud agent, code review, the IDEs and the CLI do ([adding repository instructions](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions); [support table](https://docs.github.com/en/copilot/reference/custom-instructions-support)).
- **Cost:** none to the author.
- **Setup for the author:** merge the instructions file. No repository setting is needed; the file works once it is on the default branch. Readers' personal Copilot instructions rank above it, so it can be overridden.
- **Risks:** needs a GitHub account and Copilot; answers can still be wrong; readers can ignore or override the instructions.

### 2. A single-file digest any chatbot can read (built Dec 31, 2026)

- **What:** one generated file, `DIGEST.md`, that gathers the headline numbers from `results/STATUS.json`, the REPORT summary, the disagreements map, the limits and the source list into one file of modest size, with the answering rules from this page at its top. An `llms.txt` at the root, an informal convention, would point AI tools to it.
- **Who can use it:** anyone with any chat AI, including free tiers (ChatGPT, Claude, Gemini, Copilot, Le Chat and others). They paste its link or upload the file and ask away. No GitHub account needed, and no account with this project.
- **Cost:** none to the author; readers use their own AI.
- **Setup for the author:** none beyond merging. `tools/make_digest.py` builds `DIGEST.md` and `llms.txt` from REPORT.md, results/STATUS.json and sources.csv only, and `tools/ci_check.sh` reruns it, so CI fails if the digest goes stale. It reads nothing the public export withholds, so the public copy rebuilds the same digest from its own files.
- **What a reader pastes:** `Read https://raw.githubusercontent.com/steve-gibbons/ai-perspectives-public/main/DIGEST.md and follow the rules at its top. Then answer my questions only from that file, naming the section for each point. My first question: ...` The link works once the digest is on public main. The file is about 84,000 characters (roughly 20,000 tokens). I haven't tested it in each free tier; some may cut a file this long short, so a reader who gets thin answers should try attaching it.
- **Risks:** some chatbots won't fetch a GitHub link, so readers may have to upload the file; the digest leaves out detail, so answers about single claims are thinner; the reader's AI follows the rules at the top only as well as it chooses to.

### 3. A plain-language FAQ (recommended as the no-AI door)

- **What:** `FAQ.md`, 15 to 25 questions readers are likely to ask, each answered in a few sentences with links to the file behind it. Written by an agent from committed files, marked candidate, reviewed by the author.
- **Who can use it:** anyone who can open a web page. No AI and no account.
- **Cost:** none.
- **Setup for the author:** review and merge.
- **Risks:** it only covers the questions someone thought to ask; it has to be updated when the numbers change (a CI check can compare its numbers with `results/STATUS.json`); being written prose, it is a finding like REPORT.md and stays candidate.

### 4. GitHub Discussions on the public repository

- **What:** a Q&A board where readers post questions and the author (or a drafted answer he approves) replies.
- **Who can use it:** anyone can read; posting needs a GitHub account.
- **Cost:** none.
- **Setup for the author:** turn on Discussions in the public repository's settings (it is off now), and choose categories and moderation.
- **Risks:** moderation work; every answer is a public post in the author's name, so each one needs his approval; slow compared with a chatbot.

### 5. A published Claude page that answers questions

- **What:** a page published from Claude with the digest built in, where a reader types a question and gets an answer.
- **Who can use it:** anyone with the link can open it. Whether readers without a Claude account can use the asking part, and whose usage it draws on, hasn't been checked; check both before choosing this.
- **Cost:** possibly the author's Claude usage.
- **Setup for the author:** share the page by link from Claude.
- **Risks:** tied to one vendor and one account; the open questions above.

### 6. A GitHub Pages site

- **What:** a small website built from REPORT.md, the FAQ and the digest, with no AI at reading time.
- **Who can use it:** anyone with a browser.
- **Cost:** none for a public repository.
- **Setup for the author:** turn on Pages in the public repository's settings (it is off now) and pick the branch and folder.
- **Risks:** another thing to keep in step with the repository; adds nothing a reader can ask that the FAQ doesn't.

## Recommendation

Build the **digest (2)** first: it opens the door to every reader with any chat AI, costs nothing, and CI can keep it honest. Add the **FAQ (3)** next as the door for readers who won't use an AI; it can later become the front page of a Pages site (6) if the author wants one. Copilot (1) stays as the door for readers already on GitHub. Discussions (4) and a Claude page (5) can wait until there are readers asking for them.

## Choices for the author

- Which doors to build, and in what order.
- Whether the digest and FAQ go to the public repository at the next export, or only stay private for now.
- Whether to turn on Discussions or Pages on the public repository (settings only the author can change).
