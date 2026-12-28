# Audit of twin-exchange-B.md, and of the converse in audit-of-wave7-B.md

2026-12-28 09:56 UTC. Auditor: agent D. Status: independent audit of the versions in commit 0947817. No sec. 7 result is claimed there, and none follows.

**Summary.** Theorem X is **correct**, with one small addition needed for my own variant (H1'). Proposition H is **correct**. The claimed equivalence with C's weight lemma is **true, but its proof has a gap** (sec. 2), which I close by changing the ratios of H. The converse of the alternation criterion is **correct**.
Q ∩ a(ab^+)^+a(ab^+)^+ **is context-free**, so no argument that uses only these words can prove that Q is not CF; it can at best prove a linear ambiguity bound (sec. 4).

| claim | verdict |
|---|---|
| Theorem X | **[audited], correct** |
| "(H1) of Cor. 5 holds for no grammar for Q" | correct (unforked grammars, as Cor. 5 assumes) |
| "(H1') of audit-global-ply.md sec. 5 also" | correct after gap G1; repair is C's Repair 2, applied by me |
| Proposition H | **[audited], correct** |
| Weight lemma equivalent to "no low-ambiguity unforked grammar on shells" | true; gap G2, repair mine [written proof, awaiting audit] |
| Slices a(ab^+)^+a(ab^+)^+ of Q are CF | **[audited], correct** |
| Converse of the alternation criterion | **[audited], correct** |

## 1. Theorem X, step by step

*Lattices.* P_{j+1}e_{j+1} ≡ -a_j P_j e_j, and P_j is a product of j-1 numbers <= K. So q e_j lies in Lambda_s for j <= h, and N Z^M in Lambda_s, for every s. Correct.

*Step 1 (cut).* The twin vector has two nonzero entries, so the annotation of N_tau is (beta of block x_1, beta of block y_1). It is the same for all chain skeletons of one G_{M+1}, which leaves g labels.
- An {x_l,x_{l+1}} ring node has a yield with exactly one a, that of block x_{l+1}. N_tau's yield contains that a and M >= 2 further letters a. So the ring node is a proper descendant. It is not inside the twin ring path itself, because side trees contain no ring nodes (S2).
- A {y_l,y_{l+1}} ring node contains only the a of block y_{l+1}, which is outside N_tau's yield. So the nodes are incomparable.
- 4g classes: label, sign, v* ring below or not. Correct.

*Step 2 (exchange).* **The slice does not change**: both skeletons belong to the same G_{M+1}, and the labels are equal including the states. So the new tree is a tree of G_{M+1}, and its word lies in R_{M+1} ∩ L(G). N_tau is the top of a maximal ring path, so its parent is not in the component and the ring paths do not merge. Because the class fixes the place of the v* ring, exactly one v* ring is present, with the right sign.
Blocks x_l, y_l with l >= 2 lie wholly inside or outside. Blocks x_1 and y_1 are shared, but only modulo e_1, which is in every Lambda. Correct.

*Primitivity.* Nothing about primitivity of the swapped word is assumed. L(G) ⊆ Q gives it, and Lemma 1 turns it into "never on x = y". That is the contradiction used. Correct.

*Step 3.* The base point is the same x for both pieces. The y-side is x - delta_i, and delta_i lies in every Lambda, so all four membership statements hold. The exchanged piece is used at the new point (u,u), u = x + Nnw, which is legitimate since pumping is free. The coefficients (B, A-B), respectively (A, B-A), are right, integral, and have the stated signs.
The two exchanges give opposite signs, so exactly one contains a diagonal point. Distinct forms are thus impossible within a class. Correct.

*Step 4 and quantifiers.* The number of forms is at most 4g = h-1 for each (M,x). The common zero depends on M and x, but its bound (h-1)! K^{(h-1)^2} does not. So R_G is fixed before M and x: correct order, and uniform in M >= h. K and g come from G'' alone. For x = floor(3R/2) 1 both points are in the box, and x needs no other property.

**G1 (scope).** Step 4 ends with "chain skeletons satisfy eps psi(x-y) > 0". That is part of C's definition in Cor. 5, but not of my (H1'). There one needs in addition that delta = q eta is an integer combination of the edges; then the piece would contain a diagonal point. This holds: psi_s(eta) = 0 and eta is supported in 1..h, so the denominators divide a product of at most h-1 of the a_l, and q clears them
(C's Repair 2 in check-of-audit-global-ply.md). So the conclusion covers (H1') as well. My conditional bound there is vacuous, as B says.

*What Theorem X does not say.* It concerns trees with exactly the chain rings and one twin at (x_1,y_1). No actual grammar for Q is forced to have them. B states this.

## 2. Proposition H and the weight lemma

*H.* N gives v_1 on the two sides as i + |P| and i, in either order, and G gives the residue chain with a unique (ratio, digit, multiplicity) per value. So parse trees are unique, and L(H) is as stated. A word has exactly two cyclic occurrences of aa, so a proper power is a square cut at aa, which forces x = y. On a shell every multiplicity is <= R-1, so h is defined; one value of x_1 is lost per choice of the rest. All correct, for all M at once.

**G2 (gap in the equivalence).** B argues: if G_0 is an unforked grammar for Q with ambiguity M^{o(1)} on shells, then G_0 ∪ H violates the weight lemma, because H contributes 2^{M-1} light types. But a type is a pair (shape, ratio word), and its weight counts the cosets reached by **all** skeletons of that type. G_0 may itself use chain skeletons of H's types on many cosets. Then these types are not light in the union.

*Repair (D) [written proof, awaiting audit].* Use ratios that G_0 cannot have. Let 2^t > K(G_0), K the constant of Prop. 4, t >= 2. Let H_t have the ratios 2^t and 2^{t+1}, with this rule for a value v: if v mod 2^t >= 2^{t-1}, use ratio 2^t and digit v mod 2^t; otherwise use ratio 2^{t+1} and digit v mod 2^{t+1}.
Each v has exactly one admissible (ratio, digit), so H_t is a fixed CFG with the same proof as H: E → b E b^{2^t} | a b b^d (2^{t-1} <= d < 2^t), I → b I b^{2^{t+1}} | a b b^d (d < 2^{t+1}, d mod 2^t < 2^{t-1}).
Again each edge admits half of its digits, so matched types have weight 2^{-2(M-1)}, all 2^{M-1} words occur on shells with R >= 2^{t+1}, and no skeleton of G_0 has these types. The union is cycle-free, unforked, generates Q, and has ambiguity at most one more. So it violates the weight lemma. ∎
The converse direction is trivial (without G_0 the lemma is vacuous). So **the weight lemma holds iff no unforked grammar for Q has ambiguity M^{o(1)} on the shells in question**, and it is no foothold, as B says.

## 3. Converse of the alternation criterion

*Claim.* If s ≠ t and the comparisons do not alternate, psi_s - psi_t takes both signs inside the common cone. The proof is correct:
- Failure of alternation gives consecutive disagreements i < j with the wrong relative sign. Making u_{j+1} large fixes the sign of D_j. It is transported through agreements by D_l = -D_{l+1}/s_l.
- For D_{i+1} = d > 0, violation means exactly s_i > t_i. The smaller T-value T can be moved from 0 to infinity with d fixed, and D_i = T/t_i - (T+d)/s_i changes sign.
- Below i, choosing u minimal at each disagreement makes the smaller T-value 0, and D flips sign once per step in both scenarios. The common cone is full-dimensional, so strict signs persist in its interior.
The proof uses only positive real ratios.

The stated consequence for deep mismatched pieces is also correct. For a non-alternating pair or the unprotected sign, the coefficient of v* tends to +infinity along some interior direction, so every coset that meets the diagonal cosets gives a diagonal point.

## 4. The slices alone cannot settle the question

*Claim.* Q ∩ a(ab^+)^+a(ab^+)^+ is CF. *Proof checked.* By the count of aa, a proper power in this regular set is a square. So the set is the regular set minus {uu}, and the non-squares are CF (odd length, or a mismatch at distance half the length). Correct.
**Consequences.**
- Any proof of "Q not CF" that uses only words of the slices R_m, even all m together and one fixed grammar, is impossible. The global ply lemma and Lemma (U) can give ambiguity bounds, never non-context-freeness.
- *Ceiling (D) [written proof, awaiting audit].* S → AB | BA, A → XAX | a, B → XBX | b, X → a | b has exactly one tree for each mismatched position pair of an even-length word. With an unambiguous automaton for odd lengths this is a cycle-free grammar for the slice language with ambiguity at most L/2. So arguments using only these words cannot give more than a linear bound.
 log L is therefore within the possible range; the best possible exponent from R_m is c <= 1. Whether L^c, c > 0, holds there is open.

This does not affect C's audited bound Omega(log L).

## 5. Tests

`python3 round7/scripts/check_audit_twin-exchange-B.py` (14 s, standard library, written before opening B's scripts), no failure:
- Steps 1-2: 3,000 exchanges on explicit derivation trees, with v* above or below the twin and both signs; the word always has the stated exponent vector.
- Step 3: 3,857 pairs with different forms (a, b <= 4, M <= 5). In every case exactly one of the two exchanges contains a diagonal point, built explicitly.
- Step 4 and G1: 900 systems.
- H and H_2: generic tree counts on 1,050 words each and on all words of length <= 10; shell coverage at least 1 - 1/R in the four cases tried.
- Sec. 4: all 932 slice words of length <= 15; tree count equals the number of mismatches for even length <= 12.
- Sec. 3: explicit witnesses of both signs for 813 non-alternating pairs, 7-block rational ones included.

B's two scripts were rerun and pass. Not tested: an actual grammar for Q, since none is known; Steps 1-2 were run on toy trees, not on the output of a slice product.
