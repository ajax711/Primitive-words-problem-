# Wave 8: derived-sequence folds give CF sandwiches for T and F2; forcing (A9-2) fails for both (Agent A, Round 8)

Date: 2026-12-28, 13:03–13:25 UTC. Status: Lemma DF, Props. 1–3 [written proof, awaiting audit]; checks [computational].
**No result** for the conjecture. This is a kill: the forcing route A9-2 is dead for the two families it was meant for.

## 0. Summary

The forcing lemma (A9-2) needed a family X (two-spike T, or the two-lattice family F2) such that *every* CFG G with
X ⊆ L(G) ⊆ Q has fractional node boundaries. Forcing plus Lemma SA / Theorem R would make L(G) finite, so forcing for X
implies that **no** CF language L with X ⊆ L ⊆ Q exists. Below are CF languages L with X ⊆ L ⊆ Q for X = T and X = F2.
So forcing is false for both. The tool is Lemma D of `infinite-ambiguity/round6/reports/cl5refute.md` (a power v^k has
every reflection mismatch set divisible by k), applied not to the word but to an equivariant *derived sequence*
(one number per long b-run or per interval between long runs). Two lattices with distinguishable marks have a
derived sequence that is a Christoffel word, hence a palindrome up to one adjacent pair.

## 1. The tool

Cyclic words; w ∈ {a,b}^N. A *long run* is a maximal cyclic b-run of length ≥ 2. If w contains a and a long run, write
its cyclic decomposition R_0 I_0 R_1 I_1 ⋯ R_{q−1} I_{q−1} (long runs R_j, intervals I_j ∈ a(a+ba)*). Derived sequences
over Z_q: s_j = |I_j|_b (single b's in interval j) and ℓ_j = |R_j|.

**Lemma DF.** Let φ ∈ {s, ℓ}. If w = v^k with k ≥ 2, then k | q and φ_{j+q/k} = φ_j for all j. Hence if some reflection
j ↦ t − j of Z_q has mismatch set M = {j : φ_j ≠ φ_{t−j}} with |M| = 2 and M not of the form {j, j + q/2}, then w ∈ Q.

*Proof.* Let d = N/k. Rotation by d fixes w, maps maximal b-runs to maximal b-runs of the same length, hence permutes the
long runs preserving cyclic order and the intervals between them. The set S ⊆ Z_N of start positions of long runs is
invariant under +d, so every window [x, x+d) contains exactly |S|/k elements of S; thus k | q and the rotation shifts the
indices by δ = q/k, and φ_{j+δ} = φ_j. If j ∈ M then φ_{j+δ} = φ_j ≠ φ_{t−j} = φ_{t−j−δ}, so j + δ ∈ M. Hence M is a
union of orbits of j ↦ j + δ, each of size k. |M| = 2 forces k = 2 and M = {j, j + q/2}, which is excluded. ∎

(Lemma D itself is the case where the "derived sequence" is the word: if w = v^k then k divides every reflection mismatch
count |M_c(w)|.)

## 2. Four CF languages inside Q

- **L_F** = words of odd length N having a reflection c with |M_c(w)| ∈ {2, 4}. In Q: k divides |M_c| and N, so k is odd and divides 4. CF: for odd N every axis is realised as j ↦ N−1−j on a conjugate, so L_F = Odd ∩ cyc{u : u and u^R differ in 1 or 2 mirror pairs}; the inner language is linear CF.
- **L_s** = cyc(Lin_s), Lin_s = {I_0 R_1 I_1 ⋯ R_{q−1} I_{q−1} R_0 : q ≥ 3, |I_0|_b ≠ |I_{q−1}|_b, |I_j|_b = |I_{q−1−j}|_b for 0 < j < q−1−j}.
  In Q by Lemma DF (M = {0, q−1}, adjacent, q ≥ 3 so not antipodal). CF: an explicit grammar is in the script (an interval
  pair X ⋯ X' with equal b-counts is generated outside-in by F → aF | Fa | ba F ba | (inner) a; the unequal outer pair
  uses one extra unmatched ba on one side).
- **L_ℓ** = cyc(Lin_ℓ), Lin_ℓ = {R_0 I_0 R_1 ⋯ R_{q−1} I_{q−1} : q ≥ 3, |R_0| ≠ |R_{q−1}|, |R_j| = |R_{q−1−j}| inside, intervals free}. In Q and CF likewise.
- **L_2** = NonSq ∩ {exactly two long runs, cyclically}. In Q: k | q = 2 and squares are excluded. CF: NonSq is CF and the second set is regular.
CF languages are closed under cyclic shift (Oshiba 1972; Maslov 1973; recalled from memory, standard), and Q is closed under conjugation, so all four are CF subsets of Q.

## 3. The families

**Prop. 1 (T ⊆ L_F).** T: gap vector x = c·1 + 2e_s + e_{s+n/2} over Z_n, n even, c ≥ 0, word ∏(a b^{x_i}), all rotations.
*Proof.* A rotation of the word is z b z bb with z = (ab^c)^{n/2}; writing z = a y gives z = a y^R as well (y = b^c(ab^c)^{n/2−1}), so the
word is conjugate to u = a y b a y^R bb, of odd length N = n(c+1)+3. Index u as u_0 = a, u_1..u_l = y, u_{l+1} = b, u_{l+2} = a,
u_{l+3..2l+2} = y^R, u_{2l+3} = u_{2l+4} = b. The reflection j ↦ 2l+3−j matches y with y^R, fixes position 2l+4, and
mismatches exactly the pairs {l+1, l+2} and {0, 2l+3}: |M| = 4. ∎
(Exhaustive check: every a y b a y^R bb with |y| ≤ 18 is primitive.)

**Prop. 2 (F2 ⊆ L_s ∪ L_ℓ ∪ L_2).** F2: x = 1_A + c·1_B, A = a + (n/p)Z, B = b + (n/q)Z, p ≠ q primes dividing n, c ≥ 2.
*Proof.* F2 words are primitive (a rotation fixing w induces a block shift preserving the b-run lengths, hence A and B,
hence lies in (n/p)Z ∩ (n/q)Z = {0}). The long runs are exactly the B blocks (length c, or c+1 at A ∩ B); A∖B blocks give
single b's. pq | n; put N = n/(pq); A ∩ B is empty or one point (a coset of (n/p)Z ∩ (n/q)Z = {0}), and it is nonempty iff
a ≡ b (mod N).
(i) q = 2: two long runs, so w ∈ L_2.
(ii) q ≥ 3, A ∩ B ≠ ∅: ℓ = (c+1, c, …, c) up to rotation; the reflection j ↦ 1−j has M = {0, 1}, adjacent. So w ∈ L_ℓ.
(iii) q ≥ 3, A ∩ B = ∅: take b = 0 and θ = a/N ∉ ℤ. Interval j lies strictly between the B blocks jpN and (j+1)pN, so
s_j = #{m : jp < θ + qm < (j+1)p} = ⌈((j+1)p − θ)/q⌉ − ⌈(jp − θ)/q⌉ (no ties, θ ∉ ℤ). This is a mechanical word of slope
p/q with gcd(p, q) = 1 over one period, hence a conjugate of the Christoffel word of slope p/q, which has the form x P y
with P a palindrome and x ≠ y (Lothaire, *Algebraic Combinatorics on Words*, ch. 2; Berstel–Lauve–Reutenauer–Saliola 2008;
recalled from memory, not re-read in this wave). The reflection fixing P mismatches exactly the adjacent pair {x, y}. ∎

**Prop. 3 (forcing fails).** For X ∈ {T, F2} there is a CFG G with X ⊆ L(G) ⊆ Q and L(G) infinite; so no forcing lemma of
the form of A9-2 holds for X (with Theorem R it would make L(G) finite). The fold grammars have no node boundaries at fixed
fractions: fold nodes are nested intervals centred on an axis that the word chooses.

## 4. Evidence

`round8/scripts/check_derivedfold_A.py` (stdlib, 15 s): (1) all binary necklaces of length ≤ 20: members of the four
predicates (34616, 38557, 38869, 42421 necklaces) are all primitive; (2) the explicit grammars for Lin_s and Lin_ℓ agree with
the linear predicates on all 2^{≤15} words (868 and 1324 members, 0 mismatches); (3) 622 T words (n ≤ 30, c ≤ 4, rotations)
and 2616 random F2 words (n ≤ 210, all ordered pairs of primes of n, random a, b, c, random rotation) all lie in the union.

## 5. Consequences for track A

- A9-2 is dead for T and F2. The remaining candidates must defeat derived folds: for *every* equivariant derived sequence
  that a CFG can compare across a fold (regular tokenisation, one linear count per token), every reflection must have a
  mismatch set that is unbounded, or bounded but compatible with a power.
- Distinguishable marks are what made F2 easy: the relative position of two lattices is a Christoffel word. The next
  candidate (wave 9) is the **identical-mark two-lattice family** U2: x = 1_A + 1_B, A ∩ B = ∅, with N = n/(pq) ≥ 3 and
  2(a − b) ≢ 0 (mod N). There the types A/B are invisible locally; expected (checked in wave 9): the word has no reflection with a small mismatch
  set (an axis fixing A mismatches all of B, and conversely), and gaps encode types only modulo N.
