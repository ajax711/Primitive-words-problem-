# hfamily-C: the family H made precise, Theorem V proved, and why near-squares cannot carry a pumping proof

Date: 2026-12-28, C waves 11–12 (17:40 UTC on). Status per section. **No result** for the conjecture.
Scripts: `round8/scripts/check_hfamily-C.py` (stdlib), `round8/scripts/check_hfamily-C.c` (letter-level WFC on one word).
Split with A3: A3 works on the positive side for H (a CF sandwich), and C on the negative side. §3 is the main negative-side
finding: **the two-pump forcing statement is false as stated**, and so is every square-producing forcing argument on H.

## 1. The family H [definition + lemmas with proofs]

Parameters: L, D ≥ 1 (run lengths), k ≥ 1 (context length), m (half length, 3 | m).

- **Binary core.** x = A p 01 s B p 10 s C ∈ {0,1}^m with |p| = |s| = k, and x′ = A p 10 s B p 01 s C (the two
  context-preserving swaps: the pair 01 at site 1 and the pair 10 at site 2 trade places). v = x x′ ∈ {0,1}^Q, Q = 2m.
- **Genericity (G1).** v is primitive and not anti-periodic: there is no c with v_{j+c} = 1 − v_j for all j.
- **Block code (constant length).** h(0) = a^L b a^{L+D} b, h(1) = a^{L+D} b a^L b, block length B = 2L + D + 2,
  w = h(v), n = QB. The run vector is u = (L + D v_j, L + D(1 − v_j))_{j ∈ ℤ_Q}.
- H_bin = {x x′} (all parameters, G1). H(L, D) = h(H_bin).

The near-square shape x ≠ x′ (differing only at the two sites) was meant for a square-producing pumping argument.
§3 shows that this purpose fails. Theorem V below does not use the near-square shape at all: it holds for random
block-coded words in general.

**Lemma H1 (primitivity).** w is primitive iff (G1) holds. More generally, exponent(h(v)) = exponent(v) whenever v is
not anti-periodic.
*Proof.* w = ∏ a^{u_i} b with all u_i ≥ 1, so exponent(w) = exponent(u). If u has an even period 2d, then v has
period d, and conversely. If u has an odd period 2c + 1, then comparing u_{2j} = L + D v_j with
u_{2j+2c+1} = L + D(1 − v_{j+c}) gives v_{j+c} = 1 − v_j for all j. So the minimal period of u is twice that of v. ∎

**Lemma H2 (short counts, block level).** If |f| ≤ L, the cyclic count c_f(w) is ≡ 0 (mod Q).
*Proof.* b's are at least L apart, so f contains at most one b. If f = a^t: every block has one run L and one run
L + D, so c_f = Q[(L − t + 1) + (L + D − t + 1)]. If f = a^s b a^t (s + t + 1 ≤ L): every b has ≥ L a's on each side,
so c_f = 2Q. ∎

**Lemma H2′ (short counts, binary level).** If |f| ≤ k + 1, then c_f(v) is even.
*Proof.* Both half boundaries read …C|A…, so crossing windows come in equal pairs. A window of length ≤ k + 1 that
meets a swapped pair lies inside p·(pair)·s. The site-1 windows of x are the site-2 windows of x′, and vice versa.
All other windows of x and x′ coincide. ∎

Check: `python3 round8/scripts/check_hfamily-C.py 10 12 3 150 1` reports H1 exponent 1, H2 True, H2′ True, and the
pump-target exponents 2 and 3 used in §2.

## 2. Theorem V ([audited] by D in audit-hfamily-C.md, with one repair)

*Audit note.* My dominance step below is vacuous: "+ at i is − at t − i" holds for every word, so it says nothing about the
orientation of chords. D repaired it using Lemma B's half-arc distribution (audit-hfamily-C.md). The rest of the proof
stands.

**Move types** (each move is a language ⊆ Q):
- (CE) subsets of {w : Σ_{|f|≤K} λ_f c_f(w) = ±1}, or of {w : the counts c_f(w) ≤ R (|f| ≤ K) have gcd coprime to |w|}.
  This includes CE_strict(K) of wfc-C.
- (NP) NonPow_p ∩ R, with R regular and p prime.
- (RG) regular.
- (FIN) finite.
- (WFC) WFC(W, R) at letter level or at token level (tokens a^r b).
- (BF) bounded folds: a letter- or token-level reflection with between 1 and r₀ mismatched chords, with any extra
  condition. Also dominance folds: a reflection whose mismatches all have one orientation.

**Theorem V.** Let 𝓜 be a finite set of moves of these types. Let s bound the DFA sizes and put ℓ = s!. Choose
- L ≥ max(s, K, 2W + 1),
- D a positive multiple of ℓ,
- k ≥ 1.

For x uniform (A, B, C, p, s i.i.d. uniform bits of fixed proportional lengths), the probability that the block-aligned
word h(x x′) satisfies (G1) and lies in no move of 𝓜 tends to 1 as m → ∞ (3 | m). In particular ∪𝓜 misses a word
of H(L, D).

*Proof.*

**(CE).** By H2, every count with |f| ≤ K ≤ L is ≡ 0 (mod Q). So no integer combination equals ±1. Once Q > R, no count
is ≤ R, so the small-count gcd is undefined (no certificate).

**(RG).** Assume w ∈ R. For a DFA with ≤ s states, the state reached after a^x from any state depends only on
x mod ℓ once x ≥ s. Every run of w is L or L + D, and changing a run between these two values keeps every run ≥ s
and the same mod ℓ, so membership in R is unchanged. So w″ = h(0^Q) = (a^L b a^{L+D} b)^Q ∈ R. This word is not
primitive, which contradicts R ⊆ Q.

**(NP).** Assume w ∈ NonPow_p ∩ R. Take p′ ∈ {2, 3}, p′ ≠ p, and d = Q/p′ ≥ 3. Put v′ = (1 0^{d−1})^{p′}. Then v′ has
exponent exactly p′, and it is not anti-periodic because it has fewer ones than zeros. By H1, w′ = h(v′) has exponent
exactly p′, so it is a p′-th power and not a p-th power. As in (RG), w′ ∈ R. So w′ ∈ (NonPow_p ∩ R) ∖ Q, which
contradicts soundness. (Check: the script prints exponents 2 and 3 for these targets.)

**(FIN).** Take m large.

**(WFC), (BF).** Two lemmas.

*Lemma A (locality).* Letter level, 2W + 1 ≤ B: write the position as i = jB + o. The window w_{i−W..i+W} lies in
blocks j − 1, j, j + 1, so it is a function of o and v_{j+[−1,1]}. For an axis t, write t − o = κ_o B + o′. Then the
mirrored window w_{t−i−W..t−i+W} is a function of o′ and v_{κ_o−j+[−1,1]}. So the window pattern of the comparisons
at i is Φ_{t,o}(v_{j+[−1,1]}, v_{κ_o−j+[−1,1]}). Token level is the same with radius ρ = ⌈W/2⌉ + 1 blocks and
o ∈ {0, 1}.

*Lemma B (anti-diagonal richness).* Fix ρ ≥ 1. There is c = c(ρ) > 0 such that, with probability
≥ 1 − Q·4^{2ρ+1}·exp(−c m), the following holds: for every κ ∈ ℤ_Q and every α, β ∈ {0,1}^{2ρ+1},
#{j ∈ ℤ_Q : v_{j+[−ρ,ρ]} = α, v_{κ−j+[−ρ,ρ]} = β} ≥ c·m.
*Proof.*
- Let y_j = x_{j mod m}. Then v = y except at the 4 swapped positions of the second half (both halves start with A
  and end with C).
- Fix κ and put κ′ = κ mod m. For j in the arc J = (κ′/2 + ρ, κ′/2 + m/2 − ρ) of ℤ_m, the forward index window
  j + [−ρ, ρ] lies in (κ′/2, κ′/2 + m/2), and the backward window κ′ − j + [−ρ, ρ] lies in the complementary arc.
  So they are disjoint.
- Take j ∈ J in steps of 2ρ + 1. Drop the O(k + ρ) values whose windows touch p, s or the swapped pairs (the
  repeated or fixed bits).
- The remaining N ≥ m/(2(2ρ+1)) − O(k + ρ) values read pairwise disjoint sets of i.i.d. uniform bits. So the events
  {windows = (α, β)} are independent with probability 4^{−(2ρ+1)} each.
- Chernoff gives fewer than N·4^{−(2ρ+1)}/2 successes with probability ≤ exp(−N·4^{−(2ρ+1)}/8). Take a union bound
  over κ and (α, β). ∎

*Conclusion.* Assume the event of Lemma B holds and c·m > max(R, r₀). Let t be an axis and P a non-zero window pattern
with c_P(t) > 0. Then c_P(t) = Σ_o #{j : Φ_{t,o}(…) = P}. Some o and some (α, β) give Φ_{t,o}(α, β) = P, so
c_P(t) ≥ #{j : windows = (α, β) at κ_o} ≥ c·m > R. This gives:
- **(WFC)** fails: no pattern count is ≤ R.
- The number of mismatched chords is either 0 or ≥ c·m > r₀, so **(BF)** fails.
- A + at i is a − at t − i, so both orientations occur whenever any mismatch does, and **dominance** fails.

Finally, (G1) holds with probability → 1 (anti-periodicity or a period forces Θ(m) bit equalities). ∎

Numbers (L = 10, D = 12):
- Letter level, m = 150 (n = 10,200): minimum nonzero pattern count over all axes 48 for W = 1 and W = 2, no
  certificate. At m = 24 and m = 40, certificates exist (counts 2–3); m = 60 already has none. The threshold is
  far below the lemma's constant.
- Lemma B at m = 1500: minimum 4 over all κ, α, β, against a mean of 47. This is consistent with the lemma's
  worst-case arc count m/(6·64).

So Theorem V is now a proof (formerly a sketch). The concentration step works because the constant-length code makes
every pattern count a sum of anti-diagonal window statistics of v. The earlier code a^{L+Dv} b had random positions,
and the proof did not go through for it.

## 3. The two-pump forcing statement is false; consequences for the negative side [written proof]

The statement under test (coordinator, wave 2): *for every CFL L with H ⊆ L, some word of H has a derivation with two
pumpable pairs at corresponding positions of both halves at both swap sites that can be removed together, producing a
square in L.*

**Prop. RT (red team).** The statement is false. More generally: let F ⊆ Q be any family, P a finite set of primes,
and 𝒜 any argument scheme of this form: "for every CFL L ⊇ F, some word of L obtained from a word of F by the
operations of 𝒜 is a non-primitive word whose exponent is divisible by a prime of P". If some CFL L_P satisfies
F ⊆ L_P ⊆ ∩_{p∈P} NonPow_p, then 𝒜 is invalid.
*Proof.* Apply 𝒜 to L = L_P. The output word is in L_P, so it is not a p-th power for any p ∈ P. But 𝒜 says its
exponent is divisible by some p ∈ P, a contradiction. For H and P = {2}, take L_P = NonSq. NonSq is CF and contains H,
because H ⊆ Q ⊆ NonSq. Every square-producing forcing argument (two-pump, generalised Ogden with markings at both
sites, interchange, Bader–Moura) would therefore prove that NonSq is not CF. ∎

**Corollary RT1.** Any valid forcing argument must, for each L, output a power whose prime is chosen *adaptively*.
- Against L = NonPow_p it must output a power with exponent coprime to p, for every prime p.
- Against any CF superset of F inside NonSq ∩ NonCube it must output a power with a prime ≥ 5.
- So if F has a CF superset inside ∩_{p ≤ P₀} NonPow_p for every P₀, no argument with a bounded prime set works.
  The output primes must be unbounded along F. This is the brief's "two primes at once", sharpened to "unboundedly
  many primes, chosen by the grammar".

**Corollary RT2 (H is not a negative-side witness for iteration-type arguments).** *(D's audit: what is proved is
only that square-producing arguments are excluded, not every non-CF proof through H.)* Iteration operations act on H words.
For an argument to succeed, the outputs would have to include odd-exponent powers. A word of H has random content x
(G1, Lemma B), and an iteration lemma alters only boundedly many places, so it cannot make the word close to an odd
power. The only non-primitive words reachable by repairing the two sites are squares, and Prop. RT excludes those.
[The step "cannot make it close to an odd power" is an assessment, not a proof: iterated pumps can insert long blocks.
The square half is a proof.] H keeps its role as an obstruction to the known positive move types (Theorem V). A
non-CF proof cannot run through H.

**What a negative-side family must look like (derived from RT1).** Words close to p-th powers for many primes p
at once, such as u^N with N having many prime factors, perturbed by count-preserving swaps on a mark set S ⊆ ℤ_N.
Repairing marks can then reach a p-th power for several p, and the grammar decides which. This is exactly the F_dbl
shape (marks on 2jℤ ∪ (1 + 3jℤ)), and every such lattice family met so far has a CF sandwich (wfc-C, o1star-even-D).
The gap is double:
- (i) a bounded number of pumps repairs O(1) marks, while the lattice families need Θ(j) marks changed (Theorem U's DFA
  argument changed all runs at once). A CFG offers this only through many disjoint pumpable subtrees, whose
  positions and contents the argument does not control.
- (ii) every lattice family with a bounded number of lattices has CRT-unique local configurations, which WFC sees
  (§4b of wfc-C).

I know of no family that avoids (ii) while staying near many powers.

## 4. Negative-side map after Prop. RT (wave 13)

**4.1 The standard iteration tools are dead for every family, not just H.** RESULTS_INDEX §4 and §5.3 (earlier rounds)
record two facts:
- Q satisfies the conclusions of the pumping lemma, Ogden's lemma and Bader–Moura. Ogden holds within fixed run
  structures, audited.
- Q satisfies the conclusion of the Ogden–Ross–Winklmann interchange lemma, with a constant fraction.

An argument of the form "every CFL L ⊇ F satisfying lemma X contains a non-primitive word" is refuted by L = Q itself,
since Q ⊇ F satisfies X and contains no non-primitive word. So "generalised Ogden with markings at both sites in both
halves", "the interchange lemma for H words of one length" and "Bader–Moura" cannot work as stated, whatever the
family. Prop. RT gives a second, independent reason in the case of H.

**4.2 Prop. FW (approximate Fine–Wilf) [written proof].** Let n = p₁p₂g with p₁ ≠ p₂ primes. Let y₁ have period
n/p₁ and y₂ have period n/p₂, with d_H(y₁, y₂) ≤ e. Then some z with period g has d_H(y₁, z) ≤ e·min(p₁, p₂).
Consequently, if d_H(w, y₁) ≤ e₁ and d_H(w, y₂) ≤ e₂, then w is within e₁ + (e₁ + e₂)·min(p₁, p₂) substitutions of a
(p₁p₂)-th power.
*Proof.* Split ℤ_n into the g classes r + gℤ_n, each ≅ ℤ_{p₁p₂} ≅ ℤ_{p₁} × ℤ_{p₂} (CRT). On a class, y₁ depends only on
the ℤ_{p₂}-coordinate and y₂ only on the ℤ_{p₁}-coordinate. Suppose y₁ takes two values on the class, in columns b₁
and b₂. Then every one of the p₁ rows disagrees with y₂ in column b₁ or in column b₂, so the class contains ≥ p₁
disagreements. At most e/p₁ classes contain ≥ p₁ disagreements. On the other classes y₁ is constant. Redefine y₁ to be
constant on each bad class, at a cost of ≤ p₁p₂ substitutions per class. This gives the bound e·p₂; the symmetric
argument gives e·p₁. ∎
Use: suppose a length-preserving forcing operation that changes ≤ e letters must reach both a p₁-th and a p₂-th power
from the same word, which happens when one word must serve against L ⊆ NonPow_{p₁} and against L′ ⊆ NonPow_{p₂}. Then
that word is O(e·p)-close to a p₁p₂-th power. So it is a lattice/near-power word with a *bounded* number of copies,
which is the fixed-slice regime: marked slices are coverable (marked-slices-C), Q ∩ (a(ab⁺)⁺)^m is CF for
m = p^a q^b (twoprime-D, Theorem T), and the unmarked core is L6. Length-changing operations such as pumping are not
covered by FW. I have no analogue for cyclic edit distance.

**4.3 Near-6th-powers with count-preserving defects [computational].** F6: w = y₀…y₅ with y_i = z′ for i ∈ S = {0, 1}
and y_i = z otherwise. Here z′ is z with the two context-preserving swaps, so all short counts are ≡ 0 (mod 6) and
CE_strict fails. S is invariant under neither +2 nor +3, so w is primitive. Results against WFC(1,6) (4 random z each):
covered 4/4 at |z| = 40 and 80, 3/4 at |z| = 160, 1/4 at |z| = 240. The Theorem V argument transfers (Lemma B with
period |z|). For a forcing argument, F6 is the smallest shape consistent with Prop. RT:
- against NonSq the output must be a pure cube, e.g. S → {0, 2, 4} (three copies changed, six sites);
- against NonCube it must be a pure square, e.g. S → {0, 1, 3, 4} (two copies, four sites);
- a 6th power is excluded in both cases.
Pump deletion and duplication cannot turn z into z′ inside a copy while keeping copy lengths aligned. So even this
shape needs a non-pumping operation. Script: scratch (f6.py), parameters as stated.

**4.4 Summary for the negative side.**
- Every tool I can name is excluded: iteration and interchange (4.1), any argument whose outputs come from a bounded
  prime set on a family with a CF superset inside the matching NonPow intersection (Prop. RT), and Hamming-local
  operations away from near-power words (4.2).
- A valid proof needs an operation that is not an iteration property of CFLs, and the grammar has to choose its
  output prime.
- I have not found such an operation. **Apart from the bounded-slice route F₃₀ (4.5), the negative side has no live
  route from this session.** H stays an
  obstruction to all known positive move types (Theorem V), so the positive side needs a move outside those types:
  A3's "count equation folded into the non-square pairing" is the natural candidate.

**4.5 The only standard negative route left is the bounded slice F₃₀, and its two-valued part is covered
[computational, exhaustive].**
- F_m = Q ∩ (a⁺b)^m is a bounded language. By Ginsburg–Spanier it is CF iff its exponent set
  E_m = {r ∈ ℕ_{≥1}^m : r not invariant under the shifts m/p} is a finite union of stratified linear sets.
  A non-CF F_m proves Q non-CF (RESULTS_INDEX: m = 30 is the first open case).
- This is a characterisation, not an iteration lemma, so neither 4.1 nor Prop. RT applies to it.

Test of the two-valued points of E₃₀. Two families of stratified linear sets ⊆ E₃₀ are used:
- (a) **Triples.** Three pairwise disjoint, non-crossing chords {i, j}, one inside a class of each prime 2, 3, 5,
  each carrying a fixed strict inequality. Periods e_i + e_j and e_j: supports are the chords, so the set is
  stratified, and the in-class strict chord excludes V_p.
- (b) **Block-rainbow sign matchings.** The positions are cut into blocks of length 2, 6, 10 or 30 (any rotation),
  and each block is matched as a rainbow (nested chords). Each chord carries either "equal" (period e_i + e_j) or a
  strict inequality. Such a set avoids V_p iff the equal/strict system on the class quotient mod 30/p is infeasible:
  a strict self-loop, or a directed cycle after contracting the equalities. (For a perfect matching, a feasible
  class assignment gives a point of V_p inside the set.)

Every binary primitive necklace of length 30 (35,790,267 of them) has a certificate of type (a) or (b):
- 1320 have no (a)-triple (sparse and lattice-like vectors such as ones at {9, 14, 19, 24, 28, 29});
- all 1320 are covered by (b).

Both families depend only on the order pattern and use bounded constants. So every point of E₃₀ with at most two
distinct values lies in a fixed finite union of stratified linear sets inside E₃₀. Random checks: 10⁶ random
3-valued and 4-valued vectors, and 2·10⁶ structured vectors from V₂ + V₃ + V₅ with distinct scales, are all covered
(almost all by (a)). Consequence: a Ginsburg–Spanier non-CF proof for F₃₀ has to use points with ≥ 3 distinct run
values that are not near-generic. Script: `round8/scripts/check_f30-binary-C.c` (15 s).

*Addendum (3-valued lifts).* I lifted each of the 1320 binary vectors without an (a)-triple by raising one or two
coordinates to a third value: 1,761,116 primitive lifts. Of these, 73 (19 distinct up to repetition) have neither (a)
nor (b). They are of two types:
- I: values {1,2} on one 3-coset, 0 elsewhere;
- II: (01)^15 with one coordinate raised to 2.
In a non-crossing *perfect* matching every chord joins positions of opposite parity, which blocks the equality chains
these vectors need. With *partial* matchings (free points impose nothing on V_p) all 19 are certified at once. One
example, for 000000000100000000020000000001: chords 1-16 2-5 3-4 7-15 8-9 10-14 17-18 19-29 20-25 21-24 22-23 26-27.
Checked by hand: 19-29 is a strict in-class loop mod 10. Mod 15 the strict chord 29→19 becomes a loop after the
equalities are contracted, and mod 6 all classes merge.
Script `round8/scripts/check_f30-partial-C.c`. Assessment: the evidence favours "F₃₀ is CF", consistent with
Kászonyi–Katsura and the m ≤ 24 computations. If so, the bounded-slice route closes at 30. Larger m (210) would remain
open.
