# Signing checklist (for the author)

> **PQC transition notice (2027-01-01):** This checklist currently uses the inherited Ed25519 signing path. NIST marked Ed25519 deprecated on 2026-12-30 and recommends migration now; it is scheduled to become disallowed for new signatures after 2027-12-31. Treat the steps below as a temporary legacy transition procedure, preserve existing signatures for historical verification, and review [PQC-TRANSITION-NOTE.md](PQC-TRANSITION-NOTE.md). No replacement signer or trust profile has been selected or approved here.

Prepared by Claude on December 23, 2026, at the author's request ("Alright. Let's do it"). Signing is the author's act alone: no agent writes `status: accepted`, adds a signature reference or uses the preseed flag. This file only says what to do and in what order.

You need the machine that holds your LORE signing key (active subkey `69FADB148F4DCAC85FD59E183E5A2E38850E0C22`, listed as `root` in REGISTRIES/trusted-signers.txt) and a clone of this private repository.

## First: the source-selection rules

This one matters most, because batch 2 (A7, A8, D8) was collected on Dec 23 under these rules while they were unsigned, on your instruction ("Collect now, marked"). Once you sign, recheck those three picks and the two rejections (Harari, Hao) against the wording you signed; candidates/BATCH2-COLLECTED-2026-12-23.md lists them.

1. Read `SOURCE-SELECTION.proposed.md`. Change any rule you don't want; the signature will cover whatever wording you leave.
2. In its frontmatter, change `status: proposed` to `status: accepted`, put your instruction or date in `accepted_on_instruction`, and add this block:

   ```yaml
   provenance:
     created_by: agent
     under_author_direction: true
     signature: SOURCE-SELECTION.accepted.md.asc
     signer_fpr: "69FADB148F4DCAC85FD59E183E5A2E38850E0C22"
   ```

3. Rename it and sign the final bytes (sign last, because any edit after signing breaks the signature):

   ```sh
   git checkout -b author-signing origin/main
   git mv SOURCE-SELECTION.proposed.md SOURCE-SELECTION.accepted.md
   gpg --armor --detach-sign -u '69FADB148F4DCAC85FD59E183E5A2E38850E0C22!' SOURCE-SELECTION.accepted.md
   gpg --verify SOURCE-SELECTION.accepted.md.asc SOURCE-SELECTION.accepted.md
   ```

4. Commit and push the branch (not main):

   ```sh
   git add SOURCE-SELECTION.accepted.md SOURCE-SELECTION.accepted.md.asc
   git commit -S -m "Accept and sign the source-selection rules"
   git push -u origin author-signing
   ```

5. Tell Claude the branch is pushed. Claude then adds one commit on that branch that updates the seven files that still name `SOURCE-SELECTION.proposed.md` and regenerates the records, so CI passes. Claude doesn't touch your signed file or its signature. You merge, or tell Claude to merge under hands mode.

## Then, if you want, the seven decision records

Same steps for each, with its own file name in the `signature` line. Each already has a `provenance` block: add the `signature` and `signer_fpr` lines to it. Never add `author_preseeded`.

| File | What it records | Files that name it |
|---|---|---|
| DECISION-LINKED-VOICES-RULE.proposed.md | one voice per person or organization; other link measures shown beside it | 8 |
| DECISION-REVIEW-FIXES.proposed.md | the five review fixes, in order, plus softer fiction wording | 2 |
| DECISION-LORE-DEPLOYMENT.proposed.md | full LORE adoption in this repository | 2 |
| DECISION-HANDS-MODE.proposed.md | Claude carries out your part act by act, citing your message; making the repo public, tagging releases, sending outside the project and changing LORE core stay out of scope | 3 |
| DECISION-PHASES-AND-PHASE2-LAYERS.proposed.md | the phase plan and the four Phase 2 layers | 1 |
| DECISION-PEOPLE-CHECK-MIDDLE-OPTION.proposed.md | the human-check format (questions answered plus one verbatim line per source) | 1 |
| DECISION-PARTICIPANT-KIT-NO-HASH.proposed.md | participants write their uniqueifiers into the prompt; no hash | 1 |

You can sign all eight in one branch; Claude's follow-up commit fixes every reference at once.

## Not part of this

- Branch protection on main is a GitHub setting only you can change (Settings > Branches).
- The v0.1 tag on the public repository is separate; its draft release notes are kept in the private working repository until the tag is made.
