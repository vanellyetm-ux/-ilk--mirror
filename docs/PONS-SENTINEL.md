# PONS Sentinel — Dormant IP Protection

Version: 1.0-draft. Default state: DORMANT.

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

## Response ladder
DORMANT → VERIFY → CONTAIN → RECOVER → RETEST → RELEASE.

- DORMANT: no enforcement.
- VERIFY: preserve evidence and compare with baseline.
- CONTAIN: restrict the smallest affected, administrator-controlled resource.
- RECOVER: restore from a verified source in an isolated environment.
- RETEST: independent integrity, authorization, and functionality checks.
- RELEASE: only after independent approval and recorded verification.

## Permitted containment examples
- Revoke a compromised token used by an owned integration.
- Pause a specific repository sync or deployment integration.
- Deny a confirmed malicious egress destination on an owned firewall.
- Isolate an enrolled device or workload from an owned private segment.
- Disable a specific compromised credential or service account.

## Prohibited actions
PONS must not shut down the public internet, unrelated networks, third-party infrastructure, another person's device, or an entire network based only on an alert. It must not delete evidence, destroy original files, rewrite Git history, or automatically remove unknown data.

A network-wide shutdown is not an automatic PONS action. Any exceptional outage procedure requires a separately approved incident plan, explicit administrative authority, impact analysis, and recovery plan.

## SQEIB invariant
SQEIB is preserved byte-for-byte. PONS may verify its baseline and report differences, but may not mutate or redefine it. If the canonical SQEIB source is not yet located, no SQEIB migration or mutation is permitted.
