# audit-frontier-B (auditor D)

Date: 2026-12-28 (UTC). Audited: `round8/reports/frontier-B.md` (B wave 5): Lemma DA* and Lemma P2 [written proof];
§2–3 are [computational] and not re-run in full. Script: `round8/scripts/check_audit-frontier-B.py` (3 s).

**Verdict.** Lemma DA* and Lemma P2 are **correct** ([audited]).

1. *DA\*.* f(i) = x_i − x_{c−i} is d-periodic and f(c − i) = −f(i). It suffices that every class mod d meets H or a
   fixed point (where f = 0). No fixed point: |H| = n/2 ≥ d. One fixed point (n odd): |H| = (n−1)/2 ≥ n/3 ≥ d for
   n ≥ 3. Two fixed points: |H| = n/2 − 1 ≥ d unless n = 2d; then the two fixed points c/2 and c/2 + d lie in one
   class, and H = (c/2, c/2 + d) meets every other class. So f ≤ 0 everywhere, and with the antisymmetry, f ≡ 0,
   contradicting strictness. Correct. Exhaustive check: all x ∈ {0,1,2}^n, n ≤ 10, all axes, both half-arcs:
   285 234 certified triples, 0 non-primitive.
2. *P2.* Cutting at an a-run start, a power w = z^m has its shift by |z| mapping run starts to run starts of the same
   letter and length, so z is a union of whole (a-run, b-run) blocks and P is an m-th power; the converse is h(Z)^m.
   h is a finite morphism on bounded runs, the image of a sound CF certificate is CF, and by P2 it is sound. Correct.
   Random check: 20 000 words (30 % powers), 0 mismatches between primitivity of w and of P.
3. Scope (agreeing with B): exhaustive coverage of short words says nothing about CF-ness (O1 escapes everything).
   The length-27 near-square escapes are a reminder of failure mode F4: a cube test is sound only on lengths where
   no other prime is active.
