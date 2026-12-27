# Scouting report, Agent B (structural route)

**Date:** 2026-12-27 (UTC). **Status:** [assessment], with three small proved [barrier] items (S1–S3; written proofs, unaudited). **No result in the sense of prompt §7.**

**Summary.** Seven routes from structural restrictions to full non-context-freeness were examined. For each, the deduction to outcome 1 or 2 is stated. Metalinearity and finite index have no such deduction; the exact threshold for index is logarithmic (S1). Making the letters unreadable by the finite control (unbounded gaps) looked new, but local comparisons decode them again (S2). B4 (reflection axes) and B6 (bounded run count) were then worked; see `foldaxis-B.md` and `kruns-B.md`. No route survived.

Notation. A vector x ∈ N^n stands for ab^{x_1}…ab^{x_n}; this word is primitive iff x is not invariant under a cyclic shift by a proper divisor of n. "Sandwich for W" means a CFL L with W ⊆ L ⊆ Q. If Q is CF, every W ⊆ Q has a sandwich, so one W ⊆ Q without a sandwich proves outcome 1.

## Routes

**B1. Index growth.** *Statement:* every CFG G with L(G) ⊆ Q has, for infinitely many n, a primitive word of length n with no derivation of index ≤ 1+log₂ n. *Deduction:* outcome 1, by S1. *Barrier:* B1 (each bounded slice has finite index), and nonuniform grammars are small (Q∩Σⁿ has small NFAs). **Killed as a separate route:** by S1 the statement is equivalent to "Q is not CF". "Q is not of finite index" is far weaker and has no deduction.

**B2. Metalinear or width growth.** *Statement:* the metalinear width needed on slices tends to infinity. *Deduction:* none. A CFL need not be metalinear, and no collapse "Q CF ⇒ Q metalinear" is known. **Killed** (restricted class only).

**B3. Uniform palette on (ab*)^n.** *Statement:* for a fixed finite palette of periods, some slice Q∩(ab*)^n has no stratified cover using only that palette. *Deduction:* outcome 1, since a fixed CFG gives a palette independent of n (index §6, uniform skeleton lemma). *Barrier:* the all-counts construction uses only comparisons and signed sums with coefficients ±1. **Killed** [assessment]: from reading its §1, the period coefficients do not grow with n, only the number of skeletons does. The base points were not checked. What remains is the regularity of the skeleton set, which is the whole problem.

**B4. Reflection axes.** *Statement:* a bounded-complexity family W has no sandwich. *Deduction:* outcome 1. *Barrier:* CL1–CL3 were all refuted by reflection certificates. **Top route**, first to learn exactly which families such certificates reach. Result: they reach every primitive word (Theorem A of `foldaxis-B.md`), so no individual word is out of reach; an obstruction must come from uniformity.

**B5. Unreadable letters.** Replace the letters by gaps N, M with N, M → ∞ after G and w are fixed. The finite control cannot then tell the letters apart, and each comparison uses the stack. *Statement:* {x ∈ {N,M}^n primitive : n, N, M ≥ 1} has no sandwich. *Deduction:* outcome 1. *Hoped-for lemma:* a sandwich covers only (2−ε)^n patterns. **Killed:** S2 and S3 refute that lemma.

**B6. Bounded number of runs, at two scales.** *Statement:* for some K, the primitive words (ab^{N_1})^{k_1}…(ab^{N_K})^{k_K}, with all N_i and k_i unbounded, have no sandwich. *Deduction:* outcome 1. *Barrier:* not a bounded slice, so Barrier B1 does not apply. **Killed** for even run lengths ≥ 6 with 4 | n by Theorem C of `kruns-B.md`, which gives a sandwich for each fixed K. The remaining residues are open, but nothing suggests they behave differently [assessment].

**B7. Parikh image of a chosen transduction.** *Statement:* some rational-transduction image of Q has a non-semilinear Parikh image. *Deduction:* outcome 1. **Killed:** contradicts `context-free/reports/closure.md` Thm B (all such images are semilinear).

**Ranking at scouting time:** B4, then B5, then B6; the others were closed at once. After working them, no route is live: B4 gave only a reformulation, B5 is killed by S2 and S3, and B6 by Theorem C apart from the residues above.

## Proved items

**S1 (index threshold) [barrier].** Let G be in CNF. Every w ∈ L(G) of length n ≥ 1 has a derivation in which each sentential form has at most 1+log₂ n nonterminals. *Proof.* Let I(T) be the least index for a parse tree T with n leaves. If n = 1, I(T) = 1. Otherwise the root has subtrees with n₁ ≤ n₂ leaves, n₁+n₂ = n. Expand the smaller one completely first, holding one nonterminal for the other: I(T) ≤ max(1+I(T₁), I(T₂)). By induction 1+I(T₁) ≤ 2+log₂(n/2) = 1+log₂ n, and I(T₂) ≤ 1+log₂ n. ∎ So restricting the index to 1+log₂ n removes no words from any CNF grammar. This is a standard kind of bound; no novelty is claimed.

**S2 (decoding lift) [barrier].** For x ∈ N^{2m} let s(x) ∈ {+,0,−}^m have s_i = sgn(x_{2i−1}−x_{2i}). Let P ⊆ {+,0,−}^* be CF and contain only primitive words. Then L_P = {x : 2m ≡ 0 mod 4, m ≥ 2, s(x) ∈ P} is CF and contains only primitive vectors. *Proof.* CF: substitute the CFLs {ab^iab^j : i>j}, {ab^iab^i}, {ab^iab^j : i<j} for +, 0, − and intersect with a regular set. Primitive: suppose x has a proper period d | 2m. If d is even, s(x) has period d/2, a proper divisor of m. If d is odd, 4 | 2m/d, so 2d is also a proper period of x and is even; use 2d. Either way s(x) is not primitive, a contradiction. ∎ The condition 4 | n is needed: x = (0,1,1,0,1,1) is a square with primitive signature (−,+,0).

**S3 [barrier].** The hoped-for lemma of B5 is false. Take P = {s : #₊(s) = #₋(s)+1}. It is CF, and its words are primitive because a k-th power has k | #₊−#₋. For N > M, a uniform pattern in {N,M}^{2m} has i.i.d. signature letters with probabilities 1/4, 1/2, 1/4. So L_P covers a fraction of order n^{−1/2} of the patterns, by the local limit theorem, with one grammar for all N and M.

**Evidence.** `round7/scripts/check_scout-B.py` (about 1 s): S1's strategy on 20000 random trees; S2 on 62448 vectors.
**Limitations.** B3's closure is a reading of the construction, not a proof. **Next:** `foldaxis-B.md`.
