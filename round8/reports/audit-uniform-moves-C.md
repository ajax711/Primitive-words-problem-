# audit-uniform-moves-C (auditor D)

Date: 2026-12-28 (UTC). Audited: `round8/reports/uniform-moves-C.md` (C wave 5): Facts (1), (2) and Theorem U
[written proof]; §1 and §3 are definitions and assessment.

**Verdict.** Facts (1), (2) and Theorem U for moves of the forms (CE) ⊆, NonPow_p ∩ R, R regular, finite are
**correct** ([audited]). The sentence "In particular … and (EX) moves" rests on the §1 claim about (EX) moves,
which is argued only for chords at the two fixed fractions 1/2 and 1/3; see point 4. Not a lower bound for Q, and
C does not claim one.

1. *Fact (1).* The four run values are distinct (D ≠ E, both > 0); a root of w ends with b, so a period is a block
   shift s fixing 1_{2jℤ} and 1_{1+3jℤ}, hence s ∈ 2jℤ ∩ 3jℤ = 6jℤ. Correct.
2. *Fact (2).* L ≥ k forces at most one b per factor of length ≤ k; a^s b a^t occurs once per b (all runs ≥ k);
   a^t occurs Σ(r_i − t + 1) = 6j(L − t + 1) + 3D + 2E times (three indices in 2jℤ, two in 1 + 3jℤ). With 6 | D, E all
   counts are ≡ 0 mod 6, so no integer combination equals ±1. Correct.
3. *Theorem U, pumping step.* Every run has length ≥ L ≥ s, so each run contains a loop of the DFA of length ≤ s,
   which divides ℓ = s!; loops in different runs are pumped independently. w₂ adds E = 12ℓ, w₃ adds D = 6ℓ: allowed.
   Shift groups: w₂ has values L + D·1_{2jℤ} + E·1_{1+jℤ} (for j = 1 the E-indicator is everything; the group is
   still 2jℤ), so w₂ is the cube of a primitive word; w₃ has group jℤ ∩ 3jℤ = 3jℤ, a square of a primitive word.
   p = 2 uses w₂ ∈ NonPow₂ ∩ R, p ≠ 2 and M = R use w₃. Correct.
   Independent check (my code, not C's): j = 1…6, L ∈ {2, 3, 5}, (D, E) ∈ {(6,12), (12,6), (6,18), (18,12)}: 72
   cases, w primitive, w₂ exponent exactly 3, w₃ exactly 2; 0 failures. C's script: 45 checks, 0 failures.
4. *(EX) scope.* §1 says an exposing CFL has finite projection "by Theorem R" with fractions 1/2 and 1/3. That
   covers moves whose exposed chords sit at fixed fractions. An exposed-chord move whose chord lengths are n/p for
   primes p chosen per word (depending on n) is not covered by that argument, and on F_dbl the lengths n vary with
   j, L, D, E. For F_dbl only p ∈ {2, 3} are needed (block shifts 3j, 2j), so the gap is in the general (EX)
   definition, not in the theorem. Recommend: state Theorem U without (EX), and the (EX) remark as "for fixed
   fractions 1/2, 1/3".
5. Failure-mode check (scout-D-1): F3/F4 avoided (both primes active at the same length, lengths ≡ 0 mod 6);
   F6 avoided (run count 6j unbounded); F1 not relevant (no parse trees). The result is about restricted move
   types and is not an argument about an arbitrary CFG, so the Ogden ceiling does not apply to it, and conversely
   it does not touch the sandwich question C states at the end.
