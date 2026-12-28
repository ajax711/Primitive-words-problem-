# rm-chords-D: arc certificates on R_m = (a(ab⁺)⁺)^m, including three primes (groundwork for C2)

Date: 2026-12-28 (UTC). Author: D. Status: [computational] + [assessment]. No theorem.
Script: `round8/scripts/check_rm_chords_D.c` (`gcc -O2`; usage in the header; each run below takes ≤ 1 min).

## 1. Certificate model (sound, CF-realisable for each fixed m)

w ∈ R_m, w = z₀⋯z_{m−1} (segments located by `aa`, as in `r8_slice.md` Lemma B). w ∈ Q iff for every prime p | m
the tuple is not invariant under the segment shift m/p (same argument as Theorem B1 there: the cyclic `aa`-count is m).
A tuple is *covered* if
- (G) its length vector is not invariant under any shift m/p (then w ∈ τ⁻¹(Q ∩ (ab*)^m) ∩ R_m, CF by `all-counts.md`
  as in `r6cover-D.md` §4), or
- (C) for some rotation (cut at a segment start) there is a family of pairwise compatible *objects* whose prime sets
  partition the primes of m. An object is either a **chord** (two segments i, i + k·m/p that differ, compared
  start-aligned or end-aligned at their first mismatch; push interval, pop interval) or a **fan** (one segment S
  compared, all start-aligned or all end-aligned, each at its own first mismatch, with partners of different prime
  types that all lie after S, or all before S). Two objects are compatible iff all intervals of one lie in a single
  gap of the other.

Soundness: each object exhibits, for each of its primes p, two segments at shift distance k·m/p that differ.
CF: for fixed m there are finitely many combinatorial types (rotation, segments, alignments, order of the interval
endpoints); for each type one stack verifies all length equalities, because compatible objects are nested or
sequential. A fan pushes t₁ + t₂ + ⋯ symbols on the common segment (rate changes at the guessed offsets) and pops
t₁ at the first partner, t₂ at the second, and so on.

**Fans are necessary from three primes on.** Without fans (pairwise non-crossing chords only), the single-defect
tuples (u, …, u, v, u, …, u) with |u| = |v| are not covered for m = 30: all three defect chords end at the same
segment, which can host at most a prefix arc and a suffix arc. The first run found 45 such tuples among 17 466.
So a "certificate triple realisable by sequential/nested arcs" (scout-C-1 route C2) must allow fans, or it will
report false hard families.

## 2. Observed [computational]

Structured random tuples of binary segments (few base words assigned by CRT residues, then bit flips; mode 2 =
segments of equal length L whose bit vectors are XORs of an (m/p)-periodic sequence for each prime p, the analogue
of the "no linear certificate" words of `devil.md` C5):

| m | segment lengths | mode | primitive tuples | uncovered |
|---|---|---|---|---|
| 6 | ≤ 5 | mixed | 188 982 | 0 |
| 12 | ≤ 4 | mixed | 89 488 | 0 |
| 12 | 1..3 equal | XOR | 99 969 | 0 |
| 30 | ≤ 4 | equal / mixed | 265 816 / 277 073 | 0 / 0 |
| 30 | 1..3 equal | XOR | 191 961 | 0 |
| 42 | ≤ 3 | equal | 87 688 | 0 |
| 60 | ≤ 3 | equal | 26 363 | 0 |

(Two-prime m were also run without fans: m = 6, 10, 12, 14, 15, 18, 20, 21, 24, 0 uncovered in ≥ 3·10⁵ tuples each,
once disjoint non-crossing chord pairs are allowed; m = 12 needs disjoint pairs, a shared segment is not enough.)

## 3. Assessment for C2 and A

- Random evidence suggests **Q ∩ R_m is CF for every fixed m**, including three primes (m = 30, 42, 60), by
  chords + fans + the length shadow. Random search is weak evidence (it found nothing even in the XOR mode), so this is
  not a claim. But C2 should expect "CF" and test candidate hard families with this script before trying to prove
  anything non-CF about R30.
- A fixed m is the word-valued analogue of a fixed K_n; even a non-CF result for one R_m would settle the conjecture,
  but the evidence points the other way, as for K_n.
- The genuinely open object is uniformity in m, i.e. Q ∩ (a(ab⁺)⁺)⁺, which is equivalent to "Q is CF" (the
  morphism a ↦ aab, b ↦ aabb is injective, maps into (a(ab⁺)⁺)⁺, and preserves and reflects primitivity, because a
  root of h(w) is a product of segments).

## Correction (2026-12-28, D, see `sd3-D.md` §1)

The fan objects of §1 are **not** CF-realisable by the stated one-stack method (the pops check only t₁ + t₂; the
exposed fan language {a^x b^y c^g d^x e^h f^{x+y}} is not CF by Ginsburg–Spanier). The m = 30, 42, 60 rows of §2 and the
assessment "Q ∩ R_m likely CF for every fixed m, including three primes" are withdrawn. The two-prime runs (no
fans) stand; two primes are now proved in `twoprime-D.md` and `r2q-D.md` (awaiting audit).
