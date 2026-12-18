# Arbitrarily spaced marks and two unequal pumps

**[written proof]** Claim for gated audit. Gap G_sp is true, in fact the full
colour-loop Ogden property holds. This is a barrier to a particular route to
the main conjecture. It gives no CFG and makes no claim that Q is CF.

Use the notation of `context-free/old_campaigns/claude_2026-11-07_to_11-08/campaign/round2/H_og.md`
(H) §1. For each number $s\ge1$ of colours there is a $p$ such that in
any primitive binary word $z$ with at least $p$ arbitrarily marked letters
and any $s$-colouring of its cuts there are one or two disjoint nonempty
factors, each bounded by cuts of the same colour, such that

* their union contains a mark and their linear hull contains at most $p$ marks,
* replacing each selected factor by $k$ copies leaves a primitive word for
  every integer $k\ge0$, including deletion.

All marks and colours are fixed first. Reversing the entire instance is
allowed, with marks and cuts reflected. We rotate **outputs for testing
primitivity only**, never to justify a pump crossing the linear boundary.
The proof also works over any finite alphabet. H §1 [audited report]
identifies the resulting property with OG(Q).

The idea is to use a deliberately **long** marked loop $v$ and a short
unmarked-or-marked companion $x$ in a neighbouring buffer. In a bad output,
a long repetition of $v$ must have an exact second copy. We inspect only
runs matching the periodic sequence of $v$. There are finitely many possible
bad exponents, uniformly over all companions in the buffer, except when
the companion itself lengthens a matching periodic run. In that case the
only obstruction is a pair of opposed gaps, handled by replacing the pumps
by equal ones.

## 1. Two elementary ways to recognize powers

A cyclic word of length $N$ is a power if it is invariant under rotation
by a proper divisor $d$ of $N$. A rotation may be used without affecting
this test. We use Fine–Wilf [published] with bound $d+e-\gcd(d,e)$.
Two bi-infinite periodic sequences with periods $d,e$ agreeing on that
many consecutive letters agree everywhere, since the overlap contains
both full periods and has period $\gcd(d,e)$.

Write $V$ for the bi-infinite repetition of a nonempty word $v$ of length
$L$, with least period $\rho$ dividing $L$. A *match* means a factor
of a shift of $V$. If a power of length $N$ contains a match of length
at least $N/2+\rho$, its bi-infinite repetition is a shift of $V$, by
Fine–Wilf. Call this last situation *uniform* (relative to $V$).
This observation applies equally to any shorter periodic pattern.
Two distinct maximal matches of length at least $4L$ in a nonuniform
bi-infinite repetition cannot overlap in $\rho$ letters, since $\rho$
letters determine the phase. We count starts modulo the word length.
For a nonuniform power all these matches have length $<N/2+\rho$.

Whenever a nonempty set of cut or letter positions is defined intrinsically
on a cyclic word, invariant under its rotations preserving the letters,
label each consecutive pair of such positions by the actual word from
the first inclusive to the second exclusive. A power induces a proper
period in this cyclic sequence of labels. Indeed a nonidentity
letter-preserving rotation has no fixed positions and induces a nonzero
cyclic shift. Conversely a proper period of labels makes the concatenation
a power. We need the following uniqueness facts.

1. For $R$ labels, any two periodic completions agreeing on a consecutive
   stretch of length $\ge5R/6$ are identical. Equal proper periods require
   only $R/2$ common letters, and distinct proper divisors sum to at most
   $R/2+R/3$, so use Fine–Wilf. The same applies to letters.
2. With one or two specified label sites free, there is at most one
   periodic completion except possibly when two sites are opposite
   ($R$ even, distance $R/2$). In that event, if there are distinct
   completions, **every** periodic completion repeats its first half.
   This is H Theorem 5 [audited report]. For clarity, two distinct
   completions with the same period must change an entire residue class,
   possible only for an opposite pair and period $R/2$. For distinct
   periods $d,e$, take $R/d\ge3$. On each residue modulo $\gcd(d,e)$
   contract the $d$-classes. The $e$-edges between successive classes
   form a cycle with $R/d$ parallel edges per link. Delete edges incident
   to either free position before contraction, losing at most four.
   Disconnecting needs at least $2R/d$ deletions, also for the two-vertex
   cycle counting edges with multiplicities. Thus the $d$-periodic
   completion has period $\gcd(d,e)$, as does the other by agreement
   off the two sites **unless** the other has an $e$-class supported on
   those sites. In that exception $e=R/2$, and the first completion
   also repeats its first half. This proves the asserted version.

For an integer $t\ge1$ a useful intrinsic position set is
$E_t(W)=\{j:W[j]\ne W[j+t]\}$ with indices cyclic. If this is nonempty,
inserting or removing a multiple of $t$ in a $t$-periodic stretch,
leaving at least $2t$ unchanged letters on each side inside the stretch,
preserves those positions in order and alters just the label enclosing
the edit. In fact no defect within $t$ of the edit is possible on either
side of the operation, and elsewhere the tests are unchanged. The labels
for different length changes are distinct by length. Edits of the same
size anywhere in the same periodic interior give identical labels by
periodicity. These facts apply to disjoint edits in distinct gaps.
If $E_t$ is empty, the word is cyclically $t$-periodic.

## 2. Companion choices and the fixed-exponent bound

Here are generous constants, all independent of the word and marking.
Take $H=10^6$, $T=100(H+1)(s+1)^2$, $B=10(H+1)(s+1)T$.
Let $D$ be a buffer of $B$ consecutive letters. Exclude the first
and last letters when choosing companions. There are two possibilities.

* **Separated.** If the interior has no factor of length $T$ of period
  at most $s$, choose $Hs$ cells of $s$ letters separated by at least
  $T$ letters. The chosen value of
  $B$ allows this. In each cell two cuts agree in colour.
  Keep $H$ such loops of one common length $q\le s$ by pigeonhole.
* **Periodic.** Otherwise take such a length-$T$ stretch of least
  period $t\le s$. In its interior with margins $2t+1$ take $Hs+1$
  consecutive cuts at step $t$. At least $H+1$ agree in colour.
  From the first of those to each later one we have $H$ loops of
  distinct lengths $q$, all multiples of $t$. Each loop's infinite
  repetition has least period $t$, since a full $t$-block is primitive
  (otherwise the whole stretch has smaller period).

Think of the word, in cyclic order for now, as $v D C$, with
$L=|v|\ge100B$ and $n=|z|\ge100L$. The selected loop $v$ is marked.
Write $D_k$ for $D$ after pumping a chosen companion $x$ of length $q$
to exponent $k$. We study
$$W_k=v^k D_k C,\qquad |D_k|=B+(k-1)q.$$
In particular $|D_k|\le (k+1)B$. For $k\ne1$, at most one of the
$H$ choices can make $W_k$ a power under the following proviso for
periodic choices only: $v^k D C$ must not be cyclically $t$-periodic.

Indeed, in the separated case the length is fixed, and $C v^k$ is a
common stretch of more than $5/6$ of that length, so all bad outputs
coincide. Equality for two loops starting at $a<b$ in $D$ forces
$D[a,b+q)$ to be $q$-periodic. For deletion cancel the common prefix
and suffix to get $D[a,b)=D[a+q,b+q)$. For insertion cancellation
gives $x^{k-1} Y = Y (x')^{k-1}$, $Y=D[a,b)$.
Iterating shows $Y$ follows $x^\infty$ and the next $q$ letters equal
$x'$, a contradiction to the intervening length-$T$ region.
In the periodic case use $E_t$ of $v^k D C$ and one free label as in
§1. Different $q$ change its length by distinct amounts $(k-1)q$.


## 3. Bounding the number of exponents independently of $n$

Assume throughout this section that no bad output with $k\ge20$ is uniform, and one
of the following two conditions holds.

* (I) No companion has infinite repetition conjugate to $V$ (that is,
  a shift of $V$).
* (II) All companions have the same length $q$, and the first letter
  of $D$ is a mismatch to the continuation of $v^\infty$ after $v$.
  It is untouched by the edit.

We bound the number of $k\ge20$ for which **some** companion gives a
power. We count exponents, not choices of companion.

In a bad output mark the starts of maximal matches of length at least
$4L$. There is one containing $v^k$, called the principal match.
For the fixed linear word $C$, let $F$ be the number of starts of
maximal matches of length at least $4L$ in $C$ other than a start at
offset zero. These positions are also starts in every bad output, since
a preceding mismatch and $4L$ following letters suffice to recognize a
start. They occur consecutively in the cyclic list, with $F-1$ fixed
intervening labels when $F>0$.

There are at most 20 other starts. Here is a detailed count.
Starts have spacing $>3L$ by the overlap bound. In $C$ only its initial
position and final $4L$ letters could contribute extra starts (at most
three). In $v^k$ only its first position and final $4L$ letters can
contribute (at most three). Write $D_k=A x^k A'$ where $|A|+|A'|\le B$.
The two short ends contribute at most two. If $x^\infty$ is a shift of
$V$, again only the first position and final $4L$ letters of $x^k$ can
contribute. Otherwise there is no internal full $4L$ match in $x^k$,
by Fine–Wilf with periods $\rho,q$, so only the final $4L$ letters
can contribute. In either case this adds at most three.

**Many starts.** If $F\ge200$, fix the number $r\in[0,20]$ of other
starts. The $F-1$ fixed consecutive labels cover at least $5/6$ of
the $F+r$ labels. By §1 all bad outputs with this $r$ have identical
label sequences when based at the first fixed start, hence identical
cyclic words with this anchor. Since the anchor's offset in $C$ is fixed,
the outputs are identical starting at the beginning of $v^k$ as well.
If $k'>k$ both occur, the equality of lengths implies that $D_k$
begins with $v^{k'-k}$ (cancel $C$). This is impossible in (II).
In (I) a match in $D_k$ has length at most $B+\rho+q\le2L$, by
Fine–Wilf inside $x^k$. Thus $k'-k\le2$. At most $21\cdot3$ exponents
occur here.

**Few starts.** Suppose $F<200$. There are at most $F+1$ possible
lengths of maximal linear matches in $C$ of length at least $4L$,
allowing also its start at zero. Let $b$ be the suffix length of $C$
matching backwards into the displayed $v^k$, fixed by its phase and
independent of $k$. We must have $b<|C|$, since otherwise a match
of length $|C|+kL$ makes the power uniform by §1. The principal
match thus has exactly $b$ letters on the left of $v^k$.

On its right, it stops immediately in (II). In (I) it covers at most
$2L$ letters in $D_k$ and possibly enters the beginning of $C$. If
it covers at least $\rho$ letters of that prefix, their phase is
unique, so the length covered in $C$ is a fixed number $c$ depending
only on $C,V$ (the longest matching prefix, or zero if none).
It cannot pass through all of $C$ by the same uniformity bound.
Consequently the principal length has the form
$$kL+b+c_*+e,\qquad c_*\in\{0,c\},\quad 0\le e\le3L.$$

Rotate the principal match by a proper period of the power. The result
is a **different** maximal match of the same length. It cannot cover
all $v^k$ and overlaps that block in less than $\rho$ letters at each
end, by the overlap bound. Its intersection with $C$ is connected in
the linear coordinates of $C$, since otherwise it would traverse all
of $v^k$. Its length inside $C$ is at least
$kL-2\rho-(k+1)B>4L$. This intersection is a maximal linear match
there, since its phase is determined and any extension inside $C$
would extend the whole match. Write its length as $m$.

In (I) the image match can cover at most $2L$ letters of $D_k$.
Indeed its intersection with $D_k$ is connected, since traversing
the complement would include all $v^k$. In (II), if its intersection
with $x^k$ has length at least $\rho+q$, then by Fine–Wilf the two
periodic sequences agree on this alignment. By maximality it contains
the whole $x^k$. Otherwise it covers fewer than $\rho+q$ letters there.
Thus the image length is
$$m+kq_*+e',\qquad 0\le e'\le5L,$$
where $q_*=0$ in (I), and $q_*\in\{0,q\}$ in (II), a fixed set of
at most two choices. We have
$$|k(L-q_*)-(m-b-c_*)|\le 8L.$$
For each triple $(q_*,m,c_*)$ this permits fewer than 20 integers
since $L-q_*\ge0.99L$. The count is at most
$2\cdot200\cdot2\cdot20=16000$.

Adding the integers $0\le k<20$ in either case leaves far fewer
than $H$ potentially bad exponents. Under the fixed-exponent proviso
of §2, at least one companion works for **all** exponents.


## 4. Finding a marked loop

Put $M=\operatorname{lcm}(1,\ldots,B)$ and
$$J=1000B,\quad K=1000(sM+1)J,\quad
p=10000(sM+1)K.$$
We may assume $n\ge p$. The following selections use only cuts in the
original linear word.

Take the first $p$ marks in order and partition the word into 200
consecutive intervals of lengths differing by at most one. Some
interval holds at least $p/200$ of these marks. Within it take two
disjoint groups each of $(sM+1)K$ consecutive marks. In either
group take the cuts immediately before marks numbered
$1,1+K,\ldots,1+sM K$ within the group. Two have the same colour
and residue modulo $M$. The corresponding $v$ contains at least
$K$ marks, has $K\le L\le n/100$, and $M\mid L$.
The two selected loops are disjoint.

### Both roots long

If both loops have $\rho>B$, take the first, reversing the word if
necessary so at least $B$ letters are available immediately after it.
Use those as $D$. The hull contains at most $(sM+1)K+B\le p$ marks.
Writing $z$ cyclically as $v D C$, the companion condition (I) holds
because $q\le B$. For the periodic choices in §2 neither $v^k D C$
for $k\ge1$ nor $D C$ for deletion is cyclically $t$-periodic.
Indeed the first contains $v$, and the second contains the other
selected loop (possibly reflected). A $t$-periodic factor of length
divisible by $t\le B$ is a repetition of its first $t$ letters,
contradicting the long root.

If some $W_k$ with $k>0$ is uniform, then $C$ agrees over its entire length
with the phase just before $v$, since the displayed copies of $v$
determine the phase. All the one-sided
outputs $v^i D C$ contain the match $C v^i$, of length exceeding
half their length plus $\rho$, including $i=0$. Any power among
them is therefore uniform. But then inserting or removing whole
copies of $v$ just after $C$ preserves uniformity, since the phase
is fixed by $C$ and $\rho\mid L$. This would make $z$ a power.
Thus in this case $v$ alone works.

If there is no uniform bad output with $k>0$, the bound in §3 still
applies: it only uses nonuniformity for $k\ge20$. At exponent zero
we only use §2, which allows uniform outputs. This proves the
long-root case.

### A short root

Take a selected loop with $\rho\le B$. Extend it in the cyclic word
$z$, on the infinite periodic lift, to the maximal match $\sigma$
containing it. This extension is finite because $z$ is primitive
and $\rho<n$. If $|\sigma|\ge 3n/4$, the loop alone works. To
see this, take a subinterval of $\sigma$ of length $\lceil3n/4\rceil$
containing the selected occurrence of $v$. It contains no other
translated occurrence of that designated interval modulo $n$
and meets no translate of it, since $L\le n/100$. Pumping therefore
gives a match of length $\lceil3n/4\rceil+(k-1)L$ in the new cyclic
word. This is more than half its length plus $\rho$, also for deletion.
A power would be uniform. Reinserting the removed $v$ at $k=0$ is
phase-correct because at least one adjacent retained piece of the
match has length $\ge\rho$. Deleting extra copies for $k>1$ likewise
preserves the phase, contradicting primitivity of $z$.

Assume $|\sigma|<3n/4$. The linear piece of $\sigma$ containing
the initial loop has at least $K$ marks. If $\sigma$ does not cross
the linear boundary, choose a side with at least $n/8$ exterior
letters. Otherwise the piece has a side adjoining the whole exterior
of length $>n/4$. Reflect if necessary so the chosen side is on the
right. Let $D$ be the first $B$ letters of the exterior on that side.
The first letter of $D$ mismatches the continuation of $\sigma$.

Choose a new $v$ inside this piece. Discard its first and last $10B$
letters for the selection and consider the last $K-20B$ marks left.
Use the same 200 intervals as before. In a single interval there
are at least $(sM+1)J$ such marks. Among cuts before every $J$-th
mark of this group take two agreeing in colour and residue modulo
$M$ (start with the first mark). The new $v$ is marked, has length
$J\le L\le n/100$ divisible by $M$, hence has the original minimal
root length $\rho$ and phase type. Its hull with any companion in
$D$ contains at most $K+20B+B$ marks.

**Transport for analysis only.** Pumping this loop inside $\sigma$
has the same result as pumping the final $L$ letters of $\sigma$.
Both yield the same periodic word of length $|\sigma|+(k-1)L$
with the same starting phase, even at deletion. In the notation
$v D C$ now use those final letters as $v$, without changing the
actual chosen cuts. The mismatch at the first letter of $D$ is
preserved, and there are at least $20B$ letters of $\sigma$ left
after deletion. Thus no output $W_k$ is uniform. Similarly $v^k D C$
cannot be cyclically $t$-periodic for $t\le s$: such a periodic
sequence agreeing with the retained stretch would agree with its
continuation by Fine–Wilf, in conflict with the mismatch.

For separated companions apply (II) of §3. For periodic companions
apply (I) unless their common pattern is a shift of $V$. In that
remaining case $t=\rho$ and we use §5.


## 5. The compatible periodic companion

Work at the **actual** chosen loops. Use $E_\rho(z)$. It is
nonempty by primitivity. In cyclic coordinates $\sigma=[a,b)$
has boundary defects at $a-1,b-\rho$ and none between, so its label
has length $A=|\sigma|-\rho+1$. The marked loop lies deep in this
gap. The $H$ possible companions are in a single $\rho$-periodic
interior lying in $D$, all in another gap of length $A'$.
Indeed $D$ is exterior to $\sigma$ and the defect gap of $\sigma$
occupies only $[a-1,b-\rho)$, with $a-1$ far outside $D$.
The forward distance from $b-\rho$ to the start of this other gap
is at most $B+\rho$, since that start occurs no later than the
companion. These edits satisfy the margin conditions of §1, also
at deletion.

Only the two specified labels can change. If at most one periodic
completion exists, at most one companion can fail, since the changes
in lengths are $(k-1)(L,q)$ and $k\ne1$, with $q$ different for
each companion. If two or more completions exist, the sites are
opposite, every periodic completion repeats its first half, and
any bad choice satisfies
$$A+(k-1)L=A'+(k-1)q.$$
If $A\ge A'$ this allows at most one $q$, because $L>q$, so only
deletion is possible. Suppose $A<A'$. The two connectors consisting
of the labels strictly between these two gaps are **identical**
by any periodic completion, hence both have length at most $B+\rho$.

We may now choose fresh loops of **equal** length, one in each gap.
Provided they have the needed colour and marking properties and
are interior multiples of $\rho$, they work: any power would require
equal resulting label lengths, impossible since the same length change
is made in both.

Here are the linear-boundary and marking details. For each gap from
a defect $j$ to the next $j'$ take its core of letters $[j+1,j')$,
with length $A-1$ or $A'-1$. These disjoint cores are $\rho$-periodic.
The two intervening connectors, now including one boundary letter
each, have length at most $B+\rho+1$. The first core contains at least
$K-\rho$ marks from the initial selection in §4. In the linear word
we can take contiguous pieces $I,J'$ of the first and second cores,
respectively, adjacent across one intact connector, with
$|J'|\ge |I|/2$ and $I$ containing at least $K-\rho$ marks.
If the cut splits the first core, take the component containing the
initial selected loop, losing at most $\rho$ of its marks at the
core boundary, and the whole second core. If it splits the second,
take its larger part and the whole first. Otherwise take both across
an intact connector. This includes cuts exactly at endpoints by
allowing empty parts. There is no conflict with reflection in §4.

Trim $3B$ letters at both ends of each piece. Denote the resulting
lengths by $i,j$ with $j\ge i/3$. Measure offsets in each trimmed
piece away from the connector, so that one orientation is reversed.
Let $w=\lfloor i/4\rfloor$ and $h=s^2\rho+1$. Partition the trimmed
first piece into at most five consecutive blocks of width $w$, the
last possibly shorter. The first piece retains at least $K-\rho-6B$
marks, so some block contains at least $h$. If the first $w$ letters
of the trimmed second piece contain at least $h$ marks, use the
first block of the first piece. Otherwise use the earliest block
of the first piece having at least $h$ marks. Pair this chosen block
with the same number of letters from the beginning of the trimmed
second piece.

Take the first $h$ offsets within these paired blocks marked on
either side. The two cut colours immediately before each offset
in the outward orientations, together with the offset modulo
$\rho$, take at most $s^2\rho$ values. A repeated triple gives
equal-length colour loops of positive length divisible by $\rho$,
covering a mark at their first paired offset. The connector,
trimmed margins, preceding blocks (each with fewer than $h$ marks),
and paired prefixes through the two cuts cost at most
$B+\rho+1+6B+5h+2h<p$ marks. The two loops have the required
periodic margins. This completes the proof.

## 6. Scope and self-check

**[assessment]** The bound $p$ depends only on the number of colours.
The argument uses no density assumption on the initial marks, no
grammatical normal form and no claim that Ogden's lemma characterizes
CFLs. Coprimality of possible power exponents is immaterial. Large
exponents are counted only after common exterior runs have been fixed,
and deletion is handled separately by the fixed-exponent argument or
the specific one-loop and opposite-gap cases. All proper powers are
checked cyclically, without changing admissible cuts via a rotation.
All selected loops have nonempty complement, including the final equal
pair with retained margins. If correct, this answers Gap G_sp in the
positive direction and closes the regular annotation plus Ogden route
by H §1. It does not settle §1D of the Round 6 prompt.
