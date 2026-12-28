# Wave 10: the surviving family O1* (two lattices, identical marks, unbounded block values) (Agent A, Round 8)

Date: 2026-12-28, 17:10–17:16 UTC. Status: Prop. O* [written proof + computational check]; Theorem U* [written proof,
awaiting audit]; §4 [assessment]. **No result.**

## 1. The family

For 3 ≤ p < R with gcd(p, R) = 1 let M = pℤ ∪ Rℤ ⊆ ℤ_{pR} (|M| = p + R − 1) and, for α ≠ β ≥ 1,
  w(p, R, α, β) = ∏_{i ∈ ℤ_{pR}} a b^{x_i},  x_i = β if i ∈ M, x_i = α otherwise.
O1* is the set of these words (all rotations). B's O1 (frontier-B.md) is the case of bounded (α, β), which has a CF
sandwich (paritysign-A.md, Prop. O). With (α, β) unbounded the only local trace of the second lattice, the two adjacent
β-runs, is no longer visible to a finite automaton. w is primitive (a period preserves M, hence pℤ and Rℤ).

## 2. Fold profile

Token level (tokens a b^{x_i}; the same as the derived run sequence of Lemma DF, since every b-run is long when α, β ≥ 2).
For a reflection i ↦ c − i let r(c) be the number of mismatched chords.

**Prop. O*.** r(0) = 0; r(c) = p − 1 for c ∈ pℤ∖0; r(c) = R − 1 for c ∈ Rℤ∖0; r(c) = p + R − 3 otherwise.
*Proof.* M = −M, so r(c) = |M| − |M ∩ (M + c)|. For c ∉ M: i, i − c in the same lattice is impossible, and each of the two
mixed systems (i ∈ pℤ, i − c ∈ Rℤ) and (i ∈ Rℤ, i − c ∈ pℤ) has exactly one solution (CRT); the solutions i₁, i₂ are distinct
(i₁ = i₂ would lie in pℤ ∩ Rℤ = {0}, giving −c ∈ M, i.e. c ∈ M). So |M ∩ (M+c)| = 2.
For c ∈ pℤ∖0: every i ∈ pℤ has i − c ∈ pℤ (R elements); no i ∈ Rℤ∖0 has i − c ∈ M (i − c ∉ Rℤ as c ∉ Rℤ, and i − c ∈ pℤ
forces i ∈ pℤ ∩ Rℤ = 0). So |M ∩ (M + c)| = R. Symmetrically for c ∈ Rℤ∖0. ∎
(`round8/scripts/check_o1star_A.py`: all 148,160 triples (p, R, c), p < 30, R < 40: 0 deviations.)

Exponent information per axis (Lemma VC of uniform-chords-B.md / Lemma DF): for c ∈ pℤ∖0 the classes have sizes p − 1
(long-left), p − 1 (long-right) and R (long-long, the points of pℤ), so a period exponent k must divide gcd(p − 1, R);
for c ∈ Rℤ∖0, k | gcd(R − 1, p). Each single fold leaves a residue; the two folds c = p and c = R together leave
gcd(p − 1, R, R − 1, p) = 1. **O1* is certified by two folds, never by one**, and the residue of one fold is a gcd of two
unbounded counts, which a CFG cannot test (not semilinear).

## 3. Theorem U*: O1* defeats every move known so far

**Theorem U*.** Let 𝓜 be a finite set of languages, each ⊆ Q and each of one of the forms: (CE) a count equation
Σ λ_f c_f(w) = ±1 over factors of length ≤ k; NonPow_q ∩ R (q prime, R regular); R regular; finite; or (BF) a bounded
fold move: words having a reflection with between 1 and r₀ mismatched token chords (with any further condition; this
contains Lemma D/DF certificates, PS, and B's G_CA, G_R). Then ∪𝓜 misses a word of O1*.
*Proof.* Let s bound the DFA sizes, ℓ = s!, and take p > max(r₀ + 1, 3), R > p with R ≡ 1 (mod p) (so gcd(p, R) = 1; e.g. R = p + 1), α ≥ max(k, s), α ≡ 0 (mod pℓ), β = α + pℓ, and w = w(p, R, α, β)
longer than every finite move.
(BF): every reflection has r ∈ {0} ∪ [p − 1, ∞) by Prop. O*, and p − 1 > r₀.
(CE): runs have length ≥ k, so a factor of length ≤ k contains at most one a. Its cyclic count is pR (factors b^s a b^t)
or Σ_i (x_i − t + 1) = pR(α − t + 1) + (p + R − 1)(β − α) (factors b^t). As p | pR and p | p + R − 1 (R ≡ 1), every count
is ≡ 0 mod p, so Σ λ_f c_f ≢ ±1.
(RG, CH): for a DFA with ≤ s states, the state reached after b^x from any state depends only on x mod ℓ once x ≥ s. All
runs have length ≥ s and α ≡ β (mod ℓ), so changing any run between α and β keeps membership in R. Let
w_p = image of 1_{pℤ} (change the runs at Rℤ∖0 to α) = (a b^β (a b^α)^{p−1})^R, a proper R-th power, and
w_R = image of 1_{Rℤ} = (a b^β (a b^α)^{R−1})^p, a proper p-th power. Both are in R. For NonPow_q ∩ R: q cannot divide both
R and p, so w_p or w_R lies in NonPow_q ∩ R, contradicting soundness unless w ∉ that move. ∎

So O1* is to the current certificate classes what F_dbl was meant to be: it beats count equations, every NonPow_q ∩ R,
regular moves and every bounded fold (including PS, which killed F_dbl).

## 4. The sandwich question for O1* [assessment]

*Is there a CFL L with O1* ⊆ L ⊆ Q?* A "no" proves Q not CF (same quantifier structure as C's question for F_dbl).
What a "yes" needs: certificates that, on one stack, combine information from two different reflections (c ∈ pℤ and
c ∈ Rℤ), or test a gcd of two unbounded counts, or locate the two adjacent β-runs (which needs comparing unbounded run
lengths twice per run). What a "no" needs: a forcing statement for arbitrary CFGs. Linear-CFL certificates (all folds,
skewed folds) pump only along one spine; a barrier for finite unions of cyclic closures of linear CFLs looks provable from
the linear pumping lemma with the targets w_p, w_R and is the next intermediate goal; general CFGs remain the open step,
exactly as for every earlier family. I have no route that closes it.

## 5. A second survivor: binary U2 (offset lattices) [Prop. U2 proved; barrier part proof sketch]

U2: n = pqN (p ≠ q primes ≥ 5, N ≥ 3), A = (n/p)ℤ, B = r + (n/q)ℤ with 2r ≢ 0 (mod N) (so A ∩ B = ∅ and no reflection
preserves both), binary word u_i = b iff i ∈ A ∪ B. Marks are single b's; the clean part is the unbounded a-gaps.

**Prop. U2.** Every reflection ρ of ℤ_n has at least min(p, q) − 2 mismatched chords.
*Proof.* |M ∩ ρM| ≤ |A ∩ ρA| + |B ∩ ρB| + |A ∩ ρB| + |B ∩ ρA|. A ∩ ρA is A or ∅ (cosets of one subgroup), likewise for B,
and not both are full (no common symmetry axis since 2r ≢ 0 mod N = gcd(n/p, n/q)); cosets of subgroups of coprime orders
meet in ≤ 1 point. So |M ∩ ρM| ≤ max(p, q) + 2 and r = |M| − |M ∩ ρM| ≥ min(p, q) − 2. ∎
(Check: 269 random instances, p, q < 30, N ≤ 9: minimum over axes always ≥ min(p, q); script in tmp, not committed.)

*Barrier (sketch).* Bounded folds miss U2 for min(p, q) > r₀ + 2 (Prop. U2); derived folds coincide with the token fold
(tokens a^g b). For (CE) choose N ≡ 0 mod (p + q) and all gaps ≥ k: every short-factor count is a combination of p + q and
n. For (RG, CH) choose r ≡ 0 (mod ℓ) and N ≡ 0 (mod ℓ): all gaps are ≡ 0 mod ℓ, so a DFA cannot tell a gap from one
enlarged by multiples of ℓ; enlarging gaps gives words with any gap sequence ≥ the original, in particular periodic ones
with exponent 2 or with exponent the odd part of p + q (both divide the mark count p + q; p + q is even and, for suitable
p, q, not a power of 2), and one of these escapes NonPow_{q'}. Written in full this is Theorem U* for U2; I have not
written the details.

So the frontier of track A consists of O1* and U2: two lattices whose marks look alike to a finite automaton, with an
unbounded clean part. Both need information from two reflections (or a gcd of two counts) at once.
