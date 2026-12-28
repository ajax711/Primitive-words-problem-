# A reflected column test and the equal-length 30-section obstruction

Written proof with a finite solver check, awaiting independent review.
This addresses the corrected three-prime question of
[Round 8 sd3-D](../../../round8/reports/sd3-D.md). No claim that Q is CF.

## 1. A uniform positive construction

Let D = a(ab⁺)⁺ as in Round 8. In a circular concatenation of m such
sections the section starts are exactly the starts of aa. Use zero-based
letter positions modulo the total length n, and let B_j be the starts
in cyclic order. For an arbitrary axis c modulo n, put

    v_j = w[c − B_j].

If w is a p-th power for a prime p, then p divides m and translation by
n/p advances B_j to B_{j+m/p}. Consequently v is a p-th power. This uses
**no equality of section lengths**.

For every fixed regular language T of primitive binary words there is
a CFL contained in Q that accepts exactly the words of D⁺ admitting
an axis with v in T. One may also allow cyclic rotations of v.
Indeed read the circular reflection in order from one end of the axis
to the other. The ordinary two-ended linear grammar can check any
regular condition on this stream of pairs, with a choice of zero, one
or two fixed letters according to parity and axis. Concretely a
transition on (x,y) emits x on the left and y on the right, with
optional fixed letters at the outside and center. Then take cyclic
closure and intersect with D⁺. These operations preserve context-freeness.
A cut of the circle at the axis gives exactly this representation of
each reflection, including an axis between letters.

To implement the condition, tag the section starts before folding and
check the tags by a regular circular adjacency test (and erase them
afterwards). At each tagged position send the opposite bit to the
automaton for T. The two sides of the fold give the sampled list on
one arc in forward order and on the other in reverse order. Store the
two finite state transformations, appending one and prepending the
other. A fixed letter contributes itself once if tagged. To require the
original starting section for T, use a unique extra origin tag, split
the transformations there, and rotate the output to the tag before
erasing. The tag is required to be first after cyclic closure. This
also explains why no second stack is involved.

For equal-length sections of length L, choosing c=t gives

    v_j = z_{−j mod m}[t].

Thus one **fixed** CFL covers all m and all L with a column having a
unique exceptional bit, using the regular test of exactly one a or
exactly one b. This includes the single-defect example at m=30 even
in an interior column, where the direct fan construction fails.
For fixed m take T to be the finite set of primitive length-m words.
This covers every equal-length tuple with a primitive column, and
remains sound on arbitrary lengths. It does not check equal lengths.

## 2. A CFL sandwich at m=30

There is a CFL C with

    {w in Q ∩ D^30 with equal section lengths} ⊆ C ⊆ Q ∩ D^30.

In fact the first inclusion also works for arbitrary binary section
contents with explicit synchronizing separators, with the evident
change of tagging. We prove the D version. Use the fixed-m test above
and two more finite families of CF tests. Write z_i for a section.
The three directions have spacings 15,10,6. A pair in a direction
means distinct indices differing by a multiple of that spacing.
Showing one unequal pair in each direction excludes all proper powers.

* Take three pairwise noncrossing pairs, one per direction, with six
  distinct endpoints. Require a real start-aligned letter mismatch
  in each pair.
* Take two pairs (u,p),(u,q) in different directions, with q strictly
  before p in clockwise order from u. Require a real start-aligned
  mismatch against p and an end-aligned one against q, at positions
  t ≤ s of z_u respectively. Require a third pair (i,j) in the
  remaining direction, disjoint from u,p,q and crossing neither pair,
  with a real start-aligned mismatch.

These are CF tests on arbitrary lengths. Use one unary stack comparison
per pair of prefixes or suffixes, remembering the two distinct tagged
letters by finite control. Rotate the sections if needed. In the shared
case the compared pieces occur in the order prefix(u), suffix(u),
suffix(q), prefix(p) around the circle. Their matches are nested, and
the two pieces of u are disjoint, with a common marked bit allowed
when t=s. The third pair lies entirely in one of the three complementary
arcs of sections. Thus all stack comparisons are properly nested or
disjoint. In both tests the guessed tags and section indices can be
checked by a finite automaton. No equality of whole sections is needed
for soundness.

## 3. Finite coverage proof

Assume a missed primitive word with equal section lengths. Rotate to an
unequal pair at 0,15, possible by primitivity. Code the equality classes
of the 30 words by integers v_i with v_0=0 and v_15=1. Here these
variables name sections, not the reflected bits of §1. Impose at least
one unequal pair in each direction.

No column is primitive. Assign each column to one spacing d among
15,10,6 under which it is invariant. For each d collect the entries
of the assigned columns at index j into a vector. Encode its equality
class by an integer y_{d,j mod d}. Empty groups are allowed. Then

    v_i = v_j  iff  y_{d,i mod d} = y_{d,j mod d} for every d.

Let r_ij be the length of the longest common prefix of sections i,j.
It is symmetric. Whenever all three pairs in a shared pattern are
unequal we must have r_up > r_uq. Otherwise take t=r_up and s=r_uq.
The equal lengths make the latter mismatch end-aligned too. For
disjoint patterns at least one pair must be equal. Finally for distinct
i,j,k divisible by five impose

    r_ij < r_ik implies r_jk = r_ij,
    v_i = v_j implies r_ik = r_jk.

Both are immediate prefix identities. All these conditions are
necessary. They are inconsistent by the finite check in
[scripts/check_reflected_columns.py](../scripts/check_reflected_columns.py).
The script enumerates all chords from the three spacings, generating
1,620 disjoint and 1,680 shared clauses. Z3 5.5.0 returned unsat.
The script requires the Python package z3-solver. Run from Round 6
with `python3 scripts/check_reflected_columns.py`. This is a
solver-assisted argument, without a separately verified proof trace.

## 4. Gap

With unequal lengths, the sampled words need not be literal columns.
The vector-class equivalence and use of a prefix mismatch as an end
mismatch in §3 rely on equal lengths. Section 1 applies without that
hypothesis, but does not establish coverage. This report does not
resolve the full marked slice or unrestricted Q.

## 5. Unequal sections and a single changed section

There is a useful extension independent of the solver. Fix any frame
size s ≥ 1 and take r ≥ 2 copies of a frame of s sections. The section
lengths **within a frame are arbitrary**. Replace one section in just
one copy by any different section of the same length. One fixed CFL
inside Q covers all these words simultaneously over all r, all frames
and all allowed replacements, for the chosen s.

We use the elementary fact that changing exactly one symbol of a proper
power makes a primitive word, over any alphabet. Otherwise the two words
have prime exponents p,q. If p=q, the Hamming distance is a multiple
of p. If distinct, the two shifts by n/p and n/q are independent.
At the changed site the other three corners obtained by these shifts
are unchanged. Following the p equality in the old word, then the
q equality in the new word, then the p equality in the old, then the
q equality in the new shows that the changed site agrees as well.

Let B be the common circle of section starts. The set of changed bits
is nonempty and lies in one section of length L. Choose an axis c
so that a point of c−B coincides with the first changed bit and its
next point clockwise is at least L steps later. This is possible
because c−B has the original multiset of gap lengths, including L.
Consequently the sample sees **exactly one** changed bit. Before
replacement the sample repeats a length-s list r times, since the
frame translation preserves both the letters and the starts. The new
sample is primitive by the elementary fact. Moreover the language
of lists differing in exactly one bit from some s-block repeated at
least twice is regular for fixed s (finite union over the blocks,
tracking phase and mismatch count). Apply §1 with this language.

More generally, if only one residue class of sections modulo s varies
and the varying sections have equal length, choose a column in these
sections. Under a spacing condition an axis can isolate that column in **every** frame by
placing the reflected copy of the active section's gap appropriately.
For precision, in the quotient circle of one frame the reflected
boundary set must meet the active interval at the chosen offset and
nowhere else. This is guaranteed when the two neighboring reflected
gaps at the chosen point are both at least L. A single gap of length
L alone need not suffice for an interior offset. Under the two-gap
condition the sample has one potentially nonconstant residue class.
If its length-r column is primitive, so is the sample. Any symmetry
must preserve the unique nonconstant residue class, thus advance by
a multiple of s, then preserve the column. This gives another CF
sandwich when s and r are fixed.

Finally for **fixed m=sr** a single replacement of different length
also has a CF sandwich. The length tuple differs in exactly one
coordinate from a power, so is primitive. Use the fixed-m length test
of [all counts](all-counts.md), mapping each tagged section to one
marker and a unary tally of its length. This is a finite-state
transduction and primitive length tuple implies primitive word.
Together these arguments cover a single arbitrary section change
in any repeated tuple for fixed m, without a common length assumption.
