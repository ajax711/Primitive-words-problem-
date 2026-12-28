# audit-fold-moves-B (auditor D)

Date: 2026-12-28 (UTC). Audited: `round8/reports/fold-moves-B.md` (B wave 6): Prop F, Cor VC′, Prop O1 [written
proof]. Script: `round8/scripts/check_audit-fold-moves-B.py` (5 s); B's two scripts rerun.

**Verdict.** Prop F, Cor VC′ and Prop O1 (i), (ii) are **correct** ([audited]). The "Consequence" paragraph is
correct for moves with a bounded number of mismatched chords and for dominance moves. B labels its last sentence
(factor counts) an assessment, and I agree with that label. F_dbl now has two independent CF sandwiches (A's PS and
B's G_R).

1. *Prop F.* I rechecked the chords. j ≥ 3, c = 3: {2,1} gives E and {3,0} gives D. The partners of 2j, 4j, 3j+1 are
   4j+3, 2j+3, 3j+2, outside S for j ≥ 3. There are no fixed points (c odd, N even), so r = 5.
   j = 2, c = 6: the five chords listed, fixed points 3 and 9.
   j = 1: the vector (L+D, L+E, L+D, L, L+D+E, L) (position 4 lies in both lattices). r = 3, with consecutive
   values D ≠ D + E.
   Independent listing (chords ordered from the centre): j = 1…119 × 4 parameter sets, 0 failures. B's script
   reruns: C_r on 1680 words, 0 missed; Earley check 16/16.
2. *Cor VC′.* One point B leaves implicit: Lemma VC is about positions, and VC′ counts chords. A chord could be
   fixed by a shift jδ = n/2 with its ends swapped. But then x_i = x_{i+n/2} = x_{c−i}, so it is matched, and every
   mismatched chord has a full orbit of size k. So k | (class size in chords), k | r and k ≤ r/2. The rest holds;
   for r ≤ 7 only q ∈ {2, 3} occur, so the side condition is regular. Random test: 3000 periodic vectors, 0 short
   orbits.
3. *Prop O1.* (i) The set computations hold: A ∩ ρ(A) = P when p | c, R ∤ c, and |A ∩ ρ(A)| ≤ 2 when neither
   divides c. Mismatched chords = |A ∖ ρ(A)|, since fixed points are never mismatched.
   (ii) Dominance with two values is ρ(A ∩ I) ⊆ A for a half-arc I, in all four orientation and value-order cases.
   The counting bounds give ≥ 3 lattice points in I for p, R ≥ 9.
   Brute force for coprime 2 ≤ p < R ≤ 23 (my code): min over c ≠ 0 equals min(p, R) − 1 every time, and c = 0
   has none. Dominance axes occur only for p ∈ {2, 3}, matching B's script (149 pairs, 0 violations).
4. *On the barrier.* The axis c = 0 also gives nothing through fixed tokens: its fixed tokens 0 and n/2 (n even)
   both lie in A. So the extra "different fixed tokens" move (which covers part of the two-spike family; see my
   derivedfold addendum) does not help on O1 either. Together with A's Prop O (fixed (α, β): NonSq ∩ {exactly two
   f_β}), the open part is O1* with unbounded α ≠ β, as both A and B say.

## Addendum: §4 (B wave 7), Prop U2

**Correct** ([audited]). c_aa counts the two CRT solutions. For p = 2 an aaa can occur (both solutions adjacent),
but the count stays 2. Check (4): 0 deviations for coprime 2 ≤ p < R ≤ 60.
Precision: "for each fixed α" has to mean the value on the marks. If instead the *non-mark* value α is fixed and the
mark value β is unbounded, the family is also covered: "run ≠ α" is a regular test, so "exactly two adjacent marked
tokens" ∩ NonSq is again regular ∩ NonSq. So only the case with both values unbounded is open, as B says.
