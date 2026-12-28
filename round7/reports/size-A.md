# A2 reopened: grammar size of K_n = Q ∩ (ab*)ⁿ (Agent A, wave 4)

Date: 2026-12-27 (UTC); updated 2026-12-28. Status: Theorems 1, 2 and Propositions 3, 4 [audited] by D
(`audit-size-A.md`); **Conjecture DCW (odd) refuted** by D (counterexample at n = 15015, §4a; verified by A);
Theorem 5 and the density lemma (§9) [written proof, awaiting audit]. **No result** in the sense of prompt §7.

*Update 2026-12-28.* The summary below was written before D's audit. The two statements in it that depend on DCW
(odd) are void, because DCW (odd) is false (§4a). The remark after Theorem 1 was unsound and is reversed (§2).
Theorem 5 (§9) gives polynomial size unconditionally for every n with ω(n)·Σ_{p|n} 1/p ≤ 1. That class includes
sequences with ω(n) → ∞.

*Summary.* A2 says that K_n needs CFG size n^{ω(1)} along some sequence of n; it would imply "Q is not CF". I tried to
refute it. (a) Unconditionally, for odd n, K_n has a CFG of size n^{4ω(n)+O(1)} (Theorem 2, from the odd construction of
`odd-hierarchy.md`/`all-counts.md`). So along odd n, A2 needs ω(n) → ∞, and n = pq, pqr or any bounded ω(n) is
polynomial. (b) For every n, the gap vectors that admit a *direct-chord certificate* (one unequal pair x_i ≠ x_k with
k − i ≡ 0 mod n/p per prime p, the pairs pairwise disjoint and non-crossing) form a CFL with a grammar of size
n^{3+o(1)} (Theorem 1). Together with the audited outside-W_n lemma (`scout-A.md` §2), K_n has size n^{O(1)} as soon as
every primitive vector of W_n has such a certificate (statement DCW(n)). (c) DCW(n) held in every test for odd n: all
W_n vectors with small entries for n = 15, 21, 33, plus random and adversarial vectors for n up to 1155. It is false for
even n (n = 6 always; n = 12 on 480 of 14160 W-vectors). So: if DCW holds for odd n, A2 is false along odd n and any size
route must use even n, where sign-type certificates are known to be insufficient. The exact open lemma is DCW for odd n.

## 0. Closed-path check (explicit, as requested)

A2 is a statement about the growth of the minimal grammar size of K_n *over all n*, not about one bounded slice.
- B1 (bounded CF slices have finite index; `finiteindex.md` §4) and every "fixed n / bounded slice" exclusion in the
  prompt concern a single slice. A2 concerns uniform size over all n, so it is not on that list. A2 is a proof
  strategy for the full question, not a fixed-n result.
- The closed item on rectangle covers excludes rectangles as a *tool* for lower bounds. It does not exclude A2 as a
  statement. The finite-slice size route (Q ∩ Σⁿ) is dead because of NFAs with n^{2+o(1)} states; that kill does not
  apply to K_n, which is infinite and not regular.
- `all-counts.md` proves K_n CF for each fixed n and explicitly claims no uniform grammar. A2 is consistent with it.

## 1. The A2 deduction (recalled)

If Q = L(G) with G in CNF with g nonterminals, then intersecting with the (n+1)-state DFA for (ab*)ⁿ gives a CFG for
K_n with at most g(n+1)² nonterminals. So a super-polynomial lower bound for K_n along any sequence implies Q is not
CF. Conversely, a uniform bound n^{O(1)} for all n is a barrier for the size route (it does not show that Q is CF).

## 2. Theorem 1: the direct-chord language has polynomial size [audited] (D, `audit-size-A.md`)

Notation. A word of K_n's ambient set (ab*)ⁿ is a b^{x_0} a b^{x_1} ⋯ a b^{x_{n−1}}; P = P(n) is the set of primes
dividing n, r = ω(n) = |P|. A *chord* is a pair i < k of gap indices. Two chords are *compatible* if they share no
index and do not cross (not i < i′ < k < k′ or the reverse). A *DC certificate* for x is a choice, for each p ∈ P, of a
chord {i_p < k_p} with k_p − i_p ≡ 0 (mod n/p) and x_{i_p} ≠ x_{k_p}, the chords pairwise compatible.
L_DC(n) is the set of words whose gap vector has a DC certificate.

**Theorem 1.** L_DC(n) ⊆ K_n, and L_DC(n) has a CFG with O(n³ · r · 3^r) rules, each of length at most 4, and
O(n² · r · 2^r) nonterminals. Since r ≤ (1 + o(1)) ln n / ln ln n, this size is n^{3+o(1)}.

*Soundness.* Let w ∈ (ab*)ⁿ be a proper power u^e with e ≥ 2. Every copy of u starts with a, so u has n/e letters a
and x is invariant under the cyclic shift by n/e. Pick a prime p | e. Then x is invariant under the shift by n/p, so
x_i = x_k whenever k − i ≡ 0 (mod n/p). So the chord for p cannot exist, and w ∉ L_DC(n).

*Grammar.* Nonterminals: Bs (generating b*); for 0 ≤ i ≤ j ≤ n and S ⊆ P, A[i,j,S]; for each chord {i<k}, prime p with
k − i ≡ 0 (mod n/p), and S ⊆ P \ {p}, a gadget family C[i,k,p,S] described below. The intended language of A[i,j,S] is:
words a b^{x_i} ⋯ a b^{x_{j−1}} whose gaps admit a pairwise compatible family of chords inside [i, j−1], each chord
credited to one prime with the divisibility and inequality conditions, crediting exactly the primes in S, each once.
Rules:
- A[i,i,∅] → ε.
- A[i,j,S] → a Bs A[i+1,j,S] (gap i is not a chord endpoint).
- A[i,j,S] → C[i,k,p,S₁] A[k+1,j,S₂] for i < k < j, where S = {p} ⊔ S₁ ⊔ S₂ (disjoint union).
- C[i,k,p,S₁] generates exactly a b^{u} y a b^{v} with y ∈ L(A[i+1,k,S₁]) and u ≠ v. Use D → y′ with y′ the
  string A[i+1,k,S₁] a; F → b F b | D; then C → a G | a H with G → b G | b F (u > v) and H → F′, F′ → b F′ b | D Bs⁺,
  Bs⁺ → b Bs (u < v). That is O(1) nonterminals and rules per (i,k,p,S₁).
- Start: A[0,n,P].

*Correctness.* Every derivation from A[0,n,P] builds a family of chords; it is laminar by construction (a chord's inside
is derived from its own C-subtree) and has no shared endpoints (each gap is produced exactly once). Each chord satisfies
the conditions, and each prime is credited once, so the family is a DC certificate. Conversely, given a DC certificate,
the chords form a laminar family of pairwise disjoint intervals [i_p, k_p] or nested ones. Read left to right: at the
outer level, gaps that are not chord endpoints are free; each outermost chord [i,k] is a C-gadget whose inside contains
the chords nested in it. Induction on j − i gives a derivation. This is the standard decomposition of non-crossing
matchings. Script test T1 checks the interval recursion against an independent backtracking search (865 of 865 agree).

*Count.* For A: (n+1)² · 2^r. For C: at most n² · r · 2^r choices, each with O(1) symbols. Split rules: triples
i < k < j (n³), a prime p (r), and an ordered partition of S \ {p} into S₁, S₂ (at most 3^r over all S). Hence
O(n³ r 3^r) rules. Finally 3^r = exp(O(log n / log log n)) = n^{o(1)}. ∎

*Remark (corrected after D's audit, §3 there).* Each interval of this grammar carries 2^r labels. That is n^{o(1)},
but not O(1). An earlier version of this remark said that the "O_G(1) labels per interval" target was therefore not
the right one. **That was unsound.** If Q is CF with a CNF grammar G, the product construction gives each K_n a
grammar with at most |G| labels per pair of automaton states. So a lower bound of ω(1) labels per interval, for
infinitely many n, already proves "Q not CF". That target is implied by A2, hence weaker than A2 and easier to reach.
Theorem 1 says nothing against it. See `labels-A.md` for the first attempt on it.

## 3. Theorem 2: odd n, unconditional quasi-polynomial bound [audited] (D)

**Theorem 2.** For odd n, K_n has a CFG of size O(n) · (3n²)^{2ω(n)} = n^{4ω(n)+O(1)}. In particular, for every
constant c, the odd n with ω(n) ≤ c have size n^{O(c)}. So A2 can hold along a sequence of odd n only if ω(n) → ∞.
For all odd n the size is at most exp(O(log² n / log log n)).

*Proof.* `odd-hierarchy.md` (the base of `all-counts.md`, whose audit passed) proves the following. For every
primitive list X of odd length n there are at most 2ω(n) pairwise disjoint, non-crossing pairs of positions such that
every list with the same comparison signs (<, =, >) on those pairs is primitive. A *pattern* is a set of at most 2ω(n)
compatible chords together with a sign for each. There are at most (3n²)^{2ω(n)} patterns. For a fixed pattern, the
set of words satisfying all its signs is generated by a grammar of O(n) size: nonterminals are indexed by the outer
intervals, gadgets as in Theorem 1 with the sign <, = or > in place of ≠, and the chord structure is fixed. Keep only
the *sound* patterns (all satisfying lists primitive). Their union is contained in K_n by soundness, and it covers K_n
by the cited statement. ∎

The same counting applied to `all-counts.md` for even n would need a parametrisation of its signed box sums (§§3–4
there). I have not checked it, so I make no claim for even n.

## 4. Conditional refutation for odd n

**Proposition 4.** If DCW(n) holds, that is, every primitive x ∈ W_n ∩ ℕⁿ has a DC certificate, then K_n has a CFG of
size n^{O(1)} with an absolute exponent. [written proof, awaiting audit]

*Proof.* K_n is the union of L_DC(n) (sound, size n^{3+o(1)} by Theorem 1) and the language of gap vectors outside W_n.
The latter is covered by the audited lemma of `scout-A.md` §2 (one-counter tests ⟨σʲ f, x⟩ ≠ 0, PDA size O(n³),
hence a polynomial CFG). Vectors outside W_n are primitive; under DCW(n), primitive vectors inside W_n lie in
L_DC(n). ∎

**Conjecture DCW (odd).** DCW(n) holds for every odd n. **[refuted, by D; see §4a]**

Evidence [computational] (`check_size_A.py` and ad hoc runs):

| family | n | primitive vectors | without DC certificate |
|---|---|---|---|
| all W_n vectors, entries < 6 | 15 | 36000 | 0 |
| all W_n vectors, entries < 8 (ad hoc) | 15 | 282960 | 0 |
| all W_n vectors, entries < 4 | 21 | 14616 | 0 |
| all W_n vectors, entries < 3 | 33 | 12276 | 0 |
| all W_n vectors, entries < 3 (ad hoc) | 35 | 3780 | 0 |
| random + sub-box indicator sums | 105, 1155, 45, 225 | 274, 23, 248, 30 | 0 |
| random W, ad hoc | 45, 63, 75, 135, 175, 225, 1575 | 1997, 800, 800, 300, 200, 200, 15 | 0 |
| sub-box adversarial, ad hoc | 15, 21, 105, 385, 1155 | 1718, 1694, 847, 218, 101 | 0 |

(Void: DCW (odd) is false, §4a. The tests above were all below the first counterexample, n = 15015.)

## 4a. DCW is false (D's counterexample, verified)

D (`audit-size-A.md` §2) takes a prime p | n with ω(n) − 1 > p, with p^a the exact power of p in n, and
x_i = [n/p | i] + [p^a | i]. Then x is a primitive vector of W_n. For each q ≠ p, every unequal q-chord has an endpoint
in D = (n/p)ℤ, because the second term is constant along q-chords. Since |D| = p < ω(n) − 1, no DC certificate exists.
The smallest odd case is n = 15015 = 3·5·7·11·13; my tests stopped at n = 1155. I checked it independently by a full
chord enumeration (`check_labels_A.py`, `verify_D`) for n = 15015, 210 and 255255: primitive, in W_n, every unequal
q-chord touches D, and |D| is smaller than the number of primes q ≠ p. So Proposition 4 does not refute A2 along odd n.
What survives is DCW for n whose smallest prime is at least ω(n) − 1 (open). Theorem 5 below covers a narrower
class unconditionally.

## 5. Even n: the certificate type fails

**Proposition 3.** For n = 6, no x has a DC certificate. [written proof, awaiting audit]
*Proof.* The chord for p = 2 joins positions at distance 3, a diameter of the 6-cycle. Each open side contains two
consecutive positions. The chord for p = 3 joins positions at cyclic distance 2. They are not on one side, so the
chord either shares an endpoint with the diameter or crosses it. ∎

For n = 12, 480 of the 14160 primitive W_n vectors with entries < 4 have no DC certificate, for example
(0,0,0,1,0,1,0,1,0,0,0,2) [computational]. Richer sign-type certificates also fail at n = 12. These are "anchors" (a
globally guessed comparison sign(x_s − x_{s+β}) = σ₀ with, per prime, a comparison of the same length at a start
≡ s mod n/p with a different sign). With up to two anchors plus direct chords, 48 of these 14160 still fail, e.g.
(3,2,3,1,3,1,3,1,3,2,3,0). Laminar two-arc witnesses with comparisons of length ≤ 11 also fail on 48 [computational,
ad hoc]. This agrees with `all-counts.md`, which needs signed sums for even n. So for even n neither A2 nor its
refutation is touched by this wave.

Outside W_n, DC certificates can fail even for odd n (T6: the constant vector with one spike at n = 15). The outside-W
grammar is therefore needed.

## 6. Other attempts this wave (recorded, no result)

- *Laminar two-arc witnesses* (two equal-length comparisons per prime at starts ≡ mod n/p with different signs, plus a
  link chord, everything laminar). This gives a grammar of size poly(n) · 2^r. It covered all 2-letter words for n = 10, 12, 15
  and random/W tests at odd n up to 105, but failed for even n with more letters (n = 6, 3 letters: 36 failures; n = 12,
  3 letters: 912 failures with lengths ≤ 2, 120 with lengths ≤ 5) [computational, ad hoc]. Superseded by DC, which is
  simpler.
- *Single anchor without direct chords.* For n = pq and x ∈ W, a non-realisable anchor exists for every β ≢ 0 mod p, q.
  Proof sketch: write x = a + b with a q-periodic and b p-periodic, α(r) = a_r − a_{r+β}, γ(j) = b_j − b_{j+β}. A good
  anchor needs some α-value in [−max γ, −min γ] and some γ-value in [−max α, −min α]. Failure of both forces
  max α > −min γ, −min α > max γ, max γ > −min α: a contradiction. The realisable version (disjoint, non-crossing
  equal-length chords) fails on 180 vectors of W_15 with entries < 6, all of which have DC certificates.

## 7. Limitations

- Theorems 1, 2 and Propositions 3, 4 were audited by D. Theorem 2 relies on `odd-hierarchy.md`, which has its own
  passed audit (`odd-hierarchy-audit.md`; an earlier version of this line understated that).
- DCW (odd) is supported only by bounded tests. The adversarial families are my own choice. No structural reason for
  it is known, beyond the n = pq anchor argument (a different certificate).
- Nothing here bears on even n.

## 8. Next lemma

(Superseded: DCW (odd) is false, §4a. Open: DCW when the smallest prime of n is at least ω(n) − 1.)
**DCW (odd).** For odd n and every x ∈ W_n ∩ ℕⁿ that is not invariant under any shift n/p (p | n prime), there are
chords {i_p < k_p}, one per p, with k_p − i_p ≡ 0 (mod n/p) and x_{i_p} ≠ x_{k_p}, pairwise vertex-disjoint and
non-crossing on the n-cycle.

A proof refutes A2 along odd n (Proposition 4). A counterexample family with growing ω(n) and no certificate of any
bounded-memory type would be the first concrete handle for a lower bound. The even-n analogue needs a certificate type
with signed sums (`all-counts.md` §§3–4), with an n^{O(1)} parametrisation of the sum supports.

Test command: `python3 round7/scripts/check_size_A.py` (about 47 s).

## 9. Theorem 5: polynomial size when the prime factors are large (added 2026-12-28) [written proof, awaiting audit]

**Density lemma.** Let x ∈ W_n with x ∉ V_p. Put E_p = {i : x_i ≠ x_{i+n/p}} and
D_p = #{k ∈ ℤ_n : some prime q ≠ p dividing n divides k} = n(1 − ∏_{q|n, q≠p}(1 − 1/q)) ≤ n Σ_{q≠p} 1/q.
Then every D_p cyclically consecutive positions contain a point of E_p.

*Proof.* Write x = Σ_q v_q with v_q ∈ V_q. Then g = x − σ^{n/p}x = Σ_{q≠p}(v_q − σ^{n/p}v_q), and each summand is
again σ^{n/q}-invariant. A σ^{n/q}-invariant vector has its discrete Fourier transform supported on the frequencies k
with q | k. So ĝ is supported on F = {k : q | k for some q ≠ p}, and |F| = D_p. Here g ≠ 0 since x ∉ V_p. If g vanished
on positions i₀, …, i₀ + D_p − 1, then Σ_{k∈F} ĝ(k) ω^{ki} = 0 for those i. The matrix (ω^{ki}) with i in the window
and k ∈ F is a Vandermonde matrix in the distinct nodes ω^k, times an invertible diagonal matrix. So ĝ = 0, which is
a contradiction. ∎

**Theorem 5.** If Σ_{p|n} (n/p + D_p) ≤ n, in particular if ω(n)·Σ_{p|n} 1/p ≤ 1, then every primitive x ∈ W_n has a
DC certificate. Hence (Proposition 4) K_n has a CFG with n^{3+o(1)} rules.

*Proof.* List the primes p₁, …, p_r. Put pos₁ = 0. Let i_t be the first point of E_{p_t} that is ≥ pos_t; by the
density lemma, i_t ≤ pos_t + D_{p_t} − 1. Use the chord {i_t, i_t + n/p_t} and put pos_{t+1} = i_t + n/p_t + 1. By
induction, i_t + n/p_t ≤ Σ_{s≤t}(D_{p_s} + n/p_s) − 1 ≤ n − 1, so all chords are linear chords inside 0..n−1. Their
intervals are pairwise disjoint, so they are compatible, and each is unequal with length n/p_t. The bound
D_p ≤ n Σ_{q≠p} 1/q gives Σ_p(n/p + D_p) ≤ n ω(n) Σ_p 1/p. ∎

*Scope.* For example, take n a product of r distinct primes, all larger than r². Then ω(n) = r → ∞ and
ω(n)·Σ 1/p < 1. Along such sequences A2 is false. The condition forces every prime factor to be at least ω(n), so it
is consistent with D's counterexample, which needs a prime below ω(n) − 1. It does not touch the labels target.
Tests T7 (density lemma: the longest E_p-free run is below D_p in every case) and T8 (the greedy certificate is valid
for n = 667, 47027, 15341) are in `check_size_A.py`.
