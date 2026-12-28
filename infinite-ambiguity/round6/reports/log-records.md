# Logarithmically many different period sets on a single short word

Written proof, awaiting independent review. Builds on the audited
[Round 7 log bound](../../../round7/reports/ambiguity-log.md).
The improvement concerns **what is counted**. It does not improve the
numerical order of that ambiguity bound. The proof also covers grammars
with exponential ambiguity, without using that ambiguity as a shortcut.

## 1. Statement

Let a fixed binary CNF grammar generate Q. For every sufficiently large
L some word of length at most L has at least c log L distinct sets P
among its parses, for a constant c > 0. Use the actual edge-type record
in [joint obstruction](joint-obstruction.md) §4, on the two-section
slice of Round 7. P forgets multiplicities, residual walks, chain
locations except for gap indices, variable names and the underlying
tree. Even different tree shapes with the same P count only once.
Merely multiplying the number of parses within one such record does
nothing for the bound.

More abstractly, on 2M positive coordinates suppose the complement
of the diagonal is covered exactly there by unions

    U_P = ⋃_{b in B_P} (b + N P),

one per period set P. All columns are nonzero, integral, nonnegative,
of support size ≤ 2 and bounded 1-norm K, with noncrossing supports
within each P. Bases are nonnegative integral of 1-norm ≤ c₀ M.
Then a positive off-diagonal point of norm exp(O(M)) lies in at
least M/2 distinct U_P. Constants depend only on K,c₀. Coordinates
outside the positive orthant need not satisfy the diagonal test.

For the grammatical instance take words with two successive sections
a(ab⁺)^M. The only possible proper power is a square with the two
M-tuples identical. The initial and middle zero gaps must stay zero.
Keep the a leaves and use exactly the protected walks and used edge
types of joint-obstruction §4 with a,b exchanged. Delete periods
touching forced zeros, keeping just residual bases zero there. This
gives the displayed representation since the number of chains is O(M),
each residual walk has bounded length, and substitutions keep the
used edge types unchanged. Every tree has one P. Conversely every
positive point so represented is realized by a tree with that P.
The abstract claim now implies the length assertion by choosing
M proportional to log L, with sufficiently small constant.

## 2. A disjoint refinement of each U_P

The issue is that sums of indicators of arbitrary linear pieces can
overcount a single P. We give an exponential threshold for selecting
one representation **across all bases of the same P**.

Write d=2M, m=|P|=O(M) by outerplanarity and the bound on column
entries. Fix orders on bases and columns. For each represented point
take the lexicographically least pair (base index, coefficient vector).
All coefficients are nonnegative integers. There is a uniform integer
H=exp(O(M)) such that being the chosen pair depends only on the base
and the coefficients truncated at H.

Indeed, another representation (b′,y) improving (b,x) satisfies

    P(y−x) + (b′−b) = 0.

Write y−x with fixed signs and nonnegative absolute values. Adjoin
the column b′−b with coefficient 1. In the nonnegative kernel of the
resulting signed matrix every integral point is a sum of indecomposable
integral points by induction on the sum of its entries. Each such
indecomposable has all coordinates ≤ H. To see the bound, each extreme
ray is supported on a minimally dependent set (a higher kernel dimension
there would permit a small perturbation in both directions). Its primitive
integer generator is bounded by the maximum absolute minor, including
the empty minor. Hadamard gives at most

    max(1,2c₀ M) max(1,K)^d

since at most one column is exceptional. A point is a nonnegative real
combination of at most m+1 such generators, by intersecting with the
unit-sum simplex and using Carathéodory. If a coefficient is at least
one, the generator can be subtracted and an indecomposable must equal
that generator. Otherwise multiply the minor bound by m+1. Choose H
uniformly at least this large, also bounding the ordinary signed
matrices without a base column.

If b′ precedes b, take the unique summand containing the exceptional
coordinate. Its signed change alone improves the base and is feasible
because all changes are sign-compatible. If b′=b, omit the exceptional
column and take a summand changing the first differing coefficient,
necessarily downwards. Conversely any such bounded improvement witnesses
nonminimality. Its feasibility depends only on the truncated entries.
This proves the assertion.

For a chosen pair the columns with coefficient ≥ H are independent.
A dependence would give a nonzero signed integral circuit bounded by
the same minors, oriented to decrease its first nonzero coordinate.
Subtracting the needed entries is feasible and improves the pair.
Thus for each winning truncated pattern we have one independent
linear piece, with the smaller coefficients fixed and every large
coefficient ranging independently from H upwards. These pieces are
disjoint for a fixed P by uniqueness. Their new bases after shifting
the lower limits have norm exp(O(M)). The number of bases plays no
role in the next step.

## 3. Rank argument

For clarity here is how the estimates of Round 7 §§4–6 apply with
these larger bases. Let F be the sum of the **indicators of U_P**.
By §2 this is also the sum over independent pieces. Let T=exp(O(M))
bound the new base norms. There are at most N=exp(O(M)) independent
column sets S by triangulating the noncrossing supports and counting
the bounded choices on each edge. Every square minor is bounded by
J=max(2,K)^d. Use a box side B=2NMJ, increasing N to an integral
upper bound if necessary.

Set W={(x,x)}. For each S whose span misses part of W choose a minor
of [S | z] vanishing on span S but not identically on W. For each
other S choose a nonsingular row minor of S and use the Cramer
numerators for its coordinates, orienting the denominator positively.
All forms have coefficients at most J in absolute value. Choose
D=(ω,ω) with positive integer entries exp(O(M)) so that all forms
nonzero on W have absolute value at D greater than J(T+dB).
This follows by the union bound of Round 7 Lemma 8, since there are
at most (d+1)N forms and each excludes at most 2J(T+dB)+1 values
of one coordinate after fixing the others.

On points z=D+(x,y) with x,y in {0,...,B−1}^M, a piece meeting the
box has W in span S. For S′ the columns whose coordinate forms are
nonzero on W, W lies in span S′, so |S′| ≥ d−1 by the forest argument
of mixed-tests §3 with two rows. Piece membership on this box is
constant modulo Z S′. Indeed adding such a lattice difference preserves
the translated lattice condition and the other coordinates, and the
S′ numerators have fixed signs throughout the box even after subtracting
the base.

Group the summands of F by S′. In each group the number of distinct
matrix columns is at most MBJ. In full rank this follows from the
determinant. In rank d−1 write the signed maximal-minor vector as
τν with ν primitive and τ the saturation index by Smith normal form.
There are at most MB ||ν||∞ values of ν·(0,y), each allowing at most
τ classes, and τ||ν||∞ ≤ J. Hence rank F ≤ NMBJ = B²/2.

If p is the largest value of F on the box, the entrywise product of
the p matrices with entries 1−F(x,y)/j, j=1,...,p, is the identity
of size B^M by the diagonal condition. Each factor has rank at most
B². Submultiplicativity for entrywise products gives p ≥ M/2.
Disjointness in §2 is exactly what makes this a bound for distinct
period sets rather than for refined pieces. All word lengths used
are exp(O(M)), as required.

## 4. Limitation

No incompatibility among those distinct period sets is proved. A
grammar may supply many such sets for the same word. The proof also
does not identify their underlying trees as distinct unlabeled shapes.
