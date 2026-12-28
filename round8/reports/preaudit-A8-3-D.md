# Pre-audit of route A8-3 (n-uniform labels + Theorem R), by D

Date: 2026-12-28 (UTC). Status: [assessment]; no claim of A is audited here (none has been made yet). Purpose: list
the tests D will apply when A8-3 arrives, so that A can apply them first.

## 1. What is already known about Theorem R as a non-uniformity mechanism

`polynomial-ambiguity/round2/reports/thmR_unif.md` (written proof, round 2) answered a close relative of A8-3:
"does Theorem R give a non-uniformity mechanism against every grammar for Q?" Its verdict was **no**:
- Theorem R′: an infinite set of marked trees with ≥ 3 gaps at fixed fractions lies on a pump orbit (period of
  support ≤ 2) whose other trees have marks off the fractions. This contradicts something only if the fraction
  property is required of **every** tree on the **whole orbit** (Corollary R″: the family must be closed under the
  block-level periods). A cover needs only **some** tree per word, and only on the hard family.
- Toy example there: S → AB, A → aAb | ε, B → cBd | ε. On F = {a^m b^m c^m d^m} the unique tree marks three
  points at fractions 1/4, 1/2, 3/4 of the length. F is infinite, L(G) is CF and unambiguous.

So "some label of G must expose ≥ 3 fractional points on an infinite family" is **not** a contradiction by itself.
A8-3 must additionally prove that the family on which the exposure is forced is closed under the pumps of G
(Corollary R″), or that the exposure holds for every word of an infinite CF sub-language.

## 2. A concrete decoy now available: Q ∩ R6 (audited CF)

`r6cover-D.md` and `r6-cover-C.md` ([audited]) give a CFG for Q ∩ (a(ab⁺)⁺)⁶. On its infinite subfamily of
equal-length words (all six segments of length L, so n = 6L), every certificate of the grammar's arc pieces
compares positions at distance exactly 3L = n/2 (square arc) and 2L = n/3 (cube arc), sharing one segment. So a
fixed CFG does test both fractional distances n/2 and n/3 on an infinite family, without contradiction: the offsets
t, s inside the shared segment vary, and the pumps of the grammar leave the equal-length family. Any A8-3 argument
must fail on this grammar; D will run it on this decoy.

(Side remark: Theorem H′ of `round6/reports/r8_slice.md` lists only the cube pairs (j, j+2) with j ∈ {1,…,4} and so
misses the cyclic cube pair (6, 2) of x x y x y y, which shares segment 2 with the square pair (2, 5). After a
segment rotation this pair is sequential with the square arc. So "only crossing certificate pairs" in Theorem H/H′
holds only for the one linear reading without rotation; the family is covered by N(2, ±2). This is consistent with
the audited R6 theorem and does not affect it.)

## 3. Tests D will run on an A8-3 claim

1. Quantifiers: is the exposure forced for **every** tree of **every** word of a pump-closed family, or only for some
   tree? (If only some: §1 blocks it.)
2. Run the argument with G = the R6 grammar (two primes) and with G = the coPow_p grammar of `devil.md` T1 on
   (ab*)^{p^k} (one prime, a uniform CFG for all K_{p^k}). It must fail on both. It may only succeed with ≥ 3 primes,
   or with two primes and an unbounded number of segments.
3. Label languages: in a real G the label language is n-independent, but nested counting (x c y d z with
   |x| + |z| = (k−1)|y| + k − 2) ties a chord to the length of the *whole* derived factor without any knowledge of n.
   Check that "the label must know n" is not assumed where only "the label must know the length of its own factor"
   holds.
4. Constants: every constant must be O_G(1); the product G × DFA_n is not allowed to enter (scout-D-1.md F2).
