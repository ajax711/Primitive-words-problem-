# Odd-power splices on the balanced copy family

[written proof] This closes the **fold-regular barrier** asked in the last section of
`../../claude_round4-5_2026-11-18/reports/cl1.md` and §3 of `cl5neg.md` for existential
cyclic orientations. It does **not** close CL5. The monoid mechanism comes from
`../../../context-free/reports/density.md`, Lemma M and Theorem 1 [audited report].
The extra step is simultaneous control over all cuts under a two-copy distribution.
No conjecture on unrestricted CFLs is assumed.

## 1. Statement

Let m be odd, n=2m, y uniform among the binary strings of length m−1 with equally many
zeros and ones, and w=1y0y. These words lie in T and are balanced, so the first-passage
operator of Round 4 cannot account for them. They are primitive. Indeed an even exponent
would equate opposite letters. For any odd exponent q>1, the starting positions of
antipodal mismatches would form a union of q-orbits, whereas exactly two positions mismatch.

Use the following fixed finite list of tests on a word of even length n.

* At an oriented cut i, a DFA reads the sequence of pairs
  (w[i+j],w[i−1−j]) for 0≤j<n/2, indices cyclic. The vertex version reads
  (w[i+j],w[i−j]) for 1≤j<n/2 and may inspect both fixed letters w[i] and w[i+n/2].
  Both directions are permitted.
* Inspect bounded windows at i and its antipode, and residues of i modulo fixed moduli
  (using i in [0,n)). Global tests may compare an integer linear combination of cyclic
  counts of fixed factors with a constant by inequalities or congruences. This includes
  length. A cyclic count uses one starting position per letter with wraparound.
* Combine by Boolean operations at a common cut, then existentially quantify that cut.
  Global tests and such existential tests can be combined by arbitrary Boolean operations.
  If cut residues are used, the theorem below requires n divisible by those moduli or
  the use of positive existential occurrences only. Without that condition new copies
  can introduce new residues.

**Theorem 1 [written proof].** There is an odd q≥3 depending only on the tests such that
with probability 1−O(m^(-1/2)) all resulting positive-existential acceptances on w
transfer to w^q. With the cut-residue proviso above, all Boolean combinations preserve
their truth values. Without global inequalities the exceptional probability is exponentially
small. Hence no sound language of this kind inside Q covers T, even allowing several
simultaneous folds at the same cut. The same positive transfer holds if an externally
specified set of permitted cuts at n embeds at the identical indices at qn. No arbitrary
length-dependent selector is assumed to have that property.

Here positive-existential means that the entire quantified test occurs positively, with
unrestricted Boolean conditions *inside* the quantifier. In particular a finite union of
rotation closures of sound fold-regular tests covers an exponentially small fraction of
balanced T. Requiring a mismatch and bounded antipodal agreement windows does not help.

## 2. Simultaneous transfer

For a complete DFA choose a nonempty pair string K of minimum transformation rank r.
Such a nonempty string exists even if every transformation is bijective. If X contains K,
then X too has rank r. For every Y, the transformation YX restricts to a permutation
of the image of X, because XYX has rank at least r and image contained in that image.
Thus X(YX)^h acts as X whenever r! divides h.

For an edge cut of w let X be its fold. The fold in w^(2h+1) starts with X and repeats
with period n in pair positions, since both tracks repeat after n. Its exact form is
(XY)^h X for a string Y of length n−|X|. The vertex interior gives the same formula
because its new length is hn+m−1. The endpoint letters and opposite windows are
unchanged since (2h+1)m equals m modulo n. Therefore, whenever each fold contains
the corresponding K, all DFA states transfer for any h divisible by each r!. Each
additional cut on the power reduces modulo n to an old cut, proving the converse for
the indicated tests in the absence of a residue obstruction.

To show simultaneous occurrence, first choose the m−1 bits of y independently and fairly.
Partition a given fold into successive disjoint blocks of |K| pairs, omitting a final
incomplete block. Drop blocks using positions 0 or m. Drop also any block using the
same underlying random bit twice. Within one track this is impossible for m>|K|;
between tracks it requires a congruence
2j+a+b+d=0 modulo m for the block's first pair index j, two offsets a,b in [0,|K|),
and d equal to 0 or 1. Each choice excludes at most two j's in [0,m], so only O(1)
blocks are dropped. Each retained block shares a bit with at most 2|K| other blocks
since each bit is used twice in the entire word. Greedy independent selection gives
Ω(m) blocks on disjoint random bits, each matching K with probability 4^(−|K|).
The failure bound is exponentially small, even after summing over O(m) cuts and the
fixed tests. Conditioning on balance costs O(√m) by the central binomial estimate.

## 3. Global inequalities on the same witnesses

Write f for an integer linear combination of cyclic counts of words of length at most k,
where k≥1. For each constant C≥0 we claim that
P(0<|f(w)|≤C)=O(m^(-1/2)). If every adjacent 01↔10 swap in every sufficiently long
cyclic binary word preserves f, then f depends only on length and weight there, since
adjacent swaps connect each weight class. At balance, compare with (01)^m, where
f=m f(01), proving the claim in this case.

Otherwise some such swap changes f by a nonzero integer d in a context with at least
k−1 letters on each side. The two strings U,V made of that context (trimmed to k−1
letters each side) and the central swapped pair have equal length 2k and equal weight.
They give the same change d inside any longer word because all affected factors lie
inside the context. Partition y into disjoint blocks of length 2k and a remainder.
For independent fair y, a linear number of blocks belong to {U,V} except with
exponentially small probability by the binomial tail bound. This remains true after
conditioning on balance. Reveal the locations of those blocks and all other bits.
Given balance the remaining choices are still independent fair coins because the
two weights agree. Each change contributes exactly 2d in w, accounting for both copies.
Thus the conditional atom bound is O(m^(-1/2)) by the central binomial estimate.
Summing over the bounded interval proves the claim.

On powering, f(w^q)=q f(w). Away from the exceptional event with C the largest absolute
threshold, every inequality keeps its truth value, including at zero. Choose h a
positive common multiple of the factorials above and all congruence moduli, and put
q=2h+1. This proves Theorem 1.

## 4. Many nested cuts and independent replacements

**Theorem 2 [written proof].** Fix a finite library of regular context operations.
An operation of rate (p,s), p,s≥0, p+s>0, wraps a child c by
u₁…uₜ c vₜ…v₁, where the letters (uᵢ,vᵢ) of lengths (p,s) form any word in its fixed
regular set. Expressions also allow binary concatenation and a finite library of
constant leaves. Vary the expression trees arbitrarily, with the regular choices at
each node independent. For some ε>0, all but an exponentially small fraction of balanced
T words of length n have this property simultaneously for all their expressions with
at most εn nodes: **some single context can be replaced to produce a proper power of
the entire word**. Thus any union of such expressions contained in Q needs linearly
many nodes for typical balanced T, even if an arbitrary collection of tree shapes is
allowed. This conclusion also holds for rotated words by a union bound.

Proof. Call a context good if its pair sequence X contains its DFA's minimum-rank
string K. Suppose the whole word is A z B with z the output of that context.
For h a positive multiple of r!, replace z by z(BAz)^((p+s)h). This gives
(AzB)^(1+(p+s)h). The new middle c is in place because the left track length
increases by pnh, a multiple of the entire original length n. The new fold has
t+nh steps, repeats after n steps and starts with X, since both outer tracks start
at the old positions modulo n. As t≤n the fold is (XY)^h X, preserving membership
by §2. This is the single-context splice of the cited Theorem 1, applied inside a tree.

For a fixed ordered tree with l≤εn nodes and fixed nonnegative step counts at its
context nodes, the locations of all tracks are determined. Distinct tracks use disjoint
positions. If the total length is n, all but O(l) positions are on these tracks.
Partition each context's fold into blocks of its own K length. Each block consumes at
most a constant number of positions, and incomplete remainders cost O(l) positions.
As in §2, discard blocks meeting the two fixed bits or containing repeated bits modulo m.
There are O(1) such blocks per node: on one track the block length is bounded, and
between tracks a collision at step j requires (p+s)j equal to a specified residue
modulo m for each pair of within-block offsets. Since j≤n=2m and p+s is fixed there
are O(1) solutions. There remain at least c₁n−c₂l full blocks for fixed positive
constants c₁,c₂. For sufficiently small ε, a bounded-degree conflict graph again
gives linearly many mutually independent trials with success probabilities bounded
below by a positive constant. The probability of no good context is at most exp(−cn)
for some c>0 independent of ε once ε is small enough, before conditioning.

There are at most D^l labelled ordered trees of size l for a fixed D by prefix encoding
with arities. Since the total number of steps is at most n, the count assignments
number at most binomial(n+l,l). The logarithm of the combined count summed over
l≤εn is O(ε log(1/ε)n)+O(log n), so choose ε smaller to absorb it into cn. Conditioning
on balance again costs O(√n). This proves the assertion.

## 5. Where the splice argument stops

[assessment] The unrestricted missing assertion would be that for *any* fixed CNF
grammar deriving all balanced T, some tree can be changed by independently replacing
disjoint nonterminal occurrences with same-label subtrees of other such trees to give
a power. This would imply CL5 after restricting to even balanced witnesses, so it
is at least as strong as the negative target. The two-copy probability estimate
uses the fact that a word occurs in **a fixed regular language of contexts** whenever
the transformation is unchanged. For arbitrary trees, a long path can have unrelated
side subtrees of changing lengths on its two tracks. Encoding each binary rule by
a bounded context or concatenation always works with Θ(n) nodes in CNF, precisely
outside Theorem 2. The entropy cost of enumerating these trees is no longer absorbed.
The powers produced here splice regular paths and need not use subtrees from T alone.
No conclusion for arbitrary CFGs follows.
