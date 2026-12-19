# Odd marker counts with six distinct prime divisors

**[Written proof with finite cases]** For each fixed odd positive n with at most six distinct prime divisors, Q ∩ (ab*)ⁿ is context-free.

Use the positive projection of [kk-four.md](kk-four.md) to reduce to squarefree n, and [kk-five.md](kk-five.md) for all counts with fewer primes. As there, a power must align its copies at markers and the gaps may vanish. Assume a failing primitive flag X at an odd product of six primes. Use [kk210.md §§1–3](kk210.md) with its leading-row reduction, cyclic comparison signs S, least sign period d>1 and m=n/d. Call primes of d visible and primes of m hidden. A t-line of the d-list consists of positions congruent modulo d/t. A witness for t on this list is two sites of different signs on a t-line.

With at most two hidden primes the earlier proof works unchanged. The nonneighboring witness theorem applies to d with at least four primes, and its at most twelve sites leave a spare vertex. Use §3 and the odd part of §5 there, with the bound in kk-four.md. More generally, once compatible direct chords for all hidden primes are found, the same lifting argument works whenever there are at least two visible primes. For a single visible prime, lift two different signs with a common residue modulo m, excluding at most two choices per used vertex.

## Projection tests and supports

For a prime h put Y_h=D_h X where D_h subtracts the translate by n/h. If a projection test at block size b divides out the primes of b by comparisons on edges with starts in I modulo b, then failure forces some blocker h dividing n/b with
```
Y_h(i) = c_h(i−1) + c_h(i),    c_h supported on I modulo b.
```
This is §2 of kk210.md. Since n is odd the edge map on the whole circle has zero kernel. Thus c_h is unique independently of the test. Its nonempty support reduced modulo d will be denoted B_h. For hidden p,q with disjoint B_p,B_q, commutation gives D_q c_p=D_p c_q=0 since their supports remain disjoint. In particular D_p D_q X=0. Each blocker in the tests below has Y_h nonzero on at least two residues modulo d. Indeed its allowed edges omit a residue and break into paths of fewer than d edges. The alternating vertex sum of Y_h on each path is zero, excluding just one nonzero vertex on it.

When d has k=2 or 3 primes, take as ordinary tests **all** choices of one witness per visible prime. Their at most 2k sites leave a spare vertex since d≥15 for k=2 and d≥105 for k=3. Lift each witness with its own common phase modulo m. The two edges within one witness are disjoint, and the previous witnesses exclude at most eight phases each, with m≥105. Thus every such choice contains a hidden support B_h. We also use uniform strict classes j modulo a visible prime w. If every sign there is the same nonzero sign, projecting at b=w on this one edge class excludes w by residue totals. The blocker may be any other prime. Each can block at most one class by uniqueness.

## Two commuting hidden directions when k=2 or 3

We prove there are distinct hidden blockers p,q with D_p D_q X=0. Suppose otherwise. All hidden supports encountered must intersect pairwise. Choose one blocker per ordinary test. There are at most 6−k different chosen supports.

Say a set of sites covers a direction if it meets every unequal pair along that direction. Any set meeting every chosen support covers some visible direction, since otherwise one could independently choose witnesses avoiding that set. We first show that for some visible u all unequal u-pairs occur on a **single u-line**.

If a site belongs to all chosen supports, this follows immediately. Otherwise every pair of supports intersects but there is no common site. In particular there are at least three. Assume for the moment that no direction varies on just one line. Any covering pair for u must then have one member on each of exactly two varying u-lines. Removing its member from either such line makes that line constant. Each member is unique since the line length is at least three.

In fact there can be only one such covering pair across all directions. To see this, suppose C covers u and F covers v≠u. Fix all other CRT coordinates. In each u-by-v rectangle, each u-line has a constant background off C and each v-line has one off F. These backgrounds agree at every intersection outside C∪F. View this as the complete bipartite graph on lines, with at most four edges deleted. In one connected component all backgrounds coincide. If connected, each point of the rectangle in C must also lie in F, since its sign differs from its u-line background.

For clarity, the only disconnection possible is an isolated line of length three. A cut with vertices of both parts on both sides costs at least u+v−2≥6 edges (minimize the bilinear cut size at the corners). Two isolated vertices cost more than four. Suppose the isolated line is a u-line, so u=3. It contains at most one C-point, hence must contain one C-point and both F-points. The other C-point lies outside that line and outside F. Its two backgrounds agree, whether in this rectangle or another, a contradiction. The isolated v-line case is symmetric. Thus C=F.

Pad the chosen supports to four by repetition if necessary. Each partition into two pairs of supports gives a covering pair of sites by choosing a site in each intersection. A singleton cover would already settle the claim. But if there is just one possible covering pair {x,y}, take a support missing x and one missing y and group them together. If the same support misses both, group it with any other. Their intersection supplies neither x nor y, impossible. This proves the single-line assertion.

### Removing the exceptional line

Put e=d/u. Off a single class a modulo e the signs are constant on each u-line. If k=3 and both directions of e have witnesses on this partial e-list avoiding a, fix such witnesses, with combined sites J. Project at b=e on J, using independent phases as before. Let the blocker be h, either u or hidden.

For each of the u possible values of the u-coordinate, lift J to that value on the d-list. Adjoin the same unequal pair on the exceptional u-line. This is an ordinary test, with sites outside that line disjoint between different lifts.

* If h=u, the coefficient of every such ordinary blocker g satisfies D_u c_g=D_g c_u. Outside J modulo e it is therefore u-invariant, so must vanish on the exceptional line since only two of its sites were selected. Distinct lifts would force disjoint nonempty hidden supports.
* If h is hidden, every lifted test's blocker must have support meeting J modulo e, by the assumed absence of a commuting pair. Thus these u blockers are distinct. Also h cannot be one of them. Its support is entirely off the exceptional line and, if confined to one lift, would miss the support from another lift. This requires u+1>3 hidden primes.

In the remaining case with k=3, one direction of e has no witness off a. Thus the signs are constant on each class modulo the other prime w of e except possibly the class of a. For k=2 we already have this conclusion with w=e.

### A single exceptional class modulo w

If any other class is strict, each neighboring class is strict or exceptional. Indeed a uniform projection blocker is supported on the selected pairs with equal values inside them. A zero neighboring class, invariant under the blocker's shift, would force those values to vanish. Propagation gives w−1 strict classes. For w≥5 at most k−1 of them can use visible blockers. Two distinct hidden blockers then have disjoint supports.

For w=3 all other visible primes have size at least five. If neither strict class uses a visible blocker we are done. Otherwise let j be blocked by a visible prime t. Form an ordinary test avoiding j. Use one witness per visible direction other than w, all within the exceptional class. Attach a w-witness from an already selected site to the other strict class, possible because two selected signs differ. Outside j the ordinary blocker's coefficients must be t-invariant by commutation. The exceptional class has at most four selected sites and the other strict class just one. Neither contains a full t-line among the selected sites, impossible.

Finally if all signs off the exceptional class vanish, use the same test with one exterior site, comparing a selected nonzero sign with zero. Every hidden Y_h is constant on each block of w vertices between consecutive exceptional edges. Only blocks containing the selected exterior edge can be nonzero, since elsewhere the interior vertices are uncovered. Such blocks are isolated, occurring once per d positions. Their two boundary coefficients vanish by looking at the neighboring zero blocks, whose adjacent vertices have no other selected edge there. The one internal edge cannot support a nonzero constant on w≥3 vertices. This finishes the commuting-pair proof.

## Completing the chords

Choose generator mismatches for the commuting p>q on **different** layers modulo d, possible by the two-layer property. Each translates freely by steps of the other prime. With k=3 only one further hidden direction remains. Apply the odd translating triple argument of [kk-five-odd.md](kk-five-odd.md).

With k=2 there are two further hidden directions. Use [kk-five.md](kk-five.md) from “The two grids” onwards. The only role of opposite parity there is to ensure the p- and q-endpoints cannot coincide, equivalently that their start difference times pq on the unit circle is nonintegral. Different layers give this since d divides n/(pq). The additive identities for the two other differences follow from D_p D_q X=0 as before.

There is one numerical exception to that transfer. The earlier omission of 2310 corresponds here to hidden orders {3,5,7,11}. The small pair table already covers p=5,7, and q≥7 uses the direct bound. For p=11 with q=3,5 extend the same rank calculation by two rows, taking r=7. The checker allows every first displacement floor from zero through the stated upper bound.

|p|q|⌊pq/r⌋ upper bound|⌊pq/s⌋|cases|
|---|---|---|---|---|
|11|3|4|6|1875|
|11|5|7|18|5000|

Run [five_orders.cpp](../scripts/five_orders.cpp) as in kk-five.md. Both additional rows pass. Lift the visible witnesses past the resulting chords.

## One visible prime

If d is prime, §4 of kk210.md gives d strict classes with distinct hidden blockers, all commuting pairwise in the mixed-difference sense. Thus d=3 or 5. For d=5 the five blockers translate independently by all other hidden directions. Place their generator arcs in increasing order of prime size t. With L=m/t equally spaced starts, each prior endpoint excludes at most ⌈L/t⌉ starts. At steps two through five, t≥7,11,13,17 respectively and L≥3·7·11·13. Thus even the last step excludes fewer than L starts, using the bound 2(i−1)(1/t+1/L)<1 at step i.

For d=3 denote the blockers by a<b<c, so a≥5,b≥7,c≥11. Let r>s be the remaining hidden directions. First choose compatible r,s witnesses. Fix an s-generator mismatch and use the b,c grid for the r-difference, which is additive by commutation. The r-arcs missing both s-endpoints connect each grid. Indeed each row of c positions loses at most 2⌈c/r⌉ and each column of b positions at most 2⌈b/r⌉. Since r≥7, 4⌈c/r⌉<c and 2⌈b/r⌉<b. Any two rows share a column and all columns occur. This forces an available r-mismatch.

Now place the a,b,c generator arcs in that order. The numbers L of available translates are bc, ac, ab respectively. At each step the earlier endpoints exclude at most 4⌈bc/a⌉, 6⌈ac/b⌉, 8⌈ab/c⌉ starts respectively. Each is less than L by the same estimate, using L≥77,55,35 respectively. Lift the visible signs as before. This exhausts the odd case.
