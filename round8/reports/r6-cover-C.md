# r6-cover-C: Q ∩ (a(ab⁺)⁺)⁶ is context-free (the R6 Cover Lemma, proved)

Date: 2026-12-28 (C wave 1). Status: **[written proof, awaiting audit]**. This is a **barrier**, not a closure:
it shows that the first unbounded regular slice on which two primes interact, R6, is *not* a non-CF witness.
It does not decide whether Q is CF.

Script: `round8/scripts/check_r6-cover-C.py` (standard library; about 30 seconds with defaults).
Exploratory SAT scripts (need `python-sat`, not committed as checks): described in §6.

## 0. Summary

R6 = D⁶ with D = a(ab⁺)⁺. For w = z₀⋯z₅ ∈ R6 (blocks z_i ∈ D, indices mod 6):

- [proved earlier, `round6/reports/r8_slice.md` Thm B1] w ∈ Q ⟺ ¬(z_S = z_{S+3} ∀S) ∧ ¬(z_S = z_{S+2} ∀S).
- `R4/reports/r6.md` §3 reduced "Q ∩ R6 is CF" to a Cover Lemma, proved there only for equal block lengths
  and checked by computer for blocks of length ≤ 5.

This report:
1. rewrites the nested certificates N(S,±2) of r6.md as one inequality between a longest common prefix
   and a longest common suffix (Lemma 1, checked against r6.md's definitions on 7.5 M tuples);
2. replaces r6.md's count certificate by the **length** certificate ℓ ∉ V₂ ∪ V₃ (CF by an inverse
   rational transduction of K₆ = Q ∩ (ab*)⁶; no "transfer to word-valued blocks" is needed);
3. **proves the Cover Lemma for all block lengths** (Theorem 2), by three short extremal arguments;
4. concludes **Theorem 3: Q ∩ R6 is context-free.**

Consequence for the track (assessment): a non-CF proof cannot live on R6, nor (by the same proof) on any
slice D′⁶ where D′ is a regular "marked block" set with a unique cyclic block marker. Two primes on an
unbounded marked slice are not enough; the next candidate is three primes (R30), see §7.

## 1. Notation and the certificate inequality

For words x, y: lcp(x,y) = length of the longest common prefix, lcs(x,y) = length of the longest common
suffix (both ≤ min(|x|,|y|)). ℓ_S = |z_S|, ℓ = (ℓ₀,…,ℓ₅).
V₃ = {v : v_S = v_{S+3} ∀S} (shift-3 invariant), V₂ = {v : v_S = v_{S+2} ∀S}.

**Definition (N-certificates).**
- N(S,+2): lcp(z_S, z_{S+3}) + lcs(z_S, z_{S+2}) < ℓ_S.
- N(S,−2): lcp(z_S, z_{S−2}) + lcs(z_S, z_{S+3}) < ℓ_S.

**Lemma 1.** N(S,+2) holds iff the pattern N(S,+2) of r6.md §1 holds (slack 0), and likewise for N(S,−2).

*Proof.* In r6.md, StartMis(S,X) is the set of left-aligned mismatch offsets of z_S against X, plus |X| if
|X| < |S|; so min StartMis(S,X) = lcp(z_S,X) whenever StartMis ≠ ∅, and StartMis = ∅ iff z_S is a prefix
of X (then lcp = ℓ_S). EndMis(S,X) is the set of right-aligned mismatch offsets (in z_S coordinates), plus
|S|−|X|−1 if |X| < |S|; so max EndMis(S,X) = ℓ_S − 1 − lcs(z_S,X) when nonempty, and EndMis = ∅ iff z_S is a
suffix of X (lcs = ℓ_S). Pattern N(S,+2) of r6.md says StartMis(S,S+3), EndMis(S,S+2) ≠ ∅ and
min StartMis ≤ max EndMis, i.e. lcp(z_S,z_{S+3}) ≤ ℓ_S − 1 − lcs(z_S,z_{S+2}). If one set is empty the
corresponding lcp or lcs equals ℓ_S and the inequality fails as well. Same for N(S,−2). ∎
[computational: `check_r6-cover-C.py` part 1 compares both definitions on all 7,526,610 primitive tuples
with blocks of length ≤ 3 over {a,b}, and part 2 on all 832,046 R6 words of length ≤ 30: 0 differences.]

**Soundness.** N(S,+2) forces z_S ≠ z_{S+3} (else lcp = ℓ_S) and z_S ≠ z_{S+2} (else lcs = ℓ_S), so w is
neither a square nor a cube, hence primitive by Thm B1. Same for N(S,−2). If ℓ ∉ V₂ ∪ V₃ then some
z_S ≠ z_{S+3} and some z_j ≠ z_{j+2} (different lengths), so again w ∈ Q.

## 2. The Cover Lemma

Write the negation of the certificates in usable form. For each S:

- (A_S) := ¬N(S,+2): z_S and z_{S+2} share a suffix of length ≥ ℓ_S − lcp(z_S,z_{S+3}).
- (B_S) := ¬N(S,−2): z_S and z_{S−2} share a prefix of length ≥ ℓ_S − lcs(z_S,z_{S+3}).

**Theorem 2 (Cover Lemma).** Let z₀,…,z₅ be nonempty words over a two-letter alphabet, not a square
pattern and not a cube pattern. If ℓ ∈ V₂ ∪ V₃, then some N(S,+2) or N(S,−2) holds.

The binary alphabet is used only in Lemma 2.3 (a column with three entries has an odd one out).

### 2.1 Equal-length square partners propagate (ℓ ∈ V₃)

**Lemma 2.1.** Assume ℓ ∈ V₃, the tuple is not a square pattern, and (A_S), (B_S) hold for all S. Then
ℓ₀ = ℓ₁ = ℓ₂ (all six lengths equal), all three square pairs {S, S+3} differ, and there are a, b such
that for every S: lcp(z_S,z_{S+3}) = a and lcs(z_S,z_{S+3}) = b.

*Proof.* Pairs π ∈ {0,1,2} = {S, S+3}; both members have length L_π. For a differing pair let M_π ⊆ [0,L_π)
be its mismatch set (well defined, equal lengths), a_π = min M_π = lcp, b_π = L_π − 1 − max M_π = lcs.

(i) *π differs ⇒ π+1 differs and a_{π+1} = a_π.* Take S ∈ π. (B_S) and (B_{S+3}) say that z_S[0, L_π − b_π)
is a prefix of z_{S−2} = z_{S+4} and z_{S+3}[0, L_π − b_π) is a prefix of z_{S+1}. The blocks z_{S+1}, z_{S+4}
form pair π+1 (equal lengths). On [0, L_π − b_π) they are copies of z_{S+3}, z_S, so their mismatches there
are exactly M_π (which lies in [a_π, L_π − b_π)). Hence pair π+1 differs and a_{π+1} = min M_{π+1} = a_π.

By (i) and non-squareness all three pairs differ, with a common a. (The same argument read through
reversal, or step (ii) below, gives a common b; we only need a.)

(ii) *L_{π+2} ≥ L_π.* (A_S) and (A_{S+3}): z_S[a, L_π) is a suffix of z_{S+2}, and z_{S+3}[a, L_π) is a suffix of
z_{S+5}. The pair π+2 = {S+2, S+5} has equal lengths L_{π+2}, so these two suffixes sit at the same
positions, shifted by δ = L_{π+2} − L_π. The mismatch of pair π at position a therefore appears in pair π+2
at position a + δ. Since min M_{π+2} = a, we get a ≤ a + δ, i.e. δ ≥ 0.

Applying (ii) along π → π+2 → π+4 = π+1 → π gives L₀ ≤ L₂ ≤ L₁ ≤ L₀, so all lengths are equal. Then the
suffix copies in (ii) are aligned (δ = 0) and carry the last mismatch, so b_{π+2} = b_π; with three pairs
this gives a common b. ∎

**Lemma 2.2 (equal lengths).** If all six lengths are equal, the tuple is not a square pattern, and (A_S),
(B_S) hold for all S, then it is a cube pattern.

*Proof.* By Lemma 2.1, lcp(z_S,z_{S+3}) = a and lcs(z_S,z_{S+3}) = b for all S, and a ≤ L − 1 − b. With
equal lengths, (A_S) says z_S and z_{S+2} agree on [a, L), and (B_{S+2}) says z_{S+2} and z_S agree on
[0, L − b). These cover [0, L) because a < L − b. So z_S = z_{S+2} for all S. ∎
(This is r6.md Lemma 3.1 with a shorter proof.)

**Corollary.** If ℓ ∈ V₃, the tuple is primitive, and no N-certificate holds, then by Lemma 2.1 all lengths
are equal and by Lemma 2.2 the tuple is a cube pattern: contradiction.

### 2.2 Equal-length cube partners (ℓ ∈ V₂ ∖ V₃)

Now ℓ₀ = ℓ₂ = ℓ₄ = E and ℓ₁ = ℓ₃ = ℓ₅ = O with E ≠ O. Rotating indices by one swaps the two classes and maps
the certificate family to itself (N(S,±2) ↦ N(S+1,±2)), and primitivity is rotation invariant, so assume
**E < O**, d := O − E ≥ 1. Square pairs are π₀ = (z₀, z₃), π₁ = (z₄, z₁), π₂ = (z₂, z₅); write e_π for the
even (short) member and o_π for the odd (long) member, p_π = lcp(e_π, o_π) ≤ E, s_π = lcs(e_π, o_π) ≤ E.
Indices π are mod 3.

**Lemma 2.3.** Assume E < O and that (A_T) holds for odd T and (B_S) holds for even S. Then
o₀ = o₁ = o₂ and e₀ = e₁ = e₂, i.e. the tuple is a cube pattern.

*Proof.* First rewrite the six hypotheses.
- (A_T), T odd: lcp(z_T, z_{T+3}) ≤ E, and z_{T+2} has length O, so (A_T) says z_T and z_{T+2} agree on
  [p, O) with p = lcp(z_T, z_{T+3}). For T = 1, 3, 5 this reads
  **(A) o_π[i] = o_{π−1}[i] for all i ≥ p_π** (π = π₁, π₀, π₂ respectively).
- (B_S), S even: z_{S−2} has length E, so (B_S) says z_S and z_{S−2} agree on [0, E − s) with
  s = lcs(z_S, z_{S+3}). For S = 0, 2, 4 this reads **(B) e_π[i] = e_{π+1}[i] for all i < E − s_π**.
- By definition: **(L)** e_π[i] = o_π[i] for i < p_π; **(R)** e_π[i] = o_π[i + d] for i ≥ E − s_π.

*Odd blocks.* Suppose some two odd blocks differ and let i₀ be the largest position where two of
o₀, o₁, o₂ differ. Then i₀ ≤ E − 1 (by (A) every odd mismatch between o_π and o_{π−1} is < p_π ≤ E), and at
every position > i₀ the three odd blocks agree. Choose π with o_π[i₀] ≠ o_{π−1}[i₀]; by (A), i₀ < p_π. With two
letters, o_{π+1}[i₀] equals o_π[i₀] or o_{π−1}[i₀].
- If o_{π+1}[i₀] = o_π[i₀], then o_{π−1}[i₀] ≠ o_{π+1}[i₀] = o_{(π−1)−1}[i₀], so i₀ < p_{π−1} by (A).
- If o_{π+1}[i₀] = o_{π−1}[i₀], then o_{π+1}[i₀] ≠ o_π[i₀], so i₀ < p_{π+1} by (A); rename π+1 as π.
In both cases we have π with o_π[i₀] ≠ o_{π−1}[i₀], i₀ < p_π and i₀ < p_{π−1}. Now:
1. By (L): e_π[i₀] = o_π[i₀] ≠ o_{π−1}[i₀] = e_{π−1}[i₀].
2. By (B) for π−1 (e_{π−1} = e_π on [0, E − s_{π−1})): i₀ ≥ E − s_{π−1}; so by (R) e_{π−1}[i₀] = o_{π−1}[i₀ + d].
3. i₀ + d ≤ O − 1 and i₀ + d > i₀, so o₀, o₁, o₂ agree at i₀ + d; call the letter c. So e_{π−1}[i₀] = c.
4. If i₀ ≥ E − s_π, then by (R) e_π[i₀] = o_π[i₀ + d] = c = e_{π−1}[i₀], contradicting 1. So i₀ < E − s_π and
   by (B) for π: e_{π+1}[i₀] = e_π[i₀] ≠ c.
5. Then e_{π+1}[i₀] ≠ e_{π+2}[i₀] (= e_{π−1}[i₀] = c), so by (B) for π+1: i₀ ≥ E − s_{π+1}, and by (R)
   e_{π+1}[i₀] = o_{π+1}[i₀ + d] = c. Contradiction with 4.
Hence o₀ = o₁ = o₂ =: o.

*Even blocks.* Suppose e_π[j] ≠ e_{π+1}[j] for some π, j. By (B) for π, j ≥ E − s_π, so e_π[j] = o[j + d] by (R).
If j ≥ E − s_{π+1}, then likewise e_{π+1}[j] = o[j + d] = e_π[j], a contradiction; so j < E − s_{π+1} and by (B)
for π+1, e_{π+2}[j] = e_{π+1}[j] ≠ e_π[j]. Then (B) for π+2 (e_{π+2} = e_{π+3} = e_π on [0, E − s_{π+2})) gives
j ≥ E − s_{π+2}, and (R) gives e_{π+2}[j] = o[j + d] = e_π[j]. Contradiction. So e₀ = e₁ = e₂. ∎

*Proof of Theorem 2.* If ℓ ∈ V₃ use the Corollary of §2.1. If ℓ ∈ V₂ ∖ V₃, then E ≠ O; after a rotation
E < O, and Lemma 2.3 shows that if all (A_T) (T odd) and (B_S) (S even) hold, the tuple is a cube pattern,
contradicting primitivity. So some N-certificate holds. ∎

Remark. Lemma 2.3 uses only six of the twelve conditions. A SAT unsat-core computation (§6) found exactly
the two cores {A₁,A₃,A₅,B₀,B₂,B₄} and {A₀,A₂,A₄,B₁,B₃,B₅} of size 6 for (E,O) = (4,7), which is what
suggested the proof.

## 3. Q ∩ R6 is context-free

**Theorem 3.** Q ∩ R6 is context-free.

*Proof.* Q ∩ R6 = C_ℓ ∪ ⋃_{S, ±} (Cyc(N_{S,±}) ∩ R6), where:

(a) C_ℓ = {w ∈ R6 : ℓ(w) ∉ V₂ ∪ V₃}. Let τ be the rational transduction that reads w ∈ R6 and outputs, for
each block z, the word a b^{|z|−1} (block starts are the cyclic occurrences of aa, r8_slice.md Lemma B; a
transducer guesses them and the regular set R6 checks the guess). Then
C_ℓ = R6 ∩ τ^{−1}(Q ∩ (ab*)⁶), because a b^{g₁}⋯a b^{g₆} is primitive iff (g_i) ∉ V₂ ∪ V₃. Q ∩ (ab*)⁶ is CF
(Kászonyi–Katsura, n = 2·3; also `infinite-ambiguity/round6/reports/all-counts.md` [audited] and the 464
stratified sets of `I_bounded.md` [audited]). CFLs are closed under inverse rational transductions and
intersection with regular sets, so C_ℓ is CF.

(b) N_{S,+} is the set of words w′ = z_{S+3} z_{S+4} z_{S+5} z_S z_{S+1} z_{S+2} (a block rotation of an R6 word)
with N(S,+2). In this order N(S,+2) holds iff there are t, u with t + u ≤ ℓ_S − 1 such that
[z_S[t] ≠ z_{S+3}[t], or t = |z_{S+3}| < ℓ_S] and [z_S[ℓ_S − 1 − u] ≠ z_{S+2}[|z_{S+2}| − 1 − u], or u = |z_{S+2}| < ℓ_S].
The first condition pairs the prefix z_{S+3}[0,t) (which starts the word) with z_S[0,t): a language
{x c r y : |x| = |y|} with r free, generated by X → σXσ | c·(anything). The second pairs the suffix of z_S
after position ℓ_S − 1 − u with the suffix of z_{S+2} (which ends the word): {e v m f y′ : |v| = |y′|},
generated by Y → σYσ | (anything)·f. The two arcs are consecutive (t ≤ ℓ_S − 1 − u), so their concatenation
with a free middle is CF. Mark the letters c, the position t, the position ℓ_S − 1 − u and f with marked
copies, intersect with the regular set that places them in blocks 1, 4, 4, 6 of a block-rotated R6 word
(and handles the length variants and the case where the two positions in z_S coincide, where the single
letter must differ from both partners), and erase the marks. N_{S,−} is symmetric (order
z_{S−2} z_{S−1} z_S z_{S+1} z_{S+2} z_{S+3}; first arc pairs the prefixes of z_{S−2} and z_S, second the suffixes of
z_S and z_{S+3}). This is the construction of r6.md §1, restated.

(c) Cyc preserves CF; a cyclic shift of a word of R6 that lies in R6 starts at a cyclic occurrence of aa,
i.e. at a block start, so Cyc(N_{S,±}) ∩ R6 is the set of block rotations of words of N_{S,±}, all of which
are primitive.

Soundness: every piece lies in Q (§1). Coverage: a primitive w ∈ R6 has ℓ ∉ V₂ ∪ V₃ (piece (a)) or,
by Theorem 2, some N(S,±2) (pieces (b)–(c)). A finite union of CFLs is CF. ∎

## 4. Evidence [computational]

`python3 round8/scripts/check_r6-cover-C.py 3 30 300000` (output in §8):
- part 1: all primitive 6-tuples of binary words of length ≤ 3: 7,526,610 tuples, 0 uncovered; Lemma 1's
  reformulation agrees with r6.md's definitions on every tuple;
- part 2: every word of R6 of length ≤ 30 (832,046 words, the same count as r8_slice.md): primitive ⟺ (ℓ ∉ V₂∪V₃ or some N), 0 mismatches;
- part 3: 300,000 random tuples forced into the hard length classes V₂ and V₃ (blocks = mutations of one
  base word, to make long common prefixes and suffixes likely): 0 uncovered.
SAT (exploratory, `python-sat`): no counterexample to Theorem 2 for any length vector in V₂ with block
lengths ≤ 12, or in V₃ with block lengths ≤ 9, without any count condition; with r6.md's count certificate,
none for any length vector with block lengths ≤ 9 (abstract) and ≤ 12 (blocks restricted to D).

## 5. Limitations

- Barrier only. Q ∩ R6 CF says nothing about Q.
- Theorem 3 relies on K₆ = Q ∩ (ab*)⁶ being CF (literature + audited repo proof) and on Thm B1 of
  r8_slice.md (written proof; a short proof: the cyclic aa-count of w ∈ R6 is 6, so a k-th power has k | 6 and
  its shift by |w|/k permutes block starts).
- The binary alphabet is used in Lemma 2.3 (odd one out). R6 is binary, so this is enough.
- Least trusted step: the case split at the start of the odd-block argument of Lemma 2.3 (choice of π with
  i₀ < p_π and i₀ < p_{π−1}); please audit it first.

## 6. How the proof was found (for the auditor)

`cover_sat.py` (SAT encoding: letters as variables, lcp/lcs as chains of equality selectors, ¬N as
disjunctions over the split point) and an unsat-core loop over selector literals for the twelve conditions.
These are exploratory and not part of the proof.

## 7. Next step (route C2)

Three primes on a marked unbounded slice: R30 = D³⁰, where w ∈ Q iff the block sequence is not invariant
under shifts 15, 10, 6. The question is whether a certificate family of three length-arcs (one per prime,
consecutive or nested after a block rotation) covers all primitive block patterns with periodic length
vectors. If some family of patterns cannot be covered by any well-nested arrangement, it is the first
candidate witness that uses three primes on an unbounded slice. If it can, the same reasoning probably gives
Q ∩ D^k CF for each fixed k, and the problem is again uniformity in k (agent A's target).

## 8. Script output

```
$ time python3 round8/scripts/check_r6-cover-C.py 3 30 300000
part1: block length <= 3: 7526610 primitive tuples, 0 uncovered
part2: R6 words of length <= 30: 832046 words, 0 primitivity/cover mismatches, 0 definition mismatches
part3: 293286 random primitive tuples with V2/V3 lengths, 0 uncovered
real	0m30.299s
```
