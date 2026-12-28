# Fold moves against F_dbl, O1 and the length-27 near-squares (Agent B, wave 6)

Date: 2026-12-28 (UTC, wave 6 started 17:02). Status: Proposition F, Corollary VC′, Proposition O1
[written proof, awaiting audit]; coverage numbers [computational]. **No result** in the sense of prompt §1.

Fold move = a CF language of rotations made from one reflection nest (chords a b^y … a b^y or run chords), with a
bounded number of mismatched chords compared by nested arcs (Lemma VC, `uniform-chords-B.md`, audited by D), or
with dominance on an axis (Lemma DA*, `frontier-B.md`), possibly intersected with a regular language.

## 1. Proposition F: C's family F_dbl is covered by an audited fold grammar [written proof]

F_dbl (`uniform-moves-C.md` §2): w(j,L,D,E) = ∏_{i∈ℤ_N} a^{r_i} b, N = 6j, r_i = L + D·[i ≡ 0 mod 2j] + E·[i ≡ 1 mod 3j],
D ≠ E positive. Let σ swap the letters. σ(w) is a gap word with gap vector r.

**Proposition F.** For all j ≥ 1, L ≥ 0 and D ≠ E ≥ 1, σ(w(j,L,D,E)) has a rotation in L(G_R) (G_R of
`check_prime-chords-B.py`, soundness audited in `audit-uniform-chords-B.md`). Hence the CFL σ(Cyc(L(G_R))) satisfies
**F_dbl ⊆ σ(Cyc L(G_R)) ⊆ Q**. This answers C's sandwich question positively: F_dbl is not an obstruction to Q being CF.

*Proof.* Write S_D = {0, 2j, 4j} (value L+D), S_E = {1, 3j+1} (value L+E), all other positions L. By Cor. VC it
suffices to give an axis with r ∈ {3, 5} mismatched chords, two of them consecutive in the chord order with
unequal |difference|; G_R then generates the corresponding rotation (r ≤ 7, centre and far gap optional).
- j ≥ 3, axis c = 3 (centre between positions 1 and 2). Chords in order: {2,1} (L vs L+E: |·| = E, since 2 ∉ S for
  j ≥ 2), {3,0} (L vs L+D: D, since 3 ∉ S), and the chords through 2j, 4j, 3j+1, whose partners 3 − 2j ≡ 4j + 3,
  3 − 4j ≡ 2j + 3, 2 − 3j ≡ 3j + 2 are not in S for j ≥ 3 (4j + 3 < 6j; 2j + 3 = 3j + 1 only for j = 2; 3j + 2 ∉ S).
  So r = 5 and the first two chords (consecutive) have |D| = E ≠ D.
- j = 2 (N = 12), axis c = 6: chords from the centre 3: {4,2} (D), {5,1} (E), {6,0} (D), {7,11} (E), {8,10} (D);
  fixed points 3, 9 (value L). r = 5, chords 1 and 2 consecutive with D ≠ E.
- j = 1 (N = 6, r = (L+D, L+E, L+D, L, L+D+E, L)), axis c = 3: chords {2,1}: |D − E|, {3,0}: D, {4,5}: D + E. r = 3;
  the consecutive chords {3,0}, {4,5} have D ≠ D + E. ∎

Check: `round8/scripts/check_fdbl-cover-B.py` (2 s): C_r predicate on 1,680 words (j ≤ 13, L ≤ 3, D ≠ E ≤ 8): 0
missed; Earley membership of a rotation in L(G_R) for 16 words (j ≤ 4): 16/16; the axes c = 3 (j = 3..200) and
c = 6 (j = 2) have the stated chord pattern.

Theorem U (audited) says F_dbl escapes count equations, one-chord-∩-regular, regular and finite moves. Proposition F
shows that **one fold move with five mismatched chords** covers it. So the move classes of Theorem U are not the
right ones for a non-CF proof; fold moves must be included.

## 2. Corollary VC′ (composite mismatch counts) [written proof]

**Cor. VC′.** Suppose an axis of the run (or gap) vector has exactly r mismatched chords, two of them with different
|D|. If x has a period with k = n/d ≥ 2, then k | r, k ≤ r/2 and k divides #a(w) and #b(w). So if for every prime
q | r with 2q ≤ r, q ∤ gcd(#a, #b), the word is primitive.
*Proof.* By Lemma VC each value class has size divisible by k; two non-empty classes give k ≤ r/2; w = z^k gives
k | #a, #b. A prime factor q of k satisfies q | r, 2q ≤ 2k ≤ r. ∎
For r ≤ 7 this is one fold grammar (r counted in the nonterminal) intersected with a regular language
(#a, #b mod 2, 3), so it is a uniform CF move. Comparing two chords with ≤ 4 chords of runs ≤ 3 between them keeps it
CF (the chords between carry finite information through the excess arc).

**Near-squares.** The six length-27 Lyndon words that escaped the wave-5 battery (all X b^k X b^{k+1}) are certified
by VC′ (r = 4 with n odd, or r = 2 with ≤ 4 short chords between). Brute force (`check_frontier-B.py sound 30`):
68,154 periodic words ≤ 30, none accepted by the extended battery. Frontier with VC′ (`check_frontier-B.py lyndon 27 27`, 208 s): **0 escapes among all 4,971,008 Lyndon words of
length 27**; so the extended battery certifies every primitive binary word of length ≤ 27 (lengths 28, 29: registry).
This is a cover of the six words, not of the infinite near-square family; a general near-square X b^k X b^{k+1}
has no reason to carry a short reflection.

## 3. Proposition O1: no fold move covers the two-lattice block words [written proof]

Let A = pℤ ∪ Rℤ ⊆ ℤ_n, n = pR, gcd(p,R) = 1, and x ∈ {α, β}^{ℤ_n} with x_i = α iff i ∈ A (α ≠ β). (The block
image of u(p,R); C's and A2's "two-lattice" family.)

**Proposition O1.** (i) For every axis c ≠ 0 the number of mismatched chords is ≥ min(p,R) − 1, with equality for
c ∈ pℤ∖{0} (if p < R); all mismatched chords have |D| = |α − β|. The axis c = 0 has none. (ii) If p, R ≥ 9, no axis
admits dominance (in either orientation) on the gap vector.

*Proof.* Let P = pℤ, T = Rℤ, ρ(i) = c − i. |P| = R, |T| = p, P ∩ T = {0}, |A| = p + R − 1. The mismatched chords
are counted by |A ∖ ρ(A)|.
(i) If p | c and R ∤ c: ρ(P) = P, ρ(T) ∩ T = ∅ and ρ(T) ∩ P is one point, T ∩ ρ(P) = {0}; so A ∩ ρ(A) = P and
|A ∖ ρ(A)| = p − 1. Symmetrically R | c gives R − 1. If p ∤ c and R ∤ c: ρ(P) ∩ P = ∅ = ρ(T) ∩ T, and ρ(P) ∩ T,
ρ(T) ∩ P are single points (CRT), so |A ∩ ρ(A)| ≤ 2 and |A ∖ ρ(A)| ≥ p + R − 3 ≥ min(p,R) − 1.
(ii) In all four sign cases dominance on axis c ≠ 0 means ρ(A ∩ I) ⊆ A for one of the two half-arcs I (|I| ≥ (n − 2)/2):
for α > β with x_i ≥ x_{c−i} on H, i ∈ H and ρ(i) ∈ A force i ∈ A, i.e. ρ(A ∩ ρ(H)) ⊆ A; the other cases are the
same with H or with the complement exchanged, and A ∩ I ⊆ ρ⁻¹(A) is the same condition after renaming. A half-arc
contains ≥ (R − 3)/2 multiples of p and ≥ (p − 3)/2 multiples of R. If p ∤ c, R ∤ c then |ρ(A) ∩ A| ≤ 2 < (R − 3)/2.
If p | c then ρ(T) meets A in at most one point, but |T ∩ I| ≥ (p − 3)/2 ≥ 3. Same for R | c. ∎

Check: `round8/scripts/check_O1-barrier-B.py 31` (20 s): all 277 coprime pairs 2 ≤ p < R ≤ 31: min r = min(p,R) − 1
exactly; dominance axes occur only for p ∈ {2, 3}.

**Consequence (barrier for fold moves).** A fold move with at most M mismatched chords (any CF comparison
scheme on them, any regular side condition) cannot accept x once min(p,R) > M + 1, since every axis has more
mismatched chords; dominance moves never accept x (p, R ≥ 9); on the run vector of the block word the odd axes pair
a-runs (length 1) with b-runs (≥ 2) and the signs alternate along each side, so no dominance there either, and all
n chords are mismatched. What remains is the full class count on one axis, i.e. "r = |A ∖ ρ(A)| is not divisible
by any k = n/d" with r unbounded, which is the fixed-cut gcd test (not CF, builder2). Two fold nests at once cross.
So **every move of the fold type (bounded mismatches, dominance, or their regular intersections) misses O1 for large
p, R**, and so does every move type of Theorem U (two-valued blocks with all runs b^α, b^β: the factor counts of
bounded factors are those of a word in which α, β only enter through the run lengths, and for α, β above the factor
bound the counts are the letter counts of u times constants — I have not written this part out; it is an
assessment, not part of the proposition).

This is a barrier for fold-type moves, not a proof that no CFL L has O1 ⊆ L ⊆ Q.

## 4. Addendum (wave 7): the binary family U is covered; what is left of O1

**Proposition U2 [written proof].** For all coprime p, R ≥ 2 the binary word u(p,R) = 1_{pℤ∪Rℤ} (a at A, b
elsewhere) lies in L_aa := {w : the cyclic count of the factor aa is 2} ∩ NonSquare, and L_aa ⊆ Q is CF.
*Proof.* c_aa counts i with i, i+1 ∈ A. Both in pℤ or both in Rℤ is impossible; i ≡ 0 (p), i ≡ −1 (R) has exactly
one solution, i ≡ −1 (p), i ≡ 0 (R) exactly one, and they differ. So c_aa = 2. u is primitive, so not a square.
Soundness of L_aa: if w = z^k then k | c_aa = 2, so k = 2 and w is a square. L_aa is a regular language intersected
with the CF language NonSquare. ∎ (Check: all 902 coprime pairs p < 40, R < 60.)
So the binary u(p,R), which escaped the fold battery for p ≥ 11, are covered by a (CE ∩ CH)-type move. For each
fixed α the block images are covered the same way (factor a b^α a b^α a instead of aa). The open part of O1 is the
block images with α and β **both unbounded**: there the "exactly two equal adjacent large blocks" condition
quantifies over all blocks, bounded factor counts only see n and |A| (for α, β above the factor length), and fold
moves fail by Proposition O1.

**Sandwich question O1 (for A2, C, D).** Is there a CFL L with {h_{α,β}(u(p,R)) : p, R coprime, α ≠ β} ⊆ L ⊆ Q, where
h_{α,β}(a) = a b^α, h_{α,β}(b) = a b^β? A "no" would prove Q not CF. Known to fail for this family: fold moves
(Prop. O1), and, as an assessment, count equations and NonPow_q ∩ regular.
