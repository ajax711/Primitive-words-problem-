# Wave 3: what n-independence adds, and three quick kills (Agent A, Round 8)

Date: 2026-12-28, 12:35–12:50 UTC. Status: §1 [proof sketch]; §§2–3 [computational] kills; §4 [assessment]. **No result.**

## 1. Route A8-4 (uniform Ginsburg–Spanier coefficients): dead

Fact 3 of `scout-A-1.md` (periods c·e_i + d·e_j of K_n with c, d ≤ C_G, C_G independent of n) is true but empty.
The grammars that exist for every n meet it with C = 1. Every gadget used in size-A Theorem 1, in all-counts §1 and in
the Spine Lemma⁺ pumps b's in one gap or pairs one b of a gap with one b of another gap (rules F → bFb, G → bG,
Bs → bBs). So all their pumps have coefficients in {0, 1}. A uniform coefficient bound therefore separates nothing.
Killed after one check.

## 2. Route A8-5 (cross-length single-node swaps): dead as a single-node technique [computational]

*Validity (every CFG).* If G is in CNF, then every parse of w ∈ K_n has, for each k ≤ n/2, a node with a-count in
[k, 2k): descend from the root to the child with more a's; the a-count at least halves at each step. Two nodes
with the same label A in parses of w = x y z ∈ K_n and w′ = x′ y′ z′ ∈ K_{n′} give x y′ z ∈ Q and x′ y z′ ∈ Q, for any
positions and any n, n′. The 11-label adversary of `C_structural.md` (old campaign, Thm 3) covers same-length,
same-position swaps. That report recommended swaps that change the length into a highly composite n′ as the open
direction (its §5, item 3(i)).

*Test.* `check_game_A.py` plays the game with **one** label at a fixed scale k. The family is a set F of primitive
gap vectors of many lengths. Each word gets one window (a-count in [k, 2k)), and every pair of words must give two
primitive hybrids. Backtracking over 40–60 sampled windows per word:
- D's shared-gap vectors for 16 lengths 30 … 132 (k = 4): one label suffices.
- even two-spike words 2e₀ + 0e_{n/2} + 1·(rest), n = 8 … 40 (k = 4): one label suffices.
- spike + coset (p = 3), n = 12 … 60: one label suffices.
- 140 two-spike words of lengths 12, 18, 24, 30 (all rotations by 3, five value patterns), k = 4 and k = 6: one
  label suffices.
So the length change gives the prover nothing on these families: the defender wins without using a second label.
A single-node fooling argument, at one scale and across lengths, does not work for them. What remains is the nested
structure (many scales at once, the trunk). That is the dead-trunk program of round 6, not row A. Route closed for row A.

## 3. Route A8-2 (families that force two anchors): no family found [computational]

`check_resist_A.py` looks for primitive vectors with no certificate of the class C₁(t). That class is one plain
anchor or one difference anchor, with β ∈ {1, …, 6} ∪ {divisors of n}, plus at most t direct chords. Laminarity is
ignored, so a *resistant* vector resists robustly, while coverage is only an upper estimate.
- Random sums of 3–4 lattice indicators 1_{a+mℤ} (m | n): n = 210, t = 1: 0 of 1,620 resist (3 terms) and 3 of
  2,258 resist (4 terms), and the one inspected has a C₁(2) certificate. n = 2310, t = 1: 1 of 220 resists.
- Double shared gap (the family proposed in `labels-A.md` §4: two shared-gap structures for primes p₁ ≠ p₂ with
  independent rotations and weights): n = 2310, 60 vectors. 3 need one direct chord, none needs two.
So superposing two anchor structures does not force two anchors: one anchor with a long β (a multiple of both small
periods) cancels both periodic parts, and the few blocked primes get direct chords. This is the hard-wired avoidance
that `labels-A.md` §4 asked about. Its answer is yes in every case tested.

## 4. What n-independence does and does not give (A8-3) [assessment]

The facts of `scout-A-1.md` §0 separate three models:
1. *position-indexed* (round 7): labels per interval bounded, rules and languages may depend on (n, i, j);
2. *uniform interval*: the language of a node (λ, i, j) is a fixed L_λ ∩ (ab*)^{j−i}, independent of n and of the
   position, but the rules may still choose split points by arithmetic on (n, i, j);
3. *CFG*: in addition, A → BC applies at every split point that the yields allow.

Everything that killed handles so far (Spine Lemma, Proposition L, L′, Proposition E) lives in model 1. The spine
labels N, M of `diffanchor-A.md` check equalities at offsets s + k·n/q, so their languages depend on n and they are
not allowed in model 2. Theorem R of `l6.md` (no CFG marks ≥ 3 fractional points) uses model 3. It does not reach
model 2: there the rules place nodes at fractional points by arithmetic, and a node whose length is a fixed
function of n (for example the half [s, s + n/2]) can compute n from its own length.

**Remark C [assessment].** In model 3 the natural certificate for the even two-spike family is awkward. "M spans
the two spikes, |M|_a = |uv|_a, and the end gaps of M differ" pairs a-count matchings (u with the left part of M, the
right part of M with v) with a comparison of the end gaps of M, and these pairs cross. The bounded test language
{a^i b^y a^j b^z a^k : j = i + k, y ≠ z} looks non-CF. I tried Ogden with marks on one block and failed: a pump on
the two b-blocks that keeps the sign of y − z always survives. So I make **no** claim about it.
This does not show that the family is a handle. Round 7 (audited) found Q ∩ a(ab⁺)⁺a(ab⁺)⁺ CF: the disjunction
"(y ≠ z) or (the two halves have different lengths)" avoids locating the antipode. That trick needs the clean
parts to be regular (ab)*. With a variable clean value c (the parts (ab^c)^m), the disjunction must also certify the
odd primes on non-clean parts. That is where several primes have to interact, and it is open.

## 5. Next lemmas

- (A8-3′) Decide whether Q ∩ (ab*)* has a *uniform interval grammar* (model 2). A positive answer is a barrier for
  every argument that uses only facts 1–2. A negative answer proves Q not CF.
- (A8-6) The evidence of §3 points to O(1) position-indexed width for every K_n. A proof would kill the round-7
  labels target for good. The first case to settle is the outside-W_n part: its certificate ⟨σ^j f, x⟩ ≠ 0 has
  2^{ω(n)} support points at offsets from j, and I do not see how to place them with O(1) labels.

Tests: `python3 round8/scripts/check_game_A.py T 4` (seconds); `python3 round8/scripts/check_resist_A.py 210 300 1 3 1`
(about 1 min; 0 resistant); `python3 round8/scripts/check_resist_dsg_A.py 2310 60` (about 3 min).
