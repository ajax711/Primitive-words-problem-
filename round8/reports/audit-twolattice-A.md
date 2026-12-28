# audit-twolattice-A (auditor D)

Date: 2026-12-28 (UTC). Audited: `round8/reports/twolattice-A.md` (A wave 4): §1 [computational], §2 [proof sketch],
§3 [assessment/conjecture]. Script: `round8/scripts/check_audit-twolattice-A.py` (stdlib, under 1 s).

**Verdict.** §1 and the conclusion of §2 (F2 is not a handle in the position-indexed model) stand. **§2 as written
has a gap at p = 2**, which is repairable; the repair is below and tested. §3 is correctly labelled a conjecture.

1. *Witness letters.* For x = 1_{a+(n/p)ℤ} + c·1_{b+(n/q)ℤ}, c ≥ 2: x is primitive (x is invariant under a shift d
   only if both lattices are, i.e. lcm(n/p, n/q) = n divides d), every A-point differs from its n/r-partner for
   r ≠ p, and every B-point differs from its n/p-partner. Checked: n = 2310, 3000 random (p, q, a, b, c), 0 failures.
   Proof: values at A∖B, B∖A, A∩B, rest are 1, c, 1+c, 0, pairwise distinct for c ≥ 2; a lattice point's partner at
   a shift that is not a multiple of the lattice step leaves the lattice. (A, B labels as in A's text.) Note: the
   same argument shows **B-points also witness every r ≠ q**, which A does not use and the repair needs.
2. *Gap (p = 2).* The Wrap node [A_k, A_{k+2}] has length 2n/p = n when p = 2: it is the whole cyclic word and is
   not an interval of the linear word. The text's existence argument for b′ ("B-points are n/q apart") assumes the
   window fits. Script part 1 (`… N 3000`, cases with p < q): the window exists in **0 of 1010 (n = 30), 0 of 722 (n = 210),
   0 of 621 (n = 2310)** cases with p = 2, and in every case with p ≥ 3. The role exchange in the text
   ("if q < p exchange A and B") does not always help when the smaller prime is 2: the wrap window of length 2n/q
   must contain an A-point a′ in a window of length n/q < n/2, and A-points are n/2 apart (I did not count how often).
3. *Repair (tested, [computational] + short argument).* Anchor all chords at one point u of one lattice, one chord
   per prime except the partner prime of that lattice (all chords share the endpoint u, so they are nested), and
   add one chord for the missing prime from a point of the other lattice, chosen nested in or disjoint from the
   anchor family. Script part 2 (`… 2310 3000 3000`): such a laminar family inside [0, n−1] exists in all
   3000 random cases each for n = 30, 210, 2310 (all prime pairs, p = 2 included). Every chord is placed at an
   offset that is a fixed fraction of n from a lattice point, so it is O(1)-width in the position-indexed model in
   the same way as A's chain. So A's conclusion "F2 is not a handle" survives, by a different certificate.
4. What I did not check: A's chain construction for p ≥ 3 in full (edge cases are flagged by A himself); the W(t)
   computations of §1 (not rerun; they are [computational] and the conclusion of §1 does not feed any proof).

Assumption flagged for the record: all of §2 lives in model 1 (position-indexed), where the root rule knows n.
Nothing here bears on models 2–3 of `uniform-A.md`, which is where A himself says a non-CF proof must work.
