# A forbidden sequence of isolated interruptions for flexible context loops

Written proof, awaiting independent review. This is a terminal-word argument
for arbitrary trimmed CFGs inside Q. It strengthens the fixed-schedule
obstruction in a different direction. In the relations below **all**
padding lengths can be chosen after the entire sequence of interruptions
is known. The conclusion requires a common open interval of slopes.
Section 5 gives an application to linear grammars.

## 1. Statement

Use reading order on both tapes. A path from A to B spelling (l,r)
means A ⇒* l B reverse(r). Fix a nonempty palindrome u and an integer
h ≥ 1 and write z = u^h. Call a nonempty set V of variables flexible
on an open interval I ⊂ (0,∞) if, for every closed subinterval J inside I,
each A in V has loops

    (z^i, z^j) for all sufficiently large i,j with j/i in J.

In particular it suffices that each variable has two loops of powers of u
whose slopes strictly bracket I, after choosing h to be a common multiple
of the absolute nonzero determinants of the two exponent vectors per
variable. Solve the two-by-two systems in the cone to see this.
Axis vectors are allowed, with the vertical ray having infinite slope.

For any nonempty binary string D define two relations on V. An L(D)
edge is **any** path spelling

    (z^i D z^j, z^k),    i,j,k ≥ 0,

and R(D) exchanges the two tapes. Interior variables are unrestricted.
Also allow a blank event with edge spelling (z^i,z^j) for i,j ≥ 0.

**Theorem.** If the grammar generates only primitive words, some nonempty
finite sequence of these events has empty relational product. Its length
can be taken at most 2^(|V|²). Neither a schedule of lengths nor a bound
on skew is imposed on the event witnesses.

## 2. Finite control and padding

Suppose no such zero exists. In the finite semigroup of products choose a
minimal ideal idempotent e. The local monoid eSe is a group and e contains
a diagonal entry (A,A), by the argument of [context-zero](context-zero.md)
§2. Write E for a nonempty event word with product e.

Padding observation. Fix finitely many event types. For a present edge of
each relation choose one finite witness. In coordinates counting only z
copies, the D string takes **zero** units, even if it happens itself to be
a power of z. Along a prescribed sequence of edges one may put the events
at scaled lattice points on a monotone plane path whenever successive
displacements, including from the start and to the finish, grow linearly
with scale and have slopes in a compact subinterval of I. Indeed subtract
the bounded final padding of the previous witness and the bounded initial
padding of the next. The residual displacement is still in a slightly
larger closed subinterval inside I, with both entries large. Insert a
loop at the common variable for exactly that displacement. Split the
undisturbed tape of each witness at its start, for example. For a blank
event make both splits at the start. This construction works for **every**
state sequence realizing the product, since the finite padding bounds
are uniform. We specify the event points on both tapes even for a
one-sided event. Only the coordinate on its disturbed tape affects
the spelling.

## 3. Building the accepted word

Choose positive integers a,b with b/a inside I. Fix a large integral
scale N. On a segment of displacement (aN,bN), place E at equally
spaced interior points, rounding down to integers. By §2 this spells
a context (X,Y) from A to A, with aN and bN units of z respectively.
The same pair realizes every edge of e. All interruptions are separated
from the ends and from one another on their respective tapes by
distances of order N. Empty lists on either side are permitted.

Fix S ⇒* P A T and A ⇒* C. Use four copies of the context to obtain

    w = P X X X X C reverse(Y Y Y Y) T.

Consider the A cut after the second copy. In each reading direction
one full circular turn of w contains H = 4(a+b)N units of z. Its other
material is a fixed list of events, treating TP as one event across
the seam, C as one event and each interruption in X,Y as one. Reverse
the relevant strings when read backwards. Omit empty events. Because
z is palindromic, the reversed stretches are still copies of z.
Separations on either tape, including from the cut and across successive
turns, are of order N. The cut is in a gap on each tape.

## 4. Fitting whole turns

Take a full turns from the left cut and b full turns from the right cut
in the two reading directions. The displacement is (aH,bH).
The initial and final segments of displacement (aN,bN) on these tapes
are exactly (X,Y) because the cut has a copy on either side and both
tapes return to their starting phase. Reserve these segments as E.
The remaining rectangle runs from (aN,bN) to (aH−aN,bH−bN).
Its diagonal has slope b/a. All remaining interruptions are a positive
scaled distance from its ends in their own coordinates.

Here is a precise way of choosing their order. Divide coordinates by N
and pass to the limits of the prescribed positions (rounding errors are
bounded). Draw a strictly increasing curve y=f(x) between the limiting
corners. Start with the diagonal and add a small multiple of
(x−x_start)(x_end−x). Keep all derivatives strictly inside I.
Each pair of a left interruption coordinate and a right interruption
coordinate forbids only one choice of the multiplier, since both are
interior. Avoid these finitely many values. Mark the intersections with
the vertical and horizontal lines of the events. All are distinct, and
all successive chord slopes are inside I by the mean value theorem.
Rescale by N and round, using the exact required integer coordinate
on the disturbed side. All changes are bounded. This proves the
hypotheses of the padding observation, including for the first and
last gaps. With no remaining events simply use a blank event in the
middle.

Let t = e s e be the product with the resulting intermediate event
word of value s. Section 2 realizes every edge of t by the prescribed
whole turns. Since t belongs to the group, t^k=e for some k ≥ 1.
Thus k repetitions of those same turns can be inserted from A to A
at the cut. In terminal order this yields w^(1+k(a+b)), an accepted
proper power, a contradiction. A shortest zero word has distinct
nonempty prefix products, proving the length bound.

## 5. Consequence for asynchronous linear grammars

Use a trimmed linear grammar in single-letter form, so a spine move
consumes one letter on exactly one tape, with bounded terminal rules.
Assume its language is contained in Q and is dense in the following
sense. Every pair of prescribed prefix and suffix strings occurs on a
word with arbitrarily long intervening material. This is weaker than
generating Q, which is already impossible for linear grammars by the
classical split-gap argument. Choose u palindromic containing both a forbidden
one-sided factor on the left and one on the right, from context-zero §2
applied to the respective unit schedules. No path reads a full u on
one tape while the other is stationary.

Form the finite graph of spine moves on two u-periodic tapes, tracking
both phases modulo |u|. Each directed cycle advances on both tapes.
In each cyclic strongly connected component consider the interval between
the infimum and supremum of its cycle slopes in **letter counts**.

**Necessary condition.** These intervals have no common interior point.
In particular there is a rigid component or two components with disjoint
interiors. A grammar with no cyclic component cannot have this density property either.

Proof. Otherwise each vertex in a cyclic component has return walks
on both sides of a common smaller open interval, by going to cycles,
repeating them and returning. The phase issue requires a refinement
of the preceding theorem, given below. It is important since the two
heads need not visit zero phase simultaneously.

Lift the phases to residues modulo |z| with h chosen by the determinants
in §1, computed from the return walks in u-units. For every cyclic vertex
and every lift take the state (A,p,q) where p,q are the unread suffixes
to the next z-boundaries, empty at phase zero. A nominal spelling (X,Y)
from this state to (B,p′,q′) means a real path (l,r) with

    p X = l p′,     q Y = r q′.

Nominal paths compose. Each state has the required nominal loops because
a return spelling the rotated periods from the actual phases advances
by the prescribed multiples of |z|, recovering the pending suffixes.
The proof of §§1–4 works for these states. Specifically, use four **real**
contexts (l,r) to form w. The nominal cut is ahead of the actual one by
the pending lengths on the two tapes. From p X = l p one has p X^4 = l^4 p,
and likewise on the right. Thus the nominal cut has a full nominal copy
immediately before and after it. In describing the circular word the
bounded fragments at the ends of the four copies are absorbed into the
seam and center events. More explicitly, on the left l^4 is p followed
by X^4 with its final p removed. Remove the entire last z unit of X^4
when p is nonempty and put its remaining prefix into the center event.
Do the same on the right. This changes H by at most two units, and the
seam event includes the two leading pending strings in terminal order.
All separations used in §4 remain of order N. A nominal loop of whole
turns consumes actual whole turns from the actual phases by the buffer
equations, as the final pending strings are the same. This proves the
zero assertion with arbitrary phases.

On the other hand **every** finite list of nonblank events is possible
in this lifted graph. Place the prescribed strings on the two input
tapes in the prescribed order, separated by sufficiently many copies
of z. To justify the order independently of the spine, put event i at
background distance N^i copies from the beginning of its own tape,
i starting at 1. Put N^(s+1) total background copies on each tape for
a list of s events. Include no interruptions other than those listed.
Use the tapes as prefix and reversed suffix of an accepted word, which
is possible by the density assumption. Take N sufficiently large before
choosing the middle.

Until a head exits its prescribed tape, every interval in which the other
head is stationary has length bounded by a constant depending on u and
the finite list, independent of N. Indeed it cannot cross a full
uninterrupted u tile. Thus the two distances advanced are comparable
up to a fixed factor and additive constant, by summing the runs on each
side. The spine cannot terminate with both prescribed tapes unfinished
because the middle exceeds the maximum terminal rule length. Consequently
all events are traversed before the first exit, in the requested order,
with arbitrarily long clean intervals between them and before and after.
During each clean interval take a repeated vertex of the finite periodic
graph away from the ends, and use its lift given by the actual background
positions. Advance the nominal cuts to the next z-boundaries. The nominal
chunks across each interruption are exactly of the requested form and
the actual path certifies the buffer equations. Thus every such product
is nonempty. Blank events can be inserted as identities. This contradicts
the zero assertion, proving the necessary condition.

## 6. Scope

This obstruction permits paths to choose unrelated amounts of padding
at every interruption. A rigid clock or different speed ranges in
different components defeat the common-slope hypothesis. For nonlinear
grammars a single spine can skip an entire prescribed zone in one
sibling subtree. The superincreasing construction does not exclude that.
