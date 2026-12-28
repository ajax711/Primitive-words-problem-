# Audit of `round8/reports/r6-cover-C.md` (second proof that Q ∩ (a(ab⁺)⁺)⁶ is CF), by D

Date: 2026-12-28 (UTC). Auditor: D (not the author). Checklist: `infinite-ambiguity/round6/infiniteambiguityprompt.md`.

**Verdict: [audited], correct.** Lemma 1, Lemmas 2.1–2.3, Theorem 2 and Theorem 3 hold as stated (Theorem 2 for a
binary alphabet, which is all R6 needs). The statement coincides with `r6cover-D.md` (already [audited] by C);
this is an independent second proof with a different Case ℓ ∈ V₂.

## Checks, line by line

- **Lemma 1** (lcp/lcs form of N(S,±2)): min StartMis(S,X) = lcp(z_S,X) when nonempty (the special value |X| is
  the lcp when X is a proper prefix of z_S), StartMis = ∅ iff z_S is a prefix of X (lcp = ℓ_S); symmetric for
  EndMis with max = ℓ_S − 1 − lcs. Correct.
- **Lemma 2.1 (i)**: (B_S), (B_{S+3}) copy z_S[0, L_π − b_π) into z_{S−2} = z_{S+4} and z_{S+3}[0, L_π − b_π) into z_{S+1};
  {S+1, S+4} is pair π+1 with equal lengths; on that prefix the mismatches of pair π+1 are exactly M_π (which lies
  in [a_π, L_π − b_π)), so pair π+1 differs and a_{π+1} = a_π. Correct.
  **(ii)**: (A_S), (A_{S+3}) give suffix copies of length L_π − a into z_{S+2}, z_{S+5} (pair π+2, equal lengths), so the
  mismatch at a reappears at a + δ; min M_{π+2} = a gives δ ≥ 0; the cycle π → π+2 → π+1 → π forces equality.
  With δ = 0, M_{π+2} ⊆ [a, L) coincides with M_π there, so b is common. Correct.
- **Lemma 2.2**: [a, L) ∪ [0, L − b) = [0, L) as a ≤ L − 1 − b. Correct.
- **Lemma 2.3** (the step C trusts least). I re-derived the six hypotheses with the explicit indexing
  e = (z₀, z₄, z₂), o = (z₃, z₁, z₅): (A₁) gives o₁ = o₀ on [p₁, O), (A₃) o₀ = o₂ on [p₀, O), (A₅) o₂ = o₁ on [p₂, O);
  (B₀) e₀ = e₁, (B₂) e₂ = e₀, (B₄) e₁ = e₂ on [0, E − s_π). All as stated. The case split: if o_{π+1}[i₀] = o_π[i₀],
  then pair (π−1, π−2) = (π−1, π+1) differs at i₀, so i₀ < p_{π−1} by (A) for π−1; if o_{π+1}[i₀] = o_{π−1}[i₀], then pair
  (π+1, π) differs at i₀, so i₀ < p_{π+1}, and after renaming π+1 → π the old π becomes π−1. In both cases
  i₀ < p_π and i₀ < p_{π−1}. Steps 1–5 then use (L), (B) for π−1, π, π+1, (R) and the agreement of the odd blocks at
  i₀ + d ≤ O − 1. Each step checked; i₀ + d > i₀ needs d ≥ 1, i.e. E < O, which the rotation provides. Correct.
  The even-block argument (three applications of (B), two of (R)) is correct.
- **Theorem 2**: rotation by one segment maps the certificate family to itself and swaps the classes, so E < O is
  without loss of generality. Correct.
- **Theorem 3**: the length piece τ⁻¹(Q ∩ (ab*)⁶) ∩ R6 and the arc pieces are as in r6cover-D.md §4; the two
  arcs are consecutive because t + u ≤ ℓ_S − 1. Correct.

## Independent evidence [computational]

- `check_r6-cover-C.py 3 30 100000` re-run: part 1 7 526 610 tuples, 0 uncovered; part 2 832 046 words, 0 mismatches;
  part 3 97 799 random tuples, 0 uncovered (26 s).
- Lemma 2.3's hypothesis set {A_odd, B_even} is the set "(i′) + (ii)" of my own Case B probe (r6cover-D.md §5):
  0 non-cube binary tuples with p ≠ q, p + q ≤ 7 satisfy it. Consistent.

## Remarks

- C's Case ℓ ∈ V₂ uses the binary alphabet (odd one out); D's Case B does not. Both suffice for R6.
- Nothing here bears on Q itself (barrier only), as the report says.
