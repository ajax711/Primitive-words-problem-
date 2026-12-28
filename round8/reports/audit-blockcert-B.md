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

## Addendum (22:21 UTC): §5 Lemma FO

**Verdict: [audited] correct** (B labels it a proof sketch; the two places it leaves open are filled below). Scope:
bounded offset sets and concatenations of even-linear languages only; the offset-reduction lemma for CFLs is open, and
by B's own (R2) it is at least as hard as the conjecture.

Prefix cut at c = jd + s. Block k pairs with the window W = z_{j−k−1}[s:] z_{j−k}[:s]; in zip(X, W^R) the pair at
position t is (X_t, W_{d−1−t}), which is Y[s+d−1−t] for t ≥ s and Y′[s−1−t] for t < s. So V_X sits at [d−v, d) (partners
in P because s + v ≤ d − v), V_Y at [s, s+v) (partners P_t), and V_{Y′} would need s ≥ d − v + 1. Disjoint iff
s ≤ d − 2v. As B says.
**Filled 1 (suffix cuts).** B states the lemma for prefixes and suffixes but only computes prefixes, and the suffix
case does not follow by reversal (reversed blocks have a common suffix, not prefix). Direct computation: the suffix
u = z_j[s:] z_{j+1} ⋯ is block-aligned at its end, chunk k is zip(W_k, X^R) with W_k = z_{j+k}[s:] z_{j+k+1}[:s] and
X = z_{m−1−k}; V_X sits at pair positions [0, v) against P[s+t], V_Y at [d−v−s, d−s) against P[d−1−t], V_{Y′} never
occurs; the ranges are disjoint iff s ≤ d − 2v, the same condition. So the suffix case holds with four more colour
functions per s.
**Filled 2 (centre).** At the fold centre a chunk is truncated, and the block may be paired with itself or a
neighbour. The truncated image is still a product of fixed elements and prefix/suffix images of the single-V pair
words, so colouring by the images of all prefixes and suffixes of the four pair words (and by the V letter at the
centre offsets, for odd lengths) suffices; still |M|^{O(|S*|·v)}·2^{O(|S*|)} colours, so the class bound becomes
2^v/|M|^{O(|S*| v)}. **This is weaker than B's 2^v/|M|^{O(|S*|)}**: with prefix truncations the colour count grows with
v. It is enough when the centre offsets avoid V, or one can bound the truncation points (the centre offset takes ≤ 2
values per s, so only O(|S*|) truncations are needed, which restores B's bound). With that remark the bound stands.
Consequence (certificate for L₁·L₂ through an S*-cut): on the class, prefix and suffix membership at the cut depend only
on the cut position, so the certificate is empty (B's "fix the cut block" is more than needed). Correct.

*Independent check [computational].* `check_audit_FO_D2.py 2000 9`: random even-linear NFAs (2–3 states), d = 14, v = 5,
S* = {0, 1, 3, 4}, colouring as in Filled 1–2 (without the centre letter), largest class (≤ 3 blocks), all z ∈ B^m for
m ≤ 3 and every cut jd + s, s ∈ S*, prefix and suffix: 223 automata with a class of size ≥ 2, 0 non-uniform. Control
(two random V with the same P): non-uniform in 1038 of 2000.

## Addendum 2 (22:23 UTC): §6 Corollary 6.1, Q ∉ Bool(OCL ∪ ELIN)

**Verdict: [audited] correct, relative to the paper's Theorem 3 in its strengthened form (7)**, which I did not
re-prove. I read the paper's Definition 2, Theorem 3, Lemma 4 (with its forest proof, which I checked: a p-edge has
difference jm/p, not divisible by p^a, while every other edge difference is, so no cycle; fewer than ω(m) edges on at
most ω(m) vertices, so some prime is unblocked), the proof of Theorem 1 from Theorem 3 and the statement of (7).
- Step 2: Definition 2 quantifies over fillings z′ ∈ B^m; restricting to B′ ⊆ B only removes fillings. Correct.
- Steps 3–4: d is a power of 2, so h = d/2 is an integer; |B| ≥ 2^{(1−η)d} gives ≥ 2^{(1/2−η)d} blocks with one first half,
  and an EL class of size ≥ 2^{(1/2−η)d}/|M|² ≥ 2 for large d (η < 1/2). Correct.
- Step 5: maximising |ans(z)| over B′^m and fixing ≤ k = rK certificate blocks makes the one-counter answers equal on all
  fillings in B′^m (the paper's argument verbatim, with B′ in place of B); the ELIN answers are functions of m on B′^m by
  Theorem EL. Lemma 4 gives a block-level proper-power filling (blocks from B′) once ω(m) ≥ k. Correct.
- Step 6: proper powers in φ(B′^m) number ≤ dm|B′|^{⌈m/2⌉} < |B′|^{m−k} for large m (d fixed), so a primitive filling
  exists. Correct.
The claim that this strictly strengthens the paper's Theorem 1 (Pal ∉ Bool(OCL)) is an assessment, unchecked. Like
Corollary EL it is far from CFL; it does not bear on closing the conjecture.
