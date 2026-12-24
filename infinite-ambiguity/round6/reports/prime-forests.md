# A prime-by-prime obstruction without bounds on depth, degree or signed partial totals

**[written proof, unaudited]** We give an arithmetic alternative to [robust-cone.md](robust-cone.md) using only the column graph. It permits a different orientation for every small prime, arbitrary branching and unbounded depth. The integer argument uses the original antisymmetric normal. The real argument has no path or ratio condition.

## 1. Statement

Use the hypotheses on P, M, f and signed zero from [stationary-debt.md §1](stationary-debt.md). Assume 1 belongs to the cone of P, as in the near-square application. Write K≥2 for the entry bound. Fix α in (0,1] and a positive integer k.

Call i a seed if its unit vector belongs to the rational span of at most k columns of P. For each prime r≤K make a directed graph on the gaps. A column with entries u at i and v at j allows i→j when

    valᵣ(u) ≥ valᵣ(v).

Equality allows both directions. Let dᵣ count the source strongly connected components containing no seed. Equivalently dᵣ is the minimum number of additional starting vertices needed, besides all seeds, to reach every vertex.

Suppose 1+x belongs to the cone of P for all ||x||∞≤α with x zero on E. Then for sufficiently large m,

    |E| + ∑_{r≤K prime} dᵣ ≥ β(G,α,k) m.

The alternatives are geometric and arithmetic properties of P, with no choice of signed solution involved. In the arithmetic alternative some prime has linearly many disjoint source components. At least half of these have bounded size by averaging. Across every edge leaving such a component the exponent of that prime is strictly larger **on the component side**. Section 6 gives a local version of the geometric alternative.

## 2. Selecting forests and cuts

For each r choose one additional starting point per counted component and select a directed forest rooted at those points and the seeds. For instance choose an incoming edge from the preceding distance level in a shortest-path search from the starting set. Direct edges parent to child. Only the parent is unique. There is no bound on the number of children of a vertex.

Mark the introducing nodes for E and the additional starting points in all forests. Work on an unmarked part and take the real records of robust-cone §§2–4 including the stationary deletion when appropriate. Keep the port identities of the part as in turning-paths §2, so every moving end is internal to the unmarked part. Require l<n/4 for the context length, by partitioning cuts into a fixed number of size ranges. Use partial signed totals only **modulo L** at both boundaries. We now specify L and the extra finite tests.

There is a fixed L₀ such that L₀ eᵢ is an integer combination of the witnessing columns at every seed, by clearing minors of size at most k. Verify this at all designated seeds by a finite tree test. The witnessing coefficients can come from a fixed finite set since at most 2k rows occur. For a distinguished site guess up to k column occurrences with those coefficients and verify the row sums by the bounded boundary counts. Complement and project a distinguished failure to test every seed. Put

    L = L₀ lcm(1,…,K).

For each forest check parent uniqueness, the root labels and acyclicity. These are finite tree tests. For example after verifying indegrees at most one, a cycle is witnessed by a nonempty marked set every member of which has a parent in the set. Carry the chosen vertex labels through boundary occurrences, counting a parent's assignment once at the node carrying its column. Include in the cut records the total parent count and the count assigned below the cut at each boundary. Preserve the states of the finite tests so all checks persist for arbitrarily many insertions. These records are fixed before finding the context.

Choose equal cuts, the upper U and lower H, by the real argument. Insert s copies at H with h=m+sl divisible by a large prime p>l. We impose

    s ≡ 0 mod (p−1).

This is compatible by CRT for any p>l and permits arbitrarily large s for that p. The signed solution now copies modulo L, and the positive quotient conclusion of robust-cone §6 holds. The only task is to show that L kills every character annihilating the enlarged P and the order-p orbit indicators.

## 3. Parent walks on the repeated copies

We explain the combinatorics in one forest. Call the cut between successive copies a join and index the joins in nesting order from 0 to s. Each moving side has one gap at each join. The stationary gap, when present, is shared by all copies and has no parent occurrence in the context, by the equal counts. It may have many children there.

Far from the two ends of the run, follow parents from an interior vertex. Before leaving one copy this walk must reach a seed, a stationary vertex or a moving join, since the finite forest has no cycles and there are no other roots there. At a join of a given moving side the next parent edge, if present, always lies in the same relative copy by the recorded counts. Starting there, follow parents to the next join or to termination at a seed or stationary gap, using that copy. Thus on at most two side types we have a deterministic transition with join displacement in {−1,0,1} or a termination. Stop also at a seed on a join.

A cyclic sequence of types with net displacement zero is impossible, as it would give a directed cycle in sufficiently many copies. A cycle using both types cannot have displacement of magnitude two. In that case the two walks in a single copy would connect opposite sides across that copy in a crossed matching. They cannot meet, since after meeting they would have the same first terminal join, and disjoint paths with alternating endpoints cross. Thus every recurring type cycle advances exactly one join in one direction. This includes a two-type cycle with a zero step and a unit step.

If there are two cycles they are single-type through paths, joining the ends of their respective flanks. They do not meet. A vertex strictly inside one whole repeated flank cannot reach the opposite path without hitting its own path first, by noncrossing. At its own path it follows that path. More explicitly, on each copy the through path between the ends of one flank separates the open flank from the opposite path. A parent walk trying to leave that open flank meets the separating path or one of its ends. There is no stationary boundary in this case.

Consequently, except within a bounded number of copies of the ends, the following list is exhaustive.

* With no through cycle every parent walk terminates at a seed or stationary gap.
* With one cycle every nonterminating walk feeds that cycle. If both flanks are present, their circular directions are opposite relative to the same copy order.
* With two cycles each nonterminating walk feeds the cycle of its own flank.

The number of steps **within** a copy need not have a bound independent of the context.

## 4. Characters of bounded prime order cannot obstruct

Suppose a character g with values in ℚ/ℤ annihilates the enlarged columns and orbit indicators, and Lg≠0. Take a primary component at a prime q where this remains nonzero, keeping the notation g for that component. Use the forest for q if q≤K, and any one forest otherwise. On w=Lg a seed has zero value. At a parent edge with entries u at the parent and v at the child,

    w_child = −(u/v) w_parent.

Indeed first multiply the original equation by L/v. The rational u/v in reduced form has denominator prime to q, so multiplication by it is defined on the q-primary group. This argument loses no further factors along even an arbitrarily long walk. For q>K all such denominators are units.

Pass to a nonzero row z over the field of order q by multiplying w by its order divided by q. It still annihilates all columns and orbit indicators. On a type cycle compare values one copy apart by multiplying the parent-edge factors in one turn, in the direction expressing children from parents. The product R may vanish in the field. If so the cycle and all vertices feeding it vanish away from the ends. Otherwise each vertex feeding it obeys the same geometric shift in copy number, because the finite attachment to the cycle repeats. This works also for a two-type cycle, since one turn advances exactly one join. For a flank of per-copy length a the corresponding shift factor is S^a−A, where S is the forward circular shift and A is R or its inverse according to direction. Vertices feeding a stationary gap repeat with multiplier one.

For each nonempty flank take the factors just described for the possible nonzero modes there. No factor is needed for zero values. At most two factors occur per flank. The product J of all the factors kills z away from fixed end regions. To justify this when types are interleaved, all positions at the same offset in successive copies on one flank have the same walk type. The product of that flank's own factors kills each such subsequence, after which the other factors enlarge the end regions only by a bounded amount. The polynomial is monic of degree at most 2l and its constant coefficient is nonzero (an empty product is 1).

As in robust-cone §5 the exceptional neighborhoods project injectively modulo h/p for sufficiently large s, so J(S)z=0 everywhere by the orbit sums. A nonzero such sequence has period at most q^(2l) by its consecutive state vectors. Thus for any Q fixed after the context we can exclude q≤Q by choosing p>Q^(2l)+Q. A period dividing h and smaller than p divides h/p, making the orbit sum p times a nonzero entry somewhere. Here and below s can be chosen uniformly large since the end widths and degree bounds are independent of q.

## 5. Large primes and the original seam

Take Q larger than K, all fixed witness moduli and the original rank and support thresholds of branching-contraction §5. For the finitely many nonzero rational shift multipliers A also exclude primes killing A^m−1 whenever |A|≠1, and those killing A^l−1 for |A|≠1. All parent factors are now nonzero.

First suppose q=p. Across each insertion the two seam values agree. Indeed if the moving join type feeds a through cycle, values along that type in successive copies form a geometric sequence with nonzero multiplier. For a transient join type this assertion can initially hold only away from the ends. To include the ends use the global recurrence J(S)z=0. The discrepancy for its flank shift vanishes on the subsequence of that offset throughout the long interior. That subsequence itself obeys a reversible recurrence of degree at most deg J, by applying the characteristic polynomial of the a-step state transition on the J recurrence. So the identity continues up to both ends. The same reasoning applies to a zero or stationary subsequence. Since s is divisible by p−1, geometric values agree across the insertion. Gluing the seams gives a row annihilating the original P, hence zero on the retained positions. One retained interval has at least m/2 consecutive positions, more than deg J since l<n/4. The recurrence then gives z=0 throughout.

Suppose q≠p. Any factor S^a−1 or S^a+1 can be cancelled from the global identity on orbit-zero rows. A row in the kernel of such a factor has period dividing 2a and h, hence dividing h/p for p>2l, so is zero by its orbit sums. On one flank possibly having both a stationary and a geometric mode this leaves at most the single nonunit multiplier. With two flanks there is no stationary gap. Each flank must then have a through mode with |A|≠1. Otherwise a run of arbitrary length there is zero or killed by a unit factor, and that identity extends globally by the reversible J recurrence, which would force zero. For each flank its one geometric factor kills z globally by this same continuation. If one cycle feeds both flanks their multipliers are reciprocal. Raising the two shift relations to the opposite flank lengths yields A^l=1 modulo q, excluded above.

We are left with one through path per nonempty flank. The seam values are nonzero. A zero there propagates along the whole through path. Other sites on the flank either feed that path or vanish at seeds. In the one-flank case some may feed the stationary gap, but then the flank after loss of the through path is periodic on a long stretch, which again forces zero globally. Thus we can apply the sparse seam argument in [branching-contraction.md §5](branching-contraction.md). It requires only the nonzero seam values, the global shift identities with |A|≠1, and the original rank and antisymmetry properties. This excludes the last case.

We have proved Lg=0. The residual is divisible by L, so the character argument of contracting-spine §6 and the quotient interior from robust-cone §6 give an accepted power. Counting unmarked parts as in robust-cone proves §1.

## 6. A local reading

For a fixed α the following simultaneous conditions cannot hold on an arbitrarily large unmarked part between the additional starting points.

* Every internal target in [1−α,1+α] is feasible on the part's internal gaps by nonnegative columns there, with each port load at most two.
* The part is free of marked starting points in the sense used in §2.

Indeed the first condition gives the support bound of robust-cone §2 for internal rows, which suffices throughout the real argument. One may use the part itself as the window before taking subwindows. The loss of this condition has a separating row supported in the part with nonnegative costs on **all** of P. To see it, add singleton slacks on the ports and separate the infeasible target with port values two from this closed cone. Port entries of the separating row are nonnegative, so extending by zero respects exterior columns. For this row g,

    0 ≤ g·1 ≤ g·1 + ∑_{ports} gᵢ < α ∑_{internal} |gᵢ|.

The first inequality uses 1 in the whole cone. Thus even a narrow cone need not be described only by inequalities involving the whole word.

**Remaining gap.** Many local near-tight inequalities or many source components are both compatible with near-square rank. No contradiction with coverage of all primitive inputs has been proved.

## 7. A linear number of bounded witnesses

For fixed G,α,k there are constants c>0 and N such that every sufficiently long shape under the hypotheses, **without assuming a box**, has one of the following properties.

* For some r≤K there are at least cm distinct seedless source components of order at most N in the r graph.
* There are at least cm linearly independent rows as in §6, each supported on at most N positions. They can be taken from finitely many rational patterns up to placement, and with disjoint internal supports (the ports may overlap).

For the first option one may use the averaging bound of §1 if the sum of the source counts is linear. Otherwise let D be the uniform size bound of §6 in tree nodes and mark the additional roots. Repeatedly take an unmarked part with more than D nodes but bounded size and mark all its nodes. Such a choice can always be made if any unmarked part has more than D nodes. In a whole subtree descend to a minimal subtree above the threshold, of size at most 2D+1. In a part with a hole do this first if any hanging subtree is above threshold. Otherwise accumulate consecutive spine nodes together with their hanging subtrees until first above D. The resulting part with a hole has at most 2D+1 nodes. If necessary use a full subtree at the end of a spine.

When this stops, the decomposition of local-rank-pump §6 gives m at most a constant times one plus the number of marked nodes. That number is at most the sum of source counts plus (2D+1) times the number of chosen pieces. This yields the claimed linear alternative. Each chosen part fails the internal box, so use §6. All occurrences of each internal site are in its own part, so its label is zero in every other chosen row. Each row has nonzero internal mass, proving independence. Finally there are finitely many local matrices and port choices of bounded size. For each failing one the strict inequality and rational polyhedral cone allow a rational witness, even for real α. Fix one per pattern.

**[computational]** [check_prime_forests.py](../scripts/check_prime_forests.py) checks 364,066 prime-power edge equations, 5,304 subsequence continuations and 3,234 compatible length choices. These finite checks do not verify the grammar argument.
