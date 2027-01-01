# PQC transition note — inherited LORE author signing

**Status:** candidate operational guidance; no signer or trust decision is made here  
**Date:** 2027-01-01  
**Applies to:** this repository's inherited LORE author-signature procedure  
**Related records:** [LORE PQC assessment](https://github.com/steve-gibbons/lore/tree/bootstrap/corpus-workbench-scaffold/WORKBENCH/PQC-TRANSITION-2026-12-30) · [public LORE-draft transition note PR #5](https://github.com/steve-gibbons/lore-draft/pull/5)

## Current dependency

The local `SIGNING-CHECKLIST.md` describes an OpenPGP detached-signature workflow using an Ed25519 signing key and a signer fingerprint recorded in the shared LORE trusted-signer registry. This is an inherited LORE trust-path dependency, not an independent cryptographic implementation in this repository.

The checklist is retained as historical/operational context. Its presence does not establish that the algorithm remains a suitable long-term profile or that a replacement has been accepted.

## Current transition guidance

NIST's Cryptographic Algorithm Transitions page, last updated 2026-12-30, marks Ed25519 and other elliptic-curve cryptography on curves smaller than 384 bits as **deprecated now**, and recommends migrating off them now. After 2027-12-31, these curves are disallowed for new protection/signing; the stated legacy exception is verification of signatures and recomputing keys for information already protected.

Accordingly:

- Treat the existing Ed25519 signing procedure as a **temporary legacy transition path**, not the target architecture.
- Preserve existing signed artifacts and the ability to verify them as historical evidence.
- Plan the migration promptly; do not wait until the disallowance date to begin implementation and interoperability work.
- Do not substitute P-384/P-521 and call the result post-quantum. Those are interim classical options with later transition dates.
- Do not independently generate keys, change the signer fingerprint, edit the trusted-signer registry, re-sign accepted decisions, or change the LORE submodule as part of this note.
- The owner must approve the replacement signature/container profile, key custody, trust-root continuity, revocation/rotation, coexistence, and historical-verification policy.

## Profile distinction

RFC 9980's composite ML-DSA+EdDSA OpenPGP signature is a **hybrid** profile: it retains a classical EdDSA component and is not a PQC-only signature. Its standalone SLH-DSA option is a PQC signature without that ECC component. These options have different interoperability, size, and performance trade-offs and must not be treated as interchangeable.

The repository's current checklist does not select either option. Follow the LORE transition work and await an explicit owner-approved profile before changing the signing procedure.

## Sources

- NIST, [Cryptographic Algorithm Transitions](https://csrc.nist.gov/Projects/crypto-transitions), last updated 2026-12-30.
- NIST, [FIPS 204 — ML-DSA](https://csrc.nist.gov/pubs/fips/204/final) and [FIPS 205 — SLH-DSA](https://csrc.nist.gov/pubs/fips/205/final).
- IETF, [RFC 9980 — Post-Quantum Cryptography in OpenPGP](https://www.rfc-editor.org/rfc/rfc9980.html).

## Scope and checks

This note is documentation only. It does not change any accepted decision, key, signature, trusted-signer entry, LORE submodule pointer, corpus record, or release. No cryptographic operation or pipeline regeneration was performed.
