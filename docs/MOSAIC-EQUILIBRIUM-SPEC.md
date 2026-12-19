# MOSAIC Equilibrium — Checks, Balances & Truth Governance

Version: 1.1-draft. Status: implementation specification; not a claim of deployed protection.

## Mission
MOSAIC records and verifies security-relevant state transitions across repositories and explicitly integrated systems. Every finding carries evidence, provenance, confidence, scope, and disposition. Unknown is a valid result; missing evidence never becomes a pass.

## Authorities
- Observer (Ω): read-only capture of state, origin, timestamp, resource identity, before/after digests, and evidence references. It cannot authorize or mutate.
- Operator (Ψ): proposes a scoped action. It cannot alter or delete original evidence.
- Counterweight: independently checks the observer record, policy decision, target scope, and rollback plan.
- Approver: a distinct human or separately trusted authorization service. It cannot be the observer or operator for the same event.

No component may attest to its own correctness as the sole verifier.

## Universal gate lifecycle
All MOSAIC-governed gates adopt this fail-closed lifecycle:

`OPEN → SUSPECTED → CLOSED → RESTORING → VERIFYING → OPEN`

1. OPEN permits only operations already authorized for that gate and scope.
2. SUSPECTED preserves evidence and pauses proposed mutations while the event is checked.
3. CLOSED denies the affected gate's protected operation when unauthorized tampering is independently confirmed. Unrelated gates remain unchanged.
4. RESTORING uses a trusted, owner-approved source in isolation and preserves the pre-incident state.
5. VERIFYING requires independent integrity, authorization, functionality, and rollback checks.
6. OPEN returns only after all checks pass and a separate approver records the release decision.

Missing, stale, contradictory, or incomplete evidence leaves the gate closed. A new verified tamper event closes it again and starts a new incident sequence; prior evidence is immutable. Repeated event IDs are rejected by the in-process gate record, including after restore/reopen. This cache is not durable across process restarts or distributed observers: production replay resistance requires a persistent append-only event ledger with uniqueness enforcement and independently verified checkpoints. No gate may declare itself restored.

New concepts may be proposed at any gate while it is closed, but they enter a non-executing proposal queue only. Every proposal needs provenance, scope, expected benefit, risks, falsification tests, and rollback. A proposal cannot bypass or reopen a closed gate.

## Event lifecycle
1. Capture a baseline and record its provenance.
2. Observe a change and preserve original evidence.
3. Verify resource identity, integrity, completeness, authorization, and policy.
4. Classify as verified, unresolved, or disproven; threat severity is separate.
5. For confirmed unauthorized tampering of a registered protected-IP asset, wake PONS Sentinel.
6. Close only the affected gate for verified unauthorized tampering.
7. Propose the smallest reversible containment scope.
8. Obtain independent authorization, unless a narrowly pre-approved emergency policy applies.
9. Execute only the approved action; record its exact target and rollback.
10. Restore from a trusted source, independently retest, and reopen only after separate approval.
11. Re-arm monitoring for a later incident without erasing the current incident record.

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
- A gate closure is a policy decision for the enrolled resource, not a command to disconnect a user's entire network.

## SQEIB preservation and network application
The existing SQEIB basis is a protected invariant. This specification does not redefine, reinterpret, rename, regenerate, normalize, or replace it. Its authoritative source and byte-level baseline must be identified before any test or migration. Until then, treat it as immutable and mark its provenance as pending verification.

No network has been enrolled for SQEIB. Network application remains blocked until the canonical artifact and fixtures are located and hashed, the user identifies the exact owner-administered network and target segment, a read-only compatibility assessment passes, and a bounded deployment plus rollback is separately approved. GitHub repository permissions do not grant router, device, ISP, or network control.

## PONS re-arm
PONS may re-enter its monitoring/armed state after each completed incident and may respond to subsequent distinct incidents repeatedly. Every wake requires fresh independent evidence, a registered protected asset, a trusted baseline, no valid scope-matching approval, and a separate approval for any containment action. Retirement never authorizes autonomous action.

## Acceptance gates
- Observer and operator identities are distinct.
- Evidence has source, timestamp, digest, and resource scope.
- Unauthorized or missing approvals fail closed.
- Replay within one gate-record lifetime, stale approval, mismatched scope, and rollback absence fail closed.
- A persistent append-only ledger rejects replay across restarts and observers before production enrollment; the in-memory cache alone is insufficient.
- Confirmed unauthorized tampering closes only the affected enrolled gate.
- A gate cannot reopen without independent clean retest and separate release approval.
- Repeated incidents create new records and re-close the gate.
- PONS only wakes for independently verified unauthorized changes to a registered protected-IP asset.
- All containment is scoped, reversible, and logged.
- Tests prove benign changes do not trigger PONS and out-of-scope shutdown is rejected.

## Coverage boundaries
A repository integration can inspect only content and metadata exposed by its granted GitHub permissions. Device and network checks require separately installed agents, platform permissions, and explicit enrollment. No dashboard may claim whole-network coverage from repository access alone.
