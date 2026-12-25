# The CF predictor lemma: where it holds, a counterexample, and the corrected target

**Date** 25 Dec 2026. **Status** [written proof, unaudited] for Theorem A, Proposition B and Proposition C. [computational] for §5. [conjecture] in §6. Continues [predictor](predictor.md), §5 item 1. This does not resolve the problem.

**Summary.**
- The CF predictor lemma in the form Case A needs (uniform over the trunk's adaptively chosen phase j) is **false**. The linear language Y_run = {aᵐ b v b aʳ : m > r ≥ 1} predicts with a deep lift of length ≥ 2n, at some phase, for about 60% of random w at every n tested up to 4096 (Proposition C).
- What holds unconditionally is that lifts shorter than n cannot predict deep at a fixed phase, for any language at all (Theorem A).
- At a fixed phase a CF language can still be a deep short predictor with only polynomially small probability (Proposition B). So the exponential tail of the regular case does not extend to CF.
- In the dead-trunk configuration the start of the clean sibling is not free: it sits just after the flipped letter, which the prover chooses. The corrected target is therefore the **pinned predictor lemma** (§6), and Y_run does not contradict it.

Notation follows predictor.md. Y is a language and j a phase. A lift is a clean segment w^∞[p−tn−k', j) ending at phase j, with residue k = (j−p) mod n. Y *predicts at j* when (i) Y contains some lift ending at j and (ii) every lift ending at j that Y contains starts at a phase p with w[p−1] = b. Throughout, the flipped letter is c̄ = a. Write Start_Y(j) for the set of start phases of lifts in Y ending at j.

## 1. Exact computation

For a CNF grammar H, the triples (A, p, q) such that A derives a nonempty clean segment from phase p to phase q are the productive nonterminals of the product of H with the n-state cycle automaton of w. A bitset fixpoint computes them. Refining by the number of complete turns (0, 1, ≥ 2) gives the triples realised by segments of length ≥ 2n. `scripts/check_cf_predictor.py` implements both and cross-checks them against CYK on all lifts up to length 4n (respectively 2n…5n): 0 mismatches over 300 (respectively 200) random grammar/word pairs. All statements below about "every lift" therefore cover lifts of unbounded length.

## 2. Short lifts never predict deep at a fixed phase (any language)

**Theorem A.** Let Y ⊆ Σ⁺ be any language and fix j. There is ε_Y(κ) → 0 as κ → ∞, independent of n, such that for uniform w ∈ Σⁿ:

    Pr[ Y predicts at j and contains a lift of length < n with residue ≥ κ ] ≤ ε_Y(κ).

*Proof.* Put g_i = w[j−i] for i = 1…n. These are i.i.d. uniform. A lift of length k < n is x_k = g_k⋯g_1, so whether it is in Y depends on g_1…g_k only. Its preceding letter is g_{k+1}. Extend g to an infinite i.i.d. sequence and let S = {k ≥ 1 : g_k⋯g_1 ∈ Y}, with elements s_1 < s_2 < … (possibly finitely many). S does not depend on n. Each s_i is a stopping time for F_k = σ(g_1…g_k), and g_{s_i+1} is independent of F_{s_i}. Hence

    Pr[ s_m ≤ n−1 and g_{s_i+1} = b for all i ≤ m ] ≤ 2^{−m}.

Prediction forces g_{s+1} = b for every s ∈ S ∩ [1, n−1]. If S ∩ [κ, n−1] ≠ ∅ and fewer than m elements of S lie below n, then some s_i with i < m lies in [κ, ∞). So the probability is at most

    ε_Y(κ) = inf_m ( 2^{−m} + Σ_{i<m} Pr[κ ≤ s_i < ∞] ),

and each term tends to 0 as κ → ∞. ∎

So any deep prediction must come from lifts that wrap around, i.e. lifts containing the preceding letter at internal position n−1. Theorem 1 of predictor.md was the quantitative regular version, with an exponential tail covering all lifts.

## 3. CF tails are polynomial, and short predictors occur at √n phases

**Proposition B.** Let Y = a·D, where D is the Dyck language with a = "(" and b = ")" (the empty word allowed). For fixed j, Y contains exactly one short lift, at residue τ = the first time the walk s_i = Σ_{l≤i}(±1, + for g_l = b) hits −1. Consequently Pr[Y predicts at j with residue ∈ [κ, n)] = ½·Pr[κ ≤ τ < n] + o(1) ≍ κ^{−1/2}. The expected number of phases j at which Y predicts with residue ≥ n/8 is ≍ √n.

*Proof.* g_k⋯g_1 ∈ a·D iff g_k = a and g_{k−1}⋯g_1 is Dyck. The second condition says every suffix has at least as many b as a, with equality for the whole word. That is, s_i ≥ 0 for i < k and s_{k−1} = 0, and then g_k = a gives s_k = −1. So k = τ. The preceding letter g_{τ+1} is fresh, so it is b with probability ½. The tail Pr[τ ≥ κ] ~ (2/πκ)^{1/2} is the classical one. Long lifts contribute only when the periodic walk satisfies extra constraints. They change Pr by o(1), and the scan in §5 finds that no long lift is ever accepted at a deep residue. Summing over the n phases with κ = n/8 gives ≍ √n. ∎

Two consequences:
1. Theorem 1's exponential tail does not extend to CF.
2. A union bound over phases cannot be fed from fixed-phase bounds for short lifts. The trunk picks its phase, and this one language is a deep short predictor at √n of them.

Case A of predictor.md provides lifts of length ≥ 2n, which removes this particular language: a·D never predicts deep with a long lift (§5). But short-sibling gadgets of this kind are exactly what Case B (long trunks, short siblings) has to defeat.

## 4. Counterexample to the free-phase CF predictor lemma

**Proposition C.** Let Y_run = {aᵐ b v b aʳ : m > r ≥ 1, v ∈ Σ*}, a linear CFL:

    Y → aYa | aKa,  K → aK | aH,  H → bGb | bb,  G → aG | bG | a | b.

Let R ≥ 2 be the longest cyclic a-run of w, and let j = s′+R−1, where s′ starts any a-run of length ≥ R−1 (j may lie inside that run). Then Start_{Y_run}(j) is exactly the set of starts of the runs of length R. Each of them is preceded by b, so Y_run predicts at j. Its accepted lifts have every length ≡ j−s (mod n) that contains both delimiting b's, for every start s of a longest run, so in particular they include lifts of length ≥ 2n. The probability that some such pair (s, j) has a deep residue j−s is bounded below by a positive constant. Exact simulation gives 0.61, 0.58, 0.60, 0.57 at n = 96, 256, 1024, 4096 (the script reruns 256, 1024, 4096: 0.60, 0.57, 0.57).

*Proof.* A lift u ending at j lies in Y_run iff
- it ends with b aʳ, which forces r = R−1 (the last b before j is just before s′); and
- it starts at a phase p whose a-run, from p onwards, has length m > R−1, i.e. m = R.

So p is the start of a longest run, and w[p−1] = b because p starts a run. This gives (ii), and (i) holds with every length. Lower bound: with probability bounded away from 0 there are at least two runs of length ≥ R−1, one of length R. Their positions are asymptotically independent and uniform, so the residue is deep with probability 1−O(κ/n). ∎

For comparison, requiring the longest run to be unique and to exceed the second by exactly 1 gives ≈ 0.32 (Poisson ≈ 0.36). The fixpoint scan agrees with the characterisation above on 120/120 random words with n = 24, 48.

**What this kills.** predictor.md §5(1) was stated at a fixed phase j, where Y_run succeeds only with probability O((log n)/n). But the trunk chooses j adaptively, so Case A needs Pr_w[∃ j: Y predicts at j with a deep lift of length ≥ 2n] → 0. That uniform version is false. In dead-trunk terms, the fragment X → B C with B = Σ*a (dead, since the clean segment ends with w[i−1] = b) and C = Y_run satisfies Corollary 4 at that edge whenever the flip sits just before the start s of a longest a-run. A CF language can compare the first and last runs of its yield. That nested length comparison locates a scale-adaptive feature (the maximum run), and maximality makes the start unique without any copying.

## 5. Checks

`python3 scripts/check_cf_predictor.py` (standard library, about 5 min). Survey of 400 random CNF grammars with 2–4 nonterminals and 6 words each:

| n | Pr[(P) at j=0] | Pr[(P), deep accepted lift of length ≥ 2n] |
|---|---|---|
| 12 | 0.086 | 0.0017 |
| 24 | 0.073 | 0.0004 |
| 48 | 0.074 | 0 |
| 96 | 0.076 | 0 |

The even palindromes, and concatenations of two of them, give deep long predictions only at n = 12. Designed languages, scanning all phases (w ends in b; "pinned" means the start is fixed at phase 0):

| language | n | mean # phases with deep (P) | Pr[some phase: deep, length ≥ 2n] | Pr[pinned start: deep, length ≥ 2n] |
|---|---|---|---|---|
| a·D | 24, 48, 96 | 4.1, 4.4, 7.3 (≈ √n; 3.8, 5.3, 7.6 at 32, 64, 128) | 0, 0, 0 | 0 |
| Y_run | 24, 48, 96 | 2.5, 2.0, 1.9 | 0.98, 0.74, 0.65 | 0.058, 0.062, 0.025 |

Large n uses the exact characterisation of Proposition C, which the script asserts equal to the fixpoint verdict on every sampled word: the free-phase probability stays at about 0.6 for n = 96…4096. With a pinned start it decays, roughly like (log n)/n: the pinned start must itself start a longest run.

## 6. Corrected target: the pinned predictor lemma [conjecture]

In the dead-trunk configuration the clean sibling C starts at i, just after the flipped letter. The prover chooses the flip, so i is a fixed phase and only the end j is adaptive. The lemma the argument needs is:

**Pinned predictor lemma.** For every CFL Y and every fixed phase i, conditioned on w[i−1] = b,

    Pr_w[ ∃ j : Y ∋ w^∞[i, j) with length ≥ 2n and j−i deep (mod n), and Y predicts at j ] → 0.

If it holds, the expected number of flip positions served by a fixed sibling language is o(n), and finitely many nonterminals cannot serve all flips. Y_run serves only the flips just before the start of a longest run, i.e. O(1) of them. a·D serves none with long lifts. Random grammars serve none at n ≥ 48.

The pinned lemma is what a proof must use: the prover's freedom to put the defect at a typical position rather than next to a statistically extreme feature of w. Any counterexample has to certify the start of a typical phase from the end of the yield. Comparing extreme features (runs, maximal mirrors) cannot do that, since a typical start is not extreme. No proof is known. Theorem A shows the proof must rest on the wrapped part of the lift.

**Effect on predictor.md §5.** Item 1 is replaced by the pinned lemma. Items 2 (near-power loophole) and 3 (Case B) are unchanged. Proposition B shows Case B cannot be handled by fixed-phase bounds on short siblings.
