# marked-slices-C: three primes on marked word slices, and where the two-prime difficulty really sits

Date: 2026-12-28 (C wave 3). Status: [computational, model] for §1, [assessment] for §2–3. No result.
Script: `round8/scripts/check_marked-arcs-C.py` (standard library, seconds).

## 0. Summary

After R6 (Q ∩ (a(ab⁺)⁺)⁶ CF, [audited] via `r6cover-D.md` + `audit-r6cover-D-by-C.md`), route C2 asked whether
three primes on a marked slice D^m (D = a(ab⁺)⁺, m = 30) can force crossing certificates. In the
equal-block-length model (the analogue of the L₆ fibre picture), the answer is no in every case tested,
for m = 30 and m = 210: a family of one mismatch arc per prime, pairwise nested or sequential after a block
rotation, always exists. Together with the R6 theorem and the all-counts theorem, this points to:
**every fixed-marker-count slice D^m is CF** (conjecture, not pursued as a theorem), so marked slices with a
fixed number of blocks cannot witness non-CF, whatever the number of primes. The only remaining lever is the
same as for (ab*)ⁿ: uniformity in m, or the unmarked global counting of L₆ (§2).

## 1. The equal-length model [computational, model]

Blocks z₀,…,z_{m−1} of equal length L; column c is the vector v_c = (z_i[c])_i. The tuple is primitive iff for
every prime p | m some column is not invariant under the shift m/p. A certificate is one *arc* per prime p:
blocks i and j = i ± m/p with z_i[c] ≠ z_j[c], left-aligned (pairs the prefixes z_i[0,c), z_j[0,c); extent from
the start of z_i to the letter z_j[c]) or right-aligned (pairs the suffixes after offset c; extent from z_i[c] to the
end of z_j). Arcs must be pairwise *compatible* (disjoint up to one shared mismatch letter, or one inside the
other's free middle) and some block boundary must lie outside every extent (so a block rotation makes the word
linear). Each compatible family is CF-checkable by the construction of r6-cover-C.md §3 (one nested length arc
per prime, marks, regular intersection, segment rotation). This is the m-block generalisation of N(S, ±2)
restricted to equal block lengths.

Results (`check_marked-arcs-C.py`):

| test | cases | uncovered |
|---|---|---|
| single active column, all primitive v ∈ {0,1}^m up to rotation, all c < L: m = 6, L = 3 | 27 | 0 |
| same, m = 12, L = 3 | 1005 | 0 |
| same, m = 18, L = 2 | 29 064 | 0 |
| mixed columns (each column defective for one prime only, the L₆ "mixed" situation), m = 30, L = 3 | 2255 | 0 |
| same, m = 30, L = 5 | 919 | 0 |
| same, m = 210 (four primes), L = 2 | 120 | 0 |

Also: weight ≤ 3 columns at m = 30 (450 cases) and near-periodic columns (3000 cases): 0 uncovered.
Limitations: equal block lengths only; random sampling for m ≥ 30; the compatibility model is my own
formalisation and has been checked only against the m = 6 theorem (it covers everything there, as it must).

Reason it works (assessment): a column defective for prime p has at least two witness pairs in each defective
orbit of the shift m/p, and one may choose either cyclic direction of each arc (lengths m/p or m − m/p) and either
alignment; with three primes, nesting the 15-, 10- and 6-block arcs (or their complements 15, 20, 24) inside
each other always succeeded.

## 2. Where the two-prime difficulty actually sits: global counting in L₆ [assessment]

Transplant N(S,+2) to the unmarked L₆ (n = 6m, virtual blocks of length m). After a rotation the certificate
reads X c R d G e V f W with mismatches c ≠ d at distance n/2 and e ≠ f at distance n/3, |X| = t ≤ s, and
|R| + 1 = 3m, |V| + 1 = 2m, |X| + |G| + |W| + 2 = m. Eliminating m leaves two independent proportionality
constraints, e.g. |R| + 1 = (3/2)(|V| + 1) and |V| + 1 = 2(|X| + |G| + |W| + 2). Every way of writing them as
nested length arcs uses V (or X, G, W) in two constraints at once, i.e. needs two arcs through the same letters,
which a single stack cannot provide. In R6 the markers replace both global constraints by local block
alignment, which is why R6 is CF. So the two-prime core is not about block contents at all; it is about
verifying the two global ratios n/2 and n/3 with one stack. The same holds for D^m with m unbounded: "block
i + m/2" and "block j + m/3" are two global counts on the block sequence.

This is a heuristic, not a lower bound: a CFG need not use certificates of this shape (KK-type constructions on
(ab*)ⁿ use order comparisons between gaps instead, and these compose transitively; for word blocks only ≠ is
checkable, lexicographic order is not, since it needs prefix equality).

## 3. Consequences for route choice

- Marked slices with a fixed number of blocks are exhausted as non-CF witnesses (R6 proved; R30, R210 model
  evidence). I drop route C2.
- A non-CF proof must control a quantity that grows: the number of blocks m (agent A's uniform-label target),
  or the length itself in an unmarked two-prime language (L₆). Next scouting wave (scout-C-2) looks for
  language-level tools of that kind.

## 4. Addendum (wave 4): DCW family and sums of coset indicators [computational]

At L = 1 the model is unmarked Q ∩ Σ^m with laminar chords (conjecture CH(m), scout-C-2 C14). D's DCW
counterexample family x_i = [m/p | i] + [p^a | i] (round 7): m = 210 (168 tests over p, a ≤ 7, L ≤ 3, all c) and
m = 2310 (210 tests): 0 uncovered. Random sums of 1–4 coset indicators (raw or mod 2): m = 30 (2462), 210 (850),
2310 (67): 0 uncovered. So the arc family here (both directions, both alignments) is strictly more flexible than
the direct-chord certificates of size-A.md.
