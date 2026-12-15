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

def _scope_covers(scope: str, resource_id: str) -> bool:
    """Require exact resource scope or a path-delimited parent scope."""
    return bool(scope and resource_id and
                (resource_id == scope or resource_id.startswith(scope.rstrip("/") + "/")))

def _valid_approval(event: dict[str, Any]) -> bool:
    auth = event.get("authorization", {})
    evidence = event.get("evidence", {})
    resource_id = event.get("resource", {}).get("id", "")
    return (
        auth.get("approved") is True
        and bool(evidence.get("approval_reference"))
        and _scope_covers(auth.get("scope", ""), resource_id)
        and bool(auth.get("approver_id"))
        and auth.get("approver_id") not in {
            event.get("observer", {}).get("id"),
            event.get("operator", {}).get("id"),
        }
    )

def pons_should_wake(event: dict[str, Any]) -> bool:
    resource = event.get("resource", {})
    evidence = event.get("evidence", {})
    observer = event.get("observer", {})
    operator = event.get("operator", {})
    return all((
        resource.get("protected_ip") is True,
        resource.get("owner_controlled") is True,
        event.get("classification") == PONS_WAKE_CLASS,
        evidence.get("independently_verified") is True,
        bool(evidence.get("baseline_sha256")),
        bool(evidence.get("observed_sha256")),
        evidence.get("baseline_sha256") != evidence.get("observed_sha256"),
        not _valid_approval(event),
        observer.get("read_only") is True,
        observer.get("id") != operator.get("id"),
    ))

def authorize_containment(event: dict[str, Any], action: str, target_is_owned: bool,
                          reversible: bool, rollback_tested: bool) -> tuple[bool, str]:
    """Return a decision only; never execute the proposed containment."""
    auth = event.get("authorization", {})
    evidence = event.get("evidence", {})
    resource = event.get("resource", {})
    observer = event.get("observer", {})
    operator = event.get("operator", {})
    if action not in ALLOWED_CONTAINMENT:
        return False, "Action is outside the permitted narrow containment set."
    if not target_is_owned or resource.get("owner_controlled") is not True:
        return False, "Target ownership/control is not established."
    if not reversible or not rollback_tested:
        return False, "Containment must be reversible with a tested rollback."
    if not _valid_approval(event):
        return False, "Independent, scope-matching approval is required."
    if observer.get("read_only") is not True or observer.get("id") == operator.get("id"):
        return False, "Observer must be read-only and separate from the operator."
    if event.get("classification") != PONS_WAKE_CLASS:
        return False, "Confirmed tampering classification is required."
    if evidence.get("independently_verified") is not True:
        return False, "Independent evidence verification is required."
    if evidence.get("baseline_sha256") == evidence.get("observed_sha256"):
        return False, "No verified integrity difference exists."
    return True, "Policy gate passed; a separately reviewed adapter may execute the scoped action."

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
    if event["classification"] == PONS_WAKE_CLASS and not (
        pons_should_wake(event) or _valid_approval(event)
    ):
        errors.append("PONS wake conditions or valid approval are not established.")
    return errors
