# Many changes of direction or branches on a single family of words

Written proof, awaiting independent review. This argument uses arbitrary
sound CFGs, arbitrary rotations and macroscopic errors in the position
of a spine. The slopes need not be prescribed or rational. It is
independent of the one-counter manuscript.

## 1. Statement

Let G be a fixed finite collection of grammars generating only primitive
binary words. Work in epsilon-free form with no unit rules, so every
nontrivial path step emits something. Use variables on a parse-tree path as checkpoints. Between
successive checkpoints record the lengths emitted to the left and right
of the next subtree. A path traces a monotone polygonal line in the
plane of cumulative left and right emissions. The step size is the
sum of the two increments. A path covers the terminal positions it emits,
not those of its final subtree.

For every K there are δ > 0 and arbitrarily long primitive words w for
which **no rotation** has a parse in G with the following properties.

* At most K paths cover the word except for at most K intervals of
  length ≤ δ|w| each. Emitted portions of different paths are disjoint.
* All steps on the paths have size ≤ δ|w| and each path stays within
  distance δ|w| of its endpoint segment.

In particular, no fixed number of approximately straight portions with
sublinear error per word suffices, even allowing unrelated rates, including
zero and infinite rates, and independent choices of rotation. For linear
grammars in letter form there is only one spine, which can be subdivided
at arbitrary checkpoints. This applies also to finite unions of cyclic
closures of the corresponding restricted languages.

## 2. A local transfer fact

For any two variables A,B the set of (i,j) with A ⇒* a^i B a^j is
semilinear. One can use a grammar with a single distinguished path to
the unexpanded B, coloring all a's to its left and right differently,
then take Parikh images. Fix finite linear representations for all pairs.

Suppose two such contexts, on opposite sides in time of a given short
piece of a path, have length pairs that, divided by N, converge to
positive multiples of the same nonzero vector v in the nonnegative
quadrant. Fix an active coordinate of v, meaning one with positive
entry. Along a subsequence one can transfer exactly D units in that
coordinate from either context to the other, keeping both total
coordinates unchanged. D is a fixed positive integer for the grammars.
The change on the other coordinate need not be zero.

Indeed, pass to fixed linear pieces and convergent period coefficients
after division by N. Omit zero periods. Coefficients are bounded after
scaling by nonnegativity. In each piece keep just the periods whose
limiting coefficients are positive. Their real spans both contain v.
The intersection is rational, with nonzero projection onto the active
coordinate. Choose an integral combination common to both period lists
with positive active coordinate by clearing denominators. Take D to be
a common multiple of these positive entries over the finitely many
choices of pairs, lists and coordinates. Add the scaled combination in
one context and subtract it in the other. The coefficients being changed
all tend to infinity. The two substitutions reconnect the same variables.
A finite number of disjoint transfers can be made simultaneously, by
passing to a common subsequence.

## 3. Positions carrying different prime obstructions

Take t > 7K+2 distinct primes p_i, R their product. Choose
0 < α_1 < ... < α_t < 1 algebraically independent over the rationals.
Only finitely many polynomial exclusions of degree at most two will
be used, so rational approximations avoiding those exclusions work too.
Set M_i = floor(N α_i). Use a circle of RN positions, with b's at

    jN + M_i + D [p_i divides j],     0 ≤ j < R,   1 ≤ i ≤ t,

and a's elsewhere, for all sufficiently large N. We may choose the
α_i so the circular gaps between successive phases modulo one are
pairwise distinct. Here and below positions are zero based.

Every symmetry preserves the phase labels for large N, since each
following gap belongs to a distinct length range after normalization.
A symmetry thus advances by a constant number of frames. It shifts
positions by an exact multiple of N, as is seen by summing the changes
in one phase around the frame cycle. It must preserve every divisibility
pattern, hence advances by a multiple of R frames. The word is primitive.
Moving every displaced b of **any one** phase i back by D produces a
p_i-th power, since translation by (R/p_i)N preserves all other phases.

## 4. Counting obstructions on the limiting paths

If §1 fails on this family, take N → ∞ with errors divided by RN tending
to zero. Pass to a fixed grammar, number of paths and omitted intervals,
and convergent endpoints on the circle after scaling by N. A rotation
only changes the endpoints. Each emitted side is an arc, read forwards
on the left and backwards on the right. Omitted intervals shrink to
points. Exclude every phase occurring at any of the at most 4K arc
endpoints or K omitted points. Distinct limiting sites j+α_i have
positive separation on the circle of length R.

On a limiting segment with both coordinates strictly increasing, a
simultaneous marker contact means the line in absolute unwrapped
positions passes through a pair

    (j+α_i, k+α_l)

for integers j,k, with the right position decreasing. At most **two**
distinct phase labels can occur among all such contacts on a segment.
Here is the algebraic check. If two contacts use the very same ordered
pair of labels, their differences give a fixed negative rational slope.
Any additional contact lies on the same line only if the weighted sums
of its two phase variables and of the old pair agree, by rational
independence. Thus it introduces no new label.

Otherwise, with three or more labels involved, take three contacts
whose union contains at least three labels. In the collinearity
determinant, the homogeneous quadratic part says that the differences
of the left phase variables times the opposite differences of right
phase variables are equal. When all three labels on each side are
distinct, unique factorization forces the right triple to coincide
entry by entry with the left triple (the two unordered pairs from
the first site determine their common endpoint). The linear part
then forces all differences of the integer offsets to agree on both
sides, giving positive slope. If exactly two left labels agree, the
quadratic part forces the corresponding two right labels to agree
unless all left labels agree. This repeats an ordered pair. If all left
labels agree, the left offsets are distinct and the determinant is a
linear relation on the right labels with three nonzero coefficients
summing to zero, forcing all right labels equal. The argument is
symmetric. These contradictions prove the bound. A zero-length side
is covered by the endpoint exclusions.

Thus at most 7K labels are excluded. Pick a remaining phase i. Every
displaced occurrence is in the interior of a moving side of a path,
and at its limiting time the opposite side has no marker. For a
stationary opposite side this last assertion needs care if its single
point is itself a marker of another phase. In that case the opposite
side emits o(N) positions, potentially including that marker. Exclude
also the active phase at the time of this emission, if one exists, by
passing to a subsequence for its time. This costs at most one label
per such segment in place of its two simultaneous-contact labels.
The same reasoning applies to any marker at a boundary of a moving
opposite side, since the chosen time is interior.

## 5. Transfer and contradiction

Parametrize each path by the sum of its two emissions divided by N.
The scaled steps tend uniformly to zero. On a segment of positive
limiting length the paths converge uniformly in this parametrization
to the affine trajectory, by the distance assumption and monotonicity.
The chosen displaced markers occur at distinct interior times on
each path, since no opposite contacts occur. Choose small disjoint
time neighborhoods, with no other marker on either side, using the
stationary-side convention above. Choose two closed subintervals of
positive length strictly before and after the marker in each neighborhood.
Take nearby actual checkpoints. Both resulting contexts emit only a's,
and their normalized length pairs converge to positive multiples of
the same direction. Apply §2 to transfer D units so that the marker
moves D places earlier in circular order (reverse the sign on a right
side). The compensating changes on the opposite tape move only a's.
All other markers remain fixed. Paths with disjoint emissions allow
these replacements together. Indeed their replaced contexts can only
be disjoint or nested inside the unexpanded hole, after deleting
zero-yield steps in a reduced epsilon-free grammar. Equivalently one
can require the paths to be pieces of a tree decomposition with
disjoint edges and all branches off a path inside its emissions or
below its last checkpoint.

The resulting accepted rotation is a p_i-th power by §3. This contradicts
soundness. The compactness argument yields a positive δ for all
sufficiently large N on the chosen family.

## 6. Limitation

An unrestricted parse can split into an unbounded number of pieces,
make large jumps into siblings, or change speed on the scale of the
individual marker gaps. The proof does not contradict those options.
