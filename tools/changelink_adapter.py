"""Read-only CHANGELINK adapter contract and offline fixture adapter.

No sockets, device APIs, router APIs, or network writes are performed here.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Protocol

from tools.changelink_verifier import ChangeEvent, translate_change


@dataclass(frozen=True)
class Enrollment:
    system_id: str
    allowed_scope_prefix: str
    owner_authorized: bool
    telemetry_read_only: bool


class ReadOnlySource(Protocol):
    def read_events(self) -> list[dict[str, Any]]:
        """Return source events without mutating the source."""


class FixtureSource:
    """Deterministic offline source used for tests and adapter development."""
    def __init__(self, events: list[dict[str, Any]]) -> None:
        self._events = tuple(dict(item) for item in events)

    def read_events(self) -> list[dict[str, Any]]:
        return [dict(item) for item in self._events]


def collect_changes(source: ReadOnlySource, enrollment: Enrollment) -> list[ChangeEvent]:
    """Translate read-only events only when enrollment is explicitly authorized."""
    if not enrollment.owner_authorized or not enrollment.telemetry_read_only:
        raise PermissionError("Owner authorization and read-only telemetry are required.")
    if not enrollment.system_id or not enrollment.allowed_scope_prefix:
        raise ValueError("An exact enrolled system and scope are required.")

    translated: list[ChangeEvent] = []
    for raw in source.read_events():
        resource_scope = str(raw.get("resource_scope", ""))
        if not (resource_scope == enrollment.allowed_scope_prefix or
                resource_scope.startswith(enrollment.allowed_scope_prefix.rstrip("/") + "/")):
            continue
        translated.append(translate_change(
            event_id=str(raw.get("event_id", "")),
            timestamp_utc=str(raw.get("timestamp_utc", "")),
            system_id=enrollment.system_id,
            resource_scope=resource_scope,
            adapter_id=str(raw.get("adapter_id", "")),
            native_event_ref=str(raw.get("native_event_ref", "")),
            raw_event=raw.get("raw_event", {}),
            normalized_change=str(raw.get("normalized_change", "")),
            before_digest=raw.get("before_digest"),
            after_digest=raw.get("after_digest"),
            independent_verification=raw.get("independent_verification"),
        ))
    return translated
