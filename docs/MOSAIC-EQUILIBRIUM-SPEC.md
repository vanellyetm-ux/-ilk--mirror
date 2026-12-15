# MOSAIC Equilibrium — Checks, Balances & Truth Governance

Version: 1.0-draft. Status: implementation specification; not a claim of deployed protection.

## Mission
MOSAIC records and verifies security-relevant state transitions across repositories and explicitly integrated systems. Every finding carries evidence, provenance, confidence, scope, and disposition. Unknown is a valid result; missing evidence never becomes a pass.

## Authorities
- Observer (Ω): read-only capture of state, origin, timestamp, resource identity, before/after digests, and evidence references. It cannot authorize or mutate.
- Operator (Ψ): proposes a scoped action. It cannot alter or delete original evidence.
- Counterweight: independently checks the observer record, policy decision, target scope, and rollback plan.
- Approver: a distinct human or separately trusted authorization service. It cannot be the observer or operator for the same event.

No component may attest to its own correctness as the sole verifier.

## Event lifecycle
1. Capture a baseline and record its provenance.
2. Observe a change and preserve original evidence.
3. Verify resource identity, integrity, completeness, authorization, and policy.
4. Classify as verified, unresolved, or disproven; threat severity is separate.
5. For confirmed unauthorized IP tampering, wake PONS Sentinel.
6. Propose the smallest reversible containment scope.
7. Obtain independent authorization, unless a narrowly pre-approved emergency policy applies.
8. Execute only the approved action; record its exact target and rollback.
9. Re-test from an independent path.
10. Release only after verification; otherwise remain isolated and escalate.

## Truth and metadata rules
- Preserve raw source data; derived forms reference their source digest and transformation.
- Account for hidden files, ignored files, tags, branches, releases, archives, metadata, generated artifacts, and accessible Git history.
- A hash proves byte equality against a known digest, not authorship, ownership, intent, or truth.
- A signature proves possession of a key under a trust policy, not that the signed statement is true.
- Conflicting or incomplete metadata remains unresolved until reconciled.
- Corrections are new records linked to prior records; never silently rewrite the evidence ledger.

## Fail-safe rules
- Default to read-only and dry-run.
- Quarantine is reversible and preserves evidence.
- No automatic deletion, force-push, history rewrite, secret disclosure, or production deployment.
- Never disable TLS verification to restore connectivity.
- Never shut down the public internet or infrastructure outside the operator's administrative authority.
- Automatic containment is limited to a pre-approved, explicitly owned resource and must have a tested rollback.
- If scope, ownership, baseline, or rollback is uncertain, hold.

## SQEIB preservation
The existing SQEIB basis is a protected invariant. This specification does not redefine, reinterpret, rename, regenerate, normalize, or replace it. Its authoritative source and byte-level baseline must be identified before any test or migration. Until then, treat it as immutable and mark its provenance as pending verification.

## Coverage boundaries
A repository integration can inspect only content and metadata exposed by its granted GitHub permissions. Device and network checks require separately installed agents, platform permissions, and explicit enrollment. No dashboard may claim whole-network coverage from repository access alone.

## Acceptance gates
- Observer and operator identities are distinct.
- Evidence has source, timestamp, digest, and resource scope.
- Unauthorized or missing approvals fail closed.
- Replay, stale approval, mismatched scope, and rollback absence fail closed.
- PONS only wakes for independently verified unauthorized changes to a protected IP asset.
- All containment is scoped, reversible, and logged.
- Tests prove benign changes do not trigger PONS and out-of-scope shutdown is rejected.
