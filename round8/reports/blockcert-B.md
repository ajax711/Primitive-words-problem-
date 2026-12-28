# blockcert-B: the §7 block-certificate question for pushdown automata

Agent B, Round 8 (B wave 9, started 2026-12-28 22:09 UTC). The source is the user's paper *The language of primitive words is not
in the Boolean closure of one-counter languages* (ICALP final version, 17 pp.; read, not copied). I refer to its
Definition 2 (certificate), Theorem 3 (common block alphabet), Lemma 4 (≤ ω(m) prescribed positions admit a proper-power
completion), Lemma 7 (redistribution), Prop. 12 and the §7 question by those names. Labels per section.
Script: `round8/scripts/check_blockcert-EL-B.py`.

## 0. Summary

(Update, wave 10: §5 Lemma FO handles bounded offset sets; §6 Corollary 6.1 gives Q ∉ Bool(OCL ∪ ELIN) by combining Theorem EL with the paper's Theorem 3.)

1. **Theorem EL [written proof + brute-force check, awaiting audit].** For every finite list of *even-linear* languages
   (grammars A → aBb | a | ε, i.e. L = fold⁻¹(regular)), there is a block alphabet B, with |B| ≥ 2^{h}/|M|² and block
   length d = 2h, on which **membership depends only on the block count m**. So every answer has the empty
   certificate. The tool is a *half-block lemma*: all blocks share the first half H. Then a mirror comparison of two
   blocks X = HT, Y = HT′ only sees the words zip(H, T′^R) and zip(T, H^R), so it is enough to colour the second halves T.
   **Corollary:** Q ∉ Bool(ELIN). For every even-linear L ⊇ Q, the §7 question has answer yes, with empty certificates.
2. **This is the PDA analogue of the paper's "common weights" (Lemma 6 / alphabet A).** It handles comparisons between
   *aligned* mirror blocks. **The obstruction is offsets** (§3). Already NonSq = A·B ∪ B·A, a concatenation of two
   even-linear languages, cuts blocks at arbitrary offsets, and EL's B gives no uniformity there. Uniformity for all
   offsets would need |M|^{Θ(d)} colour classes on 2^d blocks, which pigeonhole cannot supply. The paper avoids this
   for one counter because offsets enter only through polynomially many weight records (Lemma 5).
3. **Consistency checks.** Prop. 12 (1)–(2) agree with Theorem EL: an even-linear L ⊇ Q contains X^m for all m. NonSq
   ∉ Bool(ELIN) follows from EL (X^m vs X^{m−1}Y at even m on every B), consistent with NonSq not being even-linear.
   NonSq's own positive answers have certificates of size 2 on every B (§3.1), so NonSq is no obstruction to
   bounded certificates. It only obstructs *constancy*.

## 1. The question and two easy reductions

Let L ⊇ Q. A *witness* at block count m (alphabet B) is a primitive z ∈ B^m with a certificate of size ≤ ω(m) for
φ(z) ∈ L. §7 asks: if L is CF, is there one B with witnesses for arbitrarily large m? For L = Q a witness is impossible
by Lemma 4: the prescribed ≤ ω(m) blocks admit a block-level proper-power completion, whose binary image is a
proper power ∉ Q. So "yes for every CF L ⊇ Q" implies that Q is not CF.

(R1) For L ⊆ Q (any L), Lemma 4 again shows there is never a witness. So sound certificate languages such as
WFC, folds or NonPow ∩ R are useless as test cases. The relevant test languages are CF *supersets* of Q:
NonSq, NonPow_p, and unions of NonPow_p ∩ R. Each has witnesses: block the one prime p with two prescribed blocks
X ≠ Y at distance m/p. Size 2 ≤ ω(m) once ω(m) ≥ 2.

(R2) The Boolean version is the paper's Section 2. If a class X satisfies Theorem 3 (every positive answer on φ(B^m)
has a certificate of size ≤ K, one B for a finite list), then Q ∉ Bool(X). Theorem 3 for CFLs would imply that Q is
not CF. It is therefore at least as hard as the conjecture, and a counterexample to "Theorem 3 for CFLs" would show
that the paper's route cannot be extended verbatim.

## 2. Theorem EL [written proof]

An even-linear grammar pairs letter i with letter n−1−i. Equivalently there is an NFA N over pair letters
Γ = {0,1}² with start set S, final set F, and a centre relation C ⊆ states × {0,1} such that w ∈ L iff N reads
fold(w) = (w₀, w_{n−1})(w₁, w_{n−2})⋯ (⌊n/2⌋ letters) into F (n even), or into a state q with (q, w_{⌊n/2⌋}) ∈ C (n odd).
Let μ : Γ* → M be the transition morphism (M = Boolean matrices; |M| ≤ 2^{q²}). For a list, use the product monoid.

**Half-block lemma.** Let d = 2h, H ∈ {0,1}^h, and X = HT, Y = HT′ with T, T′ ∈ {0,1}^h. The pair word of blocks X
(left) and Y (mirror) is zip(X, Y^R) = zip(H, T′^R) · zip(T, H^R).
*Proof.* Y^R = T′^R H^R, and position t < h of X is H_t, position h + t is T_t. ∎

**Theorem EL.** Colour T ∈ {0,1}^h by (μ(zip(H, T^R)), μ(zip(T, H^R))) ∈ M². Take a largest colour class 𝒯 (|𝒯| ≥ 2^h/|M|²)
and B = {HT : T ∈ 𝒯}. Then for z ∈ B^m, μ(fold(φ(z))) = (ab)^{⌊m/2⌋} a^{[m odd]}, with a = μ(zip(H, T^R)) and
b = μ(zip(T, H^R)) the class values. So membership of φ(z) in every listed language depends only on m.
*Proof.* n = dm is even, so there is no centre letter. For j < ⌊m/2⌋, the pairs of block j with block m−1−j contribute
zip(z_j, z_{m−1−j}^R) = zip(H, T_{m−1−j}^R) zip(T_j, H^R) ↦ ab by the lemma. If m is odd, the middle block meets itself
in its first h positions: zip(H, T_mid^R) ↦ a. The blocks are read outside-in in this order. ∎

**Corollary EL.** Q ∉ Bool(ELIN). Given a list, take B from the theorem with |B| ≥ 2 and X ≠ Y ∈ B. X^m is a proper
power. By the paper's counting (Section 2: at most dm|B|^{⌈m/2⌉} images in φ(B^m) are proper powers), some filling is
primitive, and every filling has the same membership vector as X^m. Even-linear L ⊇ Q: X^m ∈ L for all m ≥ 2, so the
§7 answer is yes (empty certificates). This agrees with Prop. 12(2): u^j ∈ L for all j.

*Check* (`check_blockcert-EL-B.py 300 8 6 2`): 300 random NFAs with 2–6 states over Γ, h = 8, three blocks from the
largest class, all z ∈ B^m for m ≤ 6, membership computed directly from the words. **0 non-constant cases out of
1,800.** Control: two blocks from different classes give non-constant membership in 50 of the 300 automata, so the
colouring is doing the work.

Literature: Horváth proved Q not linear. I have not checked whether Q ∉ Bool(ELIN) is known. It is a small
statement, and its role here is as a model case.

## 3. The obstruction: offsets

### 3.1 NonSq has bounded certificates on every B [written proof]
Let |B| ≥ 2 with block length d, and let z ∈ B^m with φ(z) ∉ Squares. If dm is odd, every filling is positive (I = ∅).
If dm is even, there is a letter position i < dm/2 with φ(z)_i ≠ φ(z)_{i+dm/2}. Fix the (at most two) blocks containing
i and i + dm/2: every filling keeps that mismatch. So the certificate has size ≤ 2. NonSq is therefore *not* an
obstruction to the §7 route. It is only an obstruction to *constancy* (Theorem EL's conclusion), because X^m ∉ NonSq
and X^{m−1}Y ∈ NonSq when m is even. The same argument covers NonPow_p for any fixed p (size ≤ 2) and finite unions
of NonPow_p ∩ R (fix the regular part with the paper's alphabet A). These are all the CF supersets of Q known in the repo.

### 3.2 Where EL stops [written analysis]
NonSq = A·B ∪ B·A with A = {u a u′ : |u| = |u′|}. In a concatenation L₁·L₂ of even-linear languages the cut is at an
arbitrary letter, i.e. at offset s ∈ [0, d) inside a block. In the fold of the prefix, block X = HT is then paired with
the reverse of a window W = Y[s:] Y′[:s] spanning two blocks. For 0 < s < h, W^R = H[:s]^R T_Y^R H[s:]^R, so zip(X, W^R)
contains zip(T[:s], (T_Y^R)[h−s:]), a **second-half against second-half** interaction of length s. The half-block lemma
removes H–T interactions but not T–T′ ones. Uniformity at offset s needs μ(zip(T[:s], T′^R[h−s:])) constant on 𝒯².
- For one offset (e.g. s = h), recursion works: give the T's a common first half H′ and colour again.
- For **all** offsets the colour of a pair (T, T′) is a tuple in M^{Θ(h)}, so the colour count |M|^{Θ(h)} exceeds the
  number 2^h of candidate halves. Pigeonhole fails, and generic group-valued automata make uniformity impossible
  (heuristic: about 7(d−1) independent equalities in S₃ for a pair {X, Y} against 2^{2d} pairs).
- The paper avoids this for one counter because a block acts on the counter independently of its neighbours. Offsets
  enter only through weights, with polynomially many records (Lemma 5), and through the three-traversal placement
  (Lemma 9). For a stack, a block's effect depends on the stack symbols written by *other* blocks. That is exactly the
  T–T′ interaction above, i.e. the failure of Lemma 7 noted in §7 of the paper, seen at the level of the simplest
  2-piece concatenations.

### 3.3 Experiments [computational]
- `check_blockcert-concat-B.py 30 5 5 2 1`: concatenations of two random even-linear languages on EL's B (|B| = 2,
  d = 10). Minimal certificates over positive z reach the maximum m (every block fixed) for some automata at every
  m ≤ 5 (m = 5: 2 of 4 non-trivial automata). EL's alphabet alone does not give bounded certificates for concatenations.
- `check_blockcert-group-B.py 6 9 40 2 only`: L_g·L_g with L_g = {u : Π g(u_i, u_{n−1−i}) = 1 in S₃}, over 40 random
  B (|B| = 2, d = 6). The best B's worst certificate at m = 2..9 is 0, 0, 0, 0, 0, 3, 0, 1 (not monotone), and the
  worst B always needs m. **Inconclusive:** small m cannot separate "bounded on a good B" from "unbounded on every B".
  Note: for aligned prefixes the EL alphabet makes Π constant, so at block counts m ≡ 0 (mod 2·ord) the cut c = 0
  already makes every word positive. Section 2 of the paper may choose m in such a residue class (ω(m) is still
  unbounded), so constancy along a sublattice of m is enough there.

## 4. The class hierarchy, and the exact open lemma

ELIN ⊂ LIN ⊂ finite-index CFL ⊂ CFL (finite index = bounded substitution depth over linear languages; D₁ has infinite
index). Theorem EL settles the first level. Each next level adds one feature:
- **LIN:** asynchronous consumption, so the offset between the two read heads drifts like a counter (as in
  {0^k 1^{2k}}). This is the paper's counter, now with mirror comparisons attached.
- **Finite index:** substitution, so cuts at arbitrary offsets (§3.2).
- **CFL:** unbounded nesting, so stack contents at block boundaries carry unbounded information (paper §7).

**Open lemma (Offset lemma, ELIN case).** For every finite list of even-linear languages there are B (|B| ≥ 2) and K
such that, for every z ∈ B^m and every offset cut, membership of the prefix and the suffix of φ(z) at that cut has a
certificate of size ≤ K. Together with EL and the paper's Section 2 it would give Theorem 3, hence Q ∉ Bool, for
finite unions of concatenations of even-linear languages, the class that contains NonSq. I could neither prove it
nor refute it. §3.3 is the evidence so far, and it is inconclusive.

**Check against Prop. 12 and the NonSq battery.** Theorem EL is consistent with Prop. 12(1) (an ELIN L ⊇ Q contains
proper powers) and 12(2) (u^j ∈ L for all j). The §3.1 certificates for NonSq/NonPow_p are consistent with 12(2):
these languages contain u^j for infinitely many j (odd j, or j coprime to p). Nothing here contradicts the
unconditional example after Prop. 12 (Q ∪ {v² : v ∈ Q}), which is not claimed to be CF.

## 5. Bounded sets of offsets can be made uniform; unbounded ones are the gap (B wave 10)

**Lemma FO (finitely many offsets) [written proof sketch, awaiting audit].** Fix an even-linear automaton (monoid M),
a block length d, a variable length v ≤ d/2, and a finite set S* ⊆ [0, d − 2v] of offsets. Take blocks X = P·V_X
with a common prefix P (|P| = d − v) and variable suffix V_X. Then for s ∈ S*, the pair word of X against the reversed
window W = Y[s:]Y′[:s] has its V_X letters at pair positions [d − v, d) and its V_Y letters at [s, s + v). These ranges
are disjoint because s ≤ d − 2v, and V_{Y′} does not occur (that would need s ≥ d − v + 1). The image therefore
factorises as μ(pre_s) ψ_s(V_Y) μ(mid_s) φ_s(V_X) μ(post_s), with all other letters fixed. Colour V by the tuple
(φ_s(V), ψ_s(V), and the finitely many truncations needed at the fold's centre)_{s ∈ S*} ∈ M^{O(|S*|)}. A colour class
has ≥ 2^v / |M|^{O(|S*|)} members. On it, membership of every prefix or suffix of φ(z) that is cut at an offset in S*
depends only on the cut position (the partial block at the cut lies in P since s ≤ d − 2v). For s = 0 this is
Theorem EL again (with P in place of H).

*Check* (`check_blockcert-FO-B.py 80 22 9 4 2`): 46 random automata with a ≥ 2-element colour class, d = 22, v = 9, S* = {0} ∪ two
random offsets ≤ d − 2v, three blocks, all z ∈ B^j for j ≤ 4: **0 of 690 prefix tests non-constant**. Control (three V's
ignoring colours): 45 non-constant. Diagnostic: suffixes with the cut block fixed were also constant in every test. The
sketch does not claim this; a mirrored colouring would be needed for a proof.

**Consequence.** For a finite union of concatenations of even-linear languages, every positive answer that has
*some* witness cut at an offset in S* has a bounded certificate: fix the cut block(s). Membership through S*-cuts
is length-determined. Positive answers whose every witness cut lies outside S* are the gap. S* can be any bounded set
(e.g. one representative of each residue class modulo the pieces' length periods), but it cannot be all of [0, d).

**Experiment** (`check_blockcert-cyl-B.py`): L = L_odd·L_odd, pieces of odd length with S₃ fold-product 1, cuts at
odd positions only, so aligned cuts are useless and offsets are essential.
- Over 30 random binary B (d = 6), the smallest codimension of a block cylinder inside L grows with m: best over B
  0, 1, 0, 1, 1, 1, 2, 3 for m = 2..9. Inside the complement: 1, 1, 1, 1, 1, 3, 4, 3. Random B has no small cylinders.
- Over 20 EL-structured B (d = 10, h = 5), the best B has a codimension-0 cylinder in L (all words positive) for every
  m ≤ 9. Offset h = 5 is odd, and that B happens to be uniform at offset h, as Lemma FO with S* = {h} predicts.
So the hard-looking random behaviour disappears on a structured B. This is evidence *for* the §7 route at
concatenation depth 1, not against it.

**Exact open lemma (offset reduction).** For a finite list of CFLs, there are B and a bounded offset set S* such
that every positive answer on φ(B^m) that has a witness derivation has one whose constituent boundaries all lie at
block offsets in S*, apart from a bounded number of constituents. With Lemma FO (extended from concatenation depth 1 to
bounded depth) this would give Theorem 3 for finite-index CFLs. For general CFLs, unbounded nesting puts unboundedly
many constituent boundaries into one derivation, which is the stack problem of the paper's §7. I have neither a proof
nor a counterexample. The natural counterexample shape (a language that needs witness cuts at prescribed bad
offsets) is a length-residue condition, which Lemma FO absorbs.

## 6. Combining with the paper: Q ∉ Bool(OCL ∪ ELIN) [written proof, awaiting audit]

**Corollary 6.1.** For every finite list of one-counter languages L₁..L_r and even-linear languages E₁..E_s there are
arbitrarily large n and words x, y ∈ {0,1}^n with x primitive, y a proper power, and identical membership in all r + s
languages. In particular Q ∉ Bool(OCL ∪ ELIN). This strengthens Theorem 1 of the paper, because Pal ∈ ELIN is not in
Bool(OCL) [the last claim is an assessment, not checked].

*Proof.*
1. Apply the paper's strengthened Theorem 3, §5.1 eq. (7), with b = 2. This gives a block alphabet B for the
   one-counter list, with d a large power of 2 (so d = 2h is even), log₂|B| ≥ (1 − η)d, and certificates of size ≤ K
   for every positive answer.
2. Certificates survive passing to a subset B′ ⊆ B. Definition 2 quantifies over fillings from the alphabet, and fewer
   fillings make the condition weaker.
3. By pigeonhole on first halves, some H ∈ {0,1}^h is the first half of ≥ |B|/2^h ≥ 2^{(1/2 − η)d} blocks.
4. Colour their second halves as in Theorem EL, using the product monoid of E₁..E_s. A class B′ has
   |B′| ≥ 2^{(1/2 − η)d}/|M|² ≥ 2 for large d.
5. On B′ the one-counter answers have bounded certificates, and the even-linear answers depend only on m (Theorem EL).
   Run the paper's Section 2 with k = rK. Choose z ∈ B′^m maximising the positive one-counter answers, and fix their
   certificates (≤ k blocks). All fillings then have the same one-counter answers, and they have the same even-linear
   answers because those depend only on m. Lemma 4 gives a proper-power filling once ω(m) > k.
6. The counting in Section 2 (dm|B′|^{⌈m/2⌉} < |B′|^{m−k}) gives a primitive filling. ∎

The same argument works for any class X whose members are *constant* on φ(B′^m) for some B′ inside every large block
alphabet that has a common first half. So the real target is a class where neither constancy nor bounded certificates
are known: concatenations with offsets (§3, §5).

## 7. Rigid versus soft comparisons: why no obstruction CFL turned up (B wave 12)

The test cases split into two kinds.

**(a) Rigid (equality) comparisons, killed by block design.** Mirror factors are the rigid comparisons a CFL can make
at arbitrary offsets. They are palindromes u = u^R and swap-mirrors u = swap(u^R).
*Marker fact [computer-verified finite check].* For B = {1101100010, 0111000010}, no cyclic word of B^m (m ≥ 2) has a
mirror factor of either kind of length ≥ 8.
*Proof.* Mirror factors are hereditary: deleting the first and last letter keeps the property. So a long one
contains one of length 8 or 9. That factor lies inside two consecutive blocks (d = 10), and all four 2-block windows
occur in the words of B^5 that were checked (`check_blockcert-marker-B.py 10 5 1500 1` prints the pair and the
maximum 7, also at m = 7, 9). ∎
So on this B, Pal, Pal·Pal, Cyc(Pal), "has a mirror factor of length ≥ n/2" and their swap versions are empty or
constant from small m on. Ratio-2 mirrors (x_i = y^R_{2i}, the simplest drifting comparison) are bounded by l ≤ 6 on
the same B for m ≤ 7 [computational only; this property is not hereditary, so there is no finite-check proof].

**(b) Soft (group-valued) comparisons become all-positive.** For L_odd·L_odd (S₃ fold products), the fraction of
positive words on random two-block B grows towards 1 with d and m (`check_blockcert-soft-B.py`; mean 0.54 at d = 6,
m = 4; 0.98 at d = 32, m = 8; at d = 32 between 1 and 3 of 12 alphabets are all-positive at every m tested). Heuristic:
there are about dm/2 cuts, and each is good with probability 1/36. The fillings cannot spoil all cuts at once, so
large blocks make soft languages constant. Lemma FO also makes one chosen offset uniform. [assessment, no proof]

**What a genuine obstruction would need.** A CFL whose comparisons are rigid at unboundedly many offsets and
cannot be killed by any block alphabet. In a CFL, rigid comparisons are nested equalities: mirrors with bounded
drift rates, killable by markers in the cases tested. Constituent boundaries fixed by patterns lie at boundedly many
offsets. Boundaries fixed by length arithmetic lie at offsets in (1/D)·d·ℤ for a bounded D (semilinearity). So in
every case I could construct, the offsets that matter form a bounded set, and Lemma FO applies. Turning this into a
proof is the **offset-reduction lemma** of §5. Proving it for general CFLs would, by Section 2 of the paper and
Lemma 4, prove that Q is not CF. So it is as hard as the conjecture, and I have no proof.

**Exact unresolved lemma (stated for D/A/C):** for every CFG G there is a block alphabet B (|B| ≥ 2) and a bounded
set S* of offsets such that every z ∈ φ⁻¹(L(G)) ∩ B^m has a derivation all of whose constituent boundaries, except
boundedly many, lie at offsets in S*. Together with Lemma FO extended to nested constituents, this gives Theorem 3
for CFLs.

## 8. The offset obstruction is self-similar across scales [assessment, with one exact computation]

Try to push Lemma FO to *all* offsets.
1. **Periodic common part.** Take P periodic with a small period π. Then the windows P[s:s+v] take only π values, so
   all offsets in [0, d − 2v] need only |M|^{2π} colours (full φ_s, ψ_s; the fold's centre falls in one block, which
   the certificate can fix instead of colouring truncations). Pigeonhole works once v > 2π log₂|M|. This leaves the
   **bad offsets** (d − 2v, d), where V_X meets V_Y directly: a bounded set of 2v offsets.
2. **Bad offsets carry more colour than the variable part.** At a bad offset the variable parts interact pairwise. The
   colour of a pair (V, V′) over the 2v bad offsets lies in M^{Θ(v)}, i.e. Θ(v log|M|) bits, while V has only v bits.
   Moving V (e.g. to the middle of the block, or to two places) only moves the bad window (to s ≈ 2a − d, a₁ + a₂ − d, …).
3. **One scale up.** At a fixed bad offset, membership of a prefix is a fold condition on the *block* sequence (pairs
   (z_k, z_{j−k−1}) coloured in M). So φ⁻¹(·) restricted to that cut is an even-linear language over B. Theorem EL at
   the next scale (super-blocks of B-blocks with a common first half) makes it uniform. The super-blocks then have
   their own offsets (cuts at block positions inside super-blocks), and the same obstruction reappears. Uniformity
   at every scale would need unbounded depth, i.e. unbounded block length, which is incompatible with Theorem 3.

So a positive proof cannot come from uniformity alone. It needs, at the bad offsets, either the paper's device
(random prescriptions on residues so that every repeated pattern has a successful trial, Lemma 9), or the soft/rigid
dichotomy of §7 (rigid ⇒ killable, soft ⇒ eventually all-positive). Lemma 9 handles additive counter weights. For
non-commutative interactions (group-valued pair colours) I see no analogue, because the effect of a prescribed letter
depends on the unprescribed letters around it. This is where I stop. The open lemma is the offset-reduction lemma of
§5/§7, and its hardest instance is a finite-index CFL with group-valued pair interactions at bad offsets.
