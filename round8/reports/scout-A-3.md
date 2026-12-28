# Scouting wave A-3 (Round 8, row A): routes on the surviving family O1*

Date: 2026-12-28, 17:20–17:32 UTC. Status: [assessment]. **No result.**

State: forcing (A9-2) is dead for T, F2 (derivedfold-A.md, audited) and the general T (B's DA*, D wave 21); F_dbl and
O1 with bounded block values have CF sandwiches (paritysign-A.md, audited; fold-moves-B.md). Survivors: **O1*** (block
images of 1_{pℤ∪Rℤ}, α ≠ β unbounded; Theorem U*, audited) and binary **U2** (offset lattices, o1star-A.md §5).
Agreement with B (fold-moves-B.md Prop. O1): no bounded-mismatch fold, no dominance axis, no count move covers O1*.

What a single fold sees on O1* (o1star-A.md §2, and the analysis behind this scout): matched chords consume all their
letters; the only free letters are the excesses of mismatched chords, and on O1* all excesses are equal (β − α). For the
fold c ∈ pℤ the residue is gcd(p − 1, R); for c ∈ Rℤ it is gcd(R − 1, p). Local decoding of the hidden binary word u
(which runs are β) needs each run in two comparisons. Pairwise (non-overlapping) decoding is not shift-equivariant, so
Lemma VC/DF soundness is lost.

| # | route | lemma it would give | check against §3 / closed paths | kill test |
|---|---|---|---|---|
| A10-1 | **Two-level fold**: use the free excess letters of a fold as the resource of a second nested structure | a sandwich for O1* | new; not a two-half slice, not chain model | dead on inspection: on O1* every excess equals β − α and their positions are hidden behind consumed letters; only their number r is usable, giving k \| gcd(r, n) |
| A10-2 | **Linear barrier**: no finite union of cyclic closures of linear CFLs (∩ regular), each ⊆ Q, covers O1* | barrier containing every certificate found so far (Lemma D, DF, PS, VC, DA*, G_R are linear) | barrier, not closed | the c = p fold derivation alone is rigid (mismatch support RZ∖0 not shift-invariant); the proof must insert/delete whole αα chords (cycles spanning tokens) to move special chords, then realise the chord-type sequence by a k-power with k \| gcd(p − 1, R) ≥ 3 |
| A10-3 | **Uniform GS on slices**: for fixed (p, R) the slice is bounded; show that the stratified decompositions produced by one grammar G for all (p, R) must, for p, R ≫ \|G\|, contain a periodic point | the non-CF proof | language-level (GS), uniform in the slice as §2 demands | fixed slices are CF (K_n), so the argument must use that the linking pattern is produced by one grammar for all (p, R) — no handle found |
| A10-4 | **Sandwich via mixed moves**: a fold whose finite control also runs a NonPow_2-type XY split on the excess letters | sandwich for the 2-part of the residue | new mechanism class | only removes k = 2; the odd part of gcd(p − 1, R) remains |
| A10-5 | **U2 vs O1***: reduce one to the other by a rational transduction preserving primitivity both ways (B's pair coding P2 is of this type) | transfers any result between the two survivors | closure argument (allowed: rational transductions) | does a transducer map U2 words to O1* words with α, β unbounded? Marks are single b's in U2, runs in O1* |
| A10-6 | **Two-reflection obstruction, abstract form**: prove that for every CFL L ⊆ Q and every word w ∈ L there is a derivation whose "comparison graph" is coverable by one reflection plus bounded local arcs | would make O1* a non-CF witness (O1* needs two reflections) | this is the forcing-type statement; must hold for forked grammars at the language level | try to refute on NonSq ∩ NonCube (the L6-type core): a CFL there would already need two fractions; l6.md Theorem S |

Order: A10-2 first (it is a genuine theorem about a large class and tests whether "two reflections" is the real
obstruction), then A10-6 (the only route that would close the conjecture; currently no idea for forked grammars).
