import unittest
from tools.changelink_verifier import (
    Disposition, may_close_gate, may_deploy_adapter, may_reopen_gate,
    translate_change,
)


def event(**overrides):
    values = dict(
        event_id="cl-001", timestamp_utc="2026-12-15T23:00:00Z",
        system_id="owned-lab", resource_scope="segment-a/router-1",
        adapter_id="adapter-test", native_event_ref="native-99",
        raw_event={"action": "config-change", "actor": "test-user"},
        normalized_change="router configuration changed",
        before_digest="a" * 64, after_digest="b" * 64,
        independent_verification=True,
    )
    values.update(overrides)
    return translate_change(**values)


class ChangeLinkTests(unittest.TestCase):
    def test_translation_preserves_raw_event_digest(self):
        item = event()
        self.assertEqual(len(item.raw_digest), 64)
        self.assertEqual(item.disposition, Disposition.VERIFIED)

    def test_missing_independent_check_stays_unresolved(self):
        self.assertEqual(event(independent_verification=None).disposition,
                         Disposition.UNRESOLVED)

    def test_disproved_check_does_not_close_gate(self):
        item = event(independent_verification=False)
        self.assertFalse(may_close_gate(item, enrolled_system_id="owned-lab",
                                        authorized_scope_prefix="segment-a"))

    def test_wrong_system_or_scope_does_not_close_gate(self):
        item = event()
        self.assertFalse(may_close_gate(item, enrolled_system_id="other-lab",
                                        authorized_scope_prefix="segment-a"))
        self.assertFalse(may_close_gate(item, enrolled_system_id="owned-lab",
                                        authorized_scope_prefix="segment-b"))

    def test_verified_change_closes_only_enrolled_scope(self):
        self.assertTrue(may_close_gate(event(), enrolled_system_id="owned-lab",
                                       authorized_scope_prefix="segment-a"))

    def test_reopen_requires_every_independent_condition(self):
        self.assertFalse(may_reopen_gate(
            trusted_restore=True, independent_retest=True, valid_authorization=True,
            rollback_tested=True, separate_approver=False))
        self.assertTrue(may_reopen_gate(
            trusted_restore=True, independent_retest=True, valid_authorization=True,
            rollback_tested=True, separate_approver=True))

    def test_adapter_deployment_is_per_network_and_explicit(self):
        self.assertFalse(may_deploy_adapter(
            owner_authorized=True, explicit_enrollment=False, bounded_scope=True,
            read_only_test_passed=True, independent_review=True, rollback_tested=True))
        self.assertTrue(may_deploy_adapter(
            owner_authorized=True, explicit_enrollment=True, bounded_scope=True,
            read_only_test_passed=True, independent_review=True, rollback_tested=True))

    def test_missing_scope_rejected(self):
        with self.assertRaises(ValueError):
            event(resource_scope="")


if __name__ == "__main__":
    unittest.main()
