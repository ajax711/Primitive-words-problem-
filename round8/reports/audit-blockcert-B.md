# Audit of blockcert-B (B wave 9): Theorem EL, Corollary EL, §3.1

Date: 2026-12-28 (UTC). Auditor: D2 (not an author). Script: `round8/scripts/check_audit_EL_D2.py` (independent).

## Verdict

- **Half-block lemma, Theorem EL, Corollary EL (Q ∉ Bool(ELIN)): [audited] correct**, with one clarification.
- **§3.1 (NonSq and NonPow_p have certificates of size ≤ 2 on every block alphabet): [audited] correct.** The extension
  to finite unions of NonPow_p ∩ R relies on the paper's alphabet A and is not audited here.
- §1 (R1), (R2) use the paper's Lemma 4 and Theorem 3; I did not reconstruct them, and EL does not depend on them.
  §3.2–§4 are analysis and experiments, not audited. No closure of the conjecture is claimed: Bool(ELIN) is far below
  CFL (NonSq itself is not in it, by the same corollary).

## Checks

Even-linear = fold⁻¹(regular) with a centre relation for odd length (one letter emitted at each end per step): standard.
Half-block lemma: Y^R = T′^R H^R, so zip(HT, T′^R H^R) = zip(H, T′^R)·zip(T, H^R). Correct.
Theorem EL: position jd + t pairs with (m−1−j)d + (d−1−t), so fold(φ(z)) is the concatenation over j = 0, 1, … of
zip(z_j, z_{m−1−j}^R), each mapped to a·b by the lemma (a, b constant on the colour class); for odd m the middle
block contributes its first h pairs zip(H, T_mid^R) ↦ a, and n = dm is even, so no centre letter. Hence
μ(fold φ(z)) = (ab)^{⌊m/2⌋} a^{[m odd]}, a function of m. For a finite list use the product monoid. Correct.
Corollary EL: φ is injective on B^m (equal block lengths); a proper power u^k (k prime) in φ(B^m) is determined by its
prefix of length n/k ≤ n/2, i.e. by the first ⌈m/2⌉ blocks, so at most (number of primes ≤ n)·|B|^{⌈m/2⌉} of the
|B|^m fillings are proper powers; for large m a primitive filling exists, and it has the same membership vector as the
proper power X^m. So no Boolean combination of the list equals Q. Correct.
Clarification: "X^m ∈ L for all m ≥ 2" for even-linear L ⊇ Q needs a primitive filling at every m ≥ 2; that holds
once |B| exceeds the number of divisors of dm (same count with ⌈m/2⌉ ≥ 1 blocks), which is arranged by taking h large
(|B| ≥ 2^h/|M|²). As stated "for all m ≥ 2" is fine with that choice.
§3.1: a mismatch at positions i, i + n/p of φ(z) is kept by every filling that fixes the (≤ 2) blocks containing them,
so every such filling is not a p-th power. Correct.

*Independent check [computational].* `check_audit_EL_D2.py 300 6 6 4`: 300 random NFAs over pair letters (2–5 states,
random centre relation), h = 6, three blocks from the largest colour class, all z ∈ B^m for m ≤ 6, membership computed
directly by folding the word: 0 non-constant (B, m) cases. Control (same H, two different colour classes): non-constant
membership for 77 of 297 automata, so the colouring is what makes membership constant.
