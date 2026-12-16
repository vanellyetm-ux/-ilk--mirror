import unittest
from tools.changelink_adapter import Enrollment, FixtureSource, collect_changes


class ReadOnlyAdapterTests(unittest.TestCase):
    def setUp(self):
        self.fixture = {
            "event_id": "fixture-001",
            "timestamp_utc": "2026-12-15T23:30:00Z",
            "resource_scope": "lab-segment/router-a",
            "adapter_id": "fixture-adapter",
            "native_event_ref": "fixture-event-1",
            "raw_event": {"operation": "config-read", "result": "changed"},
            "normalized_change": "router configuration changed",
            "before_digest": "a" * 64,
            "after_digest": "b" * 64,
            "independent_verification": None,
        }
        self.enrollment = Enrollment(
            system_id="owned-test-lab",
            allowed_scope_prefix="lab-segment",
            owner_authorized=True,
            telemetry_read_only=True,
        )

    def test_fixture_translates_in_scope_events(self):
        result = collect_changes(FixtureSource([self.fixture]), self.enrollment)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].system_id, "owned-test-lab")
        self.assertEqual(result[0].disposition.value, "unresolved")

    def test_out_of_scope_events_are_not_collected(self):
        outside = dict(self.fixture, resource_scope="other-segment/router-b")
        self.assertEqual(collect_changes(FixtureSource([outside]), self.enrollment), [])

    def test_requires_owner_authorization(self):
        enrollment = Enrollment("owned-test-lab", "lab-segment", False, True)
        with self.assertRaises(PermissionError):
            collect_changes(FixtureSource([self.fixture]), enrollment)

    def test_requires_read_only_telemetry(self):
        enrollment = Enrollment("owned-test-lab", "lab-segment", True, False)
        with self.assertRaises(PermissionError):
            collect_changes(FixtureSource([self.fixture]), enrollment)

    def test_requires_exact_scope(self):
        enrollment = Enrollment("owned-test-lab", "", True, True)
        with self.assertRaises(ValueError):
            collect_changes(FixtureSource([self.fixture]), enrollment)


if __name__ == "__main__":
    unittest.main()
