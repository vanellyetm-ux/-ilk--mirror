"""MOSAIC policy gate. Standard-library only; evaluates decisions, never actuates."""
from __future__ import annotations
import hashlib
import json
from typing import Any

PONS_WAKE_CLASS = "confirmed_tampering"
ALLOWED_CONTAINMENT = {
    "revoke_compromised_token",
    "pause_owned_repository_sync",
    "block_confirmed_egress_on_owned_firewall",
    "isolate_enrolled_device_from_owned_segment",
    "disable_compromised_service_account",
}

def canonical_digest(value: dict[str, Any]) -> str:
    """SHA-256 fingerprint of canonical JSON; not proof of authorship or truth."""
    payload = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()

def pons_should_wake(event: dict[str, Any]) -> bool:
    resource = event.get("resource", {})
    evidence = event.get("evidence", {})
    authorization = event.get("authorization", {})
    observer = event.get("observer", {})
    operator = event.get("operator", {})
    approver_id = authorization.get("approver_id")
    return all((
        resource.get("protected_ip") is True,
        resource.get("owner_controlled") is True,
        event.get("classification") == PONS_WAKE_CLASS,
        evidence.get("independently_verified") is True,
        bool(evidence.get("baseline_sha256")),
        bool(evidence.get("observed_sha256")),
        evidence.get("baseline_sha256") != evidence.get("observed_sha256"),
        authorization.get("approved") is not True,
        observer.get("read_only") is True,
        observer.get("id") != operator.get("id"),
        approver_id not in {observer.get("id"), operator.get("id")},
    ))

def authorize_containment(event: dict[str, Any], action: str, target_is_owned: bool,
                          reversible: bool, rollback_tested: bool) -> tuple[bool, str]:
    """Return a decision only; never execute the proposed containment."""
    auth = event.get("authorization", {})
    observer = event.get("observer", {})
    operator = event.get("operator", {})
    approver = auth.get("approver_id")
    if action not in ALLOWED_CONTAINMENT:
        return False, "Action is outside the permitted narrow containment set."
    if not target_is_owned or event.get("resource", {}).get("owner_controlled") is not True:
        return False, "Target ownership/control is not established."
    if not reversible or not rollback_tested:
        return False, "Containment must be reversible with a tested rollback."
    if auth.get("approved") is not True or not approver:
        return False, "Independent approval is required."
    if approver in {observer.get("id"), operator.get("id")}:
        return False, "Observer/operator cannot approve their own action."
    if observer.get("id") == operator.get("id"):
        return False, "Observer and operator must be separate authorities."
    if event.get("classification") != PONS_WAKE_CLASS:
        return False, "Confirmed tampering classification is required."
    if not auth.get("scope"):
        return False, "Explicit resource scope is required."
    return True, "Approved for execution by a separately reviewed adapter."

def validate_event(event: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    required = {"protocol", "event_id", "timestamp_utc", "resource", "operation",
                "observer", "evidence", "classification", "operator",
                "authorization", "disposition"}
    missing = sorted(required - set(event))
    if missing:
        return ["Missing required fields: " + ", ".join(missing)]
    if event["protocol"] != "MOSAIC-1":
        errors.append("Unsupported protocol version.")
    if event["observer"].get("read_only") is not True:
        errors.append("Observer must be read-only.")
    if event["observer"].get("id") == event["operator"].get("id"):
        errors.append("Observer and operator identities must differ.")
    if event["classification"] == PONS_WAKE_CLASS and not pons_should_wake(event):
        errors.append("PONS wake conditions are not independently established.")
    return errors
