# All fixed marker counts

**[Written proof, [audit passed](all-counts-audit.md)]** For every fixed positive integer n, Q ∩ (ab*)ⁿ is context-free. Zero gaps are allowed. No single grammar for the unbounded union is claimed.

We extend the [odd scale construction](odd-hierarchy.md). The new step uses one signed sum to certify several prime directions simultaneously. Its support can be placed clear of the other tests, with one overlap case handled by cancellation. We give the placement details including the small suffixes, so the proof need not assume any bound on the number of primes.

## 1. Tests and scales

Write X for the cyclic list of n nonnegative gap lengths. Every copy in a power starts at a marker, so primitivity is exactly failure of invariance under each shift n/p, p prime dividing n. For n=1 accept all of ab*. As in odd-hierarchy.md start with block size b=n/rad(n), so M=n/b is squarefree. At each step with M>1 record the least period d of the M vectors
```
T(j)[r] = sign(X[jb+r] − X[(j+1)b+r]),    0 ≤ r < b,
```
and replace b by bd. On primitive X the period exceeds one by cycling, so the recorded periods are pairwise coprime with product rad(n). At a step write M=dm.

Ordinary tests at that step choose for each p dividing d two sites in the d-list differing by a multiple of d/p with different signs in the same component. Lift both indices with a common residue modulo m. The two comparisons are shifts of one another by a multiple of n/p, so retaining the signs excludes that period. We use only the selected signs, not the asserted period of T, as tests on the input. All choices of indices and signs are finite for fixed n.

We process steps backwards. Each short comparison spans a closed forward arc of length b. Make these arcs disjoint within their step and avoid all previously used positions, including all positions used by a signed sum. No new chord can then cross an old chord, and the new arc can be processed inside a gap between old positions. We count used positions, not the number of intervening gaps.

We use the following stack operations:
* Disjoint noncrossing pairs can test any fixed comparison signs by counting one gap and popping on the other. The same applies to comparisons placed inside intervals between previously used positions.
* One signed sum of selected gap lengths with coefficients ±1 can be tested for a specified nonzero sign by a stack holding the sign and unary magnitude of the running sum. Free gaps are ignored. Tests within intervening intervals run above a stack delimiter. A comparison of neighboring selected positions with opposite coefficients can be done **before** the signed sum: match their common length locally, leaving only the excess on the larger endpoint for the sum. Guess this division nondeterministically and require the right sign or tie. Put the excess outside the matched portions. More generally disjoint pairs with no other sum positions on their forward arcs admit this operation. The circular cut can be placed outside the local arcs by cyclic closure of CFLs, or handled by splitting an enclosing local comparison around the other tests. For precision, a fixed rotation by a number of marker blocks uses the usual cyclic closure construction with the cut tagged: tag the n markers by their original indices in finite control, take cyclic closure, restrict to the required starting index, and erase the tags.

In these descriptions, inside any interval between used positions, a fixed pattern of finer noncrossing comparisons is a separate CFL and can be scanned with the outer stack suspended. Equivalently use CFL substitution at tagged boundaries. A choice of the cut is always at a marker, including when lengths vanish.

## 2. Ordinary placement

For d≥5 other than 6 choose at most 2ω(d) sites with no cyclic neighbors, assigning one component per site. Use the disjoint boxes in [descent.md, refinement of the box choice](descent.md) and the vector argument in odd-hierarchy.md. To recap, each maximal nonzero mixed sum stays fixed under changes of its fixed coordinates. The geometrical box choices use only nonconstancy, also valid for vectors. For each chosen box a single nonzero component of its mixed sum supplies an unequal pair in each direction assigned to it. Disjoint boxes keep these choices consistent. With three or more boxes, a private odd coordinate of at least one of any two separates them. With private coordinates 2 and 3 in the two-box case, use the three forbidden sets of descent.md on a common coordinate of size at least five.

With no later step (m=1), use these sites directly, or for prime d use just one unequal pair at distance n/d. For m>1 use one common phase modulo m. Starts are then separated by at least m blocks. Each old position in block k can only be hit from k or k−1. For nonneighboring sites this excludes at most one phase. For d=2,3 just take two differing sites in one component, costing at most two phases per old position.

For d=6 with m>1 use an opposite unequal vector pair and a varying parity. One of the opposite sites in that parity can be compared with another of that parity in a differing component. Choose phases separately for these two witnesses. Each old position excludes at most one phase per witness. The first witness excludes at most two further phases for the second: coincidence of the shared site and a possible overlap at the two unshared neighboring sites. The components of the two witnesses need not agree.

Here is the budget for ordinary steps, starting from the end. Special replacements in §§3–4 take priority whenever the indicated suffix occurs.

* An ordinary suffix of product m uses at most 4ω(m) positions, just two if prime. For d=6, m>1 is coprime to six, hence either a prime ≥5 or composite ≥35. There are enough phases even after the two extra exclusions.
* For other d a prime m≥5 suffices. At m=3 the step d=2 is covered by §3. At m=2 use §3 or §4. Composite m satisfies m>8ω(m) except 6,10,14,15. Indeed products of at least three primes satisfy the bound starting at 30. Whenever a suffix has product 6,10 or 14 use §3.
* At m=15 only d=2 needs attention. If the suffix splits into two primes it uses at most six endpoints. For a single final 15 use the [refinement at (2,15)](even-hierarchy.md): a mixed box uses three sites, and in the two-box case the starts of the 3-witness differ by ±10 modulo 15 in current block units, incompatible with four starts spaced by four as would be necessary to forbid all phases. Explicitly, eight endpoints would have to cover the fifteen residues by their own and preceding residues. Thus their cyclic spacings are seven twos and one one. They form a run of eight in step-two order. The four arcs each advance two blocks, hence pair consecutive members of the run and their starts are spaced by four.
* Once a replaced suffix has even product m and uses strictly fewer than m/2 positions, all preceding periods are odd and ordinary placement works. Adding a period d costs at most 4ω(d) positions, keeping the strict half bound when m≥10 since 4ω(d)≤m(d−1)/2. We handle the one smaller budget separately.

## 3. A suffix of product 2p for an odd prime p

At entry to the suffix write b=n/(2p). Regardless of its internal recorded periods, consider the component sequences Z_r(j)=X[jb+r] of length 2p. Some component varies under the half-turn (step p), some under step 2.

If some component has nonzero mixed difference of these two shifts at a site, test its signed sum on the four corners. This excludes both shifts and uses four positions. Otherwise all half-turn differences are invariant by step two. In particular a component A varying under the half-turn has an unequal diameter at **every** start, since its differences on opposite positions are negatives.

Fix an unequal step-two chord in any component. For p≥5 there is a diameter in A whose endpoints miss the entire closed arc of that chord: the arc contains at most three A-positions and there are p diameters. For p=3 this works if the two components are different, since the arc then contains only two A-positions. Again four positions suffice. For p≥5 this is less than p, as needed.

For p=3 and four positions used, an immediately preceding d is at least five and these four positions exclude at most four of six phases. After this step the budget is at most 4+4ω(d)<3d, and §2 applies.

### The single varying component at six

The remaining case p=3 has all variation confined to a single component A. Indeed if no distinct choices of the two varying components exist, their nonempty sets are the same singleton. Every other component is invariant by both shifts and thus constant. The six entries A_j are primitive and their alternating sum is nonzero, since A_j−A_{j+3} is a nonzero constant on even j with its negative on odd j.

Here we finish **all earlier primes at once**. Take the block origin so the varying component is at offset zero, using six consecutive blocks of length b. Let H be the set of primes of n other than 2 and 3. On offsets modulo b take a CRT box based at zero with steps 6b/h for h in H. In each h-coordinate this advances by an element of order h since b contains the full h-part of n. Thus the subset sums are distinct. Give each offset t in this box the coefficient
```
             g(t) = (−1)^{number of steps used} (−1)^t
```
when b is odd. More generally the sign needed is the sign of the carry into the six blocks: if the unreduced subset sum is t+kb, use (−1)^k in place of (−1)^t. This agrees for odd b. Use zero elsewhere. Define
```
Z_j = sum_t g(t) X[jb+t],          L = sum_j (−1)^j Z_j.
```
Each Z_j equals A_j plus the same constant. Hence L≠0 and Z is not invariant under step two. For every h in H the terms of L indexed by subsets not using h cancel those using h on an h-periodic input: translation by 6b/h changes the subset parity and the carry cancels the block sign change. Equivalently L is the product of those shift differences applied to the alternating sum at offset zero. Also a half-turn forces L=0.

We can simultaneously test L≠0 and failure of step two. Choose one of the two matchings of adjacent Z's around the six-cycle. In each pair take the even-indexed value minus the odd-indexed one. Their sum is L. In some matching the three differences are not all equal, since equality in both would make Z two-periodic (the two common differences would both be L/3). Guess their signs. If the signs differ, check the signs and the nonzero sum. If all signs agree, require the same strict sign throughout and compare two unequal magnitudes. Either test forces L≠0 and excludes step two on the original six blocks, since step two there would make Z two-periodic.

For completeness these tests on signed sums are context-free. Within each of the three consecutive block pairs its difference is a signed sum of individual gap lengths on a contiguous interval. Given the sign, it can supply the absolute residue as unary input to an outer PDA. In the sequence of signed unit symbols cancel adjacent opposite units until only one sign remains. The unmatched units in order are separated, preceded and followed by balanced strings, since a cancelled pair cannot enclose a final survivor. Conversely a guessed decomposition into balanced strings and units of the required sign certifies exactly that residue. A PDA checks the balanced strings locally and feeds the survivor units to its outer computation, testing nonemptiness when needed. The signs of units and the interval boundaries are available in finite control. This proves the claimed composition including empty residues. No lower-scale comparisons are required in this case.

## 4. Terminal half-turn after an arbitrary odd period

It remains to treat a recorded ending (d,2) with d odd composite, since the prime cases are covered by §3. At entry b=n/(2d), the comparison vectors T have period exactly d. The crucial point is to pay for many directions with **one** alternating sum, reserving short comparisons only for the complementary directions.

Fix a component r for which Z(j)=X[jb+r] changes under j↦j+d. Regard j modulo 2d in its prime CRT coordinates. Take a nonzero mixed box sum of Z varying the 2-coordinate and an inclusion-maximal set A of odd coordinates. Such a box exists since a half-turn mismatch is already a one-direction sum. Hold the selected two values in each varying coordinate fixed. The same signed sum is nonzero and identical for **every** setting of the remaining coordinates, because a difference between two settings in one coordinate is a higher mixed sum. Put a=|A| and let e be the product of the remaining primes, with l=ω(e).

Each of the e choices of residue modulo e thus supplies a signed test on 2^{a+1} positions. Every such test vanishes on a period for two or any prime in A, by cancellation along that coordinate. The same holds for any linear combination of the tests.

Use the nonneighboring witness selection on T at length d from §2, retaining only witnesses for the l remaining primes. Give all their sites a common parity in the 2d-list (m=2). The resulting at most 2l short comparisons are disjoint and exclude the remaining primes. Each closed short arc spans b positions of displacement, so it contains at most two positions of the form jb+r. Thus each rules out at most two choices modulo e. When e>4l, including e=1, use a box missing all closed arcs. The signed test and the short comparisons can be checked together by §1. Every odd squarefree e satisfies this inequality except e=3.

### The three choices

For e=3 the single remaining witness consists of two short comparisons in a common component s. Their starts in block units agree in all coordinates of A and differ modulo three. If s≠r each closed arc contains exactly one point of the r-layer and a choice remains. Suppose s=r. The start indices of the two arcs have identical A-coordinates, as do the end indices. Thus membership in the selected box pairs on A is uniform across both starts and across both ends. If only one of these two types occurs, or neither occurs, again at most two residues are excluded.

Otherwise use all three tests with multipliers +1 or −1. Choose these so the two coefficients at the ends of **each** short comparison are opposite. Indeed, for an arc from j to j+1, the unmultiplied endpoint coefficients are both ±1, and the requirement specifies a relative sign between multipliers at residues j and j+1 modulo three. The two distinct starts modulo three give a path of two edges, so both requirements can be met. Three signs cannot sum to zero. Since all three original test values were identical and nonzero, the combined test remains nonzero. Its coefficients are ±1 on the union of the boxes. The two comparisons are between consecutive r-layer positions, so no sum position is strictly inside either. Apply the local cancellation of §1. This simultaneously retains the two signs and the combined test.

### Budget

For one box the total number of used positions is at most 2^{a+1}+4l. With k=ω(d)≥2 this is at most max(2+4k,2^{k+1}) by convexity and is strictly below d (at k=2, d≥15, and successive minimal products grow by at least seven). In the three-box case the short endpoints are included, so the count is at most 3·2^k<d. This gives the strict half bound required in §2.

## 5. Conclusion

Read the recorded periods from the end. Use §3 first if a suffix has product 6, 10 or 14, or if the ending is (p,2) for an odd prime p. Use §4 for the other composite-before-two ending. A lone final 2 with no predecessor is a direct unequal pair. Otherwise proceed ordinarily, with the phase counts of §2. In particular every small product requiring replacement is a suffix product, so it can be handled before any of its constituent steps are placed.

For each fixed n take the finite union over sound choices. The signed tests annihilate their specified period spaces algebraically, and the retained comparison signs exclude the other periods by their displacements. The construction proves coverage for every primitive input. It never requires the accepting machine to verify the maximality of a box or the guessed scale sequence. The coefficients, signs, phases, positions and assigned primes are finite data at fixed n. This proves the theorem, without giving a uniform grammar for Q.
