# Finite cross-length products cover the CL5 family

**[written proof]** There is a coloring C of all finite binary strings, including the empty string, with at most 18 · 1805 colors such that
```
C(y) = C(z)  implies  1y0z is primitive.
```
Thus even with the cut fixed at the second marker one can cover T by finitely many arbitrary-set products contained in Q. Take the products (1D)(0D) over the color classes D. This is a cross-length statement, with no restriction on the ratio of the two lengths in a product. In particular every required witness 1y0y uses a balanced cut. Compare [R4 crossing](../../claude_round4-5_2026-11-18/reports/crossing.md). The sets are not asserted to be context-free.

## Two predictions

A linear period p of a word of length m means equality at all positions distance p apart within the word. Use the Fine–Wilf theorem [published] in the form that length at least p+q−gcd(p,q) forces the gcd period when p and q are periods.

For a tail y put m=1+|y|. Use the following three initial colors jointly.

* Parity of its number of ones.
* The bit b such that b y has a period at most m/2, or a blank if there is none.
* The bit b such that b y has a prefix of length at least m/3+3e with period e, for some positive integer e, or a blank if there is none.

The second color is well defined since two candidate periods agree on the tail of length m−1 in the Fine–Wilf sense. The two predicted bits, at the two period offsets from zero, must coincide. For the third color we **add the restriction e ≤ m/100**. Then any two qualifying prefixes overlap on at least the sum of their periods minus their gcd after deletion of the first letter. Again the predicted bits agree. These colors give at most 18 types.

## Few shorter neighbors of the same type

Join two tails if one ordering gives a power 1y0z. There are no loops since opposite letters in 1y0y mismatch at exactly two positions, so the exponent would divide two and a square is impossible. Fix a longer endpoint y and allow ties. By rotation write the power as
```
X Z,    X = b y,    Z = (1−b) z,    m=|X| ≥ s=|Z|.
```
Count neighbors of the same type for each b separately. Parity forces odd exponent since XZ has an odd number of ones. Use its primitive root of length d.

If d ≤ m/2, then d is the least period of X. A smaller period would give a proper divisor period on the whole root by Fine–Wilf, contradicting primitivity. If s ≥ 2d the second colors differ. Otherwise s < 2d and s ≡ −m modulo d, giving at most two choices. The continuation Z is determined by X and s.

If d > m/2 the exponent must be three. The two pieces then have the form
```
X = P Q P,      Z = Q P Q,
L = |P| = m−d ≥ m/3,     a = |Q| = m−2L > 0.
```
Here a ≤ s/3 and L ≥ s/3 by m ≥ s. A choice of L fixes Z. We show that fewer than ten distinct eligible L can lie in any interval of width at most m/200.

Suppose ten do, and let L and H be the smallest and largest. Each candidate length is a border length of X. Hence the prefix of length H has every period H−J for smaller candidate J, since its suffix of length J is the suffix of length J of X. Let e be its least period. It is at most m/200. Each H−J is a multiple of e by Fine–Wilf on this prefix, so H−L ≥ 9e. In particular the third color of y is b.

Use the decomposition for the smallest length L. The initial Q of Z agrees for at least 9e positions with the continuation of the e-periodic prefix P, since a=m−2L ≥ 2(H−L). Its initial letter is 1−b. We claim the third color of z cannot be b. Suppose instead that b z has a prefix of length B ≥ s/3+3f of period f ≤ s/100. This prefix differs from the corresponding part of Z just at position zero.

If f ≤ e, the common positions 1 through 9e−1 of the two possible periodic continuations suffice for Fine–Wilf (use just the first min(B,9e)−1 positions if needed, since s ≥ 2a ≥ 36e). The previous bit is therefore the same, impossible. If f > e, the proposed f-periodic prefix extends at least 3f letters into the central P because a ≤ s/3 and L ≥ s/3 ≥ 3f. The first 3f letters there have least period e. Indeed they have period e, and any smaller period would give a proper divisor period on the first e letters by Fine–Wilf, contradicting minimality on the full H-prefix. Thus e divides f by Fine–Wilf. The f-periodic prefix, agreeing with an e-periodic word on at least f consecutive letters, is itself e-periodic throughout. Its first bit must agree with the bit at offset e in the initial Q, again impossible.

There are at most 100 half-open intervals of width m/200 covering [0,m/2), so at most 900 such neighbors for each b. Including the small d case gives at most 1804 same-type neighbors of length at most |y|. Greedily process tails by increasing length with arbitrary tie order, assigning one of 1805 additional colors different from those already used on these neighbors. The combined coloring proves the theorem.

**[assessment]** Color equality allows all substitutions of entire marked halves in a common class. The proof does not allow substitutions at arbitrary nested sites and gives no CF implementation of the prefix predictions or greedy refinement. A finite cover by CF classes with the same property would refute CL5, though it would still not decide Q.
