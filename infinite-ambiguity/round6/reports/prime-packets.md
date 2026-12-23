# Independent prime obstructions with indistinguishable powers

**[written proof, unaudited]** We give a common family for two different arguments. In [prime-controls.md](prime-controls.md) several primes could share one separating row. Here **every** parse needs full row rank, a different order of growth in its actual repetitions for each prime, and disjoint long comparisons incident with the changed positions. On these same inputs even knowing the exact transition counts and all linear prefix extrema of bounded deterministic machines on a bounded number of freely chosen arcs cannot certify primitivity. We construct actual powers with identical observations.

## 1. Parameters and construction

Fix a binary CNF grammar G inside Q, a state bound s and a cut bound k. Take t an arbitrarily large power of two greater than k. Let L=s! and take h an arbitrarily large power of two. Choose t distinct primes p₁,…,pₜ including all prime divisors of 2·3·5·L. Put R=∏pⱼ. The list of gaps in the binary word ∏ ab^{xᵢ} will have length

    m = h · 20L · t · R.

Thus its prime divisors are exactly the indicated primes. A block comprises h gaps, one peak and h−1 fixed smaller fillers. All gaps are positive multiples of a common D chosen below. For an integer N tending to infinity the ordinary block A has peak D N^{t+1}. Block Bⱼ is identical except for adding D N^j to its peak. Fillers can all equal D.

Use units T=A^L and Wⱼ=Bⱼ A^{L−1}. In slot j use two equal-length strings

    U = T T Wⱼ T,       V = T Wⱼ T T.

A slot consists of five such strings in order U V C U V with C either U or V. A frame concatenates slots 1 through t. In frame l, 0≤l<R, take C=V in slot j exactly when l=0 modulo pⱼ. Denote the word by w. For each j let wⱼ replace all the middle choices in slot j by U. Positions are aligned in letters as well as markers at slot boundaries.

The shift by m/pⱼ gaps advances R/pⱼ frames. It preserves all slots other than j and changes some middle choices in j. Consequently w is primitive and wⱼ is a pⱼ-th power. Indeed any proper power starting at a marker would repeat its gap list with some prime exponent dividing m. This argument includes primes already dividing the frame length.

Write X for the gap vector of w. Let dⱼ be the signed difference (V minus U) of the two peak indicators at the middle choices changed in wⱼ, extended by zero everywhere else, so

    X − X(wⱼ) = D N^j dⱼ.

The supports are disjoint. For i≠j the vector dᵢ is invariant under the shift m/pⱼ. Each dⱼ has coordinate sum zero.

## 2. A power preserving all arc observations

Here is the observation model on a linear arc of letters. Run arbitrary deterministic finite automata with at most s states from the left and from the right, with arbitrary initial states. At a letter record its label consisting of the letter and the two incoming states. We may take the joint label for **all** such machines and initializations at once. Count labels by their multiplicity vector. Retain

* both final states for each pair of machines and the total count vector,
* for each label, the convex hull of count vectors strictly before occurrences of that label, with the empty hull allowed.

These data include the extrema of every linear function of prefix counts, also conditioned on the next label. One can expand each label into any fixed list of weighted outputs, since the partial contribution within a label at any given offset is fixed. Suffix versions follow by subtraction. There is no restriction on the decision function of the data.

For **any** partition by at most k cyclic cuts at arbitrary letter boundaries (use at least one), one and the same wⱼ gives exactly these observations on every arc, at the same cuts. We can retain even the letters on either side of every cut. This rules out a sound existential certificate based on these summaries, including one choosing the cuts after seeing the input. It does not concern a universal test over all cuts.

To prove it, require D divisible by L and D≥s. On any state set of size ≤s, iterating the b map at least s times depends only on the exponent modulo L. Thus A and Bⱼ have the same transformation, also when read backwards. T and Wⱼ induce the same idempotent transformation in each direction, since the L-th power of a map on ≤s points is idempotent.

At most k slot indices contain a cut strictly inside some occurrence. Choose j outside these indices. Every changed slot is intact. All exterior labels remain unchanged because the transformations through the slot agree in both directions. Within the slot every unit except the very first and last has the same pair of incoming boundary states, from idempotence. Its entire label sequence depends only on whether it is T or Wⱼ. The outside units are unchanged too.

In particular each of the three interior strings has identical total vector v regardless of type. For comparison with the first and last strings one must allow their outermost units to have different labels. Those units are both T and never changed. Temporarily replace their labels by the labels of an interior T. Now all five strings have total v. The two possible middle strings each have identical copies both before and after them. Every prefix point at a letter of the middle string is a convex combination of the corresponding points in those two copies, by translation by multiples of v.

For the actual labels, restrict this interpolation to points in the **second and third units** of the middle string. Both corresponding points are strictly between the outermost units of the slot, so all three prefix vectors acquire exactly the same translation from restoring the first unit, and the next labels agree. The first and fourth units of the middle string have unchanged prefixes and labels directly, since the two intervening units merely exchange order and preserve their sum. Thus all changed points are redundant for their respective hulls on both words. This works independently in each changed slot, as each has unchanged total. The claim follows.

In fact one can make any subset of the untouched slot indices constant simultaneously. This gives at least 2^{t−k}−1 distinct powers with the same observations. Their exponents include the product of all primes for the untouched indices, by repeating the frame sequence with period R divided by that product.

**[computational]** [check_prime_packets.py](../scripts/check_prime_packets.py) checks 67,200 gaps with four prime replacements and 494 changed sites, and 2,296 prefix interpolations with the joint labels of every two-state binary machine from both starts in both directions. The two flanking copies are at distances two and one strings for U, one and two for V. This checks §§1–2 at small D, independently of the grammar modulus in §3.

## 3. What an unrestricted parse must do

Use the protected chain decomposition of [parse-inequality.md §2](parse-inequality.md) with the actual used types as in [prime-controls.md §2](prime-controls.md). Write

    X = c + P u.

Here c is bounded for fixed G,m, and columns of P have bounded positive integer entries on one or two positions, with noncrossing pairs. Each of the nonnegative integer multipliers u can independently be increased. Take D also divisible by the nonzero absolute minors in the prime separation argument, for all possible P. All choices of D precede N.

Put Vⱼ equal to the subspace fixed by the shift m/pⱼ. There is a rational row gⱼ vanishing on Vⱼ with gⱼP≥0 and gⱼX>0. Indeed otherwise −X belongs to Vⱼ+cone(P) by separation. Taking shift differences and choosing independent columns in a nonnegative solution gives an integral solution by the choice of D, producing an accepted power. Since X(wⱼ) belongs to Vⱼ we may normalize gⱼdⱼ=1. The other dᵢ lie in Vⱼ. With rows collected in M and columns dⱼ in E this gives

    M E = Iₜ,             M X = D (N, N², …, Nᵗ)ᵀ.

For each possible P select such rows once whenever feasible. The normalization involves only E, so the list is finite independently of N. In particular full row rank holds even on the changed positions alone, for any choice of normalized witnesses.

### Different scales in the same tree

All entries of MP are nonnegative. For each j,

    Σₐ (MP)ⱼₐ uₐ = D N^j − gⱼc.

There are boundedly many terms and all positive coefficients lie in a fixed finite set. Thus some column aⱼ with positive j-th cost has multiplier Θ(N^j). It has zero cost in every row i<j, whose entire budget is O(N^i). Hence the chosen columns give a triangular nonsingular minor of MP. These are actual multiplicities in the decomposition, possibly unary progression units. We do not infer that the t columns themselves are all pairs.

### Disjoint long links at the largest scale

By expanding the determinant of ME by multilinearity choose one position vⱼ in each supp dⱼ such that the t vectors M[:,vⱼ] are independent. At each such peak at least one incident column has multiplier Ω(N^{t+1}), by the bounded number and size of columns and the bounded residual. For sufficiently large N its entire cost vector is zero by the budgets. It cannot be unary, since M[:,vⱼ] is nonzero. Its other endpoint must be another peak, since the fillers are bounded. The two endpoint vectors are opposite positive multiples of one another.

In fact the t selected positions lie in **distinct connected components** of the graph of all zero-cost paired columns. Along any path the endpoint vectors are proportional. In particular the t incident links form a noncrossing matching. Each spans a positive multiple of h markers, also around the other side of the circle. Their large multipliers come from actual erased two-sided simple cycles, since unary progressions cannot give pairs. All estimates are uniform over parses for fixed construction parameters as N grows.

## 4. Remaining issue

The power in §2 may depend on the cuts. A grammar can use unboundedly many subtrees and can distinguish the order of pushes having identical transition totals and prefix extrema. The matching in §3 is necessary, but it does not require the grammar to compute the primes or to store a separate state for each of them. A repeated local rule could supply many disjoint links.

One precise sufficient lemma for the negative direction is that for each fixed CNF G inside Q there exist allowed parameters and arbitrarily large N for which no accepting parse of w has the triangular minor and matching above. By §3 this is equivalent to missing such words for arbitrarily large N at those parameters. It is a stronger target than merely missing some primitive word. No such lemma is proved here.
