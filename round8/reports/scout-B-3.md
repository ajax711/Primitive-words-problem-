# scout-B-3: re-scout after O1 closed (B wave 8f, 2026-12-28)

Context: O1 has an audited CF sandwich (WFC(1,1)). My grouping work (grouping-B.md) gives a second sandwich for
O1 words with a prime ≤ 7 dividing n. The live witness candidate is H (hfamily-C.md, Theorem V audited). Positive-side
question: a CF C ⊆ Q containing H. Six new routes, each with a verdict.

| route | idea | verdict |
|---|---|---|
| B3-1 | Prop. G with C = CE_strict on the label word λ. Grouping breaks H's evenness: if the two swap sites differ mod q, some residue-class count is odd, so λ can have odd counts. C is one-counter, hence CF, and substitution keeps CF | **heuristically dead**: only finitely many choices (q, s, f, g, coefficients), each an exact equation on counts ≈ |λ|·P(f) with spread √|λ|, so P(hit) = O(1/√m). FD1 survives only because it has 2m axes to choose from |
| B3-2 | residue-class token counts c^{(s)}_f(v) mod 2 (regular) | **dead**: an odd residue count excludes only even exponents with q \| d. That is NonSq's job, and the obstruction is the odd exponents |
| B3-3 | hierarchical grouping: apply Prop. G to λ, then to λ's label word, …, down to bounded length (labels are finite-state at every level) | **dead (not CF)**: soundness needs uniform groups at every level, i.e. a complete balanced tree, and yields of complete trees include {a^{2^e}}. Each finite depth is CF but only moves the threshold (H reduces to H, grouping-B.md §10) |
| B3-4 | grouping with an unbounded q | **dead**: all groups must have the same unbounded size, which is copy-type |
| B3-5 | exploit near-squareness: if v = x x′ ∈ H had odd exponent k ≥ 3, then x′_i = x_{i+d/2}, so x is within Hamming 4 of a (d/2)-shift of itself and x is a near-cube. Certificate: "x is far from every near-power" | **dead as a CF move**: distance to a shift is a translation comparison (copy-type). NonSq is the only CF translation-type certificate known, and it handles k = 2 only |
| B3-6 | two folds in concatenation, U·V with different centers (two reflections compose to a translation) | **unsound as stated**: Lemma W needs invariance on the whole cycle. On a segment whose length is not a multiple of d, pattern counts carry no divisibility |

Computational side result (route B3-1's ingredient, grouping-B.md §10): G4 certifies all sampled H words up to
2m = 9600 and all sampled near-6th-powers F6 = z′z′zzzz up to |z| = 480 (`check_F6-grouping-B.py`: 4/4 at |z| = 40, 80,
160, 240, 480; WFC(1,6) gets 1/4 at |z| = 240 per hfamily-C §4.3). In both cases the mechanism is "a factor that
occurs once per defect copy, plus not a square" one grouping level down. It fails asymptotically.

**Exact open lemma (positive side), unchanged in substance:** is there a CF C ⊆ Q containing all near-squares
v = x x′ (generic x, two context-preserving swaps)? Every known certificate type, now including grouping/substitution
moves of fixed depth, decides it only below a size threshold.
Next step for me: none with a concrete construction. The routes above are closed with reasons. I stop the
positive-side search here rather than test variations of the same mechanisms.
