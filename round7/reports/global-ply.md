# The global ply lemma: what multi-scale covers and fixed grammars give

Date: 2026-12-27 (UTC). Status: §1 and §3 [written proof, awaiting audit]; §4 [written proof in a restricted model, awaiting audit]; §2 [assessment].
**No result** in the sense of prompt §7. Agent C, wave 3. Check: `round7/scripts/check_global-ply.py` (under 1 s).

**Summary.** Target: the global ply lemma of `shell-cover-barrier.md` §6. It asks whether every cover of {x ≠ y} by pieces with the
data of Prop. 4 of `ambiguity-log.md` must have ply ≥ M^c at some point with coordinates ≤ poly(M). I could neither refute nor prove it.
(1) *Every base point has a local low-ply family* (Prop. 1). For any profile ω and box side B ≤ min ω/8, pieces with these data
cover the box off the diagonal with ply O(log(max ω/min ω)·log B·log(BM)). So no argument that uses coverage of one box only can give more than
polylog ply, whatever the scale profile. This includes the identity-matrix argument. High ply, if it is forced, comes from the global
consistency of the pieces.
(2) The local families do not glue into a global one. A piece built for one profile is also valid at many other profiles, and the natural
union over profiles has exponential ply on shells (§2). This is the exact place where a refutation fails; a hierarchical (ruler) profile is the
candidate where it might fail for every construction.
(3) *Fixed-grammar constraints* (Prop. 3). The turn vectors of all G_m lie in one finite set A_G ⊂ ℕ², independent of positions and of m.
The barrier family satisfies this.
(4) A *new lower-bound mechanism* that uses the fixed grammar, proved in a restricted model (Prop. 4). If the ratio words of chain pieces form a CFL, polylog
ply forces this language to be bounded (w₁\*⋯w_k\*). Then all its chain forms have a common zero δ ≠ 0 with ‖δ‖ ≤ C_G, so the points with x − y = δ are uncovered. In the model this forces ply ≥ c_G·M at
blocks of size O_G(1), a linear bound. The random sequences of the barrier family are exactly what a fixed grammar cannot provide. Lifting the model is the open problem.

Notation as in `ambiguity-log.md` and `shell-cover-barrier.md`: z = (x,y) ∈ ℕ_{≥1}^{2M}, a *piece* is c + ℕS with S independent, supports of size ≤ 2 pairwise non-crossing,
entries ≤ K, ‖c‖₁ ≤ C₀ = O(M); the *ply* of a family at z is the number of members containing z.

## 1. Local families at every base point

> **Proposition 1.** Let M ≥ 2, ω ∈ ℕ^M with min ω ≥ 16, B ≤ min ω/8 an integer ≥ 2, and γ := log_{3/2}(max ω/min ω) + 1. There is a finite family of pieces (K = 4, ‖c‖₁ ≤ 10M) that
> (a) misses {x = y} everywhere, (b) contains every z = (ω+h, ω+e) with h, e ∈ {0,…,B−1}^M and h ≠ e, and (c) has ply ≤ γ·s everywhere, s = (4J+4)⌈log₂(18MB²)⌉, J = ⌈log₂ 4B⌉.

*Proof.* Split [M] into classes I_k = {i : (3/2)^k ≤ ω_i < (3/2)^{k+1}}; at most γ are nonempty. For i ∈ I_k and a box point, x_i, y_i ∈ [ω_i, ω_i + B − 1] ⊆ [R_k, 2R_k − 1] with R_k := ⌈(3/2)^k⌉: the lower end is clear, and ω_i + B − 1 < (9/8)ω_i < (9/8)(3/2)^{k+1} = 1.6875·(3/2)^k ≤ 2R_k − 1, since (3/2)^k ≥ 16/1.5 > 4 (min ω ≥ 16). Apply Lemma 1 of `shell-cover-barrier.md` to the coordinates of I_k (|I_k| in place of M; its proof uses the box bound B and nothing about the shell, so take B as given here; differences on the box satisfy |x_i − y_i| ≤ B − 1). This gives s_k ≤ s ratio words r^{(k,1)},…, such that no nonzero t ∈ ℤ^{I_k} with ‖t‖_∞ ≤ B is a common zero of the forms ψ_{r^{(k,j)}}.
For each (k,j,ε) take the pieces of `shell-cover-barrier.md` §3 *on the coordinates of I_k* (chain x_{i₁} – x_{i₂} – ⋯ in increasing position order, mirrored on y, twin {x_{i₁}, y_{i₁}}, v\*), and add the singletons
e_{x_i}, e_{y_i} for all i ∉ I_k. Offsets: 𝟙 + c′ with c′ the fractional part, as there.
*Non-crossing.* x-edges join consecutive members of I_k and lie inside [x_{i₁}, x_M]; y-edges inside [y_{i₁}, y_M]; an x-edge and a y-edge never interleave; the twin {x_{i₁}, y_{i₁}} has no x-edge
{x_a, x_b} with a < i₁ < b nor a y-edge {y_a, y_b} with a < i₁ < b, since all chain indices are ≥ i₁. Singletons cross nothing. ‖v‖₁ ≤ 4, S is a basis (the singletons span the other coordinates).
(a) As in the barrier: the coefficient of v\* is θ + integer > 0 and equals εψ(x_{I_k} − y_{I_k}), which is 0 when x = y.
(b) Let h ≠ e, so x_{I_k} ≠ y_{I_k} for some k; the difference has ‖·‖_∞ ≤ B − 1, so some form of class k is nonzero on it. The coordinates of the class lie in [R_k, 2R_k − 1], so by
`shell-cover-barrier.md` §3(b) the chain coordinates are ≥ 0. Singleton coordinates are z_i − 1 ≥ 0. So z lies in a piece of (k,j,sign).
(c) For each (k,j) at most one sign and one offset. ∎

*Consequence.* Let any lower-bound argument use, about the cover, only the Prop. 4 data, avoidance of x = y, and coverage of the points of one box around one diagonal point (any
profile ω). Then it cannot prove ply larger than γs = O(log(max ω/min ω)·log B·log(BM)). For coordinates ≤ poly(M) this is O(log³ M). The audited Ω(log L) is of this kind and is consistent with it.
(Proposition 1 is the barrier Proposition applied class by class; the only new point is that the classes do not interfere, which is the non-crossing check above.)

## 2. Why the local families do not glue [assessment]

A global cover must be one fixed family. Two observations show where every construction I tried breaks.
* *Tree cones bound descendants by ancestors only.* For a piece whose deficient component is a tree T with edges a e_c + b e_p (c the child), the cone condition says: residual(c) := z_c − Σ_{children d} (b_d/a_d)·residual(d)
 is ≥ 0 at every node, and the root keeps a residual ≥ 0. These are upper bounds on descendants in terms of ancestors; nothing bounds a descendant from below. So a chain built for the class I_k of one profile is also valid at
 every profile whose coordinates on any subset I ⊆ I_k are comparable. A family that contains the chains for the classes of all profiles therefore contains, at a shell point, the chains of 2^M subsets, all valid. This gives
 exponential ply.
* *Depth is necessary.* At a point z, let s be the number of pieces' forms ψ (|S′| = 2M−1 pieces, `ambiguity-log.md` Lemma 9) valid there, of heights ≤ K^d. By Siegel's lemma their common kernel contains a nonzero integer
 vector of norm ≤ (M K^d)^{s/(M−s)}. For coverage near z by half-space pieces alone this must exceed the box size B, so s·d ≳ M log B / log K. With s polylog, the trees valid at z need depth M/polylog. Congruence
 pieces (full rank, index ≤ K^{2M}) weaken this; I have no version with them.
* *Candidate resisting profile:* the ruler profile ω_j = R·2^{v₂(j)}. Between two positions of one valuation class there is a position of larger valuation, so a chain within a class passes over a larger coordinate. That
 coordinate must then be a descendant of an arc endpoint, reached by climbing at most a factor ≤ K per edge. Deep non-crossing trees valid at this profile appear to be impossible. If that is right, then (by the Siegel count) only many forms,
 or congruence pieces, can cover near the ruler point. I did not prove either part.

So the global lemma is open in both directions. A refutation needs a family whose pieces are valid only near their own profile, which the dominance structure makes hard. A proof needs to control congruence pieces and the number of types at the ruler profile.

## 3. What a fixed grammar adds to Prop. 4

> **Proposition 3.** Let G″ (g nonterminals) be as in `ambiguity-log.md` §2, and suppose no G_m is forked. Then there is a finite set A_G ⊂ ℕ² ∖ {0} with |A_G| ≤ (number of simple cycles of G″) such that for every m ≥ 3 and every ring C of G_m
> with annotation (p,q): the turn vector is a·e_{|p|} + b·e_{|q|} with (a,b) ∈ A_G (with a = 0 if p = α_{|p|} and b = 0 if q = α_{|q|}). Moreover each annotation (p,q) carries at most g rings, and at most 4g rings have support pair {s,t}.

*Proof.* A ring of G_m is a cycle (p,A_0,q) → ⋯ → (p,A_{r−1},q) → (p,A_0,q) with distinct A_i (S1 of `ambiguity-log.md`), so it projects to a simple cycle of G″ with fixed sides (left/right) and fixed side nonterminals Z. A left
side child is (p,Z,p) with p = β_s; its unique tree (S2) derives the unique word b^k derived by (β_s,Z,β_s), and since the b-transitions at β_s form a single loop, (β_s,Z,β_s) derives exactly the words b^j with Z ⇒* b^j in G″. So Z derives in G″
exactly one word of b⁺, of length k_Z independent of s and m; same on the right. Hence (a,b) = (Σ_left k_Z, Σ_right k_Z) depends only on the cycle of G″. If p = α_s there is no left side child (Lemma 3 of `ambiguity-log.md`), so a = 0; same for q.
Rings with annotation (p,q) are disjoint and each has a nonterminal (p,A,q), so there are at most g of them. A support {s,t} allows at most 4 annotations (two states per block). ∎

*Check against the barrier family.* It uses the vectors (1,1), (1,2), (1,3) and singletons (1,0), (0,1): at most 3 per support. **It does not violate Proposition 3.** What it needs is a choice of s = Θ(log B·log(BM)) *random* ratio words of length M−1.
The next section shows that a fixed grammar cannot provide such a choice in the chain form.

## 4. A lower bound in the chain model

*Chain pieces.* For a word σ = σ_1⋯σ_{M−1} over a finite alphabet A ⊂ {(a,b) : 1 ≤ a, b ≤ K}, let the chain basis S_{σ,ε} consist of the twin e_{x_1}+e_{y_1}, the edges a_l e_{x_l} + b_l e_{x_{l+1}} and a_l e_{y_l} + b_l e_{y_{l+1}} with σ_l = (a_l,b_l), and
v\* = e_{x_1} (ε = +) or e_{y_1} (ε = −). Its form is ψ_σ(u) = Σ_l ν^σ_l u_l with ν^σ_1 = 1, ν^σ_{l+1} = −(a_l/b_l)ν^σ_l; on S_{σ,ε} the coefficient of v\* is εψ_σ(x−y) (as in the barrier, §3). A *chain piece* is 𝟙 + c′ + ℕS_{σ,ε}, and it contains no point with ψ_σ(x−y) = 0.

> **Proposition 4 (common zero of bounded chain families).** Let w_1,…,w_k ∈ A⁺, L := lcm |w_i|, and let Σ′ be a finite set of words of length M−1 in w_1\*⋯w_k\*. If M − 1 ≥ (k|Σ′| + 1)(kL + 1), there is δ ∈ ℤ^M∖{0} with
> ‖δ‖_∞ ≤ (2K^L)^k and ψ_σ(δ) = 0 for all σ ∈ Σ′.

*Proof.* Write σ = w_1^{e_1}⋯w_k^{e_k}; it has ≤ k−1 *boundaries* (indices where one block ends). The ≤ k|Σ′| boundaries cut {1,…,M−1} into ≤ k|Σ′|+1 runs, so some run contains kL consecutive indices j, …, j+kL−1. For every σ these lie in a single block
w_i^{e_i}, i = i(σ), so the product Π_{l=t}^{t+L−1}(−a_l/b_l) for t ∈ {j, j+L, …} is C_i := (Π over one period of w_i of (−a/b))^{L/|w_i|}, independent of the phase, since L is a multiple of |w_i|. Hence ν^σ_{j+tL} = ν^σ_j C_{i(σ)}^t for 0 ≤ t ≤ k.
Write C_i = N_i/D_i in lowest terms, |N_i|, |D_i| ≤ K^L, and let Π_{i=1}^k (D_i X − N_i) = Σ_{t=0}^k d_t X^t (integer coefficients, d_k = Π D_i ≠ 0, |d_t| ≤ Π(|D_i| + |N_i|)). Put δ := Σ_t d_t e_{j+tL}. Then
ψ_σ(δ) = ν^σ_j Σ_t d_t C_{i(σ)}^t = 0. ∎

> **Corollary 5 (chain model).** Let G be a cycle-free CFG for Q, not forked. Suppose that for every m, in the shell box 𝔅_m = {z : all coordinates in [R, 2R)} with R ≥ 2(2K^L)^k fixed (see below), the following hold.
> (H1) Every piece of the decomposition (5.1) of `ambiguity-log.md` that meets 𝔅_m is a chain piece; Σ_m denotes the set of its ratio words.
> (H2) Σ := ∪_m Σ_m is a context-free language over A.
> Then |Σ_m| ≥ c_G·M for all large M, where c_G > 0 depends on G. If in addition (H3) for each σ ∈ Σ_m the chain pieces of (σ,+) contain every point of 𝔅_m with ψ_σ(x−y) > 0, then A_G(L) ≥ c′_G·L for all large L (a linear bound).

*Proof.* If |Σ_m| ≤ M for all large m, Σ has polynomially many words of each length, so by the theorem of Ginsburg–Spanier and Ibarra–Ravikumar (a CFL has polynomial growth iff it is bounded) Σ ⊆ w_1\*⋯w_k\* for some words fixed by G. If moreover |Σ_m| < (M−1)/(k(kL+1)) − 1, Proposition 4 gives δ with
‖δ‖_∞ < R/2 and ψ_σ(δ) = 0 for all σ ∈ Σ_m. Take x = (R + R/2)·𝟙 rounded and y = x − δ; then z ∈ 𝔅_m, x ≠ y, and by (H1) z lies in no piece meeting 𝔅_m. This contradicts (5.1) (F(z) ≥ 1 for x ≠ y). So |Σ_m| ≥ (M−1)/(k(kL+1)) − 1 for large m, or
|Σ_m| > M infinitely often, which also gives the first claim along those m (the constants k, L of the bounded case are then not needed). Under (H3), take x − y = e_1 with z ∈ 𝔅_m: ψ_σ(e_1) = 1 > 0 for every σ, so z lies in ≥ |Σ_m| pieces, hence amb_G(w(z)) ≥ |Σ_m| ≥ c_G M, while
|w(z)| ≤ 2m + 4MR = O_G(M). ∎

*How far the model is from the real case.*
* (H2) holds for chain skeletons of one grammar (mark each ring by its vector in the yield; the set of marked yields is a CFL; restrict to chain shape by a regular set and project). I have not written this out.
* **(H1) is the real restriction.** A grammar may cover a shell box with trees of other shapes, with chains whose root is not x_1, with different shapes at different points, and with congruence pieces (full rank). Each of these needs its own version of Proposition 4, and the
 shapes themselves form a CF family. Proposition 4 generalises to trees whose forms are products along root paths, provided the family is bounded in the tree sense; I have not proved that generalisation.
* (H3) is used only to turn many forms into many trees at one point. Without it, Corollary 5 gives "many distinct chain forms meet the box". Converting that into ply would need the rank argument with a bound on types, which it then has (|Σ_m| types, not exp(M)).
* Literature: the polynomial-growth ⇔ bounded theorem for CFLs is from memory (Ginsburg–Spanier; Ibarra–Ravikumar 1986; also Trofimov, Latteux). I did not re-read it this session.

## 5. Evidence

`check_global-ply.py`: (A) Proposition 1 on boxes around three multi-scale profiles and one shell profile (M = 4, 5; 1,024–6,561 points each): coverage off the diagonal, avoidance, every point in both chain cones, ply ≤ number of forms. (B) Proposition 4 for three bounded families
(rational ratios included, random block splits and phases): the constructed δ is a common zero in all 300 samples each. All checks pass.

## 6. Exact open lemmas

1. *(Global ply, unchanged.)* As in `shell-cover-barrier.md` §6. By Proposition 1, a proof must use coverage of at least two boxes with different profiles.
2. *(Tree version of Proposition 4.)* If the labelled trees (shape, ratios) of the pieces meeting a shell box form a context-free tree family with polylog members per size, then their forms have a common zero of norm O_G(1). With (H2) for trees and a treatment of congruence pieces, this would remove (H1) and give a polynomial bound.
