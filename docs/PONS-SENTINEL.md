# PONS Sentinel — Dormant IP Protection

Version: 1.1-draft. Default state: DORMANT.

## Wake condition
PONS wakes only when all conditions are true:
1. The resource is registered in the protected-IP inventory.
2. A trusted baseline exists for that exact resource.
3. An independent verifier confirms an unauthorized integrity change.
4. The event is not explained by a valid, scope-matching approval.
5. Evidence and timestamps are preserved.

A scan alert, unfamiliar file, changed timestamp, network anomaly, or unverified accusation alone is insufficient.

## Protected assets
The inventory may include source files, scripts, original specifications, registries, designs, language fixtures, cryptographic manifests, and other user-designated works. Each record must include an owner assertion, source location, baseline digest, registration time, and provenance status. Registration records a claim and custody evidence; it is not a substitute for legal title adjudication.

PONS protects recorded artifacts and registered provenance. It cannot monitor private thoughts, prove ownership of an unrecorded idea, or infer that another person accessed a thought.

## Reusable gate lifecycle
Every participating gate uses the same fail-closed state machine:

`OPEN → SUSPECTED → CLOSED → RESTORING → VERIFYING → OPEN`

- OPEN: normal, explicitly scoped operation.
- SUSPECTED: preserve evidence; pause any proposed mutation while identity, baseline, authorization, and scope are checked.
- CLOSED: deny the affected gate's protected operation after independently verified unauthorized tampering. Do not close unrelated gates or systems.
- RESTORING: restore only from a trusted, owner-approved source in an isolated workspace; preserve the pre-incident state.
- VERIFYING: independent checks confirm integrity, authorization, functionality, and rollback readiness.
- OPEN: reopen only after all required checks pass and a separate approver records the release decision.

Unknown, contradictory, stale, or incomplete evidence never reopens a gate. A new anomaly closes the affected gate again, increments its incident sequence, and starts a fresh verification cycle. A restored gate does not erase its prior incident history.

## New proposals at other gates
Any gate may accept new ideas while closed, but only into a non-executing proposal queue. Proposals must carry source lineage, a measurable intended benefit, risk analysis, falsification tests, owner/scope, and rollback plan. They cannot change protected state, authorize themselves, or bypass a closed gate. Each proposal is isolated and independently tested before approval.

## PONS re-arm and retirement
PONS may return from DORMANT/retired monitoring to ARMED for a later incident as many times as necessary. Each re-arm is a new incident cycle with a new event ID and preserved evidence. Re-arming is not permission to act: the wake conditions and independent approval requirements apply afresh every time. After recovery and release, PONS returns to DORMANT/ARMED-watch according to the configured policy; it never self-authorizes containment.

## Response ladder
DORMANT → VERIFY → CONTAIN → RECOVER → RETEST → RELEASE → RE-ARM.
- DORMANT: no enforcement.
- VERIFY: preserve evidence and compare with baseline.
- CONTAIN: restrict the smallest affected, administrator-controlled resource.
- RECOVER: restore from a verified source in an isolated environment.
- RETEST: independent integrity, authorization, and functionality checks.
- RELEASE: only after independent approval and recorded verification.
- RE-ARM: preserve the incident record and make PONS eligible to evaluate a future, distinct incident.

## Permitted containment examples
- Revoke a compromised token used by an owned integration.
- Pause a specific repository sync or deployment integration.
- Deny a confirmed malicious egress destination on an owned firewall.
- Isolate an enrolled device or workload from an owned private segment.
- Disable a specific compromised credential or service account.

## Prohibited actions
PONS must not shut down the public internet, unrelated networks, third-party infrastructure, another person's device, or an entire network based only on an alert. It must not delete evidence, destroy original files, rewrite Git history, or automatically remove unknown data.

A network-wide shutdown is not an automatic PONS action. Any exceptional outage procedure requires a separately approved incident plan, explicit administrative authority, impact analysis, and recovery plan.

## SQEIB invariant and network boundary
SQEIB is preserved byte-for-byte. PONS may verify its baseline and report differences, but may not mutate or redefine it. If the canonical SQEIB source and original byte fixtures are not located, no SQEIB migration, deployment, network binding, or mutation is permitted.

Applying SQEIB to a network requires a separately identified, owner-administered network, a verified canonical SQEIB artifact and digest, a read-only compatibility assessment, explicit enrollment, a bounded test segment, independent approval, and a tested rollback. Repository access does not imply network access or deployment authority.
