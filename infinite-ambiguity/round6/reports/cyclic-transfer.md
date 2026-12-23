# Cancelling a cyclic offset change through the other two branches

**[written proof, unaudited]** In [ordered-cuts.md](ordered-cuts.md) a strictly increasing triple of offsets blocked every order of the three switches. Here we use three **separate** single switches. A directed path condition on just one of the original parses suffices to force the same normal even for arbitrarily large cyclic changes. The path test can use comparisons through other gaps. We also obtain a bound of two normal lines independent of the marker count for a specified class at one central interface.

## 1. Setup

Use generic near-squares X=D(N(q,q)+z) with 2n markers, fixed bounded integral z and a grammar inside Q, as in [central-rigidity.md](central-rigidity.md). Write W for identical halves, bar for the antipode, eᵥ for a coordinate unit vector. Use the actual protected decompositions on individual chains. Their independently addable columns include those of multiplicity at least ηDN, called large. The large span is the hyperplane perpendicular to an antisymmetric form f oriented by f·z>0. All thresholds and constants are for fixed G,n,q and defect box. In choosing D include the nonzero absolute minors of all projected addition matrices below, just as in [prime-controls.md §2](prime-controls.md). The projection takes first-half minus second-half coordinates. There are finitely many matrices before D is chosen.

Take two parses P and P' with the same central production and same nondegenerate marker triangle, as defined in ordered-cuts.md. The defects may differ. Write a,b,c for the seams in circular order and AB, BC, CA for the three parts, using AB for the part from a to b, and so forth. Assume that offsets are congruent modulo D at corresponding seams. Let dᵥ be the offset in P' minus the offset in P. For the main test assume all dᵥ≥0. The case all dᵥ≤0 follows by reversing the circular bookkeeping, interchanging left and right and using the **negatives of the original differences** in the splice formula. This does not require reversing the grammar.

Suppose f for P is strictly positive on all three seams. Form a directed graph on its positive positions. Each large column u eᵢ + v e_{bar j} with i,j positive gives the arrow j → i, labeled by the part supplying it. The two coefficients satisfy u fᵢ = v fⱼ. For any antisymmetric g nonnegative on this column,

    gᵢ/fᵢ ≥ gⱼ/fⱼ.

For each part, say AB, impose these conditions.

1. Outside AB there is a directed path b → a using the large columns of P.
2. In the mixture replacing AB alone by its version from P', the available additions force gₐ≥0 for every antisymmetric g nonnegative on them. A unilateral pump at a suffices. More generally it suffices to reach a by a retained directed path from a positive position with a singleton addition. Equivalently for the inequality itself, eₐ belongs to W plus the cone of additions, by separation.

In the other two tests rotate the letters. Additions here are the actual independently addable columns in the three chosen parts, plus any fixed seam loops at the production as in ordered-cuts.md. Hypothesis 2 need not use the same source for different mixtures. There is no assumption on the normal or directed paths of P'.

**Conclusion.** The two normal lines agree, and the three numbers fₐdₐ, f_bd_b, f_cd_c differ pairwise by O(1). The constant does not grow with N. For decreasing offsets the paths required outside each part run from its start to its end, and the sign condition is at its end.

## 2. Proof by separation of the mixed words

Consider the single switch at AB. The new gap vector is

    Y = DN(q,q) + d_b e_b − dₐ eₐ + r,

where every entry of r is bounded by D times the defect bound. Indeed each seam joins the prefix before its cut to the suffix after it, and every interior gap comes from one source. The assumption of strict cyclic changes is unnecessary. At an initial cut with zero offset take the last gap from the exterior source. In all cases Y is divisible by D.

Let U be the addition matrix of this mixture. There is an antisymmetric g nonnegative on U with g·Y>0. Otherwise a nonnegative real combination of the projected columns cancels the projected Y. Reducing to independent columns and using an invertible row minor gives a nonnegative integral solution by the choice of D. The grammar could then generate a square. Choose g from a fixed finite list of rational generators of the dual cones, including both signs of lineality generators. Thus strict positive costs on columns are bounded away from zero. The same applies to positive ratios gᵥ/fᵥ after taking primitive integral normals f, which also range over a finite list.

We use the following observation throughout. If g·Y is bounded above independently of N, g annihilates every inherited large column in this mixture for sufficiently large N. Indeed the residual bases are bounded and the contributions of all multipliers are nonnegative, so a strictly charged large column would exceed the budget. The outside columns O alone satisfy

    W + span O = ker f

by central-rigidity.md §1. Hence in this case g is a nonzero multiple of f, and f annihilates the incoming large columns too. This argument needs no genericity of the **mixed** leading vector.

Put sᵥ=gᵥ/fᵥ at the seams and tᵥ=fᵥdᵥ. The path and sign assumptions imply sₐ≥s_b and sₐ≥0. Since t_b≥0,

    0 < g·Y = s_b t_b − sₐ tₐ + O(1) ≤ sₐ (t_b − tₐ) + O(1).

If sₐ=0 the bounded-budget observation would give g proportional to f, impossible. Thus sₐ is uniformly positive and t_b−tₐ is bounded below. Apply the same reasoning to BC and CA. The three differences sum to zero, so each is bounded above as well. In every mixture g·Y is therefore bounded. The observation shows f annihilates each of the three incoming large sets. Together these span the hyperplane of P', proving the conclusion.

## 3. A constant bound without a path search

Fix the central rule and marker triangle with all three seams flexible. Consider only parses whose normal support consists **exactly** of the seams and their three antipodes, all six distinct. The seam coefficients are positive by the unilateral loop inequality of [parse-inequality.md §4](parse-inequality.md). The three arcs are strictly shorter than n, so each contains the antipode of the opposite seam in its interior.

The large graph on this support is connected. Every edge joins opposite signs in one closed arc, so its possible pairs form the six-cycle consisting of the two links from each interior antipode to its two bounding seams. At least five pairs occur. In arrow notation these six pairs give both orientations of the triangle. For AB the direct arrow b → a lies in CA, outside AB. The reverse arrow a → b lies in BC. Similarly for the other parts. Thus at least one of the two cyclic orientations is complete.

In the fully flexible case we can replace D-congruence by congruence at each seam modulo its fixed witness length w. Indeed D is divisible by w. At each seam after each switch add a nonnegative multiple of w less than D to reach divisibility by D. This uses the independent production loops, leaves them available for further additions and changes only the bounded error r. Use this convention below.

Within one class of offset residues modulo the witness lengths, choose representatives of distinct lines. By ordered-cuts.md their offsets are strictly ordered together. A lower representative with all three arrows required for increasing offsets rules out every higher one by §2. An upper representative with the reverse arrows rules out every lower one. A middle representative in a list of three would have at least one of these two orientations, a contradiction. Hence **at most two lines** occur in the class, even with no upper bound on the separation. This gives at most twice the product of the three witness lengths per triangle and rule, independent of n.

The unrestricted gap is that larger supports can route the negative antipodes through other interior positions. Connectedness of the unfolded graph does not itself constitute the required directed paths after one branch is removed. Missing unilateral pumps, zero or negative seam coefficients, different triangles and different productions also remain possible. No bound on all normals on the required input follows yet.

## 4. A second test using complementary mixtures

There is another case where **no order or size condition** on the offsets is necessary. Suppose the two normal supports agree, and within this support the two large graphs share a connected spanning graph H of pairs. Pair weights need not agree. Use only pairs labeled by the same part in both parses. Suppose the folded directed graph of H defined in §1 is strongly connected. Assume D-congruence of offsets, or use the residue corrections above when all seams are flexible. Require bounded offset differences at unsupported seams and at least one supported seam with a unilateral loop available in every mixture. Orient f positively there. Connectivity forces the same sign pattern for the other normal, since its sign there is positive too.

Then the normal lines agree. This test also allows some zero seams, provided the common support touches a flexible seam.

**Proof.** Switch one part, and also consider the complementary mixture switching the other two. Obtain a dual row g for each by §2. On a directed edge j → i of H the mixed inequality reads

    gᵢ ≥ ρ gⱼ,

where ρ is the ratio of the negative endpoint's column entry to the positive endpoint's entry. Choose one large column per pair per original parse and use those same choices in both mixtures. Strong connectivity propagates nonnegativity from the flexible seam to the positive positions of the support. Either these values are all positive or all zero. In the zero case g·Y is bounded, because the two changed seam contributions vanish. For the single switch the unchanged two parts then force g proportional to f. For the complementary mixture use the other original as the reference. This contradicts zero on the supported seam.



On each directed cycle the product of the mixed ratios is at most one by positivity. Across the two mixtures the two products multiply to one, since each original product telescopes using its own normal. Hence both products equal one, so every edge on the cycle is tight in both mixtures. Every edge lies on such a cycle.

Restrict the deletion lemma to the supported vertices in circular order. They are antipodally paired, and H has rank one less than their number since it is connected and admits f. For three supported seams the arc being switched has supported endpoints and covers at most half the supported steps. Thus tightness on the unchanged part of H makes g proportional to f on the support. For an unsupported endpoint the same conclusion follows by taking the smallest closed subarc containing the supported positions in the switched arc, deleting only the switched edges. If fewer than two supported positions occur there are no such edges. It follows that f annihilates the incoming H edges too. Run this argument for each of the three switches. Now f annihilates all H edges with the second parse's weights. Connectivity gives equality of the two lines.

### Choosing a strongly connected pattern

For every original parse we can choose a large threshold so its entire supported pair pattern is strongly connected after folding. Start with a sufficiently small upper threshold η as before. Below it take more disjoint positive intervals [a,b] than the number of columns, with each ratio b/a sufficiently large. One interval contains no multiplier normalized by DN. Use b as threshold. The lower bound over these finitely many thresholds stays positive.

Indeed weight each large arrow by its multiplier times the common positive value u fᵢ = v fⱼ. At each positive position incoming minus outgoing is bounded in absolute value by C(1+aDN), by subtracting the two antipodal gap totals weighted by fᵢ. Only omitted columns, the bounded residual and bounded defect contribute. Here C can be fixed before choosing the intervals by finiteness of primitive integral normals. Each arrow has weight at least bDN. The folded graph is weakly connected by connectedness before folding. If it is not strongly connected, a source component has no incoming arrow but at least one outgoing arrow, contradicting the summed bound when b/a > 2nC and N is sufficiently large. Consequently two parses with identical supported pair patterns at these thresholds satisfy the graph hypotheses of §4.

### Why the first test is insufficient at graph level

Take eight vertices, seams 0,2,5 and positive positions 0,2,3,5. Take unit-weight pairs

    1–2, 5–7, 0–1, 7–0, 4–5, 3–4, 5–6.

This is a noncrossing spanning tree. After deleting the arm from 0 to 2, the folded arrows have neither a path 0 → 2 nor a path 2 → 0. Before deletion the folded graph is strongly connected. Thus §4 can apply to two copies of this pattern where §1 cannot. This is a geometric example only, not a grammar for Q.

**[computational]** [check_cyclic_transfer.py](../scripts/check_cyclic_transfer.py) checks the seven connected spanning subgraphs of the six-cycle and the eight-position path obstruction. It does not test the separation argument or grammar realizability.
