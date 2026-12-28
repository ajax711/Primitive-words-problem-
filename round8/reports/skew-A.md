# skew-A (agent A4, Round 8 track A): stretch insertion for every CFG, rate-rigid linear derivations, and the exact failing step for unbounded skew

Date: 2026-12-28, 18:12–18:45 and 22:02– UTC (the pause between is not counted). Status per section.
**No result** for the conjecture. Script: `round8/scripts/check_stretch-insert_A.py` (stdlib).

Summary.
- §1 [written proof + computational]: **Lemma S**, the insertion step of Theorem F, for an arbitrary CFG and an arbitrary
  spine stretch. A tempting weaker hypothesis ("a R ab") is **false**; the brute-force check found counterexamples.
- §2 [written proof, awaiting audit]: **Theorem B.** H escapes every linear derivation that spends a long segment in a
  *balanced* strongly connected component (all cycles have the same left:right rate p:q). This covers unbounded skew of
  linear-drift type (rates p ≠ q, one-sided reading), and so every linear grammar whose components are all balanced.
- §3 [exact failing step]: unbalanced components (content-adaptive skew). The kernel step fails there, and I give the
  reason.
- §4 [assessment]: the branching case. What Lemma S reduces it to, and battery constraints that any proof must meet.

## 1. Lemma S (stretch insertion, any CFG)

*Notation.* G is any CFG with nonterminal set V, g = |V|. For words f, f′ put C(f, f′) = {(X, Y) : X ⇒* f Y f′}, a
Boolean g×g matrix (with C(ε, ε) ⊇ identity). Then C(f, f′)·C(u, u′) ⊆ C(fu, u′f′), because derivation pieces compose.

**Lemma S.** Let z = P f M f′ P′ ∈ L(G), with a derivation in which S ⇒* P X P′, X ⇒* f Y f′ and Y ⇒* M. Put n = |z|,
i = |P| + 1, i′ = |Pf|, j′ = |PfM| + 1, j = |PfMf′|, and
  g = z[i′+1..n] z[1..i−1],  h = z[j+1..n] z[1..j′−1]
(so gf and f′h are rotations of z). Let a ⊆ C(f, f′) and b ⊆ C(g, h) be any Boolean matrices with (X, Y) ∈ a. Let N ≥ 1 be
a multiple of the period of ab and at least its index, so that e = (ab)^N is idempotent. If (X, Y) ∈ e·a, in particular if
e·a = a, then z^{2N+1} ∈ L(G).
*Proof.* a(ba)^N = (ab)^N a = e a ∋ (X, Y), and a(ba)^N ⊆ C(f(gf)^N, (f′h)^N f′). Hence
S ⇒* P · f(gf)^N · Y · (f′h)^N f′ · P′ ⇒* P f (gf)^N M f′ (hf′)^N P′ (the word in the middle of the right side is read
inner-first: Y ⇒* gY′h, Y′ ⇒* fY″f′, and so on). Since gf = z[i′+1..n] z[1..i′], we get z[1..i′](gf)^N = z^N z[1..i′].
Since f′h = z[j′..n] z[1..j′−1], we get f′(hf′)^N z[j+1..n] = (f′h)^N z[j′..n] = z[j′..n] z^N. The derived word is
z^N z[1..i′] M z[j′..n] z^N = z^{2N+1}. ∎

*One-sided variant.* If f′ = ε, take h = ε as well and b ⊆ C(g, ε). The same computation gives z^{N+1}.

*When does e·a = a hold?*
- (Lemma K, audited) If a lies in the minimal ideal K(M′) of some finite monoid M′ ∋ b, then e·a = a.
- In general, e·a = a iff a R e in the monoid of Boolean matrices. (⇐: a = e y gives e a = a. ⇒: a = e a ≤_R e, and
  e = a·(b(ab)^{N−1}) ≤_R a.)
- **Warning: "a R ab" is not sufficient.** It gives only a = a(bx)^n, which says nothing about (ab)^n. The check found
  such cases where z^{2N+1} ∉ L(G). One is G with S → 1S | 32 | 33, 1 → 12, 2 → 31 | 22, 3 → 10 | 11 | 13 | 00,
  S → a | b (nonterminals 0 = S, 1, 2, 3), z = ababbba, f = a, M = b, f′ = ε. There a = {(3,0)}, ab = {(3,1)} R a, but
  (ab)² = 0, and z³ ∉ L(G). So any extension of Theorem F must really place a in a kernel (or prove a R (ab)^ω), not
  just show that a single block b does not drop a.

*Check.* `python3 round8/scripts/check_stretch-insert_A.py 2000 7`: random CNF grammars (2–4 nonterminals), random
z ∈ L(G) of length 3–7, all stretches. Result: 31,790 stretches with a R (ab)^ω, z^{2N+1} verified in L(G) by CYK in
all of them (0 violations). There were 8 stretches with a R ab but not a R (ab)^ω where z^{2N+1} is rejected (the warning
above). Runtime 46 s.

*Battery.* Lemma S only builds derivations, so it is valid for every CFG. Its output is the odd power z^{2N+1}, and the
one-sided variant gives z^{N+1}. Against NonSq: odd powers of non-squares are non-squares (no contradiction). Against
NonPow_p: if p divides the period of ab, then 2N+1 ≡ 1 (mod p). Otherwise N can be chosen in its residue class so that
p ∤ 2N+1. Either way the output is not a p-th power (no contradiction). Against L₁ = {w : |w|_a = |w|_b + 1} (CF,
⊆ Q, containing many random words): every stretch of every derivation has (X, Y) ∉ e·a, since otherwise
|z^{2N+1}|_a − |z^{2N+1}|_b = 2N+1 ≠ 1. So **randomness alone can never force the hypothesis of Lemma S for branching
grammars**. A proof for CFGs must use H's count saturation (Lemma H2: all short counts ≡ 0 mod Q) or something finer
(§4).

## 2. Theorem B: balanced components (rate-rigid unbounded skew)

*Normal form.* G is linear with rules X → xY (an L-step), X → Yx (an R-step), and X → x | ε. Every linear grammar has
such a form with the same language. A derivation of z is a step sequence X₀ = S, X₁, …, X_T (T ≥ n − 1) followed by a
terminal rule. The **step graph** Γ has vertex set V and an edge X → Y labelled L or R for each step rule. Let C be a
strongly connected component of Γ. C is **balanced with rate (p, q)** (gcd(p, q) = 1, (p, q) ≠ (0, 0)) if every cycle in
C has (#L, #R) ∈ ℕ·(p, q). Then for every path π inside C, |q·#L(π) − p·#R(π)| ≤ Λ := (g − 1)·max(p, q), because a path
is a simple path plus a multiset of cycles.

The rates p ≠ q are unbounded skew: the left head runs ahead linearly. The case (1, 0) is one-sided regular reading.
The case (1, 1) is F′'s bounded-skew case.

**Theorem B.** Let G₁, …, G_s be linear grammars with Cyc(L(G_i)) ⊆ Q. Fix L, D. There is C₀ = C₀(G₁, …, G_s, L, D)
such that, as m → ∞, a fraction → 1 of H words w have the following property. No derivation in any G_i of any rotation
of w contains C₀·log n consecutive steps inside one balanced component.
In particular: if every component of G_i in which a derivation can spend ≥ (n − 1)/g steps is balanced (for example,
if all components are balanced), then a fraction → 1 of H lies outside Cyc(L(G_i)). (The nonterminal sequence of a
derivation meets the components in DAG order, so some component holds ≥ (n − 1)/g consecutive steps.)

*Proof.*
1. **Sliding-window chords.** Fix a balanced C with rate (p, q). Fix a block size P with P·min_{>0}(p, q) > Λ. The
   grid of a stretch that starts at head positions (ℓ₀, r₀) is the sequence of points (ℓ₀ + kPp, r₀ − kPq). Left block k
   is u_k = z[ℓ₀ + (k−1)Pp + 1 .. ℓ₀ + kPp] (cyclically). Right block k is v_k, the Pq letters read by the right head
   between grid points k−1 and k.
   At the step where the derivation has done k·P(p+q) steps of the stretch, its head positions differ from grid point k
   by offsets (e_L, e_R) with |e_L|, |e_R| ≤ Λ < block length. This is the deviation bound applied to the path from the
   stretch start.
   The chord letter at k is c_k = (u_{k−1}u_k u_{k+1}, v_{k−1}v_k v_{k+1}). Its relation R_{c_k} on V × [−Λ, Λ]²
   relates (X, e) to (Y, e′) iff the grammar has a path from X to Y inside C that reads exactly the left letters between
   offset e at grid point k−1 and offset e′ at grid point k, and the corresponding right letters. These letters lie
   inside the window c_k.
   Two properties:
   - (i) The stretch's pair ((X_start, 0), (X_end, e_end)) lies in ∏ R_{c_k}.
   - (ii) Any chain in ∏ R_{c_k} glues to an actual derivation piece. Consecutive pieces read adjacent letters.
   R_{c_k} depends only on the content c_k.
2. **Content chain and kernel.** The H word is h(v) with block length B. The content process along the grid (k ↦ the
   h-block indices and offsets of the six blocks in the window, plus the bits v of the h-blocks they meet) is a finite
   Markov chain Δ_k driven by the bits v.
   Fix a stretch window where the left positions and the right positions are pairwise distinct mod m and avoid the O(k)
   forced positions (the second copies of p, s and the swapped pairs). In such a window the bits are i.i.d. uniform, as
   in Theorem F/F′. In a stretch of ≥ C₀ log n steps, the residue gap between the left and right position sets moves
   by P(p+q) per grid step, so a constant fraction of the stretch lies in such windows. (If p or q is 0 there is only
   one head, and the condition is just length < m.)
   For each closed class of Δ and base state Δ*, let M_{Δ*} be the monoid of products ∏R_{c_k} over closed labelled
   paths of Δ at Δ*. Fix y₀ = y₀(C, Δ*), a closed path with relation in K(M_{Δ*}). As in F′ (audited), with
   probability ≥ 1 − n^{O(1)}·exp(−c·C₀ log n) = 1 − o(1), the following holds for all O(n²) start pairs (ℓ₀, r₀), all
   balanced components of all G_i, and all stretches of length ≥ C₀ log n: the chain enters a closed class, visits Δ*,
   follows y₀, and returns to Δ*. (Choose C₀ large enough for the exponent to beat n^{O(1)}.)
3. **Pick the stretch.** Inside the long balanced segment, choose two grid points k₀ < k₁ with:
   - the same content state Δ*;
   - the same augmented state (X*, e*);
   - y₀ between them, with closed paths at Δ* on both sides.
   Finitely many states and the pigeonhole principle give these points, after enlarging C₀. Put
   a′ = ∏_{k₀<k≤k₁} R_{c_k} ∈ K(M_{Δ*}) (an ideal). By (i), ((X*, e*), (X*, e*)) ∈ a′. The stretch reads
   f = Pp·K₀ letters on the left and f′ = Pq·K₀ letters on the right, with K₀ = k₁ − k₀.
4. **The connecting block.** Let K = n − K₀, g′ = the next PpK letters on the left after the stretch (periodically in z),
   and h′ = the PqK letters on the right before it. So |g′f| = Ppn and |f′h′| = Pqn are multiples of n.
   Let b′ be the product of R_c over the sliding windows of the block content (g′, h′). The windows at the junctions
   (end of a′ / start of b′, and end of b′ / start of the next a′) have exactly the content of the corresponding windows
   of z, because z^k is n-periodic and the positions are congruent mod n. For the same reason the content chain returns
   to Δ* after b′, so b′ ∈ M_{Δ*}.
5. **Conclude.** Lemma K in M_{Δ*} gives a′(b′a′)^N = a′ for N a multiple of the period of a′b′ and at least its
   index. By (ii) and the computation of Lemma S (with N copies of g′f inserted on the left and N copies of f′h′ on the
   right), the rotation z^{1 + P(p+q)N} of w^{1+P(p+q)N} is derived by G_i. This is a proper power, which contradicts
   Cyc(L(G_i)) ⊆ Q. For a one-sided rate (q = 0), h′ = ε and the exponent is 1 + PpN. ∎

*Battery.*
- The output is the power that the grammar itself derives, so no false statement follows.
- NonSq: its linear form (cyclic r b s a with |r| = |s|) has rate (1, 1). The output exponent 1 + 2PN is odd, so the
  power is a non-square: consistent.
- Sound regular sets (rate (1, 0)): the words they accept have relation outside the kernel (not random), so step 2
  fails for them: consistent with Theorem V (RG).
- L₁-type counters are not linear: no conflict.

Relation to F′: F′ is the case (1, 1) (bounded skew). Theorem B adds every constant drift rate, and one-sided reading.

## 3. Unbalanced components: the exact failing step

Let C be unbalanced: it has cycles of two different rates, so the grammar can change the skew at will, depending on the
content. Token-synchronous reading (left until b, then right until b) is of this kind; Theorem F covers it only because
there the interleaving is a fixed function of the content.

**Failing step.** Step 1 needs a decomposition of the stretch into chords whose relations depend only on content that is
fixed in advance (independent of the derivation), so that randomness puts their product in a kernel. In an unbalanced
component the grid point reached after a given number of steps is chosen by the derivation. Natural choices:
- Taking M = all relations T(ω) of interleaved words: the derivation's own word ω avoids the kernel whenever M has a zero
  (typical). It avoids kernel words by switching sides in time, like an oriented path through a random 2-D environment,
  where cell (α, β) depends on (left content at α, right content at β).
- Taking M = closed-path relations of C at a base point (these all contain (X*, X*), so there is no zero): b ∈ M needs a
  closed path in C that reads the specific content (g′, h′). That content includes the material z_R read *forwards*,
  which the given derivation only ever read backwards. Its existence is exactly what has to be proved.
- The weak hypothesis a R ab is not enough (§1, counterexample).

So A10-2 on H reduces to the following.

**Lemma U (open).** Let C be an unbalanced component of a linear G with Cyc(L(G)) ⊆ Q. Then for almost every H word,
no derivation of a rotation spends ≥ (n−1)/g steps in C.

Equivalently: in a long C-segment some stretch has a R (ab)^ω for a b realisable by the complementary content.

I found no counterexample candidate either. A sound grammar would have to read random content adaptively and still
reject every power, and powers look locally random to any non-isometric pairing.

## 4. The branching case [assessment]

- Lemma S holds for every CFG and every spine stretch, so the only missing piece is the hypothesis (X, Y) ∈ (ab)^ω a for
  one stretch of one derivation of one H word.
- What replaces the chord monoid: along a spine, the one-rule contexts c_i = {(Z, Z′) : Z → A⃗ Z′ B⃗ with the A's, B's
  deriving the side yields} take finitely many values. So the spine is a word over a finite alphabet of relations.
  - But the side yields are cut by the parse, not by fixed positions. So the "content fixed in advance" of step 1 fails
    for the same reason as in §3, only worse: one side subtree can swallow Θ(n) letters.
  - And L₁ (§1) shows that no argument can force the hypothesis from randomness: L₁'s grammars read random words, and
    the hypothesis fails at every stretch. Any proof must use that all short counts of H are ≡ 0 (mod Q).
    Count saturation can only enter through the power: every linear count of w^k is k times that of w, so a grammar
    that tracks counts must accept w^k when the counts allow it, and soundness forbids that.
- A possible handle (not carried out): choose the spine through the fold centre so that both side sequences of side
  yields cover Θ(n) letters. Group side subtrees by (nonterminal, relation of the context, Parikh-type count of the yield
  mod a fixed M). Then show that a spine segment whose side yields are all short (≤ C log n) behaves like a linear
  derivation, so that §2 applies to it. The hard part is spines along which almost all material is in a few huge side
  subtrees (balanced binary parses). There the spine is short (O(log n) chords) and no kernel argument along a single
  spine can work. One would need induction over the tree (a "kernel" for the tree automaton of contexts), which I could
  not formulate.

## 5. Theorem C: run-length flexibility (L, D chosen after G) [written proof, awaiting audit]

A10-2 asks about H = ∪_{L,D} H(L, D), so for a finite set of grammars we may choose L and D *after* the grammars. Then a
linear grammar is blind to the run types, except through rigid couplings.

*Setting.* G is linear in normal form. Γ_a is the step graph restricted to steps that read a. A **box** of a derivation
is a maximal interval of steps containing no b-step; in it the left head reads a^x inside one left run and the right head
reads a^y inside one right run. A **segment** is a maximal sub-interval of a box inside one SCC S of Γ_a. Let Λ_S ⊆ ℤ²
be the lattice and Γ_S ⊆ ℝ²_{≥0} the cone generated by the Parikh vectors (#L, #R) of the cycles of S. Its type is one
of: two-dimensional, a ray (p, q) with p, q > 0, the ray (1, 0), or the ray (0, 1).

**Lemma P (semigroup).** There are D₀ = D₀(G) and, for every D ≡ 0 (mod D₀), K = K(G, D) with the following property.
Let π be a walk X → Y in an SCC S with Parikh vector v.
- (a) If Γ_S is two-dimensional and v is at distance ≥ K from both boundary rays, then for every ε ∈ {−D, 0, D}² there is
  a walk X → Y in S with Parikh vector v + ε.
- (b) If Γ_S has boundary ray (1, 0), v_R ≤ K′ (any fixed K′) and v_L ≥ K(G, D, K′), then v ± (D, 0) is realised. The
  same holds for (0, 1).

*Proof.*
- All X → Y walks in S are congruent mod Λ_S: append a fixed walk Y → X, and the closed walks decompose into cycles.
- Let π_s be a walk X → Y visiting every vertex of S (length ≤ g²). Then Parikh(π_s) + A_S is realised, where A_S is the
  affine semigroup generated by the cycle vectors (insert the cycles at visited vertices).
- (a) Take D₀ divisible by [ℤ² : Λ_S] for every S with two-dimensional cone. Then ε ∈ Λ_S. By the standard conductor
  property of affine semigroups (remembered, not re-read: a finitely generated A ⊆ ℤ² with group Λ contains every point of Λ in w + cone(A) for some w ∈ A), there is w_S ∈ A_S with (w_S + Γ_S) ∩ Λ_S ⊆ A_S. So every point of
  Parikh(π_s) + Λ_S lying in Parikh(π_s) + w_S + Γ_S is realised, and points at distance ≥ K from the boundary of Γ_S lie
  there for K large. v + ε is such a point, because ε ∈ Λ_S and K is taken ≥ (distance needed) + 2D.
- (b) If v_R ≤ K′ and v_L is large, π contains an R-free sub-walk of length > g, hence a left-only cycle. Every
  left-only cycle has length ≤ g. For each fixed y ≤ K′, the set {x : (x, y) realised X → Y} is the length set of a
  regular language, eventually periodic with period dividing lcm(1, …, g)·g. Take D₀ to be a multiple of that.

Brute-force check: `python3 round8/scripts/check_flex-semigroup_A.py 200 11`, random strongly connected L/R graphs on 2–4
vertices, all walks in a 70×70 box: 28,096,937 shift tests, 0 failures. ∎

*Flexible runs.* Call a segment
- **deep** if its cone is two-dimensional and its Parikh vector satisfies (a);
- **left-loose** if (b) applies to it for (1, 0) (this includes the one-sided SCCs);
- **right-loose** if (b) applies for (0, 1).

A left run is **flexible** if some box in which it is read contains a deep or left-loose segment; similarly for right
runs. The two runs that contain the rotation point and the meeting point of the heads are declared rigid. All other runs
are **rigid**.

In every box, a rigid run is read in at most g segments. Each of them is short (Parikh sum < K(G, D)) or lies within
distance K of a two-sided ray (p, q), p, q > 0, of its SCC. (Near (1, 0) means v_R < K, and then (b) applies once v_L
is large.) So in every long segment of a rigid run the other head moves at a fixed positive rate.

**Theorem C.** Let G be linear with Cyc(L(G)) ⊆ Q, D ≡ 0 (mod D₀(G)) and L ≥ L₀(G, D). Let w be any cyclic word whose
N ≥ 2 runs all lie in {L, L + D}. Let z be a rotation of w with a derivation in G, and let R be its set of rigid runs
(cyclic run indices i, values u_i). Then for every proper divisor d of N there are i, j ∈ R with i ≡ j (mod d) and
u_i ≠ u_j.
*Proof.* Suppose d | N, d < N, and the values on R are compatible with period d. Define u′ by:
- u′_i = the common value of the R-runs in the class of i mod d, if there are any;
- u′_i = L otherwise.

Every flexible run i with u_i ≠ u′_i needs a change of ±D. Pick one segment for it as in the definition. If a box's left
and right runs both use the same segment, it is deep and ε ∈ {±D}² covers both. Segments are pairwise disjoint (distinct
SCC segments of a box are disjoint), so replacing each chosen segment by the walk of Lemma P (same endpoints, a-steps
only, Parikh vector shifted by ε) gives a derivation of the rotation of w′ = ∏ a^{u′_i} b. u′ has period d, so w′ is an
(N/d)-th power with N/d ≥ 2. This contradicts Cyc(L(G)) ⊆ Q. ∎

**Corollary C1 (H words).** For an H word w = h(x x′) (with L, D as above), every derivation has both runs of some
defect pair rigid. A defect pair is (i, i + N/2) with u_i ≠ u_{i+N/2}; these sit at the 8 runs of the swap sites.
(Take d = N/2. Off the swap sites u is N/2-periodic.)
This is the obstruction to the square construction (Prop RT): any linear grammar ⊇ H inside NonSq must read a defect pair
rigidly, which NonSq's rate-(1,1) grammar does.

**Corollary C2.** |R| ≥ √(2ω(N)), where ω(N) is the number of distinct prime factors of N. A pair i ≠ j conflicts only
with the period d = N/p, where p is the denominator of (i − j)/N. Since m (hence N = 4m) is ours to choose, |R| is
unbounded along H. It is not linear in n, though, which is why Theorem C alone does not finish.

*Battery.*
- NonSq (cyclic linear form, one balanced rate-(1,1) component): all runs are rigid. The theorem needs Cyc ⊆ Q, which
  fails, and it outputs nothing.
- Sound regular sets: every run is left-loose, so R contains only the two special runs, and Theorem C says such sets
  contain no such w. This is true (Theorem V (RG)).
- Q ∩ (a*b)^N for fixed N (CF; its natural linear grammars compare runs at rate (1,1), all rigid): consistent.
- The output is always a word the grammar derives, so the theorem cannot prove a false non-CF statement.

**What Theorem C leaves (Lemma U′, open).** The remaining derivations of H words read a set R of runs rigidly (two-sided
constant rate within each segment, rates possibly switching at b-events). R contains a defect pair and conflicts with
every proper period. If some rigid region has ≥ C₀ log n tokens at *one* rate, Theorem B's kernel argument applies to it.
(Its chord decomposition is content-fixed. The flexible runs elsewhere do not matter, because Lemma S works on any
stretch.)
What is open: rigid regions whose rate switches between rays at b-events, adaptively, and families of many short rigid
regions. Their union R can be large while each region avoids kernel words.

## 6. Theorem C for arbitrary CFGs, and the skeleton reduction

**Theorem C^cf [written proof, awaiting audit].** Let G be a CFG in Chomsky normal form with Cyc(L(G)) ⊆ Q.
- For each nonterminal Y, the set S_Y = {x : Y ⇒* a^x} is ultimately periodic. Let D₀ be a common multiple of the
  periods, and T a common bound beyond which every S_Y is periodic.
- Let D ≡ 0 (mod D₀), and let w be any cyclic word whose N ≥ 2 runs all lie in {L, L + D}, for any L.
- Fix a derivation tree of a rotation of w. Call a run **flexible** if some node has as yield a factor a^x of that run
  with x ≥ T + D (a *long pure node*), and **rigid** otherwise.

Then for every proper divisor d of N, two rigid runs i ≡ j (mod d) have u_i ≠ u_j.

*Proof.*
- Replace the subtree of a long pure node (root Y, yield a^x) by a derivation Y ⇒* a^{x±D}. It exists because x ± D ≥ T
  and D is a multiple of the period of S_Y.
- Nodes chosen inside different runs have disjoint yields, so neither is an ancestor of the other, and the replacements
  can be made simultaneously.
- Set every flexible run to the d-periodic target of Theorem C. The result is a derivation of a rotation of an
  (N/d)-th power. ∎

There are no special runs here: the run containing the rotation point is handled the same way, since a long pure node
inside either of its parts changes that run.

**Corollaries.** As C1 and C2:
- every derivation of an H word (D ≡ 0 mod D₀) reads both runs of some defect pair rigidly;
- the rigid set has size ≥ √(2ω(N)).

These hold for every CFG and every ambiguity, with L arbitrary. The battery is as in §5: the outputs are powers the
grammar derives. Counting languages such as {|w|_a = c|w|_b + 1} contain no such w once L > c, and for a fixed grammar c
is fixed, so there is no conflict.

**Skeleton reduction [proof sketch; the parts used above are proved].**
- *Mixed nodes and chains.* The nodes whose yield contains a b (the "mixed" nodes) form the Steiner tree of the N b-leaves.
  Every other node is pure. A **chain** is a maximal path of mixed nodes each having exactly one mixed child. The other
  children on a chain are pure, so the chain is a linear derivation piece X ⇒* a^α Y a^β, with a^α inside one run and
  a^β inside one run. There are fewer than 2N branching mixed nodes.
- *Rigid runs are read by chains.* If every run is rigid (pure nodes < T + D), then
  #mixed nodes ≥ |w|_a/(T + D) ≥ NL/(T + D). So the chains have average length ≥ L/(T + D)·Ω(1).
- *Lemma P on chains.* Lemma P applies to chains, read as walks over the finite alphabet (rule, side, pure yield length
  ≤ T + D) with weighted Parikh vectors. A chain segment that is deep or one-sided-loose for a run makes that run flexible,
  with the same proof as Theorem C.
- So, after declaring those runs flexible: **a rigid run is read, up to O(T + D + K) letters per chain segment, by chain
  segments of fixed two-sided rate (p, q).**
- *Rigid regime is content-blind.* In the rigid regime the derivation is a skeleton: a tree with fewer than 2N branch
  nodes, with chains between them, each chain coupling one left run and one right run at a fixed rate with bounded
  deviation.
  - Chain relations are content-blind (only a's), and with D₀ | D they depend only on the endpoint nonterminals, the
    deviation and residues mod D₀.
  - The randomness of H enters *only* through the linear coupling constraints between run lengths.
  - Consequence: all run vectors u′ ∈ u + M_σ ℤ^E (with M_σ the coupling matrix of the skeleton σ, in the range where
    chain lengths stay ≥ threshold) are derived with the same skeleton. "Coupled pumping" can therefore never reach a
    power exactly when coker(M_σ) separates u from all periodic vectors.
  - This is the case for NonSq-type folds, and it is why Prop RT and the iteration lemmas fail. Any proof must change
    the skeleton, as the kernel argument does (it inserts whole periods).

**Consequence for goal (2).** Q not CF would follow from this:

**Lemma R (open).** For every CFG G with Cyc(L(G)) ⊆ Q and D₀ | D, some H word has no derivation whose rigid skeleton
avoids every Lemma-S-type insertion.

In the linear case this is Lemma U′. In the branching case the skeleton can be an arbitrary tree, chosen adaptively. This
is the precise remaining gap. Kernel arguments need a content-fixed chord decomposition, and neither linear adaptive
skew nor branching skeletons provide one.

## 7. Route scouting for the branching step (each checked against CLAUDE_PROMPT §3 and Prop RT)

1. **Spine kernel along the fold-centre spine.** The letters are (rule, side, type of the side yield ⊆ V), a finite
   alphabet. *Fails:* the side yields are cut adaptively, so the letter sequence is not content-fixed. Same gap as §3.
2. **Skeleton-level kernel.** In the rigid regime (§6) chain relations are content-blind. The derivation is then a
   finite-label tree automaton on the b-skeleton plus linear length constraints. Inserting periods at skeleton level
   needs a kernel element of the skeleton's spine monoid. *Open*; this is Lemma R. It is the most promising route,
   because it removes the a-content entirely.
3. **Counting skeletons.** #skeletons ≤ c_G^N, while #H words with N runs is about 2^{N/4}. *Fails:* c_G^N ≫ 2^{N/4}, so no
   pigeonhole.
4. **Coupled pumping to a periodic target** (Theorem C with chain couplings). *Fails, provably, for NonSq-type skeletons:*
   coker(M_σ) carries the fold invariants. Consistent with Prop RT. Any proof must change the skeleton.
5. **Exchange of subtrees between two H words** with equal cut types. *Closed:* the conclusions of interchange-type
   lemmas are satisfied by Q (hfamily-C §4.1), and square outputs are excluded by Prop RT. It would only help with
   adaptive odd outputs, which needs route 2 anyway.
6. **Count saturation through powers.** Every linear count of w^k is k·(count of w). So a grammar that tracks counts
   along a spine accepts w^k as soon as the spine monoid has a kernel element. *Partial:* this is how Theorem F handles
   group components (counters mod M). Unbounded counters (L₁-type) cannot occur on H because short counts are ≡ 0 mod Q.
   But turning this into "the spine relation lies in a kernel" again needs a content-fixed decomposition.

## 8. Wave 4: the rigid regime is self-similar at token level [assessment] and handover

**Coupling components (linear case, L ≫ D chosen after G).**
- In the rigid regime every box with two long segments of *different* rates makes both of its runs flexible. The two
  rate vectors span a lattice containing (±D, 0) and (0, ±D) when D is a multiple of the determinant, and long
  segments allow O(D) cycle removals. So rigid boxes have a single rate.
- Consecutive long boxes share a run. Hence the coupling graph of a maximal sequence of long boxes (a *component*) is a
  tree, with exactly one linear invariant I_C(u) = Σλ_i u_i.
- Components are separated by short boxes, i.e. near-(b,b) points where both heads are within O(K) of a token boundary.
- A periodic target u′ of period d is reachable iff (I_C(u))_C ∈ A_d·(L + Dℤ)^d, where A_d is the c × d matrix of class
  sums of the λ's (positivity is automatic for L ≫ D).
- With few long components the system is generically solvable and a power is derived. Soundness therefore forces many
  short components (or degenerate rows, which are Theorem C-type conflicts).

**Self-similarity.** If all components have ≤ s runs, the near-(b,b) points are synchronisation points. The derivation
becomes a *token-level* linear derivation reading super-chords (left token string, right token string) of length ≤ s,
over the binary token sequence v of H, with the number of tokens per side chosen adaptively. So the open case is the same
problem one level down, over random binary content without long runs, where flexibility is no longer available:

**Lemma U_tok (open; implies Lemma U′ for H).** Let A be a nondeterministic finite two-head automaton reading a cyclic
binary word from both ends, advancing the heads adaptively, with all accepted cyclic words primitive. Then A accepts a
vanishing fraction of the words x x′ of H_bin.
A cleaner variant, probably equivalent in difficulty: no linear language L with Cyc(L) ⊆ Q contains a fraction ≥ ε of
{0,1}^n for infinitely many n.
For synchronous and constant-rate heads, this is Theorems F/F′/B. For adaptive heads, it is the 2-D (percolation-type)
existence problem of §3.

*Literature (located, not read):* the result that Q is not linear (S. Horváth, cited in Dömösi–Horváth–Ito–Katsura,
Publ. Math. Debrecen 2004) is a single-word pumping statement. It does not give the density/sandwich form needed here.

**Handover.**
- What is proved here (awaiting audit): Lemma S (any CFG; weak hypothesis refuted), Theorem B (balanced components),
  Theorems C and C^cf (run-length flexibility).
- Open:
  - linear: Lemma U′ → Lemma U_tok;
  - branching: Lemma R (skeleton-level kernel).
- For any attempt on the adaptive case, note:
  - the weak hypothesis "a R ab" is false (§1);
  - unions over interleavings are content-fixed, but they are not products along adaptive cuts;
  - any proof must use count saturation (L₁ battery, §1) and must output odd/adaptive exponents (Prop RT).

## 9. Wave 5: Lemma 4 sharpening, and whether rigid runs can be bounded (coordinator's question)

Source: the uploaded paper "Primitive Words and the Boolean Closure of One-Counter Languages", pp. 3–4 only, read
(Lemma 4, attributed there to Blanchet-Sadri et al.). Nothing is copied here beyond the statement.

**Corollary C2′ [proof; uses the paper's Lemma 4, whose forest proof D2 checked in audit-blockcert-B.md].** In
Theorems C and C^cf the rigid set satisfies |R| ≥ ω(N) + 1.
*Proof.* Read the cyclic run vector as a word of length N over the alphabet {L, L+D}, with the R-positions prescribed.
If |R| ≤ ω(N), Lemma 4 gives a proper-power completion u′, and flexibility realises it (proof of Theorem C). ∎
This replaces √(2ω(N)). The forest argument is the right one: a pair blocks at most one prime, and the blocking edges
form a forest.

**Can a grammar force unboundedly many rigid runs on every H word? Answer: yes for the trivial reason; the right
quantity is different.**
- A derivation in which every a is coupled (every rate-(1,1) fold, NonSq's grammar, any balanced linear grammar) makes
  *all* N runs rigid. So |R| < ω(N) is false for such derivations, whatever the family. The only grammars of this kind
  already excluded on H are the linear balanced ones (Theorem B) and the token-synchronous ones (Theorem F). For a
  sound branching grammar, "few rigid runs on some H-like word" is not implied by anything proved, and it is
  essentially Lemma R.
- But rigid runs are not fixed positions. They are coupled: a rigid component C (a maximal sequence of long boxes or
  chains) imposes only *one* linear invariant I_C(u′) = I_C(u) (§8), not |C| prescriptions. So the Lemma 4 count should
  be applied to constraints, not to runs.
  - Generalised blocking: prime p is blocked iff the system {I_C} restricted to N/p-periodic vectors is infeasible.
  - A single constraint blocks p iff its class-sum row vanishes mod N/p while I_C(u) ≠ 0.
  - One constraint can block several primes. The check `check_block-support_A.py` finds minimal supports of 4 for
    pairs of primes (N = 12, 30; e.g. f = δ₀ − δ₅ − δ₁₅ + δ₂₀ on ℤ₃₀ vanishes mod 15 and mod 10).
  - This matches the uncertainty-type bound "support ≥ 2^k for k primes" (conjectured here; the 3-prime case N = 60 did
    not finish in 300 s).
  - A rate-(1,1) interval component of size s blocks at most one prime by translation, plus the primes p with N/p | s.
- **Refined target (Lemma R′, open).** For every sound CFG G there are an H-like word with N having many small prime
  factors and a derivation of it whose rigid constraint system blocks fewer than ω(N) primes.
  - Sufficient: Σ_C log₂|C| < ω(N) over the rigid components, with no component of size ≥ N/max p (a huge component is
    a long rigid region, where kernel arguments apply at constant rate). This ignores joint dependencies between rows,
    which need the forest argument extended to linear constraints.
  - Why it is hard: NonSq-type derivations of random H words have Θ(n) short components, each blocking one prime, which
    is ample to block all ω(N) = O(log N) primes. So Lemma R′ must exclude such derivations for *sound* grammars. That
    is the kernel/count-saturation step of §3 and §6 again. The reformulation does not bypass it. It only says that a
    sound grammar must spend at least ω(N) independent "prime-blocking" constraints on each word, and Theorems C/C^cf
    show these are all linear couplings.

Coordination: B2 (blockcert2-B2.md) works on the paper's §7 for PDAs. Its Lemma SH (excursions reading ≤ c bits are
one-counter) is the PDA analogue of my flexibility. Its open "Excursion lemma" and my Lemma R′ both ask that a sound
machine cannot spend unboundedly many independent constraints per word. I did not duplicate its work.

## 10. Next lemma

Lemma U_tok (§8) for track A's linear goal. For the branching goal: a tree analogue of Lemma K, i.e. a statement that in a
derivation tree of a random H word some subtree (X ⇒* f Y f′) has context relation R-equivalent to its ω-iterate with
the complementary context. By the L₁ battery item, any such statement must use count saturation.
