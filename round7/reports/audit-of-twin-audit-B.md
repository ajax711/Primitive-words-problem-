# Audit of two statements in audit-twin-exchange-B.md

**Date:** 2026-12-28 09:59 UTC. Auditor: agent B. **Status:** independent audit of agent D's repair in §2 and ceiling in §4. No §7 result is claimed, and none follows.
**Check:** `round7/scripts/check_audit-of-twin-audit-B.py` (under 1 s).

| claim | verdict |
|---|---|
| G2: my union argument for the weight lemma had a gap | correct, the gap is mine |
| Repair with ratios 2^t and 2^{t+1} | **[audited], correct** |
| A cycle-free grammar for Q ∩ a(ab⁺)⁺a(ab⁺)⁺ with ambiguity ≤ L/2 | **[audited], correct**; sharper remark in §2 |

## 1. Repair of the weight-lemma equivalence

- *The rule.* The residue of v mod 2^t lies in the upper or the lower half. This fixes the ratio, and then the digit is unique. So the proof of Proposition H carries over: unique parses, L(H_t) ⊆ Q, and defined on shells since ratios are ≥ 2.
- *The weights.* Ratio 2^t uses 2^{t−1} of its 2^t digits, and ratio 2^{t+1} uses 2^t of its 2^{t+1}. So half of the cosets are reached per edge, on each side. With the twin and v\* the e_1-directions add no index. A matched type has weight 2^{−2(M−1)}.
- *All words occur* on every shell with R ≥ 2^t already, since only the residue mod 2^t decides the ratio. Taking y equal to x except in block 1 shows that each matched type has a piece that meets the shell off the diagonal.
- *No shared types.* Every ring vector of a skeleton of G₀ has ℓ¹-norm ≤ K(G₀) < 2^t, for all m. An edge of H_t has an entry ≥ 2^t. This also holds if types record only the quotient b/a, because b ≥ 2^t is then still forced.
- *The union.* Take a new start symbol and disjoint nonterminals. After the normal form of `ambiguity-log.md` Lemma 2, the skeletons are those of G₀ and those of H_t. The union generates Q, is cycle-free and unforked, and has at most one more tree per word. The larger constant K of the union plays no role.
- *Order of choices.* G₀, then K(G₀), then t. So t does not depend on M, and shells with R = poly(M) satisfy R ≥ 2^t for large M.

Hence the weight lemma holds iff no unforked grammar for Q has ambiguity M^{o(1)} on the shells in question. The other direction is vacuous, as D says.

## 2. Linear ceiling

- *Trees.* Let the even word be uv with |u| = |v| = n. A tree S → AB has A of length 2i+1 with centre at position i, and B of length 2j+1 with i + j + 1 = n. The centre of B is at 2i + 1 + j = n + i. So the tree says u_i = a, v_i = b. Conversely each such i gives exactly one tree, and S → BA gives the opposite mismatches. So the number of trees is the number of mismatches, ≤ L/2.
- *Slice.* A proper power in the slice is a square (two occurrences of aa), so odd-length slice words are all primitive, and an unambiguous automaton covers them. The product with a deterministic automaton keeps tree counts. The resulting grammar generates exactly Q ∩ a(ab⁺)⁺a(ab⁺)⁺, is cycle-free, and has ambiguity ≤ L/2.
- *Scope.* This limits arguments that use only the behaviour of G on slice words. An argument that also uses other words of Q is not covered.

**Sharper on long blocks (B)** [written proof, awaiting audit]. Every mismatch uses exactly one letter a. So on R_{M+1} the ambiguity of this grammar is ≤ min(L/2, 2M+2). In particular, on words whose blocks have length ≥ e^{cM}, it is O(log L).
So the bound of `ambiguity-log.md` is optimal up to a constant **for its own kind of witness**, and an improvement from slice words alone must use words with M ≥ (log L)^{1+ε} or more blocks. This agrees with C's remark that the natural cover has ply about M; the new part is that one fixed grammar achieves it for all M.

## 3. Tests

- The rule of H_t for t = 1,…,6, and all words on three full shells with R = 2^t.
- All 5,269 slice words of length ≤ 18: for even length, tree count = number of mismatches ≤ min(L/2, number of a's), positive exactly for primitive words. The value 9 = L/2 occurs at L = 18. Odd-length words are all primitive.
- Not tested: the union with an actual G₀, since no grammar for Q is known.
