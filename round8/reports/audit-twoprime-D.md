# Audit of r2q-D (Q ∩ D^{2q} CF) and twoprime-D (Theorems T and T′)

Date: 2026-12-28 (UTC). Auditor: D2 (did not author either report). D = a(ab⁺)⁺.
Script: `round8/scripts/check_audit_twoprime_D2.py` (independent re-implementation on real words; ~1 min).

## Verdict

- **r2q-D, Theorem 1′ and the slice theorem (Q ∩ D^{2q} CF for every odd prime q): [audited] correct.**
- **twoprime-D, Theorem T (m = p^a q^b, p < q odd): [audited] correct.**
- **twoprime-D §6, Theorem T′ (m = 2^a q^b): [audited] correct with one wording repair** (below).
- Consequence, now audited: **Q ∩ (a(ab⁺)⁺)^m is CF for every m with at most two distinct prime factors.**
  This is a barrier (marked slices with two primes are never witnesses), not progress toward closing the
  conjecture in either direction. Three-prime marked slices (m = 30, …) remain open here.

## Checklist items

- Slice regular, identity exact: segments start with `aa`, contain no other `aa` and end in `b`, so the
  factorisation into m segments is unique, and w ∈ D^m is a k-th power iff k | m and the segment tuple is invariant
  under the shift m/k (the root's rotation maps `aa`-positions to `aa`-positions). Hence w ∈ Q iff the tuple is
  neither U- nor V-invariant (U = m/p, V = m/q); a k-th power with composite k is a prime power as well. Checked.
- Affirmative soundness: every piece certifies an unequal U-pair and an unequal V-pair (C0: the length vector is
  invariant under neither shift; C1, C2, N: a nonempty StartMis or EndMis means the words differ). Brute force: 0
  soundness violations in every run below. Short words: every word of D^m has length ≥ 3m, so ε and lengths 1, 2
  are outside the slice; the statement is only about Q ∩ D^m, which is exactly what is proved.
- Completeness for every length: the cover theorems are pure combinatorics on tuples of arbitrary words; no
  length bound is used.
- CF of the pieces: C0 = D^m ∩ τ⁻¹(Q ∩ (ab*)^m) with all-counts [audited]; N / C2 / C1 are one-stack languages
  with two sequential or nested arcs, rotated by the tagged cyclic closure, as in r6cover-D §4 [audited by C].
  Transductions in the right direction (inverse image under the marking map). No computation is used as proof.

## r2q-D, step by step

Lemma 0 with S+3 → S+q, S+5 → S+q+2: the proof uses only the definitions; checked.
Case A. Step 1: Lemma 0(a) at S and S+q (m_{S+q} = m_S, equal lengths) gives two equal suffixes, so S+2 ∉ I is
impossible; I + 2 ⊆ I with I finite gives I + 2 = I, and 2, q generate ℤ_{2q}. Step 2: the end alignment puts
z_S[m_S] at z_{S+2}[L_{S+2} − e_S], and L_{S+q+2} = L_{S+2}, so e_{S+2} ≥ e_S; the orbit of +2 is the q even (or odd)
indices, and e_{S+q} = e_S joins the two orbits. Step 3 likewise for M (Lemma 0 guarantees |z_{S−2}| > M_S). Step 4:
q odd, so each square pair has one even and one odd index; the first mismatch L − e ≤ M of every square pair is the
first mismatch of the two shared prefixes P, P′, hence all lengths are equal. Step 5: prefix [0, M] and suffix
[L − e, L) cover, so the tuple is q-type. Correct.
Case B. Index bookkeeping for S = 2i + q (z_{S+q} = z_{2i+2q} = x_i, z_{S+q+2} = x_{i+1}) checked. Step 1: all x_i have
length p and every consecutive lcp is ≥ c, so all agree on [0, c); a non-constant cyclic column has ≥ 2 change
points (any alphabet); with i ∈ J and i′ the next change point, x_{i′}[c] = x_{i+1}[c] ≠ x_i[c], both pairs are unequal
with last mismatch ≥ c, (i) copies [0..c] into y_i, y_{i′} (and gives q > c), so two y's differ at c with a common
prefix [0, c), hence some consecutive y-pair has first mismatch ≤ c: s ≤ c. Step 2 symmetric via (ii′), which also
carries s + δ ≥ 0 (the length clause of Lemma 0(b)); c ≤ s + δ. The mirror is the index shift by q, which swaps x and
y, maps the pattern family to itself and negates δ. Correct.

## twoprime-D, Theorem T

(C1) soundness and CF: after cutting before endpoint i the second chord is nested or sequential (crossing excluded);
the arc of a pair runs from inside segment i to inside segment j, so a nested inner pair lies in the free middle even
when it is adjacent to the endpoint segments. Correct. (C2): order J, x, K in the rotation from J makes the start arc
J → x[t] and the end arc x[s] → K sequential when t ≤ s. Correct.
Lemma S. (A), (B): two points of one column (row) on one open side form a disjoint, non-crossing pair. Step 1:
V + 1 ≤ U, so W = [k, k+V] meets each column at most once and C ∖ W ≠ ∅ lies on the long side. Step 2: otherwise the
tuple is U-invariant. Step 3: the long sides (w+U, w) and (w, w−U) cover ℤ_m ∖ {w} iff 2U < m (p ≥ 3), and their
intersection has (p−2)U − 1 ≥ V consecutive points, which meet every residue class mod V, i.e. every row. Step 4
(least-trusted item 2): rows and columns lie inside residue classes mod g (U, V multiples of g); in Γ ≅ ℤ_{pq} each
row meets each column once (CRT); W has gp + 1 consecutive points, so ≤ 1 per column and ≤ 2 per row (row points are
gp apart; three would need span 2gp); each row keeps ≥ q − 2 columns, 2(q − 2) > q since q ≥ 5, so any two rows share a
kept column and the graph is connected. Correct.
Proof of T: pairs avoiding w join background points in one class mod g, hence are equal; if |z_w| ≠ |c| then C0;
otherwise J = w + U, K = w + V give StartMis = EndMis = Δ ≠ ∅ and min Δ ≤ max Δ: C2. Correct.

## twoprime-D §6, Theorem T′

Γ (classes mod g = m/(2q)) ≅ ℤ_{2q} with U ↦ q, V ↦ 2; checked. (a) A primitive Γ-tuple: by Theorem 1′ its length
vector is invariant under neither shift (then neither is ℓ: C0) or some N(S, ±2) holds in Γ. N(S, +2) becomes start
partner S + U (U-kind), end partner S + V (V-kind); N(S, −2) becomes start partner S − V (V-kind), end partner S + U
(U-kind); in both, the rotation from the start partner gives J, S, K because U + V < m.
**Repair (wording):** §1 defines (C2) with the start partner J on the p-pair and K on the q-pair. The N(S, −2) case
needs the swapped assignment (start partner on the q-pair). The swapped piece is CF by the same two-arc
construction and sound for the same reason (one unequal pair of each kind), so (C2) should be read with either
assignment. Nothing else changes. (Empirically the unswapped C2 already sufficed on all tuples tried, but the
written proof uses the swapped one.)
(b) Every class U- or V-invariant: Γ₁ (V-invariant, not U-invariant) has two values on the two cosets of ⟨2⟩, which
the odd shift q swaps, so every diameter of Γ₁ is unequal; the open arc (y, y+V) of an unequal V-pair of Γ₂ and its
antipode contain ≤ 2 points of Γ₁ each (2g − 1 consecutive points), Γ₁ has 2q ≥ 6 points, so some diameter
{x, x + U} avoids (y, y+V) at both ends: a non-crossing disjoint pair, C1. For g = 1 case (b) cannot occur. Correct.

## Independent brute force [computational]

`check_audit_twoprime_D2.py` rebuilds StartMis/EndMis, C0, C1, C2 (either assignment) and N(S, ±2) from the
definitions and compares with direct primitivity (w ∈ Q iff w occurs in ww only at 0 and |w|) on real words:
- r2q cover (C0 + N only), exhaustive: m = 6, 10 over {aab, aabb, aabab}; m = 6 over all 7 segments of length ≤ 6
  (117 264 primitive); equal-length {aabab, aabbb} m = 6, 10, 14; Case-B length pattern m = 6, 10, 14; structured
  random m = 6, 10, 14, 22, 26 (≈ 16 000 primitive each). 0 violations, 0 misses.
- T/T′ cover (C0 + C1 + C2): exhaustive equal-length {aabab, aabbb} for m = 6, 10, 12, 14, 15, 18, 20, 21
  (C0 never fires, so this is Lemma S / Case A at full strength; 2 097 018 primitive at m = 21); equal-length
  3-pool m = 6, 10, 12; mixed pools m ≤ 12, 15, 20, 21; structured random m = 12, 15, 18, 20, 21, 24, 28, 33, 35, 36,
  40, 45, 50, 54, 63, 75. 0 violations, 0 misses.
