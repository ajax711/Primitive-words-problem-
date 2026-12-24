# Contracting comparisons in branching marker trees

**[written proof, unaudited]** We extend [contracting-spine.md](contracting-spine.md) to two moving boundaries, with no restriction on the branching of either flank. The original rank condition and separation at the two cuts combine the two seam rescalings into one. No connectivity of the hole is assumed.

## 1. Statement

Use m=2n, P, F, M, y and the signed assignment of contracting-spine §1. Fix B as in its §8. There is a uniform size bound for a rooted marker subtree satisfying the following conditions.

* The subtree avoids the missing gap zero. On **each leaf** there is a selected P comparison (uᵢ,vᵢ) with dᵢ=uᵢ/vᵢ≥2. The prime valuation condition of contracting-spine §8 holds in leaf order throughout this subtree. In particular arbitrary integral dᵢ≥2 work.

There is no partial-total or M connectivity hypothesis. In fact for each fixed B there is β(G,B)>0 such that **at least βm leaves lack an integral contraction** (a pair with uᵢ/vᵢ integral and ≥2) for sufficiently large m. More generally the same linear bound holds for exceptions to any selected family of rational contractions satisfying the valuation bound on the ordered list after exceptions are removed. See §6.

## 2. Selecting the pump

Use the finite interface and signed residue records from contracting-spine §8. In addition record both internal boundary leading totals in bins of width η=1/(100K²), with K bounding entries. Write ε=1/(16K). Thus equal records differ by at most η in each partial total. A sufficiently large binary subtree supplies more cuts than there are records on a descending path with each cut interval and its complement having at least four markers. Indeed the height is unbounded, and excluding sizes below four and above m−4 removes only boundedly many nodes of a path. Choose two equal cuts with l<n by first restricting to one of three ranges of sizes of width less than n, losing only a bounded factor. Let u,v be the left and right flank lengths of the intervening context in markers, l=u+v>0. Let j≥4 be the lower subtree size, with m−j≥4. Insert s copies at the lower cut, so h=m+sl. Signed divisibility by the same L follows as before.

There are one or two nonempty insertions, of lengths su and sv. Their selected leaf columns occur in repeated order within each flank. Even on the right, where the copies are met in reverse copy order, each copy has the same left-to-right sequence. If both flanks are present, in cyclic order we have

    insertion su, retained interval j, insertion sv, exterior m−j.

Choose a sufficiently large prime p>l. Choose s in the progression p dividing h and let t=h/p be arbitrarily large. All four endpoints have pairwise circular distances at least four modulo t. Indeed su/t tends to pu/l, a noninteger for 0<u<l. Thus the endpoints separate into the pair at distance j and the pair at distance m−j, with distances between pairs tending to infinity modulo t. With only one insertion its two endpoints are at distance m modulo t for large t. In either case every orbit of a final endpoint meets the retained interval and exterior only at that endpoint, counting the ends as part of the retained pieces. This follows by reducing those fixed intervals modulo t.

## 3. Simultaneous positive extension

At each insertion i let xᵢ be the contribution retained at its starting gap. This is the outside contribution on the left insertion and the inside contribution on the right one. The final gap needs xᵢ, since the original total was one. Each xᵢ belongs to [0,1]. Keep all original leading coefficients unchanged.

### 3.1. Contributions at the last gap

Activate a few columns in the inserted copies at half their original leading weights, initially setting all other new weights to zero.

* For the left insertion use the innermost added copy. Take the context columns incident to its inner left boundary, the final gap of this insertion. In the original context these supplied all of xᵢ since the inner left boundary was strictly inside the upper interval.
* For the right insertion use the outermost added copy. Take the context columns incident to its outer right boundary, the final gap of this insertion. In the original context these supplied the upper cut's internal right total, within η of xᵢ, since the lower right boundary was strictly inside the upper interval.

In the one-flank case discard pairs also touching the stationary boundary. Their contribution there before halving was at most η, the difference of the two nested partial totals. They therefore cost at most Kη at the final gap before halving. The stationary gap is left unchanged.

Write hᵢ for the resulting contribution at each final gap. Then |hᵢ−xᵢ/2|≤(K+1)η/2<ε. At each other touched site the extra total w is at most 1/2 by the original leading equation. Indeed the two chosen copies when both present are disjoint in gap sites for s large, since both boundaries move. Their sites lie in the first or last copy of each flank, including the endpoints, with no change in the retained interiors. No column here needs to be a selected leaf comparison.

### 3.2. Filling by the selected edges

At each starting gap with extra contribution w (zero if untouched) increase the target on its whole orbit by max(0,xᵢ+w−1), at most 1/2. At each final gap change the target on its orbit by δᵢ, provisionally in [−1/2−ε,1/2+ε]. These orbits are mutually disjoint. In any fixed-width initial or terminal portion of either insertion there are no modified interior sites for sufficiently large s. Indeed the other nearby endpoint modulo t is across a retained interval, on the side away from the insertion, and the other pair recedes to infinity. With one insertion the same observation holds across the fixed exterior. Thus all modified interior sites are arbitrarily far from the half-weight contributions. Consecutive modified sites are separated by at least four.

On each insertion start at X=xᵢ and update X to (target−w−X)/d at each selected leaf, up to but excluding the final gap. This adds a nonnegative amount to the selected edge, even if it already received half weight. Write Zᵢ(δ) for the final incoming value from these updates.

Here are the bounds ensuring feasibility. The first update gives a value in [0,1/2]. In unmodified regions with 0≤w≤1/2 this interval is preserved. At an interior modified site the preceding three steps have target one and w=0. If the incoming value before these three steps is in [0,4/5], the first brings it into [0,1/2], the second gives at least 1/(2K), and the third gives at most 1/2−1/(4K). The modified target is at least 1/2−ε, so this update is strictly positive and at most (3/2+ε)/2<4/5. The next step is unmodified with w=0, restoring [0,1/2]. This proves the bounds by induction. All selected edges outside the fixed end regions receive strictly positive coefficients. Zᵢ belongs to [0,1/2].

The affine map

    δ ↦ (Zᵢ(δ)+hᵢ−xᵢ)ᵢ

takes the specified box into itself by the bounds on hᵢ. It is a contraction in the maximum norm, since in each coordinate the sum of absolute contributions from perturbations is at most the sum of 2^(−k) over k≥4, where k is the number of transfers including the perturbed step to the end. Its fixed point is rational for rational initial data. This gives a positive support with image of period t. It may omit selected edges near the ends only. In particular no positive slack was needed in the original assignment at the seams.

## 4. A common recurrence

For each nonempty flank of length a per copy let Cₐ/Dₐ be the reduced product of its signed ratios −d, with Dₐ positive. Subscripts designate flanks even when lengths coincide. Let S be forward cyclic shift. Set

    J(S) = ∏ (Dₐ S^a − Cₐ).

For a row g annihilating the inserted selected columns outside the fixed end regions and having zero orbit sums, w=Lg satisfies J(S)w=0. Indeed the corresponding factor kills w throughout its own repeated stretch away from its ends by contracting-spine §8. Applying the other factor enlarges the exceptional region by at most l. The resulting row has zero orbit sums and is supported in two bounded neighborhoods of the retained intervals (one for a single insertion). For large t these neighborhoods project injectively modulo t, by the separation calculation in §2 applied to the two whole neighborhoods. Thus the row vanishes. Over the rationals each factor is invertible on a cyclic word since |Cₐ|>Dₐ. This proves full rank modulo the orbit space for the positive support.

For g in (ℚ/ℤ)^h annihilating all enlarged P columns with zero orbit sums, suppose w is nonzero and reduce a multiple of w to a nonzero row a' over a prime field of order q as in contracting-spine §5. We may force q above any fixed Q. Indeed J is nonzero modulo every q as a product of primitive factors. Remove powers of S modulo q. The remaining recurrence has degree at most l with invertible constant and leading coefficients. If constant it kills the row. Otherwise the cyclic sequence has period at most q^l by the number of consecutive state vectors and deterministic propagation. Choose p>Q^l+Q. For q≤Q the minimal period divides t and the orbit sums force zero.

For q larger than all relevant coefficients and K, **each factor separately kills a' globally**. With two factors, applying the first gives a row killed by the second and zero on an arbitrarily long consecutive stretch of the first flank. The second recurrence propagates that zero in both directions everywhere. The other factor works the same way. Thus for either flank

    a'_{i+a} = Aₐ a'ᵢ,       Aₐ = Cₐ/Dₐ modulo q.

Every entry is nonzero, since a zero propagates by this shift to a long flank, then along all its adjacent edges, and back everywhere. Choose Q also preserving the original component ranks, the nonzero f entries and exceeding each |Cₐ^m−Dₐ^m|.

## 5. Joining the two seams

For one insertion the argument of contracting-spine §5 applies. Suppose there are two. After splitting both seams the retained original M graph is separated into two arcs, one on the lower subtree and one on its exterior. Indeed every column is assigned to one side and every shared vertex has been duplicated.

A full-rank original M component would have to contain **both** split gaps. If it contains neither, the nonzero entries of a' already contradict its rank modulo q. If it contains just one, multiply a' on the inside arc by a nonzero scalar making its value at that split gap agree with the value on the exterior arc. This gives a nonzero row on the original component annihilating every column there, again impossible. Thus at most one full-rank component exists. Two complementary antipodally invariant connected components would cross, so M is connected and its normal f is nonzero throughout.

Duplicate f at both seams. On each arc every component of the retained graph meets an end, since all other vertices have no incidence outside the arc and M was connected. At least one arc connects its two ends, since otherwise the original split sites would be disconnected in M before duplication. That entire arc is therefore connected. On the other arc, if there are two components, they occupy a prefix and suffix by noncrossing. Call the latter arc the exterior for the rest of the argument, interchanging the roles of the arcs if needed.

On each of these connected pieces f is a nonzero scalar times a' modulo q. Pass across an insertion of length sa in forward order. If the multiplier before it is c, the multiplier just after it is c Aₐ^(−s), since the duplicated f values agree and a' changes by Aₐ^s.

Choose one flank of per-copy length b. On the original circle the recurrence f_{i+b}=A_b fᵢ therefore holds except possibly for b consecutive starts at the transition between the two exterior components. In fact an interval avoiding that transition lifts to a walk of length b plus the lengths of any traversed insertions. Each extra length sa multiplies a' by Aₐ^s by §4, cancelled by the multiplier change just proved. Traversing a seam at an endpoint is harmless by duplication. If the exterior is connected there is no exceptional transition.

For this step require b<n. With two flanks take the shorter, which is less than n since u+v≤m−4. With one flank ensure l<n when choosing the two cuts, by restricting to cuts in one of three consecutive size ranges each of width less than n, losing only a constant factor in the number needed. As in contracting-spine §5, antisymmetry excludes a nonempty failure set on b consecutive starts. Iteration contradicts the choice of Q.

This proves Lg=0. The integral character argument and positive realization of contracting-spine §6 now give an accepted power. The argument allows arbitrary branching and different growth rates on the two flanks.

## 6. Counting exceptions

Mark the exceptional leaves and the first leaf at the missing gap. As in local-rank-pump §6, O(e+1) unmarked parts with at most one hole and O(e+1) individual nodes suffice for e exceptions. In a part without a hole the proof applies on any long descending path. In a part with a hole it applies along the spine to the hole, since only the added flanks need good leaves and the omitted subtree remains inside the retained interval. It applies separately in each hanging subtree. Discard cuts with a missing left boundary if necessary. In fact a spine along which that boundary persists has the missing gap stationary, and the same proof works with only a right insertion, omitting the stationary gap altogether. If the left boundary changes from absent to present split the spine there. The same reasoning applies to ordinary paths. Thus every part has bounded height and hence bounded size, proving m=O(e+1). The valuation bound is used only on subintervals of the good flanks. Integral ratios have B=0.

**Remaining gap.** The assumptions on the selected comparisons do not follow from near-square rank alone. In particular a long graph path can skip many marker leaves or turn back in cyclic order. This theorem concerns a rooted region with suitable leaf data.


**[computational]** [check_two_flank_contraction.py](../scripts/check_two_flank_contraction.py) checks 40 simultaneous two-orbit solutions in the special case without added half weights, and 768 box corners for the half-weight estimates with starts up to one. The grammar and torsion arguments have not been independently audited.
