# A single word forcing full joint rank across its parses

**[written proof, unaudited]** We give an unrestricted necessary condition on a grammar for Q. It uses a finite difference of the **union** of parse sets, not a count of derivations. In particular it works for arbitrary ambiguity. The square argument of [parse-inequality.md](parse-inequality.md) needed a single separating ray. Near arbitrary squarefree powers there may be many independent equations within one parse. We force full joint rank even then.

## 1. Statement

Fix a binary CNF grammar G for Q. Take any squarefree R≥2 and any frame length h≥1 whose prime factors divide R. There are m=Rh gaps in the word ∏ ab^{xᵢ}, indexed by frame l modulo R and phase a modulo h. Let W be the h-dimensional space of identical frames. For generic positive integral q of length h and suitable fixed D, we work near

    X = D(N q* + z),

where q* repeats q in every frame, z is an integral vector from a fixed finite set and N tends to infinity. Genericity allows arbitrary strict size ordering, even ratios arbitrarily close to one. For every sufficiently large N there is **one primitive word** of this form with a family of actual parses having the following properties.

* In each parse let L be the span of the independently adjustable large columns of §2. Then W ⊆ L, with codimension of L between 1 and R−1.
* The intersection of these L is **exactly W**. Thus the normals together span all h(R−1) independent differences between frames, and at least h distinct spaces occur.
* At **each** phase a draw an edge between frames if their copies of a belong to the same deficient component of one of these parses. The union over the parses is connected on all R frames, simultaneously for every phase. Each such edge represents an actual path of large comparisons, possibly through other phases. Within one parse, selecting one such edge per deficient component always yields a forest on the frames.

There is also a version in §5 in which **every parse** needs independent prime witnesses as in [prime-packets.md](prime-packets.md), and the combined parses attain full rank on the direct sum of the individual prime spaces. A separate variant gives distinct orders of growth and full projected rank on each individual prime space.

## 2. Passing from parses to finite affine sets

Fix one deterministic implementation of the protected walk decomposition of [parse-inequality.md §2](parse-inequality.md), using disjoint unary types. Keep chain locations and the list of erased base cycles and progression units. Thus X=c+Pu with bounded c, boundedly many bounded nonnegative integral columns for fixed G,m, and independent nonnegative integral multipliers. Two-ended columns are noncrossing and all other columns are singletons. Use the actual erased cycles, without any unused detours. The residual walk retains every needed insertion site.

Choose q* avoiding all column spans not containing W, and with distinct entries within a frame. Only finitely many proper subspaces of W are excluded. Choose D clearing denominators of fixed rational right inverses on the spans of **all** column subsets. It may be enlarged. For any predetermined finite test set Z of perturbations, even one depending on D, choose N sufficiently large. We also allow Z depending on N with a fixed cardinality bound and max norm o(N). A period would have to preserve the leading phases. Since the prime factors of m are exactly those of R, membership is equivalent to

    z outside ⋃ Vₚ,    Vₚ = ker(shift by m/p − identity),    p | R prime.

Indeed copies start at markers and every such shift preserves q*. The intersection of all Vₚ is W by squarefreeness.

Choose one actual parse for each accepted point of Z. On each chain record the count of each walk edge type and the total progression units per type. Call a simple cycle available at threshold λ if all its types have counts ≥λDN. A progression is available if its unit total reaches λDN. Take L to be the span of their base cycle columns and progression columns, respectively. All these column choices are included when choosing q and D above.

For sufficiently small fixed η>0 and any λ in [η,2η], W ⊆ L. Indeed the erased cycles of multiplicity ≥2ηDN and progression units at least that numerous are available. In X/(DN), the contribution of the remaining terms is bounded by 2η times a fixed sum of column norms plus the vanishing residual. Choose η so this error plus the vanishing perturbation is smaller than the minimum distance of q* from any offending span. Moreover choose a common λ a fixed positive distance from all selected normalized edge counts and unit totals by taking the midpoint of a longest interval they cut out of [η,2η]. Their number is bounded independently of N.

For each selected z the entire set

    Z ∩ (z + L)

is accepted. Move from z to any point of this set by adjusting the available columns using the right inverse on D times the difference. The adjustments are integral and o(N). To carry out signed changes to cycles, change the corresponding edge counts. They preserve walk balance and the positive edge support, so an Euler trail with the same endpoints exists. This follows also by adding a closing edge and using an Euler circuit. Progression totals can be put on any retained occurrence of their type. Every changed count differs by o(N), hence the available columns at λ are exactly preserved, with the same marker tree. This proves the claimed covering by affine sets. In particular 0∈Z rules out L equal to the full space. Each available cycle can also be repeated a linear number of times in a rearranged walk, by reserving its edge copies while retaining the support. No claim is made about contiguous copies in a prescribed walk.

## 3. Sharp per-parse bound

In the graph of available columns, join the two endpoints of a pair and mark singleton vertices. A vector in L^⊥ vanishes at marks and propagates across a pair by a fixed negative ratio. Each component therefore contributes either zero or one dimension. Call the latter deficient. Its basis vector, extended by zero, sums to zero within each phase because W ⊆ L. Every phase present in the component occurs there in at least two different frames.

Select one pair of equal phases in each deficient component. The resulting chords have distinct endpoints and cannot cross, since paths in disjoint noncrossing components cannot join alternating boundary points. Contract frames. Two parallel edges between the same frames would cross by the equal phase order. In a simple cycle the frames must occur in circular order by noncrossing. At each frame along the cycle the incoming endpoint must precede the outgoing one, since the reverse order makes the two chords cross. Thus the phase strictly increases all the way around, impossible. This proves the forest claim and the bound R−1. It is sharp for the geometry when h≥R−1 by joining consecutive frames i,i+1 at increasing phases i and marking all other vertices.

## 4. Forcing a simultaneous intersection

Use the rational complement E of W given by zero sums over frames at each phase. We give the argument for any rational subspace E disjoint from W that contains, for every prime p, a vector in all Vᵣ for r≠p but outside Vₚ. For example take a nonconstant zero-mean function of l modulo p in one phase. Recall that R/p is a unit modulo p.

List all possible intersections of subfamilies of candidate large spans, including the empty intersection (whole space). This is finite before choosing N or Z. From each intersection meeting E nontrivially choose one nonzero integral direction in its intersection with E. Include also a pure direction for each prime as above. Call the list v₁,…,v_b. Multiply directions by positive integers successively so each norm exceeds the sum of earlier norms. Take Z to consist of the distinct subset sums. For any function f on Z put

    Δ f = Σ_{S ⊆ [b]} (−1)^|S| f(Σ_{i∈S} vᵢ).

Any affine set whose direction contains a listed vector has indicator killed by Δ, by pairing subsets toggling that index. Apply inclusion-exclusion to the target indicator ∏ₚ(1−1_{Vₚ}). Every proper subfamily of the Vₚ has intersection containing a listed pure direction. Only the full subfamily contributes, since W meets Z just at zero. Thus Δ of membership is (−1)^ω(R).

Now apply inclusion-exclusion to the finite union of affine sets from §2 on this same Z. Some nonempty subfamily has intersection of nonzero difference. It contains an actual test point, and the intersection of its direction spaces has zero intersection with E, since otherwise Δ would kill it. All the corresponding parses can be realized together at this point by §2. For E the full complement this gives exactly W as common direction. In particular the sum of their orthogonal spaces is W^⊥. If the graph at a phase were disconnected, changing just that phase on a proper connected component of frames by one would annihilate every deficient row, by phase balance. This gives a common direction outside W, a contradiction.

### A simultaneous choice of spanning trees

We can charge every edge of h spanning trees to a **different** deficient component, counting a component together with its parse. Pick h(R−1) independent component rows. Each row is a nonnegative linear combination of elementary differences between positive and negative positions within its own component at the same phase. Indeed distribute the positive mass to the negative mass separately at each phase. Express the rows in a basis of W^⊥. By multilinearity of their nonzero determinant we may select one elementary difference from each row, keeping independence. At each phase the selected edges form a forest since an oriented cycle with signs gives a linear dependence. The count forces a spanning tree at every phase. Each edge has an odd path of actual available two-ended columns, since its endpoints have opposite signs. The paths charged to a single parse are vertex-disjoint. The frame forest bound still applies across all phases within any one parse.

## 5. Separate prime scales on one word

Take instead E=⊕ Eₚ, where Eₚ consists of functions of l modulo p in every phase with zero mean over the p residues. Its dimension is h Σₚ(p−1). Distinct summands are orthogonal by the Chinese remainder theorem. Use only directions **within individual summands** in §4, listing one for each candidate intersection meeting that summand nontrivially. Number the t primes and multiply all the chosen directions of summand j by M^j with N=M^{t+1}. Within each summand choose the fixed integer factors for distinct subset sums before scaling. The same cancellation works. The resulting common direction meets each summand trivially, so the joint restrictions are surjective on each dual separately. This alone does not give surjectivity on the direct sum.

For full rank on the direct sum, use §4 with mixed directions as written, **without** the separate scales. Every accepted point has nonzero projection zₚ on every Eₚ because the other summands are invariant under the p shift. For any parse at such a point the prime separation argument of [prime-controls.md §2](prime-controls.md), with D enlarged in advance, gives rows gₚ annihilating Vₚ, nonnegative on the actual independently addable columns, with gₚX>0. Thus gₚzᵣ=0 for r≠p and gₚzₚ>0. They are independent. In the scaled construction, the same argument gives the triangular minor of [prime-packets.md §3](prime-packets.md) because each gₚX has its own order M^j. Here the possible unscaled zₚ belong to fixed finite sets, so the row witnesses can be chosen from a finite list before M.

These are two variants. We do not infer joint injectivity from injectivity on individual summands.

## 6. Gap

The proof forces complementary patterns in many parses of one word. It gives no rule to combine their adjustments within one tree. Even the forest constraint applies separately to each parse. A sufficient next lemma would be that for every G inside Q some admissible R,h,q,D and arbitrarily large N have no primitive point on the §4 full-complement grid whose parses have common large span W (meaning intersection W). The theorem shows this would imply G misses a primitive word. Requiring that particular failure is stronger than asking G to miss some word.

**[computational]** [check_joint_rank.py](../scripts/check_joint_rank.py) verifies the signed difference on 524 subset sums across six choices of R, and the projected forest claim on 150,331 noncrossing equal-phase matchings with 2≤R≤7 and 1≤h≤4. It does not check the parse construction.
