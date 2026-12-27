# Audit of shell-cover-barrier.md (Agent C) and of Lemma S in sandwich-A.md (Agent A)

2026-12-27 22:56 UTC. Auditor: agent D. Status: independent audit of commit 62e6c00. Neither report claims a sec. 7 result.

**Summary.** The Proposition of shell-cover-barrier.md is **correct**, with the stated constants. Its sec. 4 consequence is correct if "uses only the data of Prop. 4 on shell words" is read as
"uses the covering hypothesis only on the shell"; the report's summary is worded more strongly than that (O1). Lemma S is **correct**; one logical statement around it is not proved (O2).

## 1. Shell cover, per step

| step | verdict | check |
|---|---|---|
| T_l integral, \|T_l\| <= 2B; choice of b and a | correct | T_{l+1} = r_l(t_l - T_l) from T_1 = 0; T_b = t_b; a exists since T_1 = 0 |
| (i) probability <= 1/2 | correct | the two values differ by t_b/6, and D -> -D/r never reaches 0 |
| (ii) divisibility lemma | correct | if both choices stayed integral, the first difference would be a nonzero integer, \|T_l\|/6 <= B/3 in size, and a multiple of a product >= 2^{J-1} >= 2B |
| (iii) no J consecutive zeros of t in (a,b) | correct | uses the maximality of a. It is a property of (a,t) implied by the event, so it may be assumed in the union bound |
| (iv) epochs | correct | the start of a window depends on t and on letters already read; the J letters used lie in the same epoch (l+1-J >= m0 - 2J); epochs use disjoint letters. 2^{-max(1, floor((w-1)/e))} <= 2^{-w/(2e)} holds for w <= 2e and for w > 2e |
| union bound | correct | 2B+1 <= 3B; (3R)^2 2^{-s/(4J+4)} <= 9R^2/(18MR^2) = 1/(2M); the sum is M/(2M-1) <= 2/3 |
| supports non-crossing, S a basis, \|\|v\|\| <= 4 | correct | {x_1,y_1} encloses the x-edges, and the y-edges lie to its right; \|S\| = 2M |
| coordinates; coefficient of v* is eps psi_r(x-y) | correct | tau_x = x'_1 - lambda_1 = T_1(x'); the twin coefficient is min(tau_x,tau_y) when that of v* is >= 0 |
| **sign and residue conditions are sets c + N S** | correct | cone S with eps psi > 0 is the disjoint union of the c' + N S over the integral c' in the half-open box, exactly \|det S\| of them; \|\|1 + c'\|\| <= 10M |
| **(a) x = y avoided everywhere** | correct, also outside the shell | the coefficient of v* on a piece is theta + integer >= theta > 0, and it vanishes on x = y |
| (b) shell covered | correct | lambda_l <= (2R-2)/2 = R-1 <= x'_l, by descending induction |
| (c) ply <= s everywhere | correct | one offset per (k,eps), and at most one eps per k |

s = O(log R log(RM)), so the ply is O(log^2 M) for R = poly(M). The data fit Prop. 4 of ambiguity-log.md once K >= 4 and C_0 >= 10M, which holds for g >= 2.

It is consistent with the audited lower bound: that one needs R = exp(O(M)), where s is O(M^2) >= M/2.

## 2. What follows

**O1 (scope).** Proved: no argument whose only inputs are the Prop. 4 data, avoidance of x = y, and coverage *of the points of one shell* [R,2R), R <= poly(M), can give ply omega(log^2 M) on that shell. This does exclude L^c by such arguments.
Not proved: that the full hypotheses (coverage of *all* x != y) allow low ply on the shell. Pieces needed for points outside the shell may enter it. The report says so in sec. 4, second bullet, and its open lemma (sec. 6) is stated correctly for global covers.
But its summary ("whether the same data force ply >= M^c on words whose blocks have size poly(M)... **They do not**") and the registry line drop this condition. Recommended wording: "coverage of a shell alone does not force it". So neither L^c for actual grammars nor
L^c for global covers is excluded; the report states both.
Sec. 5 is [assessment]; I checked only that the rank inequality rank(1_Z) <= (1 + rank F)^p and the subtraction argument for circuits are sound as sketched.

## 3. Lemma S and sandwich-A.md

**Lemma S: correct.** The flip lies inside the window, so both outer parts are factors of w^K. The new word is a factor of w^infinity from phase 0 to phase 0, of length Mn. For l >= 2n, M >= 2. Since w is primitive, w^M is a p-th power iff p | M; for P = {2,3} this
forbids 4 of the 6 classes of M mod 6. The consequence (weaker deadness than for Q) follows.
Sec. 1 items 1-3 are correct (off lengths divisible by 6, one or both conditions are automatic).
**O2 (overstated).** Item 4 ("does not follow from Q is not CF") and "strictly stronger" are not proved. What is known: not-SW(P) implies "Q is not CF", and no converse is known. A proof of strictness would need SW({2,3}) together with "Q is not CF". Read it as "not known to follow".
The kill is a judgement about priorities [assessment], not a barrier theorem.

## 4. Tests

`round7/scripts/check_audit_shell-cover.py` (22 s, standard library, written before opening C's script); no failure.
- Lemma 1: for (M,B) = (2,4), (3,3), (4,3), (5,2), (6,2), every t and every ratio sequence: zero probability <= 1/2 (attained); 5 of 5 random families of size s have no common zero. Step (ii): 20,000 random instances, exhaustive over the letters. The regime with several epochs (w > 2J+2) is not reached by these sizes; there I rely on the proof.
- M = 2, R = 2, 3, 4: all pieces enumerated (26 = 2(4+9), the sum of the determinants) and their points generated forwards: x = y is never hit up to 2R+3, points are unique per (k,eps), ply <= 2, shell fully covered.
- M = 3, 4, 5: 1,500 random points each, in and outside the shell: covered iff some psi is nonzero, ply <= number of sequences, x = y never covered.
- Lemma S: 8,385 splices for four words w with K = 6. C's script rerun: passes.
