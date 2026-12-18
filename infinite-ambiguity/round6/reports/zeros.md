# Descent with vanishing leading coordinates

**[written proof]** Assume n squarefree and that the bounded primitive exponent slices of all proper divisors > 1 are context-free. In [flags.md](flags.md), every flag whose first nonzero row is nonconstant fits a safe admissible basis. In particular at a least failing squarefree length one need consider only flags beginning with a positive constant row. This extends [descent.md](descent.md) to arbitrary zeros. We use its box selection, noncrossing transport and pruning.

## Conventions and projection

Delete initial zero rows. Append a last row of ones to make every coordinate lex-positive. A safe fit of this extension gives a safe fit of the original by dropping columns with coefficient zero on all original rows. Indeed each separating functional from flags.md vanishes on the appended row. Its value on the extended tuple is lex-positive, so a strict column already occurs in the original fit. Flags with more rows than coordinates can always be shortened by dropping rows linearly dependent on preceding rows, then restoring their linear combinations in the coefficients. This preserves first nonzero signs of all linear forms and hence fitting.

At each edge i of the circle define z_i as the limiting ratio x_i/x_{i+1}, evaluating the rows with weights 1, ε, ε², … as ε decreases to zero. Values 0 and ∞ are allowed. A finite strict comparison with a positive rational threshold is a lexicographic linear test when the threshold differs from z_i. If all z_i were equal, cycling would force a finite value 1 and identical first nonzero terms at all positions. Thus their least period d exceeds 1.

Use consecutive blocks of length b dividing n. As in descent.md, select a single rational functional F from a nonempty open set to enforce local comparisons and project each block to one scalar. Here the projected signs can vary. Choose F with nonzero entries avoiding zero on every block's first nonzero row. For each prime q dividing n/b choose two different blocks at block distance n/(bq) (they exist by primitivity). Avoid zero on one nonzero row of their difference and on one nonzero row of their sum. These finitely many exclusions leave an open choice. The **absolute values** of the projections form a lex-positive primitive list, so fit a safe admissible cone by hypothesis, with the single-ray convention when n=b.

In reconstruction, multiply each projected block by its fixed sign to obtain the absolute-value map. All remaining live positions within a block after internal cancellations have this sign before multiplication, so the weights used in transport are still |F_i|. Every positive combination of lifted columns has the prescribed block signs. A period for a prime q dividing n/b would imply equal signed projections at corresponding blocks, hence equal absolute projections, impossible. The local strict comparisons and pruning work as in descent.md. For a strict comparison on an adjacent pair, the winning endpoint survives the first cancellation even if one of the two coordinates was originally zero, because we are using the extended flag.

For composite d other than 6, take b=d and use the disjoint boxes of descent.md on the ordered symbols z. The finite-level indicator argument can first replace these symbols by their ranks. Every strict cut between consecutive distinct values is realizable by a finite positive rational threshold, even at 0 and ∞. Thus all the internal comparisons are available. For prime d, some z_i differs from 1. Its repeated strict order at threshold 1 suffices with b=d by the residue sum argument there. For d=6 with all ratios finite and positive the first row is positive, already settled in descent.md. It remains to handle d=6 with at least one extreme ratio. Both 0 and ∞ occur since the orders of the coordinates return to their starting value.

## Six phases

Use signs +, −, = to denote z_i equal to 0, ∞, or strictly between them, respectively. They record whether the order of magnitude increases, decreases or stays the same. For each b in {2,3,6} and each starting phase, take the first nonzero real row separately inside every b-block and normalize it to sum one. For b=2,3, if the convex hull of these normalized vectors misses the uniform vector, a functional of coefficient sum zero is strictly positive on all of them (strict separation and subtraction of a constant). Summing this functional over blocks contradicts the order-b period, which equalizes all b residue totals. For b=6 use instead the linear subspace
```
H = {h : h_i − h_{i+3} = (−1)^i c for some real c, all i modulo 6}.
```
It contains all residue totals for either order-two or order-three periodicity. The former gives c=0 and the latter gives constant totals on each parity. If the hull misses H, separate its projection onto the orthogonal complement from zero. In either separation replace the functional by a rational one strictly smaller in each entry but still positive on all the finitely many normalized vectors. This open choice forces positivity of the original separating functional on every reconstructed block, sufficient for projection.

Here is the small finite case check if all these separations fail. Inside a block mark a coordinate 1 when present in its first nonzero row and 0 otherwise. A + edge forces its left mark to be zero, a − edge forces its right mark to be zero, and = forces the two marks equal. At least one mark is 1. These necessary rules are closed under taking the union of nonempty supports. For b=2,3 the supports available across starting phases spaced by b must jointly cover the b positions. We may union supports within any single phase. For b=6 some allowed support must be that of a nonzero nonnegative member of H, hence either repeat after three or contain every even or every odd position according to the sign of c.

[Finite enumeration](../scripts/six.py) loops over all 3⁶ sign strings containing both + and −, taking representatives under rotation and reversal with sign exchange. For each rotation it tests the three necessary conditions above, looping over every binary support of the given length. The only surviving representatives are
```
+====-
+==-+-
```
Reversal preserves noncrossing, periods and fits. Thus orient the list as displayed. In both cases z₀=0, z₁ and z₂ are finite positive, and z₄ is finite.

## A functional for both survivors

Write r=z₂. Choose 0<a<r small and t>max(r,z₄) fixed. Choose B>0 such that
```
s = (a+tB)/(1+B)
```
is slightly above r. This is possible by continuity, with B tending to (r−a)/(t−r) as s decreases to r. Arrange a s t < 1 by first making a sufficiently small. Take the functional
```
G = (1, −a, −(1+B), a+tB, B, −tB).
```
Both parity sums vanish, so G summed over blocks excludes order three if strictly negative. Its value on every block's first nonzero row is strictly negative. In fact the middle contribution is (1+B)(s−r)x₃ at the scale of coordinates 1,2,3, which are comparable. The first pair contributes −a x₁ at that scale, dominating it for s close enough to r since x₁/x₃ tends to z₁ r. The last pair contributes strictly negatively at the scale of coordinate 5 since z₄<t. Whichever of the two scales dominates, the first nonzero total is negative.

Choose F rational, slightly **larger** componentwise than G, retaining negativity on those first rows. Retain the coefficient signs and the three ratio bounds
```
a' = |F₁/F₀| > z₀,   s' = |F₃/F₂| > z₂,   t' = |F₅/F₄| > z₄,
a' s' t' < 1.
```
These conditions define an open choice. Cancel the three disjoint pairs (0,1),(2,3),(4,5) first. Their strict comparisons persist under positive recombination. Thus in every block the product of the even coordinates is strictly smaller than the product of the odd ones. Here we are testing ordinary positive real combinations of all the lifted columns before pruning. An order-two period shifts by n/2, which is odd, so it would equalize the two global products. This rules it out. Meanwhile F negative forces G negative, excluding order three as required. Projection and pruning now finish the proof.

**[assessment]** When the leading row is constant every adjacent limiting ratio is 1. Information in the lower rows can then require exact cancellations rather than open choices of F. The theorem does not show that these flags fit and does not resolve context-freeness of Q.
