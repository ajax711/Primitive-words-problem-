# From alternating signs to a two-valued row at 210

**[Written proof with a finite rank calculation]** Assume the slices Q ∩ (ab*)ᵐ are context-free at all proper divisor counts m>1 of 210. If a flag fails at 210 and its first nonconstant row h has no equal cyclic neighbors, then **h has least period two**.

By [zeros.md](zeros.md), [tied-windows.md](tied-windows.md) and [six-elimination.md](six-elimination.md) it suffices to handle h of period 30 with vanishing primitive order-30 Fourier coefficients and strictly alternating signs of δᵢ=hᵢ−hᵢ₊₁. Write Y_q for the full flag difference under shift 210/q. As before a prime q blocks a family of projections if every functional in that family kills every aligned block of Y_q in every row.

## Two pairings and the order-five tests

For each of the two phases of consecutive pairs, the projection by the signed difference with positive value on h excludes order two by the residue totals. Thus each phase needs a blocker from 3,5,7. A blocker has Y_q constant within all pairs of that phase. No prime can block both phases since a globally constant shift difference vanishes. Call such a blocker paired. Its δ-values in h are q-invariant on the corresponding parity of edges.

We will use the additive form
```
δᵢ = Aₑ(i mod 3) + Bₑ(i mod 5),        e = i mod 2.
```
Indeed, at least one of the paired primes is 3 or 5, so on at least one parity there is no interaction between the order-three and order-five coordinates. In CRT coordinates on the 30-cycle, take the difference between the two parity slices at the same residues modulo 3 and 5. Its Fourier coefficients involving both remaining coordinates are zero: up to normalization they are exactly the primitive order-30 coefficients of δ, which vanish because δ is a difference of translates of h. Thus the other parity slice also has no interaction. Only the constant and single-coordinate characters remain, giving the displayed form.

Suppose h varies under the order-five shift. Put zᵢ=δᵢ₊₁/δᵢ. Then z also varies under that shift, since otherwise δ would transform by a common real multiplier with fifth power one. Invariance of δ implies invariance of h by summing the constant difference around the orbit.

For each residue s modulo five at which zᵢ differs from zᵢ₊₄₂ somewhere, the length-three comparison of [tied-windows.md](tied-windows.md) requires a blocker for K(s,3). Recall the ingredients:

* The two triples have different ratios of successive differences, so are not positively affine equivalent. Starts differ by two modulo five. The common kernel on a block starting at s consists of (a,a,a+b,b,b). The order-two difference cannot have this pattern since the signs of δ are opposite under shift 105.
* A nonzero difference can block at most two such starts. If it blocks two, it consists of constant triples at one fixed start residue modulo five, with zeros elsewhere. Indeed the kernel for s uses length-three indicators starting at s and s+2. The union of two such sets of starts omits at least one residue. Their translates are independent because coefficients of a relation would be 3-periodic and zero on an entire class modulo five. Thus the two representations must use only shared starts. A third distinct pair cannot share that same start.
* A paired prime can therefore block at most one start. An isolated nonzero triple flanked by zeros cannot be constant on every aligned pair of either phase.

Let S denote this nonempty set of changed starts. Each nonconstant orbit has at least two transitions along the five-cycle of step two, so |S|≥2. If |S|=2, deleting those two edges leaves two paths and the values are constant on each path in every orbit. If the two deleted edges meet, the values are constant outside the same exceptional residue in every orbit.

## Excluding simultaneous dependence on three and five

If h varies under the order-three shift then 3 cannot block any K(s,3). Such a blocker forces δ invariant under that shift at all edges of residue s modulo five. The additive form makes this difference depend only on parity and residue modulo three. Both coordinates run freely on that residue class, so the difference would vanish everywhere.

Only 7 remains. It must block two starts, so it cannot be paired. Hence 5 is paired, and δ on one parity is invariant under the order-five shift. On the other parity pick a nonconstant orbit of δ. Along its five-cycle at least two transitions occur, with starting residues forming a set E. At each such edge of the orbit both zᵢ and zᵢ₋₁ change under the shift, since the neighboring δ-values are nonzero and invariant. Thus S contains E and E−1, giving at least three residues. This contradicts the capacity of prime 7.

It remains to consider h invariant under order three. Since h already has period 30 and the order-three shift is 70, h now has period ten.

## Ten-block tests

If the ten-block H of h has a nonzero primitive order-ten Fourier coefficient, use projections annihilating the sum of the order-two and order-five invariant subspaces in a ten-block. All ten phases work for h. As in tied-windows.md one can choose positive evaluation on H, excluding both orders by summing over blocks. Thus 3 and 7 must cover all ten phases. At least one of them is paired.

A single prime can block at most six phases. For a row y of its difference put Sᵢ(ζ)=Σ_{j=0}⁹ ζʲ yᵢ₊ⱼ with ζ any primitive tenth root. At blocked starts all four such sums vanish. If at least seven phases were blocked the gaps between consecutive blocked starts would have length l ≤ 4. Telescoping between them gives
```
Σ_{j=0}^{l−1} ζʲ (yᵢ₊ⱼ₊₁₀−yᵢ₊ⱼ) = 0.
```
A polynomial of degree at most three vanishing at four distinct roots is zero. This forces period ten in y. Since the shift defining y is a multiple of ten, summing around the orbit makes y zero.

A paired prime can block at most **one** phase. Here is the finite rank check, using the same argument as [six-elimination.md](six-elimination.md). Rotate to align the pairing at zero. Each row of the difference sums to zero over the 21 blocks separately at each offset. Work modulo 211 and exclude mode one by these sum equations. For every other 21st root z and every two distinct phases, stack the five pair equalities with the following four equations for each phase, rotated into the ten-block with the wrap multiplier z:
```
yⱼ + yⱼ₊₁ − yⱼ₊₅ − yⱼ₊₆ = 0,       j=0,1,2,3.
```
These rows span the annihilator: the differences at opposite positions must alternate. The function paired_ten in [six_modes.py](../scripts/six_modes.py) gives rank ten in all 45 × 20 cases. As the complete integer system has full rank modulo 211 it has full rank over the reals. The two primes thus cover at most seven phases. This excludes the nonzero Fourier case.

## The remaining ten-block

With no primitive order-ten component, h is the sum of a period-two and a period-five list. Thus
```
δᵢ = (−1)^i c + g(i mod 5),     Σ g = 0.
```
Here c ≠ 0 by strict alternation, and g is nonconstant by the supposed order-five variation. Prime 5 cannot be paired since each parity sees every value of g. Both 3 and 7 must therefore be paired, so |S|=2.

The two changed edges need not meet. The following argument handles either geometry. On each connected component of the five-cycle after those edges are deleted, the two ratios
```
(g(r+1)−c)/(g(r)+c),       (g(r+1)+c)/(g(r)−c)
```
are each constant as r varies over the component, since these are z on the two parity classes. The two affine expressions for g(r+1) obtained by clearing denominators imply that on each component either g is constant with constant successor values, or g(r+1)=−g(r) throughout. Indeed different slopes force g constant, and equal slopes must be −1 because c ≠ 0.

If the edges meet, the larger component consists of four consecutive residues in ordinary cyclic order. Constancy and constant successors there imply global constancy. Otherwise four successive sign reversals and zero sum force g=0.

If the edges are disjoint, the components have sizes two and three. After translation they are {0,2} and {4,1,3}, following the step-two cycle. If both have sign reversal, the odd cycle forces g=0. If both have constancy, the successors of the larger component cover residues in both components, so g is globally constant. If just the smaller is constant, write g(0)=g(2)=a and g(1)=g(3)=b. The larger component forces g(2)=−b, g(4)=−b, g(0)=−g(4), hence a=b=0. If just the larger is constant, its successors are {0,2,4}, so all values agree. All possibilities contradict variation.

This eliminates order-five variation. Thus h has period six. Strict alternation excludes periods one and three, and [six-elimination.md](six-elimination.md) excludes least period six. The resulting least period is two.

**[Assessment]** The later rows may still change at all remaining prime shifts. This result is conditional on the proper-divisor slices and does not settle the 210-marker slice.
