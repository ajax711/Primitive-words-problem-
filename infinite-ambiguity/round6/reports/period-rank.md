# Independent changes inside a loop with a prescribed period

**[written proof]** The same-phase bound in [repeated-graphs.md](repeated-graphs.md) controls entire connected components, not just individual edges. This gives a near-full-dimensional grid of **legal loop replacements**. The argument works with every parse and does not assume any ambiguity bound.

## 1. Statement

Fix a binary CNF grammar G. For every n≥2 there are distinct positive integers q₁,…,qₙ, an integer D≥1 and a real c>0. The ratio max qᵢ/min qᵢ can be made arbitrarily close to one. For every sufficiently large integer N put
```
                 T = a b^{Nq₁} ⋯ a b^{Nqₙ}.
```
Consider any derivation A ⇒* L A R in which L,R are positive powers of arbitrary rotations of T, with exponents r,s. Write m=r+s. There is **no upper bound** on these exponents.

In the string L#R, count the b-gaps after a markers, treating # as a separator. There are mn such positions. One can reserve at most 12m of them and, for every other position i, change its length by
```
                   D tᵢ,        |tᵢ| ≤ floor(cN),   tᵢ integral,
```
independently and simultaneously. Each unit change affects at most one other position, which is reserved, by an integer amount bounded in terms of n,G alone. The prefix before the first marker of each flank stays fixed. Every result is still a loop at **the same A**, with the same hole. The changes add linearly. The result is useful for large n, and there is no assertion that c stays positive uniformly in n.

If L(G)=Q then T is primitive by its distinct gap lengths, and [simultaneous-loops.md §2](simultaneous-loops.md) supplies at least one such loop at a useful variable for every T. This invocation uses uniform paired pumping. The grid statement itself requires neither paired pumping nor soundness of G. In a grammar for Q, arbitrary successive choices of these modified loops must still produce primitive words in every accepting context of A.

## 2. Turning a loop into a gap graph

For each A use a grammar for the terminal strings L#R of loops at A. Start at a marked copy of A, follow one chosen child at each binary rule with the mark, and let the marked A terminate in #. Unmarked children use G. This is CNF, with # standing for the unexpanded occurrence. Fix a parse arising from the given loop.

Use the finite chain decompositions of [graph-diversity.md §1](graph-diversity.md), counting both a and # as markers, and including the initial gap before all markers. Each chain along the tree of marker descendants has a semilinear set of possible pairs of b-lengths attached to its two sides. Choose a component containing the actual pair and any representation by its periods. There are mn+1 markers and mn+2 gap vertices. The initial gap and the gap following # are the two flank prefixes. Each period is a column on one or two vertices with bounded positive entries on its support. Their multipliers are independent nonnegative integers. The two-vertex columns draw noncrossing edges because marker intervals are laminar. There are O(mn) base contributions and period columns, with constants fixed before n is chosen. Use common bounds across the finitely many A.

Choose a small constant η>0 below. Freeze every multiplier <ηN, absorbing its contribution into a nonnegative vector w along with the chain bases. For a constant C depending only on the decompositions,
```
                 x = w + P u,     |w|₁ ≤ C mn (1+ηN),
```
where x is the original vector of gap lengths and all remaining multipliers uⱼ≥ηN. Form the graph of the remaining columns, with singleton columns as loops. Include isolated vertices.

Each flank contributes successive blocks of n markers, starting at its first a. In each block the intended gap labels are a cyclic rotation of 1,…,n. Only the last a of each flank can have a truncated gap. Mark these two vertices and the two prefixes as exceptional, even when no truncation occurs. All other vertices with phase j have length Nqⱼ.

## 3. Few small components can lose rank

Consider a connected component on k≤n vertices whose columns do not have row rank k. Along a spanning tree the k−1 columns of its edges are independent by leaf elimination. Thus there is one left null direction, nonzero at every vertex since each edge equation relates the two endpoint values by a nonzero ratio. This includes isolated deficient vertices with k=1.

Normalize the null vector f to maximum absolute entry one. There are only finitely many possibilities up to sign and labeling for k≤n, since tree shapes and the edge entries range over finite sets. Choose the qⱼ to avoid all equations
```
                     Σᵢ fᵢ q_{jᵢ} = 0
```
for these vectors and injective phase assignments i↦jᵢ. These are finitely many proper hyperplanes. Choose positive distinct rationals in any desired open interval near one off the hyperplanes and clear denominators. Let λ>0 be the minimum absolute value of these finitely many sums.

A small deficient component avoiding exceptional vertices and with no repeated phase must therefore spend at least λN of w, since f·x=f·w on it. Choose η≤λ/(2Cn) and take N≥2Cn/λ. The total bound of §2 allows at most m such components.

For each remaining small deficient component without exceptional vertices, select a pair of vertices of equal phase. The chosen chords do not cross: alternating endpoints in disjoint components would require intersecting paths in the disk. More explicitly, connect each pair by a simple graph path, perturbing intermediate boundary contacts slightly inward in disjoint neighborhoods. Paths between alternating boundary points must meet. Thus [the equal-phase bound](repeated-graphs.md) applies even though a selected chord need not be an actual edge. There are at most 3m−4 such components. At most four more touch exceptional vertices. In total at most 4m small components are deficient.

In particular the whole matrix P has row rank at least mn+2−4m−(mn+2)/(n+1), since every larger component loses at most one dimension by the same tree argument. Rank alone would not ensure bounded integer adjustments.

## 4. Legal adjustments with uniform costs

For each small full-rank component without exceptional vertices take a square nonsingular submatrix of columns. Its inverse gives rational changes realizing any unit coordinate vector. On each other small component reserve the exceptional vertices and choose one additional root if needed. The root must be a nonprefix vertex, and may be the exceptional last a of a flank. If all vertices are exceptional no moves are needed. For each nonreserved i solve along the path from i to the root, starting with a unit increase at i and successively cancelling each intermediate change. Only the root may also move. Even a prefix used internally on the path has net change zero. There are at most 4m roots on deficient small components. A full-rank small component touching an exceptional vertex can simply use its inverse as above for all nonexceptional coordinates, without a root.

For a large component take a spanning tree. Partition its edges into connected groups of n to 2n−1 edges and possibly a final smaller nonempty group. Root the tree and work upwards. Each child passes up fewer than n unused connected edges attached to that child. Add the edge to the child to obtain a bundle of at most n edges. At the parent collect bundles until reaching n, issue that group and start again. Pass the remainder upwards. This gives at most e/n+1 groups for a tree with e edges. A large tree has e≥n, so the total group count g is at most 2(mn+2)/n. Reserve all vertices shared between groups, at most g in total by counting vertex incidences (a tree with h groups has exactly h−1 excess incidences). Also reserve all exceptional vertices and one nonprefix root per group that has any nonexceptional vertex. Within each group use the same path construction toward its root for every nonreserved vertex. Intermediate changes cancel even when a path passes through another reserved vertex.

Excluding the two prefixes, the total number reserved is at most
```
                  4m + 2 + 2g ≤ 8m + 2 + 8/n ≤ 12m
```
since m,n≥2. All local solves here have size at most 2n with coefficients drawn from a fixed finite set. A common denominator D makes all changes integral, and there is a uniform bound J≥1 on the absolute change of any multiplier for one such scaled move and on its output at the root. Each column is used by at most 2n moves, as the tree groups are edge disjoint. Choosing c≤η/(4nJ) keeps all multipliers nonnegative simultaneously. Chain replacement realizes each resulting vector exactly in the marked grammar.

## 5. Even full rank can coexist with soundness

Here is a single CFG inside Q that has the required loops on **every** T with distinct positive gaps, without assuming that n is even. For this example take n≥2. Write E for a pair of positive gaps with equal lengths, S for a pair with unequal lengths, always including both leading a markers. They are context-free by matched recursion, with an extra nonempty unary run on the larger side for S. Use the grammar
```
                 Start → E A
                 A → S | S A S .
```
Thus the number of gap pairs is even and only the initial pair is tied. If a proper root has d markers and the whole word has h markers, then d divides h and h is divisible by four. For even d, shifting by d markers repeats the tie at another pair. For odd d we have d | h/4, so shifting by 2d markers does the same. Both are impossible. One may binarize the recursive rule by a fresh variable without changing the displayed loops.

In T² the 2n gaps split into n consecutive strict pairs, since even the last and first gaps of T are distinct. Hence A ⇒* T² A T². In fact **all** 4n gaps on the flanks may independently change by arbitrary integers of magnitude at most floor(N/3). Positivity and strict inequalities persist, and every such pair of flanks is admitted by the same recursion. The tie outside the loop survives. The construction misses, for example, every input with no equal adjacent gaps.

This isolates why the grid alone does not force a power. It controls replacement of the flanks, while the rest of the derivation can contain a decisive constraint. To use the result against a grammar for all of Q one needs to control the context as well, or to force changes through a boundary where some of the nearby gap lengths become equal. The estimates above do not guarantee that the grid reaches such a boundary.

**[computational]** For N=3, qᵢ=i and n=2,3, fix E at lengths (1,1) and the central S at (1,2). Exhaust all changes in {−1,0,1} at the 4n flank gaps. All 6,561 and 531,441 respective binary expansions passed the doubled-word test for primitivity.
