# Coverage frontier of one uniform certificate grammar (Agent B, wave 5)

Date: 2026-12-28 (UTC). Status: Lemma DA* and Lemma P2 [written proof, awaiting audit]; frontier and O1 statements
[computational]. **No result** in the sense of prompt §1.

## 1. The battery

All certificates are sound and each is a context-free language of rotations (fold grammars with bounded counters;
union and cyclic closure keep it CF). Brute force: `round8/scripts/check_frontier-B.py sound 26`: 17,194 periodic
words of length ≤ 26 (with repetitions), none accepted by any member.

- base (`check_uniform-Fnp-B.py`): D, GB, RD, RGB (builder/builder2), E1, UF4, C_adj, C_r (`uniform-chords-B.md`);
- CRrun: C_r on run vectors (even axes), where one chord of short runs (≤ 2) may sit between the compared chords
  (finite information, no crossing of an unbounded arc);
- ODD: dominance and C_r on run vectors with **odd** axes (a-runs reflected onto b-runs); the excess comparisons
  compare an a-run with a b-run, which is a nested arc;
- LV2: for words whose runs are all ≤ 3: dominance, bounded counting and unique factors (length ≤ 3) on the pair
  word P = (a-run, b-run)_j over the finite alphabet {1,2,3}².

**Lemma DA\* (dominance on any axis) [written proof].** Let x be a cyclic vector over a totally ordered set, c any
axis, H one of the two open half-arcs between the fixed points of i ↦ c − i (or a maximal set of chord ends if there
are none). If x_i ≤ x_{c−i} for all i ∈ H with strict inequality somewhere, x is primitive.
*Proof.* If x has period d < n then f(i) = x_i − x_{c−i} has period d (as in Lemma VC) and f(c − i) = −f(i). Every
residue class mod d meets H or a fixed point: |H| ≥ d except when n = 2d and there are two fixed points, where H has
d − 1 consecutive elements and misses only the class of the fixed point c/2. So f ≤ 0 everywhere. The same with the
opposite half-arc (where f ≥ 0) gives f ≥ 0 everywhere, so f ≡ 0, contradicting strictness. ∎
(This covers builder's Theorem D and RD, and the odd axes used in ODD.)

**Lemma P2 (pair coding) [written proof].** For w with both letters, cut at an a-run start, w = a^{p₁} b^{q₁} … a^{p_k} b^{q_k};
put P = (p₁,q₁)…(p_k,q_k). Then w is primitive iff P is primitive as a cyclic word.
*Proof.* If P = Z^m then w = h(Z)^m. If w = z^m with m ≥ 2, the cut point is an a-run start, and a shift by |z| maps
run starts to run starts of the same letter, so z is a union of whole (a-run, b-run) blocks and P is an m-th power. ∎
With runs bounded by B, h is a finite morphism, so h(C) is CF for every CF certificate C over the pair alphabet.

## 2. Results

`python3 check_frontier-B.py lyndon 29` (exhaustive over Lyndon words):

| length | 17 | 20 | 22 | 24 | 25 | 26 | 27 | 28 | 29 |
|---|---|---|---|---|---|---|---|---|---|
| Lyndon words | 7,710 | 52,377 | 190,557 | 698,870 | 1,342,176 | 2,580,795 | 4,971,008 | see registry | see registry |
| escapes | 0 | 0 | 0 | 0 | 0 | 0 | 6 | | |

Without CRrun/ODD/LV2 (base battery only) the first escapes appear at length 24 (5 Lyndon words, 4 of them balanced
12/12, all with runs ≤ 2; LV2 catches them), 25 (2) and 26 (7). Builder's original four certificates stopped at 17.

Length-27 escapes (6), e.g. aabaabababbbb·aabaabababbbbb, aabaabbbbabab·aabaabbbbbabab: all are near-squares
X b^k X b^{k+1}. At length 27 = 3³, primitive = not a cube, and the battery has no cube test (coPow_3 alone is not
sound at other lengths). This is a new, small obstruction family (near-squares of prime-power length), not
studied further.

So **one explicit uniform grammar (a finite union of fold grammars) certifies every primitive binary word of
length ≤ 26** and all but 6 Lyndon words of length 27. This is evidence about short words only: the same battery provably-by-construction fails on O1.

## 3. The O1 family defeats the whole battery [computational]

Words: u(p,R) = 1_{pℤ∪Rℤ} on ℤ_{pR} (letters), and its block images (a ↦ a b^α, b ↦ a b^β).

| p | block images (α,β) ∈ {(4,5),(5,4),(4,7),(9,6)}, R ∈ (p, p+12), gcd = 1 | binary u |
|---|---|---|
| 5 | 36/36 escape | 0/9 escape |
| 7 | 40/40 escape | 0/10 escape |
| 11 | 40/40 escape | 10/10 escape |
| 13 | 44/44 escape | 11/11 escape |

Shortest known escape: u(11,12), length 132. The mechanism (uniform-chords-B.md §3): block images are two-valued
(every |D| equal, minimum mismatch count p − 1, only gcd counting is left); for binary u with p ≥ 11 the best axis has
p − 1 mismatched chords with pairwise different |D| (certifying a class of size 1 needs one excess compared twice);
runs are unbounded for the block images, so LV2 does not apply.

Literature note (search snippet only, the papers were not read): a word is conjugate to its reversal iff it is a
product of two palindromes, and the two palindromes are unique iff the word is primitive (stated in the
Gilman–Keen / palindromic-primitives literature on arXiv, math/0507049 and 0802.2731). For symmetric necklaces
(all of F(n,p), all of O1) primitivity is therefore "unique palindromic factorisation", a universal statement; this
is the structural reason why the fold certificates only see counts there.
