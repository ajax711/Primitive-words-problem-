# Positive side on O1: grouping moves, prime-power count moves, and the O1 core (Agent B, wave 8)

Date: 2026-12-28 (UTC; wave 8 from 17:21). Status: Prop. G, Prop. PPC [written proof, awaiting audit]; coverage
[computational]; §4 [assessment]. **No result**: O1 is not covered for all parameters.

Notation: a gap word w = ∏_{i∈ℤ_n} a b^{x_i}; O1 = block images x_i = α if i ∈ A = pℤ ∪ Rℤ, β otherwise (n = pR,
gcd(p,R) = 1, α ≠ β), as in fold-moves-B.md §3 and A2's O1* (o1star-A.md).

## 1. Prop. G (grouping by a fixed prime) [written proof]

Fix a prime q. For w with q | n blocks and a cut at a block start, put λ_i = rel(x_{qi}, x_{qi+1}) ∈ {=, <, >},
i ∈ ℤ_{n/q} (blocks qi+2, …, qi+q−1 are not compared). Suppose
 (1) λ is primitive (for instance: some factor of λ of length ≤ 4 occurs exactly once cyclically), and
 (2) q² | n, or q ∤ #b(w).
Then w is primitive.

*Proof.* Let x have period d | n, d < n. If q | d, the shift by d maps groups to groups, so λ has period d/q < n/q,
contradicting (1). If q ∤ d, then q | n/d, so d | n/q and x has period n/q. If q² | n, then q | n/q and the first
case applies to the period n/q. Otherwise w is a q-th power and q | #b, contradicting (2). ∎

*CF.* G_q = Cyc( σ_q(C) ∩ R_q ), where C ⊆ {=,<,>}* is regular (unique factor), σ_q(=) = {a b^x a b^x}(ab*)^{q−2},
σ_q(<) = {a b^x a b^y : x < y}(ab*)^{q−2}, σ_q(>) likewise (each CF), σ_q is a substitution by CFLs (so σ_q(C) is
CF), and R_q = {#a ≡ 0 mod q²} ∪ {#a ≡ 0 mod q, #b ≢ 0 mod q} is regular. Each block takes part in at most one
comparison, which is why no crossing arises. Any CF C ⊆ (primitive label words) may replace the regular C.

*Checks* (`round8/scripts/check_grouping-B.py`): soundness on all periodic binary words ≤ 22: 0 accepted (q ∈ {2,3,5,7}).
O1, 2 ≤ p < R ≤ 31 coprime, (α,β) ∈ {(4,5), (5,4), (3,9), (2,212), (7,7+30030)}: **932 of 1385 instances covered**.
In every instance where some q ∈ {2,3,5,7} divides n, the label word had a factor of length ≤ 4 occurring
exactly once. The escapes are exactly the cases where condition (2) fails for all small q | n, or no q ≤ 7 divides n.

## 2. Prop. PPC (prime-power counts) [written proof]

If some factor f with |f| ≤ K has cyclic count c_f(w) = q^e (q prime) and w is not a q-th power, w is primitive
(w = z^k forces k | c_f, so k is a power of q). For q ∈ {2, 3} and q^e ≤ 9 this is a finite union of
(regular ∩ NonPow_q), so CF (NonSquare, NonCube: devil.md). It generalises L_aa of fold-moves-B.md §4. It covers
all 8 length-28 escapes of the wave-7 frontier (each has a factor of length ≤ 4 with count exactly 2, and none is a
square). Added to the battery as PPC; soundness: all periodic words ≤ 30, 0 accepted. Frontier for 28–30: registry.

## 3. What a finite grammar of these move types cannot reach: the O1 core

For a finite union of G_q (q in a finite set Q₀), fold moves and count moves, the O1 instances still uncovered are
 O1_core(Q₀) = { n coprime to every q ∈ Q₀ } ∪ { for every q ∈ Q₀ dividing n: q ∥ n and q | (α − β)(p + R − 1) },
since #b ≡ (α − β)|A| + βn ≡ (α − β)(p + R − 1) (mod q). Inside O1_core:
- fold moves fail (Prop. O1);
- count moves fail (all bounded-factor counts are combinations of n and #b once α, β exceed the factor length;
  A2's Theorem U*);
- grouping needs a fixed q dividing n;
- grouping with q ∤ n, or with groups of unbounded equal size, is not available: equal group sizes copy a count;
- the fold's sign sequence π (π_i = sign(x_i − x_{c−i})) inherits every period and is itself a "two-lattice" word
  (for c = p: + on Rℤ∖{0}, − on its mirror image). So the U2-type certificates on π need factors of length about R.

## 4. On idea (c): can one extra comparison be nested in a fold? [assessment]

In a fold every block of a matched chord takes part in one equality arc. Comparing two mismatched chords t₁ < t₂
needs an arc from a block at depth t₁ to a block at depth t₂. That arc crosses every chord strictly between them,
unless those chords carry only finite information (bounded runs: used in CRrun/VCP), or unless their equalities are
replaced by one segment-sum equality. With sums, the chords in between are no longer known to be matched, and the
mismatch count r of Lemma VC is lost. For example, x and x + δ(e_i − e_{c−i} + e_j − e_{c−j}) have the same
segment sums. So "nesting the comparison" costs exactly the information that Lemma VC needs. I have not turned
this into a theorem.

## 5. A sound certificate for O1 that needs a fold plus one counter [written proof of soundness; not CF]

Let q be a prime with q | p (so q | n), and fold O1 on an axis c ∈ pℤ∖{0}. The + ends of the mismatched chords are
Rℤ∖{0} = {kR : 1 ≤ k ≤ p − 1} (fold-moves-B.md §3), and their residues mod q are those of k·R. Let N_s be the number of
+ ends at positions ≡ s (mod q). Since k runs over 1..p−1 and q | p, N_0 = p/q − 1 and N_s = p/q for s ≠ 0
(R is invertible mod q).

**Claim.** For any word and any axis: if N_s − N_{s'} = ±1 for some residues s, s' mod a prime q | n, then w is
primitive. *Proof.* Let x have period d < n, k = n/d. The + set is invariant under +d (Lemma VC). If q | d, each
⟨d⟩-coset lies in one residue class mod q and has k elements, so k | N_s for all s, and k | (N_s − N_{s'}) = ±1.
If q ∤ d, then q | k, and each coset meets every residue class exactly k/q times, so all N_s are equal. ∎

The claim certifies every O1 word with a prime factor q of p (or of R, with an axis c ∈ Rℤ), with no condition on α,
β. But it needs the fold (one stack for the chord equalities) **and** a counter for N_s − N_{s'}. That is the
pattern {u c u^R : |u|_a = |u|_b}, whose intersection with a*b*cb*a* is {a^i b^i c b^i a^i}, which is not CF.
Pairing the + chords of classes s and s' by excess arcs instead crosses the matched chords in between. Also q must
range over the prime factors of n, which are unbounded. So this is the sharpest "one-fold" certificate I found for
O1, and it is two-stack.

## 6. Prop. G′: the residue-sum test replaces condition (2) [written proof]; O1 reduced to n without small primes

**Prop. G′.** Fix a prime q | n and a cut at a block start s. Let λ be as in Prop. G and B_t = Σ_{i ≡ s+t (mod q)} x_i.
If λ is primitive and (q² | n or B_0 ≠ B_1), then w is primitive.
*Proof.* Periods d with q | d are excluded by λ as in Prop. G. If q ∤ d, then x has period n/q. If q² | n, Prop. G
applies. Otherwise n/q is invertible mod q, the shift by n/q permutes the residue classes cyclically and fixes x,
so all B_t are equal, contradicting B_0 ≠ B_1. ∎

*CF.* Abstractly a word is a sequence of groups "A T" (label =), "A p⁺ T" (label >), "A T m⁺" (label <), plus
q − 2 free blocks. Let K be the set of such sequences whose label word lies in the regular C and with #p ≠ #m
(a regular language ∩ a one-counter language, so CF). The substitution A ↦ a, T ↦ {b^y a b^y}, p, m ↦ b,
free ↦ (ab*) gives exactly the words of σ_q(C) with Σ_i (x_{s+qi} − x_{s+qi+1}) = B_0 − B_1 ≠ 0: the excess b^δ sits
outside the internal equality arc of its group, so the global count never crosses a group's arc. CF languages are
closed under substitution, regular intersection and Cyc. Each block is still compared at most once.

**On O1.** Let q | p, q ∥ n. The class of residue 0 mod q (relative to absolute positions) contains R + p/q − 1
elements of A, every other class p/q. So B_t − B_{t+1} = (α − β)·(difference of these counts), which is ≠ 0 for every
α ≠ β whenever the two compared classes are 0 and ±1. Whether λ (which depends only on the order of α, β) has a
unique factor of length ≤ 4 for a suitable cut was checked: `round8/scripts/check_grouping2-B.py`: **all 3,466 O1
order types with 2 ≤ p < R ≤ 80, gcd = 1 and some prime q ≤ 7 dividing n are covered by G′_q, for every α ≠ β**
(the B condition is proved, the λ condition computed). `check_grouping-B.py o1 31`: G′ covers 1,280 of the 1,385
instances with 5 value pairs, and exactly the 105 instances whose n has no prime factor ≤ 7 escape. Soundness:
all periodic words ≤ 22 and 200,000 random periodic gap vectors (up to 450 blocks): 0 accepted.

**The O1 core is now arithmetic only.** For any finite union of fold, count and grouping moves (grouping primes
in a finite set Q₀), the uncovered O1 words are those whose block count n = pR has **no prime factor in Q₀**, for all
α ≠ β. The values α, β no longer matter. The sharpest sound certificate for the core that I have is §5
(fold + residue counter), which is two-stack. Sandwich question, refined: is there a CFL L with
{h_{α,β}(u(p,R)) : p, R primes > Q₀} ⊆ L ⊆ Q for some Q₀?

## 7. Idea (a), count moves: a precise negative answer [written proof]

**Prop. C0.** Let a *count certificate* be L_S = {w : (|w|_a, |w|_b) ∈ S} (or, at block level, {gap words with
(#A-blocks, #B-blocks) ∈ S}, granting that the two block types could be told apart). Then:
(i) L_S is sound iff S ⊆ {gcd = 1}: if gcd(m, k) = g > 1, then (a^{m/g} b^{k/g})^g is a periodic word in L_S,
and likewise (A^{m/g} B^{k/g})^g at block level.
(ii) L_S is CF iff S is semilinear (Parikh; L_S is commutative).
(iii) A semilinear S ⊆ {gcd = 1} is contained in a finite union of points and lines {v₀ + t v}.
*Proof.* A linear set v₀ + Σ t_i v_i with two non-parallel periods v₁, v₂ contains a point with gcd > 1: take a prime
ℓ ∤ det(v₁, v₂); then v₁, v₂ span 𝔽_ℓ², so some t₁, t₂ ≥ 0 give v₀ + t₁v₁ + t₂v₂ ≡ 0 (mod ℓ). If all periods are parallel,
the linear set lies on one line. ∎
(iv) **O1 escapes every sound CF count certificate.** Fix (α, β), α ≠ β. For fixed p, R ↦ (#a, #b) =
(pR, α(p+R−1) + β(p−1)(R−1)) lies on the line ℓ_p with direction (p, α + β(p−1)). The directions for p ≠ p′ are parallel
iff (p − p′)(α − β) = 0, so the lines ℓ_p are pairwise distinct. Given S, a finite union of lines L_1..L_m and points,
choose p (among infinitely many admissible p) with ℓ_p ∉ {L_j}. Each L_j meets ℓ_p in at most one point, so only
finitely many R are covered and infinitely many O1 words with that p escape L_S. Block level:
R ↦ (p + R − 1, (p−1)(R−1)) on the line of direction (1, p − 1), pairwise non-parallel; same conclusion.
Numerically, among 1,108 O1 instances (p < R ≤ 31, 4 value pairs) gcd(#a, #b) > 1 in 932 and gcd(#A, #B) > 1 in 872,
so even the naive "coprime counts" test misses most of them.

*Consequence for idea (a).* Every sound CF count certificate (letter counts, or block-type counts) covers, for all but finitely many p, only
finitely many R: the counts are quadratic in (p, R), which no finite union of lines can follow. Counts can only help in
combination with structure, which is what PPC (counts that are q-powers, plus a non-q-power test) and Prop. G′ (residue
sums) do. Both need a prime q | n.

## 8. Idea (b), adjacency marking and U2 on the derived sequence: obstruction [written proof]

The natural lift of Prop. U2 to gap words is the following. Let E = {i : x_i = x_{i+1}} (cyclic). Then
"|E| = 2 and x not a square" is **sound** (E is invariant under any period d, so k = n/d divides 2), and on O1 it holds
with |E| = c_AA = 2: AA-adjacencies are the two CRT solutions of (i ≡ 0 mod p, i ≡ −1 mod R) and the symmetric
system. So this condition certifies **all** of O1, the core included. It fails to be CF for a precise reason:

**Lemma ADJ.** M = {a b^i a b^j a b^k : i ≠ j, j ≠ k} is not CF, and neither is any language that agrees with
{x ∈ (ab*)^n : x_i ≠ x_{i+1} for all i} (or |E| = c for a fixed c) on (ab*)^{4+c}.
*Proof (Ogden).* Let N be Ogden's constant and z = a b^{N+N!} a b^N a b^{N+N!}, with the N middle b's marked.
Write z = uvwxy with vx containing a marked position and vwx at most N marked positions. If v or x contains an a,
then uv⁰wx⁰y has fewer than 3 a's, which is not in M. Otherwise v, x ⊆ b-blocks and one of them, of length s with
1 ≤ s ≤ N, lies in the middle block. If the other one lies in the left block (or is empty or also in the middle block),
pump with t = N!/s extra copies: the middle block becomes N + N! = k, so j = k. If it lies in the right block, the
middle block reaches N + N! = i in the same way. Either way the pumped word is not in M. ∎
For |E| = c on (ab*)^{4+c}: intersect with the regular set where blocks 4..4+c are b (length 1). Then the c
fixed equalities are the c adjacent equal pairs, and on the rest the condition is "no other equal adjacency".
Cyclically this adds x₃ ≠ x₄ = 1 and x_{4+c} = 1 ≠ x₁. Taking i, j, k ≥ 2 makes those automatic, and pumping
by Ogden's argument as above (all lengths stay ≥ 2) gives the same contradiction. ∎

*Consequence.* Lifting U2 needs every adjacency to be classified (equal or not), and verifying a relation on
**all** adjacent pairs of an unbounded number of blocks is exactly M-type, so not CF. U2 works on the binary word
u(p,R) only because there c_aa is a bounded-factor count (regular). On the gap word it is a count of equal
adjacent unbounded blocks. Prop. G escapes Lemma ADJ by comparing disjoint pairs only (each block once), and that
is why it needs the grouping prime q to divide n. So the four positive mechanisms each fail on the O1 core at an
identified step:
- folds: Prop. O1 (crossing chords);
- counts: Prop. C0 (no semilinear coprime set follows the quadratic counts);
- U2 lift: Lemma ADJ (all-adjacency classification is not CF);
- disjoint-pair grouping: needs a fixed prime q | n (Prop. G, G′).

## 9. Near-squares X b^k X b^{k+1} of block words (the "near-square move") [proofs written; checks below]

Gap vector y = (x with last entry +k, x with last entry +k+1), n = 2n₀. Two new CF moves:

**Prop. G4 (grouping with a CF label language).** In Prop. G the label language C may be any CF set of primitive
words over the finite label alphabet, provided the side condition is regular, i.e. condition (2) "q² | n or
q ∤ #b". CF languages are closed under substitution of CF languages into a CFL and under intersection with
regular sets. The proof of Prop. G uses only "λ primitive". Labels may be rel(x_{qi}, x_{qi+1}) or the clipped
difference max(−K, min(K, x_{qi} − x_{qi+1})), since a bounded remainder after matching is finite information.
Implemented C: a factor of length ≤ 4 occurring once, or a factor count in {2, 4, 8} plus not a square, or a
count in {3, 9} plus not a cube (Prop. PPC on λ).

**Prop. U1 (unique bounded difference).** Some fold axis c and some fixed v ≥ 1 such that exactly one chord
{i, c − i} has |x_i − x_{c−i}| = v. Sound: the class V_v = {i : D_i = v} is a union of period orbits (Lemma VC,
audited) and has exactly one element. CF: each chord is checked locally ("D = ±v" or "D ≠ ±v", each a nested
comparison with a bounded remainder), and one chord is marked.

**Tests** (`check_grouping-B.py`): soundness, all periodic words ≤ 22 and 200,000 random periodic gap vectors:
see the REGISTRY entry for the counts. Coverage on near-squares of O1 block words with p < R ≤ 19,
7 value pairs and k = 0..11 (6,132 words): U1 ∪ G2 ∪ G3 ∪ G4 covers **all but 1,012**, and the escapes are exactly
the instances with **n₀ even, |α − β| = 1 and k ≥ 4**. Mechanism:
- n₀ odd: q = 2 divides n, and #b = 2|X|_b + 2k + 1 is odd, so G4 applies whenever λ passes C. It always did.
- |α − β| ≥ 2 or k ≤ 3: U1 on the axis through the two special blocks (D = −1 on that chord, ±(α − β) elsewhere),
  or on the symmetry axis of X.

**Residual family NS₁** = near-squares of O1 block words with n₀ even, |α − β| = 1, k ≥ 4. Why each move fails:
- grouping: every q | n divides n₀, so the shift by n₀ preserves the groups and λ = μμ′ where μ′ differs from μ only at the
  special pair, which bounded labels cannot see once k ≥ K.
- U1: every bounded difference value occurs on many chords (|α − β| = 1 equals the special difference c′ − c).
- the symmetry-axis fold of X has exactly r = 2 mismatched chords with |D| = k and k + 1, so Cor VC applies. But the two
  chords are the innermost and outermost ones, and comparing their D crosses all the matched unbounded chords
  in between. This is the a^m b^k a^m b^{k+1} pattern of Prop. O1.
The old battery (GB, RGB, CRM, VCP) certifies the small members (p ≤ 3 or R ≤ 7 tested, k ≤ 8). The first escape found
is (p, R, α, β, k) = (4, 5, 4, 5, 8) at length 233. NS₁ is a second fold-resistant family. Like O1 it has two
interleaved lattices plus a near-copy. Any move that handles it must compare two unbounded differences that are
n/2 apart.

## 10. Grouping on the family H (C's live witness candidate) [computational + assessment]

Since O1 now has an audited CF sandwich (WFC(1,1): wfc-C, o1star-even-D, o1star-sandwich-A), the live candidate is H
(near-squares v = x x′ with two context-preserving swaps; hfamily-C.md). Theorem V (audited) excludes CE, NonPow ∩ R,
regular, finite, WFC, bounded folds and dominance, but not grouping/substitution moves. Test
(`round8/scripts/check_H-grouping-B.py`, token gap vector x = 3 + v, generator `hword` of check_H-positive_A.py, K = 6):

| 2m (tokens) | 1200 | 2400 | 4800 | 9600 |
|---|---|---|---|---|
| G2 (unique label factor + residue sums) | 4/4 | 4/4 | 2/4 | 1/4 |
| **G4** (label PPC: count ∈ {2,4,8} and λ not a square, or count 1) | **4/4** | **4/4** | **4/4** | **4/4** |

(Also 30/30 at 2m ∈ {120, …, 600}.) Mechanism: for q ∈ {3, 5}, λ_i = rel(v_{qi}, v_{qi+1}) is an i.i.d.-like word
with letter probabilities (1/2, 1/4, 1/4), and λ = μμ″ is itself a near-square (q | 2m implies q | m for odd q). A rare
factor (e.g. "<<<<", probability 1/256) that occurs once in μ has count 2 in λ, and λ is not a square because a swap
site was sampled. This is PPC one level down. The condition q ∤ #b holds because #b = 2mL + 2D·#₁(x) is even and q odd;
for q = 2 one needs 4 | 2m.

**Assessment (why this does not settle H).** With a fixed finite set of grouping primes and fixed K, the label counts
grow like |λ|·P(f) → ∞, so "count ∈ {2,4,8}" and "count 1" fail with high probability once m ≫ q·4^K. Grouping
only moves H's threshold up, from about 1600 tokens (WFC) to beyond 9600. Grouping by an unbounded q would need all
groups to have the same unbounded size, which is copy-type and not CF. Precisely: grouping maps H to an H-like word
(near-square of i.i.d. content with local defects) of length n/q. So a finite composition of known moves reduces H
to H, and the question stays a single statement: is there a CF set C ⊆ Q containing the near-squares μμ″ of
generic μ with local defects (not necessarily count-preserving after grouping)? This is C's sandwich question for H. Grouping adds the fact that it is
closed under the reduction μ ↦ λ.

## 11. Frontier of the extended battery (check_frontier-B.py with PPC) [computational]

`python3 check_frontier-B.py lyndon 30 28` (from round8/scripts) printed:
```
28 9586395 escape: 0 [] 397s
29 18512790 escape: 0 [] 854s
30 35790267 escape: 0 [] 2328s
```
So the battery U.CF_CERTS + CRrun, ODD, LV2, CRM, VCP, PPC, a finite union of sound CF languages, certifies every primitive
binary word of length ≤ 30. Soundness: `check_frontier-B.py sound 30`: 68,154 periodic words, 0 accepted.
