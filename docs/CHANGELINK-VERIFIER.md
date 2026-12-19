# CHANGELINK — Network-Neutral Change Verifier

Version: 0.1-draft
Status: proposal and reference policy; no network deployment implied.

## Purpose
CHANGELINK is a reversible, flippable, adjustable, mirrorable, and mimicable verifier for interpreting changes across explicitly enrolled systems. It translates observed changes into normalized, evidence-linked events so independent gates can assess them consistently.

CHANGELINK is a new innovation. It does not mutate, replace, or claim to recover SQEIB. Any existing SQEIB source remains a separate immutable lineage until its owner explicitly establishes otherwise.

## Core properties
- **Reversible:** policy/configuration changes are versioned; enforcement actions must have a tested recovery path.
- **Flippable:** each enrolled adapter can switch between OBSERVE, VERIFY, QUARANTINE, and RELEASE modes. Mode changes require authenticated authorization and an audit record.
- **Adjustable:** thresholds and mappings are declarative, versioned, scoped, and reviewable. No silent policy drift.
- **Mirrorable:** independent observers produce comparable event records; mismatches become unresolved rather than silently reconciled.
- **Mimicable:** replay and simulation occur in an isolated fixture or test network. Mimic mode never writes to the live target.
- **Translational:** adapters map native events to a canonical changelink event while retaining the raw event, source identity, timestamp, and digest.

## Gate lifecycle
OPEN → SUSPECTED → CLOSED → RESTORING → VERIFYING → OPEN.

Verified unauthorized tampering closes only the affected enrolled gate. Reopening requires trusted restoration, independent retesting, valid authorization, tested rollback, and a separate approver. Every later incident creates a new event and incident sequence.

New ideas can be proposed while a gate is closed, but only in a non-executing proposal queue. A proposal cannot bypass a closed gate.

## Canonical event fields
Each event records:
- event ID and UTC timestamp;
- enrolled system and exact resource scope;
- adapter identity and native event reference;
- raw-event digest and normalized change description;
- before/after state digests where available;
- actor/authority evidence and approval reference;
- independent verifier result and confidence;
- disposition: verified, unresolved, or disproven;
- gate state, incident sequence, and recovery reference.

Missing data remains explicitly unknown. A digest proves equality to a known byte sequence, not authorship, ownership, intent, or truth.

## Network coverage and deployment
CHANGELINK is network-neutral, not globally privileged. It can be integrated with owner-administered networks through separate, explicitly enrolled adapters and credentials. Each integration must identify:
1. the network owner and administrator;
2. the exact gateway, segment, systems, and permitted telemetry;
3. supported adapter and read-only permissions;
4. data minimization, retention, and privacy boundaries;
5. test fixtures and a bounded validation plan;
6. independent approval and a tested rollback;
7. monitoring, incident response, and revocation procedures.

No universal deployment to "all networks" is possible or authorized by this specification. It must never scan, configure, block, mirror, mimic, or deploy to third-party networks without their authorization. Public web services can be integrated only through their documented, authorized APIs and scopes.

## Safe rollout sequence
1. Offline reference tests.
2. Read-only observation on one explicitly enrolled test segment.
3. Independent comparison of mirrored event records.
4. Mimic/replay tests in an isolated environment.
5. Owner-approved, narrowly scoped enforcement trial with tested recovery.
6. Per-integration review before expanding to another owned segment.

## Security invariants
- Default to OBSERVE; no live actuation by the verifier itself.
- Observer, operator, independent verifier, and approver are distinct roles.
- No self-approval, self-merging, or self-deployment.
- No broad network shutdown, credential revocation, or destructive repair from an anomaly alone.
- Preserve raw evidence and append corrections rather than rewriting history.
- If ownership, scope, source integrity, or recovery is uncertain, hold.
