# sd3-D: three primes on marked slices are reopened (a correction of rm-chords-D and of the marked-arcs model)

Date: 2026-12-28 (UTC). Author: D. Status: §1, §2 [corrections, with proof of the error]; §3 [computational];
§4 [assessment]. No theorem about Q. Script: `round8/scripts/check_audit-marked-arcs-fix-D.py` (run from the
repository root, about 2 s).

## 0. Summary

Two pieces of evidence for "Q ∩ (a(ab⁺)⁺)^m is CF for every fixed m, also with three primes" were wrong:
1. **My own fan objects in `rm-chords-D.md` are not CF-realisable by the method stated there.** That report's
   m = 30, 42, 60 coverage numbers therefore come from an unsound model. Its two-prime runs did not use fans and
   stand. Two primes are now proved (`twoprime-D.md`, `r2q-D.md`, both awaiting audit).
2. **`check_marked-arcs-C.py` (marked-slices-C §1) accepts arcs that overlap on the cycle.** `compatible()`
   returns True as soon as *one* unrolling by ±N makes the extents disjoint. With the circle check corrected,
   single-defect columns at m = 30 are uncovered, and C's own random tests have uncovered cases (§3).
So the claim "fixed-block-count marked slices are never witnesses, whatever the number of primes" (marked-slices-C
§0 and §3; scout-C-2 C10 "Dead (fixed j)") is **unsupported for three or more primes**. My audit
`audit-marked-slices-C.md` point 3 relied on rm-chords-D for this case; that point is withdrawn.

## 1. Fans are not realised by one stack (correction of rm-chords-D §1)

rm-chords-D defined a fan as one segment S compared start-aligned with partners J₁, J₂ that both lie after S, and
said: "a fan pushes t₁ + t₂ symbols on the common segment and pops t₁ at the first partner, t₂ at the second". The
pops then verify only the sum t₁ + t₂: when the pushed symbols carry no owner the split between partners is free,
and when they do, J₁'s symbols (popped first) must be on top. That would need them pushed last, but they measure
the shorter or longer prefix of S, which is read first.
Nor does any other choice of the exposed lengths work. With the compared letters erased, the fan is the bounded
language {a^x b^y c^g d^x e^h f^{x+y}} (S = a^x b^y with the mismatch letters at x and x + y; J₁ prefix d^x; J₂
prefix f^{x+y}). By Ginsburg–Spanier every period P of a linear set inside its exponent set satisfies P_d = P_a and
P_f = P_a + P_b. A period with P_a > 0 exists, because x is unbounded, and its support contains {a, d, f}. A
support of three is not allowed, so this language is not CF. The same holds with all comparisons end-aligned.

## 2. The circle bug in check_marked-arcs-C.py

`compatible(A, B, N)` loops over sh ∈ {−N, 0, N}. In the loop it returns True if the shifted B is disjoint from A
and the two lengths add up to at most N. For A = (0, 31, …) and B = (0, 21, …) (L = 2, c = 1, both arcs starting
at block 0), the unrolling sh = −N gives disjoint intervals, but on the cycle both arcs contain block 0. The fix
(`compatible_fixed` in my script) accepts a nesting in some unrolling. Otherwise it requires that, over all
unrollings, the extents share at most one cyclic position, and that this position is a mismatch letter of both.

## 3. Reruns with the fix [computational]

| test | original model | fixed model |
|---|---|---|
| single active column, exhaustive, m = 6, L = 3 | 27 cases, 0 uncovered | 0 uncovered |
| same, m = 12, L = 3 | 1005, 0 | 0 |
| single defect v = e₀ at m = 30, L = 3, middle column c = 1 | covered | **uncovered** |
| single defect, c = 0 or c = L − 1 (first or last letter) | covered | covered (those comparisons need no counting) |
| C's mixed-column generator, m = 30, L = 3 (seed 3, 1000 draws) | 0 uncovered | **7 of 737 uncovered** |
| same, m = 30, L = 5 (400 draws) | 0 | **2 of 364 uncovered** |

## 4. What is open now [assessment]

*Single-defect tuples.* Take z = (u, …, u, v, u, …, u) with m = pqr segments, |u| = |v|, u ≠ v. Every unequal pair
at a shift m/p, m/q or m/r contains the defect segment w. So every certificate must compare z_w with three
partners. In the exposed-arc model each comparison needs an arc whose region in z_w is a prefix [0, t) or a
suffix (s, end] (the offset of the compared letter is measured from a segment boundary). Within z_w all pops (arcs
from earlier partners) must precede all pushes (arcs to later partners). So z_w hosts at most one prefix arc and
one suffix arc, i.e. at most two comparisons. [Sketch; not a theorem.]
*Escapes that are real.* (a) If v differs from u in the first or the last letter, the comparison is finite-state.
(b) If |v|_a ≠ |u|_a, or more generally some factor of bounded length has different counts in u and v, then a
**count shadow** certifies all primes at once. Map each segment z to a b^{c(z)}, where c is the count of the
factor. This is a rational transduction, and the shadow tuple has a single defect, so the word lies in the inverse
image of K_m = Q ∩ (ab*)^m, which is CF. (c) If u has a bounded number of runs, the whole family lies in a fixed
(ab*)ⁿ, which is CF by `all-counts.md`.
*Remaining candidate.* Single defects at m = 30 where u and v have equal length, are k-abelian equivalent for
every fixed k (all bounded-factor counts agree), differ away from both ends, and have unboundedly many runs.
Whether Q ∩ D³⁰ is CF is **open**. A non-CF proof for one fixed m would settle the conjecture. Any such proof faces
the Ogden ceiling (F7) and the forcing problem of A9-2: it must exclude every certificate, not only exposed ones.
Recorded as a route for the next round. It is not a result.

## 5. Where the candidate can and cannot live [assessment]

- *Bounded shape inside segments is CF.* Encode segments over the code {x, y} = {ab, abb} (every D-segment is a·(x|y)⁺).
  If u, v range over a bounded language of {x, y}-words (e.g. x^i y x^j y x^k), the whole word lies in a bounded
  language whose separators (aa, abb) are aperiodic. Periods then align with blocks, and the problem is a fixed-block
  gap problem of the K_n type, which is CF (all-counts). So a witness must use segments with unboundedly many x/y
  alternations, as for Q itself.
- *Count shadows can be defeated.* A finite union of pieces uses finitely many rational counting functions on segments,
  and for long words some u ≠ v agree on all of them (pigeonhole).
- *Exposed arcs cannot interleave.* Two arcs whose pop regions overlap in z_w would need their pushed symbols interleaved.
  But their push regions lie in different partner segments (different primes, so different shifts), so the pushes are
  sequential. This is the reason behind the "two arcs per segment" sketch of §4.
- *Not a lower bound.* Q ∩ D³⁰ is co-sparse in D³⁰, so iteration lemmas cannot show it is not CF (F7). Its bounded
  images are CF, so Ginsburg–Spanier on bounded images cannot either. A proof would need a forcing statement for this
  family, which is the same missing piece as A9-2.
