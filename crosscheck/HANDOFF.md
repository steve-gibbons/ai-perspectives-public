# Handoff for the other AI tools: start here

The repository is the handoff and the record for every run by another AI family. The jobs, the exact prompts, where each reply goes and which jobs are still open all live here, so anyone (Steve, a helper, or a tool that can read a web page) can pick up the work without the chat.

## 1. Pick a job

Open `crosscheck/JOBS.md`. It lists every job, which ones are open, and the next five in the suggested order (kit/OTHER_AI_PACKS.md says why that order). A job is done when replies from two model families other than Claude are in; tools on the same model count as one family (`crosscheck/FAMILIES.csv`).

## 2. Run it

Open the job's batch file and paste everything inside the box into the tool, exactly as written. Do not edit the prompt. A tool that can read web pages can be given the file's address instead, but only once the file is in the public repository: the private one can't be read by outside tools.

Log the run as a row in `crosscheck/RUN_LOG.csv` (date, tool, model shown, pack, batch, whether it could open the page, whether the reply was complete, the file name it was saved as, notes). A rerun is a new row.

## 3. Return the reply

Save the tool's whole reply, unedited, under the name the job board gives, with the tool's short name in lower case (`gemini`, `grok`, `deepseek`, `perplexity`, `chatgpt`, `copilot`, `duckai`, `siri`; add a row to FAMILIES.csv for any other tool). A rerun adds `-run2`, `-run3`. Any of these works:

- **Paste it in the chat with Claude**, starting with the tool's name and the job id, for example "Gemini, F-Q2-broad". Claude saves it under the right name, logs the run and updates the board.
- **Commit the file yourself** to the path the board gives, add the RUN_LOG row, then run `python3 tools/freeze_raw.py .` and `python3 tools/job_board.py .`.
- **Open an issue** with the "Return a run" template (public repository), pasting the reply. A maintainer saves it.

## 4. What happens next

Replies are raw intake at reduced trust (INTAKE/README.md): saved exactly as received, hashed in INTAKE/RAW-MANIFEST.sha256, never edited. The scoring scripts read them: `tools/compare_human_coding.py` (Pack D), `tools/check_gems.py` (Pack E), `tools/compare_clusters.py` (Pack F). No reply changes a count by itself: a claim comes back only when its passage passes the quote check, and the single-source figure becomes a range only once one other family has done all four questions at one granularity (kit/OTHER_AI_PACKS.md).

## Saving the set-aside PDFs (Pack R, people rather than AI tools)

Five sources (D1, D2, D3, E2, F2) are PDFs the pilot's cloud computer can't download, so none of their claims can be counted yet. The job board lists one retrieval job for each (`crosscheck/retrieve/retrieve-<ID>.md`). Anyone on an ordinary computer can take one: save the file from its official address, compute its SHA-256, and report the hash in `crosscheck/RETRIEVALS.csv` or with the "Report a retrieval" issue template. The file itself goes to the maintainer privately, never into the public repository, because the publishers hold the rights.

Two saves by different people with the same hash (or one by the author) settle that the file is the official one; that check is what makes it safe to accept a file from a helper. The maintainer then runs `tools/land_retrieval.py`, freezes the intake and reruns the quote check. Each claim comes back only if its passage is in the file.

## Ground rules

- Paste only what the batch file holds. Never paste anything private.
- Don't tell the tool what Claude found; the point is an independent run.
- If a tool can't open a page, keep its "CAN'T OPEN" reply: that is a result too.
- **Agents that work inside the repository** (GitHub Copilot's coding agent, for example) can read Claude's extractions, groupings and draft verdicts, so their runs are blind only if they work from the batch prompt alone and are told not to open other files. Their sandbox may also be unable to reach the source pages: a CAN'T OPEN reply is kept and logged but counts toward nothing. Record the model the agent used in the run log's model_shown column (`GitHub Copilot, <model>`); until a model is recorded, the run's family is unknown.
