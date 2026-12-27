# The global ply lemma: what multi-scale covers and fixed grammars give

Date: 2026-12-27 (UTC). Status: Prop. 1, 3, 4 [audited] by agent D (`audit-global-ply.md`), with D's repairs G1, G2 inserted; Cor. 5 **restated after that audit**
(the first version was vacuous) [written proof in a restricted model, awaiting audit]; §2 [assessment].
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
(4) A *new lower-bound mechanism* that uses the fixed grammar, in a restricted model (Prop. 4, Cor. 5). A bounded language of chain ratio words (inside w₁\*⋯w_k\*) has forms with a common zero δ ≠ 0,
‖δ‖ ≤ C_G, so points with x − y = δ are uncovered. Cor. 5 assumes three things: (H1) chain skeletons alone cover the shell boxes, (H2) their ratio words form a CFL, (H3) many forms give many trees at one point.
Then the ambiguity is ≥ c·L for infinitely many L. **None of the three is proved for actual grammars**, and (H2) is not a routine step (§4). Without (H3) polylog ply does not even bound the number of forms.

Notation as in `ambiguity-log.md` and `shell-cover-barrier.md`: z = (x,y) ∈ ℕ_{≥1}^{2M}, a *piece* is c + ℕS with S independent, supports of size ≤ 2 pairwise non-crossing,
entries ≤ K, ‖c‖₁ ≤ C₀ = O(M); the *ply* of a family at z is the number of members containing z.

## 1. Local families at every base point

> **Proposition 1.** Let M ≥ 2, ω ∈ ℕ^M with min ω ≥ 16, B ≤ min ω/8 an integer ≥ 2, and γ := log_{3/2}(max ω/min ω) + 1. There is a finite family of pieces (K = 4, ‖c‖₁ ≤ 10M) that
> (a) misses {x = y} everywhere, (b) contains every z = (ω+h, ω+e) with h, e ∈ {0,…,B−1}^M and h ≠ e, and (c) has ply ≤ γ·s everywhere, s = (4J+4)⌈log₂(18MB²)⌉, J = ⌈log₂ 4B⌉.

*Proof.* Put q_k := min ω·(3/2)^k for k ≥ 0 and split [M] into the classes I_k = {i : q_k ≤ ω_i < q_{k+1}}. If I_k ≠ ∅ then q_k ≤ max ω, so at most ⌊log_{3/2}(max ω/min ω)⌋ + 1 ≤ γ classes are nonempty (grid based at min ω: repair G1 by D; with the grid (3/2)^k the count can fail). For i ∈ I_k and a box point, x_i, y_i ∈ [ω_i, ω_i + B − 1] ⊆ [R_k, 2R_k − 1] with R_k := ⌈q_k⌉: ω_i is an integer ≥ q_k, and ω_i + B − 1 ≤ (9/8)ω_i − 1 < (27/16)q_k − 1 < 2R_k − 1. Apply Lemma 1 of `shell-cover-barrier.md` to the coordinates of I_k (|I_k| in place of M; its proof uses the box bound B and nothing about the shell, so take B as given here; differences on the box satisfy |x_i − y_i| ≤ B − 1). This gives s_k ≤ s ratio words r^{(k,1)},…, such that no nonzero t ∈ ℤ^{I_k} with ‖t‖_∞ ≤ B is a common zero of the forms ψ_{r^{(k,j)}}.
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

> **Proposition 3.** Let G″ (g nonterminals) be as in `ambiguity-log.md` §2, and suppose no G_m is forked. Then there is a finite set A_G ⊂ ℕ² ∖ {0} with |A_G| ≤ (number of simple cycles of G″, edges labelled by rule and side) such that for every m ≥ 3 and every ring C of G_m
> with annotation (p,q): the turn vector is a·e_{|p|} + b·e_{|q|} with (a,b) ∈ A_G (with a = 0 if p = α_{|p|} and b = 0 if q = α_{|q|}). Moreover each annotation (p,q) carries at most g rings, and at most 4g rings have an annotation with {|p|,|q|} = {s,t}. (So at most 4g rings have a given two-block support. For a one-block support {s} the number of rings can grow with m, e.g. annotations (β_s,q) with b = 0 and many q; remark G2 by D.)

*Proof.* A ring of G_m is a cycle (p,A_0,q) → ⋯ → (p,A_{r−1},q) → (p,A_0,q) with distinct A_i (S1 of `ambiguity-log.md`), so it projects to a simple cycle of G″ with fixed sides (left/right) and fixed side nonterminals Z. A left
side child is (p,Z,p) with p = β_s; its unique tree (S2) derives the unique word b^k derived by (β_s,Z,β_s), and since the b-transitions at β_s form a single loop, (β_s,Z,β_s) derives exactly the words b^j with Z ⇒* b^j in G″. So Z derives in G″
exactly one word of b⁺, of length k_Z independent of s and m; same on the right. Hence (a,b) = (Σ_left k_Z, Σ_right k_Z) depends only on the cycle of G″. If p = α_s there is no left side child (Lemma 3 of `ambiguity-log.md`), so a = 0; same for q.
Rings with annotation (p,q) are disjoint and each has a nonterminal (p,A,q), so there are at most g of them. A pair {s,t} allows at most 4 annotations (two states per block). ∎

*Check against the barrier family.* It uses the vectors (1,1), (1,2), (1,3) and singletons (1,0), (0,1): at most 3 per annotation pair. **It does not violate Proposition 3.** What it needs is a choice of s = Θ(log B·log(BM)) *random* ratio words of length M−1.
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

*Chain skeletons.* A skeleton τ of G_m (`ambiguity-log.md` §3) is a *chain skeleton* with ratio word σ ∈ A^{M−1} and sign ε if its list V_τ is S_{σ,ε} and its offset satisfies εψ_σ(c_x − c_y) > 0, c_τ = (c_x,c_y).
Then εψ_σ(x − y) > 0 on the whole set c_τ + ℕV_τ of (3.1). Let Σ_m be the set of ratio words of chain skeletons of G_m and Σ := ∪_m Σ_m. By Proposition 3 one finite A serves all m; Σ is defined by G alone. For R ≥ 2 let 𝔅_{m,R} be the set of z with all coordinates in [R,2R).

> **Corollary 5 (chain model, restated).** Let G be a cycle-free CFG for Q, no G_m forked. Suppose
> (H1) there is R₀ such that for every R ≥ R₀ and all m ≥ m₀(R), every z ∈ 𝔅_{m,R} with x ≠ y lies in c_τ + ℕV_τ for some chain skeleton τ of G_m;
> (H2) Σ is a context-free language.
> Then there is c > 0 (depending on G) with |Σ_m| ≥ c·M for infinitely many m. If in addition
> (H3) there are R₁, c₀ > 0 such that for all large m some point with all blocks ≤ R₁ lies in the sets of chain skeletons with at least c₀|Σ_m| different ratio words,
> then A_G(L) ≥ c′·L for infinitely many L.

*Proof.* If |Σ_m| > M for infinitely many m, the first claim holds. Otherwise |Σ_m| ≤ M for all large m. Σ_m is the set of words of length M−1 in Σ, so Σ has polynomial growth and by the quoted theorem (below) Σ ⊆ w_1\*⋯w_k\*. The words w_i, hence k and L, depend on Σ only.
*Now* fix an integer R ≥ max(R₀, 2(2K^L)^k + 2). Let m ≥ m₀(R) and suppose k|Σ_m| + 1 ≤ (M−1)/(kL+1). Proposition 4 gives δ ≠ 0 with ‖δ‖_∞ ≤ R/2 − 1 and ψ_σ(δ) = 0 for all σ ∈ Σ_m. Take x = ⌊3R/2⌋·𝟙, y = x − δ. All
coordinates lie in [R, 2R−1] and x ≠ y, but ψ_σ(x − y) = 0 for all σ ∈ Σ_m, so z is in no chain skeleton set, against (H1). Hence |Σ_m| > ((M−1)/(kL+1) − 1)/k for all large m.
Under (H3), different ratio words belong to different skeletons, so by (3.1) amb_G(w(z)) ≥ c₀|Σ_m| at a point z with |w(z)| ≤ 2m + 2MR₁. ∎

*What was wrong in the first version (found by D).* It put (H1) on the pieces of (5.1). These have multiplicities ≥ K^{2M}, so for fixed R and large M no such piece with S ≠ ∅ meets the box and (H1) was never satisfied. It also defined Σ through a box whose size R depended on Σ,
and claimed the bound for all large L.

*Quoted theorem.* A context-free language has polynomial growth iff it is bounded. According to D's audit (§3), which read it, this is Theorem 1 of Krieger, Rampersad, Shallit, arXiv:0711.4990, who attribute it to Trofimov (1981), Latteux–Thierrin, Ibarra–Ravikumar (1986), Raz, Incitti and Bridson–Gilman.
Ginsburg–Spanier, whom I named before from memory, is not the source. I did not open these papers myself.

*How far the model is from the real case.*
* **(H2) is open.** My earlier sketch (mark the rings in the yield, intersect with a regular set) does not prove it. The marked yields give a CFL P of words s#t, s the ratio word on the x-side and t on the y-side. Chain skeletons need s = t, a copy condition, and {s : s#s ∈ P} need not be context-free;
 it can also be sparse without being bounded (examples in D's audit, G7). D avoids (H2) by counting pairs s#t; see D's audit §5 and my check of it in `check-of-audit-global-ply.md`.
* **(H1) is a strong restriction.** A grammar may cover a shell box with trees of other shapes, with chains whose root is not x_1, with different shapes at different points, and with full-rank congruence sets. Each of these needs its own version of Proposition 4.
 Proposition 4 may generalise to trees whose forms are products along root paths, if the family is bounded in the tree sense; I have not proved that.
* **(H3)** turns many forms into many trees at one point. Without it Corollary 5 only gives many distinct chain forms.

## 5. Evidence

`check_global-ply.py`: (A) Proposition 1 on boxes around five profiles with min ω ≥ 16 and B ≤ min ω/8 (M = 4, 5; 256 to 6,561 points each), classes based at min ω, including a profile where the old grid gives too many classes: class ranges, number of classes ≤ γ, coverage off the diagonal, avoidance,
every point in both chain cones, ply ≤ number of forms. *Correction:* the first version of this test used profiles with min ω between 5 and 12, outside the hypothesis of Proposition 1, so it was not evidence for it as stated. D's own test (160 profiles inside the hypothesis) is independent. (B) Proposition 4 for three bounded families
(rational ratios included, random block splits and phases): the constructed δ is a common zero in all 300 samples each. All checks pass.

## 6. Exact open lemmas

1. *(Global ply, unchanged.)* As in `shell-cover-barrier.md` §6. By Proposition 1, a proof must use coverage of at least two boxes with different profiles.
2. *(Tree version of Proposition 4.)* If the labelled trees (shape, ratios) of the pieces meeting a shell box form a context-free tree family with polylog members per size, then their forms have a common zero of norm O_G(1). With a proof of (H2) for trees (open already for chains) and a treatment of congruence pieces, this would remove (H1) and give a polynomial bound.
