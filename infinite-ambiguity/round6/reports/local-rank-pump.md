# A linear packing alternative with no global bound on the ratios

**[written proof, unaudited]** We strengthen [linear-middle.md](linear-middle.md) by working inside a single part of a parse. Outside that part both the comparison ratios and the arithmetic needed to adjust them can be arbitrarily complicated. We avoid encoding that arithmetic in the grammar. Instead we impose one divisibility constraint on the number of copies of a context after finding the context.

## 1. Statement

Use the finite tree of shapes of [periodic-pump.md §1](periodic-pump.md) for a fixed binary CNF grammar G inside Q. Write c+Pu for the gap list. Suppose P has full row rank, c+Pz=0 for some signed integral z, and F is a sublist of P admitting Fy=1 with all entries of y strictly positive. Write d=m−rank F for m gaps. For fixed B≥1 let ν be the maximum number of vertex-disjoint simple paths of height greater than B in the graph of F. A paired column with entries u,v contributes the ratio u/v or v/u according to direction. Height is the larger of numerator and denominator of the absolute product in lowest terms.

There exists α=α(G,B)>0 such that

    d + ν ≥ αm

for all sufficiently large m. There is no height restriction on P or F. In particular removing a sublinear set of gap vertices and losing only a sublinear number of leading dimensions cannot leave all paths with bounded accumulated ratios.

## 2. A bounded part with ports

Use the binary marker tree, whose node with children spanning markers i+1 through j and j+1 through k has bag {i,j,k}. Leaves use the two boundary indices. Omit the fictitious zero gap. Every column is assigned to its own node and supported on its bag. Bags containing any one gap form a connected subtree. Local bases are assigned similarly. The number of columns and their sizes per node have a uniform bound K.

A part here is a rooted subtree, possibly with one proper descendant subtree removed and replaced by a hole. Keep the two boundaries of the root interval and, if present, of the hole as **ports**, identifying equal boundaries and omitting gap zero. Other gaps occurring in the part are internal. No internal gap occurs outside. At most four ports occur. The order and identifications of the ports, the grammar interfaces and the occurrence of the hole are kept fixed. Write F₀ for columns of F assigned to the part, with rows on its internal and port gaps. Assume

* every row annihilating F₀ and zero at all ports is zero,
* every simple path in F₀ has height ≤B.

We prove that the size of any such part is bounded in terms of G,B alone, irrespective of the rest of the tree. The first assumption is equivalent to full row rank on the internal rows alone.

## 3. Finite tests on the part

The following data admit finite bottom-up tests on the part, with states independent of the exterior and of m. We give details for the two real-linear conditions. All the bookkeeping uses the two boundary indices at every subtree as in periodic-pump.md §3. Ports can be designated by at most four distinct colors propagated through all occurrences of their gaps, checking the prescribed root and hole boundaries. To prevent additional disconnected occurrences of a port color, count distinct gaps of each color up to two, counting a gap when it ceases to be a boundary. Boundary identifications and an initial empty gap can equivalently be tracked by giving the part an explicit boundary at its root and at the hole. All internal splits are strictly between their two end indices, including above a nonempty hole.

### Row equations

Choose a spanning forest on the pair graph of F₀. Propagate signed λ values starting from one at a chosen vertex of each component, so that uλᵢ+vλⱼ=0 on the selected edges. They belong to a finite nonzero rational set by the height hypothesis. Verify the forest and component information by the partition tests of periodic-pump.md §6. A component with a column of nonzero scaled sum has no left kernel. Every other component contributes exactly one row and touches a port by assumption. Give these latter components distinct indices from 1 through b≤4, recording λ times the corresponding coordinate at each gap, and zero on the other components. Call the resulting matrix of rows H. Retain the port values and enforce all these properties, including one component per index. Thus H spans the entire left kernel of F₀ and restriction to the ports is injective there.

As in periodic-pump.md §6 the selected forest together with one nonzero scaled sum column in each full-rank component gives an integer lifting modulus L depending only on G,B. In particular every integral vector divisible by L in the real span of F₀ has a signed integral preimage. This remains true on any new part passing the tests with this finite palette, regardless of heights along other paths.

### Exact positive feasibility with real port totals

Restrict the original y to the part. On internal gaps it gives total one. On ports it gives a vector a of totals in [0,1]. This vector can be arbitrary real data and is **not** put in a finite state. Consider the polytope

    F₀ y + slack on ports = 1,      y and slack nonnegative.

Slack is one additional singleton per port. Every variable is bounded by one. Every vertex of the original polytope has coordinates in a fixed rational grid: positive columns are independent and the denominator calculation of periodic-pump.md §6 applies to every independent sublist, since every simple path in the original part has bounded height. Enlarge the grid denominator to include L if necessary.

Record the finite set of attainable port totals on this grid. For each column also consider the subset of these totals at which some grid solution uses that column positively. Keep the **set of such subsets**, without counting multiplicities. This is finite-state information. Feasibility at any one total with a specified column marked is a finite test by summing in the grid and capping overflow. Boolean combinations for one marked occurrence and existential projection of the mark determine which subsets occur.

Preserving these data preserves strict feasibility at the original real vector a. Indeed express the original solution with slack as a convex combination of vertices. For each column in the new part, its subset is that of an old column. Some positive-weight term of the combination uses the old column positively. On the new part choose grid solutions at the same totals for every term, choosing positive use of the new column for that term. Their combination attains a and uses this column positively. Average over the new columns to obtain simultaneous positivity. If there are no new columns, preservation of the attainable totals alone suffices. We do not need a denominator assertion about arbitrary vertices of the new polytope.

### Residues

At each local P column retain its original signed coefficient z modulo L. Require that local bases plus these contributions sum to zero modulo L on every internal gap. Retain the original partial sums modulo L at the ports. Use the actual signed z on the original occurrences and exactly the same integers on any repeated occurrences. The finite states need only their residues.

## 4. Pumping the part and repairing signed zero

If the part is sufficiently large, two equal tree states occur on a descending path. Include the local grammar interface and hole count in the states, so repeating the intervening context preserves the unique hole if present. Each binary branching on the path has a nonempty sibling with markers, since the context does not shed the hole. Thus each additional copy adds a fixed positive number l of markers. Keep the outer tree and hole subtree unchanged. With s additional copies all tests above hold. In particular F still admits strict positive constant totals using the original exterior assignment and §3.

We verify signed zero on an arithmetic progression of s. Project vectors of gap totals to the following coordinates:

* the individual exterior gaps excluding ports,
* the b row evaluations by H on the part including its ports.

Denote the projection by J_s. It has full row rank because the b rows are independent. Its kernel is precisely the span of the part's selected columns F₀ extended by zeros outside. The number of projected coordinates is fixed during this pump. Every original P column has the same projection on its retained occurrence, since boundary labels agree, local H labels are copied and all exterior positions are unchanged in their order. The same applies to the bases. One can identify a retained occurrence inside a repeated context using any one copy of the corresponding node, since its column uses only its labeled endpoints.

Use the copied signed coefficients and let r_s be the residual vector of bases plus contributions. It is coordinatewise divisible by L, including on the ports by their unchanged residues. Its projection is exactly s times a fixed rational vector w, since r₀=0 and projected local contributions add. The matrix J₀ P has full row rank by the original full rank of P. Choose a rational preimage of −w and an integer T>0 making T times this preimage integral and divisible by L. Whenever s is divisible by T, adjust the signed coefficients at retained occurrences by s times that preimage. The new residual lies in ker J_s and is still divisible by L, hence is cancelled integrally on F₀ by §3. This proves signed zero. No bound on T is claimed. In particular this bypasses the need to keep a large exterior modulus in the finite state.

## 5. Forcing a power

Every row g annihilating the **entire** pumped F restricts on the part to a combination of the copied H rows. The internal gap labels in linear order consist of fixed pieces and at most two repeated pieces, as seen by writing the split-gap labels in inorder. The root boundary, the fixed hole interval and all exterior gaps may be treated as exceptional. Their number is fixed for this pump. Thus there is a fixed positive translation q (a common multiple of the nonempty repeated lengths) such that g minus its circular translate by q is supported on at most C fixed-for-that-s positions, **uniformly over all g**, independently of s. The coefficients of the linear combination can vary with g and s. Only the repeated labels matter.

Use more than C² primes avoiding lTq. Choose s divisible by T with m+ls divisible by all those primes. As in periodic-pump.md §5 some p has no exceptional-position collision on its order-p orbits. A row annihilating F and summing to zero on every such orbit has zero translate difference, hence period dividing q and m+ls. Since p does not divide q it is zero. Therefore F plus the orbit-constant space spans all gap coordinates. By periodic-pump.md §2 the strict positive constant assignment and signed zero on the pumped shape give an accepted power. This contradiction proves the local size bound.

## 6. Counting disjoint paths

Mark one introducing node for each of the d gap positions whose evaluations give a basis of the dual of the left kernel of F. Such positions exist by row rank. For each simple path of height greater than B, the bags meeting its vertices form a connected subtree, because adjacent vertices share a bag. A family of subtrees of a finite tree can be hit by as many nodes as the maximum number of pairwise disjoint subtrees. Indeed choose a subtree whose top is deepest, mark its top, and remove all subtrees containing that node. Every subtree intersecting the chosen one contains that top by depth and connectedness. Iterate. Disjoint selected subtrees correspond to vertex-disjoint graph paths. We have therefore added at most ν marks.

Any part containing no marked node satisfies both hypotheses of §2. An internal gap cannot be one of the chosen positions, as its introducing node belongs to the part. A local annihilator zero at the ports would extend by zero to the entire graph and vanish on the chosen positions, hence be zero. A path inside the part could meet a marked bag **outside** only by using one of its port vertices. For precision, this means the height bound in §2 must be enlarged: split a simple path at its at most four port vertices, separating out all at most eight incident edges. Each remaining subpath uses only internal vertices, so all bags meeting it lie inside the part and its height is at most B. The total height is at most B⁵ K⁸ by multiplying the at most five subpath ratios and at most eight edge ratios. Apply §2 with this enlarged constant.

Finally a binary tree with u marked nodes splits into O(u+1) such unmarked parts and O(u+1) exceptional nodes. Keep the root, the marks and the branching points of the subtree joining them. Each path of intermediate nodes together with its hanging subtrees is a part with one hole. The wholly unmarked subtrees hanging at kept nodes are parts without holes. Their sizes are bounded, so m=O(d+ν+1), proving the claim.

## 7. A dichotomy on actual large columns, without a basis assumption

Use the inputs x=D(N² 1+N(q,q)+z) and choices of [linear-middle.md §2](linear-middle.md). In every parse take M to be the columns with actual multiplicity at least ηN there. We know rank M=m−1, P has full rank, and signed zero holds. For sufficiently large N the cone of M contains 1: the distance from x/(DN²) to this cone tends to zero by the bound on discarded multiplicities, and there are only finitely many closed candidate cones for fixed m.

Take F to be the union of supports of all nonnegative representations of 1 **inside M**, so Fy=1 strictly positively. By the same supporting-inequality argument as in linear-middle.md, every multiplicity in M outside F is O(N). Here the functional need only be nonnegative on M, since all terms outside M together contribute O(N). Choose a maximal independent family modulo span F among these M columns. Its size is d−1 and every member has multiplicity Θ(N).

Consequently for any fixed B, on all sufficiently long lists and then sufficiently large N, every parse has either

* at least c(G,B)m columns of actual multiplicity Θ(N), linearly independent modulo the leading face in M, or
* at least c(G,B)m **vertex-disjoint** paths of height greater than B, all of whose edges have actual multiplicity at least ηN.

Take for example c=α/3 for large m. Neither a single long path nor a sublinear set of exceptional high-degree gaps can supply the second alternative. There is no assumption on P beyond what follows from the near-square inputs.

The second alternative can also be realized at order N² by rearranging the multipliers of F on the same input. Here are details to avoid an integrality or nonnegativity assumption. Let u be the original F coefficients. The vector Fu differs from DN² 1 by O(N). A fixed rational right inverse on span F gives signed real coefficients v=O(N) for the discrepancy. Thus DN² y+v gives the same vector Fu and all its coordinates are bounded below by a positive constant times N². Its difference from u lies in ker F. Round that difference in a fixed integral real basis of ker F (clear denominators of a rational basis) with bounded error. Adding the rounded vector to u gives an integral representation with every F coefficient Θ(N²). All changes are legal simultaneously. This is a new realization, not a claim that the original multiplicities already had that size.

**Remaining gap.** The constants depend on B. In particular no positive density independent of the demanded path height follows. Both disjoint high-ratio paths and a linear number of independent intermediate changes remain possible mechanisms for a grammar.

**[computational]** [check_local_rank_pump.py](../scripts/check_local_rank_pump.py) verifies the hitting and packing certificates on 66,045 four-subtree families in a seven-node binary tree, and 405 arithmetic examples of projection repair using an exterior singleton and an internal path with unit coefficients. It does not test the finite-state feasibility encoding.
