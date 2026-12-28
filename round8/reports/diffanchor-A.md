# Difference anchors: the even two-spike family needs O(1) labels (Agent A, Round 8, wave 2)

Date: 2026-12-28, 12:19–12:33 UTC. Status: Lemma Δ, Lemma DA, Proposition E [written proof, awaiting audit]; the
Spine Lemma⁺ [written proof, awaiting audit]; §5 [computational]. **No result** in the sense of the round-8 prompt §1.

*Summary.* The round-8 prompt (§2) names one open even family: x = 2e₀ + 1e_{n/2} and its rotations and values
(the u₃ = u₄ part of F(n,2), `audit-labels-A.md` §4). It is not a handle for the labels target. One *difference
anchor* certifies every prime at once. It is a single 4-point signed comparison
(x_s − x_{s+1}) ≠ (x_{s+d} − x_{s+d+1}), d = n/p, plus 2(ω(n) − 1) equalities of *adjacent* gaps at offsets
fixed by n. The comparison kills p. Each adjacent equality pins a difference to 0, and the comparison then kills
every other prime q. The same pattern covers the "spike + coset" family x = c + α e_s + γ·1_{s+dℤ∖{s}} for every
n with ω(n) ≥ 3 and every prime p | n, odd or even. This includes all cases u₃ = u₄ of F(n,p), so it covers D's
B+p12 failures (p = 2, p = 3, R = 6). The pattern is flat. A spine grammar with label width bounded by an absolute
constant generates the union over all anchors (Spine Lemma⁺). So the last named even family dies the same way as the
odd shared-gap family. A census (§5) finds every primitive vector of F(n,p) covered by difference anchors, single
anchors and direct chords for all even n in [32, 420] with ω ≥ 3 and five larger n of the R = 6, R = 10 type. The
census is a coverage statement only; it is not a label-width bound.

## 1. Lemma Δ (differences preserve the period structure) [written proof, awaiting audit]

For β with gcd(β, n) = 1 put (Δ_β x)_i = x_i − x_{i+β}. For every prime p | n, x ∈ V_p iff Δ_β x ∈ V_p, where V_p is
the set of σ^{n/p}-invariant vectors. Hence x is primitive iff Δ_β x is not in ∪_p V_p.

*Proof.* Δ_β = 1 − σ^β commutes with σ^{n/p}, so x ∈ V_p implies Δ_β x ∈ V_p. Conversely let z = x − σ^{n/p}x. If
Δ_β x ∈ V_p, then (1 − σ^β)z = (1 − σ^{n/p})Δ_β x = 0, so z is β-periodic. Since gcd(β, n) = 1, z is constant, z ≡ c.
Summing z over one orbit of σ^{n/p} (p terms) telescopes to 0, so pc = 0 and z = 0. ∎

Lemma Δ is not used in the proofs below, which take β = 1 and need only the direction "x ∈ V_q implies equal
differences". It explains why comparisons of differences are a natural certificate: certificates for x can be read
from the derivative Δ_1 x, whose support is sparse for the families of round 7.

## 2. Difference-anchor patterns (Lemma DA) [written proof, awaiting audit]

Fix n, a prime r | n, d = n/r, β ≥ 1. Write D(t) = x_t − x_{t+β} (indices mod n). For each prime q ≠ r of n choose
integers k_q, k'_q ∈ {1, …, q − 1}. The pattern DA(r, β; k, k′) is satisfied by x at s ∈ ℤ_n if
- (gadget) D(s) ≠ D(s + d), and
- (locals) for every prime q ≠ r of n: D(s + k_q n/q) = 0 and D(s + d + k'_q n/q) = 0.

**Lemma DA (soundness).** Every x satisfying DA(r, β; k, k′) at some s is primitive.

*Proof.* If x ∈ V_r, then σ^d x = x, so D(s + d) = D(s), contradicting the gadget. If x ∈ V_q with q ≠ r, then x is
invariant under σ^{k n/q} for every k, so D(s) = D(s + k_q n/q) = 0 and D(s + d) = D(s + d + k'_q n/q) = 0, hence
D(s) = D(s + d), a contradiction again. ∎

The proof needs nothing about the positions, so soundness holds for every choice of offsets. Flatness (§4) is a
separate condition on the offsets. Check: exhaustive for n ∈ {6, 10, 12}, entries < 3, every r and β (1,122,678
satisfying vectors, all primitive). Random planted tests for n = 30, 60, 210 found no violation.

## 3. Proposition E (spike + coset) [written proof, awaiting audit]

Let n have ω(n) ≥ 3, let p | n be prime, d = n/p. For u₁, u₂, c ∈ ℕ and s ∈ ℤ_n put x = x(s; u₁, u₂, c) with
x_s = u₁, x_{s+td} = u₂ for t = 1, …, p − 1, and x_i = c elsewhere. Call this set S(n, p). For p = 2 it is the even
two-spike family {c + α e_s + γ e_{s+n/2}}. In the notation of `labels-A.md` §3 it is the part u₃ = u₄ of F(n, p).

(i) x ∈ S(n, p) is primitive iff u₁ ≠ u₂.
(ii) There are offsets k, k′ (depending only on n and p) such that DA(p, 1; k, k′) is *flat*: the 2 + 2(ω − 1)
     points 0, d, k_q n/q, d + k'_q n/q are pairwise at cyclic distance ≥ 2.
(iii) Every primitive x ∈ S(n, p) satisfies DA(p, 1; k, k′) at its spike position s.

*Proof of (i).* If u₁ = u₂, x is constant on the coset s + dℤ and constant off it, so x ∈ V_p. Let u₁ ≠ u₂. Then
x_s = u₁ ≠ u₂ = x_{s+d}, so x ∉ V_p. For q ≠ p, n/q ∉ dℤ (n/q = m·n/p would give p = mq), so s + n/q and
s + d + n/q lie off the coset. If x ∈ V_q then x_s = x_{s+n/q} = c and x_{s+d} = x_{s+d+n/q} = c, so u₁ = u₂.
Contradiction. ∎

*Proof of (ii).* Every point is n times a rational whose denominator divides pqq′ for the primes involved.
The difference of two distinct points of the list is a nonzero multiple of n/L, where L is:
- L = p: (0, d); L = q: (0, k n/q), (d, d + k′n/q); these are ≥ n/q ≥ 2.
- L = pq: (0, d + k′n/q), (d, k n/q), (k n/q, d + k″n/q) (same q); L = qq′: (k n/q, k′n/q′), (d + ·, d + ·).
  Since ω(n) ≥ 3, n/(pq) ≥ 2 and n/(qq′) ≥ 2.
- L = pqq′: (k n/q, d + k′n/q′) with q ≠ q′, both ≠ p.
Nonzero: in each case the difference times L/n is a fraction whose numerator is nonzero modulo one of the primes. For
example (k n/q) − (d + k′n/q′) has numerator kpq′ − qq′ − k′pq ≡ −qq′ ≢ 0 (mod p); the other cases are similar
and simpler. So the distance is at least n/L, and it is ≥ 2 unless L = pqq′ = n, that is n = pqq′ squarefree with
ω = 3. In that case only the two cross pairs (k_q n/q, d + k′_{q′} n/q′) and (k_{q′} n/q′, d + k′_q n/q) can be at
distance 1. Each second local d + k′_q n/q has q − 1 candidates spaced n/q ≥ 6 apart, so at most one candidate is
within distance 1 of the one forbidden point k_{q′} n/q′. If q ≥ 3 choose another candidate. If q = 2 (one candidate
only), q′ ≥ 3, and choose instead the first local k_{q′} n/q′ among q′ − 1 ≥ 2 candidates to avoid the one forbidden
point d + n/2. Changing a first local of q′ does not create a new close pair: its distances to the other points have
L ∈ {q′, pq′, 2q′} with n/L ≥ 2, or are the cross pair just handled. ∎

*Proof of (iii).* Take s the spike position, so D(s) = u₁ − c and D(s + d) = u₂ − c (positions s + 1 and s + d + 1 are
off the coset since d ≥ 2). These differ since u₁ ≠ u₂. Every local point s + o and its successor s + o + 1 are off the
coset s + dℤ. First, o ∉ dℤ: k n/q ∈ dℤ would give kp ≡ 0 (mod q), and d + k′n/q ∈ dℤ likewise. Second,
o + 1 ∉ dℤ: every local o is a multiple of n/(pq) ≥ 2 and so is every element of dℤ, so o + 1 ∈ dℤ would give
n/(pq) | 1. So D(s + o) = c − c = 0 for every local. ∎

Machine check (`check_diffanchor_A.py`, `test_propE`): for all n ≤ 5000 with ω ≥ 3 and every p | n (6,653 pairs) the
offsets of the proof exist, are pairwise at distance ≥ 2, and avoid the coset and its predecessors. For n ≤ 400 the
pattern is also evaluated on explicit primitive vectors of S(n, p), at two spike positions.

## 4. Spine Lemma⁺: difference anchors cost O(1) labels [written proof, awaiting audit]

**Lemma.** Let Π_n be a set of at most m flat difference-anchor patterns DA(r, 1; k, k′) for K_n (flat as in
Prop. E(ii), and with no local point within distance 1 of 0 or d). Then
L(Π_n) = {x ∈ ℕⁿ : x satisfies some π ∈ Π_n at some s} has a gap-aligned position-indexed grammar of label
width at most c₀·m, with c₀ an absolute constant (independent of n, ω(n) and the patterns).

*Proof.* Fix π and write O for its set of local offsets; U = {0, 1, d, d + 1} ∪ O ∪ (O + 1) are the used offsets.
The local conditions are equalities of *adjacent* gaps, x_t = x_{t+1}. We use the gap-aligned labels:
Bs (b*); Free[i, j]; E[i, i+2], deriving a b^y a b^y; and per pattern the labels P, M, N, H and the
nonterminals of one fixed grammar G⋄ (below). Let G⋄ be a fixed CFG, with O(1) nonterminals, for the one-counter language
L⋄ = {b^{y₀} a b^{y₁} ⋄ a b^{z₀} a b^{z₁} : y₀ − y₁ ≠ z₀ − z₁} over {a, b, ⋄}. A PDA reads y₀ − y₁ as a signed
unary counter, skips ⋄, then subtracts z₀ − z₁ and accepts on a nonzero result. L⋄ does not depend on n.

Case (a): the boundary between gaps n − 1 and 0 lies outside the closed arc [s, s + d + 1] and outside every local
pair. Then the linear word reads: gaps [0, s) | cluster s, s+1 | gaps [s+2, s+d) | cluster s+d, s+d+1 | gaps
[s+d+2, n). The start rules, one for each such s, are S → P[0, s] H[s, s+d+2] N[s+d+2, n].
- P[i, s] derives gaps i … s − 1, growing leftwards: P[s, s] → ε; P[i, s] → a Bs P[i+1, s] if (i − s mod n) ∉ O ∪ (O + 1);
  P[i, s] → E[i, i+2] P[i+2, s] if (i − s mod n) ∈ O. The right endpoint s fixes all positions. (The free rule is
  forbidden at both gaps of a local pair: this is the side condition G4 of `audit-labels-repairs-B.md`.)
- N[e, j] derives gaps e … j − 1, growing rightwards from e = s + d + 2. Rules N[e, j] → N[e, j−1] a Bs if
  (j − 1 − s mod n) ∉ O ∪ (O + 1), and N[e, j] → N[e, j−2] E[j−2, j] if (j − 2 − s mod n) ∈ O, with s = e − d − 2
  read from the left endpoint.
- M[s+2, j] likewise grows rightwards from s + 2 (s = left endpoint − 2) and derives the middle gaps.
- H[s, s+d+2] is the image of G⋄ with ⋄ replaced by M[s+2, s+d], the leading a of each cluster included. Each
  nonterminal of G⋄ that spans ⋄ gets the interval it covers. Its endpoints lie in {s, s+1, s+2} × {s+d, s+d+1,
  s+d+2}, so it carries at most |G⋄| labels per interval. Nonterminals of G⋄ that derive only b's are gap-internal.
Case (b): the boundary lies inside the arc [s, s + d + 1] but in no cluster or local pair. Put v = s + d − n. The
linear word reads: gaps [0, v) | cluster v, v+1 | gaps [v+2, s) | cluster s, s+1 | gaps [s+2, n). The condition
D(s) ≠ D(v) is the same 4-point condition with the clusters swapped. Use G⋄ with the roles of (y₀, y₁) and
(z₀, z₁) exchanged, M growing leftwards from s, P growing leftwards from v (s = v + n − d), and N growing
rightwards from s + 2.
Case (c): the boundary splits a local pair (s + o ≡ n − 1) or a cluster (s ≡ n − 1 or s + d ≡ n − 1). For a local
pair add one outermost rule S → W, W → a b^y X with X → … a b^y, where X derives gaps 1 … n − 2 by case (a) or (b)
with the same positional rules. Gaps 0 and n − 1 are equal; this is the standard nesting a b^y [·] a b^y, with O(1)
nonterminals on intervals [0, n], [1, n − 1]. For a split cluster the first and last gaps enter the signed counter. Use
the variant of G⋄ for the cyclic reading of the 4-point condition; it is again a fixed one-counter language with two
markers ⋄₁, ⋄₂ for the two middle stretches.
Correctness: every derivation fixes s (through the start rule) and π, and checks exactly the gadget and the local
equalities at s. Conversely, a vector satisfying π at s falls in exactly one of the cases and has the derivation
described. Label count: for each interval at most the labels Free, E, P, M, N (one each per pattern, since each is
tied to one endpoint), |G⋄| + O(1) gadget labels, and O(1) wrap labels: c₀ per pattern. Different s never share
a nonterminal of the same label on the same interval with a different meaning, because s is a function of the
interval and the label. ∎

**Corollary.** For every n with ω(n) ≥ 3 and every p | n, S(n, p) ∩ K_n ⊆ L(DA_p) ⊆ K_n, and L(DA_p) has a
position-indexed grammar of label width at most an absolute constant. In particular the even two-spike family named in
the round-8 prompt is **not** a handle for the target "ω(1) labels per interval". The same holds for the u₃ = u₄
part of F(n, p) for every n with ω ≥ 3 (D's B+p12 failures included).

## 5. The rest of F(n, p) for even n [computational]

`check_diffanchor_F_A.py` takes every even n in [30, 420] with ω ≥ 3, every p | n and all 75 weak orders of
(u₁, …, u₄) (17,290 primitive vectors), plus (n, p) = (270,3), (750,5), (294,7), (726,11), (810,3) (R = 6 and
R = 10 classes, where D's patterns fail). Allowed certificates: difference anchors DA(r, β) with β ≤ 4, a single
anchor with partners plus greedy direct chords, and a generalized difference anchor (an equality
D(s + n/q) = D(s + n/q + d) instead of two locals). Everything is covered except the six vectors of
(n, p) = (30, 5) with u₂ = u₄ ≠ u₃ (a single n, irrelevant for a statement about infinitely many n).
*This is coverage only.* The greedy direct chords are not bounded in number, so the census does not give O(1)
labels for those vectors. Together with D's patterns (verified by D for even n ≤ 6000) it shows that nothing in
F(n, p) is a plausible handle. I make no claim beyond the checked range.

## 6. What this means for row A

- All named single-anchor families (shared gap odd/even, two spikes, spike + coset) die in the position-indexed
  model. The common mechanism: certificates that are signed sums of O(1) terms at offsets from one anchor, with
  O(1) local tests per prime.
- The position-indexed model lets the rules depend on n. A label language may then contain segments that are
  correct only for this n, like the locals at s + k n/q. In a real grammar G a label's language is the same for all
  n (`scout-A-1.md` §0, fact 2). The spine grammars above violate this, since N and M check positions at offsets
  n/q. Route A8-3 asks whether n-independence makes this mechanism impossible.

## 7. Next lemma

(A8-3) Define the *exposure* of a label: a set of fractional offsets that the label's language must test on every
segment that it derives inside some K_n. Prove: if every K_n is covered by labels of a fixed G, then some label is
forced to test the same offset structure for infinitely many n, which Theorem R (`l6.md`) forbids for ≥ 3 points.

Tests: `python3 round8/scripts/check_diffanchor_A.py 200 5000` (about 15 s; prints ALL OK);
`python3 round8/scripts/check_diffanchor_F_A.py 420` (about 70 s; lists only the six (30, 5) vectors).
