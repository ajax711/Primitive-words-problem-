# Local detectors: what one trunk node or edge can certify

**Date** 25 Dec 2026. **Status** [computational] for §1. [written proof, unaudited] for Propositions D and E and the valuation barrier. [assessment] in §4. Continues [cf-predictor](cf-predictor.md) and [dead-trunk](dead-trunk.md). This does not resolve the problem.

**Summary.**
1. A search over 6000 small grammars finds no counterexample to the pinned predictor lemma (§1).
2. The first-return language is a pinned *short* predictor at every start (Proposition D). So Case B cannot be closed edge by edge.
3. The centered language T = {x a y : |x| = |y|} makes every node on the trunk dead, at every flip and with any margins (Proposition E). Together with a companion on the right, it satisfies every local condition the dead-trunk program extracts, at the root too.
4. More generally, for each n there is a fixed CF language (it depends only on v_s(n)) that contains every single-flip word of w^K and no power of any word of length n (the valuation barrier, §3).

Consequence: a successful single-flip proof must use n whose s-adic valuations are unbounded for every prime s | K, and must choose the flip adaptively. No lemma about a single trunk node or edge, stated for a fixed residue class of n, can close the program.

## 1. Pinned predictors: search [computational]

`scripts/search_pinned.py SEED TRIALS` draws random grammars with 2–4 nonterminals. They mix linear rules A → xBy, binary rules and terminal rules. For each it measures, with the exact fixpoint of cf-predictor §1, the pinned rate: Pr_w[there is a phase j with a deep accepted lift of length ≥ 2n starting at phase 0, and the language predicts at j]. Results (4 seeds × 1500 grammars):
- 18 of 6000 grammars reached a rate ≥ 0.12 at n = 24.
- At n = 48 every one of them dropped to ≤ 0.05 (counts: 0.00 ×7, 0.03 ×9, 0.05 ×2), so none qualified for the n = 96 stage.
- The designed Y_run decays too: 0.058, 0.062, 0.025 at n = 24, 48, 96.

This is evidence for the pinned lemma, not a proof.

## 2. Short siblings: the first-return language

**Proposition D.** Let E = {u ≠ ε : #a(u) = #b(u), and no proper nonempty prefix is balanced}. This is CF: E → aDb | bD′a with D, D′ Dyck languages. Fix a start i and let j be the first return of the walk s_t = Σ_{l<t} (+1 for a, −1 for b) from i. Then Start_E(j) = {i}: the only clean segment of E ending at phase j starts at i, whatever its length. No lift of length ≥ 2n lies in E. So E predicts at j, with start i, whenever w[i−1] = b.

*Proof.* A clean segment from p to j lies in E iff p is at the level of j and the walk does not visit that level strictly between p and j. That makes p the last visit before j, which is i. A first return after ≥ 2n steps is impossible: over a period the walk changes by D = #a(w) − #b(w). If it stays strictly on one side for n steps, then D ≠ 0 has that side's sign, and the second period repeats the first shifted by D, so it stays on that side. ∎

`scripts/check_local_detectors.py` confirms Start_E(first return) = {i} and that no lift of length ≥ 2n is accepted, on 102/102 random words (n = 16, 24, 32).

**Consequence for Case B.** Take the trunk X_l = Σ*·a·E^l. The siblings are single excursions, and the defect is a b→a flip at i−1. X_l contains the defect window [h, j_l), and contains no clean segment of its phase class, since the l excursions before j_l lead back to i and w[i−1] = b. So every Case-B edge satisfies dead-trunk Theorem 2 and Corollary 4 for as long as the walk keeps returning to its level. This stops only when the drift takes over. Beyond that point the cumulative right part is a long language, and the edge question becomes the pinned long predictor for the *composite* sibling language. Case B therefore cannot be settled by bounds on short siblings, pinned or not.

## 3. Centered detectors and the valuation barrier

**Proposition E (odd n).** Let T = {x a y : |x| = |y|}, so T → σTσ′ | a for σ, σ′ ∈ {a, b}, and let n be odd. Flip a b at position f of w^K to a. Every window [f−d, f+d+1) gives a node of the linear trunk T → σTσ′, and every such key is **fully dead**: T contains no clean segment from phase f−d to phase f+d+1, of any length.

*Proof.* A clean segment of that class has length ℓ = 2d+1+tn, which must be odd to be in T. Since n is odd, t is even, so the centre is at phase f+tn/2 ≡ f, which carries the letter w[f] = b ≠ a. ∎

At the root, let Y = {z : |z| odd, the middle letter of z is b}. For K even, S → T Y derives α = (w^K with w[f] flipped), with T covering [0, 2f+1). Corollary 4 holds at this edge too.

**Claim.** T·Y contains no power of any word of odd length.

*Proof.* If v^s = xz with |x|, |z| odd, then |v^s| is even, so s is even (|v| is odd). The middle of z lies exactly |v^s|/2 = (s/2)|v| positions after the middle of x, so the two middle letters are equal. Hence they cannot be a and b. ∎

So for odd n, a CF grammar that contains every single-flip word of every w^K (K even) satisfies **all** conditions the dead-trunk program extracts from G ⊆ Q:
- Lemma 1 (no clean power of any rotation of w);
- Theorem 2 (every ancestor key dead);
- Corollaries 3 and 4.

For even n, T is dead at f iff w[f + n/2] = b. The check confirms this exactly (fractions 0.57 and 0.55 at n = 16, 18, and 1.00 at n = 15, 17).

**Valuation barrier.** Let s be a prime and e ≥ 0, and put L_{s,e} = {u : s^{e+1} divides |u|, and u is not an s-th power}. It is CF: "not an s-th power" means some u[t] ≠ u[t + |u|/s], which is a nested length relation, and the length condition is regular.
- If v^t ∈ L_{s,e}, then s ∤ t, so v_s(|v|) ≥ e+1. Hence L_{s,e} contains no power of any word v with v_s(|v|) ≤ e.
- If s | K and v_s(n) = e, then every single-flip word of w^K (|w| = n) lies in L_{s,e}. Its length Kn has v_s ≥ e+1, and the flip breaks period Kn/s.

So for every n, the fixed CF language L_{s, v_s(n)} satisfies everything the method uses for words of length n. No single CF language does this for all n, because v_s(n) is unbounded. Therefore a proof of "every CFG inside Q misses a single-flip word" must take n → ∞ with v_s(n) → ∞ for every prime s | K. This is the precise form of the "modular separators" warning of dead-trunk §7 and of the congruence alternative in cycle-window.

## 4. What a closing lemma must look like [assessment]

Every ancestor (A, h, j) of the defect in every parse is dead at least for clean lengths ≥ 2n: Lemma 1's condition Kn − (j−h) + ℓ ≥ 2n holds whenever ℓ ≥ 2n. The root has margins ≈ Kn/2 around a central flip. So the first ancestor whose window extends at least 2n on both sides of f makes L(A) a **two-margin long detector** at f: it contains α[h, j), and contains no clean segment of class (h, j) of length ≥ 2n. Hence:

**Sufficient condition.** Suppose that for every finite set 𝒯 of CFLs there are infinitely many n (necessarily with v_s(n) → ∞ for all small s, by §3) such that, for some w ∈ Σⁿ, some flip position f admits no two-margin long detector in 𝒯. Then Q is not context-free.

*Proof.* Apply this to 𝒯 = {L(A) : A ∈ V}. ∎

Propositions D and E and Y_run show what detectors can do:
- Y_run catches flips next to extreme features, at density O(1/n).
- Centered and other modular detectors catch flips whose partner letters at fixed fractions of the period line up, at density about ½ per condition once v_s(n) is large.
- Excursion chains catch everything while the windows stay short.

None of these covers all flips once n is highly divisible and f is chosen adaptively (for example with w[f + n/2] = a). The missing theorem is a classification of what a fixed CFL can detect around a typical flip. It is plausibly a statement that CF detectors are combinations of modular tests at fixed fractions and extreme-feature tests, but it is not proved.

## 5. Reduction to a detector classification [written proof of the reduction; the classification is a conjecture]

**Fraction tests.** Let T test the letter at a fixed rational fraction r = p/q of the window, placed on the flip (for example the centre, r = ½). A clean window of the same class has length ℓ = s + tn. Its tested position moves by tnr ≡ k·n/q′ (mod n), where q′ is the number of residues of t allowed by the integrality and parity constraints (for example q′ = 1 for the centre with n odd, and q′ = 2 with n even). T is dead iff the clean windows of every nonzero shift class fail the test, i.e. w[f + kn/q′] equals the true letter for k = 1, …, q′−1. So, over the flip position f, T detects with density 2^{−(q′−1)}.

**Why a test must sit on the flip.** Clean windows with t ≡ 0 (mod lcm of the denominators) read exactly the letters α reads, except at f. So a detector with no test at f accepts some clean window and is not dead.

**Why one fraction is the CF limit (bounded case).** Two tests at distinct fixed fractions force a length relation among three blocks. That is not stratified, so by Ginsburg's theorem the bounded version is not CF (for example {x₁ c x₂ a y : |x₁| = |x₂|, |x₁cx₂| = |y|}). Tests inside free blocks have no fixed fraction. The parse can move them, but they cannot sit on the flip in every shift class.

**Detector classification conjecture.** For every CFL T there are q_T ≥ 2 and ε_T(n) → 0 with the following property, along n with v_s(n) → ∞ for every prime s ≤ q_T. For random w, the set of flips f at which T is a two-margin long detector is, up to density ε_T(n), contained in ∪_{q ≤ q_T} {f : w[f + kn/q] = b for k = 1, …, q−1}. Y_run-type extreme-feature detectors are the ε_T part, and excursion detectors are short, so excluded.

**The classification conjecture implies Q is not CF.** Take 𝒯 = {L(A) : A ∈ V} and q* = max q_T. Choose n with v_s(n) large for all s ≤ q*. Pick a flip f with w[f] = b and w[f + n/s] = a for every prime s ≤ q*. For random w these finitely many conditions have positive density, which exceeds Σ_T ε_T(n). Then f avoids every set in the classification: for each q ≤ q*, the term k = q/s with s a prime factor of q gives w[f + kn/q] = w[f + n/s] = a. So f has no two-margin long detector, and §4 applies. ∎

This is the sharpest form of the single-flip program reached so far. Its open core is the classification: CFLs certify a flip only through one fraction test at the flip, plus o(1) extreme-feature tests. That is a statement about non-bounded CFLs on near-periodic words. The natural tool is pumping along full-period loops: a loop that inserts periods on both sides of the flip in ratio λ produces exactly the fraction tests. Turning that into a proof needs control of where the flip sits in T's own parse, which is the open point.

## 6. Linear detectors: the bridge reformulation [written proof, unaudited]

Let T be linear. Equivalently, T is accepted by a two-head automaton M that reads a window from both ends inward, at nondeterministic speeds, and accepts at the meeting point. Clean windows of class (h, j) of any length present M with the **same** two input streams: w^∞[h, ∞) forwards on the left and w^∞(−∞, j) backwards on the right. They differ only in where the heads meet, and every meeting point automatically has total length ≡ j − h (mod n). Hence:

**Lemma 6.1.** T contains no clean segment of class (h, j) of length ≥ 2n iff M has no accepting run (consuming ≥ 2n letters) on the clean stream pair (h, j).

Let G_w be the finite graph on configurations (state, left phase, right phase) ∈ Σ_M × Z_n × Z_n. Its edges are M's transitions, whose letters are fixed by the phases. Write R(h, j) for "(start, h, j) reaches an accepting meeting configuration in G_w". Detection at a flip f in Case 1 (the flip is read by the left head) means the following. R(h, j) fails, yet the run on α reaches a configuration (σ, f, q) from (start, h, j), takes a transition that reads a on the left where the clean letter w[f] is b, and continues from (σ′, f+1, q′) to acceptance.

Call (σ, p, q) a **bridge** for (h, j) when it is reachable from (start, h, j), has an a-transition on the left to (σ′, p+1, q′), and (σ′, p+1, q′) reaches acceptance. Then:

**Lemma 6.2.** If (h, j) is dead, every bridge (σ, p, q) has w[p] = b. Detection at f needs a bridge with p = f.

*Proof.* A bridge with w[p] = a is a clean accepting run, contradicting Lemma 6.1. ∎

For the centered detector the bridges for (h, j) sit exactly at the shifted centres μ and μ + n/2. This gives the density ½ of §3.

**What the linear classification needs.** A dichotomy for the bridge sets B(h, j), taken over the n² window classes:
- (rich) If many phases carry bridges, then since deadness forces w[p] = b at every one of them, it has probability ≤ n^{−2−ε}, and the union over windows is negligible.
- (rigid) Otherwise the bridges lie at boundedly many fixed fractions of the window, and §5 applies.

The intermediate regime, with about log n bridges, is where extreme-feature gadgets such as Y_run live. Making the dichotomy rigorous is the open step. The difficulty is that the bridge sets depend on letters at the bridge phases themselves, through runs that wrap around.

## 7. Proof search for the classification (30-minute wave, 25 Dec 2026) [assessment, with small written proofs]

Five routes were tried. Each ends at a precisely located gap.

1. **Bounded slices (Ginsburg).** For fixed w and f, the relevant windows lie in P W* W′_f W* S (W′_f is the flipped period) or in P W* S (clean). Both are bounded languages, so their exponent sets in T are stratified semilinear. Generators (q₁, q₂) with both entries positive are exactly the fraction tests of §5. *Gap:* deadness (the clean slice is empty) and acceptance (the flip slice is nonempty) are separate slices, linked only through T's grammar, and the constants depend on n. Ginsburg's theorem says nothing about how they interact.

2. **Interchange across flips [written proof].** If an f-detection and an f′-detection (same w) have nodes with the same key (nonterminal, start phase, end phase), one with the flip below it and one clean, then swapping subtrees gives a clean window of the dead class, a contradiction. So the trunk keys of every detection avoid every key that occurs as a clean subtree in any T-derivation of a flipped window. The centered detector survives because its only clean subtrees are single letters.

3. **Self-similarity.** Inside T, the path from the flip leaf to T's root is itself a dead trunk: every key is dead with respect to T's own derivations, by the argument of dead-trunk Lemma 1 with T in place of G. So classifying T's detections is the dead-trunk problem again, for a smaller grammar. It splits exactly as before:
   - (i) trunk edges with long clean siblings, which need the pinned long predictor lemma (cf-predictor §6);
   - (ii) trunks with only short siblings. With bounded emissions these are two-head automata on periodic streams, which need the rich/rigid bridge dichotomy of §6.

4. **Counting dead keys (branching).** A key is dead with probability δ_A(p, q), and the parse has about n·|rules| choices of next key at each trunk level. Rigid nonterminals (centered, fraction tests) have δ bounded below, but along a trunk they repeat the *same* letter conditions. Rich nonterminals impose fresh conditions, but the trunk survives whenever n·δ ≫ 1. Counting kills a trunk only if dead keys of rich nonterminals have δ ≪ 1/n. That is plausible (deadness must hold for every length) but it is exactly route 3(i) again.

5. **Long-range invariant tests (why only fractions) [written proof sketch].** A test position determined by the content of the streams from one end lies within one period of that end, or of a length-determined position, because the streams are periodic and walk statistics drift by D per period. That is the argument used for E in Proposition D and for the level-r tests tried here. Positions determined by the window length are affine in ℓ = s + tn with rational slopes (stratification). Extreme comparisons (Y_run) anchor the ends, not the flip. This is why the classification is the right conjecture, but it is not a proof for unbounded CFLs.

**Conclusion of the wave.** The missing link does not lie below the conjecture. Given the dead trunk it is *equivalent in shape* to the original problem, restricted to one nonterminal, and it splits into the same two open lemmas: the pinned long predictor and the rich/rigid bridge dichotomy. No proof of either was found. Neither the 6000-grammar search nor the designed families gave a counterexample.
