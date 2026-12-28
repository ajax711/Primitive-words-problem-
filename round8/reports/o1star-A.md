# Wave 10: the surviving family O1* (two lattices, identical marks, unbounded block values) (Agent A, Round 8)

Date: 2026-12-28, 17:10–17:35 UTC. Status: Prop. O* [written proof + computational check]; Theorem U* [written proof,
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
mixed systems (i ∈ pℤ, i − c ∈ Rℤ) and (i ∈ Rℤ, i − c ∈ pℤ) has exactly one solution (CRT); the solutions are distinct
(their difference ≡ c mod p and ≡ −c mod R would force ... both to be 0, i.e. c ∈ pℤ ∩ Rℤ = 0). So |M ∩ (M+c)| = 2.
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
*Proof.* Let s bound the DFA sizes, ℓ = s!, and take p > max(r₀ + 1, 3) prime, R a prime with R ≡ 1 (mod p) (Dirichlet;
any R > p with R ≡ 1 mod p and gcd(R, p) = 1 suffices), α ≥ max(k, s), α ≡ 0 (mod pℓ), β = α + pℓ, and w = w(p, R, α, β)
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
