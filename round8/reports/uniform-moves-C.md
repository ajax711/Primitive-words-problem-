# uniform-moves-C: uniform certificate schemes for Q, and the family F_dbl

Date: 2026-12-28 (C wave 5, re-tasked by the coordinator: uniform certificate scheme, positive direction alongside B).
Status: §1 [definitions]; Theorem U **[audited]** by D (`audit-uniform-moves-C.md`), restated below without the (EX) clause as D recommends; §3 [assessment]. **No result.**

*Update, wave 7 (17:20 UTC):* the sandwich question for F_dbl is answered **yes**: F_dbl lies in B's CRrun fold CFL and in the windowed-fold-count move of `wfc-C.md`. F_dbl is not an obstruction. See `wfc-C.md`.
Script: `round8/scripts/check_fdbl-C.py` (standard library, about 1 s).

## 1. What "uniform" has to mean

A uniform scheme is a finite set of *moves* M₁, …, M_t, each a context-free language, such that
(soundness) every M_i ⊆ Q for **all** lengths at once, and (coverage) ∪ M_i ⊇ Q. A CFG for Q is the case t = 1, so
the question is only interesting for restricted move types. The natural move types from all rounds are:

- **(CE) count equations.** {w : Σ_f α_f c_f(w) = ±1}, where c_f is the cyclic occurrence count of a factor f,
  |f| ≤ k, and finitely many integer α_f are used. One counter, CF, sound: if w = z^e then e divides every c_f.
  This is the only natural move type I know that is sound for every n without any chord. It certifies all primes
  at once.
- **(CH) one chord ∩ regular.** NonPow_p ∩ R, R regular (the G_p grammars of `uniform.md`, times a DFA).
- **(RG) regular.** For example R_{q,k} (some ≤ k-factor count ≢ 0 mod q).
- **(EX) exposed chords.** Any CFL over Σ × marks that exposes ≥ 2 chords for different primes, letter- or
  block-level. Its projection is **finite** by Theorem R of `l6.md` (two spans at fixed fractions 1/2 and 1/3 force
  every stratified period to vanish: a support-≤2 period P with span₁(P) = |P|/2 has P_u = P_v, and then
  span₂(P) ∈ {0, |P|/2, |P|} ≠ |P|/3).

A *chord move is never uniformly sound on its own*: NonPow_p contains q-th powers for every other prime q. In a
uniform scheme a chord move must be intersected with something that refutes all other primes of an arbitrary n,
and with regular or one-counter means that is possible only through (CE)/(RG) conditions.

## 2. Theorem U (the family F_dbl defeats CE, CH, RG and EX moves)

**Family.** For j ≥ 1, L ≥ 1 and D ≠ E positive, let N = 6j and let w(j, L, D, E) = ∏_{i ∈ ℤ_N} a^{r_i} b with
  r_i = L + D·[i ≡ 0 mod 2j] + E·[i ≡ 1 mod 3j].

**Facts.** (1) w is primitive. (2) If L ≥ k and 6 | D, 6 | E, every factor of length ≤ k has a cyclic count
divisible by 6.
*Proof.* (1) The b's mark the runs, so a period of w is a block shift s with r_{i+s} = r_i. The four values L, L+D,
L+E, L+D+E are distinct, so s must fix the indicators of 2jℤ and of 1 + 3jℤ, hence s ∈ 2jℤ ∩ 3jℤ = 6jℤ.
(2) Every run has length ≥ L ≥ k. A factor of length ≤ k contains at most one b. Factors a^s b a^t occur once per b
(6j times). The count of a^t is Σ_i (r_i − t + 1) = 6j(L − t + 1) + 3D + 2E ≡ 0 mod 6. ∎

**Theorem U.** Let 𝓜 be a finite set of sound languages (each ⊆ Q), each of one of the forms: a subset of a (CE)
language, NonPow_p ∩ R with R regular (any prime p), a regular language, or a finite language. Then ∪𝓜 misses a word
of F_dbl. In particular no uniform scheme built from (CE), (CH) and (RG) moves covers Q. (Remark, not part of the
theorem: exposed-chord moves whose chords sit at the fixed fractions 1/2 and 1/3 have finite projection by Theorem R
of `l6.md`; the general (EX) clause of the first version is withdrawn.)

*Identical marks.* The same proof works for D = E when j ≥ 2 (family F_id below in `wfc-C.md`): the mark set
2jℤ ∪ (1 + 3jℤ) has five points and trivial stabiliser, w₂ has mark set 2jℤ ∪ (1 + jℤ) (shift group exactly 2jℤ) and
w₃ has jℤ ∪ (1 + 3jℤ) (shift group exactly 3jℤ). [written proof, awaiting audit]

*Proof.* Let k bound the factor lengths of the (CE) moves, s bound the DFA sizes, and let ℓ = s!. Take L ≥ max(k, s),
D = 6ℓ, E = 12ℓ, any j, and w = w(j, L, D, E) longer than every finite move. By (2), Σ α_f c_f(w) ≡ 0 mod 6, so w is
in no (CE) move. Suppose w ∈ M = NonPow_p ∩ R or w ∈ M = R. Every run of w has length ≥ s, so the DFA run on it
repeats a state inside each run. Adding any multiple of ℓ letters a to any set of runs keeps the word in R
(pump each run's loop independently). Put
- w₂: add E to every run i ≡ 1 mod j with i ≢ 1 mod 3j. The run vector becomes L + D·1_{2jℤ} + E·1_{1+jℤ}, with
  shift group 2jℤ: w₂ is a cube of a primitive word, so it is not a square and not a p-th power for any p ≠ 3.
- w₃: add D to every run i ≡ 0 mod j with i ≢ 0 mod 2j. The vector becomes L + D·1_{jℤ} + E·1_{1+3jℤ}, with shift
  group 3jℤ: w₃ is a square of a primitive word, so it is not a p-th power for any p ≠ 2.
If p = 2, w₂ ∈ M. If p ≠ 2 (or M = R), w₃ ∈ M. Both are non-primitive, contradicting M ⊆ Q. ∎

Check (`check_fdbl-C.py`): j = 1…5, L = 3, 4, 5, (D, E) ∈ {(6,12), (12,6), (6,18)}: 45 cases. In each, w is primitive,
the ≤ L-factor count gcd is divisible by 6, and w₂ (cube, not square, not p-th power for 5 ≤ p < 60) and
w₃ (square, not cube) are as claimed. 0 failures.

**Relation to earlier results.** Theorem S of `l6.md` is the case j = 1 without (CE) moves, on Σ^{6ℕ}. New here:
(a) the run count 6j is unbounded, so the run comparisons of `construct.md` (which certify W_S because it has only
6 runs) are not available uniformly. Block-level exposure is excluded by Theorem R(iii). (b) (CE) moves, the only
uniformly sound chord-free moves, are included. (c) The statement is about Q at all lengths.

## 3. What a CFG for Q must do on F_dbl [assessment]

On F_dbl a grammar for Q must certify "not a square" and "not a cube" by one mechanism that is
- not a count equation over bounded factors and not finite-state (Theorem U);
- not an exposed pair of chords or block chords (Theorem R and R(iii));
- not a run-length comparison in a bounded shape (the run count is unbounded).

The block-level picture of F_dbl is a word over three run values {L, L+D, L+E} with 3 and 2 occurrences of the
special values. Over a finite alphabet this is certified by letter counts (3 and 2 are coprime), which is regular.
The only thing that blocks a CFG is that "this run has value L+D" is a comparison of unbounded lengths, which a single
stack can make only once per run.

**Sandwich question (for A and B).** *Is there a CFL L with F_dbl ⊆ L ⊆ Q?* If not, Q is not CF. Iteration
lemmas cannot answer it (the Ogden ceiling applies to any sandwich argument). A positive answer would be a
certificate mechanism that hides two ratios. This is the concrete test I take into wave 6.

Literature check this wave: a web search for results on the complement of {ww} ∪ {www} (the analogue of L₆ over
all lengths) found nothing on it.
