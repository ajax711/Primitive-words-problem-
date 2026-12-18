# Finite products for primitive necklaces

**[audited report](products-audit.md)** Conjecture R6 in [R4 crossing.md, §2](../../claude_round4-5_2026-11-18/reports/crossing.md) holds. There are finitely many pairs of arbitrary languages (Lᵢ,Mᵢ) over the binary alphabet with

1. Lᵢ Mᵢ ⊆ Q for each i, for all combinations of lengths.
2. Every primitive word of length n ≥ 2 has a rotation XY in one of the products, with n/3 < |X| ≤ 2n/3.

One can add the two single letters separately, with an empty second factor. A balanced factorization is impossible at length one. The empty word and longer unary words are excluded. The languages below have **no context-freeness guarantee**. The result resolves the arbitrary-set question only.

The main idea is to move two cuts in opposite directions, keeping a square mismatch fixed at the two centers. A highly periodic piece predicts at most two short partners. At comparable lengths one remaining obstruction is a cube, tested by aligning two windows. The moving cuts make it possible to distinguish unequal objects by one finite coloring simultaneously for every primitive word.

## 1. Finite tests

Choose a function H giving each finite binary string one of K colors, to be fixed in §4. Every test uses just finite information calculated separately on each piece. Put m=|X| and s=|Y|, both positive. Index from zero. Keep a pair only if it passes every test below.

**Square.** When m+s is even require the letters at ⌊m/2⌋ in X and ⌊s/2⌋ in Y to differ. They are antipodal.

Call a piece X periodic here if its least linear period p is at most m/2. Then X lies in a unique bi-infinite extension by its first p letters repeated, with origin at its beginning. The p-letter block is primitive, since otherwise X would have a smaller period. For a boundary of X record the p letters starting there in that extension as its phase word.

**Short partner.** For periodic X compute the continuations immediately after X of all lengths u satisfying
```
0 < u < 2p,      m+u ≡ 0 mod p.
```
There are at most two. Require H(Y) different from the colors of all these continuations. Apply also with X,Y interchanged. Any exact equality would make the concatenation a power up to rotation.

**Two periodic pieces.** If both are periodic, compare the colors of the end phase of X and the start phase of Y, and likewise at the other join. Require at least one unequal comparison. If both pairs of phase words were exactly equal, the periods would have equal length p and the extensions would agree through both joins. The circular word would have period p and be a power.

**Comparable cube.** If m+s is not a multiple of three the test passes. Otherwise use the following windows, requiring at least one available pair with unequal colors. For j=1,2 the centers are
```
i = m − ⌈jm/3⌉  in X,         k = ⌊js/3⌋  in Y.
```
The second in the concatenation is exactly j(m+s)/3 after the first. For each dyadic scale M=2^b with b≥0 and M ≤ m ≤ 4M, X offers a slot tagged by b modulo 4. Each tag occurs at most once. Define the same slots for Y. In a common tag compare windows around i,k with A steps to the left and B steps to the right, endpoints included, whenever both windows fit. At scale M the choices A,B are independently h times ⌊M/10000⌋ for 0 ≤ h ≤ 50000. Compare by matching the two integer multipliers, even if the underlying scales differ.

The window color includes H of the window and one further finite entry. Delete ⌊M/20000⌋ letters at each end. If a nonempty periodic piece remains, include a second coloring J of its start phase word, otherwise use a blank. Equal windows at equal scales always get identical colors.

All tests are relations on finite labels. Store lengths modulo six, center letters, the periodicity flag, H of the piece, its predicted colors, phase colors and the finite table of available window colors. Absent entries have their own symbol. Taking one product per passing label pair suffices.

## 2. Soundness for arbitrary lengths

Suppose XY is a power with primitive root length d and exponent e. The square test excludes even e. Write l=max(m,s) and r=min(m,s).

If d ≤ l/2 the longer piece has least period d. Otherwise a smaller period and d give their gcd by Fine–Wilf [published], since length at least 2d suffices for the bound p+d−gcd(p,d). A proper divisor period on the first d letters contradicts primitivity of that rotation of the root. When r < 2d the shorter piece is exactly a predicted continuation, excluded by the short-partner test. When r ≥ 2d both pieces have least period d and the phase words match at both joins.

If d > l/2 then e < 4, so e=3 and r=3d−l > l/2. In every common tag the two scales coincide. Indeed their ratio is at most 8 by the length ratio and the slot definition, and different scales of one tag differ by at least 16. Thus all available window pairs agree by cube periodicity. This fails the cube test even if there are no available pairs. This proves soundness.

## 3. Moving cuts on one primitive word

Take n ≥ 10⁹. When n is even rotate to have unequal letters at positions 0,n/2, possible by primitivity. When n is odd use any origin. Work on the circle. Let X occupy [−t,t) and Y its complement [t,n−t), where t is an integer from n/5 to n/4. Both lengths are strictly between n/3 and 2n/3 and the square test passes. We produce a set of at least h=⌊n/10⁶⌋ consecutive choices in steps of three, with the following cube property.

If 3 does not divide n there is no cube requirement. Otherwise fix a nonconstant orbit of three positions spaced by n/3. Choose an interval of t of length at least n/1000 on which every orbit point is at circular distance at least n/1000 from both boundaries. Indeed at most six forbidden intervals each of length 2n/1000 are removed from an interval of length n/20, leaving at most seven components (the forbidden arcs are spaced periodically by n for each point and boundary). Both pieces have length greater than n/3, so each meets this orbit. Its division between the pieces is unchanged on this interval. Choose a differing pair across the pieces, in the forward direction from X to Y by jn/3. Take h successive choices of t at step three inside the interval.

One fixed window comparison covers that pair for all h choices. Use M the largest power of two at most n/3. Both lengths belong to [M,4M]. At the first t, the two differing positions have the same signed offset from their respective centers i,k. Choose a window containing that offset and zero, rounding the necessary left and right radii up to grid multiples after adding 100h to each. This fits because the orbit points have margin n/1000 and the centers have margin at least n/10, while the grid spacing is at most n/30000. The multiplier bound suffices since the largest radius offered exceeds 4M for n ≥ 10⁹. As t increases by three each absolute center moves by 3−2j, that is, one position in a common direction, and the boundaries move by three. Thus the same windows fit throughout and always contain the fixed differing pair with margin at least 90h.

We use a fixed finite coloring J of primitive strings with this property. Start two distinct one-sided infinite periodic sequences at any phases, with least periods p,q. Color each successive position by J applied to the primitive period block starting there. In any stretch of length D=max(p,q) their color strings differ in at least D/2 positions.

To prove existence, assign independent uniform colors from a palette of size 2²⁰ to all primitive strings. Fix an ordered pair of distinct sequences. Their phase words differ at every aligned position. Among any prescribed ⌈D/2⌉ positions in the first D, the words on the larger-period side are all distinct, since a primitive block has distinct rotations. Requiring all these comparisons equal in color imposes a graph of equalities without loops involving at least D/2 vertices. Its rank (number of vertices minus number of connected components, counting only incident vertices) is at least D/4. Thus the probability is at most 2^(−5D). There are at most 2^D subsets and fewer than 2^(2D+2) ordered pairs with maximum period D, including phases. Summing these bounds for D ≥ 1 gives less than one (at D=1 the bound 2^(2D+2) can be replaced by 2). For clarity, after that replacement the bound is 1/8 + Σ_{D≥2} 4·2^(−2D) < 1. This gives J. All shifts are already included in the choice of sequences.

Return to the h cuts. If either side uses at least h/20 distinct whole windows, retain one choice per distinct window on that side. At each retained cut there is a specific comparison of unequal strings by H which, if distinguished, passes the cube test. Otherwise on each side some two of the first ⌈h/20⌉+1 windows coincide. Because their starts move one position per step, the union of each such pair has period equal to their displacement, at most ⌈h/20⌉. Every trimmed window on that side throughout the h choices is inside that union, since the trim is between 2h and 20h. It still includes the fixed differing point with ample margin. In particular its length exceeds twice the displacement. All these trimmed windows are factors of one periodic sequence on that side, and their least periods coincide with its least period by Fine–Wilf as in §2. Their phase words advance by one step together (read the choices in reverse order if necessary). The two periodic extensions are distinct, since the fixed mismatching positions are aligned within the trimmed windows. Apply J on disjoint full stretches of length D and discard the final remainder. At least h/3 choices certainly pass the cube test. Retain them. When 3 does not divide n retain all h choices.

## 4. Simultaneous separation

There are now at least h/20 choices. Discard those at which both pieces are periodic with both periods below h/1000. There are at most 2h/1000+1 such choices. Indeed if two values of t differ by at least 2h/1000, the larger X and the larger Y cover the circle and overlap at each join by at least the sum of their periods. Their extensions agree through each overlap by Fine–Wilf. More explicitly, on the line take the larger X around zero and its translate around n, and lay the larger Y between them. The agreement intervals force all three bi-infinite extensions to be identical. Thus n is a period of that sequence and the whole word repeats a smaller block, impossible. Write T for the retained cuts, with |T| ≥ h/25.

At each retained choice where the two periodic pieces test applies, select one join with genuinely distinct phase words, possible by primitivity. At least one of the two periods is ≥ h/1000. As the choices vary, a fixed phase word of that length or longer can occur only a bounded number of times on a specified side at a specified join. In fact on one side all pieces are nested. For pieces with the same least period p and length at least 2p, their extensions agree in absolute coordinates by agreement on the smaller piece. Equality of phase words requires congruent join coordinates modulo p. The join moves by at most 3h in total, so there are at most 3001 occurrences.

Now assign H independently and uniformly on all strings from an alphabet of size K. If every retained cut fails, then at each cut at least one of the following comparisons of genuinely distinct strings has equal H-colors.

* A specified whole-window comparison when required in §3.
* One of up to four short-partner comparisons.
* The selected phase comparison at one of the two joins.

There are at most seven choices per cut. For any assignment of failures, one of these seven types occurs at least |T|/7 times, counting the two directions and the two candidate lengths in increasing order separately. The resulting equality graph involves at least |T|/(14·3001) vertices. For windows this follows from the distinct representatives, for short partners from the distinct actual piece lengths on a given side, and for phase comparisons from the occurrence bound (if the large side changes, allow a further factor of two). Conservatively the rank is at least |T|/(28·3001). The probability of failure for the word is at most
```
7^|T| K^(−|T|/(28·3001)).
```
Here no independence of comparisons was assumed. Only colors on distinct strings are independent. Since |T| ≥ n/(50·10⁶), one fixed finite K makes this bound at most 2^(−3n) for all n ≥ 10⁹. Sum over at most 2^n words per length. The sum is below one, giving a simultaneous choice of H. Equivalently, the finite union bounds on any finite set of lengths and compactness of finite colorings give the same conclusion.

Finally cover each shorter primitive word of length at least two by a singleton product split at ⌊n/2⌋, with the length-three split taken at 2. This gives the required strict lower and weak upper bounds. The products need not use the test labels for these finitely many exceptions.

**[assessment]** No effective pushdown implementation follows. Even the phase computation uses exact least periods, and the coloring existence argument places no language-theoretic restriction on its fibers. Any obstruction to the product characterization of context-freeness must use more than the arbitrary-set products asserted here.
