# Even choosing the antipodal mismatch freely fails on T

**[written proof]** For any finite family of power-free products Lᵢ Mᵢ with both sides semilinear on a⁺ and a* b a*, there is a constant c>0 and arbitrarily long words of T such that **no balanced cut within cn of any square mismatch works**, even after rotation. This strengthens the designated-center separation of [center.md](center.md) and [shiftcenters.md](shiftcenters.md). All CF factors satisfy the hypothesis. The [audited arbitrary cover](products.md) does allow such centers.

Here a center of a piece of length m means the letter at index ⌊m/2⌋. Encode 1 by b and 0 by a. For a large integer d take the word of length 4d having b precisely at positions −d,0,d. Starting at zero it is
```
b y a y,     y = a^{d−1} b a^{d−1}.
```
It is primitive since it has three b's and unequal circular spacings d,d,2d. Its only antipodal mismatches are at 0 and 2d. The centers of the pieces are opposite. We can include the swapped products by cyclic invariance and assume that X is centered within εd of zero, where ε is a sufficiently small positive constant. Its length is between 4d/3 and 8d/3 inclusive. Write Y for its complement.

Use finite Boolean combinations of linear inequalities and congruences for all the indicated membership tests. Choose d arbitrarily large divisible by every modulus. We shall use three stability rules.

1. For a^u b a^v with u,v ≥ d/2 and |u−v| ≤ 2εd+2, increasing both by d preserves membership. This is the diagonal-cone argument of shiftcenters.md. A linear form with coefficients summing to zero is unchanged, and otherwise its sign relative to any fixed bound is stabilized by the common large part.
2. When one exponent is ≤ 3εd+3 and the other at least 2d−3εd−3, decreasing the larger by d preserves membership. An inequality involving the large exponent is dominated by that term both before and after the change. The others are unchanged.
3. In a unary piece of length at least 4d/3, decreasing length by d preserves membership by ultimate periodicity.

A common ε<1/30 works for the first two rules by finiteness of the inequalities, and all changes preserve congruences.

If X contains only the central b, its two flanks satisfy rule 1 because its half-length is at least 2d/3 up to rounding. Apply the rule. Now all three spacings are 2d. If X contains all three b's then Y is unary. Apply rule 3, making all spacings d.

If X contains exactly one additional b, the cut endpoints must be close to the two neighbors at ±d. Indeed, the left and right extents of X measured from zero differ by at most 2εd+2, one is at least d and one is below d. Thus Y has one b near its end or beginning. Its short flank has length at most 2εd+2, and its long flank, in the spacing of length 2d, has length at least 2d−2εd−3. Apply rule 2 to shorten only the long flank. Again all spacings become d. Every case puts a rotated cube in the same product. Taking c=ε/4 proves the assertion.

**[assessment]** This does not exclude CL5 separators. A balanced parse node can avoid both mismatch centers. Indeed center a piece a^u b a^u at the b at d with u=⌊3d/4⌋. The complement is a^v b a^r b a^s with v ≠ s, giving the safe CF product of shiftcenters.md. The new statement excludes any construction that insists on certifying the nonsquare by an antipodal letter mismatch near the two centers, even when it may choose the split anew for every input.

## Even allowing arbitrary regular exceptions

**[written proof]** For the full Q problem the same obstruction can evade any finite list of regular fallback languages containing no square, on **all rotations**. Now assume both sides of each product are CF. The new witnesses need not be in T.

Choose distinct equal-length binary words A,B inducing the same transformation on each of the given finite automata, by pigeonhole at a sufficiently large fixed length k. Replace a,b in the witness by A,B respectively. The resulting word is primitive. In fact if the block-encoded word has a letter period s generating a nontrivial cyclic symmetry, translation by ks also preserves it. By primitivity of the block list we would have 4d dividing s. More directly, even a non-block-aligned symmetry would have to preserve the set of mismatches against the half-turn. This set lies in two opposite length-k blocks, is nonempty and consists of two identical translates. Modulo 2dk it is a nonempty subset of [0,k) and has no nontrivial translation symmetry, since a nontrivial orbit has points not contained in any interval shorter than half the circumference. The only possible remaining symmetry is a half-turn, which fails. This proves primitivity independently of the block-alignment observation.

At any rotation leave the block containing the initial cut unchanged and replace every other block by a copy of it. All automata give the same answer because the replaced blocks are complete. The result is a rotation of a single block repeated 4d times, a square. Thus no regular exception works.

To transfer the exclusions for the two CF factors, mark each cut by the block it falls in and the offset 0,…,k−1, assigning a cut on a boundary to the following block. The abstract block intervals start at these rounded-down cuts. For fixed endpoint blocks and offsets the CF membership test on such an interval is the inverse image under a finite-state transduction. It outputs the suffix of the first block, the intervening blocks and the prefix of the block just beyond the interval, of prescribed type. In particular every required bounded exponent test is still semilinear. Include in both factor labels the actual first and last abstract block types, to ensure the transductions still join. There are finitely many tests, so choose d and ε for all of them simultaneously. Rounding changes lengths and centers in block units by at most two. The proof above tolerates these additive errors by taking a smaller center radius and sufficiently large d. In rule 1 the two flanks stay positive, in rule 2 the short flank is unchanged and the long one remains positive, and rule 3 preserves a nonempty unary factor. Thus endpoint types and offsets are preserved. The joined new pieces form a rotation of the encoded cube. This gives the claimed obstruction even with the regular exceptions.
