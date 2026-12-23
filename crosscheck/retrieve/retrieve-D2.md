# Retrieval job R-D2: save the official PDF

**Source:** D2, Erik Brynjolfsson, Bharat Chandar, Ruyu Chen, “Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial Intelligence” (2026-08).

**Why:** none of this source's claims can be counted yet. The quote check needs a saved copy of the file to confirm each supporting passage, and the pilot's own cloud computer can't download it. Anyone on an ordinary computer can.

**Official address:** https://digitaleconomy.stanford.edu/app/uploads/2026/08/Canaries_August2026.pdf

## Steps

1. Open the official address in an ordinary browser and save the PDF. If it has moved, use only the same publisher's own site. Don't use a copy from any other site, a cache or an archive.
2. Compute its SHA-256. Mac or Linux: `shasum -a 256 file.pdf`. Windows: `certutil -hashfile file.pdf SHA256`.
3. Report it: add a row to `crosscheck/RETRIEVALS.csv` (id, who, date, address_used, sha256, bytes, pages, delivered, notes), or open a “Report a retrieval” issue with the same fields.
4. Deliver the file privately to the maintainer, or, with access to the private repository, commit it as `INTAKE/raw/retrieved/<who>-D2.pdf`. Never post the file itself publicly: full copies of sources stay out of the public repository.
5. If the address won't open, report that with the error in notes and leave sha256 empty. That is a result too.

## When it counts

Two saves by different people with the same SHA-256, or one by the author, settle which file is the official one. The maintainer then lands it with `python3 tools/land_retrieval.py . D2 <file>`, freezes the intake and reruns the quote check; each claim comes back only if its passage is found in the file.
