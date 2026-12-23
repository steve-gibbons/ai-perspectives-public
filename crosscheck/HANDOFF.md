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

## Ground rules

- Paste only what the batch file holds. Never paste anything private.
- Don't tell the tool what Claude found; the point is an independent run.
- If a tool can't open a page, keep its "CAN'T OPEN" reply: that is a result too.
