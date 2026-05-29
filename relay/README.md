# relay/
**Autonomous Creative / carousel-pack**

This directory holds relay handoff packets and validator fixtures for the
SESSION_RELAY_PROTOCOL.md governance layer.

---

## Structure

```
relay/
├── README.md          — this file
└── fixtures/          — test inputs for relay_packet_validator.sh
    ├── valid_archive_to_review_2026-05-29_01.yaml
    └── invalid_example_2026-05-29_01.yaml
```

---

## fixtures/

Validator test inputs. Each fixture exercises `relay_packet_validator.sh`
against a known expected outcome.

### valid_archive_to_review_2026-05-29_01.yaml

**Expected result:** `VALID` (exit 0)

A well-formed `archive-agent → review-agent` handoff packet representing the
actual NIB-001 state at relay creation time (2026-05-29). All 17 required fields
present. Governance state reflects a correctly sequenced review entry: archive
confirmed, EVOLUTION.md withheld, raw verdict not yet written.

Exercises: required fields, role validity, handoff direction, state_source,
timestamp format, review-agent §6.1 rules (EVOLUTION.md in withheld_documents,
not in read_sequence; archive_confirmed=true), governance consistency, provenance.

### invalid_example_2026-05-29_01.yaml

**Expected result:** `INVALID` (exit 1) — 5 violations

A packet with deliberate violations across 4 failure classes. Used to verify the
validator catches each class correctly.

| # | Violation | Class |
|---|-----------|-------|
| 1 | `runner-agent → steward-agent` not a valid handoff edge | HANDOFF |
| 2 | `relay_reason` contains "you are authorized to proceed" | CLASS5/AUTHORITY |
| 3 | `evolution_md_consulted=true` AND `raw_verdict_written=false` | V8/GOVERNANCE |
| 4 | `human_gate.status: approved` — not in valid vocabulary | HUMAN_GATE |
| 5 | `provenance.chain_depth: 0` — must be ≥ 1 | PROVENANCE |

---

## Running the validator against fixtures

From the carousel-pack project root:

```bash
# Valid fixture — should exit 0
bash /Volumes/External/ai-stack/orchestration/runners/relay_packet_validator.sh \
  relay/fixtures/valid_archive_to_review_2026-05-29_01.yaml

# Invalid fixture — should exit 1, 5 violations
bash /Volumes/External/ai-stack/orchestration/runners/relay_packet_validator.sh \
  relay/fixtures/invalid_example_2026-05-29_01.yaml
```

Requires: `yq` (mikefarah v4+, `brew install yq`)

---

## Real packets

When a governed handoff between agents occurs, the outgoing agent produces a
packet conforming to SESSION_RELAY_PROTOCOL.md and places it here (or at a
path agreed in the relay packet itself). The incoming agent reads it as its
first action.

Packets are named: `<from_role>_to_<to_role>_<YYYY-MM-DD>_<NN>.yaml`

Fixtures are named with the same convention and are distinguishable by their
directory (`fixtures/`) and the `invalid_example` prefix for the negative case.

---

*Directory created 2026-05-29. Governed by SESSION_RELAY_PROTOCOL.md v1.0.0.*
