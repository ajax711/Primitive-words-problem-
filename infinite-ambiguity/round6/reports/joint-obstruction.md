# A simultaneous obstruction on one word

Written proof, awaiting independent review. This combines [mixed tests](mixed-tests.md),
[stack cost](stack-cost.md) and [affine spines](affine-spines.md).
The distinction between existence of a difficult input for each method
and a **single** input difficult for all of them is essential here.

## 1. Statement

Fix finite lists of the following binary tests.

1. One-counter languages as in the supplied one-counter manuscript.
2. Exact parse counts in specified bounded-ambiguity grammars.
3. CFLs, optionally closed under rotation, with the following property.
   For some fixed K every sufficiently long member has a witnessing
   parse (after a permitted rotation) covered by K paths as in §1 of
   affine-spines, with all errors o(length), uniformly as length grows.
   For instance this includes a bounded number of fixed-rate linear
   sections with finitely many joints. There is no ambiguity bound.

There exist arbitrarily long equal-Parikh pairs, one primitive and one
power, indistinguishable by **all** the tests. In particular no Boolean
combination of these tests even with Parikh-vector advice recognizes Q.

Additionally fix any finite collection of sound CFGs and sound PDAs,
meaning their languages are contained in Q. Fix a positive integer k,
a path budget K₀ and any finite predictor and buffer choices as in
stack-cost §4. The primitive member can simultaneously be required to have

* no parse of any rotation by a listed sound CFG with K₀ paths and
  errors ≤ δ times length for some fixed δ > 0,
* at least ε times length prediction errors on every accepting run
  of each listed PDA, with ε > 0,
* if one designated CFG generates Q, at least k different sets of
  available period vectors among its parses, in the marker description
  of §4 below after decoding. In particular there are at least k parses.

The constants and encoding may depend on the fixed data. The statements
do not assert the existence of a grammar for Q.

## 2. Reconciling the two block constructions

First apply stack-cost to the sound machines, including their buffered
predictor simulations, and regroup as in its §1. Select two distinct
regrouped blocks to encode bits by a uniform injection g. The cost
bound holds on all sufficiently long g-images. Pull the one-counter
tests back through g by finite control. Apply mixed-tests §2, with
one small adjustment to synchronize the final binary code. When the
intermediate alphabet B of that proof has been found, use the actual
binary expansions g(B) for the Hamming-distance construction. They are
still distinct and of one length. Thus the resulting uniform code h
has image in g-images, preserves and reflects primitivity, and freezes
the original one-counter answers on inputs of source length 1 mod M.
Write X=h(a), Y=h(b). Empty machine lists cause no difficulty.

Use the original grammars for path geometry. In the local transfer
argument of affine-spines §2 the pure stretches now consist of X's,
read in the appropriate orientation. At a checkpoint the phase in X
need not be zero. For each endpoint pair restrict both context outputs
to the respective regular languages of periodic substrings with fixed
starting and ending phases. The length pairs are still semilinear,
by the same distinguished-path grammar intersected with these regular
restrictions (insert a separator at the hole). Include all phase choices
and both orientations. Multiply the transfer constant by |X| so that
the active displacement is a whole number of code units. The other
displacement also preserves phase by the regular restriction. We
may take the transfer constant in source units to be any sufficiently
divisible fixed integer D.

## 3. The family of perturbations

Let q exceed 7 times the sum of all the path budgets, counting K₀
once per sound CFG. Choose q distinct primes p_i coprime to M and
let R be their product. Use t phases split into q groups of equal size
s, with s to be chosen large **after** R. A phase l of group i has
one marker b in each of R frames at positions

    jN + floor(N α_l) + D u(l, j mod p_i),   0 ≤ j < R.

Here u is any fixed integer array, with each row summing to zero.
Use the phases of affine-spines §3, and N tending to infinity with
RN ≡ 1 mod M. Only finitely many open conditions on the phases are
needed in that proof for fixed R,t. We can choose rational phases
satisfying them, also obeying the genericity conditions of §4, and
take N in a fixed residue class modulo their common denominator
and M. Equivalently first choose the phases and then pass to a
subprogression. Apply h to the resulting word of length RN.

The following statements concern fixed deviations and all sufficiently
large N (the threshold may depend on the deviations).

* The source and image are primitive iff **every group is nonzero**.
  Indeed a shift symmetry preserves the phase labels, and must be
  a whole number of frames by summing displacements as in affine-spines.
  Each nonzero group forces its prime to divide that number since some
  row is nonconstant. A zero group permits the shift by R/p_i frames.
  Letter counts depend only on N.
* No sound parse of a rotation on a fixed primitive array can satisfy
  the K₀ path requirement with errors tending to zero in proportion to
  length. Otherwise the proof of affine-spines §§4–5 leaves a group
  with no excluded phase. Transfer each marker of that group to its
  unperturbed location, using the fixed signed multiples of D.
  The result is a power. A marker is now an entire Y-block, of bounded
  length. A step crossing it still has vanishing relative length.
  A stationary opposite side can meet one marker block over a time
  interval, as addressed below.

**Stationary-side detail.** If the opposite tape advances o(N) and stays
inside a single marker block for a macroscopic time, there are only
boundedly many actual bit emissions from that block. Exclude active
labels simultaneous with any such emissions, or use the following
sharper argument to retain the stated 7K count. On a stationary side
all other emissions are periodic. If the opposite block is emitted in
several steps, its bits can occur at up to |Y| limiting times. A transfer
only needs two positive-length subintervals on which the emitted
opposite bits are periodic and the **net** shift on this side is zero.
In §2 the limiting vector is horizontal or vertical, so choose the
common integral combination on this axis (include these choices in D).
Take the subintervals avoiding the finitely many bit emission times,
possibly reaching past one such time. All material between them is
retained, including any interrupted marker on the stationary tape.
The pure portions may start at arbitrary phases, or be empty on this
tape. Thus no extra label need be excluded. The same argument applies
if some bits of a marker on the moving tape are emitted in different
steps, since their normalized times then coincide.

For the third class of tests, pass to a subsequence on which the truth
values stabilize for **every** fixed integer array, by diagonalization
over a countable set. Pick one array maximizing the number of limiting
positive answers. Along a further subsequence take limiting path
descriptions for those positive answers. By the same transfers, all
these positives persist under **any fixed changes** to all groups
outside the excluded labels, and to individual unpinned rows. The resulting parse need only be a
parse of the grammar, since the hypothesis on approximability is a
property of the language's witnesses, not a filter on accepting trees.
Maximality freezes the negative answers too. There is at least one
entirely free group. Set every group other than one free group i to
a nonzero value, respecting the pinned values if possible.

There is a subtlety in the last step. Pins in a group may initially
all be zero. Choose s larger than the total number of excluded labels.
Each such group has an unpinned row on which a nonconstant zero-sum
vector can be placed. Transfers apply to individual unpinned rows,
whether or not the group also contains pinned rows. Thus the step is
always possible. Let U denote the remaining free group, of lattice
dimension s(p_i−1). Its zero now gives a power and every nonzero point
gives a primitive word.

## 4. A period-set count without a bound on ambiguity

Pull back grammars by h, preserving counts as in mixed-tests §3.
For the designated arbitrary grammar work in binary normal form on
nonempty words, choosing the standard conversion with an injection
of resulting trees into original trees. Keep the marker leaves b and
their ancestors, suppressing one-child chains. Each such chain has
two flank lengths of a's. They form a fixed semilinear set for its
pair of endpoints, by the distinguished-path construction. Choose
a disjoint decomposition into simple linear sets, or use the following
explicit convention without any disjoint-decomposition theorem.

For each unary sibling edge split its attainable lengths into disjoint
singletons and progressions, by ultimate periodicity. Record the used
edge types of each chain. Protect one visit to every visited vertex
and one occurrence of every used edge type, including its endpoints.
Between protected sites erase simple cycles until paths are simple.
Keep the bounded residual walk with base edge lengths. Its allowed
periods are all simple cycle base totals using the recorded edges,
and progression increments on used edges, exactly as in
[parse inequality](parse-inequality.md) §2. Every such cycle can be
inserted at a retained vertex. All periods can be used independently
and the used edge types remain the same. Take the union P of the
period columns in the global gap coordinates, forgetting repetitions.
Every tree determines just one P by this convention.

For fixed Rt markers and fixed P the attainable vectors therefore form
a **finite union of translates of the same monoid** N P. The columns
have noncrossing supports of size at most two. Include the two end
gaps separately. The leading gap vector w (lengths divided by N) has
R identical circular rows with the seam gap split at the two ends.
Its generic span W has one free coordinate per phase gap, plus the
extra freedom of splitting the seam. More precisely the normalized
gaps run over an open subset of the affine slice of W with row sum
one. Its linear span is W. Avoid intersections with all period-subset
spans not containing W, a finite extra genericity condition on α.
Changing the denominator of α does not change these period lists.

For **any** period subset whose span contains W the codimension is
at most R−1. Use the forest proof of mixed-tests §3. The two end
coordinates have equal annihilator coefficients because the split
can vary. For a deficient component meeting either end, both ends
therefore belong to it. Its coefficients on the other copies of
the seam gap together with **one** end coefficient sum to zero.
Use that end as the column representative, dropping the other for
the chord argument. All other columns are unchanged. The interleaving
obstruction remains valid on the retained ordered vertices.

For fixed deviations, on a sufficiently divisible subprogression
of N the indicator for P has a limit invariant under translations
in a rational subspace of codimension at most R−1. Here are details
which avoid any independence assumption on P. If w is outside cone(P)
the limit is zero. Otherwise let F be the columns on the minimal face
containing w. Its span contains W by genericity. Some positive integer
multiple Lw is a combination of **all** F columns with strictly
positive integral coefficients, by rational relative interior.
Choose the step of N divisible by L and by the phase denominators,
simultaneously for all records. Increasing N by that step adds this
monoid element. Hence membership is eventually constant. If a
translation in the free array changes the gap vector by an element
of the lattice ZF, it preserves limiting membership in both directions,
since subsequent steps supply arbitrarily many copies of each column.
Choose D divisible by the saturation indices of every period subset
before fixing deviations. Thus all integral translations whose induced
gap changes lie in span F suffice. Their rational space has codimension
at most R−1, also after restriction to U. The same reasoning applies
to the independent pieces for the bounded counts, or use mixed-tests
§3 directly with the fixed affine offsets. For the latter application
prepend a single fresh occurrence of the marker b (the same letter as
the other markers) to match the initial-marker convention of the
structure lemma. It contributes no extra gap or ambiguity. The step and D can be
fixed before the diagonal subsequence of §3.

## 5. Forcing many records on an indistinguishable primitive

Let C be the sum of the ambiguity bounds of the count tests. On U
let A be the sum of the limiting indicators for the different P of
the designated grammar. If absent, use no A factor below. If present,
A(0)=0 by soundness. Choose s so large that

    s > (R−1)(C+k+1)

as well as the earlier pin bound. All these choices precede the
selection of the free group.

Suppose every nonzero point matching the count vector at zero has
A < k. Multiply the Lagrange selector of mixed-tests §4 for that vector
by the polynomial Π_{j=1}^{k−1}(1−A/j). This is the point mass at zero.
Without a designated grammar the contradiction assumption is simply
that no nonzero point matches. Expanding, every summand is invariant
in positive rational dimension by the codimension bound. The commuting
finite differences of mixed-tests §4 give a contradiction. Thus one
fixed nonzero point matches and, when requested, has at least k
distinct records.

Take N sufficiently large along the final subsequence for just this
point and zero. All answers and the records have stabilized. The
absence of vanishing-error sound parses gives a positive uniform δ
along a tail by contradiction and subsequence extraction. The PDA
cost holds on the entire coded domain. This proves §1.

## 6. Scope

This is a simultaneous necessity theorem. An unrestricted grammar
can have arbitrarily many period sets, complicated paths and many
stack errors on the very same word. Neither the finite difference
argument nor the path transfer precludes that case.
