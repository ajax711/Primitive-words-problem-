# Beyond log L: a low-ply laminar cover on shells of R_m

Date: 2026-12-27 (UTC). Status: **[audited] [barrier]** (agent D, `audit-shell-cover.md`; summary qualified per its remark O1). **No result** in the sense of prompt §7. Agent C.
Check: `round7/scripts/check_shell-cover.py` (under 1 s).

**Summary.** `ambiguity-log.md` proves ambiguity ≥ c·log L from the slices R_m, using only the data of its Proposition 4 (pieces c + ℕV
with non-crossing pair supports, entries ≤ K, offsets O(M), avoiding the diagonal) and words near one diagonal point. We asked whether the same data force ply ≥ M^c on words whose
blocks have size poly(M), which would give a bound L^c. **Coverage of one shell alone does not force it:** for all M and R there is a family of such pieces, with absolute constant K = 4, that avoids the diagonal,
covers every x ≠ y with all blocks in [R,2R), and has ply O(log R · log(RM)) everywhere. For R = poly(M) the ply is O(log² M). So an argument for L^c must use more than coverage of that shell: coverage of points with blocks of very different
sizes (pieces forced there may enter the shell and raise its ply), or the fact that one fixed grammar serves all m. Neither L^c for actual grammars
nor L^c for global covers is excluded.

## 1. Statement

Notation of `ambiguity-log.md`: points z = (x,y) ∈ ℕ_{≥1}^{2M}, coordinates in the order x_1,…,x_M,y_1,…,y_M, Δ = {x = y}.

> **Proposition.** Let M ≥ 2, R ≥ 2, J = ⌈log₂ 4R⌉, s = (4J+4)·⌈log₂(18MR²)⌉. There is a finite family 𝒫 of sets c + ℕS ⊂ ℕ_{≥1}^{2M}, each with S independent, supports of size ≤ 2 and pairwise non-crossing,
> ‖v‖₁ ≤ 4 for v ∈ S, ‖c‖₁ ≤ 10M, such that (a) no member meets Δ; (b) every z ∉ Δ with all coordinates in [R,2R) lies in a member; (c) every z ∈ ℕ^{2M} lies in at most s members.

## 2. Potentials

For r = (r_1,…,r_{M−1}) ∈ {2,3}^{M−1} and u ∈ ℝ^M put T_M(u) = u_M, T_l(u) = u_l − T_{l+1}(u)/r_l, and ψ_r(u) := T_1(u), a linear form.

**Lemma 1.** Let B = R. There are r^{(1)},…,r^{(s)} such that no t ∈ ℤ^M∖{0} with ‖t‖_∞ ≤ B satisfies ψ_{r^{(k)}}(t) = 0 for all k.
*Proof.* Choose all entries independently and uniformly in {2,3}. Suppose t is a common zero. Write T_l^k for the values. From T_1^k = 0 and T_{l+1} = r_l(t_l − T_l), **all T_l^k are integers**; also
|T_l^k| ≤ 2B by descending induction. Let b be the largest index with t_b ≠ 0, so T_b^k = t_b for all k and b > 1. Let a be the largest index < b with T_a^k = 0 for all k (a ≥ 1 exists), and w = b − a.
Read the letters in the order r_{b−1}, r_{b−2}, …, r_a. We bound, for fixed a, b, t and one k, the probability that all of T_{b−1},…,T_a are integers and T_a = 0.
 (i) *It is ≤ 1/2.* Fix all letters except r_{b−1}. The two choices give values of T_{b−1} that differ by t_b/6 ≠ 0. With equal later letters a difference D evolves by D ↦ −D/r, so it never becomes 0. So T_a = 0 for at most one choice.
 (ii) *If T_l ≠ 0 (given the letters read so far), then T_{l−1},…,T_{l−J} are all integers with probability ≤ 1/2.* Fix the last J−1 of the J letters. If both choices of the first letter gave integers only, their difference, of absolute value |T_l|/6 ≤ B/3
 at the start, would be a nonzero integer divisible by the product of the J−1 other letters, which is ≥ 2^{J−1} ≥ 2B. Contradiction.
 (iii) *Among any J consecutive indices l with a < l < b some t_l ≠ 0.* Otherwise let l₀ be the largest of them. On this stretch T_l = −T_{l+1}/r_l. If T^k_{l₀+1} ≠ 0 it would be divisible by 2^J ≥ 4B > |T|. So T^k_{l₀} = 0 for all k, against the choice of a.
 (iv) Split the steps inside (a,b) into consecutive epochs of e := 2J+2 indices. By (iii) each epoch has, within its first J+1 indices, some l+1, l with t_l ≠ 0. Then T_{l+1} ≠ 0 or T_l = t_l ≠ 0. This position is determined by t and the letters read before.
 By (ii) the epoch is survived with conditional probability ≤ 1/2. With (i) the probability is ≤ 2^{−max(1,⌊(w−1)/e⌋)} ≤ 2^{−w/(2e)}.
The s sequences are independent. For given a, b there are ≤ (3B)^{w+1} ≤ (3B)^{2w} choices of (t_a,…,t_b). So the probability that a common zero exists is at most
Σ_{a<b} (3B)^{2w} 2^{−sw/(2e)} ≤ Σ_{w≥1} M·((3B)²·2^{−s/(4J+4)})^w ≤ Σ_{w≥1} M(2M)^{−w} ≤ 2/3 < 1. ∎

## 3. The pieces

Fix r = r^{(k)} and a sign ε = ±. Let S_{k,ε} consist of the *twin* e_{x_1}+e_{y_1}, the edges e_{x_l}+r_l e_{x_{l+1}} and e_{y_l}+r_l e_{y_{l+1}} (1 ≤ l < M), and v\* = e_{x_1} if ε = +, v\* = e_{y_1} if ε = −.
Supports are adjacent pairs, one pair {x_1,y_1} and a singleton: non-crossing. ‖v‖₁ ≤ 4. S_{k,ε} is a basis of ℝ^{2M}: for z′ = (x′,y′) the coordinates are, from l = M−1 down to 1,
λ_l = (x′_{l+1} − λ_{l+1})/r_l (λ_M := 0), similarly for y′, then with τ_x = x′_1 − λ_1, τ_y = y′_1 − λ_1^{(y)} the coefficient of v\* is ε(τ_x − τ_y) and that of the twin is min(τ_x,τ_y) if this is ≥ 0. Here τ_x = ψ_r(x′), τ_y = ψ_r(y′), so
**the coefficient of v\* is εψ_r(x′−y′).**

*Pieces.* 𝒫 contains 𝟙 + c′ + ℕS_{k,ε} for all k, ε and all integral c′ = Σ_{v∈S} θ_v v with 0 ≤ θ_v < 1 for v ≠ v\* and 0 < θ_{v\*} ≤ 1. Then c′ ≥ 0, ‖c′‖₁ ≤ 4·2M, so the offset is ≤ 10M, and there are finitely many.
(a) On such a piece εψ_r(x−y) ≥ θ_{v\*} > 0, so x ≠ y.
(c) For given (k,ε), z lies in at most one piece, since the coordinates of z − 𝟙 determine the θ_v. By the sign of ψ, z lies in pieces for at most one ε. So the ply is ≤ s.
(b) Let all coordinates of z lie in [R,2R) and x ≠ y; z′ = z − 𝟙 has coordinates in [R−1, 2(R−1)]. Descending induction gives 0 ≤ λ_l ≤ x′_{l+1}/r_l ≤ 2(R−1)/2 ≤ x′_l, so all λ_l ≥ 0, and τ_x, τ_y ≥ 0. As 0 < ‖x−y‖_∞ < R, Lemma 1 gives k with ψ_{r^{(k)}}(x−y) ≠ 0. With ε its sign, all
coordinates of z′ in S_{k,ε} are ≥ 0 and that of v\* is > 0. Subtracting integers gives θ as required, so z lies in a piece. ∎

## 4. What this excludes and what it does not

* **Excluded:** any proof of an ω(log² M) lower bound for the ply that uses only the data of Proposition 4 and words of R_m whose blocks lie in one range [R,2R), R ≤ poly(M). This covers the variants of the
 rank argument in which types are thinned out (pigeonhole, Ramsey) or only co-occurring p-tuples of types are counted, when they are run on a box around a diagonal point with comparable blocks. The gap between log and log² is not settled.
* **Not a cover of all of {x ≠ y}.** The family covers one shell. Points with blocks of very different sizes need other pieces, and those may meet the shell. I do not know a global cover with polylogarithmic ply at size poly(M), nor a proof that none exists.
* **Not a grammar.** The family uses s fixed ratio sequences, s → ∞ with R. A fixed grammar has boundedly many deterministic sequences, or guesses them and pays in ambiguity. So nothing here gives a low-ambiguity CFG for Q ∩ R_m, and the bound L^c for actual grammars is not refuted.

## 5. The other suggestions [assessment]

* *Blocks of constant size, M → ∞.* If blocks are ≤ K, offsets alone describe every word, so Proposition 4 gives nothing; an argument must use pumping of a's, i.e. change the structure lemma. An argument that uses only the size of the grammar for words of length n meets another
 obstacle: if poly(n)-size unambiguous CNF grammars generated {uv : |u| = |v| = n, u ≠ v}, then Σ_{|u|=n} uu (all words of length 2n minus that set) would have non-commutative arithmetic circuits of size poly(n). So already "ambiguity ≥ 2" from size alone has to exclude circuits of this form. I know no technique for that.
* *Union of permutation patterns (several periods).* The identity trick becomes rank(1_Z) ≤ (1+rank F)^p, Z = zero set. In n free coordinates and a box of side B the left side is ≤ B^n, and the available upper bound for rank F is exp(O(n))·poly(B). So the method gives at most p = O(log B) again. A gain needs a smaller bound on the number of types.
* *Large blocks.* For M ≥ log L the ply bound p ≥ c·min(M, log B) of `ambiguity-log.md` is within a factor O(log(RM)) of the shell family above, so no large loss is hidden in the rank step.

## 6. Exact open lemma

*(Global ply.)* Is there c > 0 such that, for each fixed K, every family of pieces as in Proposition 4 that covers ℕ_{≥1}^{2M}∖Δ and avoids Δ has a point with all coordinates ≤ poly_K(M) and ply ≥ M^c?
A proof would give A_G(L) ≥ L^{c′}. By the Proposition it must use diagonal points with blocks of very different sizes. A counterexample (global cover with polylogarithmic ply) would close the cover-level route for R_m.
