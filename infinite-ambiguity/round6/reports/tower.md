# The infinite first-passage tower fails Ogden on seven gaps

**[written proof]** The language \(N_\infty\) of the earlier
[report](../../claude_round4-5_2026-11-18/reports/tower.md) is not context-free.
Already its intersection with \((b(aa)^*)^7\) is not context-free. This
settles the proposed construction's CF question. It does **not** solve §1D.
The rejection mechanism below discards primitive words, so it cannot be
transferred to \(Q\) by merely using the same regular filter.

## Definitions

Use \(a=+1,b=-1\) and let \(\Delta\) denote total weight. We need only odd-length
inputs. Swap letters if the weight is negative. Rotate to a cut such that
the walk ends at a strict maximum and split at successive first passages
to positive levels. Each singleton piece becomes \(a\), every longer one
becomes \(b\). Write \(\Phi\) for this map on cyclic words. As in
[walk](../../claude_round4-5_2026-11-18/reports/walk.md) and
[tower](../../claude_round4-5_2026-11-18/reports/tower.md) [written proof],
membership means reaching \(|\Delta|=1\) in finitely many steps, including zero.
For clarity, the cut does not introduce a choice of trajectory. Extend the
positive-drift walk periodically in both directions. The end of a word
ending at a strict maximum exceeds every earlier height, including earlier
periods by positive drift. Thus the endpoints at such cuts are precisely
strict record times. The pieces between consecutive such times are intrinsic,
and translating by one period gives the same pieces. A cut exists by taking
the first occurrence of a maximum among prefix times \(0,\ldots,n-1\)
and ending the rotation there one period later. The substitution defining
the tower has exactly these pieces as images, singleton versus longer.
Unary words of length greater than one fail forever.

Write \(W(d)=\prod_{i=1}^k ba^{d_i-1}\), where \(d_i\ge1\) are the cyclic distances
between consecutive \(b\)'s. Distances may be even at intermediate stages.

## Erosion with an invariant [written proof]

Let \(M\ge1\) be odd, all \(d_i\le M\), and the word length odd. Charge a
distance equal to \(M\) zero, a smaller even distance one, and a smaller
odd distance two. Let \(B\) be the total charge.

**Lemma.** If \(k-B\ge3\), then \(W(d)\notin N_\infty\).

For \(M=1\) the word is unary of length at least three. Otherwise put
\(H=M-2\) and attach to each block its net weight \(x_i=d_i-2\).
The total weight is at least \(k-B\), since a normal block contributes
at least one, an even block at least zero, and any other block at least
minus one. In particular there is no swap and the word does not yet pass.

Whenever a block has weight \(x\le0\), merge it with its cyclic successor
of weight \(y\), assigning the sum \(x+y\). Continue until all weights are
positive. Positive total weight guarantees termination with at least one
block. At every stage each block starts with \(b\) and every prefix has
weight at most the maximum of zero and the block weight. This holds
initially and is preserved because the left block is nonpositive.
Moreover, for a positive final block its first passage to level one begins
with a nonsingleton piece and all subsequent pieces are singleton steps.
Indeed all positive levels are first reached in the final run of \(a\)'s,
by induction on the merges, since the left block never reaches a positive
level. Thus the cyclic concatenation of final blocks ends at a strict
maximum when cut at a block boundary, and a positive final weight \(z\)
contributes precisely \(ba^{z-1}\) to \(\Phi\).

For the bookkeeping, assign any integer \(x\le H\) a cost \(C(x)\).
For \(x>0\) use the charge above with bound \(H\), and for \(x\le0\)
use \(1-x\). Initial costs equal the original charges, including for
\(d=1,2\). For \(x\le0\),
\[
 C(x+y)\le C(y)-x=C(x)+C(y)-1.
\]
If \(y\le0\) this is equality. For \(y>0\) and \(x+y\le0\) it follows from
\(1-y\le0\). For positive sum, decreasing a positive argument by one
increases the cost by at most one, including at the first step from \(H\).
Consequently each merge pays for the loss of one block. The number of
remaining blocks minus their total cost is at least three. Their weights
are positive distances at most \(H\) for the next word. Its length is the
previous weight, still odd. Induction proves the lemma.

## Pumping contradiction [written proof]

Suppose \(N_\infty\cap(b(aa)^*)^7\) is context-free, with Ogden constant \(p\).
Choose odd \(M\ge3\) with \(M+1\ge p\), and take
\[
 w=W(M+2,M,M,M,M,M,M).
\]
While all distances are at least three, a step subtracts two from each,
since every block is already positive. After \((M-1)/2\) steps the
distances are \((3,1,1,1,1,1,1)\). This is cyclically \(b^7a^2\), which
after swapping and rotating becomes \(b^2a^7\). Its type is \(ba^4\),
which maps to \(ba^2\) of weight one. Thus \(w\) belongs.

Mark every \(a\) in the first block, before choosing a decomposition.
The two pumped factors must contain a mark between them. Neither can
contain a \(b\), since deletion would violate the regular filter. Every
affected run must lose an even number of letters in total, again by the
filter. At exponent zero the first distance is therefore at most \(M\),
and at most one other distance has changed. All distances are positive
and odd with total charge at most four. The lemma gives rejection since
\(7-4=3\), contrary to Ogden. Intersection with a regular language preserves
context-freeness, proving the claim.

## Scope [assessment]

The same proof works with any odd fixed number of blocks at least seven.
Even a primitive word can fail the lemma's test for tower membership.
For example \(W(1,3,3,3,3,3,3)\) has only one cyclic pair \(bb\), so cannot
be a nontrivial power, but is rejected. In particular this obstruction
does not exclude a larger context-free subset of \(Q\) containing the tower.
