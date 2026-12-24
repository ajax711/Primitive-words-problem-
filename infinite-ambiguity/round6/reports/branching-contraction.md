# Branches, singletons and cycles around contracting paths

**[written proof, unaudited]** We generalize [turning-paths.md](turning-paths.md) to allow arbitrarily many branches and independently adjustable pieces. We bound their depth. The integer proof needs a version of the seam argument where the modular row can have zeros.

## 1. Statement

Use the near-square hypotheses of [contracting-spine.md §1](contracting-spine.md). Fix ρ<1 positive, an integer H≥1 and the valuation bound B of turning-paths §1. Consider the following selection out of the available P columns.

1. Each gap chooses either a singleton there, a pair directed from that gap to a different gap, or nothing. A pair with source entry u and target entry v has ratio v/u. At each gap the **sum of ratios arriving there** is at most ρ. Thus u>v.
2. Distinguish vertex-disjoint simple directed paths as in turning-paths §1, with the same valuation condition along each one. Count their terminal vertices as choosing nothing. A one-vertex path is allowed.
3. Every other vertex follows its arrows in at most H steps to a distinguished path, a singleton, or a directed cycle of length at most H. Allow additional vertices choosing nothing by declaring them one-vertex paths. No valuation condition applies to the branches or cycles.

There is β(G,ρ,H,B)>0 such that the number of vertices choosing nothing is at least βm for sufficiently large m. This includes, for instance, trees of bounded depth attached at every site of the paths. The selected columns need not belong to F. If a family of long cycles is present, one can break each into a path by counting one terminal apiece, provided the resulting paths satisfy the valuation condition.

## 2. Finite information and path structure

Mark the introducing nodes for the endpoints of distinguished paths, including isolated vertices. Work on an unmarked part as in turning-paths §2. Use that proof's records for distinguished paths, recording membership too. The following further information can be kept at the boundaries.

* Keep the selected outgoing type, the total incoming counts by type, and the portions of these incidences inside the cut. Counts are bounded since every ratio is at least 1/K. Also retain which incidences belong to the distinguished paths.
* Label vertices on paths and at singletons by their kind. Label each short cycle by its length and cyclic indices. Keep the condition that these really are cycles of that length, for example by verifying return of the outgoing walk after that number of steps. On remaining vertices label distance to one of these sets, decreasing by one on the outgoing edge.
* Take the signed modulus L to be the one in contracting-spine §8 multiplied by a fixed integer T. Choose T divisible by all products of at most H+1 integers from 1 through K and, for each such product, by that product times every possible nonzero absolute determinant of a selected cycle of length at most H. These determinants are nonzero since the product of the ratios on a cycle is less than one.

The checks are finite on a tree. For example a violation of the return test is witnessed by a walk with at most H marked column occurrences (allow repeated occurrences) whose final gap differs from its first. Matching gap colors and counting distinct introductions verifies incidence and inequalities, as in local-rank-pump §3. Complementing the finite test rules out such a witness. Use equal automaton states as part of the cut record. Thus repeated copies preserve the checks. One can equivalently mark cycle edges separately and require exact cycle length by return and no earlier return. The total ratios and outgoing choices at joins agree because the inside and outside counts are complementary. A stationary boundary has no selected incidence in the context. Choose the increment l<n/4 by restricting the cut sizes to one of ten consecutive ranges, with m=2n sufficiently large.

The analysis of turning-paths §2 applies to the distinguished path vertices, omitting all other vertices when discussing the paths. There can now be **zero** paths through the context. A boundary vertex on no path contributes no path incidences. With two through paths they each visit all the path vertices of their respective flank in order. With just one it visits all path vertices of the context. These conclusions concern the portion between copies, excluding the fixed retained pieces.

## 3. Positive correction at branches

Use the same taper and constants as turning-paths §3 with the present ρ. The proof of the residual bounds uses no path assumption. In particular at every new interior gap the residual R' lies between (1−3c)τᵢ and (1+3c)τᵢ for each incident copy i, with c=(1−ρ)/20. Copy parameters at an overlap differ by a factor at most 1+c.

At a seam with a new selected outgoing occurrence prescribe extra source amount cτ₀ there. At every new interior gap j there is one outgoing occurrence, possibly a singleton. For given provisional orbit perturbations solve for the extra source amounts bⱼ by

    bⱼ = R'ⱼ − ∑_{k→j} (v/u)ₖ bₖ,

using only new edges. This affine map is a contraction in the maximum norm by the incoming bound. It preserves the box of nonnegative bⱼ with bⱼ≤(1+3c)τᵢ for every incident copy i. Indeed for any such i the incoming sum is at most ρ(1+3c)(1+c)τᵢ, since the incoming edges lie in incident copies and their sources see those same copies. This is strictly below (1−3c)τᵢ. Thus the fixed point has all coordinates positive. It depends affinely on the provisional seam parameters. At each seam the extra incoming amount is at most ρ(1+3c)τ₀. The same box argument as turning-paths §3 gives a rational fixed point for the seam targets. Every selected new column is in the positive support.

## 4. Recurrence with zero coordinates

For g annihilating the new selected columns over the rationals or ℚ/ℤ put w=Lg. Away from the ends, a vertex leading to a singleton or short cycle has w value zero by the definition of T. Indeed the cycle equations are invertible after clearing their determinant, and each preceding edge requires at most a factor u. The predecessor argument also transfers the path recurrence to any attached vertex. Here are details.

* If the context has no distinguished through path, w vanishes throughout the repeated interiors except a bounded end region. A walk of H steps starting sufficiently many copies from the ends cannot leave the new region, since adjacent copies meet only along their boundaries and a stationary gap has no selected incidences.
* With one path, corresponding sites a flank-length apart have identical forward walks up to translation by one copy, until they hit a path or a singleton or cycle. This holds in the interior since all data repeat and every step changes the copy index by at most one. For a path attachment the two reached vertices differ by one path copy, in the direction determined by the starting flank. Thus the recurrence of turning-paths §4 propagates back to the initial sites. More explicitly first use the original modulus without T at the path. On following an edge backwards, multiplying the difference equation by its source entry kills the possible division error. The product of these entries divides T.
* With two paths, a site strictly between the endpoints of one whole repeated flank can reach only that flank's path if it reaches any. The path joins the two endpoints and separates this open arc from the other flank. A route to the other path would first hit this path, whose vertices follow it. Thus the same transfer works with the multiplier of the corresponding path.

All statements may exclude a fixed number of copies at each end. For each nonempty flank of length a per copy with surviving path data, we obtain the same relation D w_{i+a}=C wᵢ as in turning-paths §4. If there are no paths take the product of factors to be 1. The exceptional-interval argument of two-flank-contraction §4 applies, giving full rational rank modulo the orbit space. For g annihilating all enlarged P and summing to zero on every orbit, if w≠0 the same argument gives a nonzero row z over a field of arbitrarily large prime order satisfying each recurrence globally. With no paths this is immediately impossible. With a single path and two nonempty flanks the reciprocal-multiplier contradiction of turning-paths §4 applies.

In all other cases each nonempty flank has a path connecting its two ends. All seam entries of z are nonzero. Otherwise an entire such path vanishes by propagation since q>K. Every interior site sufficiently far from the ends of that flank would then vanish by the bounded walks and cycle equations. The global shift recurrence would force z=0. Other entries may still be zero.

## 5. The sparse seam argument

Use the notation of two-flank-contraction §5. Choose the prime lower bound to preserve all original component ranks and nonzero row entries as there. Say an original M component is active when z is nonzero at some retained occurrence of one of its vertices. If active, the component has nonzero values at **all** its retained occurrences. Indeed the pair equations propagate nonvanishing and the two copies of each split vertex are nonzero by §4.

An active full-rank component must contain every split gap. For two insertions use the argument of two-flank-contraction §5. With one insertion it must at least contain that single split gap. Hence there is at most one active full-rank component.

Suppose it exists. Let D₀ be the support of the unique original antisymmetric normal f. This full-rank component lies in a single open arc I between consecutive vertices of D₀. Otherwise a path in it would cross the connected graph on D₀. In particular all split sites lie in I. The antipodal open arc I+n is disjoint from I by invariance of D₀, contains no split, and has only zero entries of z. Indeed no other full-rank component is active. Fix a shift length b from §4, with b≤l<n/4. The recurrence z_{i+b}=A zᵢ excludes b consecutive zeros on the enlarged circle. Thus I has fewer than b interior positions.

Outside I the retained row z is proportional to f by one nonzero scalar. The component D₀ has not been split, and it is active because otherwise the whole complement of I would vanish. The inactive components contribute zeros to both rows. It follows that f_{i+b}=A fᵢ on the original circle except possibly for starts whose closed b-step interval meets I. Those starts lie in a consecutive set of fewer than 2b sites. Antisymmetry excludes any actual failure since 2b<n. Iteration contradicts A^m≠1 in the chosen field.

There is therefore no active full-rank component. The split sites all belong to D₀. Restrict the connected-piece argument of two-flank-contraction §5 (or contracting-spine §5 for one split) to D₀, ignoring other sites when determining prefix and suffix. The proportionality equations extend to all omitted sites since both values are zero there. In particular any transition can be placed in the gap between the last site of one piece and the first of the next. The same multiplier cancellation and antisymmetry contradiction follows.

We have proved Lg=0. Signed divisibility, integral realization and counting now proceed as in turning-paths §§4–5.

## 6. What remains

The depth H is fixed before the tree size grows. The denominator for reverse propagation in §4 depends on H. A deep binary tree with strong outgoing comparisons toward its root can have small total incoming ratios and still have unbounded depth away from every small path cover. The proof does not treat it uniformly. Arbitrary grammars also need not supply the stated incoming bound.

**[computational]** [check_branching_contraction.py](../scripts/check_branching_contraction.py) checks 12,432 corners of local residual boxes and 88,192 exceptional arcs of sparse antipodally invariant supports. These are ingredient checks only.
