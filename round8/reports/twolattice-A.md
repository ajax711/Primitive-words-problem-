# Wave 4: the two-lattice family and the power of position-indexed rules (Agent A, Round 8)

Date: 2026-12-28, 12:50–12:57 UTC. Status: §1 [computational]; §2 [proof sketch]; §3 [assessment / conjecture].
**No result.**

## 1. A family that defeats every flat single-anchor certificate [computational]

`check_conjW_A.py` tests the class W(t): one plain anchor or one difference anchor (β ∈ {1, …, 4} ∪ prime powers
dividing n), partners at s + k·n/q for every k, laminar arcs, and direct chords only for the t *smallest* primes of n.
This is what the Spine Lemma⁺ turns into O(1) labels. Random structured vectors (lattice sums, few spikes, F(n,p),
random 0/1): n = 60 and 210 are covered by W(2) except a few lattice sums; n = 1260 has one W(2)-uncovered vector in
200. All uncovered vectors are two-lattice vectors

  F2:  x = 1_{a + (n/p)ℤ} + c·1_{b + (n/q)ℤ},  p ≠ q primes of n,  c ∉ {0, 1}.

`check_f2_A.py` at n = 2310, (p, q) = (7, 11): two of four random offsets b are not covered by W(3), the other two are.
*Why.* A ∈ V_p and B ∈ V_q. Witnessing p needs the structure of B; witnessing q needs that of A. An anchor on an A point
covers every prime except p, and an anchor on a B point every prime except q. Only one anchor joins the two lattices:
the one with β ≡ b − a modulo gcd(n/p, n/q) = n/(pq). It works for all primes at once, but its length depends on the
word, so it is not in W(t). The other option is a direct chord for p (or q), and p, q need not be small primes.
So F2 has two independent parameters, a and the relative offset δ = (b − a) mod n/(pq). It is the first family on
which the flat single-anchor mechanism of round 7 and of `diffanchor-A.md` fails.

## 2. It still costs O(1) labels in the position-indexed model [proof sketch]

Position-indexed rules may compute with positions. A node whose endpoints are both A-points, say
[a + k n/p, a + k′ n/p] with 0 < k′ − k < p, knows the fraction (k′ − k)/p in lowest terms, hence p.
Cover F2 as follows (p and q are both read from lengths, so no label stores them):
- Chain the p arcs [A_k, A_{k+1}] (A_k = a + k n/p) under nodes [a, A_k]. The length k·n/p of each chain node determines
  (k, p). Each arc carries one direct chord from its left end A_k, of length n/r_k, for a fixed assignment k ↦ r_k
  of the primes r ∉ {p} (possible since there are p − 1 ≥ ω − 1 arcs when p ≥ ω, and otherwise use partner chords
  of a single anchor, as in W). The parent rule knows (k, p), so it places the gadget [A_k, A_k + n/r_k] by arithmetic.
  This is a DC-type certificate whose chords sit at offsets known from the chain lengths, so it needs no subset labels.
- The chord for p must touch B. Wrap it in a node [A_k, A_{k+2}] (length 2n/p, so p is known) that contains a B-point
  b′ with b′ + n/p ≤ A_{k+2}. The rule of that node splits it as Free[A_k, b′] Gadget[b′, b′ + n/p] Free[…] and checks
  the gadget length n/p by arithmetic. Such b′ exists whenever q ≥ 2 (B-points are n/q apart, n/q < n/p fails only
  if q < p; then exchange the roles of A and B).
Each label (Chain, Arc, Wrap, Gadget, Free, Bs) occurs at most once per interval, so the width is an absolute constant.
I have not written the edge cases (wrap-around at the word boundary, chords that do not fit). For the record: F2
is **not** a handle for the round-7 target.

## 3. Assessment: the position-indexed labels target is probably false

Every family tried in rounds 7–8 (shared gap, two spikes, spike + coset, superposed anchors, two lattices) has a
position-indexed grammar of bounded width. When one anchor is not enough, the endpoints of chain nodes encode the
missing parameters as fractions k/p of n. A node has 2 log n bits in its endpoints, and every certificate known
(all-counts included) is fixed by O(1) parameters of log n bits each plus data at offsets that are rational in n.

**Conjecture W\*** [conjecture]. There is an absolute constant C such that every K_n has a position-indexed grammar
of label width ≤ C.

If W\* holds, the round-7 target "ω(1) labels per interval" is false and every argument of that type is dead.
A non-CF proof must then use n-independence (models 2–3 of `uniform-A.md`), that is, the fact that a nonterminal of
G cannot compute with positions. Theorem R of `l6.md` is the only known statement of that kind. I do not have a proof of W\*;
the outside-W_n part (signed sums with 2^{ω(n)} support points) is the case I do not know how to handle (`uniform-A.md` §5).

Tests: `python3 round8/scripts/check_conjW_A.py 210 200 2` (about 1 min);
`python3 round8/scripts/check_f2_A.py 2310 7 11 4` (about 2 min).
