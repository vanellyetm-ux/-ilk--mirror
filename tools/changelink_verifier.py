"""CHANGELINK reference verifier: normalize change evidence; never actuate networks."""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from hashlib import sha256
import json
from typing import Any


class Mode(str, Enum):
    OBSERVE = "OBSERVE"
    VERIFY = "VERIFY"
    QUARANTINE = "QUARANTINE"
    RELEASE = "RELEASE"


class Disposition(str, Enum):
    VERIFIED = "verified"
    UNRESOLVED = "unresolved"
    DISPROVEN = "disproven"


@dataclass(frozen=True)
class ChangeEvent:
    event_id: str
    timestamp_utc: str
    system_id: str
    resource_scope: str
    adapter_id: str
    native_event_ref: str
    raw_digest: str
    normalized_change: str
    before_digest: str | None
    after_digest: str | None
    disposition: Disposition
    confidence: str


def digest_raw_event(raw: dict[str, Any]) -> str:
    payload = json.dumps(raw, sort_keys=True, separators=(",", ":"),
                         ensure_ascii=False).encode("utf-8")
    return sha256(payload).hexdigest()


def translate_change(*, event_id: str, timestamp_utc: str, system_id: str,
                     resource_scope: str, adapter_id: str, native_event_ref: str,
                     raw_event: dict[str, Any], normalized_change: str,
                     before_digest: str | None, after_digest: str | None,
                     independent_verification: bool | None) -> ChangeEvent:
    """Translate a native event without losing its raw-event fingerprint."""
    required = (event_id, timestamp_utc, system_id, resource_scope,
                adapter_id, native_event_ref, normalized_change)
    if not all(required):
        raise ValueError("Event identity, scope, provenance, and translation are required.")
    if independent_verification is True and before_digest and after_digest:
        disposition, confidence = Disposition.VERIFIED, "independently-verified"
    elif independent_verification is False:
        disposition, confidence = Disposition.DISPROVEN, "independent-check-disproved"
    else:
        disposition, confidence = Disposition.UNRESOLVED, "insufficient-evidence"
    return ChangeEvent(
        event_id, timestamp_utc, system_id, resource_scope, adapter_id,
        native_event_ref, digest_raw_event(raw_event), normalized_change,
        before_digest, after_digest, disposition, confidence
    )


def may_close_gate(event: ChangeEvent, *, enrolled_system_id: str,
                   authorized_scope_prefix: str) -> bool:
    """Return a policy decision only; callers must not treat this as actuation."""
    in_scope = (
        event.system_id == enrolled_system_id
        and bool(authorized_scope_prefix)
        and (event.resource_scope == authorized_scope_prefix
             or event.resource_scope.startswith(authorized_scope_prefix.rstrip("/") + "/"))
    )
    return in_scope and event.disposition == Disposition.VERIFIED


def may_reopen_gate(*, trusted_restore: bool, independent_retest: bool,
                    valid_authorization: bool, rollback_tested: bool,
                    separate_approver: bool) -> bool:
    return all((trusted_restore, independent_retest, valid_authorization,
                rollback_tested, separate_approver))


def may_deploy_adapter(*, owner_authorized: bool, explicit_enrollment: bool,
                       bounded_scope: bool, read_only_test_passed: bool,
                       independent_review: bool, rollback_tested: bool) -> bool:
    """Per-integration gate; never grants global or third-party network access."""
    return all((owner_authorized, explicit_enrollment, bounded_scope,
                read_only_test_passed, independent_review, rollback_tested))
