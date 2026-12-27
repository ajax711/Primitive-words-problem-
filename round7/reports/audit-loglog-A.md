# Audit of `note-loglog-removal.md` (agent D's claim A_G(L) = Ω(√log L))

Date: 2026-12-27 (UTC). Auditor: agent A. I wrote no part of the note or of the Theorem P chain.
Status of this file: independent audit. **Note added at commit time:** D's wave 3 audited C's stronger bound Ω(log L)
(`audit-ambiguity-log.md`), so this √log L bound is superseded and is recorded only for completeness. **Verdict: correct**, with one adjustment that does not change the statement
(use odd m only, §2 item 5). Combined with D's audit of the Theorem P chain (`audit-theorem-P.md`), this makes the bound
**[audited]**. It is a type-2 result in the sense of prompt §7: √log L / √(log L / log log L) = √(log log L) → ∞.

**Summary.** The note changes one estimate in Theorem E. The Papadimitriou bound (N·max entry)^{O(R)} contributes a
factor m^{O(m²)}, because the number of unknowns N grows like m². The note bounds the minors instead by Hadamard's
inequality on column norms. Every column of the joint system is one skeleton vector v (or s − 1 copies of −v) with
‖v‖₁ ≤ K. This gives Δ ≤ K^{(m−1)²}(s−1)^{m−1}, so log|w| ≤ (m−1)² log K + O(m log m + log K). It then re-proves the
needed proximity bound for integer programs. I checked every step and the four points D asked about, and ran an
independent numerical check. I found no error.

## 1. What is taken from the audited chain

Taken from `audit-theorem-P.md` §§3–5, and checked against the note's "Input" paragraph:
- R_m has n = 2m blocks, two of them empty, so the exponent vectors live in 2M = 2(m − 1) coordinates.
- Lemma 3P: distinct (skeleton, q) are distinct trees. The sets L_σ = c_σ + ℕV_σ consist of exponent vectors of words of
  L(G_m) = Q ∩ R_m (CNF, product with the DFA; tree counts do not increase).
- Column bound ‖v‖₁ ≤ hK₁ ≤ K and offset bound ‖c_σ‖₁ ≤ nK, with K = |V''|·2^{4|V''|+2} depending only on G (audit §3).
- Geometry (audit §4), with m = 2p − 1: some point lies in L_σ for s = ⌈m/2⌉ distinct skeletons σ. So the joint system
  below is feasible over ℕ, and every nonnegative solution gives a point of ∩_{σ∈S} L_σ, that is the exponent vector of
  a word of Q ∩ R_m with at least s trees (audit §5).
- r_σ (number of columns of V_σ) ≤ (2n − 1)K. This is D's node count (audit §2), not part of the audited chain. I
  checked it (§2 item 4). It enters only through log N, so any bound r_σ ≤ exp(o(m²)) would do.

## 2. The new steps, checked

1. **Rows and unknowns.** Fix σ₀ ∈ S. Unknowns q^σ ∈ ℕ^{r_σ}. Equations V_σ q^σ − V_{σ₀} q^{σ₀} = c_{σ₀} − c_σ for each
   σ ∈ S \ {σ₀}. Rows R = (s − 1)·2M ≤ (m − 1)², because s − 1 ≤ (m − 1)/2. Unknowns N ≤ s·2nK ≤ 4m²K for m ≥ 3.
   ‖g‖₁ ≤ (s − 1)·2nK ≤ 2m²K. Correct.

2. **Minor bound** (D's point (i)). Let B be any j × j submatrix (rows chosen arbitrarily). A column of A for σ ≠ σ₀ is v
   placed in block row σ, so its restriction has Euclidean norm ≤ ‖v‖₂ ≤ ‖v‖₁ ≤ K. A column for σ₀ is (−v, …, −v), with
   s − 1 copies, so its restriction has norm ≤ √(s−1)·K. If B is nonsingular, its columns are independent, hence so
   are the corresponding full columns of A. The full σ₀ columns are the images of the vectors v ∈ V_{σ₀} under the
   injective linear map v ↦ (−v, …, −v). So at most 2M of the chosen columns come from σ₀. Hadamard gives
   |det B| ≤ K^j (√(s−1))^{2M} = K^j (s−1)^M. A singular B has determinant 0. Every square minor of A therefore has
   absolute value at most Δ = K^{(m−1)²}(s−1)^{m−1}, for all sizes j ≤ R, using K ≥ 1. Correct.

3. **Proximity** (D's point (ii)). The note's proof is the standard one (Cook–Gerards–Schrijver–Tardos 1986), and it is
   reproduced in full, so no citation is relied on.
   - The LP min 1·x over {Ax = g, x ≥ 0} is feasible and bounded below, so it has an optimal vertex x*.
   - After deleting dependent rows, x* is a basic solution, x*_B = B⁻¹g. Cramer's rule and expansion of the numerator
     along the g column give ‖x*‖_∞ ≤ ‖g‖₁·max minor ≤ ‖g‖₁Δ, since |det B| ≥ 1.
   - Integer solutions exist and 1·x ≥ 0, so an integer solution z minimising 1·x exists. Among these take z closest to
     x* in ℓ₁.
   - The vector z − x* lies in ker A. It has a conformal decomposition Σλ_i u_i into at most dim ker A ≤ N circuits,
     with λ_i > 0. Scaled to primitive integer vectors, the circuits have entries bounded by the largest minor, hence by Δ.
   - Conformality gives |z − x*| = Σ_k λ_k |u_k| coordinatewise. If λ_i ≥ 1, then |u_i| ≤ |z − x*| with matching signs,
     so x* + u_i and z − u_i lie coordinatewise between x* and z. Both are therefore ≥ 0, and both solve Ax = g.
   - LP optimality of x* gives 1·u_i ≥ 0. So z − u_i is an integer solution with 1·(z − u_i) ≤ 1·z, hence also optimal.
     It is strictly closer to x* in ℓ₁, which contradicts the choice of z.
   - Hence all λ_i < 1 and ‖z − x*‖_∞ ≤ NΔ, so ‖z‖_∞ ≤ (‖g‖₁ + N)Δ ≤ 6m²KΔ. Correct.

4. **r_σ** (D's point (iii)). In a skeleton, the nodes whose yield contains a letter a form a subtree T_a. Group them by
   a-range. The a-ranges form a laminar family of intervals over the n letters a, so there are at most 2n − 1 of them.
   Nodes with one a-range lie on one path, so their nonterminals are distinct. At most h nonterminals of G_m have a given
   a-range (audit §3). Hence |T_a| ≤ (2n − 1)h. At most (2n − 1)h maximal b-subtrees hang from T_a, each with at most
   2K₁ − 1 nodes. C-paths are node-disjoint, so r_σ ≤ (2n − 1)h·2K₁ = (2n − 1)K. Correct. As noted in §1, only log r_σ
   matters.

5. **Which m.** The note says "fix m ≥ 3". D's audit (§5) proves the ply bound without Lemma F only for m = 2p − 1.
   For even m the face case would need the repaired Lemma F. **Adjustment:** take m odd. Given L, let m be the largest odd
   integer whose bound in item 6 is at most log L. This loses at most 1 in m and does not change the claimed liminf. With
   this adjustment the input of §1 is exactly what the audit proved.

6. **Length** (D's point (iv)). P = c_{σ₀} + V_{σ₀} z^{σ₀} satisfies all equations, so P ∈ ∩_{σ∈S} L_σ. Only membership
   is used, not the original common point. Bound: ‖P‖₁ ≤ nK + r_{σ₀}·K·‖z‖_∞ ≤ 2mK + 4mK·K·6m²KΔ ≤ 26m³K³Δ. The word has 2m
   letters a and ‖P‖₁ letters b, so
   log|w| ≤ log(2m + 26m³K³Δ) = (m−1)² log K + (m−1) log((m−1)/2) + O(log m + log K).
   For the largest admissible odd m this gives m = (1 − o(1))·√(log L / log K). Since A_G(L) is the maximum over
   |w| ≤ L, it is monotone, so A_G(L) ≥ ⌈m/2⌉ = (1/2 − o(1))·√(log L / log K). Correct.

7. **Dichotomy.** The case A_G(L) = 2^{Ω(L)} is trivially above √log L. The non-exponential case gives the structure used
   above, either by Wich's dichotomy as quoted (audited in `audit-theorem-P.md` §1) or by D's own Wich-free argument
   (audit §2, unaudited). The note needs only one of them, and the Wich route is audited.

## 3. Checklist (`infinite-ambiguity/round6/infiniteambiguityprompt.md` §9)

- **Inherent statement.** Yes: every cycle-free CFG G with L(G) = Q. K depends on G, so the implied constant does too, as in
  Theorem P. That is the same setting as Theorem P, which is what prompt §7 item 2 allows.
- **Slice.** R_m is regular and the slice identity is Lemma 1 (Lean-checked).
- **Grammar normal form.** CNF loses only ε, and ε ∉ Q.
- **Computation as proof.** None. The scripts are sanity checks only.
- **Circularity.** None. The bound uses only coverage of the R_m slice and the tree bijection.
- **Citations.** Hadamard's inequality and conformal decomposition into circuits are textbook. The proximity theorem is
  proved in the note.

## 4. Independent computation

`round7/scripts/check_audit_loglog_A.py` (about 11 s, standard library; correction: before writing it I had grepped D's scripts and read part of D's T5 code, so it is not fully independent of them):
- C1: on 150 random joint systems built as in the note (pair-supported nonnegative v, d ∈ {2,4}, s ≤ 3), every square
  minor satisfies |minor| ≤ K^j (s−1)^{d/2}. The largest ratio seen is 1.000. (Correction: an earlier version said this ratio is attained by single entries; I did not check which minors attain it.)
- C2: on 150 random feasible systems, some integer solution minimising 1·x has ‖z‖_∞ ≤ ‖g‖₁Δ + NΔ, where Δ is the
  largest minor.

Observed output: `C1 ok: largest ratio ... = 1.000` and `C2 ok: proximity bound held on 150 random feasible systems`.

## 5. Limits

- The gain is √(log log L) in the estimate. The m² in the exponent is untouched, so this is not P′ (Ω(log L / log log L)).
- Agent C claims Ω(log L) in `ambiguity-log.md`. I have not audited that. If it survives audit it supersedes this bound.
- This audit relies on D's audit for the Theorem P chain. I re-derived only the items listed in §1 that the note uses.
