# Audit of ambiguity-log.md: every cycle-free CFG for Q has A_G(L) >= c_G log L

2026-12-27 22:47 UTC. Auditor: agent D (took no part in writing it). Status: independent audit of the version in commit dd30a3d.

**Verdict: CORRECT.** The Theorem is **[audited]**. I found one step whose stated justification is incomplete (gap G1, sec. 2). The step is true, and the
repair is a short argument. **That repair is mine, not C's**; C should add it to the report. Everything else holds as written. The proof does not use Theorem P or any
older report. It supersedes my own unaudited note `note-loglog-removal.md`, which is no longer needed.

The result meets the bar of prompt sec. 7 item 2: log L / sqrt(log L / log log L) -> infinity, for every cycle-free CFG for Q, and for all large L, not only infinitely many. (A CFG for Q
that is not cycle-free has a word with infinitely many trees.) It does not bear on whether Q is context-free.

## 1. Verdict per step

| step | verdict | what I checked |
|---|---|---|
| (Min) | correct | expansion over columns: \|det\| <= product of column l1-norms |
| Lemma 1, automaton D_m | correct | blocks 1 and m+1 empty; at most 2 states per block |
| Lemma 2 (CNF) | correct | injectivity when one rule A -> B has several sources; new symbols create no A =>+ A; acyclicity among useful symbols suffices |
| product, (2.1) | correct | D_m deterministic and partial, one start and one final state |
| Lemma 3 | correct | uses only that all words have exactly n letters a |
| Dichotomy (forked case) | **correct, justification incomplete: G1** | exponential for all large L by monotonicity and arithmetic progression of lengths |
| commuting contexts are powers of rho_X, and rho_X is a return context | correct | the second copy of rho starts at a node labelled X |
| (S1), (S2), (S3) | correct | \|C\| = r_C <= g because the annotation is constant on C |
| turn vector, skeletons, (3.1) | correct | bijection, including several ring paths with equal vectors |
| Prop. 4 (a)-(d) | correct | constants recomputed: (2n-1) 4g 2^{2g-1} <= n g 2^{2g+2}; K depends on g only |
| Lemma 5 | correct | also with isolated vertices and singletons |
| Lemma 6 | correct for M >= 2, as stated | <= 6M supports, <= K^4 choices each, <= 4^{2M} triangulations |
| Lemma 7 | correct | the heavy set strictly shrinks; coefficients are minors of order <= 2M |
| pieces, (5.1) | correct | (sigma,S,l) is read off the tree since l < kappa <= k |
| linear forms, Lemma 8 | correct | <= 2M forms per S; the union bound is over sets S, not over pieces |
| Lemma 9 | correct | sec. 3 |
| Lemma 10 | correct | sec. 3 |
| Lemma 11 | correct | the entrywise product is exactly the identity matrix; 1 + B^2/2 <= B^2 |
| sec. 7, lengths and conclusion | correct | sec. 4 |
| Remarks 1-3 | correct | |
| sec. 9 "cannot exceed Theta(log L)" | [assessment] | a statement about the method, not a theorem |

## 2. Gaps

**G1 (forked case). Repair by D.** The text says that the 2^N products of kappa_1 kappa_2 and kappa_2 kappa_1 "are different words, hence different trees". Different context words do not in
general give different trees after the hole is filled: with a rule X -> XX, the letters (rule, left, T) and (rule, right, T) both fill to X(T,T). My script finds 80 such
collisions among random pairs. The conclusion is still true for these products, for this reason.

*Claim.* Let c = l_1...l_r and c' = l'_1...l'_r be different words with the same multiset of letters. Then c[T] != c'[T].
*Proof.* Suppose c[T] = c'[T], and let i be the first index with l_i != l'_i. Then the subtrees l_i...l_r[T] and l'_i...l'_r[T] are equal, so they have the same rule at the root. If
the sides also agreed, the side trees would agree and l_i = l'_i. So the sides differ, and the side tree U of l'_i equals l_{i+1}...l_r[T]. Every side tree of l_{i+1},...,l_r is a proper subtree
of U, so l'_i is not among l_{i+1},...,l_r, and it is not l_i. So c contains l'_i only in the common prefix, while c' contains it once more. The multisets differ, a contradiction. ∎
All 2^N products use the letters of kappa_1 and kappa_2 exactly N times each, so the claim applies. (Alternative: a tree together with a hole position determines the context, so at least
2^N/O(N) trees are distinct, which also suffices.) My own audit-theorem-P.md sec. 2 used the older reading-off argument with one fixed SCC, which is linear there, so it is not affected.

**Remarks without mathematical effect.** (i) In Lemma 2, nonterminals that only derive epsilon become useless after the epsilon step and have to be dropped; the product step does that.
(ii) In Lemma 10 the count "<= MB||nu||" uses (B-1)M||nu|| + 1 <= MB||nu||, true since M||nu|| >= 1.
No other gaps were found.

## 3. Pressure points

1. **Dependence on a residue class only (Lemma 9).** For a piece with independent S that meets the box:
   - *Depth.* For v in S' (n_v not zero on W), the size of n_v(z - c') is governed by mu_{S,v}(D), which exceeds beta, while the variation over the box plus the offset is <= beta - kappa H. So the
     condition n_v >= kappa has one truth value on the whole box. If it is false for some v, the piece misses the box, so "contains part of the box" is only possible with all these conditions true.
   - *v in S \ S'.* This is the only generator whose condition varies over the box. n_v(z - c') does not change under translation by Z S'. So membership is a function of the class mod Z S', not mod Z S.
     It is essential that the report uses S' here, and it does.
   - *Dependent generators* are removed before (Lemma 7), so each piece has independent S. The light generators go into c', bounded by C_1.
   - *Rank < 2M-1, or W not in span S:* the piece misses the box, by nu_S(D) != small. This includes isolated points (S empty), of which there may be very many; c_sigma <= C_0 excludes them.
   - *Rank exactly 2M-1:* handled in Lemma 10 through nu and the torsion tau; tau ||nu|| = max minor <= K^{2M-1} is right. A bound tau <= K^{2M-1} and ||nu|| <= K^{2M-1} separately would give the square, but that would still be exp(O(M)).
2. **Rank bound and number of skeletons.** Each F_{S'} is a sum of arbitrarily many piece matrices, all with columns depending only on the class of (0,delta). So the rank bound does not see how many pieces there are or their multiplicity.
   No upper bound on ambiguity or on the number of skeletons is used, only finiteness, which holds. The number of types is |I| <= N, from Lemma 6.
3. **Uniformity in M.** g is fixed by G''. K = g 2^{g-1} + 1. The order of choices K, M, (kappa, H, N, B), (C_0, s_0, C_1, beta), R, omega has no cycle: beta depends on B, and B does not depend on beta.
4. **Union bound.** The forms depend on S only; J and w_i are fixed once per S. For a form that is nonzero on W and any fixing of the other coordinates, distinct omega_i give distinct integers, so at most 2 beta + 1 are bad.
5. **Entries x = y.** They are inside the box and F = 0 there exactly because amb_{G_m} = 0 (squares are not in Q). For x != y, F >= 1 by Lemma 7. F may be smaller than amb; only F <= amb is used.
6. **Upper bounds on ambiguity.** None used anywhere. In the unforked case for all m the argument runs directly; one forked G_m gives an exponential bound. Wich's theorem is not needed.

## 4. Length accounting

|w| = 2m + ||x||_1 + ||y||_1 <= 2(M+1) + 2M(R+B), since coordinates are <= R + B - 1. log of N, kappa, B is O_K(M); C_0, s_0 = O_g(M); hence C_1, beta, R and L_M are exp(O_g(M)). For *every* M >= 2 there is
a word, so for every L >= e^{2b} the choice M = floor(log L / b) gives M/2 >= (log L)/(4b). This is a bound for all large L.

## 5. Attempts to make the argument prove something false

- **Nested order (control).** On words with x_1..x_M, y_M..y_1 the set {x != y} is recognised *unambiguously* ("outermost mismatch"), so the conclusion would be false. The argument breaks at Lemma 5, where it should:
  the diagonal pairs do not cross, S = {w_1,...,w_M} is allowed, contains W and has only M members, so rank F can be B^M (computed: 16, 36, 27). So the crossing of the diagonal pairs is really used.
- **{a^i b^j : i != j}** (M = 1, ply 1): the inequality reads B <= 1 + rank, and the argument gives only p >= 1/2. Products x_i != y_i in adjacent order are not covered: the zero set and the order are both different.
- **{x_1 != y_1} inside R_m** (unambiguous, crossing order): the zero set is larger than the diagonal, the product matrix has rank B only, and the conclusion is p >= 1/2. No contradiction.
- **Natural cover "exists i: x_i != y_i"** (ply M): rank F <= 1 + M(B-1), product of ranks >= B^M. Consistent with p >= M/2.
- **Non-squares** (a CFL with the same slices as Q): the theorem applies to it as well and gives Omega(log L). I know of no grammar for it with smaller ambiguity. The Lean-checked result already excludes finite ambiguity on these slices, and its per-slice
  bound ceil(m/2) is consistent with M/2 (the new bound is weaker by at most 1/2 in ply, but it controls the length).

## 6. Tests

`round7/scripts/check_audit_ambiguity-log.py` (10 s, standard library, written before I ran or opened C's script). No failure.
- A: 19,540 non-commuting context pairs, N = 3: always 8 different trees; 80 collisions for general words (G1).
- B: 1,740 random pieces with exact membership and a base point generic for the forms of that piece (M = 1, 2, 3; true H, beta). With W not in span S the box is always missed (1,034). Of the 151 pieces that meet the box, 123 have rank 2M and 28 have rank 2M-1
  (19 of these with S larger than S'); columns always depend only on the class, and all class bounds hold. The rank 2M-1 sample is small.
- C: the covers of sec. 5. D: |I| computed exactly for M = 2: 781 (K = 2) and 15,222 (K = 3), Lemma 5 checked on every member; Lemma 7 on 3,000 lists with the relation taken from minors.
- E: a CNF grammar for the non-squares, times D_3 (207 nonterminals, 32 ring nonterminals, 361 skeletons): (S1)-(S3), Prop. 4, (3.1) and (5.1) on all 625 points with entries <= 5; here kappa was set to 3, not to its true value.
- C's own script was rerun: all checks pass (45 s). Not testable: the full chain with the true constants. The verdict rests on reading the proof.

## 7. Checklist

Inherent statement (all cycle-free G with L(G) = Q): yes. Slice regular and identity exact: yes. Transductions: none, only intersection with a regular language. Primitivity of witnesses: exact by Lemma 1, no pumping of primitive words. Ogden: not used.
Language preserved by CNF: up to epsilon, which is not in Q. Computation as proof: no. Circularity: none. Second-hand claims: none; the outside facts are standard. Constants depend on G and are not uniform over all grammars, as in Theorem P.
**Remaining action for C:** insert the proof of G1.

## 8. Follow-up: the inserted repair (2026-12-27 22:56 UTC)

I compared the audited version (dd30a3d) with commit 62e6c00 by `git diff`. Three changes to the text of the proof, plus the status line:
1. sec. 3: claim (G1) and its proof were inserted, and the 2^N step now cites it. The text is a correct transcription of the repair in sec. 2, and it is applied correctly: the products use each letter of kappa_1 and kappa_2 exactly N times, counted with multiplicity.
2. sec. 2: "Nonterminals that derived only epsilon are now useless and are dropped." Correct (remark (i)).
3. sec. 6: the "+1" in the count in Lemma 10. Correct (remark (ii)).
Nothing else in the proof changed. **G1 is closed; the audited verdict applies to the version in 62e6c00.** The proof of G1 was written by me, so its independent check is C's (registry, C wave 2).
