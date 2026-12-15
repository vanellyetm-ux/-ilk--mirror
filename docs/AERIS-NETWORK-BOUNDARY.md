# AERIS — Network Integrity & Healthy Connectivity

Version: 1.0-draft. Mode: observe-first; least privilege.

## Scope
AERIS checks explicitly enrolled, administrator-controlled endpoints and network equipment. It is not a universal network sensor and cannot inspect devices or infrastructure without authorization and suitable instrumentation.

## Checks
- DNS resolver configuration and unexpected changes.
- Route tables, default gateways, and route changes.
- Listening services and exposed management interfaces.
- TLS certificate validation, protocol versions, and expiry.
- Firewall rules and egress destinations.
- Device enrollment, patch level, and endpoint security posture.
- Connection freshness, failures, latency, and service availability.

## Remediation
1. Capture current configuration and recovery instructions.
2. Compare against a user-approved baseline.
3. Identify the exact affected resource and confidence.
4. Propose the smallest reversible correction.
5. Require approval for configuration changes.
6. Apply only to an owned/administered device or segment.
7. Re-test DNS, routing, TLS, and application reachability.
8. Retain before/after evidence and rollback.

## Safety invariants
- Never disable certificate verification.
- Never silently replace DNS or routing settings.
- Never block broad address ranges based on an unverified indicator.
- Never disrupt emergency services or unrelated users.
- Preserve legitimate connectivity; prefer narrow deny rules over network shutdown.
- If no verified fault exists, do not change the network.

## Device integration
Android, router, ISP gateway, browser, and cloud integrations each need their own supported telemetry and explicit permissions. A GitHub branch does not install an agent on a phone or router.
