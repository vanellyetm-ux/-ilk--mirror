# OLPIRT Continuous Evolution Charter

Version: 1.0  
Mode: perpetual proposal, finite verified changes  
Branch: feature/mosaic-olpirt-foundation-20261215

## The old code is the lineage
Existing source, original branches, authoritative registries, byte fixtures, and signed releases are the inherited record. They are not disposable scaffolding. New work must identify what it inherits, what it changes, and why.

## New birth: a repeatable cycle
Every improvement follows this cycle:

1. **Remember** — inventory the current source, history, ownership, interfaces, and known constraints.
2. **Observe** — capture reproducible evidence without changing the target.
3. **Understand** — separate verified facts, interpretations, unknowns, and conflicting records.
4. **Imagine** — propose one or more improvements with expected benefit and possible harm.
5. **Isolate** — implement each proposal on a dedicated branch or disposable test fixture.
6. **Challenge** — test correctness, security, compatibility, privacy, performance, accessibility, and failure modes.
7. **Countercheck** — use an independent test or reviewer; do not let the authoring component approve its own work.
8. **Preserve** — retain the prior version, evidence, migration notes, and rollback path.
9. **Offer** — publish a proposal with exact diff, test evidence, risks, and decision required.
10. **Release** — merge or deploy only after explicit approval and passing release gates.
11. **Learn** — record results and feed verified lessons into the next proposal cycle.

The cycle may repeat indefinitely. Each individual change remains bounded, reviewable, and reversible.

## Perpetual motion, translated into engineering
“Perpetual motion” is the metaphor for a continuously renewing improvement process, not a claim of a machine producing energy without input or loss. The system sustains progress through measured feedback, human direction, compute, maintenance, and accountable review.

## Innovation rules
- Proposals may be generated from observed gaps, failing tests, user goals, documented research, and verified operational feedback.
- Novelty is not proof of improvement. A proposal must state a measurable outcome and a falsification test.
- No proposal may weaken an existing security, consent, privacy, provenance, or safety invariant without explicit review.
- Preserve raw inputs and source lineage; derived data must identify its transformation.
- Unknown, unverified, and contradictory findings remain visible as such.
- No self-merging, self-deploying, credential rotation, network blocking, or destructive repair by the proposal loop.

## Protected invariants
- Original branches remain intact.
- SQEIB remains unchanged. Its canonical source has not yet been located in the accessible repository search; no reconstruction or mutation is permitted.
- PONS remains dormant until an independently verified unauthorized change to a registered protected-IP asset.
- Observer remains read-only; Operator proposes; Counterweight independently verifies; approval is separate.
- CANIS retains its existing animal-safety and consent boundaries. Security integration must not repurpose animal-control functions.
- External providers remain opt-in; secrets remain outside source control.
- Network changes require confirmed scope, ownership, approval, and tested rollback.

## Outstanding work register

| Workstream | Current state | Exit evidence |
|---|---|---|
| Repository inventory | 22 isolated branches created across two accounts | Complete per-repo file, history, permissions, dependency and test inventory |
| SILK MIRROR policy core | Initial spec, schema, policy gate and tests committed | Independent review, expanded adversarial tests, signed release manifest |
| OLPIRT / STRIDE adapter | Integration contract committed | Adapter implementation, compatibility tests, consent tests, gateway integration tests |
| Existing PONS implementation | Historical references found in CodEXgen; implementation not yet fully inspected | Read original issuer/verifier sources, compare trust model, preserve lineage, write migration decision |
| SQEIB | Canonical source not found by current exact repository search | Locate authoritative source and original byte fixtures; record hashes; do not edit |
| YAERO | Domain-verification repository included; substantive project identity remains unverified | Confirm authoritative YAERO repository and domain/control context before changes |
| Remaining repositories | Branches staged; no project-specific changes yet | Audit first, then add only relevant, independently tested adapters |
| Device and network coverage | Design only | Explicit enrollment, supported telemetry, owner-approved test plan, before/after evidence |
| Continuous review | Scheduled CI validation to be added | Daily workflow history, retained test result, visible unresolved register |
| Production release | Not authorized by this charter | Separate release approval, threat review, rollback rehearsal and release verification |

## Daily review output
A daily run should report:
- current branch and commit;
- validation result;
- changed files;
- newly failing or missing checks;
- unresolved work items;
- any attempted change to protected invariants;
- a short, evidence-backed next proposal.

The daily run is read-only. It may validate and publish a report artifact. It must not modify source, merge branches, deploy, or actuate network/device controls.

## Completion definition
“Outstanding resolved” means every workstream has a verified disposition: implemented and tested, explicitly deferred with reason, or blocked by missing source/authority/evidence. It does not mean marking unknown work complete.
