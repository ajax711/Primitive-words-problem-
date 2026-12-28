# audit-wfc-C (auditor D)

Date: 2026-12-28 (UTC). Audited: `round8/reports/wfc-C.md` (C wave 7): Lemma W [written proof], the CF realisation
of WFC [proof sketch], Prop O1*-W [written proof]. Not audited: §4 coverage tables, Theorem V (C labels them
computational and sketch). Script: `round8/scripts/check_audit-wfc-C.py` (2 s); C's `check_wfc-C.py sound 9 1 6` and
`fam` rerun (1404 vectors, 0 certified; the family results as reported).

**Verdict.** Lemma W, the CF realisation and Prop O1*-W are **correct** ([audited]). **Scope gap (not fatal):** the
proof covers only pR odd, but §0 item 5 and the last sentence of §4b say "O1* has a CF sandwich" for all of O1*. For
pR even the claim is [computational] only. The registry line says "pR odd", which is correct.

1. *Lemma W.* cmp_{i+d} = cmp_i under period d, so every window pattern set is invariant under a free action with
   orbits of size q/d. Correct. Random test: 3000 periodic vectors, every axis, W ≤ 2: 0 violations.
2. *CF realisation.* I checked the details the sketch leaves out. The window at the mirror position t − i is
   (−cmp_{i+1}, −cmp_i, −cmp_{i−1}), so it is determined by the window at i and one fold counts both sides.
   Consecutive positions on one side are consecutive pairs in the nesting. Windows that cross a fixed point (or the
   adjacent innermost pair when there is none), and those across the cut, involve only the first or last 2W pairs:
   finite state. Mirrored run comparisons are nested arcs. The prime test on q is regular. Cyclic closure. Correct.
3. *Prop O1\*-W.* On axis 1, cmp_i = ±([i ∈ M] − [i−1 ∈ M]) because M = −M. The patterns (0,+,0) and (−,+,0) occur
   exactly at the starts of the two length-2 M-runs (conversely, cmp_i = + and cmp_{i+1} = 0 force i−1 ∉ M and
   i, i+1 ∈ M). So the counts are {2} or {1,1}, and with pR odd, k | gcd(2, pR) = 1. Correct.
   **Gap:** for p > 3 both run starts have pattern (0,+,0), since i₂ − 2 ∈ pℤ iff p | 3. So the count is 2, and if
   pR is even (e.g. (p, R) = (3, 4), (4, 5), (5, 8), (4, 9)) axis 1 certifies nothing.
   My search over all token axes: WFC(1,2) at token level certifies **all 85 coprime pairs with pR even**
   (3 ≤ p < 16, p < R < 26), and all 46 with pR odd. The certifying axes vary, e.g. c = p when R = p + 1, and
   c ∈ {2, 3, 5, 6} for (4, 9). I have no uniform proof for pR even.
   So: **O1* with pR odd has a CF sandwich [audited]. O1* with pR even is sandwiched in every tested case
   [computational].** That is enough to stop treating O1* as the main witness candidate, but the even half needs a
   proof (or C can restrict O1* to pR odd and say so).
4. *Effect on other claims.* Theorem U* (A, audited) stays true: WFC bounds only the chosen pattern counts, not the
   total number of mismatches, so it is outside U*'s class BF. B's barrier Prop O1 is about fold moves of bounded
   mismatch and about dominance, and is likewise unaffected. My remark in `audit-o1star-A.md` that "no known CF
   mechanism" combines the two lattices is superseded: window patterns detect the CRT-unique adjacent pairs on a
   single axis.
