# audit-fold-kernel-A (auditor D)

Date: 2026-12-28 (UTC). Audited: `round8/reports/fold-kernel-A.md` (A wave 15, agent A3): Lemma K and Theorem F
[written proof]. §4 is an assessment and not audited. Scripts: A's `check_kernel-lemma_A.py 60` (2170 pairs, 0
violations) and `check_fold-kernel_A.py 200` (160/160 agree) rerun; mine: `round8/scripts/check_audit-fold-kernel-A.py`.

**Verdict: correct** ([audited]). Theorem F is a theorem about token-synchronous derivations only. It is not a
non-CF statement, and A states this scope correctly.

1. *Lemma K.* For x ∈ K and m ∈ M, xm ∈ K and xm ≤_R x. Stability of finite monoids then gives xm R x, so
   (ab)^n = a·(b(ab)^{n−1}) R a. e = (ab)^ω is an idempotent with e R a, hence a = eu and ea = a. When N is a multiple
   of the period of ab and at least its index, (ab)^N = (ab)^ω. Correct. (The Rees-coordinates remark in the proof
   is more than needed, and it is right.)
2. *Reduction to a finite monoid (pressure point 1).* R_c = {(X, Y) : X ⇒* tok_L(c) Y tok_R(c)} is a relation on the
   finite nonterminal set. Nested composition of spine segments is relation product, so a synchronous derivation of
   the fold exists iff (X₀, X_end) ∈ R(s) for some X₀ reachable as S ⇒* tok_{t/2} X₀ (or S ⇒* X₀ for t odd) and some
   X_end ⇒* (central fixed token or ε). The boundary data (start token, central token) are separate from the chord
   part. For w^k they are literally the same tokens: the first fixed token t/2, and the central one at
   t/2 + kn/2 ≡ t/2 + n/2 (mod n) because k is odd. Correct.
3. *Chord sequence of w^{2N+1} (pressure point 2).* I checked (s c₂ s̄ c₁)^{(k−1)/2} s, with s̄_u = swap(s_{n/2−u}),
   c₂ = the doubled token t/2 + n/2 and c₁ = the doubled token t/2, both by hand (chord j = n/2 + u pairs positions
   t/2 − (n/2 − u) and t/2 + (n/2 − u), using n/2 ≡ −n/2) and by brute force: 3000 random token vectors (n even ≤ 24,
   every parity of t, k ∈ {3, 5, 7}), chord sequence and both fixed tokens, 0 mismatches. Relation of the chord
   part: a(ba)^N = (ab)^N a = a. Correct.
4. *Randomness and union bound (pressure point 3).* For j ≤ ⌊m/2⌋ − 1 the 2(⌊m/2⌋ − 1) positions t/2 ± j lie in an
   interval of length < m, so they are distinct mod m. Off the O(K) forced positions (the second copies of p, s and
   the swapped pairs) they are independent uniform bits, since v equals x there up to the four swaps. Disjoint
   blocks of length ℓ₀ each equal y₀ with probability 4^{−ℓ₀}. The union bound 2m·s·exp(−4^{−ℓ₀}m/(2ℓ₀) + O(K)) → 0
   holds for fixed grammars, fixed L, D and fixed K. s ∋ y₀ as a contiguous factor gives R(s) ∈ K(M). Correct.
   The conclusion is existential ("a fraction → 1 of H words"), which suffices: a sandwich must contain all of H.
5. *Does it prove something false? (pressure point 4).*
   - The argument outputs only odd powers w^k with the same boundary tokens and a chord-part relation equal to a.
     So every output really is derived by the same grammar, and that grammar is sound only if no such output exists.
   - NonSq (and its token-fold analogue "the two fixed tokens differ"): the output w^k keeps both fixed tokens,
     so it is accepted, and it is indeed a non-square (k odd). That is consistent, because these languages are not
     inside Q. No contradiction is derived for them.
   - Sound certificates (Lemma D/DF, PS, G_R, WFC, Theorem S's grammar) accept only words whose action stays outside
     K(M): unsaturated counters, bounded pattern counts. Random H words have saturated counters (Theorem V, audited),
     so the theorem says nothing new about the words these certificates accept. Consistent with all audited
     coverage results (O1* by Theorem S: count 1, outside K).
   - Counters mod M are covered: (ab)^N a = a with k ≡ 1 modulo the group parts. This is the "fold + counter mod M"
     case left open in `linear-H-A.md` §4, now closed for synchronous derivations.
6. *Scope.* Not covered: letter-synchronous folds (randomness of the letter chord sequence not proved) and skewed
   derivations (a ∈ K not forced). Both are labelled open by A. Theorem F is therefore A10-2 for H restricted to
   token-synchronous linear derivations. It says nothing about general CFGs.

(linear-H-A.md Props PS and PB were audited earlier: `audit-linear-H-A.md`, correct under the faithful hypothesis.)

## Addendum: §6–7 (A wave 16), Theorem F′

**Verdict: correct** ([audited]) at the level of detail written. A labels the randomness constants "not explicit",
and that label is accurate. §8 (unbounded skew) is a handover and not audited.

1. *§6 (i), (ii).* Acceptance is σ_P · R(chords) · γ_C, where the boundary vectors depend only on the fixed
   tokens, and these are shared by w and w^k. This is what point 2 above uses. The t-odd fold (block s s̄, no c's)
   is part of my 3000-case brute force. Correct.
2. *Overlay chain.* Between events the chords are (a,a). At an event the side that hits b resets its offset to
   (next run + 1), and the other side's offset is |Δ_old|; both reset when Δ = 0. So the state pair, and hence the
   chord sequence, is a function of the labelled Δ-path (A's statement). Check: 2000 random words (runs 3 and 8),
   random letter axes of both kinds: the offset-only dynamics reproduce the letter chord sequence exactly.
   In the first half of the fold the next-run types on the two sides are fresh independent bits (distinct tokens
   mod m), so Δ is a finite Markov chain. A's `check_overlay-chain_A.py 3 5` rerun: one recurrent class of size 17,
   reached from every start.
3. *Monoid M_{Δ*} and the power.* Relations of chord sequences of closed labelled paths at Δ* form a finite monoid.
   s_mid (first to last visit of Δ* in the independent region) contains y₀ between closed paths, so R(s_mid) ∈ K.
   In w^k the dynamics are the same local rule applied to w^k's runs. Every label sequence is a legal chain path,
   and the state at the copy of the axis equals the start state, so s₁ c₂ s̄ c₁ s₀ is a closed labelled path at Δ*.
   Lemma K in M_{Δ*} then gives R(s₀)(a′b′)^N a′ R(s₁) = R(s). Correct.
4. *Union bound.* Per axis, failure is geometric in the Θ(m) events of the independent region; there are O(m(L + D))
   axes. Correct (no constants).
5. *Bounded skew.* The buffer construction (nonterminal, ≤ B pending letters) gives a synchronous derivation in a
   finite grammar with the same boundary behaviour, up to a bounded start. Correct. This covers the letter-level
   certificates (NonSq, letter Lemma D, letter WFC).
   Consistency: for NonSq the outputs are odd powers with the same fixed letters, i.e. non-squares, which NonSq
   accepts. No false conclusion follows.
6. *Scope.* H escapes every finite union of Cyc(L(G_i)) ⊆ Q (G_i linear) as far as token-synchronous or
   bounded-skew derivations go. Unbounded skew is open (A §8), and general (non-linear) CFGs are untouched.
   **No result** for the conjecture.
