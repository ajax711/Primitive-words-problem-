# The cyclic language BIG fails Ogden on four positive runs

**[written proof]** BIG as defined in [r9_bigpda](r9_bigpda.md) is not context-free. The proof holds for the rotation-closed language itself. It uses only words with positive drift and works regardless of choices on zero or negative drift. It also works for the reverse orientation of the cuts. This answers Lemma CF-BIG, not context-freeness of Q.

The new step is to mark the **first ascent at equality** on the exact boundary of the drift cap. Pumping cannot move off this boundary in either direction. A pump preserving the cap must split the long piece in two. In particular Theorem NI of r9_bigpda is compatible with the proof. No crossing generator is needed.

## Boundary rule

Let a have weight 1 and b have weight −1. For a positive total weight D, the forward cuts on a circular word of length n are positions t just before letters such that the next n nonempty prefixes starting there all have positive weight. A piece runs from a cut to the next cut. BIG accepts if some piece has length strictly greater than n/2.

In the bi-infinite periodic extension, a cut is the last visit to its height. Indeed the height rises by D every n steps. Thus the cut condition gives strict increase above that height for all later times, and any later descent below it would entail a revisit by steps of size one. Every integer height has a last visit by positive drift, and modulo n the cuts correspond bijectively to heights modulo D. There are D pieces. Each has weight one and has the form a followed by a Dyck word (a opens, b closes). To see this, the last visit to height h is followed by a step to h+1, the walk stays at least h+1 from there, and the next cut is the last visit to h+1. Conversely in a cyclic concatenation of pieces of this form each start is a cut by positivity of all later prefix weights and the count D leaves no further cuts.

Write A and B for the letter counts. Since D−1 pieces outside the longest consume at least D−1 letters, acceptance implies

    n > 2D − 2,    hence    A ≤ 3B + 1.

The cap also holds when D ≤ 0, trivially. At equality A = 3B + 1 the word has n = 4B + 1, D = 2B + 1, and acceptance requires a piece of length 2B + 1, leaving all other pieces singleton. Equivalently all b's must occur in a single piece.

## Witness and pumping contradiction

Suppose BIG is context-free. Take four distinct symbols I,J,K,L, map I,K to a and J,L to b by the homomorphism h, and form

    H = h⁻¹(BIG) ∩ I⁺J⁺K⁺L⁺.

This is context-free by inverse homomorphism and regular intersection. Let p be an Ogden constant for H. Put M > p and take

    I^M J^M K^(5M+1) L^M .

Here A = 6M+1 = 3B+1. Starting with the final M+1 letters of the long a-run we get the piece a^(M+1) b^M a^M b^M, then 4M singleton pieces. The long piece contains all b's. Thus the word is in H.

Mark all I's and no other letters before the decomposition. Ogden's lemma gives two pumped factors whose union contains a mark, whose hull contains at most p marks, and whose simultaneous replacement by any number of copies keeps the word in H. Each nonempty pumped factor is unary, since otherwise doubling it violates the ordered regular filter. Write u,v for the total a,b counts added after applying h at exponent two. Applying the cap at exponents zero and two gives u = 3v. Since at least one I is pumped, v > 0. So one factor consists of I's and the other of J's or L's. In particular u ≤ p and v ≤ p/3.

At exponent two the resulting word a^i b^j a^k b^l has

    i = M+3v,   j ≤ M+v,   k = 5M+1,   l ≤ M+v,

with j,l both positive. Thus i > j and k > l. Each ascent followed by its descent is a concatenation of singleton pieces and one piece a^(j+1)b^j or a^(l+1)b^l, respectively. These are canonical by the boundary rule. Two different pieces contain b's, contradicting acceptance since equality in the cap persists. This proves the claim.

The backward rule at positive drift is the reverse of the forward rule. Use the inverse image of the reversal of the candidate language in H. Only the original witness and the doubled word need positive drift, and the cap at deletion is automatic for nonpositive drift. No hypothesis about the balance case is required.

## Consequences and limits

[written proof] Equivalently, on the exposed boundary of the four-run exponent set every generator of a linear component meeting the boundary and used with positive coefficient there must have zero change in A−3B. Such a generator of support at most two increasing i must increase it at rate three per b added, contradicting the same split for sufficiently large M in a fixed finite cover. This explains why examining only interleaving misses the obstruction.

[assessment] The argument cannot be applied to arbitrary supersets of BIG inside Q. Their words need not obey the cap. Even the doubled output with v = 1 and M ≥ 2 is primitive: its two cyclic a-runs have unequal lengths, and two runs of a in a power would have to be identical. In fact every doubled output in the proof is primitive for this reason. There is no inference that Q itself fails Ogden.
