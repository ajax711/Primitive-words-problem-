# The five-prime theorem for fixed marker counts

**[Written proof with finite cases]** For each fixed positive integer n with at most five distinct prime divisors, the regular slice Q ∩ (ab*)ⁿ is context-free. Consequently an exceptional count, if one exists, is at least 2·3·5·7·11·13 = 30030.

Here Q consists of nonempty primitive binary words. Every copy in a power in this slice starts with a marker a, so the exact test is primitivity of the list of n gap lengths, zeros allowed. We use [kk-four.md](kk-four.md) for positive projection to the radical and for all proper divisors of a squarefree five-prime count. By [kk-five-odd.md](kk-five-odd.md), including its reduction for even counts, it remains only to fit the primitive flags whose full adjacent comparison signs alternate strictly.

## The two grids

Assume a failure at N=2pqrs with four distinct odd primes. By the two pairing projections in [paired-chords.md](paired-chords.md) there are two blockers, which we name p>q. As in [kk2310.md, Alternation](kk2310.md), write D_t for subtraction of the shift by N/t and X for the flag. Then D_p D_q X=0. Rotate so an unequal p-generator chord starts at 0 and an unequal q-generator chord starts at an odd position b. This is possible by choosing the first members of the respective opposite-phase pairs. On the unit circle we have these families of unequal chords:
* length 1/p, starts at multiples of 1/q,
* length 1/q, starts at b/N plus multiples of 1/p.

We need only those starts, without their adjacent duplicates. A chord length denotes forward circular displacement. Two chords are compatible when their endpoints are distinct and do not alternate. In particular it suffices that the closed forward arc of one misses both endpoints of the other.

A grid is an orbit under translations by 1/p and 1/q. On any such grid the entries of D_t X for t=r,s have the form U(i)+V(j) on the two residue coordinates, by the zero mixed difference. Think of a set of grid points as edges of a bipartite graph on p+q vertices. Vanishing on a connected spanning graph implies vanishing on the whole grid by propagation of U(i)=−V(j).

**Fix one grid for r and one for s**, on each of which the corresponding difference is not identically zero. They may coincide. For a proposed s-start on its grid, collect the r-starts on their grid which, together with this s-chord, admit simultaneous compatible choices from the p and q families. All four chords must be pairwise compatible. Mark the s-start if the collected edges connect the r-grid. If no compatible quadruple of unequal chords exists, every marked s-start has zero s-difference, since otherwise the r-difference vanishes on a spanning graph. Thus it suffices that the marks connect the s-grid. We may choose either order of r,s.

Four such witnesses suffice by the direct comparison construction of [kk210.md §1](kk210.md). Each of their eight endpoints excludes at most two choices modulo N/2 for antipodally paired adjacent comparisons. Since N/2≥1155, two such adjacent edges remain available to witness the half-turn by opposite signs. This fits the whole flag.

## Larger translating orders

For q≥7 use [large-blockers.md](large-blockers.md). Suppose q=3 or 5. We may omit N=2310, independently covered by [kk2310.md](kk2310.md).

Take r>s for this section, so r≥7. The following cases admit the same counting proof:
* p≥11, with the omission just mentioned,
* p=7 and s≥11.

Fix an arbitrary s-start. Consider r-arcs missing both s-endpoints. In each column of q equally spaced positions, each endpoint excludes at most one start since r>q. In each row of p equally spaced positions at most 2⌈p/r⌉ starts are excluded. Since 4⌈p/r⌉<p, any two rows share an allowed column, so the allowed starts connect the grid. The inequality follows from 4(p+6)/7<p for p≥11 and directly for p=7 with r≥11.

For each such r-start, place a p-arc missing the four endpoints. For q=5 each endpoint excludes at most one of the five choices. For q=3 the gap between consecutive p-arcs is 1/3−1/p>1/s in the stated cases (s≥5 for p≥11). Thus each of the two endpoint pairs can meet at most one p-arc.

Finally place the q-chord. Its endpoints avoid the chosen p-arc for all but at most two of the p choices. Each endpoint grid has spacing 1/p and cannot coincide with the p-endpoints by opposite parity on the original N-circle. Avoid the r-arc with both q-endpoints, excluding at most 2⌈p/r⌉ choices. For s use the shorter of the s- and q-arcs to avoid the other chord's endpoints, excluding at most 2⌈p/max(s,q)⌉ choices. The total is strictly below p:
* For p≥13 it is at most 2+2⌈p/7⌉+2⌈p/5⌉, which is 12 at 13 and at most (24p+186)/35 for p≥17.
* For p=11 we have r≥13, as otherwise N=2310. The total is at most 2+2+6=10.
* For p=7 with s≥11 the total is at most 6.

Hence every s-start is marked.

## The small pairs, for unbounded remaining orders

Rescale to circumference pq. The p- and q-chords now have lengths q and p and translate in steps p and q respectively. The two fixed grids each consist of all integer translates of a single start. The only fractional parts that occur are those of

1. the p-start 0 and the q-start,
2. an r-start and its end,
3. an s-start and its end.

Replace these at most six fractional parts by their increasing ranks starting at zero, preserving ties, and multiply the integer parts by six. That is, send k+f to 6k+rank(f). This preserves the cyclic order including endpoint coincidences and commutes with integer translation after scaling. The grid graphs retain their labels up to a permutation, since steps on each grid still add the same indices modulo p and q. In particular the **same** replacement works for every start on both fixed grids in both passes of the connectivity test.

On the resulting circle of size 6pq the q-start may be reduced modulo 6q. It is not a multiple of six, since its original coordinate was b/(2rs) with b odd. The new displacement for order t in {r,s} is 6⌊pq/t⌋+j for some 1≤j≤5. Indeed pq/t is nonintegral, and the rank difference is positive for increasing fractional parts and negative with one carry otherwise. We can safely allow all such j independently.

The remaining cases are exhausted by the table. In the first row choose r **smaller** than s, so r≥7 and s≥11. In the other rows r≥11 and s is fixed by the unused small prime.

|p|q|s constraint|⌊pq/r⌋|⌊pq/s⌋|cases|
|---|---|---|---|---|---|
|5|3|s>r|0–2|0–1|2250|
|7|3|s=5|0–1|4|750|
|7|5|s=3|0–3|11|2500|

[The checker](../scripts/five_orders.cpp) verifies all 5500 cases. For each q-phase and displacement pair it lists compatible p,q choices, storing the eligible r-starts as bit sets. For each s-start it unions the masks for choices compatible with s and intersects with the mask for compatibility with s itself. The latter rotates one position when the s-start advances. For each residue modulo six, position 6k+i represents edge (k mod p,k mod q). The connectivity test merges components by relabeling, requiring p+q−1 successful merges. It checks every r-grid before marking, then every s-grid on the marks. This is stronger than needed for the fixed pair of grids in that particular order representation.

Reproduce from round6 with
```
g++ -O3 -std=c++17 -Wall -Wextra scripts/five_orders.cpp -o /tmp/orders && /tmp/orders
```

This finishes the fixed-count proof. It yields no closure principle for the infinite union over marker counts.
