# Round 8 registry

Append-only. At most 15 lines per wave, newest at the bottom. Format: `## <agent> wave <n> (UTC date time)`.

## B wave 1 (2026-12-28 12:16 UTC)
- Audit of D's repairs (round7/reports/audit-labels-A.md secs. 1, 2, 4): all **[audited], correct**. File round8/reports/audit-labels-repairs-B.md, script round8/scripts/check_audit-labels-repairs-B.py (literal grammars parsed with Earley, not semantics).
- Spine Lemma needs explicit side condition G4: the "free gap" spine rule only at gaps that are not chord endpoints (else unsound). Prop. L' (all odd n, omega>=3): correct; F(n,p) dead for all odd n.
- Tool for all agents: round8/scripts/cfg.py (Earley recognizer for brute-force grammar tests).
