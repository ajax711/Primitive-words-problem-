# blockcert2-B2: the paper's §7 question for pushdown automata — reductions, shallow runs, anatomy of an obstruction

Agent B2, Round 8. Wave 1: 2026-12-28 22:03–22:23 UTC; waves 2–11 (offset-reduction task): 22:28–23:45 UTC.
**No result for the conjecture.** Waves 2–11 are §§8–18; their summary is §17 (plus §18). Main items: §8.1 literal
offset lemma false [audited]; Lemma A, Theorem AP, Cor. 9.2 Q ∉ Bool(OCL ∪ ELIN ∪ CAT_AP) [audited]; Lemma Z′ (§12,
audited after the block-0 repair), 13.1 and Lemma NN (§13) [audited], Lemma W and Prop SN, Cor. SN with bound 5k+2 (§15)
[audited]; (MP-weak) open, with experiments in §§14, 16, 18.
Source: the user's paper *The Language of Primitive Words Is Not in the Boolean Closure of One-Counter Languages* (17 pp.,
read in full; not copied). Its Definition 2, Theorem 3, Lemma 4, Lemma 7, Prop. 12 and §7 are cited by those names. The
paper is an external input: statements that use its Theorem 3 are conditional on it ([uses paper Thm 3]).
Companion: `blockcert-B.md` (Agent B, Theorem EL for even-linear languages, offset obstruction). This report does not
repeat it. It was written in a separate worktree because Agent B was writing `blockcert-B.md` in the worktree assigned
to me.
Scripts: `round8/scripts/check_blockcert2-B2.py` (T1–T3), `round8/scripts/check_shallow-oc-B2.py` (Lemma SH).

Notation. B is a set of ≥ 2 distinct binary blocks of length d, φ concatenates blocks, ω(m) is the number of distinct
prime factors of m. For L ⊇ Q, a *witness* at block count m is a z ∈ B^m with φ(z) primitive and a certificate of size
≤ ω(m) for φ(z) ∈ L. "§7 holds for L" means: some B has witnesses at arbitrarily large m.

## 0. Summary

1. **Lemma R, Lemma T [written proof; T checked].** For L ⊇ Q, being a witness depends only on L ∩ Pow (Pow = proper
   powers). On two blocks X, Y that differ in one bit, binary powers among non-constant fillings are exactly the
   block-level powers. So the two-block form of §7 is the d = 1 question for the CF language h⁻¹(L) ⊇ Q. With
   path patterns (T3) it becomes: is there a prime q | m with h(v)^q ∈ L for every v in a class of 2^{m/q−ω(m)} words?
2. **Prop M [written proof, uses paper Thm 3].** If a Boolean combination L₁ of one-counter languages satisfies
   Q ⊆ L₁ ⊆ L, then §7 holds for L, at all large m with ω(m) ≥ rK.
3. **Lemma SH + Theorem OC [written proof; SH checked].** For a PDA P, a stack symbol U and c ≥ 0, let L^sh(P,U,c) be the
   set of words with an accepting run in which every maximal non-U excursion (a symbol other than U above the prefix
   ⊥U^k) reads ≤ c input bits. Then L^sh(P,U,c) is one-counter. Hence: (a) if every primitive word has a (U,c)-shallow
   accepting run in some PDA for L, §7 holds for L; (b) **if Q = L(P), then for every U, c there are B, K such that no
   primitive φ(z), z ∈ B^m, ω(m) ≥ K, has a (U,c)-shallow accepting run.** Every accepting run of a PDA for Q on such
   words must carry a non-U symbol across more than c input bits.
4. **Prop N [written proof].** If §7 fails for a CF L ⊇ Q given by a CNF grammar with N nonterminals, then u^j ∈ L
   implies j ≤ 2^{N|u|²−1}/|u|. So an obstruction must reject all "high" powers. Together with Prop M, an obstruction
   is a CF L ⊇ Q that contains no Bool(OCL) superset of Q, rejects all high powers, and, in every PDA, needs long
   non-counter excursions on generic primitive inputs. No such L is known (Q itself would be one if Q were CF).
   Proving that none rejects all high powers would prove (P) below, hence that Q is not CF.
5. **Remark P (Pal ∪ NonSq).** For this CF superset of Q, palindromic squares need certificates of size ≥ m/2 on every
   B closed under reversal (T2 confirms the exact value m/2). Agent B's Theorem EL shows that a suitable B avoids this
   (B can contain no palindromic squares), so this barrier is **B-dependent**. It only shows that B must depend on L.

Logical map (all [written proof]): (P) "every CF L ⊇ Q contains infinitely many powers of one word" ⇒ §7 for every CF
L ⊇ Q (witnesses at primes, Prop. 12(2)) ⇒ Q is not CF (Lemma 4 with L = Q). Neither converse is known. Prop N shows that
(P) is equivalent to: every CNF grammar G with L(G) ⊇ Q generates some u^j with j > 2^{N_G|u|²−1}/|u|.

## 1. Lemma R and Lemma T: §7 is a statement about the powers in L

**Lemma R.** Let L ⊇ Q, z ∈ B^m, I ⊆ [m]. Then I is a certificate for φ(z) ∈ L iff every z′ ∈ B^m that agrees with z on I and
has φ(z′) ∈ Pow satisfies φ(z′) ∈ L (and φ(z) ∈ L).
*Proof.* Fillings with φ(z′) primitive are in Q ⊆ L. ∎

**Lemma T.** Let X, Y ∈ {0,1}^d differ in exactly one position s, and let z ∈ {X,Y}^m (m ≥ 2) be non-constant. Then φ(z) is a
binary proper power iff z is a proper power over {X, Y}.
*Proof.* (⇐) is clear. (⇒) Write φ(z) as m rows of width d (position t = id + j is row i, column j). Every column j ≠ s is
constant, and column s reads z (X ↦ X_s, Y ↦ Y_s), which is non-constant. Suppose φ(z) = r^e with e ≥ 2 and g = |r| < dm.
Then φ(z)_t = φ(z)_{(t+g) mod dm} for all t. Write g = ad + b with 0 ≤ b < d. Since d | dm, the map t ↦ t + g sends column
j to column j + b mod d. If b ≠ 0, every position of column s has the letter of a position in the constant column
s + b mod d, so column s is constant, a contradiction. So d | g, rotation by g/d fixes z, 0 < g/d < m, and z is a proper
power. ∎
*Check* T1: d ≤ 4, all X and s, all non-constant fillings m ≤ 8 (48,412 cases): 0 mismatches.

**Consequence (two-block §7 = one-letter §7).** Let h : {x,y}* → {0,1}*, x ↦ X, y ↦ Y. Then L′ = h⁻¹(L) is CF. It contains
every non-constant primitive word over {x,y}, by Lemma T, so L′ ⊇ Q_{x,y} \ {x, y}. A partial word π on [m] over {x,y}
with ≤ ω(m) letters is the pattern of a witness on {X,Y} iff π has a primitive completion and every completion that is
a proper power over {x,y} lies in L′. The constant completions are block powers too. So the two-block case of §7 is
exactly the d = 1 case for CF languages ⊇ Q. Larger B add freedom, since fewer fillings are powers.

**Path patterns (T3).** Let m be squarefree with primes q₁, …, q_k, q (k + 1 = ω(m)). Put P₀ = 0, P_i = P_{i−1} + m/q_i, with
alternating letters. Then π blocks exactly q₁, …, q_k, its k + 1 positions are distinct mod m/q, and q is unblocked.
*Proof.* P_i − P_j = Σ_{l∈S} m/q_l for an interval S of indices. Divided by m/q this is q·Σ_{l∈S} 1/q_l. That is not an
integer, because the denominator of Σ_{l∈S} 1/q_l is Π_{l∈S} q_l, which is coprime to q. So the positions are distinct
mod m/q. The pair (P_{i−1}, P_i) blocks q_i. ∎ (T3 checks m ≤ 30030.)
So witnesses at squarefree m on {X,Y} exist if, for some prime q | m, **L contains h(v)^q for all v ∈ {x,y}^{m/q}
consistent with k + 1 prescribed letters**. Conversely, a witness at m needs, for an unblocked prime q (one exists by
Lemma 4), 2^{m/q − ω(m)} words v with h(v)^q ∈ L.

## 2. Prop M: Boolean one-counter sandwiches

**Prop M [uses paper Thm 3].** Let L₁ = f(L′₁, …, L′_r) with L′_i ∈ OCL_{0,1} and f Boolean, and suppose Q ⊆ L₁ ⊆ L. Let B, K be
the alphabet and bound of Theorem 3 for the list. Then for every sufficiently large m with ω(m) ≥ rK there is a witness
for L at m on B.
*Proof.* Take z ∈ B^m maximising |ans(z)|, where ans(z) = {i : φ(z) ∈ L′_i}. Take the union I of one certificate (size ≤ K)
for each i ∈ ans(z), so |I| ≤ rK ≤ ω(m). Every z′ agreeing with z on I has ans(z′) ⊇ ans(z), hence = ans(z) by maximality.
By the paper's count (§2: fewer than |B|^{m−rK} images in φ(B^m) are proper powers, for large m), some such z* is primitive.
Then f(ans(z*)) = 1, because φ(z*) ∈ Q ⊆ L₁. So every z′ agreeing with z* on I has φ(z′) ∈ L₁ ⊆ L. I is a certificate for
z*, and z* is a witness. ∎
So §7 can only fail for an L with no Bool(OCL) set between Q and L. NonSq, NonPow_p and every finite intersection of
NonPow_p's are one-counter (or Bool(OCL)) supersets of Q, so §7 holds for all of them and for every L containing one.

## 3. Shallow runs are one-counter runs (route (i), positive core)

*PDA model.* One-way nondeterministic PDA over {0,1} with bottom marker ⊥, ε-moves allowed. A move inspects the top
symbol and pushes one symbol, pops one (not ⊥), or keeps the stack. Acceptance is by final state with only ⊥ left (any
CFL has such a PDA). Fix U ∈ Γ. At each time write the stack as ⊥U^k Y, where Y is empty or begins with a symbol ≠ U.
A *maximal excursion* is a maximal time interval with Y ≠ ε. It begins with a move that pushes a symbol ≠ U onto top U or
⊥, and it ends with the move that pops that symbol. During it, ⊥U^k is untouched. A run is **(U,c)-shallow** if every
maximal excursion consumes ≤ c input bits.

**Lemma SH [written proof].** L^sh(P,U,c) = {w : P has a (U,c)-shallow accepting run on w} is a one-counter language.
*Proof.* For an excursion that starts in state q on top τ ∈ {U, ⊥} and reads v, its effect depends only on (q, τ, v). Moves
see only the top, and the material below the pushed symbol is not reached before the excursion ends. Let
E(q, τ, v) ⊆ S be the set of end states (computable; finite data for |v| ≤ c, even with ε-moves, because the
excursion's ε-closure is a CF reachability question with a finite answer). The one-counter machine has the
configuration (state, k), with top ⊥ iff k = 0 (a zero test). It performs every move of P that, on top U or ⊥, pushes U
(+1), pops U (−1) or keeps the stack. It also performs, for |v| ≤ c and q′ ∈ E(q, τ, v), a macro move that reads v
through a private chain of states and goes to q′ with k unchanged. Its runs correspond to (U,c)-shallow runs of P. The
U-level moves are copied, and each maximal excursion is replaced by its macro move, and conversely. Acceptance is state
in F and k = 0. ∎
*Check* (`check_shallow-oc-B2.py`): random real-time PDAs (2–4 states, stack symbols U, X, Y), direct search over PDA
configurations tracking excursion lengths vs. the one-counter simulation with brute-force summaries. Runs 200/9/3/1,
300/10/4/2, 300/9/2/3: 204,600 + 614,100 + 306,900 words, of which 29,853 + 89,509 + 29,342 accepted, **0 mismatches**.

**Theorem OC [uses paper Thm 3].** Let P be a PDA, U ∈ Γ, c ≥ 0, and let B, K be Theorem 3's data for L^sh(P,U,c).
- (a) If some primitive φ(z), z ∈ B^m, with ω(m) ≥ K has a (U,c)-shallow accepting run, then z is a witness for L(P)
  (indeed for every L ⊇ L^sh(P,U,c)). In particular, if every primitive word has such a run, §7 holds for L(P), at
  every large m with ω(m) ≥ K (Prop M with L₁ = L^sh ⊇ Q).
- (b) If L(P) = Q, then L^sh(P,U,c) ∩ φ(B^m) = ∅ whenever ω(m) ≥ K. So every accepting run on every primitive φ(z),
  z ∈ B^m, ω(m) ≥ K, has an excursion above the U-level that reads > c bits. This holds for each U and c, with B, K
  depending on (P, U, c).
*Proof.* (a) Theorem 3 gives a certificate I of size ≤ K ≤ ω(m) for φ(z) ∈ L^sh ⊆ L(P). (b) If φ(z) ∈ L^sh, then (a) gives a
certificate of size ≤ ω(m) for L^sh ⊆ Q, and Lemma 4 produces a proper power in L^sh ⊆ Q, a contradiction. ∎
*Relation to other work.* The stack-cost report (`infinite-ambiguity/round6/reports/stack-cost.md`) proves that a PDA
for Q pushes ≥ εdm non-U symbols on every run over B^m. Theorem OC(b) is different and complementary. Short excursions,
however many, are harmless. What is forced is **one long excursion**, a non-U symbol that survives > c bits. The two
conditions are logically independent: many short excursions vs. one long excursion with few pushes. Variants: the
level set ⊥U^* can be replaced by ⊥(π)^*π′ for a fixed word π and prefix π′ of π (phase in the state). Finite unions
over U are allowed in (a), since OCL is closed under union.

*What route (i) needs next.* Long excursions are exactly the even-linear / Pal-type structure. An excursion that reads
v and returns is a mirror computation, so its effect on v is a fold relation. Agent B's Theorem EL makes *aligned*
mirror comparisons constant on a suitable B. A §7 proof for general PDAs along this route needs both at once:
(i) counter-type redistribution at the U-level, which is Theorem OC; (ii) EL-type uniformity for long excursions at
*arbitrary offsets*, which is Agent B's open Offset lemma; and (iii) a nesting argument for excursions inside
excursions. (iii) is where the stack depth enters. A block boundary inside an excursion of depth ≥ 2 sees two
unaligned mirror comparisons at once.

## 4. Anatomy of an obstruction (route (iii))

**Prop N [written proof].** Let L ⊇ Q be generated by a CNF grammar G with N nonterminals. If some word u has u^j ∈ L for
infinitely many j, then §7 holds for L (Prop. 12(2): witnesses at infinitely many prime counts). If not, then for every u,
max{j : u^j ∈ L} ≤ 2^{N|u|²−1}/|u|.
*Proof.* Let r = |u| and define a unary grammar G_u with nonterminals A_{i,j} (A ∈ V, i, j ∈ ℤ_r). It has rules
A_{i,k} → B_{i,j} C_{j,k} for A → BC and all j, and A_{i,i+1} → a for A → u_i. By induction on derivations,
A_{i,j} ⇒* a^ℓ iff A ⇒* the length-ℓ factor of u^ω at offset i and j ≡ i + ℓ. So S_{0,0} generates a^ℓ iff r | ℓ and
u^{ℓ/r} ∈ L. If this unary language is finite, no useful nonterminal repeats on a root-to-leaf path of a derivation
tree. In CNF without unit or ε rules, such a repeat could be pumped into infinitely many words. So the depth is ≤ Nr² and
the length is ≤ 2^{Nr²−1}. ∎
(The prime-count step is Prop. 12(2) of the paper, re-checked: J(u) ⊇ a₀ + tℕ; Dirichlet gives infinitely many primes
p ≡ r₀ (mod t) with gcd(r₀, t) = 1. Choose c with c·r₀ ≡ a₀ (mod t). Then (u^c)^p ∈ L, and B = {u^c, Y} with Y one bit
from u^c gives the witness (u^c)^{p−1}Y with the single fixed block u^c. Mixed fillings are primitive by Lemma T.)

**Profile of any CF L ⊇ Q for which §7 fails** (combining Props M, N and Theorem OC):
1. L ∩ u* is finite for every u, and in fact u^j ∉ L for j > 2^{N|u|²−1}/|u|. So L must reject all high powers, i.e. words
   whose primitive root has length O(√log n).
2. No Boolean combination of one-counter languages lies between Q and L. In particular, L contains no
   ∩_{p∈P} NonPow_p for a finite P.
3. For every PDA for L and every (U, c), and with B the paper's alphabet for L^sh, all accepting runs on primitive inputs
   over B at large ω(m) contain long non-U excursions.
4. At composite m (Lemma T, path patterns): for every prime q | m and every set of ω(m) prescribed letters, some h(v)^q in
   that class is rejected. The rejected q-th powers must be dense at every scale.

No CF language with property 1 alone is known. The only candidates that come to mind (Q ∪ {primitive squares}; the
complement of {u^j : j ≥ f(|u|)}) require universal checks over all short periods, and nothing indicates they are CF.
On slices one can do it: on (a⁺b)⁺, "not all a-runs equal" is CF and rejects every power of a^k b. **The difficulty is
uniformity across root shapes, the same phenomenon as in Rounds 7–8.** I do not claim that an obstruction cannot exist.

## 5. Remark P: Pal ∪ NonSq (B-dependent barrier) [written proof + check]

L₀ = Pal ∪ NonSq is CF and contains Q. Let B be closed under reversal, m ≡ 0 (mod 4), and φ(z) a palindromic square. If
I ∌ i, i + m/2 for some i < m/2, put Y ≠ z_i in both places. Then φ(z′) is still a square. It is not a palindrome, because
z′_i = Y ≠ z_i = rev(z_{m−1−i}) = rev(z′_{m−1−i}), and m − 1 − i ∉ {i, i + m/2} since m ≡ 0 (mod 4). So φ(z′) ∉ L₀. Hence
|I| ≥ m/2. T2 computes the exact minimum, m/2, for B = {0,1}, {01,10} at m = 4, 8. For B = {001, 011}, which is not
reversal-closed, there are no palindromic squares, and NonSq's 2-block certificates take over. So the barrier says only
that B must be chosen depending on L (as in Agent B's Theorem EL). It does not obstruct §7.

## 6. Battery

- NonSq, NonPow_p: one-counter, so they are covered by Prop M and Theorem OC(a), with witnesses. Nothing here says they
  are not CF.
- Q ∩ (ab*)^n (fixed n, CF, ⊆ Q): Theorem OC(b) applied to a PDA for it asserts only that shallow runs miss φ(B^m) for
  large ω(m). That is true for a trivial reason: on any B, a certificate cannot leave a block free, since changing it
  changes the number of a's. No non-CF conclusion follows. Props M, N concern supersets of Q and do not apply.
- Prop. 12's example Q ∪ {v² : v ∈ Q} (not claimed CF) has J(u) ⊆ {1, 2} for primitive u, consistent with Prop N's profile.

## 7. Open lemma for this track

**Excursion lemma.** For a PDA P with L(P) ⊇ Q, there are B and K such that, for arbitrarily large m with ω(m) ≥ K, some
primitive φ(z), z ∈ B^m, has an accepting run in which every excursion above the U-level that reads more than c bits is an
even-linear-type mirror computation whose alignment, as in Theorem EL, is controlled by ≤ K fixed blocks.
For L(P) = Q this is false, by Lemma 4. So the lemma is exactly as strong as the conjecture. Its smallest open case is
Agent B's Offset lemma, which covers depth-1 long excursions at arbitrary offsets.

## 8. Wave 2 (22:28–22:39 UTC): the offset-reduction lemma (coordinator's new task)

Target: Agent B's offset-reduction lemma (`blockcert-B.md` §5/§7): for every CFG G there are B and a bounded offset set S*
such that every z ∈ φ⁻¹(L(G)) ∩ B^m has a derivation whose constituent boundaries, apart from boundedly many, lie at
offsets in S*.

### 8.1 The literal statement is false; the correct form is "modulo uniform constituents" [written proof]
Let G₀: S → xSy | ε (x, y ∈ {0,1}). L(G₀) = ({0,1}²)^* is regular, and G₀ is unambiguous. The unique derivation of a word
of length n has constituents [i, n − i) for every i ≤ n/2, so its boundaries hit every residue class mod d about
n/(2d) times. For any B and any S* ≠ [0, d), every z ∈ B^m with dm even therefore has unboundedly many boundaries
outside S*, while L(G₀) ∩ φ(B^m) is all of φ(B^m) (empty certificates). So the lemma must exempt constituents whose
behaviour is uniform on the relevant fillings. With that exemption it is the "pattern/full node" form: every positive z
has a derivation tree with an antichain of constituents covering all but K blocks, each of which generates every
filling of its blocks (with the same lengths and boundary blocks). This form is equivalent to bounded certificates
via derivations, i.e. to Theorem 3 for the list. So the offset formulation adds no reduction by itself. Its value is
the diagnosis of *where* uniformity fails: the bad offsets.

### 8.2 Lemma Z: a run alphabet turns every group-valued fold into a mirrored-pair count [proof sketch + check]
Let G be a finite group of exponent dividing e, g : {0,1}² → G, d a multiple of 2e, 0 ≤ a, a + e ≤ d − e, and
B_run = {X₀ = 0^d, X₁ = 0^a 1^e 0^{d−a−e}}. For x ∈ {0,1}^m write w = φ(x) and F(c, x) = Π_{t<c/2} g(w_t, w_{c−1−t}) (the
fold product of the prefix of length c, ignoring an odd centre letter). For a pair k < k′ of blocks with x_k = x_{k′} = 1
let r be the overlap of run k with the mirror image t ↦ c − 1 − t of run k′. Let N_c(x) be the number of such pairs with
0 < r < e. Since d > 2e, all such pairs have the same k + k′ and the same r. Then
  **F(c, x) = R_c^{N_c(x)} · F(c, β)**, where β is the content of the boundedly many blocks at the cut, at block 0 and
  at the fold centre, and R_c depends only on c mod d. Partial overlaps occur only for 2(e − 1) residues of c mod d.
  At every other cut the value is independent of the interior blocks.
*Proof sketch.* Pairs (1,0) and (0,1) come in runs of length e, so they contribute g(1,0)^e = g(0,1)^e = 1. Pairs (0,0)
contribute powers of g(0,0). A run that meets zeros removes e of them, which is invisible because g(0,0)^e = 1. A
partially overlapping run pair contributes the contiguous segment g(1,0)^{e−r} g(1,1)^r g(0,1)^{e−r} and removes
2e − r zero pairs. The gaps between consecutive such segments are ≡ r (mod e). So the product is
W·(h g(0,0)^r)^N·V with h the segment element, which has the stated form.
*Check* (`check_runalphabet-B2.py`): S₃, e = 6, d = 24, a = 3, random g, all x ∈ {0,1}^m and all cuts ≥ 3d. Runs 10/7/1
and 6/9/2: 124,160 + 445,440 (word, cut) pairs, **0 conflicts** in "value determined by (c, β, N mod 6)", and the ratio
F(N+1)F(N)^{−1} is constant in every class (0 violations). (A first version counted only pairs away from the boundary
blocks and produced conflicts. Pairs with one boundary block must be counted in N; the statement above does this.)

**Consequence (exact reduction).** On B_run, membership in any finite union of concatenations E₁·E₂ of group-valued
even-linear languages is an existential combination over cuts of conditions "N_c(x) ≡ ν (mod o)" with bounded boundary
data, where o | e and N_c is the number of mirrored 1–1 pairs of the block bit sequence around a centre fixed by c. So,
on this alphabet, the whole depth-1 group offset problem *is* the canonical family of mirrored-pair counts, which are
even-linear over Z_o with pair function xy. Applying Lemma Z to that family again (runs of X₁'s of length a multiple
of o inside an X₁- or X₀-background) gives the same family at the next scale. This makes B's self-similarity
(`blockcert-B.md` §8) exact: after one design step nothing but mirrored-pair counts remains, and the design step maps
the family to itself.

### 8.3 Structured codes make soft languages rigid [written proof + experiment]
**Prop RC (single-cut rigidity).** Let F_ν = {x ∈ {0,1}^j : N(x) ≡ ν (mod o)}, N(x) = #{k < j − 1 − k : x_k = x_{j−1−k} = 1},
o ≥ 2. Every certificate (over the alphabet {0,1}) for x ∈ F_ν contains k or j − 1 − k for every k < (j − 1)/2. So it has
size ≥ ⌊j/2⌋.
*Proof.* If both are free, fill all other free positions arbitrarily. If the result is in F_ν, set x_{j−1−k} = 1 and
flip x_k. This changes N by ±1 ≢ 0 (mod o), so the filling leaves F_ν. ∎
So the run design (Lemma Z), a natural "comma-free / marker" code, converts soft group comparisons into rigid bilinear
ones, and only the ∃-cut can rescue positivity. **Experiment** (`check_twolevel-B2.py 12 5 8 1 2`): L = E₁·E₂ with random
S₃ pieces (odd lengths, |T_i| = 1), all fillings of two super-blocks for m = 2..5 (192-bit super-blocks). The two-level
run design (super-blocks Y₀ = X₁^8, Y₁ = X₁X₀^6X₁) gives constant membership in **34/48** (automaton, m) cases. Two
random blocks of the same length give **47/48**, almost always all-positive by saturation of the many cuts.
*Reading.* For the coordinator's suggestion: markers and comma-free codes are the right tool against **rigid**
comparisons (mirrors; B's marker fact). They are the wrong tool against **soft** group comparisons, where entropy
in every block at every offset is what produces saturation. Any B for the offset lemma must do both at once:
kill rigid comparisons while keeping enough entropy at every offset that soft cut conditions saturate. Random
blocks inside a large class (as in the paper's Lemma 9) are the natural candidate. No proof of saturation is
available: the cut events for a fixed z are determined by the 2d random bits of B, so a first-moment bound over the
|B|^m fillings fails once m > 2d.

## 9. Wave 3 (22:40–22:50 UTC): the offset problem is purely group-theoretic

### 9.1 Theorem AP: aperiodic folds are boundary-determined at every offset [written proof + check]
*Setting.* An even-linear language E is given by a DFA over pair letters Γ = {0,1}² with transition monoid M_E (plus a
centre test for odd length). w ∈ E iff the fold (w₀, w_{|w|−1})(w₁, w_{|w|−2})⋯ is accepted. Call E *aperiodic* if M_E is
aperiodic (H-trivial). Pal, NonPal, "at most j mirror mismatches", and the pieces A = {xay : |x| = |y|} of NonSq are
aperiodic. "Even number of mismatches" and the S₃ folds of `blockcert-B.md` are not.

**Lemma A (absorption).** Let M be a finite aperiodic monoid with minimal ideal K. For a, c ∈ K and m ∈ M: a m c = a c.
*Proof.* K is completely simple. For x ∈ K and y ∈ M, xy R x and yx L x (Lemma K's proof in `fold-kernel-A.md` §1:
x = xf with f ∈ K idempotent, and products inside K keep the Rees row; dually for columns). So amc R a and amc L c, and
likewise ac R a and ac L c. Hence amc H ac. Aperiodic monoids are H-trivial, so amc = ac. ∎

**Design (good common part).** Fix a finite list of aperiodic even-linear automata and, for each, a pair word y₀ with
μ(y₀) ∈ K (ℓ₀ = max |y₀|). Blocks are X = C·V with a common part C ∈ {0,1}^{d−v} and a variable part V ∈ {0,1}^v. Call C
*good* if, for every σ, every interval of length ℓ₁ = ⌊(d − 2v)/5⌋ of the pair word i ↦ (C_i, C_{σ−i}) (indices in the
range where both are defined and both lie in C) contains a factor y₀ for every listed automaton. A uniformly random C
is good with probability ≥ 1 − d²(1 − 4^{−ℓ₀})^{ℓ₁/(2ℓ₀) − 1} → 1. In each interval, the pairs before the symmetry point
i = σ/2 use distinct positions of C, so disjoint ℓ₀-windows are independent.

**Theorem AP.** Let C be good, v < d/8, and B a set of blocks C·V. For every z ∈ B^m, every factor u of φ(z) with
|u| ≥ 6d and every listed E, whether u ∈ E depends only on the blocks of z meeting the first d letters of u, the last d
letters of u, and the 2d letters around the centre of u (at most 8 blocks).
*Proof.* Let u start at position p. The fold of u is the pair sequence π_t = (u_t, u_{|u|−1−t}). The first d pairs pair
u[0, d) with u[|u| − d, |u|). These two windows of φ(z) each contain v variable letters (V is contiguous, so a window of
length d meets the V-parts in ≤ 2 intervals of total length v). So at least d − 2v of the first d pairs are C-against-C
pairs. They fall into ≤ 5 intervals (each side has ≤ 2 V-intervals), one of length ≥ ℓ₁. Within one interval both
sides stay inside a single C-part, so the C-indices are i and σ − i for a fixed σ. In such an interval the pairs are (C_i, C_{σ−i}) for a σ
determined by p, |u| and the block grid. By goodness it contains y₀, so μ(π_0⋯π_{t₁}) = α·κ₁ with κ₁ ∈ K for some
t₁ < d. In the same way the last d pairs before the centre contain y₀, giving κ₂ ∈ K. By Lemma A,
μ(fold(u)) = α κ₁ (middle) κ₂ γ = α κ₁ κ₂ γ. Here α κ₁ is determined by the first t₁ + 1 pairs, which involve only the
blocks meeting the first and last d letters of u. κ₂ γ is determined by the pairs within distance d of the centre (and the
centre letter). ∎

**Corollary AP (bounded certificates for concatenations).** Let L be a finite union of concatenations E₁⋯E_k, where each
piece is an aperiodic even-linear language or a regular language. Take B = {C·V : V ∈ 𝒱}, with C good and 𝒱 a class of
variable parts on which every listed regular automaton induces the same transformation on whole blocks (|𝒱| ≥ 2^v/R).
Then every positive answer on φ(B^m) has a certificate of ≤ 10k + 2 blocks.
*Proof.* Take a witness factorisation. Fix: the blocks containing cut points (≤ 2 per cut); for each aperiodic piece of
length ≥ 6d, the ≤ 8 blocks of Theorem AP; every block of each piece shorter than 6d (≤ 7 blocks each); and for each
regular piece the two blocks containing its ends. Any filling keeps all cuts. Each long aperiodic piece keeps its
membership by Theorem AP: the windows that determine it are unchanged, *and so are the windows where y₀ was found*, so
the hypothesis of the theorem holds for the filling. Each regular piece reads its fixed partial blocks and a number of
whole blocks with the common transformation. ∎
*Check* (`check_aperiodic-fold-B2.py`): random complete DFAs over Γ with 3–6 states whose transition monoid is aperiodic
(30 per run), d = 16 or 24, v = 3. All z ∈ B^M (M = 7, 8) and all cuts c ≥ 6d, testing "prefix value determined by the
≤ 8 boundary blocks". Runs 30/16/3/3/7/1, 30/16/3/3/8/1, 30/24/3/2/8/5: 1,115,370 + 6,495,390 + 376,320 tests. 16 conflicts
in the d = 16, M = 8 run, **all of them in cases where a window has no kernel word** (C not good at that small d), and
**0 conflicts with kernel words in both windows**, as Lemma A predicts.

### 9.2 Combination: Q ∉ Bool(OCL ∪ ELIN ∪ CAT_AP) [written proof, uses paper (7) and B's Theorem EL]
CAT_AP: finite unions of bounded concatenations of aperiodic even-linear and regular languages (this contains NonSq,
Pal, Pal·Pal, NonPal·Σ*·Pal, …).
**Corollary 9.2.** For finite lists of one-counter languages, even-linear languages and CAT_AP languages there are
arbitrarily long x primitive and y a proper power with identical answers.
*Proof.* Take the paper's alphabet B₀ from (7) with η small (below). Certificates are subset-stable (D2's audit of
blockcert-B Cor. 6.1). Write blocks as (C, V) with |V| = v = ⌈2ηd⌉ + 1. Blocks with a bad common part number at most
2^v · 2^{d−v} · d²(1 − 4^{−ℓ₀})^{ℓ₁/(2ℓ₀)−1} = 2^d · e^{−Ω(d)}. Here the Ω constant depends only on the list. For η below that
constant this is < |B₀|/2, since |B₀| ≥ 2^{(1−η)d}. Pigeonhole over good common parts gives a good C shared by
≥ 2^{(1−η)d}/(2·2^{d−v}) ≥ 2^{ηd} blocks. Inside them, take B as one class of V's for the EL colours (the second half of
each block contains V, and the rest of the block is common, so B's half-block colouring applies with T ↦ V) and for
the regular transformations. This loses a factor bounded in terms of the list, so |B| ≥ 2 for large d. On B the
one-counter answers have certificates ≤ K, the even-linear answers depend only on m, and the CAT_AP answers have
certificates O(k) (Corollary AP). The paper's §2 then applies verbatim. ∎
This strictly extends B's Corollary 6.1 (which has no concatenations). What it does not cover: concatenations whose
pieces have **groups in their kernel** (the S₃ folds, parity of mismatches), linear (skewed) pieces, and unbounded nesting.

### 9.3 General monoids: the offset problem reduces to the kernel group [written proof]
For an arbitrary finite M with minimal ideal K ≅ 𝓜(H; I, Λ; P) (Rees coordinates), the proof of Lemma A gives:
amc = a·ε(λ_a, m, i_c)·c, where ε(λ, m, i) ∈ H is a group element. So for a long factor at any offset, the fold value is
(boundary data) × (one element of H). That element is the product, over the stretches between consecutive kernel
occurrences, of their H-coordinates, i.e. an H-valued fold over a derived alphabet of bounded windows. Hence: **for
bounded concatenations of even-linear languages, the offset-reduction lemma holds whenever all kernel groups are
trivial (Theorem AP), and in general it is equivalent to its restriction to group-valued folds.** By Lemma Z (§8.2) that
case is in turn exactly the mirrored-pair-count family. This pins down B's "hardest instance" precisely: concatenations
of group folds, with the group being the maximal subgroup of the minimal ideal.

### 9.4 Status of the offset lemma after waves 2–3
- Rigid (aperiodic) comparisons at any offsets: **solved** at bounded concatenation depth (Theorem AP).
- Soft (group) comparisons: reduced to mirrored-pair counts mod o (Lemma Z). Structured designs fail (Prop RC,
  experiment). Random designs saturate empirically, but there is no proof.
- Unbounded nesting (general CFG): untouched. Lemma A absorbs the middle of one fold. A derivation with unboundedly many
  nested folds has unboundedly many "ends" (outer and inner windows), one pair per fold, and each would have to be fixed.
  This is the stack problem again, now in the precise form: **bound the number of folds whose ends must be fixed**.

## 10. Wave 4 (22:48–22:51 UTC): group kernels at depth 1, design experiments

**10.1 The canonical family is constant on a background-1 alphabet [written proof].** Let L* = {x : ∃ c, N_pre(c) ≡ α and
N_suf(c) ≡ β (mod o)}, where N_pre(c) (resp. N_suf) is the number of mirrored 1–1 pairs of the prefix x[0,c) (resp. of
the suffix). Take super-blocks Y₀ = 1^D, Y₁ = 1^A 0^f 1^{D−A−f} with o | f and D ≥ 8f. For a cut c in a 1-stretch such
that no zero-run is mirrored partially onto a zero-run, or onto itself, in the prefix or in the suffix (a condition on
c mod D and (n − c) mod D that excludes < 4f residues each): a zero-run mirrored onto ones removes f ≡ 0 pairs, so
N_pre(c) ≡ ⌊c/2⌋ and N_suf(c) ≡ ⌊(n − c)/2⌋ (mod o), whatever the filling. For n in a residue class mod 2o, with
α + β ≡ ⌊n/2⌋ or ⌊n/2⌋ − 1, such a c exists. So L* is constant (all positive) on {Y₀, Y₁}^m for m in a sublattice.
That is enough for the paper's §2.
**10.2 But the chain through Lemma Z does not close.** The reduced condition is U_β(s)·R_s^{N} ∈ T with boundary data
β (cut block, centre block, block 0). The sweep in 10.1 controls N, but the T-reachable classes may need boundary
blocks X₀, which must then be available at the right places in *every* filling. Experiment (`check_twolevel-B2.py`,
variant 1: Y₀ = X₁^D, Y₁ = X₁^A X₀^6 X₁^{D−A−6}; variant 2 adds a common X₀-run): constant in 18/24 (v1, D = 20),
20/24 and 31/36 (v2, D = 20 and 24). Random blocks: 24/24, 24/24, 36/36. In the failures, the all-background filling is
the unique negative word (v1 inspection, `tmp` debug run), so positivity in the other fillings comes from super-bad
offsets. A correct design must make the reachable (β, residue) pairs available at super-good offsets in every
filling. I did not find one, and random blocks (which saturate) have no proof.

## 11. Wave 5 (22:51–22:54 UTC): one alphabet for rigid and soft folds

**Lemma Z′ (periodic background) [proof as Lemma Z; check].** Replace the zero background by a p-periodic word C (random
content of one period). Put X₀ = C|_{[0,d)} and X₁ = X₀ with a p-aligned run 1^{pe} inserted at a (e the group exponent,
d a multiple of 2pe). A run against background contributes (cyclic product over one period)^e = 1. So Lemma Z holds
verbatim, with run length pe and 2(pe − 1) bad residues. *Check* (`check_runalphabet-B2.py 6 7 3 2`, `4 7 4 3`; S₃,
p = 2, 3): 148,224 + 147,968 (word, cut) pairs, 0 conflicts, 0 form violations.
**Consequence.** A random period of length p ≫ ℓ₀4^{ℓ₀} log p is good in the sense of §9.1, so the same two-block alphabet
B_* = {X₀, X₁} makes (i) every aperiodic even-linear piece boundary-determined at every offset (Theorem AP, with
V = the run region) and (ii) every group-valued piece uniform at every offset outside 2(pe − 1) bad residues, where it
is a mirrored-pair count (Lemma Z′). For abelian groups, a large class works instead of a single run: all V with the
same number of ones in each residue class mod p have identical full-window interactions with C. A full-window
interaction is Σ_t f(V_t, C_{σ−t}) = const + Σ_r n_r(V)·Δ(C_{σ−r}). This leaves only the V–V interactions at bad
offsets. In every variant, the residue is the same object: **∃-cut combinations of mirrored-pair counts at a bounded
set of bad offsets**. Making them uniform needs Θ(v) group conditions on v free bits (B's §8 count), and the
background-sweep argument (§10.1) needs boundary data that the fillings control. This is the precise remaining
instance of the offset lemma at concatenation depth 1.

## 12. Wave 6 (22:54–22:56 UTC): full proof of Lemma Z/Z′

**Lemma Z′ (precise).** Let G be a finite group whose exponent divides e, g : {0,1}² → G, p ≥ 1, E = pe, d a multiple of 2E
with d ≥ 4E, and 0 ≤ a with a ≡ 0 (mod p) and a + E ≤ d. Let C be p-periodic (p = 1 and C = 0^∞ is Lemma Z). Let
X₀ = C[0, d) and let X₁ be X₀ with the letters in [a, a + E) replaced by 1. For x ∈ {0,1}^m put w = φ(x) and
F(c, x) = Π_{t=0}^{⌊c/2⌋−1} g(w_t, w_{c−1−t}) (ordered by t). Call a block K *boundary* (for c) if K = 0, or the block containing c − 1, or its run interval
[Kd + a, Kd + a + E) or its mirror image under t ↦ c − 1 − t meets one of the points 0, ⌊c/2⌋, c − 1. (Erratum after D2's
audit, addendum 3: the first version omitted block 0, whose full run interval can overlap the cut block's truncated
interval near t = 0 when a < ρ. Counterexample in `check_audit_lemmaZp_D2.py`. With block 0 added the statement is
repaired; the checks always keyed on block 0.) Then there are
P, Q ∈ G depending only on c and the bits of the boundary blocks, and R ∈ G depending only on c, such that
F(c, x) = P·R^{N}·Q, where N = N_c(x) is the number of pairs K < K′ of non-boundary blocks with x_K = x_{K′} = 1 whose
run intervals I^L_K = [Kd + a, Kd + a + E) and I^R_{K′} = c − 1 − [K′d + a, K′d + a + E) overlap in r positions with
0 < r < E. (r is the same for all such pairs. If no residue c mod d admits 0 < r < E, then N = 0 and F depends only on
c and the boundary bits.)
*Proof.*
1. *Periodicity.* The background pair sequence b_t = (C_t, C_{c−1−t}) is p-periodic in t. So the product β(u, u′) of b_t
   over t ∈ [u, u′) equals 1 whenever u′ − u ≡ 0 (mod E). Indeed it is (a cyclic rotation of one period's product)^{e·k},
   and the e-th power of every element is 1.
2. *Intervals.* For an active non-boundary block K (x_K = 1), the t with w_t in its run form I^L_K, and the t with w_{c−1−t}
   in its run form I^R_K. Each is a full interval of length E inside [0, ⌊c/2⌋). The I^L are pairwise disjoint, and so
   are the I^R. I^L_K ∩ I^R_{K′} ≠ ∅ forces |(K + K′)d + 2a + E − c| < E. Since d ≥ 2E, this fixes σ = K + K′, and the overlap
   r = E − |(K+K′)d + 2a + E − c| is the same for all such pairs. A component of the union of the intervals is therefore
   a single interval (isolated) or one pair I^L_K ∪ I^R_{σ−K} of length 2E − r.
3. *Isolated intervals are invisible.* On an isolated I^L_K the pairs are (1, C_{c−1−t}). This sequence is p-periodic of
   length E, so its product is 1 (step 1). The background product over the same interval is also 1. Replacing one by the
   other inside the ordered product changes nothing. The same holds for I^R.
4. *Overlapping components.* All overlapping components start at positions s_K ≡ s* (mod E), because d ≡ 0 (mod E).
   They have the same length 2E − r and the same internal pattern. So they all have the same product h, and the same
   background product B. Write the ordered product as
   F = β(0, s₁) · h · β(e₁, s₂) · h ⋯ h · β(e_N, ⌊c/2⌋), with e_i = s_i + 2E − r.
   By step 1, β(s_i, s_{i+1}) = 1. Hence β(e_i, s_{i+1}) = B^{−1}, and β(e_N, ⌊c/2⌋) = B^{−1}β(s_N, ⌊c/2⌋), where
   β(s_N, ⌊c/2⌋) = β(s*, s* + ((⌊c/2⌋ − s*) mod E)) depends only on c. Also β(0, s₁) = β(0, s*′) with s*′ ≡ s* the
   first admissible start, a function of c. So F = P (hB^{−1})^N Q with P, Q functions of c. The boundary blocks enter
   only through the finitely many truncated intervals at 0, ⌊c/2⌋ and c − 1, which modify P and Q. ∎
Status: this upgrades Lemma Z/Z′ from sketch to [written proof]. It agrees with the checks of §8.2 and §11, which
count pairs involving boundary blocks in N and put boundary bits into the key. That is equivalent, because a pair with a
boundary block whose intervals are full contributes the same factor h.

**What remains for the depth-1 group case, stated exactly.** On B_*, for each bad residue c mod d the prefix condition
is "P_β R^{N_c(x)} Q_β ∈ T", i.e. N_c(x) ∈ A_β (mod ord R), with β ranging over the boundary configurations. A positive
answer whose witnesses are all at bad residues needs (Prop RC, audited) certificates ≥ half the mirrored pairs *for
that cut*. So the depth-1 group offset lemma on B_* is equivalent to:
**(MP)** for every finite family of conditions (N_pre(c) ∈ A, N_suf(c) ∈ A′, β ∈ 𝔅) over cuts c, there are super-blocks
over {X₀, X₁} on which every positive answer has a bounded certificate.
§10.1 proves (MP) when 𝔅 contains the all-background configuration. The failures in §10.2 are exactly the cases where
it does not.

## 13. Wave 7 (22:57–23:10 UTC): no alphabet neutralises a bilinear group fold; free ends are trivial

**13.1 Free-end ∃-cuts are trivial.** For L = E·Σ* or Σ*·E·Σ* or E·Σ*·E′ (E, E′ arbitrary nonempty), take blocks that
begin with a fixed u ∈ E (and end with a fixed u′ ∈ E′), with distinct middles. Then L ⊇ φ(B^m) for all m ≥ 2:
every positive answer has the empty certificate. So the offset problem only concerns *exact* concatenations (every
letter covered by a fold whose ends are tied to the cut or to the word's ends), which is the family of §10.
Experiment (`check_exists-cut-B2.py 40 12 12 1 3`, witnesses required to span ≥ 3 blocks; S₃-valued one-sided folds):
random 2-block alphabets give finite W (constant positive) in 36/40, all-negative in 3/40 (T outside the reachable
coset), mixed in 1/40, and that mixed automaton becomes finite on 30/30 other random alphabets (d = 12, 16, 20; tmp run).
The run alphabet: mixed in 24/40.

**13.2 Lemma NN (no fully neutral alphabet) [written proof; check].** Let G be abelian, g : {0,1}² → G, and
γ = g(1,1) − g(1,0) − g(0,1) + g(0,0). Let B ⊆ {0,1}^d with |B| ≥ 2. For X, Y, Z ∈ B and 0 ≤ s < d put
Γ(X; Y, Z; s) = Σ_{t<d} g(X_t, W_{s+t}), W = (YZ)^R: the contribution of one block X to a fold at an offset where X is
mirrored against the junction of Y and Z. Call B *fully neutral* if Γ depends only on s. If B is fully neutral, then γ = 0.
*Proof.* Write g(a,b) = g₀₀ + aα + bβ + abγ for a, b ∈ {0,1}. Let X₀ ≠ X₁ ∈ B, Δ = X₀ − X₁ ∈ {−1,0,1}^d, and identify
words with polynomials, X(x) = Σ X_t x^t. Changing Z from X₀ to X₁ changes Γ by
β·(a sum of Δ-entries depending only on s) + γ·[x^{d−1−s}](X·Δ). The pairs with W in Z^R are those with
t + j = d − 1 − s, j the index in Z. The second difference in X (X₀ minus X₁) kills the α and β terms, so full
neutrality gives γ·[x^u](Δ²) = 0 for u = d − 1 − s ∈ [0, d − 1]. Changing Y instead gives the same for u = 2d − 1 − s ∈
[d, 2d − 1] (the pairs in Y^R satisfy t + j = 2d − 1 − s). So γ·Δ(x)² = 0 coefficientwise. If q is the largest index with
Δ_q ≠ 0, then [x^{2q}]Δ² = Δ_q² = 1. Hence γ = 0. ∎
For non-abelian G, the same applies to every homomorphic image of ⟨g⟩ in an abelian group: full neutrality forces
χ(γ) = 0 for every such χ. (Perfect groups are not covered.)
*Check* (`check_neutral-B2.py 2 12`, `3 10`): for g = [a = b = 1], no fully neutral pair X₀ ≠ X₁ exists for d ≤ 12
(Z₂) or d ≤ 10 (Z₃), as the lemma says.
**Meaning.** Full neutrality is the strongest form of the offset lemma (every block's contribution at every offset is
independent of all block identities). Lemma NN shows it is impossible whenever the fold has a bilinear (mirrored-pair)
component, e.g. the canonical family. So for every B there are offsets at which the fold of B^m is a genuine B-level
group fold (self-similarity, as in §8). Combined with Prop RC (audited), a positive answer witnessed *only* at such
offsets needs certificates ≥ ⌊j/2⌋. Bounded certificates therefore hold exactly when witnesses can always be rerouted to
neutral offsets: that is (MP), and it cannot be obtained from the alphabet alone. It must come from ∃-cut saturation,
as in §10.1. This rules out every "neutral block design" approach to the offset lemma, including comma-free codes and
long markers: those are the alphabet-alone approach.

## 14. Wave 8 (23:03–23:17 UTC): certificate complexity of exact concatenations (experiment)

Experiment for the remaining instance. L = E₁·E₂ with S₃-valued folds (g₁ = (2,4,2,3), T₁ = {2}; g₂ = (5,3,2,3), T₂ = {4},
permutation indices in lexicographic order, pairs 00, 01, 10, 11). The cut is free, but both pieces are tied to the word's
ends. C1(m) = max over positive fillings of the least certificate. Scripts: `check_cert-exact-B2.py` (Python, exact C1,
small m) and `sens_exact_B2.c` (C: positives, maximal sensitivity of positives (a lower bound on C1), exact C1 for
m ≤ 14). They agree at m = 10 (410 positives, C1 = 10).

| B | m | positives | max sensitivity | C1 |
|---|---|---|---|---|
| {101000, 110011} (d = 6) | 10, 12, 14, 16, 18 | 40%–61% | = m (isolated positives) | 10 at m = 10 |
| run design 0^24, 0³1⁶0^15 | 8 … 14 | 86%–98% | 4–5 (also 5 at m = 15, 16) | 4, 5, 7, 6, 8, 8, 9 |
| random d = 16 (three alphabets) | 10 … 14 | 97%–99.9% | ≤ 5 (≤ 5 up to m = 20) | 5, 3–4, 5–6, 3–5, 5–7 |

Reading. (i) Some alphabets are hopeless (isolated positives: C1 = m at even m). (ii) The structured run design (Lemma
Z′) has bounded sensitivity but C1 grows about linearly in this range. That matches §8.3: markers make the remaining
group comparisons rigid. (iii) Random alphabets with d = 16 have C1 growing slowly (5 → 7 from m = 10 to 14); the range
is too small to tell bounded from logarithmic. Bounded sensitivity is only a lower-bound statement. So there is **no
empirical support for (MP) with |B| = 2** in the tested range, and the paper's regime (|B| ≥ 2^{(1−η)d}) is beyond
brute force. Note that §7 itself (as opposed to the Boolean-closure extension) needs only *one* primitive witness with a
certificate of size ≤ ω(m), not C1 bounded. In the Boolean-closure application (Cor. 9.2 style) C1 is the relevant
quantity.

## 15. Wave 9 (23:17–23:24 UTC): weak certificates suffice; most offsets neutral for every monoid

**15.1 Lemma W (the paper's §2 needs only weak certificates) [written proof].** Let L₁, …, L_r ⊆ {0,1}*, B a block
alphabet, and ans(z) = {i : φ(z) ∈ L_i}. Suppose that for some m with ω(m) ≥ rK:
(W_K) some z* ∈ B^m with |ans(z*)| maximal over B^m has, for each i ∈ ans(z*), a certificate for φ(z*) ∈ L_i of size ≤ K.
Then for this m (taken large, as in the paper; D2's correction: "m large", not "d large") there are z, z′ ∈ B^m with
ans(z) = ans(z′), φ(z) primitive and φ(z′) a proper power.
*Proof.* This is the paper's proof of Theorem 1 from Theorem 3 (lines 82–89), which uses certificates only for the
positive answers of one maximising z. Let S be the union of the certificates (|S| ≤ rK). Every filling z′ agreeing with
z* on S has ans(z′) ⊇ ans(z*), hence = ans(z*) by maximality. Lemma 4 gives a proper-power filling, and the paper's
counting of binary images gives a primitive one (or take z* if φ(z*) is primitive). ∎
So Theorem 3's "every positive answer has a bounded certificate" (C1 bounded, §14) is more than needed. What is needed is
(W_K): *one maximal answer pattern realised with bounded certificates*. In particular, Prop RC and Lemma NN, which are
statements about all positives, do not obstruct (W). The sufficient form used below: (W′_K) for every z ∈ B^m there is z′
with ans(z′) ⊇ ans(z) whose answers are all certified by ≤ K blocks.

**15.2 Prop SN (support-class alphabets: most offsets neutral for every finite monoid) [written proof; check].**
Let g_i : {0,1}² → M_i (i ≤ r) be fold maps into finite monoids, 0 < s < d/2, and B ⊆ {X ∈ {0,1}^d : supp X ⊆ [0,s)} with
α_i(X) = Π_{t=0}^{s−1} g_i(X_t, 0) and β_i(X) = Π_{t=s−1}^{0} g_i(0, X_t) constant on B for every i. Pigeonhole gives such B
with |B| ≥ 2^s / Π_i |M_i|². Call a cut c ≥ 4d *neutral* if (c − 1) mod d ∈ [2s − 1, d − 1] (d − 2s + 1 residues). Then for
every z ∈ B^m and every neutral c, F_i(c, φ(z)) = Π_{t<⌊c/2⌋} g_i(w_t, w_{c−1−t}) depends only on c and the blocks meeting
position c − 1 and the window [⌊c/2⌋ − d, ⌊c/2⌋ + d].
*Proof.* Position t is a support position iff t mod d < s. If t and c − 1 − t were both support positions, with
t ≡ a and c − 1 − t ≡ u (mod d), a, u < s, then (c − 1) mod d ≡ a + u ∈ [0, 2s − 2], so c would not be neutral. Hence each
pair is g(w_t, 0) (t a support position), g(0, w_{c−1−t}) (its mirror a support position), or g(0, 0). The type of each t
is determined by c. For a block K whose support [Kd, Kd + s) lies inside [0, ⌊c/2⌋), the t's of that support are
consecutive and carry only that block's letters, so they contribute exactly α(x_K) as one contiguous factor. Likewise,
a block whose mirrored support lies inside [0, ⌊c/2⌋) contributes β(x_K) (letters in descending order). Both are constant
on B. Only runs cut by t = ⌊c/2⌋ (blocks near the centre) or by the end c − 1 (the block containing c − 1) are partial,
and they depend on those blocks. All other factors and their positions are determined by c. ∎
*Check* (`check_support-class-B2.py`; d = 24, s = 6, m = 12, 2–3 random S₃ folds at once, 3000 random fillings): two blocks of
one class: 630,000 + 945,000 (fold, neutral cut) tests, **0 conflicts**. Control with two blocks from different classes:
377,891 and 312,342 conflicts.
**Corollary SN.** For finite unions of bounded concatenations E₁⋯E_k (each piece even-linear over any finite monoid,
or regular; for regular pieces add "same whole-block transformation" to the class), every factorisation whose pieces are
all neutral (for a piece [p, q): (p + q − 1) mod d ∈ [2s − 1, d − 1]) is certified by ≤ 5k + 2 blocks (bound corrected
by D2 to cover short pieces). Lemma NN says
non-neutral offsets cannot be eliminated. Theorem AP eliminates them only in the aperiodic case.

**15.3 What remains, in its weakest form.** By Lemma W and Cor. SN, Q ∉ Bool(F) for a finite family F of fold
concatenations follows from
**(MP-weak)** there is a support-class (or similar) alphabet B such that every answer pattern realisable on B^m is
also realisable with all witnesses neutral.
It is *not* automatic. On SN alphabets neutral fold values involve no g(1,1) factor, so L_odd = E_odd·E_odd (odd numbers
of mirrored 1–1 pairs in both pieces) has no neutral witness, while it does have positives. But the design may depend
on the family. For L_odd, take d odd and blocks whose middle letter is 1, with the rest of the support in [0, d/3). At
aligned cuts every pair of mirrored blocks contributes exactly one mirrored 1–1 pair, so neutral witnesses exist with
the right parity. Whether one design serves every finite family simultaneously (and whether it can sit inside the
paper's OCL alphabet, which needs log|B| ≥ (1 − η)d while SN gives log|B| ≈ s < d/2) is the open question. Note that
EL in `blockcert-B.md` is the half-support case of exactly this construction.

## 16. Wave 10 (23:24–23:33 UTC): (MP-weak) for single exact concatenations (experiment)

Test of (W) for one language L = E₁·E₂ (S₃ folds, free cut, both pieces tied to the ends) on support-class designs.
The designs: d = 48, V in window [0, 8) (two V's of one (α, β) class for both folds), one or two common windows C of
length 4, zeros elsewhere. A cut is neutral if both pieces' residues avoid (R_V + R_V) ∪ (R_V + R_C). A design passes at m if
L ∩ φ(B^m) is empty, or everything, or contains a positive with a witness neutral for both pieces (a bounded
certificate by Cor. SN). Script: `check_mpweak-B2.py` (uses `sens_exact_B2.c` with the NEUTRAL argument), m = 6…9.
- One common window at 20: 39/40 random languages have a passing design among 10 (309/400 designs pass). With 60 designs
  the remaining language (g₁ = (0,5,0,2), T₁ = 1; g₂ = (4,2,1,3), T₂ = 5) passes on 1/60.
- Two common windows at 20 and 32: **40/40** languages pass (318/400 designs). The stuck language passes on 10/60
  (and 8/60 with windows at 17 and 30).
Mechanism of the hard case: g₁(1,0) = g₁(0,0) = id, so T₁ is reachable at neutral cuts only through g₁(1,1)-factors from
C–C overlaps. With n ≡ 0 (mod d), both pieces share the residue (c − 1) mod d, so one C window couples them. A second
window decouples them.
Scope: single languages, |B| = 2, m ≤ 9. Joint answer patterns for several languages (needed for (W) on a family) and
the large-alphabet regime are untested. **This is empirical support for (MP-weak), not a proof.**

## 17. Summary of waves 2–10 (the offset-reduction task)
- Literal offset lemma false (§8.1, audited). Correct target: certificates / (W).
- Rigid (aperiodic) folds: boundary-determined at every offset (Lemma A, Theorem AP, audited), hence
  Q ∉ Bool(OCL ∪ ELIN ∪ CAT_AP) (Cor. 9.2, audited).
- All finite monoids: boundary-determined at a 1 − 2s/d fraction of offsets on support-class alphabets (Prop SN).
  Group folds at the other offsets are mirrored-pair counts (Lemma Z′, full proof §12). No alphabet is neutral at every
  offset when the fold has a bilinear part (Lemma NN). All positives (C1) can need large certificates (Prop RC, audited;
  §14 data).
- The paper's method needs only weak certificates (Lemma W). The remaining step is (MP-weak) (§15.3). §16 gives
  empirical support for single languages. Joint families and compatibility with the paper's large OCL alphabet are
  open.

## 18. Wave 11 (23:33–23:44 UTC): the weak measure W(m) stays small where C1 grows (experiment)

W(m) = min over maximising fillings z of max over i ∈ ans(z) of the least certificate of φ(z) ∈ L_i, computed exactly.
By Lemma W, (W_K) at m is W(m) ≤ K. Script `check_wcert-B2.py` (exact, numpy) on top of `sens_exact_B2.c` (DUMP option;
also fixed: word buffer enlarged to 4096 letters; earlier runs had n ≤ 432 < 512, so they are unaffected).
| language / family | alphabet | m | W(m) | C1(m) |
|---|---|---|---|---|
| §14 language | run design 0^24, 0³1⁶0^15 | 8 … 13 | **2, 2, 2, 2, 2, 2** | 4, 5, 7, 6, 8, 8 |
| §14 language | random d = 16 | 8 … 13 | 2, 2, 3, 2, 3, 3 | 4, 4, 5, 4, 6, 5 |
| §14 language | bad d = 6 {101000, 110011} | 6 … 13 | 5, 3, 6, 5, 7, 5, 8, 7 | 6, 6, 8, 8, 10, 10, 12, 12 |
| 3-language family (shared g₁ = (1,5,0,3), g₂ = (2,5,0,3); targets (3,5), (3,3), (5,3)) | 3 SN designs, d = 48 | 6 … 11 | ≤ 4 (all designs), ≤ 2–3 (designs 1, 2) | up to 7 |
The joint neutral-witness test (`check_mpweak-joint-B2.py`, a sufficient condition) passes for 15/16 random pairs and
14/16 random triples of languages sharing fold maps (d = 48). Unshared families at d = 96 are all constant, which makes
that test uninformative. The family in the table fails the neutral test on 90/90 designs, but its exact W(m) is small:
non-neutral witnesses can also have small certificates.
**Reading.** The growth of C1 seen in §14 does not show up in the quantity the paper's method actually needs: on the
structured run design W(m) = 2 for m = 8…13 while C1 doubles. Bad alphabets stay bad (W grows on the d = 6 alphabet).
This is evidence (|B| = 2, m ≤ 13) that the right target for fold concatenations is (W), and that (W) may hold on
designed alphabets. It proves nothing.

## 19. Wave 12 (23:44–23:46 UTC): neutral residues inside any large alphabet (Prop SN′)

§15.3 asked whether SN-type alphabets can sit inside the paper's OCL alphabet B₀ (log|B₀| ≥ (1 − η)d). They can, for
any bounded set of residues.
**Prop SN′ [written proof; check].** Let g_i : {0,1}² → M_i (i ≤ r) be fold maps into finite monoids, B₀ ⊆ {0,1}^d with
|B₀| ≥ 2^{(1−η)d}, W = [0, v) a window, and S ⊆ ℤ_d a set of residues disjoint from (W + W) mod d. Suppose
2^{v − ηd} > Π_i |M_i|^{2|S|}. Then there is B ⊆ B₀ with |B| ≥ 2 such that, for every z ∈ B^m and every cut c ≥ 4d with
(c − 1) mod d ∈ S, each F_i(c, φ(z)) depends only on c and the blocks within distance d of the positions 0, c − 1 and ⌊c/2⌋.
*Proof.* Pigeonhole on the restriction to the complement of W gives a common part C shared by ≥ 2^{v − ηd} blocks of B₀.
Write X = V ⊕ C (V the letters in W). Fix ρ ∈ S and a cut with (c − 1) mod d = ρ. If t is a W-position (t mod d ∈ W),
its mirror c − 1 − t has residue (ρ − t) mod d ∉ W, since ρ ∉ W + W. So W-positions are never paired with W-positions.
Every pair is therefore C-with-C (letters determined by c), V_K-with-C, or C-with-V_K. The W-positions of block K are
consecutive in t and are paired with C-letters C_{(ρ−t) mod d}. They form one contiguous factor
α_{i,ρ}(V_K) = Π_{t∈W} g_i(V_t, C_{(ρ−t) mod d}). The mirrored W-positions of block K form one contiguous factor
β_{i,ρ}(V_K) = Π_{u∈W, descending} g_i(C_{(ρ−u) mod d}, V_u). Choose B inside the C-fibre as one class of
(α_{i,ρ}, β_{i,ρ})_{i ≤ r, ρ ∈ S}. There are ≤ Π|M_i|^{2|S|} classes, so some class has ≥ 2 elements. Then all factors are
constant on B or determined by c. The order of the factors is determined by c. Only factors cut at t = 0, t = ⌊c/2⌋ or
at c − 1 depend on their blocks. ∎
Certificates are subset-stable, so the paper's Theorem 3 certificates for one-counter languages stay valid on B ⊆ B₀.
*Check* (`check_SNprime-B2.py 32 8 20 3000 14 1` and `… 24 … 2`; d = 32, v = 8, C-fibre of density 1/8): class
alphabets 30,000 + 30,000 (cut, filling) tests, **0 conflicts**. Controls (two classes) 12,209 and 9,601 conflicts.
**Consequence.** Combining Lemma W, Theorem 3 (subset-stable) and Prop SN′: Q ∉ Bool(OCL ∪ F), for a finite family F of
bounded fold concatenations, follows from the joint form of (MP-weak):
**(MP-weak, joint)** for the families OCL-list ∪ F there are residue sets S (bounded) and B as in SN′ such that, at
infinitely many m with ω(m) large, some maximiser of the joint answer set realises each of its F-answers by a
factorisation whose cuts have residues in S (or the answer is constant on B^m).
This is the exact open step left by this report for the offset-reduction route at bounded concatenation depth.
Unbounded nesting (general CFGs) is a separate, further step.

## 20. Wave 13 (23:46–23:50 UTC): (MP-weak) on SN′ alphabets (experiment)

SN′-type designs: random common part C on the whole block outside W = [0, 8), d = 48, a single neutral residue
ρ ∉ W + W (it serves both pieces, since n ≡ 0 mod d), two V's of one (α_ρ, β_ρ) class for both folds.
`check_mpweak-SNp-B2.py 40 10 3 6 9`: **38/40** random S₃ exact concatenations have a design passing the neutral-witness
test for m = 6…9 (352/400 designs pass, every design has a class). For the two failing languages
(g₁ = (2,4,1,3), T₁ = 0, g₂ = (5,4,1,3), T₂ = 2) and (g₁ = (4,5,4,4), T₁ = 5, g₂ = (3,2,0,0), T₂ = 3), the exact weak
measure on SN′ designs (`mk_snprime_blocks-B2.py` + `check_wcert-B2.py`, m = 6…11) is W ≤ 4 (mostly 0, i.e. constant),
while C1 reaches 7. So even with one neutral residue inside a random large-alphabet fibre, (W) held in every case
tested. Evidence only. Joint families with OCL languages are untested.
