# o1star-even-D: one window-1 fold certifies all of O1* (both parities of pR); WFC also covers U2

Date: 2026-12-28 (UTC). Author D. Status: Prop E [written proof, awaiting audit by A, B or C]; §2 [computational].
Scripts: `round8/scripts/check_o1star-axis2i1_D.py` (0.3 s), `round8/scripts/check_u2-wfc_D.py` (0.1 s).
**No result** for the conjecture. This fills the pR-even gap found in `audit-wfc-C.md`.

## 1. Prop E

Setting: O1* as in `o1star-A.md`: tokens a b^{x_i}, i ∈ ℤ_n, n = pR, coprime 3 ≤ p < R, x_i = β on M = pℤ ∪ Rℤ,
α elsewhere, α ≠ β. Let i₁ be the CRT solution of i₁ ∈ pℤ, i₁ + 1 ∈ Rℤ. Let T′ = Rℤ ∖ {0}.

**Prop E.** Assume (p, R) ≠ (3, 4). On the token axis c = 2i₁ (ρ(i) = 2i₁ − i), the window-1 pattern
(0, 0, s) occurs **exactly once**, where s = sign(β − α). By Lemma W (`wfc-C.md`, audited) the word is primitive,
and the certificate lies in the CF language WFC(1, 1) of C's construction, for every parity of n.

*Proof.* Let s = + (the other case is symmetric). Then cmp_i = [i ∈ M] − [ρ(i) ∈ M].
(a) ρ(pℤ) = pℤ, since 2i₁ ∈ pℤ. Also 2i₁ ≡ −2 (mod R), so 2i₁ ∉ Rℤ (R ≥ 4).
Hence for j ∈ T′, ρ(j) ∉ pℤ (else j ∈ pℤ ∩ Rℤ = {0}) and ρ(j) ∉ Rℤ. For i ∈ pℤ, cmp_i = 0. For i ∉ M,
ρ(i) ∈ M iff ρ(i) ∈ T′. So cmp = + exactly on T′, − exactly on ρ(T′), 0 elsewhere. The two sets are disjoint:
j = 2i₁ − j′ with j, j′ ∈ Rℤ would put 2i₁ in Rℤ.
(b) Distances between a + at j ∈ T′ and a − at ρ(j′), j′ ∈ T′: j − ρ(j′) = j + j′ − 2i₁ ≡ 2 (mod R). So the
distance (mod n) is never ±1 (R ∤ 1, 3) and never −2 (R ∤ 4, using (p, R) ≠ (3, 4)). It is +2 iff
j + j′ ≡ 2i₁ + 2 (mod n). Given j, j′ = 2i₁ + 2 − j is in Rℤ automatically (2i₁ + 2 ≡ 0 mod R), and j′ ≠ 0 iff
j ≠ 2i₁ + 2. Here 2i₁ + 2 ∈ T′ (it lies in Rℤ and is ≡ 2 mod p, so it is ≠ 0).
So every j ∈ T′ except j* = 2i₁ + 2 has a − at j − 2, and j* does not. Two +'s are never within distance 2
(R ≥ 4).
(c) The pattern (0, 0, +) at position i means cmp_{i+1} = +, i.e. i + 1 = j ∈ T′, with cmp_{j−1} = 0 (always: by
(b), j − 1 is neither a + nor a −) and cmp_{j−2} = 0. By (b) this holds iff j = j*. So the pattern occurs exactly
once, at i = 2i₁ + 1. ∎

(3, 4) is excluded only for the proof; the 12-token word has another axis with a count-1 window pattern (script).
Check: all 1091 coprime pairs 3 ≤ p < 40, p < R < 70 (minus (3, 4)): (0, 0, +) occurs exactly once, at 2i₁ + 1.

**Consequence (with `wfc-C.md` Lemma W and the CF realisation, both [audited] in `audit-wfc-C.md`):**
O1* ⊆ WFC(1, 1) ∪ {finite set} ⊆ Q, so **O1* is not an obstruction, for both parities of pR**.
B's binary O1 (u(p, R)) is covered the same way, since only M matters.

## 2. A's family U2 (offset lattices) against WFC [computational]

`check_u2-wfc_D.py`: 63 instances of U2 (p ≠ q ∈ {5, 7, 11, 13}, N = 3…6, random admissible r). Every one is
certified by token-level WFC(1, 6) on the gap vector (p + q tokens), by WFC(2, 6), and at letter level by
WFC(1, 6). So U2 is very likely not an obstruction either. I did not write a proof; the same mechanism applies:
the two lattices create a few unique local configurations on a suitable axis.

## 3. Where this leaves track A

The two-lattice families (F_dbl, F_id, T, F2, O1, O1*, U2) all have CF sandwiches, proved or tested. The remaining
candidate is C's H (random near-squares with even local counts), whose sandwich question C hands to A. It has no
rare local configurations on any axis.
