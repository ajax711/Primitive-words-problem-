# A two-dimensional recurrence for arbitrary ratios

**[written proof, unaudited]** We remove every path-height condition from the orbit step of [local-rank-pump.md](local-rank-pump.md). The resulting obstruction involves actual partial totals on cuts. It works even when the comparison ratios along the repeated region grow exponentially. It leaves a question about the arithmetic and real feasibility of repeating a context.

## 1. Statement

Use the marker trees of [periodic-pump.md §1](periodic-pump.md) for a fixed binary CNF grammar inside Q. On a shape c+Pu suppose

    Fy = 1,   y > 0,       c+Pz = C 1,   z integral,   C integral,

where F is a sublist of P and z may be signed. We can take C=0 in the divisible near-square application. No rank hypothesis on P is needed. Put d=m−rank F.

At a cut just above a subtree record its finite grammar interface, including whether the left gap is absent. Also record two ordered pairs of partial gap totals contributed **inside** that subtree at its left and right boundaries, first using Fy and then using c+Pz. Use zero for an absent coordinate. These four numbers are the numerical record. Choose d gaps pinning the left kernel of F, meaning evaluation there is injective, and mark their introducing nodes as in local-rank-pump §6.

**Cut bound.** On a descending chain of cuts for which the context between the outermost and innermost contains no mark, the same interface and numerical record occur at most six times.

In particular for each fixed H there is a constant a(G,H)>0 such that for **any** set of H numerical records, if e counts cuts outside the set, then

    d + e ≥ a(G,H) m

for sufficiently large m. The numbers in the set may depend on the input. This also applies if the first pair uses arbitrary real numbers. There is no bound on path products, matrix determinants, or the magnitudes of the H chosen records.

## 2. A repeatable context and its relation

Take two equal records including interface. Their intervening context can be iterated arbitrarily. Each insertion adds a positive number l of markers since the sibling subtrees along the path are nonempty. Both displayed equations persist by copying the assignments. Indeed, substituting a subtree with the same two partial totals preserves all completed gap totals and the partial totals at the top. This includes a boundary persisting through the whole context. Positivity on F persists. Only the signed equation uses the bases.

Over the rationals, assign scalar labels to gaps of this context satisfying the annihilator equations for the F columns assigned there. Include the two outer and two hole boundaries, respecting identifications, with an absent coordinate forced to zero. The possible pairs of boundary vectors form a linear relation

    R ⊆ X × X,        X = ℚ².

All internal labels are uniquely determined by the two boundary vectors together. Otherwise a nonzero solution vanishing at all boundaries extends by zero to the whole original tree. Its nonzero gaps have introducing nodes in the context. It vanishes at all pins, which is impossible. In particular every internal label is a fixed linear function of the two vectors, extended linearly off R if necessary.

Relations compose by ordinary existential composition, since the only shared gaps at a join are boundary gaps. In a chain of contexts between the cuts under consideration, all intermediate vectors are uniquely determined by the two extreme vectors for the same pinning reason. Hence for k consecutive relations of dimensions r₁,…,rₖ,

    4 ≥ dim(composite) ≥ ∑ rᵢ − 2(k−1).

Indeed matching the intermediate vectors imposes at most two equations per join and projection onto the extremes loses no dimension.

## 3. Finding a nonzero determinant

Write R as Ax+By=0 using a basis of its equations. Call a relation usable if A+tB has a two-row minor with nonzero determinant as a polynomial over ℚ.

If dim R≤2, it is usable except possibly for R=L×L with L a line. To see this, if one projection is onto X, the other variable is determined by that projection, so A or B has rank two. If one projection is zero there are two equations setting it to zero. In the remaining case both projections are lines. For distinct lines the two line equations give a nonzero determinant proportional to t. For identical lines and dimension one, use the common line equation on x and a second equation relating nonzero coordinates on the two lines. Their determinant is a nonzero linear polynomial. Taking linear combinations of equations here is harmless by expansion of minors.

Suppose seven equal cuts exist. If no pair is usable, the six successive relations all have dimension at least two. At most two have dimension greater than two by the dimension inequality. Thus two consecutive ones are L×L and M×M. The lines must differ, since otherwise a nonzero intermediate vector between zero extremes is possible. Their composite L×M is usable, a contradiction. This proves existence of a usable pair under the supposition of seven cuts.

## 4. Killing orbit obstructions without periodic row labels

Iterate this usable context k times in place of its original occurrence. Let g be any rational row annihilating the resulting F. Its successive boundary vectors x₀,…,xₖ satisfy

    A xᵢ + B xᵢ₊₁ = 0.

Select the two rows from §3 and let D(t) be the nonzero determinant, of degree at most two. Multiplication by the polynomial adjugate gives D(E)xᵢ=0 for 0≤i≤k−2, with E the forward shift of copy number. Hence every fixed internal label in consecutive copies satisfies the same recurrence away from the ends, by §2. This also holds for labels at a split that are boundary coordinates.

In inorder the split gaps of the context form a left flank of length u and a right flank of length v, u+v=l. The left flank repeats in copy order and the right in reverse copy order. The exterior, hole and final root gap have fixed total length. With S the forward cyclic shift on gap indices, form the nonzero Laurent polynomial

    J(S) = D(S^u) D(S^(−v)),

omitting the factor for each empty flank. On either repeated stretch its own factor kills g except within a bounded distance of the ends. Applying the other factor enlarges those end regions by a bounded amount. Thus J(S)g is supported on a common exceptional set of size at most b independent of k and g. This conclusion requires no bound on the values of xᵢ.

Choose more than b² distinct primes greater than 2l+1. By CRT take k arbitrarily large with M=m+(k−1)l divisible by all of them. Two distinct positions can share an order-p orbit for at most one such prime, since their difference would have order p in the cyclic group. Choose p with no exceptional collision.

If g sums to zero on every order-p orbit, so does J(S)g, hence J(S)g=0. Over the complex numbers diagonalize S on the cyclic Fourier basis. A surviving eigenvalue λ would satisfy J(λ)=0 and λ^(M/p)≠1 by the orbit sums. Its order is divisible by p, so its rational minimal polynomial has degree at least p−1 by the cyclotomic degree formula. Clearing negative powers in J gives a nonzero rational polynomial of degree at most 2l, impossible. Therefore g=0. Rational rows suffice because all the constraints are rational.

Now the pumped F and the order-p orbit-constant space together span all coordinates. Apply [periodic-pump.md §2](periodic-pump.md) to obtain an accepted power. Its proof works unchanged for c+Pz=C 1 since the shift difference kills the constant. This contradiction proves the cut bound.

## 5. Counting and consequences

Mark also the nodes at the e exceptional cuts. The binary tree decomposition of local-rank-pump §6 leaves O(d+e+1) unmarked parts and exceptional nodes. In a part without a hole a descending path has at most 6IH nodes, with I the number of interfaces. Indeed the context between any two nodes on that path stays inside the part. In a part with a hole apply this bound along the spine to the hole, then separately in each hanging subtree. Between two spine nodes the omitted subtree is below both, so no mark inside the hole interferes. Thus height at most 12IH+2 suffices in general. Binary branching bounds the size of every part, proving §1.

For the inputs and M,F of local-rank-pump §7, d−1 independent actual intermediate columns remain available. Thus either there are linearly many such columns or **every** simultaneous choice of positive leading solution and signed zero has linearly many cuts outside any prescribed H records. For example, take all leading boundary entries on the grid of denominator h in [0,1] and both signed boundary entries in [−h,h]. For each fixed integer h≥1 this gives a linear alternative with no path-height term. Large intermediate rank, complicated positive totals and complicated signed totals are still possible. The estimates are uniform for fixed H only.

The proof also isolates a criterion independent of the chosen solutions. In any context having no internal annihilator with zero boundaries and a usable relation, the grammar cannot admit the two equations of §1 on the iterated shapes for every sufficiently large copy count in a progression containing the original count. The assignments may vary completely with the count. Indeed choose the primes also avoiding the progression step and repeat §4. This is a feasibility question on a chain with two boundary coordinates per cut.

**Open step.** A positive assignment on one copy need not close up at its two ends. Nor does an arbitrary signed assignment match there. Even a scalar recurrence xᵢ₊₁=2xᵢ with initial value 1 has pairwise distinct partial values. The recurrence for annihilators solves neither primal extension problem. No claim of non-context-freeness follows.

**[computational]** [check_boundary_recurrence.py](../scripts/check_boundary_recurrence.py) checks the determinant classification on all 1,185 relation spaces of dimension at most two over the fields of orders 2, 3 and 5, plus 9,375 integer matrix and flank-length cases for the forward and reversed shifts. These tests cover neither grammar substitution nor the infinite claim.
