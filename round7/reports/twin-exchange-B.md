# Exchange at the twin ring: the chain model is empty, and light types occur in a fixed grammar

**Date:** 2026-12-28 (UTC), agent B, wave 6 (reopened route B13). **Status:** Theorem X and Proposition H [written proof, awaiting audit]. **No result** in the sense of prompt §7.
**Check:** `round7/scripts/check_twin-exchange-B.py` (about 3 s).

> **Status update (2026-12-28).** Theorem X and Proposition H are [audited], correct (`audit-twin-exchange-B.md`, agent D). The union argument in §2 for the weight lemma had a gap: G₀ may share types with H. D's repair uses ratios 2^t, 2^{t+1} above K(G₀); it is [audited], correct (`audit-of-twin-audit-B.md`).

**Summary.** New idea for Lemma U: cut two parse trees at the ring that pumps x_1 and y_1 together, and exchange the insides. The inside carries the x-chain, the outside the y-chain.
1. **Theorem X.** For a fixed grammar with L(G) ⊆ Q, the chain skeletons that serve one base point x use at most 4g different forms, for every M. So they always leave some x ≠ y in a shell of bounded radius uncovered. Hypothesis (H1) of `global-ply.md` Cor. 5, and (H1′) of `audit-global-ply.md` §5, therefore hold for **no** grammar for Q. Both statements are vacuous, and (H2), (H3) no longer matter.
2. **Proposition H.** One fixed unambiguous grammar H with L(H) ⊆ Q covers all but a fraction ≤ 1/R of every shell, for all M at once, with 4^{M−1} types of pairs. So the weight lemma (`sparsity.md` §5) is true only if every unforked grammar for Q has ambiguity above M^{o(1)} on shells. It cannot be a step towards that statement.

Neither gives an ambiguity bound: real grammars for Q must use other shapes than chain skeletons, and Theorem X says nothing about those.

Notation is that of `ambiguity-log.md` and `global-ply.md` §4. Ratio words are over A ⊂ {1,…,K}², and ψ_s is the form of s, with coefficient 1 at u_1.

## 1. Theorem X

> **Theorem X.** Let G be cycle-free with L(G) ⊆ Q and no G_m forked, g the number of nonterminals of G″, h := 4g+1. There is R_G such that for all R ≥ R_G and all M ≥ h some z = (x,y) with x ≠ y and all coordinates in [R,2R) lies in no set c_τ + ℕV_τ of a chain skeleton τ of G_{M+1}.

*Lattices.* For s ∈ A^{M−1} let Λ_s ⊂ ℤ^M be spanned by e_1 and a_l e_l + b_l e_{l+1}. It has full rank. Put q := (K!)^{h−1}. Then q·e_j ∈ Λ_s for j ≤ h: with P_1 = 1, P_{j+1} = b_j P_j we get P_{j+1}e_{j+1} ≡ −a_j P_j e_j ≡ 0 by induction, and P_j divides q.
Let 𝒟 := q·ℤ^h × {0}^{M−h}. So 𝒟 ⊂ Λ_s for all s. Similarly N := (K!)^M satisfies Nℤ^M ⊂ Λ_s for all s.

*Step 1 (cut).* Let τ be a chain skeleton with word s and sign ε, and N_τ the top node of its twin ring path. Its label is (p,A,q) with p, q fixed (the b-states of blocks x_1 and y_1, since the turn has both entries nonzero). So there are ≤ g labels.
The yield of N_τ starts in block x_1, ends in block y_1, and contains all letters a in between.
- A ring node for {x_l, x_{l+1}} has its yield between these two blocks, and that yield contains the a of block x_{l+1}. So it is comparable with N_τ and lies below it.
- A ring node for {y_l, y_{l+1}} has a yield containing the a of block y_{l+1}, which is not in the yield of N_τ, and no a of the x-half. So it is incomparable with N_τ, that is, outside.
- The ring of v\* is either below N_τ or not.

The *class* of τ is (A, ε, position of v\* ring). There are at most 4g classes.

*Step 2 (exchange).* Let τ_1, τ_2 be chain skeletons of the same class, with words s and t. Put the subtree of τ_1 at N_{τ_1} into the context of τ_2 at N_{τ_2}. The labels agree, so this is a tree of G_m, and it stays one when the rings are pumped. It contains exactly the x-rings of τ_1, the y-rings of τ_2, one twin ring and one ring of v\* with sign ε. So all points of

 c + ℕ{twin, v\*, x-edges of s, y-edges of t}, c = in(τ_1) + out(τ_2),

are exponents of words of L(G) ⊆ Q, and none of them lies on Δ. Blocks x_l and y_l with l ≥ 2 are entirely inside resp. outside. So c_x agrees with the x-part of c_{τ_1} modulo ℤe_1, and c_y with the y-part of c_{τ_2} modulo ℤe_1.

*Step 3 (one form per class and base).* Fix x. Suppose τ_1 covers (x, x−δ_1) and τ_2 covers (x, x−δ_2), δ_i ∈ 𝒟, same class, ψ_s ≠ ψ_t. From the coverings, x ∈ c_x + Λ_s, and x − δ_2 ∈ c_y + Λ_t, so x ∈ c_y + Λ_t because 𝒟 ⊂ Λ_t. The same holds with τ_1 and τ_2 exchanged.
The cone {w : all chain coefficients and the roots for s and for t are positive} is open and nonempty (choose w_M = 1 and w_l > K·w_{l+1} downwards). So it contains an integral w with ψ_s(w) ≠ ψ_t(w). Put u = x + Nn·w with n large.
Then u − c_x ∈ Λ_s and u − c_y ∈ Λ_t. Since e_{x_1} and e_{y_1} are integral combinations of the twin and v\*, (u,u) − c has integral coefficients.
The chain coefficients tend to +∞. With roots A = ψ_s(u − c_x), B = ψ_t(u − c_y), the coefficients of (twin, v\*) are (B, A−B) for ε = + and (A, B−A) for ε = −. Now A − B = Nn(ψ_s(w) − ψ_t(w)) + O(1).
If ε(ψ_s(w) − ψ_t(w)) > 0 all coefficients are ≥ 0 for large n, and (u,u) lies in the exchanged set, a contradiction. Otherwise use the other exchange (inside of τ_2, context of τ_1), where s and t change roles and the sign is reversed. So one of the two exchanges is unsound. Hence ψ_s = ψ_t.

*Step 4 (uncovered point).* So for each x the chain skeletons covering points (x, x−δ), δ ∈ 𝒟, have at most 4g = h − 1 forms. Restricted to the first h coordinates and cleared of denominators, these are h − 1 forms with integer coefficients ≤ K^{h−1}.
They have a common zero η ∈ ℤ^h∖{0} with ‖η‖_∞ ≤ (h−1)!·K^{(h−1)²} (minors of a maximal independent subsystem). Put δ = qη and R_G := 2·max‖δ‖_∞ + 2, the maximum of the bound, which depends on G only.
For R ≥ R_G take x = ⌊3R/2⌋·𝟙, y = x − δ; both lie in the box and x ≠ y. If a chain skeleton covered (x,y), its form would be one of the forms above, so ψ(x−y) = 0. But chain skeletons satisfy εψ(x−y) > 0. ∎

*Where the fixed grammar enters:* only through the number 4g of classes, which does not depend on M. The argument allows words that depend on x (light types); it bounds the forms per base point, not in total.

## 2. Proposition H: light types in a fixed sound grammar

Rules (letters a, b; the other symbols are nonterminals; Λ is the empty word):

 S → aab N G,  N → bNb | P G aab | G aab P,  P → bP | b,  G → Λ | E G | I G,  E → b E bb | abb,  I → b I bbbb | ab | abbb.

For x ∈ ℕ_{≥1}^M compute from the right: v_M = x_M − 1; λ_l = ⌊v_{l+1}/r⌋ with r = 2 if v_{l+1} is odd and r = 4 if it is even; v_l = x_l − 1 − λ_l. If all v_l ≥ 0, put h(x) := v_1; otherwise h(x) is undefined.

> **Proposition H.** The grammar is unambiguous. It generates the words a·ab^{x_1}⋯ab^{x_M}·a·ab^{y_1}⋯ab^{y_{M′}} (M, M′ ≥ 1) with h(x), h(y) defined and h(x) ≠ h(y). All of them are primitive. On R_{M+1} it covers every shell point except at most a fraction 1/R, and all 2^{M−1} × 2^{M−1} pairs of ratio words occur.

*Proof.* E generates b^λ a b·b^{2λ+1}, and I generates b^λ a b·b^{4λ} and b^λ a b·b^{4λ+2}. So b^{v}G generates exactly the sequences with chain data as above and first value v. Each value v_{l+1} has exactly one admissible (r, digit, λ), so reading from the last block gives a unique parse. N compares v_1 of the two halves; the words with equal values are not generated.
*Primitivity.* The word has exactly two cyclic occurrences of aa, so if it is a proper power it is a square of its first half; then x = y and h(x) = h(y).
*Coverage.* On the shell every λ is ≤ (2R−2)/2 = R − 1, so h is defined. For fixed y and x_2,…,x_M, at most one of the R values of x_1 gives h(x) = h(y). The parity of each v_l can be chosen freely, so all words occur. ∎

The matched pairs (same word on both sides) give 2^{M−1} chain types with sign ±. Each uses only half of the digits per edge, so its weight is 2^{−2(M−1)}.

**Consequences.**
- D's remark that "y must copy a word computed from x" is not an obstacle for a grammar: x and y each follow their own rule, and only the two roots are compared.
- *Weight lemma.* Let G₀ be an unforked grammar for Q with ambiguity ≤ M^{o(1)} on shells. Then the disjoint union of G₀ and H (new start symbol) generates Q, has ambiguity at most one more, is unforked, and has 2^{M−1} types of exponentially small weight. So the weight lemma's conclusion fails for the union. **The weight lemma is thus equivalent to the statement that no such G₀ exists.** It gives no foothold.
- H is consistent with Theorem X: it uses one word per base point x, and misses the points with h(x) = h(y).

## 3. What this does and does not give for Lemma U

- *Closed:* the chain model. No bound can come from Cor. 5 or its version by pairs, since their first hypothesis is false for every grammar for Q.
- *Not a route to "Q not CF" on these slices alone.* Q ∩ a(ab⁺)⁺a(ab⁺)⁺ **is** context-free: it is this regular set minus the squares, and the set of non-squares is a CFL. So covers by one fixed grammar for all M exist, and only ambiguity can be bounded here.
- *Therefore other shapes are forced.* The known grammar for non-squares compares letters at equal distances. It guesses a position and has ambiguity that can grow linearly (one tree per mismatch).
- *No gain in the bound yet.* Theorem X limits forms per class. In general a class must also record which blocks (x_i, y_j) the crossing ring joins, which gives up to g·M² classes. Polylogarithmically many forms at different (i,j) are then still allowed, so nothing beyond log L follows.

**Exact failing step.** To extend Step 2 one exchanges skeletons whose crossing rings sit at (x_i,y_i) in slice M and at (x_{i′},y_{i′}) in slice M′. The result lies in some R_{m″} only if M − M′ = 2(i − i′); otherwise the two halves have different numbers of blocks and the word is primitive for free. When it does hold, the new crossing ring joins blocks with different indices, and the skeleton need not contain the diagonal direction in the same way. I have no argument that such a skeleton is unsound.

> **Next lemma (aligned positions)** [open]. Let G be cycle-free, unforked, L(G) ⊆ Q. Is there a bound C_G such that, for a positive fraction of all M, the skeletons of G_{M+1} with exactly one crossing ring, placed at blocks (x_i, y_i), use at most C_G different indices i near a given base point?

A positive answer would extend Theorem X to all skeletons with a single crossing ring. It would still leave skeletons with several nested crossing rings, which the non-square grammar uses.

## 4. Evidence and limitations

- Script, part A: 1,446 random pairs of words with different forms (ratios a, b ≤ 3, M ≤ 6), offsets in the class of a common x: one of the two exchanged sets always contains a diagonal point. This tests Step 3, not Steps 1 and 2.
- Part B: tree counts of H agree with the formula on 3,720 words (2,244 accepted, one tree each, all primitive), and on all words of length ≤ 10. Shells: M = 3, R = 6 covers 40,148 of 46,656 points; M = 4, R = 4 covers 51,878 of 65,536.
- "Chain skeleton" is meant exactly as in `global-ply.md` §4: V_τ is the chain basis with twin vector (1,1) at (x_1,y_1), and nothing else. Extra rings or other twin vectors are not covered.
- The unforked assumption is needed for skeletons to exist; in the forked case the ambiguity is exponential anyway.
