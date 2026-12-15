import unittest
from tools.mosaic_guard import authorize_containment, pons_should_wake, validate_event

def event_fixture():
    return {
        "protocol": "MOSAIC-1", "event_id": "event-000001",
        "timestamp_utc": "2026-12-15T12:00:00Z",
        "resource": {"id": "repo:owner/project/path/script.py", "kind": "repository_file",
                     "owner_controlled": True, "protected_ip": True},
        "operation": "modify",
        "observer": {"id": "observer-1", "read_only": True},
        "evidence": {"source": "trusted-baseline-comparison", "baseline_sha256": "a"*64,
                     "observed_sha256": "b"*64, "independently_verified": True,
                     "approval_reference": None},
        "classification": "confirmed_tampering",
        "operator": {"id": "operator-1", "proposed_action": "revoke_compromised_token"},
        "authorization": {"approved": False, "approver_id": None,
                          "scope": "repo:owner/project", "preapproved_emergency_policy": False},
        "disposition": "hold",
    }

class MosaicGuardTests(unittest.TestCase):
    def test_confirmed_ip_tamper_wakes_pons(self):
        self.assertTrue(pons_should_wake(event_fixture()))
    def test_unresolved_event_does_not_wake_pons(self):
        event = event_fixture(); event["classification"] = "unresolved"
        self.assertFalse(pons_should_wake(event))
    def test_unregistered_asset_does_not_wake_pons(self):
        event = event_fixture(); event["resource"]["protected_ip"] = False
        self.assertFalse(pons_should_wake(event))
    def test_unverified_change_does_not_wake_pons(self):
        event = event_fixture(); event["evidence"]["independently_verified"] = False
        self.assertFalse(pons_should_wake(event))
    def test_observer_operator_separation(self):
        event = event_fixture(); event["operator"]["id"] = event["observer"]["id"]
        self.assertIn("Observer and operator identities must differ.", validate_event(event))
    def test_no_broad_network_shutdown(self):
        ok, reason = authorize_containment(event_fixture(), "shutdown_entire_network",
                                           True, True, True)
        self.assertFalse(ok); self.assertIn("outside", reason)
    def test_approval_and_rollback_required(self):
        ok, _ = authorize_containment(event_fixture(), "revoke_compromised_token",
                                      True, True, True)
        self.assertFalse(ok)
    def test_approved_scoped_reversible_action(self):
        event = event_fixture(); event["authorization"]["approved"] = True
        event["authorization"]["approver_id"] = "independent-approver"
        ok, _ = authorize_containment(event, "revoke_compromised_token", True, True, True)
        self.assertTrue(ok)

if __name__ == "__main__":
    unittest.main()
