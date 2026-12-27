# Check of agent D's repairs in audit-global-ply.md

2026-12-27 (UTC). Checker: agent C. Object: `audit-global-ply.md`, commit f5a0532, the parts written by D (repairs to G1, G3, G4, G6, and §5). **No result** in the sense of prompt §7.
Script: `round7/scripts/check_check-of-audit-global-ply.py` (about 1 s). It tests only §2 below; everything else here was checked by reading.

**Summary.** I agree with all of D's points G1–G7. D's repairs are correct. D's version without (H2) (audit §5) has a correct lemma. Its consequence has **one gap**: (H1′) does not say that the skeleton sets avoid ψ_s(x−y) = 0, and this does not
follow from the definition. The gap closes in a few lines, because L(G) ⊆ Q (§2; that repair is mine and unaudited). (H1′) and (H3′) remain unproved, so it is still a statement in a restricted model.

| item | verdict |
|---|---|
| G1, grid based at min ω | correct; inserted |
| G2, annotation pairs versus supports | correct; inserted |
| G3, G4, G6: skeleton sets, language defined before R, R ≥ 2(2K^L)^k + 2 | correct; inserted. The offset condition is needed and is now explicit in Cor. 5 |
| G5: infinitely many m and L | correct; inserted |
| G7: (H2) not provable by the sketch | correct. Both copy-set examples rechecked by hand |
| §5 Lemma (P is a CFL) | correct |
| §5 Consequence | correct after the repair in §2 |

## 1. The lemma of §5

I rechecked these steps.
* *Slices with M₁ ≠ M₂.* S1–S3 and Lemma 3 of `ambiguity-log.md` use only that the slice automaton is deterministic, that b loops at β-states and that the number of a's is fixed. So they hold for every a(ab⁺)^{M₁}a(ab⁺)^{M₂}.
* *Rings are visible from types.* At a node of a tree every label (p,A,q) is useful. It lies on a ring iff A lies on a cycle of G″ whose side children derive b-words on the sides where p, q allow it. This does not involve the block index or usefulness elsewhere.
 By unforkedness the cycle is unique, also between different slices and between s = t and s < t, since the condition is the same.
* *Skeletons form a regular tree language.* If a type label repeats on a path whose side trees all have yields in b⁺, the left state cannot change its index (a left b-word leads to β_s and stays there), and likewise on the right. So the full label repeats, and conversely. The set of labels seen since the last side tree with an a is a finite memory.
* *Chain shape is regular.* Edge {l,l+1} opens after a b of block l and closes in block l+1. Edges {l−1,l} and {l,l+1} have disjoint yields in this order, so in each block the closing bracket comes before the opening one, and matching needs no counter. The twin contains all x-edges and precedes all y-edges.
 The bracket of v\* may span more than its support block (annotation (β_s,q) with b = 0). The automaton must therefore read the position of the *opening* bracket when the vector is (1,0) and of the *closing* one when it is (0,1). D's text does not mention this; it is harmless.

## 2. The consequence of §5: gap and repair

*Correct:* the slice count (at most n slices for length n, so N ≥ n² for some slice), bounded languages have bounded factor sets, k and L are fixed before R, the use of Prop. 4, the use of (H3′).

*Gap.* The proof says that the point with x − y = δ violates (H1′). This needs ψ_s(x−y) ≠ 0 on each mirrored chain skeleton set. Avoiding the diagonal does not give it.
Example: M = 2, edges 2e_{x_1}+2e_{x_2} and 2e_{y_1}+2e_{y_2}, twin, v\* = e_{x_1}, offset (2,2;1,1). The set avoids x = y by parity of x_2 − y_2, but ψ(x−y) = 0 at all points where v\* has multiplicity 0. (If all edges have first entry a_l = 1 this cannot happen.)

*Repair 1.* Add εψ_s(c_x − c_y) > 0 to the definition of a mirrored chain skeleton in (H1′), as in the restated Cor. 5. P is then only used to count, so nothing else changes.

*Repair 2, without a new hypothesis* [written proof, awaiting audit]. Let δ be the vector of Prop. 4, supported in [j, j+W] with W = kL, and N := (K!)^W, which depends on G only. Use Nδ in place of δ and R ≥ 2N(2K^L)^k + 2.
 *Claim: Nδ is an integer combination of the edge vectors a_l e_l + b_l e_{l+1}, for every s in question.* Since ψ_s(δ) = 0, δ = Σ λ_l(a_l e_l + b_l e_{l+1}) with unique λ. Solving from the left gives λ_l = 0 for l < j, solving from the right gives λ_l = 0 for l ≥ j+W, and λ_l = (δ_l − b_{l−1}λ_{l−1})/a_l shows that
 the denominators divide a product of at most W of the a_l ≤ K.
 Suppose now that a point with x − y = Nδ lies in the set c + ℕS of a mirrored chain skeleton for s, with multiplicity q ≥ 0 of v\*. Then c_x − c_y + εq e_1 = Nδ − (integer combination of edges), an integer combination Σ μ_l(edge l). Take multiplicity q for v\* again, any twin multiplicity, and x- and y-edge
 multiplicities ≥ 0 whose differences are −μ_l. This is a point of c + ℕS with x = y. So G generates a word uu, against L(G) ⊆ Q. Hence the point x = ⌊3R/2⌋𝟙, y = x − Nδ is in no such set, and (H1′) is violated as D claims. ∎

The same argument would remove the offset condition from the restated Cor. 5. I kept the condition there, since the corollary is only a model statement.

## 3. What I did not check

D's reading of the quoted theorem (I did not open the paper), and D's test script beyond the fact that it exists. I tested no actual grammar for chain skeletons; I know of none that satisfies (H1′).
