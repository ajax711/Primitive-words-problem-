# scout-D-1: failure modes of non-CF proofs for Q, and a test battery

Date: 2026-12-28 (UTC). Author: D (red team). Status: [assessment] plus [computational] battery output. No theorem claimed.
Script: `round8/scripts/check_battery_D.py` (standard library, self-test about 25 s).

Every candidate argument from A, B or C will be run through the checklist of §1 and the scripts of §2 before
the line-by-line audit. An argument that survives the same reasoning with Q replaced by a decoy (a language
known to be CF) proves something false and is rejected at that step.

## 1. Failure modes, ranked by how often they occurred in Rounds 1-7

| # | failure mode | what goes wrong | decoy that exposes it | check |
|---|---|---|---|---|
| F1 | **Forked grammars** | Tree-level structure (rings, skeletons, unique positional lift, pair-supported pieces) holds only for unforked grammars. Every CFG can be made infinitely ambiguous without changing its language (`R4/reports/multitree.md`), so any statement about "the" parse of a word is not a language-level fact. | none needed: the step is simply unproved for an arbitrary G | List every place where the argument picks a parse tree. Each must be justified by a fact true for **every** tree of **every** G (pumping, Ogden, interchange, Parikh, Ginsburg–Spanier, closure). |
| F2 | **Non-uniform constants** | A constant that should depend only on G silently grows with the slice: product G × DFA_n has \|G\|·\|DFA_n\|² labels, \|DFA_n\| = Θ(n) for (ab*)ⁿ. "K_n needs ω(1) pieces" is not a contradiction unless the piece count from G is O_G(1), which needs the shift-invariance argument (round8 prompt §2). | the non-uniform union ⋃_n G_n with G_n a grammar for K_n (each CF, audited); any argument that would refute "each K_n is CF with size f(n)" for polynomial f proves something false (size-A.md: n^{O(ω(n))}, n^{3+o(1)} for many n) | Write every constant with its dependence (G only? G and n?). Flag any O(1) that is O_n(1). |
| F3 | **Single prime active** | If every witness word's non-primitive neighbours are p-th powers for one p, the argument also proves coPow_p non-CF. coPow_p is CF (`devil.md` T1). | coPow_2, coPow_3, coPow_5 | `footprint()`: prime footprint of the slice/family must contain ≥ 2 primes **at the same length**. |
| F4 | **Two primes, different lengths** | Q_{2,3} = non-squares ∩ non-cubes is CF on every residue class of length mod 6 except 0. An argument whose 2-witnesses and 3-witnesses never share a length class 0 mod 6 proves a CF set non-CF. | coPow_2 ∩ coPow_3 ∩ {\|w\| ≢ 0 mod 6} (CF) | check that the argument uses words of length divisible by 6 (or by pq). |
| F5 | **Two-half slices** | Q ∩ a(ab⁺)⁺a(ab⁺)⁺ is CF (audited, round 7); footprint {2}. | `twohalf` | footprint = {2}: dead. Computed: footprint of the two-half slice (n ≤ 16) = {2}. |
| F6 | **Bounded run count / fixed n** | Q ∩ (ab*)ⁿ is CF for each fixed n (all-counts.md, audited); Q ∩ (a⁺b⁺)^m ⇔ K_m (weighted projection lift, audited by closure agent); bounded regular R reduce to K_n (`IA/slices_geometry_bounded_reduction.md`, pending audit). Any witness family with a bounded number of runs, or living in one bounded language w₁*⋯w_k*, is dead. | `Kn(n)` | `runs()`; the family's run count must be unbounded **and** the argument must not fix n. |
| F7 | **Co-sparsity defeats iteration lemmas** | For unbounded regular R, Q ∩ R is co-sparse; a pumped or interchanged word is almost never a power. Battery: on all five standard families (Theorem S, single flip, x x y x y y, u_k, two-half), with pumps forced to stay in the slice R and Ogden marks on the critical block, the least window is **1** for Q and for every decoy (i = 0..6). Ogden ceiling (`R4/reports/ogden.md`): every iteration lemma is a weakening of "Q is CF". | all decoys | `pump_window(L, w, marks=...)`. A claim "w_k cannot be pumped/ogden-pumped inside Q" is refuted by a small window. |
| F8 | **Quantifier order** | Witness chosen after the decomposition; family parameter depending on the pump; "for each schedule one word" turned into "one word for all schedules"; marks chosen after G. | — | rewrite the argument as a game: G (constants) → witness → adversary decomposition → our i. |
| F9 | **Parikh / semilinearity on unbounded slices** | Parikh(Q ∩ R) = Parikh(R) minus a thin set for every unbounded R of exponential growth: semilinear, so no contradiction. Semilinearity must be applied to a **bounded** image (marked positions, run lengths), and then F6 applies. | — | compute Parikh(Q ∩ R) against Parikh(R) on the slice. |
| F10 | **Ginsburg–Spanier with wrong coordinates** | Stratified sets are about letter-block exponents of a bounded language. Transferring them to word-valued blocks (R6) was the least-trusted step in round 6 (`r8_slice.md` §6.7). Periods of support ≤ 2 pair coordinates non-crossingly *in the order of the bounded language*: a cyclic rotation changes the order. | `Kn(n)` (every K_n is stratified CF) | identify the bounded language exactly, the order of its blocks, and where Cyc was used. |
| F11 | **Sandwich gap** | A proof that uses only "primitive ∈ L" and "p-th power ∉ L for p ∈ P" proves ¬SW(P), which is stronger than "Q not CF" (`sandwich-A.md` §1). Fine if true, but then every step must hold for every L with Q ⊆ L ⊆ Q_P; for \|P\| = 1 it is false. | coPow_p as an L with Q ⊆ L ⊆ Q_{p} | check which non-members the argument uses. |
| F12 | **Finite evidence as proof** | A sound CF family covered every class to length 21 and failed at 22 (`OC/.../I_bounded.md` Thm 4.2). | — | every "checked to n" must be labelled [computational]. |
| F13 | **Single-length combinatorics** | Q ∩ Σⁿ is a union of O(n) balanced rectangles inside Q; Q meets the interchange conclusion with fraction 1/(e(ω(n)+1)). Any one-length counting argument fails (`rectangles.md`). | — | the argument must use infinitely many lengths **with one grammar**. |
| F14 | **Hidden regularity/marking assumptions** | Cyclic closure, inverse morphisms, rational transductions are fine; but a chain of them plus Ogden equals Ogden on π⁻¹(Q) ∩ R (Cor. 7.4, audited), and OG(Q) is believed true. | — | if the argument is "transduce, then Ogden", it is F7. |

Consequence for the design space [assessment]: a correct proof must (i) use one fixed G and constants O_G(1)
(F1, F2), (ii) use words of length divisible by two distinct primes with both primes active at that length
(F3, F4, F5), (iii) use unboundedly many runs (F6), and (iv) use a counting/structural property of a **family**
of bounded images (Ginsburg–Spanier or label counting) rather than an iteration lemma on one slice (F7, F9).
This is exactly the K_n label target of the round 8 prompt §2 (A's mandate) or the L₆/R6 two-prime core.

## 2. Test battery (`check_battery_D.py`)

- **Oracles:** Q; decoys coPow_2, coPow_3, coPow_5, Q ∩ two-half slice, K_n (fixed n), and the sandwich
  Q_{2,3} (not a decoy: its CF status on lengths 0 mod 6 is open, it is L₆).
- **pump_window(L, w, imax, marks)**: least window of a pump staying in L for i = 0..imax, optionally Ogden
  marks and a regular slice the pump must stay in.
- **footprint(words)**: primes whose powers occur among the non-primitive words of a sample of the slice.
  Observed: two-half slice {2}; R6 = (a(ab⁺)⁺)⁶ {2,3}; Σ* {2,3,5,7,11,13} (n ≤ 16).
- **Theorem B1 check** (exact block form of Q ∩ R6): 20 000 random words, 0 mismatches.
- **Families:** Theorem S (`R2/l6.md`), single flip of (a^k b)⁶, x x y x y y (`r8_slice.md` Thm H), u_k (Lemma U),
  two-half. Observed output: every window is 1 for Q and for every decoy, with and without marks.

How auditors use it: encode the argument's key claim as a predicate P(L, w); run P on Q and on every decoy
for the argument's own witness words (`report_family` shows the pattern). If P holds for a decoy, the
argument is rejected at the step where it uses P.

## 3. Groundwork questions D will settle next (round8/reports/<topic>-D.md)

1. **Cover Lemma for R6** (`R4/reports/r6.md` §3): if true, Q ∩ R6 = R6 ∩ coPow₂ ∩ coPow₃ is CF, which kills
   the six-part structured slice of L₆ as a route (a barrier every L₆/two-prime argument must know). If false,
   the counterexample is a candidate hard family. Plan: exhaustive search to larger segment lengths, then a
   written proof or counterexample.
2. Whether the K6 count certificate of `r6.md` (C) plus the nested patterns N can be replaced by a fixed
   finite list of patterns uniform over R_{6}-type slices (a(ab⁺)⁺)^{6} → (a(ab⁺)⁺)^{6j}.
3. Footprint of every slice any agent proposes, on arrival.
