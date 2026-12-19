"""Reusable fail-closed gate lifecycle; policy decisions only, no network actuation."""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class GateState(str, Enum):
    OPEN = "OPEN"
    SUSPECTED = "SUSPECTED"
    CLOSED = "CLOSED"
    RESTORING = "RESTORING"
    VERIFYING = "VERIFYING"


@dataclass(frozen=True)
class GateRecord:
    state: GateState = GateState.OPEN
    incident_sequence: int = 0
    last_event_id: str = ""


def observe_event(record: GateRecord, *, event_id: str, tampering_suspected: bool,
                  independently_verified: bool, unauthorized: bool,
                  resource_in_scope: bool) -> tuple[GateRecord, str]:
    """Close only this enrolled gate on independently verified unauthorized tampering."""
    if not event_id or not resource_in_scope:
        return record, "Hold: event identity or enrolled scope is missing."
    if tampering_suspected and not (independently_verified and unauthorized):
        return GateRecord(GateState.SUSPECTED, record.incident_sequence, event_id), (
            "Suspected event: preserve evidence; do not mutate or reopen."
        )
    if tampering_suspected and independently_verified and unauthorized:
        return GateRecord(GateState.CLOSED, record.incident_sequence + 1, event_id), (
            "Affected gate closed; evidence preserved; independent recovery required."
        )
    return record, "No verified unauthorized tampering; gate state unchanged."


def begin_restore(record: GateRecord, *, trusted_source: bool,
                  owner_approved: bool, isolated: bool) -> tuple[GateRecord, str]:
    if record.state != GateState.CLOSED:
        return record, "Restore denied: gate is not closed."
    if not (trusted_source and owner_approved and isolated):
        return record, "Restore denied: trusted, approved, isolated recovery is required."
    return GateRecord(GateState.RESTORING, record.incident_sequence, record.last_event_id), (
        "Restoration may proceed in isolation; original evidence remains preserved."
    )


def verify_and_reopen(record: GateRecord, *, independent_retest_passed: bool,
                      authorization_valid: bool, functionality_passed: bool,
                      rollback_ready: bool, separate_approver: bool) -> tuple[GateRecord, str]:
    if record.state != GateState.RESTORING:
        return record, "Reopen denied: gate is not in RESTORING."
    if not all((independent_retest_passed, authorization_valid, functionality_passed,
                rollback_ready, separate_approver)):
        return GateRecord(GateState.VERIFYING, record.incident_sequence, record.last_event_id), (
            "Gate remains closed pending every independent release check."
        )
    return GateRecord(GateState.OPEN, record.incident_sequence, record.last_event_id), (
        "Gate reopened after independent verification and separate approval."
    )


def rearm_pons(record: GateRecord) -> tuple[GateRecord, str]:
    """Re-arm monitoring after a completed cycle; this never authorizes enforcement."""
    if record.state != GateState.OPEN:
        return record, "PONS re-arm deferred: gate must first be restored and reopened."
    return record, "PONS monitoring re-armed for a new, distinct incident; no action authorized."
