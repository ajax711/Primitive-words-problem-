# Effective colors for the balanced products

**[written proof]** In [the R6 product theorem](products.md) the two languages of each pair may be taken decidable in deterministic linear space and single-exponential time. They also admit polynomial-time membership with O(n) advice bits on inputs of length n. These are simultaneous bounds on the same languages. This is a separate strengthening of the audited result. It does not supply CF factors.

## A coloring lemma

Consider a family of finite undirected graphs on nonempty binary strings. For each integer n ≥ 1 the descriptions have at most Cn bits, vertices have lengths at most n, and there are no loops or isolated vertices. We assume descriptions can be validated and edges listed in space O(n) and time 2^{O(n)}, with polynomially many edges, possibly repeated. It suffices to be able to regenerate the list on demand. Suppose there are at least αn distinct vertices of length at least αn, for a fixed rational 0 < α ≤ 1.

There is a single finite coloring, computable within the two bounds above, for which **every graph has an edge with different colors**.

Group strings in levels M ≤ length < 2M, M running through the powers of two in increasing order. In each graph consider levels from the highest for n down through the level containing ⌈αn⌉. There are at most B=3+⌈log₂(1/α)⌉ such levels. Some level contains a number a of vertices satisfying
```
a ≥ βn,       a ≥ 2f,
```
where f counts all vertices of higher levels and β=α/4^B. Otherwise adding each level from the top would change the current cumulative count f to at most 3f+βn. Starting at zero, even B additions cannot reach αn. In particular at the chosen level M one has M ≤ n < 2M/α.

When assigning colors to this level require the following for **every** graph in this range satisfying the two inequalities here. Make it impossible that all edges have equal endpoint colors, even allowing arbitrary future colors. We may impose the stronger condition of finding a conflict just among edges incident with the current level. For each current vertex choose one incident edge by list order. If the neighbor is a lower or current vertex, require equality to it in the bad event. For each higher neighbor require all the current vertices choosing it to have the same color. These conditions are necessary for the graph to fail. They are either inconsistent or impose at least (a−f)/2 ≥ βn/4 independent equalities on current colors. Indeed among components of current vertices linked by the requirements, a component pinned to an earlier color contributes full rank. A free component of size at least two contributes size minus one. At most f free singleton components are possible, since each needs a different higher neighbor. There are no loops. Checking this bad event takes only repeated edge scans, comparing strings and colors and comparing chosen neighbors, without storing the graph or computing its rank.

Use colors of b bits, for a sufficiently large constant b. With independent bits the probability is at most 2^{−bβn/4}. Here is a small explicit sample space giving an additional error at most 2^{−A M}, where A is an arbitrarily large constant. Index the bits of all colors at the level by distinct integers i in [0,b·2^{2M}), using the binary value with a leading 1 to index the string. Choose two independent uniform elements x,y of the binary field of degree
```
r = (A+2)M + ⌈log₂ b⌉ + 2.
```
Bit i is one fixed nonzero binary linear coordinate of x y^i. For every nonempty parity of bits the bias (absolute expectation of the sign) is at most 2^{−A M}. Indeed the corresponding sum of distinct monomials in y is not the zero polynomial. Its chance of vanishing is at most its degree divided by 2^r, and otherwise the coordinate is uniform over x. For an affine system of k independent bit equations, expand its indicator as the product of k factors (1 ± parity sign)/2. The constant contributes 2^{−k} and the absolute sum of all other contributions is bounded by the bias. Color equalities are exactly such equations on the b independent bit coordinates per formal color, regardless of dependence in the sample space.

For example, choose bβ/4 ≥ C+6 and Aα/2 ≥ C+6. There are fewer than 2^{Cn+1} descriptions for each n, and M > αn/2. Summing the probability bound over even all n ≥ 1 gives less than one. Thus some seed works at this level for any choices already made below it. Take the first one in a fixed order.

To evaluate a color, construct the seeds through its level. Their total size is O(M) by geometric summation. A field can be represented modulo the first monic irreducible binary polynomial of the indicated degree, found by exhaustive trial division in linear space and single-exponential time (existence of finite fields [published]). Enumerating all seeds, graph descriptions and edge scans, even multiplied by the time bounds of the underlying listings, still costs 2^{O(M)}. Individual colors from stored seeds use repeated squaring and polynomial-time field arithmetic. With those seeds and moduli supplied as advice the search is unnecessary. This proves the lemma.

## Applying the lemma

For J use n equal to the maximum of the two least periods. A description gives the two distinct periodic sequences by their starting primitive blocks and a subset of ⌈n/2⌉ of the first n positions. The graph edges at those positions compare the phase words. No loops occur, and the longer-period side contributes at least n/2 distinct vertices of length n. The result gives the required J on every stretch, since shifts are also among the inputs.

For H it is unnecessary to compute J to enumerate graphs. Give a word of length n ≥ 10⁹ and a choice at each possible t of either skipping or listing one of the following comparisons from products.md.

* One of the four possible short-partner edges.
* One of the two phase edges.
* A pair of untrimmed windows at any available common tag, j and pair of multipliers.

All options use a constant number of bits per t. Disallow loops and retain only graphs with at least αn distinct vertices of length at least αn, for example α=10^{−14}. All strings have length at most n. The choices, periods, predictions, windows and count of distinct large vertices can be checked by repeated scans in linear space and polynomial time. In the last count a vertex is counted when it first appears. No requirement about which edges the proof of products.md would select is necessary.

Indeed a failure at every retained cut in §4 there would give a graph of exactly this form, with all endpoint colors equal along edges. At least |T|/7 chosen comparisons are of a single type. For short partners, the actual partner has length at least n/3 and varies with t. For windows, the retained different representatives have length at least h=⌊n/10⁶⌋. For phases, at least |T|/(14·3001) distinct vertices have length at least h/1000 by the occurrence bound. Since |T| ≥ n/(50·10⁶), in all cases the stated α suffices. The effective coloring excludes such a graph.

Finally, on a single input piece the phase words, short continuations and windows have lengths at most the input length. All the finite tests of products.md therefore have the claimed bounds, reusing seeds for all smaller levels. Fixed exceptional-length singletons are harmless. The argument does not imply that either the advice or the period computations can be implemented by a pushdown automaton.
