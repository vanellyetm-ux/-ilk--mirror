import unittest
from tools.gate_lifecycle import (
    GateRecord, GateState, begin_restore, observe_event, rearm_pons, verify_and_reopen,
)


class GateLifecycleTests(unittest.TestCase):
    def test_unverified_suspicion_does_not_close_gate(self):
        rec, _ = observe_event(GateRecord(), event_id="e1", tampering_suspected=True,
                               independently_verified=False, unauthorized=True,
                               resource_in_scope=True)
        self.assertEqual(rec.state, GateState.SUSPECTED)
        self.assertEqual(rec.incident_sequence, 0)

    def test_verified_tampering_closes_only_scoped_gate(self):
        rec, _ = observe_event(GateRecord(), event_id="e2", tampering_suspected=True,
                               independently_verified=True, unauthorized=True,
                               resource_in_scope=True)
        self.assertEqual(rec.state, GateState.CLOSED)
        self.assertEqual(rec.incident_sequence, 1)

    def test_out_of_scope_event_does_not_close_gate(self):
        rec, _ = observe_event(GateRecord(), event_id="e3", tampering_suspected=True,
                               independently_verified=True, unauthorized=True,
                               resource_in_scope=False)
        self.assertEqual(rec.state, GateState.OPEN)

    def test_restore_requires_trusted_approved_isolated_source(self):
        closed = GateRecord(GateState.CLOSED, 1, "e4")
        rec, _ = begin_restore(closed, trusted_source=True, owner_approved=False, isolated=True)
        self.assertEqual(rec.state, GateState.CLOSED)

    def test_reopen_requires_all_checks_and_separate_approver(self):
        restoring = GateRecord(GateState.RESTORING, 1, "e5")
        rec, _ = verify_and_reopen(restoring, independent_retest_passed=True,
                                   authorization_valid=True, functionality_passed=True,
                                   rollback_ready=True, separate_approver=False)
        self.assertEqual(rec.state, GateState.VERIFYING)

    def test_successful_reopen_preserves_incident_history(self):
        restoring = GateRecord(GateState.RESTORING, 2, "e6")
        rec, _ = verify_and_reopen(restoring, independent_retest_passed=True,
                                   authorization_valid=True, functionality_passed=True,
                                   rollback_ready=True, separate_approver=True)
        self.assertEqual(rec.state, GateState.OPEN)
        self.assertEqual(rec.incident_sequence, 2)
        self.assertEqual(rec.last_event_id, "e6")

    def test_pons_can_rearm_repeatedly_without_authorizing_action(self):
        open_gate = GateRecord(GateState.OPEN, 2, "e6")
        rec, msg = rearm_pons(open_gate)
        self.assertEqual(rec, open_gate)
        self.assertIn("no action authorized", msg)

    def test_cannot_rearm_while_closed(self):
        closed = GateRecord(GateState.CLOSED, 1, "e7")
        rec, _ = rearm_pons(closed)
        self.assertEqual(rec, closed)


    def test_replayed_event_is_rejected_even_after_a_newer_event(self):
        first, _ = observe_event(
            GateRecord(), event_id="event-A", tampering_suspected=True,
            independently_verified=True, unauthorized=True, resource_in_scope=True,
        )
        second, _ = observe_event(
            first, event_id="event-B", tampering_suspected=True,
            independently_verified=True, unauthorized=True, resource_in_scope=True,
        )
        replay, message = observe_event(
            second, event_id="event-A", tampering_suspected=True,
            independently_verified=True, unauthorized=True, resource_in_scope=True,
        )
        self.assertEqual(replay, second)
        self.assertIn("Replay rejected", message)
        self.assertEqual(replay.incident_sequence, 2)

    def test_replay_history_survives_restore_and_reopen(self):
        closed, _ = observe_event(
            GateRecord(), event_id="event-C", tampering_suspected=True,
            independently_verified=True, unauthorized=True, resource_in_scope=True,
        )
        restoring, _ = begin_restore(
            closed, trusted_source=True, owner_approved=True, isolated=True,
        )
        reopened, _ = verify_and_reopen(
            restoring, independent_retest_passed=True, authorization_valid=True,
            functionality_passed=True, rollback_ready=True, separate_approver=True,
        )
        replay, message = observe_event(
            reopened, event_id="event-C", tampering_suspected=True,
            independently_verified=True, unauthorized=True, resource_in_scope=True,
        )
        self.assertEqual(replay, reopened)
        self.assertIn("Replay rejected", message)

    def test_rejects_replay_of_legacy_last_event_record(self):
        legacy = GateRecord(GateState.CLOSED, 1, "legacy-event")
        replay, message = observe_event(
            legacy, event_id="legacy-event", tampering_suspected=True,
            independently_verified=True, unauthorized=True, resource_in_scope=True,
        )
        self.assertEqual(replay, legacy)
        self.assertIn("Replay rejected", message)

if __name__ == "__main__":
    unittest.main()
