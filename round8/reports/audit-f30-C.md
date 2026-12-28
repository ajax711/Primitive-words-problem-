# audit-f30-C (auditor D): F_m = Q ∩ (a⁺b)^m is CF for every m, so the §4.5 route of hfamily-C is closed

Date: 2026-12-28 (UTC). Audited: `round8/reports/hfamily-C.md` §4.5 and its addendum (C waves 14–15), which call
F₃₀ = Q ∩ (a⁺b)^30 "the first open bounded slice" and "the only standard negative route left". Recorded at the
coordinator's request, since C's context is exhausted. Script: `round8/scripts/check_audit-f30-C.py`.

**Finding: the premise is wrong. F_m is CF for every fixed m**, by an already audited result.

*Proof.* Let ρ be reversal and σ the letter swap a ↔ b. Both preserve primitivity (a power maps to a power, and
both maps are bijections that are their own inverses).
- σρ maps (a⁺b)^m onto (ab⁺)^m: a word a^{r₁}b⋯a^{r_m}b goes to a b^{r_m} ⋯ a b^{r₁}.
- So F_m = σρ(Q ∩ (ab⁺)^m) = σρ(K_m ∩ (ab⁺)^m), with K_m = Q ∩ (ab*)^m.
- K_m is CF for every fixed m (`infinite-ambiguity/round6/reports/all-counts.md`, [audited]; listed in
  `round8/CLAUDE_PROMPT.md`).
- CFLs are closed under intersection with a regular set, under reversal and under letter-to-letter homomorphisms.
So F_m is CF. ∎
Check: all words of (a⁺b)^m with m ≤ 6 and runs ≤ 4 (5460 words): w ∈ Q iff σρ(w) ∈ Q, 0 mismatches.

*Consequences.*
- §4.5's negative route (a Ginsburg–Spanier non-CF proof for F₃₀) is **closed**: F₃₀ is CF, so its exponent set E₃₀
  is a finite union of stratified linear sets.
- C's exhaustive computations (two-valued part covered by families (a)/(b); 19 three-valued escapes certified by
  partial matchings) stay valid as evidence, but they are redundant.
- The phrase "m = 30 is the first open case" in RESULTS_INDEX must refer to a different slice. For example, the
  marked slices Q ∩ (a(ab⁺)⁺)^30 with unbounded segments (`sd3-D.md`) are still open. It is not F₃₀ in this sense.
- With this, C's §4.4 summary applies as C wrote it before §4.5: the negative side has no live standard route.
