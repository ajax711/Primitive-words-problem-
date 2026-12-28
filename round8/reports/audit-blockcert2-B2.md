# Audit of blockcert2-B2 (B2 wave 1): Lemma R, Lemma T, path patterns, Prop M, Lemma SH, Theorem OC, Prop N

Date: 2026-12-28 (UTC). Auditor: D2 (not an author). Script: `round8/scripts/check_audit_B2_D2.py` (independent).

## Verdict

All requested items **[audited] correct**; Prop M and Theorem OC relative to the paper's Theorem 3 (not re-proved; the
paper's one-counter class allows zero tests and ε-moves, which Lemma SH's simulation uses). Nothing here closes the
conjecture; the open Excursion lemma (≈ B's offset reduction, ≈ A4's Lemma R′) carries the whole difficulty, and by
the logical map it implies Q not CF, so it is at least as hard as the conjecture.

- **Lemma R**: fillings with primitive image lie in Q ⊆ L. Correct.
- **Lemma T**: columns j ≠ s are constant, column s reads z; a period g = ad + b of φ(z) with b ≠ 0 would copy the constant
  column s + b onto column s; so d | g and z is fixed by rotation g/d (φ injective on equal-length blocks). Correct, also
  for d = 1. The consequence (two-block §7 = one-letter §7 for h⁻¹(L), CF by inverse homomorphism) follows.
- **Path patterns (T3)**: P_i − P_j = (m/q)·q·Σ_{l∈S} 1/q_l and the reduced denominator of Σ_{l∈S} 1/q_l is Π_{l∈S} q_l
  (the numerator is ≢ 0 mod each q_l), coprime to q; so the k + 1 positions are distinct mod m/q (hence mod m), each
  (P_{i−1}, P_i) blocks q_i, and q is unblocked. With Lemma T the power completions are exactly h(v)^q for v consistent
  with the prescribed letters (a composite exponent implies a prime one, and the blocked primes are excluded). Both
  directions of the stated criterion correct.
- **Prop M**: the paper's maximal-answer argument with the union of one certificate per positive answer
  (|I| ≤ rK ≤ ω(m)), the counting bound for a primitive filling, and Q ⊆ L₁ ⊆ L. Correct relative to Theorem 3.
- **Lemma SH**: during a maximal excursion the material ⊥U^k below the first pushed symbol is invisible and restored,
  so its effect is the finite relation E(q, τ, v), |v| ≤ c, computable by summarisation even with ε-moves; the
  one-counter automaton (zero test = top ⊥) copies U-level moves and replaces each excursion by a macro reading v.
  Runs correspond both ways; acceptance with k = 0 outside excursions. Correct.
- **Theorem OC**: (a) a Theorem-3 certificate for L^sh ⊆ L(P) of size ≤ K ≤ ω(m); (b) if L(P) = Q, Lemma 4 applied to
  that certificate gives a proper power in L^sh ⊆ Q. Correct relative to Theorem 3.
- **Prop N**: the grammar G_u on A_{i,j} (offsets mod r) generates a^ℓ from A_{i,j} iff A derives the length-ℓ factor of
  u^ω at offset i and j ≡ i + ℓ (induction on derivations); a finite unary language in CNF without unit/ε rules has no
  repeated useful nonterminal on a path, so depth ≤ N r² and length ≤ 2^{N r² − 1}. The prime step (J(u) ⊇ a₀ + tℕ, a
  prime p ≡ r₀ coprime to t, c r₀ ≡ a₀, witness (u^c)^{p−1}Y with one fixed block; mixed fillings primitive by Lemma T
  at prime p) re-checked. Correct.
- Logical map: (P) ⇒ §7 for every CF L ⊇ Q ⇒ Q not CF is correct (the second step is Lemma 4 with L = Q); note that
  (P) ⇒ Q not CF is also immediate, since Q contains no proper power.

## Checks [computational]

- `check_audit_B2_D2.py 3`: Lemma T, all X of length ≤ 4, all s, non-constant fillings 2 ≤ m ≤ 7: 23 520 cases, 0
  mismatches. Prop N's G_u against CYK on u^j (150 random CNF grammars, |u| ≤ 3, j ≤ 12): 1800 tests, 0 mismatches.
- Reproduced B2's scripts: `check_blockcert2-B2.py` (T1–T3 incl. m = 30030) ALL OK; `check_shallow-oc-B2.py 100 8 3 5`:
  51 100 words, 0 mismatches.
- §5 Remark P and the §4 profile are assessment/B-dependent and were not audited.

## Addendum (22:39 UTC): B2 wave 2, §8

- **8.1 (the literal offset-reduction lemma is false): [audited] correct.** S → xSy | ε is unambiguous, generates all
  even-length words, and its unique derivation has constituents [i, n − i) for all i ≤ n/2, i.e. boundaries in every
  residue class mod d, while membership on φ(B^m) is constant. The further sentence that the "modulo uniform
  constituents" form is *equivalent* to Theorem 3 for the list is an assessment (one direction is clear: such a
  derivation gives a bounded certificate); not audited.
- **Prop RC (single-cut rigidity, certificates ≥ ⌊j/2⌋): [audited] correct.** Cleaner argument: each position lies in
  exactly one mirror pair, so the two fillings with (x_k, x_{j−1−k}) = (1, 1) and (0, 1), equal elsewhere, have N differing
  by exactly 1; as o ≥ 2 one of them leaves F_ν, so a certificate must fix k or j − 1 − k for each of the ⌊j/2⌋ pairs
  (the centre of odd j is self-paired and excluded). B2's "set and flip" wording reaches the same conclusion.
- Lemma Z is a proof sketch with a check; not audited. The two-level experiment is computational.

## Addendum 2 (22:51 UTC): B2 wave 3, §9.1–9.2

**Lemma A, Theorem AP, Corollary AP, Corollary 9.2: [audited] correct** (9.2 relative to the paper's (7)). §9.3 is
stated as a written proof but is a reduction sketch; not audited. Scope: bounded concatenations of aperiodic
even-linear and regular pieces only; group kernels and unbounded nesting remain open; no bearing on closure beyond
the Bool(…) separation.

- Lemma A: in a finite monoid, x ∈ K and y ∈ M give xy ≤_R x with xy J x, hence xy R x (stability); dually yx L x. So amc
  and ac are both in R_a ∩ L_c, one H-class, which is trivial when M is aperiodic. Correct.
- Theorem AP: a window of length d meets the V-parts (V at the block end) in total exactly v letters in ≤ 2 intervals,
  and every block boundary is adjacent to a V-interval, so V-free stretches of each side stay inside one C-part; hence
  ≥ d − 2v C–C pairs in ≤ 5 intervals, one of length ≥ ℓ₁, of the form (C_i, C_{σ−i}). Goodness puts y₀ there and in the
  pairs near the centre (|u| ≥ 6d keeps them disjoint); then μ(fold u) = a·m·c = a·c by Lemma A, with a fixed by the
  first/last d letters and c by the 2d letters around the centre (≤ 7 blocks, ≤ 8 as stated). Goodness probability:
  on one side of σ/2 the pairs use distinct positions of C, so ≥ ℓ₁/(2ℓ₀) − 1 disjoint independent windows; union over
  O(d²) (σ, interval) choices. Correct.
- Corollary AP: cut positions are fixed letter positions (equal block lengths); fixed blocks keep every long aperiodic
  piece's determining windows, and y₀ lies in the common part for every filling; regular pieces read fixed partial
  blocks plus whole blocks with a common transformation. Correct; 10k + 2 is a safe count.
- Corollary 9.2: with v = ⌈2ηd⌉ + 1 (η small so that v < d/8 and 2^d e^{−Ω(d)} < |B₀|/2), a good C is shared by
  ≥ 2^{v−ηd−1} ≥ 2^{ηd} blocks; C contains the first half, so the EL colouring applies with T varying only in V; regular
  classes cost a bounded factor. On the resulting B: one-counter certificates ≤ K (subset stability), even-linear answers
  constant in m, CAT_AP certificates O(k); the paper's §2 argument then runs with the union of certificates. Correct.

*Checks [computational].* `check_audit_lemmaA_D2.py 6000 5`: transition monoids of random DFAs: 622 aperiodic, 0
violations of amc = ac on K; control: 340 of 4975 non-aperiodic monoids violate it (so the test is not vacuous).
B2's `check_aperiodic-fold-B2.py 15 24 3 2 7 9`: 48 000 tests, 0 conflicts.
