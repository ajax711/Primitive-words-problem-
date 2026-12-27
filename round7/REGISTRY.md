# Round 7 registry

Append-only. At most 15 lines per wave, newest at the bottom. Format: `## <agent> wave <n> (UTC date)`.

## D wave 1 (2026-12-27 22:39 UTC)
- Scouting: reports/scout-D.md (7 audit targets, ranked).
- Theorem P: **[audited], correct with repairs** (reports/audit-theorem-P.md). Lemma F "with the same K" is broken as written; repaired (offsets <= 2mK); not needed if m = 2p-1.
- Wich's dichotomy and d_sigma <= k can be avoided: exponential branch proved directly, r_sigma <= (2n-1)K by node count (D's own argument, unaudited).
- **New claim by D, [written proof, awaiting audit]**: A_G(L) = Omega(sqrt(log L)) for every cycle-free CFG for Q (reports/note-loglog-removal.md). Needs an auditor other than D.
- Trap for anyone using P': determinants of unicyclic components (prod a +- prod b) need not be K-smooth.
- Tests: scripts/check_audit_theoremP_structure.py (16 s), check_audit_theoremP_geometry.py (18 s), no failures.
