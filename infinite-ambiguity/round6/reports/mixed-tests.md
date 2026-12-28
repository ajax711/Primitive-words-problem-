# A fixed code and a separation for mixed Boolean tests

Written proof, pending independent review. This uses the supplied manuscript
*The Language of Primitive Words Is Not in the Boolean Closure of One-Counter Languages*
(hereafter OC), §5.1 equation (7), and the structure lemma in
[the repository proof](../../../finitely-ambiguous/PROOF.md) §3.
The general context-free question remains open.

## 1. Statement

Fix any finite list of binary one-counter languages as in OC, together with
any finite list of binary finitely ambiguous context-free languages. There are
arbitrarily long equal-length pairs, one primitive and one a proper power,
agreeing on **all** answers. In fact the two words can be required to have
identical letter counts. The power can have any prescribed sufficiently large
prime exponent p and a primitive root.

Thus even a Boolean gate chosen separately at each length, or separately for
each Parikh vector, cannot recognize Q with those inputs. The assertion still
holds if a finitely ambiguous test returns its exact parse count in a chosen
bounded-ambiguity grammar.
The quantitative inequality is given in §4.

The two classes have different roles. A one-counter machine can already
recognize nonsquares, the predicate behind the repository's original
two-section slice. A finitely ambiguous PDA may remember a whole string.
First make the one-counter answers constant on an entire coded domain.
Then use many copies and a finite difference argument on the remaining tests.

## 2. A fixed synchronized code

For the given one-counter list there are two distinct binary blocks X,Y of
equal positive length and an integer M ≥ 1 such that, writing h(a)=X,h(b)=Y,

* h preserves and reflects primitivity on every nonempty input, and
* the joint one-counter answer is a single constant on all h(w) with
  |w| ≡ 1 mod M.

By OC (7) there is an alphabet B of at least two distinct equal-length
binary blocks such that in B-units each test is a finite union of patterns.
A pattern prescribes finitely many letters in order and a semilinear set
of intervening gap lengths, including the two ends. Finite intersections
have the same form by merging the marked positions, as in OC Proposition 10.
Include the empty intersection. For each subset of tests the set of attainable
lengths of its intersection is ultimately periodic, by summing the gaps and
adding the number of marks.

Take d sufficiently large beyond all thresholds. Choose a subset of maximal
cardinality simultaneously positive at length d over B. Pick a witnessing
pattern with k marks and a linear component of its gap set containing the
witness. We can insist the component has a period vector v of positive sum
s, since all components without one contribute only bounded lengths.
The number k is bounded independently of d. Let M be a common multiple of
s and all eventual length periods. For m ≡ 1 mod M, increase the gap vector by

    d ((m−1)/s) v.

This gives a witness at dm. Each mark keeps its residue modulo d.
The chosen subset remains maximal since dm and d have the same attainable
subsets. Thus any sequence of m blocks of width d in B-units, each matching
the original k marked positions, has precisely the original answers.
This lifting uses just one period of one linear component.

Here are details ensuring binary synchronization through both coding layers.
Choose two distinct letters of B of bit length l and a bit offset where they
differ. Independently sample d slots from these two letters with equal
probabilities to form a circular binary word T. For a nonzero circular shift
r modulo dl, inspect the d chosen-offset bits versus their translates.
For each slot, the comparison has mismatch probability at least 1/2 if the
translated slot is different. If the translated slot is the same, this
need not hold at the chosen offset. For that case use the following uniform
remedy.

For a shift by less than l bits in either direction, including shifts with
all chosen offsets staying in the same slot, compare T with the shift by
a **multiple** jr of r, choosing 1 ≤ j ≤ l so that the shorter circular
distance of jr from zero is at least l. This is possible for d ≥ 4 by taking
the first multiple of the shorter distance reaching l. For all other shifts
take j=1. For the resulting shift each comparison uses two different slots.
Each slot participates in at most two comparisons, so a greedy selection
gives at least floor(d/3) independent comparisons. The probability of at
most 2l²(k+1) mismatches is exponentially small in d by the binomial tail
for fixed l,k. Union bound over dl−1 shifts. Since Hamming distance to a
j-fold shift is at most j times the original distance, some T has distance
greater than 2l(k+1) from every nontrivial shift.

Overwrite the k marks as prescribed, and use one unmarked slot for the
choice of either of the two letters. The resulting X,Y each differ from T
in at most l(k+1) bits. A circular symmetry of a concatenation of m such
blocks would move T repeated m times by Hamming distance at most
2ml(k+1), forcing the shift to be block aligned. Aligned symmetries are
exactly those of the source. This proves both properties.

## 3. Geometry for p sections

Pull each finitely ambiguous grammar back under h. Parse counts are preserved.
For example simulate a leftmost-derivation PDA by loading one input letter
only when the next terminal match needs a fresh code block, and draining
the buffer before accepting. Epsilon moves occur without prefetch. Each
successful derivation has a unique simulation. The standard triplet grammar
for empty-stack acceptance gives one tree per run by splitting at the
successive first returns from pushed symbols (keep transition identities).
Equivalently intersect the original grammar with the deterministic decoder
of code blocks, outputting the decoded letter at the last bit and epsilon
elsewhere. State annotations are unique, and private production tags
preserve tree identities. Only the nonempty part is needed.

Fix a prime p coprime to M. For an arbitrarily large integer t choose

    p(t+1) ≡ 1 mod M.

Use the regular slice of p consecutive sections a(ab⁺)^t. The pt positive
gap coordinates are in section order. A power exponent must divide the
number p of circular aa occurrences. Hence a word is a power exactly on
the subspace W of p identical rows, and its root is then primitive.
To see alignment, a shift by one p-th of the length must permute the p
section starts, advancing by exactly one in circular order.

By the cited structure lemma and deterministic regular intersection,
the count f_i of each grammar is a finite sum of indicators of sets

    c + Σ_v N v

with independent nonnegative integral periods of support size one or two
and noncrossing supports. N includes zero. Delete the forced zero gaps.
No set is assumed disjoint from W.

**Rank bound.** If the span of any such period family contains W, its
codimension is at most C = p−1. Indeed each connected component
of the support graph has rank at least its size minus one by a spanning
tree. In each deficient component a nonzero annihilating functional
vanishes nowhere on the component by propagation along edges. Its sum
on each column of the p rows is zero since W is annihilated. Thus some
column occurs there in two distinct rows. Charge the component to such
a row pair. Two different components charged to the same pair would
interleave along the two distinct columns. This is impossible for
noncrossing supports by Lemma 4.1 of the repository proof. Draw the charges as chords between the p rows on a circle. They form
a simple graph and edges on four distinct rows cannot cross, again by
noninterleaving. Any simple cycle would traverse its rows in cyclic order,
up to reversal. Indeed a chord separating other cycle vertices on opposite
sides would force the complementary path to cross it. At each row in this
cyclic traversal, the incoming column must be strictly earlier than the
outgoing column, since equality shares a vertex and reversed order makes
the two original components interleave. The column of each edge is the
same at both ends, so this gives strict increase around a cycle. Thus
the graph is a forest, proving the bound.

Choose a positive integral w in W avoiding every proper subspace of W
obtained by intersecting W with a span of a subset of any one period
family. Take D a positive multiple of M. For any fixed integral deviation u,
look at the indicator on

    n w + D u,    n → ∞ through multiples of D.

In a given family F let F₀ consist of the periods with nonzero coefficient
in the basis expansion of w in F. If w is outside the span the indicator
is eventually zero. Otherwise span F₀ contains W by genericity. Take D
also divisible by the lattice indices of **all** subfamilies in their
saturated integral spans. Then n w has integral coefficients. A negative
coefficient of w makes the indicator eventually zero. Otherwise, for
fixed u the limit exists, determined by whether D u − c belongs to the
integer lattice of F and whether its coefficients outside F₀ are
nonnegative. This condition is invariant under adding to u any integer
vector in span F₀, by the index choice. Thus each limiting indicator is
translation invariant in a rational space of codimension at most C.
This argument needs no uniform threshold over unbounded u.

## 4. The finite difference obstruction

Restrict deviations u to the integral points of U, the space of arrays
with every column sum zero. Its dimension is (p−1)t and U meets W only
at zero. All these points at fixed n give the same total length and
letter counts, even after coding, and the length before coding is 1 mod M.
For each fixed u the gaps become positive. The limiting count vector
F(u) lies in the product of the integer intervals [0,k_i] for grammar
ambiguity bounds k_i.

If (p−1)t > C Σ_i k_i, some nonzero u has **F(u)=F(0)**.
Indeed otherwise apply the product of univariate Lagrange polynomials
on the grids 0,...,k_i selecting the values F_i(0). Its evaluation
is the point mass at zero on the lattice of U. Expand the polynomial
using the finite sums of limiting indicators. Every term is invariant
in a rational subspace of U of dimension at least

    (p−1)t − C Σ_i k_i > 0

by intersecting its at most Σ_i k_i spaces. Pick a nonzero integral
translation in that subspace for each term, oriented to have positive
value under a single generic linear functional. Apply the product of
the corresponding translation-minus-identity operators. They commute
and kill the sum. On the point mass at zero, evaluated at zero, only
the empty subset contributes, a contradiction.

Now take n large enough for just 0 and this u. The two count vectors
agree exactly and the one-counter answers agree by §2. This proves §1.
For a fixed slice where separation succeeds, the argument instead
requires Σ_i k_i ≥ t. No uniform bound survives increasing t.

## 5. Scope

This proof treats a finite family of predicates fixed before the input.
It does not bound the number of overlapping witnesses of an arbitrary
CFG. In particular an unbounded sum of local indicators cannot be turned
into a zero test by a polynomial of fixed degree. Section 4 identifies
where unbounded ambiguity still matters.
