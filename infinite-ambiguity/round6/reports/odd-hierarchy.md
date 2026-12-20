# A scale construction for every odd marker count

**[Written proof]** For every fixed positive odd n the language Q ∩ (ab*)ⁿ is context-free. There is no bound on the number or multiplicities of its prime factors.

More strongly, let X be any primitive list of n elements of a totally ordered set. There are at most 2ω(n) disjoint pairs of positions, with no alternating endpoints on the circle, such that **every** list preserving the indicated comparison signs (including ties) is primitive. Here ω counts distinct prime factors. This statement needs neither limiting flags nor real coefficients.

## Construction from small scales to large

A list of length n is primitive exactly when no shift by n/p, for a prime p dividing n, fixes it. This follows by considering the subgroup of shifts fixing the list. For n=1 take no pairs. Otherwise start at scale b=n/rad(n), so the remaining block count M=n/b is squarefree. At any scale b with M>1 form the list of M vectors
```
T(j)[r] = sign(X[jb+r] compared with X[(j+1)b+r]),   0 ≤ r < b.
```
Here indices wrap modulo n, and the sign records less, equal or greater. Let d be the least cyclic period of this vector list. It divides M and exceeds one. Indeed if all vectors agree, then for each r a cyclic chain of identical comparisons forces equality throughout, contradicting primitivity under shift b.

Record the primitive vector list of length d and replace b by bd. Continue until M=1. Each step consumes at least one prime, and the orders d at different steps are coprime with product rad(n).

At a recorded step write m=M/d. For each p dividing d we want two starts in the d-list differing by a multiple of d/p with different signs in **one common component** r. Lift the starts to block indices modulo M, retaining their residues modulo d and giving them the same phase modulo m. This is possible by CRT. The actual starts of their comparisons then differ by a multiple of bmd/p=n/p. Consequently preservation of the two signs precludes shift n/p. We must choose the components and phases simultaneously to prevent crossings and shared endpoints.

## Choosing the components

For d≥5 we may choose at most 2ω(d) sites with no cyclic neighbors, assigning a single component to each selected site. The following gives details because a witness shared by two directions must not require two different comparisons at that site.

Identify positions with the prime coordinates of d by CRT. Regard signs as integers and use vector-valued alternating sums on boxes, with two values per varying coordinate and all other coordinates fixed. Call the set of varying coordinates active if some such sum is nonzero. Each singleton is active by primitivity. For a maximal active set, any fixed nonzero sum stays unchanged as the fixed coordinates vary: the difference would be a higher mixed sum. Take a minimum cover by maximal active sets.

For each set choose a box with nonzero sum. In any chosen coordinate one may require an adjacent pair of values there, since the partial alternating sum over the other coordinates is a nonconstant vector function. For a coordinate of size at least five one can instead require nonadjacent values, since steps of two connect its cycle.

* With one set choose a nonadjacent pair in a coordinate of size at least five. This prevents adjacency of any box vertices.
* With two sets one has a private coordinate of size at least five, since their private primes are distinct and odd. Use an adjacent pair there and fix that coordinate in the other box outside the pair and both its external neighbors. This separates the boxes. Within each box a fixed coordinate prevents adjacency.
* With at least three sets, give each set one private coordinate. Fix this coordinate in all other boxes at a common value outside its pair. Use common values wherever any other coordinate is fixed. Two boxes are disjoint by a private coordinate and cannot be adjacent since a third private coordinate is fixed in both. Again a fixed coordinate prevents adjacency within a box.

In each box take **one** component of the nonzero sum which is nonzero. For each varying prime take just one pair of vertices in its direction differing in this component, which exists by grouping the sum into pairs. Assign each prime to only one box and discard unused vertices. This proves the claim. It is the vector version of [independent.md](independent.md) and [descent.md](descent.md).

For d=3 take two sites with a differing component, without requiring nonadjacency.

## Placing the pairs from large scales to small

Process the recorded steps in reverse. If the last recorded d is prime, use just one unequal direct comparison at distance n/d, which exists by primitivity. This takes two endpoints. Otherwise at that last step use the chosen sites directly with m=1. Nonneighboring block starts give disjoint closed forward arcs of length b, so no two comparisons cross.

At an earlier step, comparisons already placed have at most 4ω(m) endpoints, or only two if m is prime. Use a single phase modulo m for all chosen sites of this step. Different starts with that phase are separated by at least m blocks, so their closed forward arcs of length b are disjoint.

For any previously used endpoint in block k, an arc containing that endpoint must start in block k or k−1. For d≥5 at most one of those residues modulo d is selected. Thus the endpoint forbids at most one phase. For d=3 it forbids at most two.

* If m is prime, two endpoints forbid at most two phases for d≥5, fewer than m. For d=3 they forbid at most four, and m≥5 since the factors are distinct.
* If m is composite, m>8ω(m) except when m=15. Indeed two distinct odd primes other than the pair 3,5 have product at least 21, and three or more give the bound immediately by multiplication. At m=15 we have d≠3, so at most eight phases are forbidden.

Choose any remaining phase. None of the new closed arcs contains an old endpoint, so each new comparison is disjoint from and noncrossing with every previous one. This completes the construction. All prime shifts are excluded and the total number of comparisons is at most 2ω(n).

## Why this proves context-freeness

In a word a b^{X₀} ⋯ a b^{X_{n−1}}, every copy in a power starts with a marker a, hence the word is primitive exactly when the gap list is primitive, including zero gaps. For fixed n take the finite union over all sound comparison patterns just described. Each can be recognized by a pushdown automaton counting the markers in finite control and pushing the length of the first gap of each pair. A delimiter below that length allows the second gap to compare by popping, including equality at zero, with leftover symbols removed before proceeding. Reading the positions in linear order only reverses some comparison signs. Disjoint noncrossing pairs are nested or separate, so the stack order is correct. Unpaired gaps are unrestricted. For n=1 all words in ab* qualify.

The union can even be chosen effectively: for each prime identify positions related by its shift, and test whether the specified comparisons admit an assignment of integers on the classes by contracting equalities and checking for a strict directed cycle. Keep the pattern exactly if every prime test is inconsistent.

The finite control depends on n. The theorem does not show that the infinite union is context-free.
