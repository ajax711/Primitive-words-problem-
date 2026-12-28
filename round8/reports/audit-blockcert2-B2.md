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

## Addendum 3 (23:02 UTC): B2 waves 4–6, Lemma Z′ (§12) and §10.1

**Lemma Z′ as stated in §12: incorrect; correct after a one-block repair.**
*Failing step.* Step 4's last sentence, "the boundary blocks enter only through the finitely many truncated intervals
at 0, ⌊c/2⌋ and c − 1, which modify P and Q", together with the definition of boundary blocks. The truncated run of the
cut block (the block containing c − 1) gives a partial interval I^R = [0, ρ) near t = 0, ρ = c − (K′d + a) ≤ E. The full
interval I^L_0 = [a, a + E) of block 0 overlaps it whenever a < ρ, and block 0 is not boundary under §12's definition
when a > 0 (its run and its mirror avoid 0, ⌊c/2⌋, c − 1). Then x_0 changes the product over [0, a + E), so F is not a
function of (c, boundary bits, N).
*Counterexample* (`check_audit_lemmaZp_D2.py 0 1`): G = ℤ₂, e = 2, p = 1, E = 2, d = 8, a = 1, c = 51, m = 7:
x = (1,0,0,0,0,0,1) and x′ = (0,0,0,0,0,0,1) have the same boundary blocks and bits (block 6 contains c − 1 = 50) and
N = 0, but different F (for the random g of that run). In all: 320 conflicts in 68 736 (word, cut) tests.
*Repair.* Add block 0's bit to the boundary data (keep N as stated, so pairs of block 0 with full intervals are still
counted). At the centre no extra block is needed (the neighbours' intervals are ≈ d ≥ 4E away from the truncated
ones). With the repair: `check_audit_lemmaZp_D2.py 2 s` for s = 1, 2, 3: 0 conflicts in 3 × 68 736 tests. This is what
B2's earlier checks did ("boundary bits into the key" with block 0 included, as in §8.2's β), so the checks were
right and the written statement dropped block 0. Steps 1–3 and the rest of step 4 (periodicity, interval geometry,
invisibility of isolated runs, the telescoping F = P (hB^{−1})^N Q) are correct. Downstream (MP) and §11 are
unaffected: the boundary data stay bounded (one more block).

**§10.1 (canonical family constant on a background-1 alphabet): correct with a constant repair.** A zero-run mirrored
fully onto ones or onto another zero-run removes f ≡ 0 (mod o) pairs, so at good cuts N_pre ≡ ⌊c/2⌋ and
N_suf ≡ ⌊(n − c)/2⌋ (mod o) for every filling. But D ≥ 8f only guarantees that some residue mod D is good; to find a good
c with prescribed ⌊c/2⌋ mod o one needs the good residues to contain 2o consecutive values (or to meet every class mod
2o). Taking D larger (e.g. D ≥ 8f·k + 2o with k the number of excluded clusters) fixes this; the super-blocks are
designed by B2, so this is free. §10.2 and §11 are experiments/assessment; not audited.

## Addendum 4 (23:04 UTC): B2 wave 7, §13

- **13.1 (free-end ∃-cuts trivial): [audited] correct.** Blocks starting with u ∈ E (ending with u′ ∈ E′, m ≥ 2) put every
  φ(z) in E·Σ*, Σ*·E·Σ* or E·Σ*·E′.
- **Lemma NN (no fully neutral alphabet when γ ≠ 0): [audited] correct.** With g(a,b) = g₀₀ + aα + bβ + abγ, the second
  difference in X (X₀ vs X₁) and in Z (resp. Y) kills the α and β terms and leaves γ·Σ_{t+j=u} Δ_t Δ_j = γ·[x^u]Δ², with
  u = d − 1 − s ∈ [0, d − 1] from Z and u = 2d − 1 − s ∈ [d, 2d − 1] from Y (the index constraints s + t < d, resp. ≥ d,
  coincide with 0 ≤ j ≤ d − 1). The top coefficient [x^{2q}]Δ² = Δ_q² = 1, so γ = 0. The non-abelian remark holds for
  every abelian homomorphic image. Check: `check_audit_NN_D2.py 2 6` and `check_audit_NN_D2.py 3 4` (all g over ℤ₂, ℤ₃, all pairs, d ≤ 6
  resp. 4): no neutral pair whenever γ ≠ 0.
- The "Meaning" paragraph (alphabet-alone designs cannot settle the offset lemma; reduction to (MP)) is an assessment
  built on NN and Prop RC; the implication "full neutrality fails ⇒ some offset carries a genuine group fold" is
  plausible but not proved in the report. Not audited. The 13.1 experiment is computational.

## Addendum 5 (23:26 UTC): B2 wave 9, §15

- **Lemma W (weak certificates suffice for the paper's §2): [audited] correct**, with one wording fix: the counting
  step needs m large (dm|B|^{⌈m/2⌉} < |B|^{m−rK}), not "d large". Maximality turns ans(z′) ⊇ ans(z*) into equality; Lemma 4
  needs |S| ≤ rK ≤ ω(m). (W′_K) implies (W_K) (a z′ dominating a maximal z is maximal). So Prop RC and Lemma NN, which
  concern all positives, indeed do not obstruct the §2 method.
- **Prop SN: [audited] correct.** Neutrality rules out support–support pairs (a + u ≤ 2s − 2 < d); every full support
  (resp. mirrored support) inside [0, ⌊c/2⌋) is a contiguous factor α (resp. β, letters in descending order), constant on
  B; only the centre is partial. Unlike Lemma Z′, nothing interacts near t = 0: the block containing c − 1 has its full
  support inside the prefix ((c − 1) mod d ≥ 2s − 1), and its mirrored support lies at t ∈ [s, d), disjoint from block 0's
  support [0, s). So even the block at c − 1 need not be fixed.
- **Corollary SN: correct with a constant fix.** Pieces shorter than 4d (Prop SN assumes c ≥ 4d) need all their ≤ 5
  blocks fixed, and a piece starting inside a support needs its first block; a safe bound is 5k + 2 rather than 4k + 2.
  Immaterial for the argument (any bound depending only on k works).
- §15.3 (MP-weak, the L_odd design) is an open statement plus an example; not audited.

*Check.* `check_audit_SN_D2.py 20 4`: random transformation-monoid folds (3–4 states), d = 16, s = 4, m = 10, 374 000
(fold, neutral cut) tests keyed by c and the centre-window blocks only: 0 conflicts; control (two blocks from different
α/β classes): 39 111 conflicts.

## Addendum 6 (23:47 UTC): B2 wave 12, §19 Prop SN′

**Prop SN′: [audited] correct**, and the dependence is narrower than stated. Pigeonhole on the complement of W gives a
C-fibre of ≥ 2^{v−ηd} blocks; for (c − 1) mod d = ρ ∉ W + W, a W-position t = Kd + j is paired with residue ρ − j ∉ W, so the
W-letters of each block form one contiguous factor α_{i,ρ}(V_K) (and the mirrored ones β_{i,ρ}(V_K), descending), and
a class of (α, β) over i ≤ r, ρ ∈ S has ≥ 2 members under the stated inequality. At t = 0 nothing is partial: the block
containing c − 1 has its whole W-part in the prefix (ρ ∉ W), and its mirrored W-part lies at t ∈ [ρ − v + 1, ρ], disjoint
from block 0's W-part [0, v) because ρ ∉ W + W = [0, 2v − 2]. So only the centre window matters (no Lemma Z′-type
interaction). The "Consequence" (Lemma W + subset-stable Theorem 3 + SN′ reduce Q ∉ Bool(OCL ∪ F) to (MP-weak, joint))
is a correct implication; (MP-weak, joint) itself is open.

*Check.* `check_audit_SNprime_D2.py 30 3` (random common part C, W = [0, 6), S = [11, 15], d = 16, random
transformation-monoid folds, keys = c and the centre-window blocks only): 173 600 tests, 0 conflicts; control (two
classes) 13 246 conflicts.
