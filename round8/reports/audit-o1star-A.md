# audit-o1star-A (auditor D)

Date: 2026-12-28 (UTC). Audited: `round8/reports/o1star-A.md` (A wave 10): Prop O* [written proof + check] and Theorem U*
[written proof]. §4 is an assessment and not audited. Scripts: A's `check_o1star_A.py` rerun (148 160 triples, 0
deviations); `round8/scripts/check_audit-o1star-A_letter.c` (mine).

**Verdict.** Prop O* and Theorem U* are **correct** ([audited]) for the move classes as A defines them. Three notes,
none fatal.

1. *Prop O\*.* Same set computation as B's Prop O1(i) (audited in `audit-fold-moves-B.md`). A's sentence on the
   distinctness of the two CRT solutions is garbled ("would force ... both to be 0"), but the fact is right: the two
   solutions lie in pℤ∖Rℤ and Rℤ∖pℤ respectively, since c ∉ M. Correct.
2. *Theorem U\*, (BF).* r(c) ∈ {0} ∪ [p−1, ∞) for every token reflection, and p − 1 > r₀. Correct.
   **Note (scope):** BF is defined by *token* chords. A letter-level Lemma D certificate (a reflection of the letter
   cycle with a bounded number of mismatched letter pairs) is not formally a token fold: an axis need not map a's to
   a's. A lists Lemma D as contained without argument. Evidence that it does not matter: the minimum nonzero number
   of mismatched letter pairs over all letter axes (α = 12, β = 17) grows with p: 4–6 (p = 3), 11–17 (p = 5),
   12–18 (p = 7), 20–23 (p = 11), for R up to 13. A one-line proof would help; I did not write one.
3. *(CE).* Every factor of length ≤ k has at most one a. The counts are pR, and pR(α−t+1) + (p+R−1)(β−α) for b^t:
   all ≡ 0 mod p. The empty factor (the length) is also ≡ 0. **Note:** R ≡ 1 (mod p) is not needed here, since
   β − α = pℓ already makes the b^t count ≡ 0 mod p; Dirichlet can be dropped.
4. *(RG, CH).* For x ≥ s the state after b^x depends only on x mod s! ✓. **Note:** a rotation may start inside a
   b-run and split it into two pieces. The argument needs one piece ≥ s; this holds because α is a positive
   multiple of pℓ ≥ 3·s! ≥ 2s, so one piece of every run has length ≥ s. With that, each regular move containing a
   rotation of w also contains the same rotation of w_p and of w_R. The root of w_p is primitive (one β-token among
   p), so w_p is a q-th power iff q | R, and w_R iff q | p. These cannot both hold, so some NonPow_q ∩ R move
   contains a proper power. Correct, and one w serves the whole finite union (take the maxima of s, k, r₀ and the
   lengths of the finite moves).
5. *What it means.* Theorem U* is a barrier for the listed move classes (plus dominance, by B's Prop O1(ii)). It is
   not a non-CF statement; the sandwich question for O1* is open. My assessment: a sandwich must combine two
   reflections (c ∈ pℤ and c ∈ Rℤ) on one stack, or locate the two adjacent β-runs. No known CF mechanism does
   either.

## Addendum (§5 of o1star-A, added by A at 17:20): family U2

- **Name clash.** B's "Prop U2" (`fold-moves-B.md` §4: binary u(p,R) ∈ {c_aa = 2} ∩ NonSq) and A's "U2" (offset
  lattices) are different objects. Below, U2 means A's family.
- *Prop U2 (≥ min(p,q) − 2 mismatched chords on every axis):* **correct** ([audited]).
  ρA = A and ρB = B together need c ∈ (n/p)ℤ and c ≡ 2r mod n/q, which is solvable iff 2r ≡ 0 mod
  gcd(qN, pN) = N; this is excluded. Cosets of the subgroups of orders p and q meet in ≤ 1 point. Fixed points of ρ
  in M are matched, so the count is |M ∖ ρM|.
  Primitivity (A does not state the argument): if M + d = M, then A + d meets B in ≤ 1 point, so
  |(A+d) ∩ A| ≥ p − 1 and A + d = A; likewise B + d = B. So d ∈ lcm(qN, pN)ℤ = nℤ.
  Check `check_audit-o1star-A_U2.py`: 1440 instances (p ≠ q ∈ {5, 7, 11, 13}, N = 3…7, all admissible r): 0
  violations, all primitive. The observed minimum is in fact ≥ min(p, q), so A's bound is not tight.
- *Barrier sketch:* A labels it a sketch, so it is not audited. Red-team reading: (CE) works with N ≡ 0 mod (p+q),
  since every short count is then ≡ 0 mod p + q. (RG, CH) works if both pumping targets keep gaps ≥ the original:
  all gaps equal to the maximum G, with one G + ℓ per period of (p+q)/2 resp. (p+q)/o marks, where o is the odd
  part of p + q. This needs p + q not a power of 2, as A says (it fails e.g. for p, q = 5, 11 and 3, 13).
