# twoprime-D: Q ∩ (a(ab⁺)⁺)^m is context-free whenever m has exactly two prime factors, both odd

Date: 2026-12-28 (UTC). Author: D. Status: **Theorem T [written proof, awaiting audit]** (auditor must not be D);
§5 [computational]. Scripts: `round8/scripts/check_twoprime_{model,exhaustive,step1,minpat}_D.c`.

**Theorem T.** Let m = p^a q^b with p < q odd primes, a, b ≥ 1, and D = a(ab⁺)⁺. Then Q ∩ D^m is context-free.

With `r6cover-D.md` ([audited], m = 6), `r2q-D.md` (m = 2q, awaiting audit) and the trivial one-prime case
(m = p^a: one mismatch chord suffices) this covers every m with ω(m) ≤ 2 except m = 2^a q^b with (a, b) ≠ (1, 1).
It is the barrier "a marked slice with a fixed number of blocks and two primes is never a witness", proved instead
of conjectured (cf. `marked-slices-C.md` §0, which conjectures it for every m).

## 0. Setting

Words of D^m are read as cyclic tuples z = (z_0, …, z_{m−1}) of segment words (segment starts are located by `aa`,
`r8_slice.md` Lemma B). As in Theorem B1 of `r8_slice.md`, w ∈ D^m is a k-th power (k prime) iff k | m and z is
invariant under the segment shift m/k. Here only k ∈ {p, q} occur. Put U = m/p, V = m/q (so V < U), g = gcd(U, V)
= m/(pq).
- A **p-pair** is {i, j} with j − i ≡ 0 mod U, i ≠ j; a **q-pair** is {i, j} with j − i ≡ 0 mod V, i ≠ j (these two
  kinds are disjoint because lcm(U, V) = m). A pair is *unequal* if z_i ≠ z_j.
- **Columns** are the cosets of ⟨U⟩ (p points, spacing U); **rows** are the cosets of ⟨V⟩ (q points, spacing V).
- z is primitive iff some column and some row are non-constant, i.e. there is an unequal p-pair and an unequal
  q-pair.
- StartMis, EndMis as in `r6cover-D.md` §1 (they include the special values that encode a length difference).

## 1. CF pieces (compatible pairs)

(C0) The length vector ℓ = (|z_i|) is invariant under neither U nor V: piece D^m ∩ τ⁻¹(Q ∩ (ab*)^m), CF by
`all-counts.md` ([audited]); exactly as in `r6cover-D.md` §4.

(C1) An unequal p-pair {i, j} and an unequal q-pair {k, l} with four distinct endpoints that do not cross on the
cycle ℤ_m. Rotate the segments so that the cut lies just before segment i; then the two pairs are nested or
sequential. Each inequality z_i ≠ z_j is the union of four one-arc languages (a start-aligned real mismatch or a
start-aligned length difference, from either side), each arc lying inside the segment span of its pair. Nested
arcs lie in the free middle of the outer arc, sequential arcs are sequential, so each combination is CF; marks,
intersection with the regular set of marked D^m words and the tagged cyclic rotation are as in `r6cover-D.md` §4.
Finitely many index choices, so a finite union.

(C2) An unequal p-pair and an unequal q-pair sharing one endpoint x, with partners J and K, where going forward
from x the partner K is met before J, and some t ∈ StartMis(z_x, z_J) and s ∈ EndMis(z_x, z_K) satisfy t ≤ s.
In the rotation starting at J the order is J, x, K, and this is the pattern N of `r6cover-D.md` §1 (one
start-aligned arc J → x ending at z_x[t], one end-aligned arc x → K starting at z_x[s]); CF as there.
(For p = 2, q = 3 these are N(S, ±2).)

**Remark (why §§2–3 are needed).** The two fixed patterns of `r2q-D.md` (start partner S − U, end partner S + V,
and start S − V, end S + U) do not suffice: at m = 21 the letter tuple 1¹⁰0¹¹ (and 41 others, `check_twoprime_minpat_D.c 3 7`)
has no such pattern, but it has a (C1) pair.

## 2. Step-1 Lemma (equality pattern only)

**Lemma S.** Let p ≥ 3. If z is primitive and has no (C1) pair, then z has exactly one *defect*: there are w and
a g-periodic background b (b_x = b_{x+g}) with z_x = b_x for x ≠ w and z_w ≠ b_w.

*Proof.* Assume z primitive without (C1) pair.

(A) *If {k, k'} is an unequal q-pair, then any two points of one column on the same open side of {k, k'} carry
equal words.* They form a p-pair disjoint from {k, k'} and not crossing it; if unequal, it would be a (C1) pair.
Symmetrically: (B) *if {i, i'} is an unequal p-pair, then any two points of one row on the same open side of {i, i'}
carry equal words.*

Step 1. Some row is non-constant, so (stepping through the row by V) some {k, k + V} is an unequal q-pair. Put
W = {k, k+1, …, k+V}. Since V + 1 ≤ U, W contains at most one point of each column; the open short side
{k+1, …, k+V−1} lies inside W. So for every column C, all points of C ∖ W lie on the long open side, and by (A)
they carry one word f(C) (C ∖ W ≠ ∅ since p ≥ 2).

Step 2. If z_x = f(col x) held for all x ∈ W, z would be constant on columns, i.e. U-invariant, contradicting
primitivity. So there is w ∈ W with z_w ≠ f(col w). The points w ± U are in col(w) ∖ W, so {w, w+U} and {w−U, w}
are unequal p-pairs.

Step 3. By (B) for {w, w+U}, every row is constant on the open arc (w+U, w) (all points except [w, w+U]); by (B)
for {w−U, w}, on the open arc (w, w−U) (all points except [w−U, w]). Since p ≥ 3, 2U < m, so the union of the two
arcs is ℤ_m ∖ {w}, and their intersection (w+U, w−U) has m − 2U − 1 = (p−2)U − 1 ≥ U − 1 ≥ V consecutive points,
hence meets every row (rows have spacing V). So every row R carries one word h(R) on R ∖ {w}.

Step 4. Fix a residue class Γ of ℤ_m modulo g. Inside Γ (pq points) every row and every column of Γ meet in exactly
one point (Γ ≅ ℤ_{pq}, rows and columns are the cosets of the subgroups of order q and p, CRT). Consider the
bipartite graph on the p rows and q columns of Γ with an edge for every point x ∈ Γ ∖ W; on such an edge
h(row x) = z_x = f(col x). W consists of V + 1 = gp + 1 consecutive points, so W ∩ Γ has at most p + 1 points, at
most one per column and at most two per row (row points are V apart). Each row therefore keeps at least q − 2
columns, and two rows keep a common column because q ≥ 5 > 4; each column keeps at least p − 1 ≥ 2 rows. The graph
is connected, so h and f take one value c(Γ) on Γ. Hence z_x = h(row x) = c(x mod g) for every x ≠ w, and
z_w ≠ f(col w) = c(w mod g). Put b_x = c(x mod g). ∎

## 3. Proof of Theorem T

Let z be primitive with no (C1) pair. By Lemma S, z = b except at w, b g-periodic. Every p-pair and q-pair not
containing w is a pair of background points whose distance is a multiple of g, so it is equal; the unequal pairs are
exactly the pairs through w, and every partner of w carries the word c := b_w (the partners are w + jU, w + jV, multiples of g away).
- If |z_w| ≠ |c|: ℓ_w ≠ ℓ_{w+U} and ℓ_w ≠ ℓ_{w+V} while ℓ is g-periodic elsewhere, so ℓ is invariant under
  neither U nor V: (C0).
- If |z_w| = |c|: take J = w + U and K = w + V. Going forward from w, K (distance V) is met before J (distance U > V);
  in the rotation starting at J the offsets are J: 0, w: m − U, K: m − U + V < m, so the order is J, w, K. Both partners
  carry c, so StartMis(z_w, z_J) = EndMis(z_w, z_K) = Δ, the nonempty mismatch set of z_w and c, and t = min Δ ≤
  s = max Δ: (C2).
So every primitive z is covered by (C0), (C1) or (C2); every piece is CF and contained in Q (each certifies
non-invariance under U and under V, which with Theorem B1 is primitivity). Q ∩ D^m is the finite union. ∎

**Where p ≥ 3 is used.** Step 3 needs 2U < m; Step 4 needs q ≥ 5 (two rows share a column) and p − 1 ≥ 1.
For p = 2 Lemma S is false: at m = 14, 22 the alternating background with an antipodal pair of defects
(0010101010110101010101) has no (C1) pair (`check_twoprime_step1_D.c 2 11 2`); m = 2q is handled by `r2q-D.md`
with the ultrametric argument instead.

## 4. Least-trusted steps (for the auditor)

1. (C1) soundness of "four distinct, non-crossing endpoints ⇒ CF piece for any choice of alignments": the arc of a
   pair stays inside the segment span of that pair in the chosen rotation; check the nested case where the inner
   pair shares no segment with the outer one but sits next to its endpoint segments.
2. Step 4 count "at most two points of W per row inside Γ" for g > 1 (W has gp + 1 consecutive points; row points in
   Γ are V = gp apart).
3. The (C2) instance J = w + U, K = w + V: the order J, w, K in the rotation starting at J, and t ≤ s because both
   partners carry the same word c (so the start and end mismatch sets coincide).

## 5. Evidence [computational]

- Lemma S (`check_twoprime_step1_D.c`), exhaustive over small alphabets: m = 15 with 2, 3, 4 values: 15, 30, 45
  survivors (z_0 = 0), all single-defect; m = 21 with 2 values: 21 survivors, all single-defect. For p = 2
  (m = 10, 14, 22) extra survivors exist, as stated in §3.
- Whole model (`check_twoprime_model_D.c`, random structured tuples, segments ≤ 4): m = 15, 21, 33, 35, 45, 63, 75 and
  (p = 2) 6, 10, 12, 18, 20, 22: about 10⁵–2·10⁵ primitive tuples each, 0 uncovered.
- Exhaustive model check (`check_twoprime_exhaustive_D.c`): m = 6 segments ≤ 3, 7 526 610 primitive, 0 uncovered;
  m = 10 segments ≤ 2, 60 458 370, 0 uncovered.

## 6. Addendum (17:10 UTC): m = 2^a q^b, Theorem T′ [written proof, awaiting audit; uses `r2q-D.md`]

**Theorem T′.** For q an odd prime and a, b ≥ 1, Q ∩ D^m is CF for m = 2^a q^b. Together with Theorem T, `r2q-D.md`
and the one-prime case: **Q ∩ D^m is CF for every m with at most two distinct prime factors.**

*Proof.* U = m/2, V = m/q, g = m/(2q). The residue classes Γ mod g are invariant under both shifts. Each Γ, with the
induced shifts, is a copy of ℤ_{2q} (U ↦ q, V ↦ 2).
(a) Suppose some Γ carries a primitive 2q-tuple. By Theorem 1′ of `r2q-D.md`, either its length vector is invariant
under neither shift, and then neither is the full ℓ (piece C0), or a pattern N(S, ±2) holds inside Γ. In the full
cycle that pattern is the shared-endpoint pair with start partner S + U and end partner S + V (resp. start S − V,
end S + U). In the rotation starting at the start partner the offsets are S: U, end partner: U + V < m (resp.
S: V, end partner: V + U < m). So it is a (C2) piece of §1.
(b) Otherwise every Γ is U- or V-invariant. Since z is primitive there are Γ₁ that is not U-invariant (hence
V-invariant) and Γ₂ that is not V-invariant (hence U-invariant), with Γ₁ ≠ Γ₂. In Γ₁ ≅ ℤ_{2q}, V-invariance means
two values on the two cosets of ⟨2⟩. U ↦ q is odd and swaps the cosets, and not being U-invariant means the values
differ. So **every** pair {x, x + U}, x ∈ Γ₁, is unequal. In Γ₂, stepping by V, some {y, y + V} is unequal.
The open arc (y, y + V) and its antipode (y − U, y + V − U) each contain at most ⌈(V − 1)/g⌉ ≤ 2 points of Γ₁
(Γ₁ points are g apart, V = 2g). Γ₁ has 2q ≥ 6 points, so some x ∈ Γ₁ has neither x nor x + U in (y, y + V).
Then the diameter {x, x + U} does not cross {y, y + V}, and the four endpoints are distinct (different classes):
a (C1) piece. ∎

Check: `check_twoprime_model_D.c` with m = 12, 18, 20, 24, 28, 36, 40, 50, 54: about 5.6·10⁴–9.4·10⁴ primitive tuples
each, 0 uncovered. (The same component reduction also reduces Theorem T to m = pq, but §2 does not need it.)
