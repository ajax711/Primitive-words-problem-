# Can one stack mark two canonical cuts at once?

**[written proof]** No context-free language of decorated inputs can simultaneously give two distinct strict-record masks, even approximately, under the following conditions. This tests one route around the [separate-list obstruction](multicut.md).

For each of two rules, a has weight α > 0 and b weight −β < 0. Put r=β/α. Read in either a fixed forward or a fixed backward direction per rule. Mark a letter exactly when finishing it sets a strict record in the bi-infinite periodic walk. Use inputs of positive drift for both rules. Assume the pairs (direction,r) are distinct.

A decoration assigns two bits per letter and may have additional finite labels. Suppose a language of decorations

* has at least one decoration of each a^A b^B with A,B positive integers and A > C B, for some constant C greater than both ratios,
* on these inputs, every accepted decoration has o(A+B) bit errors uniformly as A+B grows.

No condition is imposed outside this domain. Even restricting coverage to A=K B for a single integer K > max(C,2 max r)+2 suffices if accuracy is still required on the whole domain.

**Proof.** In reading order the initial floor(r B) letters of the a-run have bit 0, the rest bit 1. Indeed the b-run lowers the height by β B from the preceding maximum, and earlier peaks were lower by positive drift. Thus for identical directions the two groups of a's with bit pairs 00 and the mixed pair between the two transitions have sizes min(r₁,r₂) B and |r₁−r₂| B up to bounded errors. For opposite directions the two mixed groups have sizes r₁ B and r₂ B up to bounded errors, as long as A > (r₁+r₂)B. Call the two resulting disjoint counts U,V and their positive slopes u,v.

If the language were CF, restrict to a⁺b⁺ after erasing labels and take a grammar in Chomsky normal form. We need a repeatable insertion with positive b-count and bounded total length.

In any tree delete a repeated-label context of bounded height (use a deepest path and the last number-of-labels plus one nodes) until the tree has bounded height. Each deleted context has bounded total yield outside the hole. For large B some deleted context adds at least one b. Its root label occurs in the original tree, since deletion only removes nodes. **At that occurrence in the original tree** insert arbitrarily many copies of this bounded context. Each of its two pumped strings consists entirely of decorated a's or entirely of decorated b's, since two copies of a mixed string would violate the regular restriction. One string contains b, so at most one string contributes any a's. That string could contain both groups. However it could then be repeated only at the cost of a linear number of mask errors: the ideal pair is constant on at most three consecutive intervals of the a-run. Each repeated copy fully inside one such interval must have an error if it contains both groups.

Start from A=KB. Insert floor(δB) copies for a fixed sufficiently small δ>0 so the new ratio still exceeds max(C,r₁+r₂), using the uniform bound on the size per copy. The mixed-copy possibility just discussed contradicts the accuracy hypothesis. Otherwise at least one of U,V is unchanged. Its required size has increased by at least min(u,v) floor(δB) up to bounded rounding. Both old and new tolerances are o(B), a contradiction. This proves the assertion.

[assessment] This excludes synchronous annotation. A grammar could in principle exploit both rules without producing the masks. The result also does not apply to a relation where incorrect decorations are accepted freely.
