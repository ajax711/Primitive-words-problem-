# Reflection axes detect every primitive word (Agent B)

**Date:** 2026-12-27 (UTC). **Status:** Theorem A [written proof, awaiting audit]; Conjecture R [conjecture], with [computational] evidence. **No result in the sense of prompt §7:** this neither proves nor refutes that Q is CF.

**Summary.** For every primitive cyclic vector x there is a reflection ρ_c such that x − ρ_c x is primitive (Theorem A). So reflection certificates, which refuted CL1–CL3, have no blind spot among individual words. A witness family that defeats them must do so through unbounded complexity of the difference vector. A run-length-free version (Conjecture R) holds for all binary words of length ≤ 26. If true, it covers all binary words with at most K runs by one CF subset of Q, for each fixed K.

## 1. Theorem A

Let n ≥ 2 and x ∈ R^n, indices mod n. Put (ρ_c x)_i = x_{c−i} and D^c = x − ρ_c x. "Primitive" means not invariant under a shift by a proper divisor of n. Write v_p for the exponent of p in n.

**Theorem A.** If x is primitive, at least n·∏_{p|n}(1 − p^{−v_p}) ≥ 1 of the n axes c have D^c primitive. Conversely, if x is not primitive, no D^c is primitive.

*Proof.* Converse: if x has period d, so does ρ_c x, hence so does D^c.
Let x be primitive and let x̂(k) = Σ_i x_i ω^{−ik}, ω = e^{2πi/n}. For a prime p | n, a vector has period n/p iff its transform vanishes at every k not divisible by p. Since x lacks period n/p, there is k_p with p ∤ k_p and x̂(k_p) ≠ 0.
Suppose D^c is not primitive. Then it has period n/p for some prime p | n (this includes D^c = 0). The transform of ρ_c x at k is ω^{−ck}·conj(x̂(k)), because x is real. So x̂(k_p) = ω^{−ck_p}·conj(x̂(k_p)), and as x̂(k_p) ≠ 0 this fixes c·k_p mod n. So c lies in one residue class mod n/gcd(n,k_p). As p ∤ k_p, p^{v_p} divides n/gcd(n,k_p), so c lies in one class r_p mod p^{v_p}.
Hence every c with c ≢ r_p (mod p^{v_p}) for all p | n is good. By the Chinese remainder theorem there are exactly ∏_p (p^{v_p} − 1) = n∏_p(1−p^{−v_p}) such c. ∎

**Corollary.** For n ≥ 2, w ∈ Q iff some rotation of w has a primitive central difference. The CF part of this test is the pairing of i with c−i. The remaining test, primitivity of D^c, is again a primitivity test, and must be done while the stack holds the pairing. So the corollary is a reformulation, not progress on the main gap.

## 2. Run words and Conjecture R

Let R(D) be the cyclic word of signs of D with equal neighbours merged (undefined for D = 0). For a finite set T of primitive cyclic sign words, let L_T be the set of x whose central D has R(D) ∈ T.

**Lemma 1.** L_T ⊆ Q, and for binary words (and for gap vectors) L_T is linear CF. *Proof.* If x has a proper period d, so do D and its sign vector; the latter is nonconstant because R(D) is defined, D^c is antisymmetric under ρ_c and D ≠ 0. So R(D) is invariant under a nontrivial rotation and is a proper power, contradicting T. CF: a linear grammar emits the pair (i, c−i) and its sign, using the stack to compare gaps; the finite control tracks the merged sign word, which has length bounded by T. ∎

**Conjecture R.** Every primitive x ∈ {0,1}^n, n ≥ 2, has an axis c with R(D^c) primitive.

*Consequence if true.* A binary word with at most K cyclic runs has R(D^c) of length ≤ 2K. So one finite T gives a CF language Cyc(L_T) ⊆ Q containing all primitive binary words with at most K runs. The same L_T on gap vectors covers all primitive x ∈ {N,M}^n with at most K runs, for all N ≠ M at once. For even run lengths this is already known without Conjecture R, by `kruns-B.md`.

**Evidence [computational].** No failure for all binary necklaces with n ≤ 26, all ternary ones with n ≤ 14, or random near-periodic binary words with 4 to 24 runs (88 parameter settings, up to 6000 words each).
**Limit.** It is false for four values: x = (0,1,2,0,1,3) has no such axis (with 36 failing necklaces for n ≤ 8). Theorem A still holds there, so the information lost is the run lengths.

## 3. What this does not give, and the exact gap

Theorem A gives no CFG and no lower bound. A single grammar can use only a fixed regular set of sign sequences along the fold; `R4/reports/fold.md` Prop. B and `R2/r6_build.md` Prop. K show that sound regular fold conditions are exponentially sparse. Those results do not limit grammars that use several folds or do not fold at all.

**Exact unresolved lemma (Lemma U).** For every CFG G with L(G) ⊆ Q there is a primitive word not in L(G), found among the words x for which every sign sequence of D^c, over all axes c, contains all factors of length ≤ f(G). *Failing step:* no argument forces a general G to use a single global fold. By S2 of `scout-B.md`, a grammar can instead read local comparisons and use its stack for something else. Lemma U is stronger than "Q is not CF" and is not a simplification.

## 4. Reproduce

`python3 round7/scripts/check_foldaxis-B.py` (about 1 s, standard library) checks Theorem A with the exact count bound, and Conjecture R, for k=2, n≤15; k=3, n≤10; k=4, n≤8. The larger ranges come from `round7/scripts/check_foldaxis-B_large.cpp` (`g++ -O2`; modes `bin`, `kary 3 14`, `runs 6000`; a few minutes in total; `bin` covers n = 21..26, and n ≤ 20 was run with a Python version of the same test).
