# Generalised partners and nested anchor patterns (Agent B, wave 3)

Date: 2026-12-28 (UTC). Status: Lemma GP and Proposition N [written proof, awaiting audit]; Corollary L4
[written proof, awaiting audit; uses A's Prop. E, audited, or Proposition N]; label widths [computational].
**No result** in the sense of prompt §1. All statements are in the round-7 **position-indexed** model
(`labels-A.md` §1), where rules may depend on n. They say nothing about the shift-invariant (n-independent label)
model; see §4.

*Summary.* The anchor–partner soundness argument does not need partners of the same length: the two endpoints of a
partner may be translated by different multiples of n/q. Partners can then be nested inside the anchor. For even n
this gives one pattern (anchor = the diameter {s, s+n/2}, partners {s+n/q, s+n/2−n/q}) that covers D's open even
family 2e₀ + e_{n/2} and every member of F(n,p) with u₃ = u₄ or u₁ ≠ u₂ ≠ … (exact list in §2), with label width 9
for every tested n (up to 2310). A reached the same family independently with difference anchors (`diffanchor-A.md`,
Prop. E, audited by D); the two mechanisms are different. With D's patterns A+p34 and B+p34, which I check are flat
for every n with ω(n) ≥ 4, **F(n,p) is dead as a handle in the position-indexed model for all n with ω(n) ≥ 4, of
either parity, and every p** (Corollary L4).

## 1. Lemma GP (generalised partners) [written proof]

Let q | n be prime and d = n/q. Let A = {a, b} be a pair of positions with sign σ = sign(x_a − x_b) ≠ 0, and let
P = {a + k₁d, b + k₂d} (indices mod n, any integers k₁, k₂) with sign(x_{a+k₁d} − x_{b+k₂d}) ≠ σ. Then x is not
d-periodic.

*Proof.* If x is d-periodic then x_{a+k₁d} = x_a and x_{b+k₂d} = x_b, so the two signs are equal. ∎

Equal-length partners (`labels-A.md` §2) are the case k₁ = k₂. With k₁ = 1, k₂ = −1 the partner of {s, s + L} is
{s + d, s + L − d}, which lies inside the anchor arc when 2d < L.

## 2. Proposition N: the nested pattern [written proof]

Let p | n be prime, d = n/p, and put, for σ ∈ {<, >}, the pattern N_σ(p) with offsets from s:
- anchor {0, d} with sign set {σ};
- for every prime q | n, q ≠ p: partner {n/q, d − n/q} (read mod n) with sign set {<, =, >} ∖ {σ}, the sign taken
  as sign(x_{s+n/q} − x_{s+d−n/q}).

(i) *Soundness.* The anchor is an unequal pair at distance n/p, so x is not d-periodic. For q ≠ p the partner is
{0 + 1·(n/q), d + (−1)·(n/q)}, so Lemma GP applies. Every x satisfying N_σ(p) at some s is primitive.

(ii) *Laminarity.* All partner pairs with n/q < d are symmetric about d/2, all with n/q > d about (d + n)/2; pairs
symmetric about one centre are nested, pairs about the two centres lie in the two complementary arcs. Endpoints are
distinct: n/q = d − n/q′ would give 1/q + 1/q′ = 1/p, i.e. (q − p)(q′ − p) = p², so q ∈ {p+1, 2p, p+p²}, none of
which is a prime different from p except p = 2, q = 3, q′ = 6, which is not prime. And n/q ∉ {0, d}.
For p = 2 every partner lies inside the anchor arc (n/q < n/4 for q ≥ 5, and q = 3 gives {n/6, n/3}); the family is a
**chain** (checked for every even n ≤ 20000 with an odd prime factor; it follows from symmetry about n/4 and the
ordering of the n/q).

(iii) *Coverage on F(n,p).* With the types of `labels-A.md` §3: offset 0 has type 1, d type 2, n/q type 3 (a multiple
of p^a, not in dℤ), d − n/q type 4 (p-adic valuation a − 1). So N_σ(p) holds at s iff u₁ ≠ u₂ with sign σ and
sign(u₃ − u₄) ≠ sign(u₁ − u₂). This includes every primitive vector with u₃ = u₄ (primitivity then forces u₁ ≠ u₂),
in particular D's open even family (u₁ at s, u₂ at s + n/2, u₃ elsewhere) and the spike.

(iv) *Grammar.* For a chain pattern (p = 2) the following grammar is position-indexed with s < n/2:
S → Free[0,s] N[s, s+n/2] Free[s+n/2+1, n]; for a chain chord with linear interval [u,v] and child [u′,v′]:
N[u,v] → (sign gadget, as in `size-A.md` Thm 1) around M[u,v], and M[u,v] → Free[u+1,u′] N[u′,v′] Free[v′+1,v] a
(or Free[u+1, v] a for the innermost chord). Chord lengths inside one pattern are distinct, so (u, v) and the label
determine the chord and hence s; every M-node has a single rule. The labels are Free, Bs and, per sign σ, N, M, E,
Gt/Lt: 9 in all, whatever n is.

*Tests* (`round8/scripts/check_nested-anchor-B.py`, about 4 min):
- chain property: all 9986 even n ≤ 20000 with an odd prime factor;
- soundness of the pattern semantics: exhaustive over {0,1,2}ⁿ for n = 6, 10, 12 (e.g. n = 12: 497,952 accepted
  vectors, 0 non-primitive), 20,000 near-periodic random vectors each for n = 30, 42, 60 (0 non-primitive accepted);
- coverage: every primitive member of F′(n) with values < 4 at random rotation, n = 30, 42, 60, 210, 2310 (0 missed);
- literal grammar parsed with Earley against the semantics: n = 12 (all 4096 vectors in {0,1}^12 and 20,000 in
  {0,1,2}^12), n = 30 (3000 vectors): 0 disagreements;
- label width of the literal grammar: 9 for n = 30, 60, 210, 390, 2310; all M-nodes deterministic.

For odd p the partners form two chains (inside and outside the anchor arc). The grammar then needs the wrapped-chord
rule of the Spine Lemma for the chords that contain the word boundary; I have not built it, so for odd p I claim
only (i)–(iii).

## 3. Corollary L4: F(n,p) for all n with ω(n) ≥ 4 [written proof]

For every n with ω(n) ≥ 4 and every prime p | n, every primitive vector of F(n,p) lies in L(Π) for
Π = {A+p34, B+p34 (D's, β = p^a), each with two signs} ∪ {an O(1)-width pattern set for u₃ = u₄}, and L(Π) ⊆ K_n has
a position-indexed grammar of label width bounded by an absolute constant times the number of primes used (see
D's remark R2 in `audit-diffanchor-A.md`: the union over p | n costs a factor ω(n) if all p are wanted at once).

*Proof.* Case split of `labels-A.md` §3: u₁ ≠ u₃ and u₃ ≠ u₄ → A+p34; u₁ = u₃ and u₃ ≠ u₄ → B+p34; u₃ = u₄ → A's
Prop. E (audited) or, for p = 2, Proposition N above. A+p34 and B+p34 need only that their arcs are pairwise disjoint
and that the type claims hold. The type claims are those of `audit-labels-A.md` §4 (they do not use oddness). For
the arcs: if p is odd, the smallest other prime is m = 2 and the condition 1/m + 1/p + 2/R < 1 reads
1/p + 2/R < 1/2; R = n/p^a contains 2 and at least two odd primes, so p = 3 gives R ≥ 70, p = 5 gives R ≥ 42, p ≥ 7
gives R ≥ 30, and the inequality holds. If p = 2 then m = 3 and the condition is 2/R < 1/6; R is odd with at least
three prime factors, so R ≥ 105. Starts of partner arcs differ by p^a·(R/(qq′))·|q′ − q| ≥ 2p^a, since R/(qq′) is
divisible by a third prime of R; and n/q ≥ 6p^a. ∎

*Check* (ad hoc script, reproduced in the wave-3 registry entry): A+p34 and B+p34 have pairwise disjoint arcs for all
9576 pairs (n, p) with n ≤ 20000, ω(n) ≥ 4; together with Proposition N (p = 2) or the u₃ = u₄ patterns, all 70
order types are covered for every even n ≤ 20000 with ω ≥ 4. The only failures of {A+p34, B+p34, N(p)} at ω = 3 are
R = 6, and p = 3 with R = 10 (as D reported for his patterns).

## 4. What this does not say

The kill is in the position-indexed model, where the rules know n and place partners at n/q. A's scout
(`scout-A-1.md`) points out that a CFG for Q gives labels whose languages are the same in every K_n
(shift-invariant). None of the patterns above is of that kind: their offsets n/q, d − n/q depend on the prime set of n.
Whether F(n,p) survives as a handle in the shift-invariant model is exactly B's uniformity question (scout B-1,
route B4), taken up in wave 4.
