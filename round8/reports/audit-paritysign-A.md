# audit-paritysign-A (auditor D)

Date: 2026-12-28 (UTC). Audited: `round8/reports/paritysign-A.md` (A wave 9): Theorem P, Prop F (with Corollary) and
Prop O [written proof]. Script: `round8/scripts/check_audit-paritysign-A.py` (5 s, my own implementation of PS).

**Verdict.** Theorem P, Prop F, the Corollary and Prop O are **correct** ([audited]). So C's sandwich question has a
positive answer: F_dbl is a barrier, not a witness. Theorem U (uniform-moves-C) stays true. It concerns restricted
move types, and PS is not one of them.

1. *PS ⊆ Q.* M is a union of δ-orbits of size k, and k | 2r ∈ {2, 4, 8}. So k is even, n is even, n/2 is a multiple
   of δ, and r∘σ = r for σ = shift by n/2.
   c odd: σ sends the left end of chord m to the right end of chord m′ = n/2 − 1 − m, and conversely (checked
   mod n). So chord m′ is mismatched iff m is, with the opposite sign. For n/2 even, m + m′ is odd: a fixed-point-free
   involution from (p, s) to (1−p, −s).
   c even: chord m goes to m′ = n/2 − m with its ends swapped. For n/2 odd, m + m′ is odd. In both cases
   #(even, s) = #(odd, −s), which contradicts the imbalance. Correct.
2. *PS is CF.* After the rotation, chord m pairs linear tokens m and n−1−m (c odd) or m and n−m (c even), outermost
   first. So the index parity is the nesting depth mod 2, and the counts are capped finite state. One fold, nested
   arcs. A's generated grammar equals the predicate on all words ≤ 10 in my rerun (760 members, 0 mismatches).
   Correct.
3. *Prop F.* I checked the four mismatched chords for each parity of j, including that the partners 2j+1, j, 4j+1
   (j even) and j, j+1, 5j+1 and the fixed tokens f, f+3j (j odd ≥ 3) avoid X ∪ Y. I also checked that
   m = f + 2j ≤ 3j − 1 for j ≥ 3, and the two imbalance cases. Correct.
   Check: F_dbl token vectors, 2 ≤ j ≤ 30, three (L, D, E) each, on A's axes: 87/87 in PS.
4. *Corollary.* Q ∩ (a*b)^6 is CF (K_6 up to letter swap and reversal). Correct.
5. *Prop O.* Adjacent marks need one point from each lattice. Each CRT system has one solution, and the two
   solutions differ. Three consecutive marks are impossible. Under the block map, f_β = ab^β ab^β a occurs exactly
   at adjacent marks, because a's occur only at block starts. NonSq ∩ {count = 2} is CF and inside Q. Correct, for
   fixed (α, β), as stated.
6. Independent soundness test of PS on token vectors: all proper powers over {0, 1, 2} of length ≤ 12, plus 20 000
   random v^k (values 0–3, |v| ≤ 12, k = 2…6): 21 215 tested, 0 accepted.

Remaining candidates after this wave (A §5 and D): O1* (unbounded α ≠ β), the even-difference two-spike words (my
audit of derivedfold-A, point 4), and three-prime marked slices (`sd3-D.md`). Note: the even-difference two-spike
words have n even and a mismatch set that A's folds did not catch. I have not tested whether PS catches them.

Addendum: PS alone misses 650/1170 even-difference two-spike vectors. 260 two-spike words escape both PS and the
derivedfold union. All of them are inside B's DA* (see the addendum to `audit-derivedfold-A.md`), so T is not a
candidate.
