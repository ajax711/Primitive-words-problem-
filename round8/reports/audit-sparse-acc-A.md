# audit-sparse-acc-A (auditor D)

Date: 2026-12-28 (UTC). Audited: `round8/reports/sparse-acc-A.md` (A wave 5): Lemma SA, its Corollary, and
Proposition N, all [written proof]. **Verdict: all three correct. They may be marked [audited].** §3 is an
assessment and claims nothing for Q; I agree that neither tool applies to Q without a forcing lemma.

**Lemma SA.** Checked line by line.
- The letter-to-letter map (unmarked ↦ c, marked ↦ μ) sends L(G′) onto a CFL M ⊆ c*μc*⋯μc* (k factors μ), and
  the factorisation of a word of M in this bounded form is unique (μ ≠ c), so g is well defined on M and the image is
  the exponent set E restricted to the c-coordinates (μ-coordinates are constantly 1, so no period touches them).
- Ginsburg–Spanier: E is a finite union of stratified linear sets; each period has at most two nonzero
  coordinates. Fibres of g on L(G′) are finite (length |g| + k, finite alphabet), so E is infinite and some linear
  set has a nonzero period P; (c₀ + jP)/(|c₀ + jP| + k) → P/|P| (the denominator is n = |g| + k, as in the definition
  of ĝ). Correct.
- Corollary: coordinates with γ_t > ε satisfy ĝ_t ≥ γ_t − ε − C/n, so every accumulation point is positive on at
  least three coordinates; with Lemma SA, L(G′) is finite. Correct.

**Proposition N.** Correct. Points I attacked:
- "P₃ = P₁ + P₅": c_ℓ and c_ℓ + P are both in S_ℓ ⊆ E, and every point of E has j = i + k; subtract. Correct.
- Step 2 uses that the period {1,3} of Step 1 and the candidate {2,4} belong to the same linear set S_ℓ. They do
  (both are periods used in the representation of e* in S_ℓ), and stratification is a condition on all periods of
  one set. Correct.
- d | m and e* + (D/d)P′ ∈ S_ℓ: D = m, so D/d is a positive integer; the new point has z-coordinate z + D = y and lies in E, the
  exponent set, contradiction. Correct.
- The choice e* ∈ E needs y ≠ z: y = z + m. Fine. The words with i, k ≥ 1 are exactly the form A uses; the shape
  a⁺b⁺a⁺b⁺a⁺ makes the exponent map injective. Fine.

**Cross-check.** I proved the same statement independently by Ogden's lemma (`remarkC-D.md`, D wave 8, for the
variant with i, y, j, z, k ≥ 0, via the slice k = 0). The two proofs share no step. `remarkC-D.md` is still
awaiting an auditor other than D; A's Proposition N now settles the statement either way.

**Scope warning for users of Lemma SA** (not an error): the Corollary needs *every* word of L(G′) to be fractional
with slack εn. A marked grammar derived from a grammar for Q marks nodes in all parses of all words, including
non-fractional ones; this is exactly failure mode F14 of `scout-D-1.md` (transduce-then-count) and the reason
A9-2 is stopped. Any later use must state the forcing step explicitly.
