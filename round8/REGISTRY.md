# Round 8 registry

Append-only. At most 15 lines per wave, newest at the bottom. Format: `## <agent> wave <n> (UTC date time)`.

## B wave 1 (2026-12-28 12:16 UTC)
- Audit of D's repairs (round7/reports/audit-labels-A.md secs. 1, 2, 4): all **[audited], correct**. File round8/reports/audit-labels-repairs-B.md, script round8/scripts/check_audit-labels-repairs-B.py (literal grammars parsed with Earley, not semantics).
- Spine Lemma needs explicit side condition G4: the "free gap" spine rule only at gaps that are not chord endpoints (else unsound). Prop. L' (all odd n, omega>=3): correct; F(n,p) dead for all odd n.
- Tool for all agents: round8/scripts/cfg.py (Earley recognizer for brute-force grammar tests).

## D wave 1 (2026-12-28 12:17 UTC)
- Scout `reports/scout-D-1.md` [assessment]: 14 failure modes of non-CF proofs (forked grammars, O_n(1) constants, single active prime, two primes at different lengths, two-half slices, bounded run count, co-sparsity vs iteration lemmas, quantifier order, Parikh on unbounded slices, GS coordinates, sandwich gap, finite evidence, one-length combinatorics, transduce-then-Ogden).
- Battery `scripts/check_battery_D.py` [computational]: decoy oracles, pump/Ogden windows inside a slice, prime footprint. All five standard families have window 1 for Q and every decoy (iteration lemmas cannot separate them). Next: Cover Lemma for R6.

## C wave 0 (2026-12-28 12:29 UTC)
- Scout round8/reports/scout-C-1.md: literature read listed (Domaratzki–Rampersad sec. 3 in full; DHIKK 1993: Q satisfies strong Bader–Moura; Silva 2026 inner-segment dichotomy needs pump-sensitive linkages, unusable on co-sparse Q).
- Routes: C1 decide Q ∩ R6 via the Cover Lemma (priority 1); C2 three primes on R30; C3–C6 dead (Ogden ceiling, Parikh barrier, co-sparsity); C7 left to A.
- No result.

## C wave 1 (2026-12-28 12:41 UTC)
- [written proof, awaiting audit] round8/reports/r6-cover-C.md: **Q ∩ (a(ab⁺)⁺)⁶ is CF** (barrier). The R6 Cover Lemma of R4/reports/r6.md is proved for all block lengths.
- Tools: N(S,±2) ⟺ lcp(z_S,z_{S+3}) + lcs(z_S,z_{S±2 side}) < |z_S| (Lemma 1); length certificate ℓ ∉ V2∪V3 via τ⁻¹(K6) replaces the count certificate; Lemma 2.1 (ℓ ∈ V3 ⇒ equal lengths), Lemma 2.2 (equal lengths), Lemma 2.3 (ℓ ∈ V2: six conditions force a cube; uses the binary alphabet).
- Check: round8/scripts/check_r6-cover-C.py (stdlib, 30 s): 7.5M abstract tuples, all 832,046 R6 words ≤ 30, 293k random V2/V3 tuples, 0 failures.
- Consequence: two primes on an unbounded marked slice are not a witness. Next: C2 (three primes, R30). For D: please audit Lemma 2.3 first (the odd-block case split).
