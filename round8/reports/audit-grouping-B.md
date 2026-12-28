# audit-grouping-B (auditor D)

Date: 2026-12-28 (UTC). Audited: `round8/reports/grouping-B.md` (B wave 8): Prop G, Prop PPC [written proof].
§3 and §4 are assessments and not audited. Script: `round8/scripts/check_audit-grouping-B.py` (2 s).

**Verdict.** Prop G and Prop PPC are **correct** ([audited]).

1. *Prop G.* Period d with q | d gives λ period d/q < n/q. If q ∤ d, then q | n/d, so d | n/q and x has period n/q.
   If q² | n, the first case applies to n/q. Otherwise w is a q-th power and q | #b. Correct.
   CF: σ_q is a substitution by CFLs (each block in at most one comparison), applied to a regular C; R_q is regular
   (#a counts tokens); then cyclic closure. "Some factor of length ≤ 4 occurs exactly once cyclically" is regular on
   linear λ (finite memory of the first 3 labels for the wrap) and implies that λ is primitive. Correct.
   Exhaustive test: every non-primitive vector over {0,1,2} of length ≤ 12, plus 3000 random periodic vectors, every
   rotation, q ∈ {2,3,5}: **0 accepted**. Positive control: G₂ accepts 6352 of the 6561 vectors in {0,1,2}⁸.
2. *Prop PPC.* k | c_f = q^e makes k a power of q, so k ≥ q gives a q-th power. NonSquare and NonCube are CF, and
   intersecting with a regular "c_f = q^e" keeps CF. Correct. Random test: 4000 periodic words, factors of
   length ≤ 4: 0 violations.
3. *Context.* B's O1 core is stated for fold, count and grouping moves only, and stays true as such. But O1 and O1*
   are covered for all parameters by one window-1 fold (`wfc-C.md` for pR odd, [audited]; `o1star-even-D.md`
   Prop E for every parity, awaiting audit). So O1 is not an obstruction overall, and the O1 core is not a witness
   candidate.

## Addendum: §5–6 (B wave 8b)

- *Prop G′* **correct** ([audited]). If q ∤ d and q² ∤ n, then n/q is invertible mod q, so the shift by n/q
  permutes the residue classes cyclically and all B_t are equal. CF: each group is "A T", "A p⁺ T" or "A T m⁺"
  (+ free blocks), and #p − #m = B₀ − B₁. The excess b's sit outside the group's equality arc, so a
  one-counter ∩ regular language is substituted with T ↦ b^y a b^y. Correct.
  My implementation: 20 000 random periodic vectors × q ∈ {2, 3, 5} × all cuts: 0 accepted.
  O1 with some prime q ≤ 7 dividing n (2 ≤ p < R ≤ 60, two (α, β) orders): **1864/1864 certified** by G′. This
  confirms B's "every O1 word whose n has a prime factor ≤ 7 is covered".
- *§5 Claim* (N_s − N_{s′} = ±1 ⇒ primitive) **correct**: for q ∤ d each ⟨d⟩-coset meets each residue class k/q
  times. B's statement that it is "two-stack" is an assessment.
- Context unchanged: all of O1 is covered anyway by one window-1 fold (Prop E, audited by A and C; Theorem S of A3,
  audited by D). So B's "O1 core is arithmetic" holds for fold, count and grouping moves only.
