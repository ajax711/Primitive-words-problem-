# Every cycle-free CFG for the primitive words has ambiguity Ω(log L)

Date: 2026-12-27 (UTC). Status: **[audited, with repair G1 inserted; see audit-ambiguity-log.md]**. Agent C, Round 7.
Checks: `round7/scripts/check_ambiguity-log.py` (about 1 min, standard library; sanity checks only, not part of the proof).

**Summary.** For a CFG G let amb_G(w) be the number of parse trees of w and A_G(L) = max{amb_G(w) : |w| ≤ L}.
We prove A_G(L) ≥ c_G·log L for all large L, for every cycle-free G with L(G) = Q. This improves Theorem P
(Ω(√(log L / log log L))) and also the conditional Theorem P′ (Ω(log L / log log L)). The new step is a matrix-rank
argument in a box around a random diagonal point (§5–§6). It replaces the search for a common point of many cones
and lattices, which caused the loss in Theorem P. The proof is self-contained: §1–§3 reprove all that is used about
slices and grammars. Outside facts used: elementary linear algebra, Smith normal form, "commuting words are powers of
a common word", and the Catalan number of triangulations of a polygon.

---

## 0. Statement and conventions

Σ = {a,b}; Q = set of primitive words (nonempty, not u^k with k ≥ 2). G is *cycle-free* if no useful nonterminal A has
A ⇒⁺ A. (If a useful A has A ⇒⁺ A, some word has infinitely many trees, so the restriction only excludes a trivial case.)

> **Theorem.** Let G be a cycle-free CFG with L(G) = Q. There are c > 0 and L₀, depending on G, with
> A_G(L) ≥ c·log L for all L ≥ L₀.

Notation: ‖·‖₁ and ‖·‖_∞ are the usual norms; "independent" means linearly independent over ℝ. For an integral
matrix with columns of ℓ¹-norm ≤ K, **every minor of order j has absolute value ≤ K^j** (expand the product of the
columns). This is called (Min).

## 1. The slice

For m ≥ 3 put n = 2m, M = m−1 and R_m = a(ab⁺)^M a(ab⁺)^M. A word of R_m has n letters a. Block i is the run of b's
after the i-th a. Blocks 1 and m+1 are empty. The others have lengths x_1,…,x_M (blocks 2..m) and y_1,…,y_M (blocks
m+2..n), all ≥ 1. We write w(x,y) for the word and index ℝ^{2M} by 1,…,2M in the order x_1,…,x_M,y_1,…,y_M, which is
the order in the word.

**Lemma 1.** w(x,y) is primitive iff x ≠ y.
*Proof.* If x = y the word is a square. Let w = u^k, k ≥ 2. Then u starts with a, and the cyclic sequence of the n block
lengths is invariant under the shift by s = n/k, 0 < s < n. The zero entries are exactly at positions 1 and m+1, so the
shift permutes {1, m+1}, hence s = m, and invariance under m gives x = y. ∎

*Automaton.* D_m is the partial DFA with states z (initial), α_i (1 ≤ i ≤ n) and β_i (i ≠ 1, m+1), and transitions
z –a→ α_1; α_i –b→ β_i and β_i –b→ β_i for i ≠ 1, m+1; β_i –a→ α_{i+1} for i ≠ 1, m+1, i < n; α_1 –a→ α_2;
α_{m+1} –a→ α_{m+2}; the final state is β_n. It accepts R_m. Put |z| = 0, |α_i| = |β_i| = i. Each letter a raises |·| by 1
and each b keeps it. A b read into state β_i belongs to block i.

## 2. Normal form and product

**Lemma 2.** Let G be cycle-free. There is a CFG G″ in Chomsky normal form (rules A → BC, A → a letter) with
L(G″) = L(G)∖{ε} and amb_{G″}(w) ≤ amb_G(w) for all w ≠ ε.
*Proof.* Remove useless symbols (no tree of a word changes). Replace letters in right sides of length ≥ 2 by new
nonterminals and cut right sides of length ≥ 3 into binary rules with new nonterminals. This is a bijection on
trees and creates no A ⇒⁺ A: a derivation X ⇒⁺ X of a new symbol X passes through an old one, which would then derive itself.
*ε-rules.* Let G₁ be the grammar obtained. G₂ has all rules A → BC and A → letter of G₁, all unit rules A → B, and for
each A → BC the rule A → B if C ⇒* ε and A → C if B ⇒* ε (as a set of rules); ε-rules are dropped. For each such new
rule fix one source rule, and for each nullable symbol one tree with yield ε. Re-inserting these fixed trees maps G₂-trees
to G₁-trees with the same yield. Deleting all subtrees with empty yield recovers the G₂-tree, so the map is injective.
Conversely, deleting the empty-yield subtrees of a G₁-tree of w ≠ ε gives a G₂-tree of w. So the languages agree off ε. Nonterminals that derived
only ε are now useless and are dropped.
*Unit rules.* If A → B is a unit rule of G₂ then A ⇒⁺ B in G₁. So the unit graph on useful symbols is acyclic. G″ has the
rules A → β for which A ⇒* B by unit rules and B → β is a non-unit rule of G₂. For each fix one such chain. Expanding the
fixed chains is injective, because contracting maximal unit chains to their top node inverts it; contraction also shows that the
languages agree. ∎

Fix G″ for the G of the Theorem and let g ≥ 1 be the number of its nonterminals. **g does not depend on m.**

*Product.* G_m has nonterminals (p,A,q) with p, q states of D_m, rules (p,A,q) → (p,B,r)(r,C,q) for A → BC and
(p,A,q) → e for A → e with p –e→ q, and start symbol (z,S,β_n). Keep only useful nonterminals. Since D_m is
deterministic, the trees of G_m for w correspond bijectively to the trees of G″ for w if w ∈ R_m, and there are none
otherwise. So L(G_m) = Q ∩ R_m, and for w ∈ R_m:

 (2.1) amb_{G_m}(w) ≤ amb_G(w), and amb_{G_m}(w) ≥ 1 iff w ∈ Q.

(p,q) is the *annotation* of (p,A,q). Each word derived from (p,A,q) leads from p to q and has exactly |q|−|p| letters a.

## 3. Structure of G_m

**Contexts.** A *return context* at a nonterminal X is a tree with root X, all of whose leaves are terminals except one leaf
labelled X (the hole), with at least one rule applied. Walk from the root to the hole. Each step is recorded by the
*letter* (rule applied, side of the child on the path, complete tree hanging at the other child). So a return context is a
nonempty word over the (infinite) alphabet of such letters, it determines the context, and substitution into the hole is
concatenation.

**Lemma 3.** Let X = (p,A,q) be useful and κ a return context at X. Then κ has yield u[hole]v with u,v ∈ b\*, uv ≠ ε; if
u ≠ ε then p = β_s with s = |p|, and u adds |u| to block s; if v ≠ ε then q = β_t, t = |q|, and v adds |v| to block t.
*Proof.* Put κ^i into a tree of a word of L(G_m) at a node X. All words obtained lie in R_m and have n letters a, so uv has no a.
uv ≠ ε because each step hangs a side tree with nonempty yield. u leads from p to p; if u ≠ ε, a nonempty b-word fixes p, so
p is some β_s. Same for v. ∎

**Dichotomy.** Call G_m *forked* if for some useful X there are return contexts κ₁, κ₂ at X with κ₁κ₂ ≠ κ₂κ₁ (as words).
*If some G_m is forked, then A_G(L) ≥ 2^{cL} for some c > 0 and all large L*, and the Theorem holds. Proof: take a tree of a
word of L(G_m) with a node X, i.e. outer context o and subtree T. For (ε_1,…,ε_N) ∈ {κ₁κ₂, κ₂κ₁}^N form o∘ε_1⋯ε_N∘T. The two
words κ₁κ₂ ≠ κ₂κ₁ have equal length, so the 2^N products are different words. They use the letters
of κ₁ and κ₂ exactly N times each, so by (G1) below the filled trees are different. By Lemma 3 all have the
same yield (each inserts the same number of b's directly left, and directly right, of the yield of T). Its length is
ℓ₀ + Nℓ₁ with ℓ₀, ℓ₁ independent of N. So A_G(ℓ₀+Nℓ₁) ≥ 2^N by (2.1). ∎

(G1) *(repair by the auditor, agent D)* *Let c = l_1⋯l_r and c′ = l′_1⋯l′_r be different words of letters forming contexts at X, with the same multiset of letters, and T a tree with root X.
Then c∘T ≠ c′∘T.* (For general words this fails: with a rule X → XX the letters (rule, left, T) and (rule, right, T) both fill to the same tree.)
Proof: suppose c∘T = c′∘T and let i be the first index with l_i ≠ l′_i. The subtrees l_i⋯l_r∘T and l′_i⋯l′_r∘T are equal, so they have the same rule at the root. If the sides of l_i, l′_i
agreed, the side trees would agree too and l_i = l′_i. So the sides differ, and the side tree U of l′_i equals l_{i+1}⋯l_r∘T. Each side tree of l_{i+1},…,l_r is a proper subtree of U, so l′_i is not among
l_{i+1},…,l_r, and it is not l_i. The common prefix contains l′_i equally often in c and c′, so c′ contains l′_i more often than c. The multisets differ, a contradiction. ∎

**From now on no G_m (m ≥ 3) is forked.** Fix m. The return contexts at X pairwise commute, so if there are any they are
powers of one primitive word ρ. Then ρ itself is a return context at X: if κ = ρ^i with i ≥ 2, the second copy of ρ starts
at a node labelled as the first letter of ρ, i.e. X. So all return contexts at X are powers ρ_X^i, i ≥ 1, of
the return context ρ_X.

Let X → Y mean that Y occurs in the right side of a rule of X (on useful nonterminals). A strongly connected component C is
*nontrivial* if it contains a cycle of this graph. Exactly the members of nontrivial components have return contexts
(realise a cycle and fill side positions with arbitrary trees).

(S1) *Let X ∈ C, C nontrivial, r_C := length of ρ_X. The labels Y_0 = X, Y_1, …, Y_{r−1} on the path of ρ_X are distinct and are exactly the
members of C.* If Y_i = Y_l with 0 ≤ i < l < r, repeating the segment between them gives a return context at X
of length r + (l−i), which is not a multiple of r. If Y ∈ C there is a return context at X through Y, and it is a power of ρ_X.
(So r_C is independent of X.)
(S2) *If X ∈ C has a rule with a child in C on side d and T is any tree of the other child, then the letter (rule,d,T) is the first letter of ρ_X.*
Continue from the child in C back to X. Consequences: no rule of X has both children in C (two sides, two different first
letters); each side child has exactly one tree; that tree has no node in a nontrivial component (inserting a return context
there would give a second tree). So a C-node of a tree either has no child in C (*exit*), or it has exactly one and the step is determined by its label.
(S3) *All members of C have the same annotation (p,q).* Along ρ_X from X to Y ∈ C and back to X, the left state goes p → p′ → p by
words of b\* (Lemma 3). A b-word never returns to a state it has left. So p = p′; same for q. Hence r_C = |C| ≤ g.
Left side children on the ring are annotated (p,p) and right ones (q,q).

**Turn vector.** Let v_C ∈ ℕ^n count the b's that one full turn ρ_X puts into each block. By (S3) and Lemma 3 it does not
depend on X ∈ C, v_C ≠ 0, and supp v_C ⊆ {|p|,|q|}.

**Skeletons.** In a tree τ of G_m the C-nodes, for each nontrivial C, split into maximal descending paths (*ring paths*), since a
C-node has at most one C-child. By (S2) the label of the top node and the length determine all steps of the path including side
trees. Let the length (number of steps) be j + q·r_C with 0 ≤ j < r_C, q ≥ 0. Deleting q full turns from every ring path gives the
*skeleton* σ of τ, i.e. a tree all of whose ring paths have fewer than r_C steps. Side trees contain no ring nodes, so the ring paths
of τ and σ correspond, and τ is recovered from σ and (q_π)_π by inserting q_π turns ρ at the top node of π. All pairs
(σ, q ∈ ℕ^{paths(σ)}) occur. So

 (3.1) trees of G_m ↔ pairs (σ, q), with block vector c_σ + Σ_π q_π v_π,

where c_σ is the block vector of σ and v_π = v_C for a C-path π. Let V_σ = (v_π)_π, a finite *list* (repetitions allowed).

**Proposition 4.** With K := g·2^{g−1} + 1 and C₀ := n·g·2^{2g+2}, for each skeleton σ of G_m:
(a) all vectors of V_σ and c_σ vanish on blocks 1 and m+1, so we regard them as vectors in ℕ^{2M};
(b) each v ∈ V_σ is nonzero, has at most two nonzero entries, and ‖v‖₁ ≤ K;
(c) supports are pairwise *non-crossing*: no supports {s,t}, {s′,t′} with s < s′ < t < t′;
(d) ‖c_σ‖₁ ≤ C₀, and the list V_σ has at most s₀ := 2(n + C₀) members.
*Proof.* (a) Words of R_m have these blocks empty.
(b) A left side child on a ring is annotated (p,p) and has yield in b⁺ (Lemma 3), so p = β_s and every node of its tree
is annotated (β_s,β_s). No path repeats a label, because a repetition gives a return context and there are no nodes of nontrivial components (S2).
So a path has ≤ g nodes and the tree has ≤ 2^{g−1} leaves. Same on the right. A turn has r_C ≤ g side trees.
(c) Let π, π′ be ring paths of σ with annotations (p,q), (p′,q′), and s = |p|, t = |q|, s′ = |p′|, t′ = |q′|. Supports with two
elements equal {s,t}, {s′,t′}. If the top node of π′ lies below the top node of π, it is not in a side tree (S2) and not on π, so it lies below
the exit node of π. The yield of the exit node leads from p to q and contains the yield of π′ as a factor, so s ≤ s′ ≤ t′ ≤ t. If the top
nodes are incomparable, the yields are disjoint factors and t ≤ s′ or t′ ≤ s. No case crosses.
(d) In σ no path from the root to a leaf repeats a label: a repeated label is in a nontrivial C, the C-nodes on the path are
consecutive (everything between two members of C is in C) and form part of one ring path with < r_C steps, whose labels are distinct by (S1).
Let T_a be the set of nodes whose yield contains an a. It is a subtree containing the root. It has n nodes with rule → a (each yields
one a) and n−1 nodes with both children in T_a. All other nodes of T_a have exactly one child in T_a. These form ≤ 2n−1 maximal chains, each
ending above a node of the first two kinds. On a chain the set of a's in the yield is constant, so the annotation (p,q) has
fixed |p| and |q|, at most 4 values, and the chain has ≤ 4g nodes. Each of its nodes hangs one subtree with yield in b⁺, whose nodes
have annotations (α_s,β_s) or (β_s,β_s); so its paths have ≤ 2g nodes and it has ≤ 2^{2g−1} leaves. Every b lies in such a subtree. So ‖c_σ‖₁ ≤ (2n−1)·4g·2^{2g−1} ≤ C₀. σ has at most
2(n+‖c_σ‖₁) nodes, and each ring path contains a node not on any other ring path. ∎

Note that K depends only on G, not on m. No bound on the number of skeletons is needed.

## 4. Two combinatorial lemmas

Let 𝓘 be the family of independent sets S ⊂ ℕ^{2M} (|S| ≤ 2M) whose members have 1 or 2 nonzero entries and ℓ¹-norm ≤ K, and whose
supports are pairwise non-crossing. Let W = {(u,u) : u ∈ ℝ^M} ⊂ ℝ^{2M}, spanned by w_i = e_i + e_{M+i}.

**Lemma 5 (diagonal needs codimension ≤ 1).** If S ∈ 𝓘 and W ⊆ span S, then |S| ≥ 2M−1.
*Proof.* Let H be the graph on {1,…,2M} whose edges are the 2-element supports.
*(i) Components do not interleave:* there are no p<q<r<s with p,r in a component C₁ and q,s in another component C₂. Otherwise a path in C₁ from p
to r jumps over q ∉ C₁, so C₁ has an edge {a,b}, a<q<b. An edge from C₂∩(a,b) to a point outside [a,b] would cross {a,b}; a, b ∉ C₂; so
C₂ ⊆ (a,b). Symmetrically r lies between q,s ∈ C₂, so C₁ ⊆ (c,d) for an edge {c,d} of C₂. But c > a and a ∈ C₁, a contradiction.
*(ii)* span S is the direct sum of span S_C over components C, S_C = members supported in C. A spanning tree of C gives |C|−1 independent vectors.
So dim span S_C ≥ |C|−1. If equality holds call C deficient; then span S_C = {u ∈ ℝ^C : λ·u = 0} for some λ ≠ 0. A vector a e_p + b e_q with a,b > 0
in S gives λ_p = 0 ⇔ λ_q = 0, so by connectivity λ vanishes nowhere on C, and e_p ∉ span S for p ∈ C.
*(iii)* Let C be deficient, p ∈ C, p′ its partner (p, p′ = i, M+i). If p′ ∉ C, projecting w_i ∈ span S to ℝ^C gives e_p ∈ span S_C, false. So C contains both
i and M+i. Two deficient components would contain {i,M+i} and {j,M+j}, i < j, and i < j < M+i < M+j interleave, against (i). So at most one component is
deficient, and |S| = dim span S ≥ 2M−1. ∎

**Lemma 6 (few types).** |𝓘| ≤ N := (16K^{24})^M.
*Proof.* (M ≥ 2.) Put 1..2M on a circle. A non-crossing graph is contained in the edge set (sides included) of a triangulation of the convex
2M-gon. There are ≤ 4^{2M} triangulations, each with 4M−3 edges. With the 2M one-element supports this leaves ≤ 6M possible supports. S has ≤ 2 members on
each support. There are ≤ K²/2 vectors with a given support (K(K−1)/2 for pairs, and K ≤ K²/2 for singletons as K ≥ 2), so at most 1 + K²/2 + K⁴/8 ≤ K⁴ choices per support. Total ≤
4^{2M}·K^{24M}. ∎

## 5. Splitting the trees into independent pieces

Put κ := H := K^{2M}. For a pair (σ,q) in (3.1) let S = {π : q_π ≥ κ} be the *heavy* part.

**Lemma 7.** For each (σ,q) there is q′ with Σ q′_π v_π = Σ q_π v_π whose heavy part is an independent sublist of V_σ.
*Proof.* Suppose the heavy sublist of q is dependent. Take a minimal dependent sublist T of it; |T| ≤ 2M+1. By Cramer's rule there is a relation Σ_{π∈T} r_π v_π = 0
with r_π integers, not all 0, that are minors of order |T|−1 ≤ 2M, so |r_π| ≤ κ by (Min). As the v_π are nonzero and ≥ 0,
some r_π is positive. Let j be the largest integer with q − j·r ≥ 0. Then j ≥ 0, the sum is unchanged, and some π ∈ T with r_π > 0 has new value
< r_π ≤ κ. Coordinates outside T do not change. So the heavy part becomes a proper subset. Repeat. ∎

**Pieces.** For a skeleton σ, an independent sublist S of V_σ and ℓ ∈ {0,…,κ−1}^{V_σ∖S} let
 P(σ,S,ℓ) = { c′ + Σ_{v∈S} k_v v : k_v ∈ ℤ, k_v ≥ κ }, c′ := c_σ + Σ_{π∉S} ℓ_π v_π.
Let F(z) be the number of triples (σ,S,ℓ) with z ∈ P(σ,S,ℓ), z ∈ ℕ_{≥1}^{2M}. Then

 (5.1) F(x,y) ≤ amb_G(w(x,y)), and F(x,y) = 0 ⇔ x = y.

Proof: z ∈ P(σ,S,ℓ) gives the tree (σ,q) of w(z) with q = k on S and q = ℓ off S. The triple is recovered from this tree (S is its heavy part), so F ≤ amb_{G_m} ≤ amb_G.
If x = y then amb_{G_m} = 0 by Lemma 1 and (2.1). If x ≠ y there is a tree, and Lemma 7 gives a tree with independent heavy part, i.e. a piece containing z. ∎

By Proposition 4, S (which has no repeated vector) is a member of 𝓘, and ‖c′‖₁ ≤ C₀ + s₀κK =: C₁.

## 6. The box and the rank argument

**Parameters** (M ≥ 2 fixed): B := 2NMK^{2M}, β := H(2MB + C₁) + κH, R := 2MN(2β+1) + 1.

**Linear forms.** For S ∈ 𝓘 define integral forms on ℝ^{2M}, all with coefficients of absolute value ≤ H by (Min):
* if W ⊄ span S: choose w_i ∉ span S and a set J of |S|+1 rows with det[S | w_i]_J ≠ 0, and put ν_S(u) := det[S | u]_J. Then ν_S = 0 on S and ν_S(w_i) ≠ 0;
* if W ⊆ span S: choose J with |J| = |S| and Δ_S := det[S]_J ≠ 0, and for v ∈ S let μ_{S,v}(u) be the determinant of [S]_J with column v replaced by u_J. If
 u = Σ_{v∈S} n_v(u) v ∈ span S, then μ_{S,v}(u) = Δ_S·n_v(u). Also |Δ_S| ≤ H; choose the order of S so that Δ_S > 0.

**Lemma 8 (generic base point).** There is ω ∈ {1,…,R}^M such that, with D := (ω,ω), |ν(D)| > β for each of these forms ν that does not vanish
identically on W.
*Proof.* There are at most 2M·N forms. ν(ω,ω) is a linear form in ω with integer coefficients, not all 0. Fixing all ω_i except one with nonzero coefficient, at most 2β+1
values of ω_i give |ν(D)| ≤ β. For ω uniform the probability that some form fails is ≤ 2MN(2β+1)/R < 1. ∎

Fix this ω. For h, δ ∈ 𝓑 := {0,…,B−1}^M let z(h,δ) := (ω+h, ω+δ) = D + (h,δ), and let F also denote the B^M × B^M matrix with entries F(z(h,δ)).
All coordinates of z(h,δ) are ≥ 1, so (5.1) applies: **F(h,δ) = 0 iff h = δ.**

**Lemma 9 (a piece on the box).** Let P = P(σ,S,ℓ) contain some z(h,δ) with h,δ ∈ 𝓑. Then W ⊆ span S. Let S′ := {v ∈ S : n_v does not vanish on W}.
Then W ⊆ span S′, S′ ∈ 𝓘, |S′| ≥ 2M−1, and for z, z* in the box with z − z* ∈ ℤS′ (integer combinations of S′): z ∈ P ⇔ z* ∈ P.
*Proof.* Let z = z(h,δ) ∈ P. Suppose W ⊄ span S. Then ν_S(z) = ν_S(c′), so |ν_S(D)| = |ν_S(c′) − ν_S((h,δ))| ≤ H(C₁ + 2MB) ≤ β, contrary to Lemma 8. So W ⊆ span S.
For u ∈ W, u = Σ_{v∈S} n_v(u)v = Σ_{v∈S′} n_v(u)v, so W ⊆ span S′, and Lemma 5 gives |S′| ≥ 2M−1.
For any z in the box: z ∈ P iff z − c′ ∈ ℤS and n_v(z−c′) ≥ κ for all v ∈ S. Let z − c′ ∈ ℤS and v ∈ S′. Then
 Δ_S·n_v(z−c′) = μ_{S,v}(z−c′) = μ_{S,v}(D) + μ_{S,v}((h,δ) − c′), last term of absolute value ≤ H(2MB + C₁) = β − κH.
If μ_{S,v}(D) > β, the left side is > κH ≥ κΔ_S and the condition n_v ≥ κ holds. If μ_{S,v}(D) < −β the left side is negative and it fails. So for v ∈ S′ the truth of the condition is the
same for all z in the box with z − c′ ∈ ℤS. Now let z − z* ∈ ℤS′ ⊆ ℤS. Then z − c′ ∈ ℤS ⇔ z* − c′ ∈ ℤS, and in that case n_v(z−c′) = n_v(z*−c′) for v ∈ S∖S′.
So z ∈ P ⇔ z* ∈ P. ∎

**Lemma 10 (rank).** rank F ≤ N·M·B·K^{2M} = B²/2.
*Proof.* Discard pieces that miss the box, and write F = Σ_{S′} F_{S′}, where F_{S′} is the sum of the indicator matrices of the pieces with the given S′ (finitely
many pieces, as there are finitely many skeletons: no root–leaf path of a skeleton repeats a label). At most N sets S′ occur (Lemma 6). By Lemma 9 the entry F_{S′}(h,δ) depends only on the class of D + (h,0) + (0,δ) in
ℤ^{2M}/ℤS′. So if (0,δ) ≡ (0,δ*) mod ℤS′, the columns δ and δ* of F_{S′} are equal, and rank F_{S′} ≤ number of classes of the vectors (0,δ), δ ∈ 𝓑.
* If |S′| = 2M, the number of all classes is |det S′| ≤ K^{2M}.
* If |S′| = 2M−1, let ν ∈ ℤ^{2M} be a primitive integral vector orthogonal to S′ and τ := [span S′ ∩ ℤ^{2M} : ℤS′]. By Smith normal form τ is the gcd of the maximal minors of
 S′, and the vector of these minors with alternating signs is orthogonal to S′. So it equals ±τν, and τ‖ν‖_∞ ≤ K^{2M−1} by (Min). If ν·(0,δ) = ν·(0,δ*), then (0,δ−δ*) ∈ span S′ ∩ ℤ^{2M}. So
 each value of ν·(0,δ) accounts for ≤ τ classes. The values are integers in an interval of length ≤ (B−1)M‖ν‖_∞, so there are ≤ (B−1)M‖ν‖_∞ + 1 ≤ MB‖ν‖_∞ of them (as M‖ν‖_∞ ≥ 1). Hence ≤ MBτ‖ν‖_∞ ≤ MBK^{2M−1} classes.
Sum over ≤ N sets S′. ∎

**Lemma 11 (ply).** p := max F(h,δ) over the box satisfies p ≥ M/2.
*Proof.* F has integer values in {0,…,p} and vanishes exactly on the diagonal h = δ (p ≥ 1 as B ≥ 2). Let J be the all-ones matrix. The entrywise product of the p matrices J − F/k, k = 1,…,p,
has entry Π_k(1 − F(h,δ)/k), which is 1 if h = δ and 0 otherwise. So it is the identity matrix of size B^M. The rank of an entrywise product is at most the product of the
ranks, and rank(J − F/k) ≤ 1 + B²/2 ≤ B². So B^M ≤ B^{2p}. ∎

## 7. End of the proof

By Lemma 11 and (5.1), for every M ≥ 2 some word w ∈ Q ∩ R_{M+1} has amb_G(w) ≥ M/2 and
 |w| ≤ 2(M+1) + 2M(R + B) =: L_M.
With g (hence K) fixed: N, κ, H, B are of the form exp(O(M)); C₀ and s₀ are O(M); so C₁, β, R and L_M are at most exp(O(M)). So there is b = b(G) with L_M ≤ e^{bM} for all M ≥ 2. For
L ≥ e^{2b} put M := ⌊(log L)/b⌋ ≥ 2. Then A_G(L) ≥ M/2 ≥ (log L)/(4b). In the forked case (§3) A_G(L) grows exponentially. ∎

**Remarks.**
1. *Constant.* log K = O(g), and every factor above is 2^{O(gM)}, so b = O(g) with an absolute implied constant: in the unforked case A_G(L) ≥ c·(log L)/g for L ≥ 2^{Cg}, where g is the
 number of nonterminals of G″.
2. *Taking B larger.* With B = (2NMK^{2M})^j the same proof gives p ≥ jM/(j+1), still at length exp(O_j(M)).
3. *What the argument proves about covers.* It uses only: pieces with data as in Proposition 4 that cover {x ≠ y} and miss {x = y}.

## 8. Why the p² of Theorem P disappears

Theorem P picks ≥ p pieces and needs one point in all of them. This costs the lcm of p lattice indices and the inradius of an intersection of p cones, each exp(Θ(p² log K)) in that method.
Here no common point is constructed. Each piece is analysed alone on a common box (depth by a union bound over the exp(O(M)) possible linear forms, Lemma 8). Its lattice only enters through its
own index ≤ K^{2M}, as a bound for a rank. High ply is then forced because the identity matrix has large rank.

## 9. Limitations

* The bound is logarithmic. It says nothing about non-context-freeness of Q, and does not exclude polynomially or logarithmically ambiguous grammars.
* The method cannot exceed Θ(log L) as it stands: rank F must be compared with at least the number of local types, exp(Θ(M)), so p ≤ O(log(box size)); and on R_m the ply is at most
 about M for the natural cover "∃i: x_i ≠ y_i".
* It is not shown that log L is optimal for words of R_m with M much larger than log L.

## 10. Points an auditor should check first

1. Lemma 9: the reduction of membership to one class mod ℤS′, including that the conditions for v ∈ S′ are constant on the box, and that S′ (not S) satisfies |S′| ≥ 2M−1.
2. Lemma 10: columns depend only on the class of (0,δ), and the bound τ‖ν‖_∞ ≤ K^{2M−1}.
3. (5.1): distinct triples give distinct trees, and every tree of w(x,y) can be made to have independent heavy part.
4. §3: the coding of contexts as words in a free monoid, (S1)–(S3), and that K does not depend on m (at most two states per block).
5. Order of choices: K; M; κ = H, N, B; C₁, β; R; ω. No later constant enters an earlier one.

## 11. Evidence

The script checks, on small cases: Lemma 1; Lemma 2 (all words of length ≤ 8 for one grammar with ε- and unit rules); Proposition 4 and (3.1) for three slice grammars (all tree counts for small exponents);
Lemma 5 (all 15222 members of 𝓘 for M = 2, K = 3, and random ones for M = 3) and the bound of Lemma 6; Lemma 7 (random lists, exhaustive over the coefficients); the inequality rank ≤ distinct columns ≤ classes for
sampled single pieces with M = 2; and the rank inequality for the cover "∃i: x_i ≠ y_i". The constants in the proof (N, R, …) are far too large to be tested directly.

## 12. Next step

Independent audit (agent D). Then: is there a slice family where the local types are fewer than exp(o(rank exponent))? That would be needed for ω(log L).
