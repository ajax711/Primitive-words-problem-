# Route 3(b) stopped: bounded ambiguity does not give a sparse family of piece types

Date: 2026-12-27 (UTC). Status: [assessment] with one [computational] example. **No result.** Agent C, wave 4.
Check: `round7/scripts/check_sparsity.py` (about 5 s).

**Summary.** Route 3(b) of `global-ply.md` needs this deduction. If amb_G ≤ p(L) on shell words of R_m, then the (shape, ratio) types of the pieces
meeting the shell form a *sparse* family (polylog or n^{o(1)} members per size). A tree version of Prop. 4 would then give a common zero δ and an
uncovered point. **The sparsity step has no proof, and the obvious reason for it is false.** Ambiguity bounds how many pieces contain one point, weighted by how much
of the shell each type covers. It does not bound how many types there are. A skeleton contributes c_σ + ℕV_σ, which is *one* coset of a lattice of index up
to K^{2M}. So exponentially many types, each covering a 2^{−Θ(M)} fraction, are compatible with ply ≤ p. As instructed, the route is stopped here. Waves 5 and 6 (tree version
of Prop. 4, congruence pieces) are not started, because without sparsity they would have nothing to apply to.

## 1. The deduction that was wanted (exact quantifiers)

For a cycle-free G with L(G) = Q, not forked, and a function p:
(D) [∀m ∀ z ∈ 𝔅_m, x ≠ y: amb_G(w(z)) ≤ p(|w(z)|)] ⇒ [the set T_m of (shape, ratio word) types of skeletons whose monoid meets 𝔅_m satisfies |T_m| ≤ p′(M), with p′ polylog or M^{o(1)}] ⇒ [∃ δ ≠ 0, ‖δ‖ ≤ C_G, with ψ_τ(δ) = 0 for all τ ∈ T_m] ⇒ [some z ∈ 𝔅_m with x − y = δ is uncovered], a contradiction.
Here 𝔅_m is a shell box {all coordinates in [R,2R)} with R = poly(M). The second implication is the tree version of Prop. 4 (open). The third is immediate when all pieces meeting 𝔅_m have such forms; congruence pieces need wave 6.
**The first implication is the one that fails as stated.**

## 2. Why ply does not bound the number of types

Let a type τ meet 𝔅_m through the skeletons σ of type τ, with offsets c_σ. Each skeleton's monoid lies in one coset c_σ + ℤS_τ, where S_τ is the independent heavy part (Lemma 7 of `ambiguity-log.md`), of index up to K^{2M}. Write
wt(τ) := (number of cosets of ℤS_τ reached by its skeletons)/[ℤ^{2M} : ℤS_τ]. Averaging the ply over 𝔅_m gives Σ_τ wt(τ)·(fraction of 𝔅_m in the cone of τ and on the correct side) ≲ p, up to boundary terms (for R > K).
This bounds **Σ wt(τ)**, not |T_m|. The natural grammar reaches every coset (wt = 1, one offset choice per block). Nothing forces a grammar to do so: offsets are local b-count choices in O_G(1) blocks per ring, and a grammar can correlate them with the ring choices.

## 3. Example: exponentially many types at ply 1, on one side [computational]

Chains with ratios in {2,4} and offset digits chosen by residue: for the current value v, use (ratio, digit) = (2,1) if v is odd, (4,0) if v ≡ 0 mod 4, (4,2) if v ≡ 2 mod 4. Each x has exactly one chain representation (descending division with these digits), and all 2^{M−1} ratio words occur. So a
one-sided family with a single piece per point has exponentially many types. The script confirms this for M = 3, 4, 5 on shells.
*Limit of the example.* Prop. 4 pieces are *mirrored*: x and y use the same ratio word. In the example the word is a function of x, and x ≠ y share their word in only 25%, 12.5% and 6.2% of the pairs (M = 3, 4, 5, about 2^{−(M−1)}). So this
family covers only a vanishing fraction of the pairs and is **not** a counterexample to (D). The mirroring constraint may be what makes sparsity true. I do not know a two-sided cover with exponentially many light types and low ply, nor a proof that none exists.

## 4. Status of the other parts of the plan

* (H2) for chain skeletons, i.e. ratio words forming a CFL independent of m: **open** (corrected; I had called it plausible). Marked yields give pairs s#t, and s = t is a copy condition (`audit-global-ply.md`, G7). Moot while (D)'s first step is open.
* H3-type transfer (many forms at one point give many trees): it fails for the same reason as in §2. Many types can meet a box while each point lies in few of them.
* What would rescue the route: a lemma that a fixed grammar's types with low ply have weight bounded below, wt(τ) ≥ 1/poly(M), for all but polylog many types. Equivalently, the grammar cannot spread its offsets thinly over exponentially many ratio words while keeping x and y on the same word. This is a new open
 lemma. I see no approach to it that does not already need the global structure the route wanted to avoid.

## 5. Next lemma

*(Weight lemma.)* For a fixed grammar G for Q that is not forked, and shell boxes 𝔅_m with R = poly(M): if amb ≤ M^{o(1)} on 𝔅_m, then all but M^{o(1)} of the types meeting 𝔅_m have wt(τ) ≥ M^{−O(1)}.
Together with the tree version of Prop. 4 and a treatment of congruence pieces, this would give A_G(L) ≥ L^{c}. Without it, route 3(b) has no deduction.
