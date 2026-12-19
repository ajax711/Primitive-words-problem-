# Descent after a constant leading row

**[written proof]** Use [flags.md](flags.md) and the projection and lifting method of [descent.md](descent.md). Suppose n is squarefree and the bounded slices Q ∩ (ab*)ᵐ are context-free at every proper divisor m > 1 of n. Let X be a primitive flag beginning with a positive constant row. Write h for the first nonconstant row. Let p be an odd prime dividing n, M=(p−1)/2, k the number of distinct primes dividing n. All windows below are cyclic.

Suppose two length-t windows of h, starting at i,j, satisfy the following conditions.

* The starts differ by a multiple of n/p, and are distance M apart on the circle modulo p.
* Both windows are nonconstant and neither is a positive affine transform of the other (entries mapped by x ↦ ax+b with a>0).
* 2 ≤ t ≤ M and (M−t+1)(M−t+2)/2 > k−1.

Then X fits a safe admissible basis. The lower rows are unrestricted. This is a sufficient condition for a fit, not a decision procedure for the slice.

## The projection

For any a,b ≥ 0 with a+b ≤ M−t, enlarge both windows a steps on the left and b on the right. Their residue intervals I,J modulo p, of equal length L=t+a+b, are disjoint. They may touch. Cut the list into successive p-blocks at a phase avoiding both interiors. There is at least one unused position per block. The two distinguished enlarged windows need not lie in the same block.

On a p-block use a functional F with coefficients G on I, λG on J in the same relative order, and arbitrary coefficients elsewhere, with λ>0. Here G ranges over an open subset of the sum-zero hyperplane in L dimensions. We require G strictly positive on the first distinguished enlarged h-window and strictly negative on the second. This is possible because after passage to the quotient by constant vectors the two windows are nonzero and do not lie on the same positive ray. Restriction back to the original t coordinates verifies these assertions even after enlargement. The allowed set of G has full dimension in that hyperplane.

Every constant row vanishes on each window separately. The two distinguished window evaluations therefore have opposite strict lexicographic signs on X. Choose the sum of F strictly positive using the spare coefficients. Then projection to one scalar per block has positive constant leading row.

## Counting the bad enlargements

For a prime q dividing n/p, consider the difference of the full flag and its shift by n/q. The shift respects the block boundaries. Let E_q be the set of residues modulo p where some coordinate of this difference, in some row and block, is nonzero. It is nonempty by primitivity and does not depend on the block phase.

Say q blocks this enlargement if the projected flag has the q-period for **every** allowed choice of parameters. This happens precisely when in each block and row the q-difference vanishes off I ∪ J and is constant separately on I and on J. Indeed the free coefficients first force the exterior zeros. Varying λ independently then forces orthogonality to every allowed G on each interval, which is exactly constancy there. Conversely these conditions suffice.

Thus E_q is exactly I, J or their union. It determines which intervals occur by testing membership of the two fixed anchor residues i,j. It then determines L from cardinality. A single interval uniquely determines its starting point. In the union case, the two starts differ by M up to sign, so there is at least one missing residue even for L=M. The consecutive components either are two length-L intervals or form one length-2L interval, which splits uniquely into its successive length-L halves. Each interval contains its own anchor and excludes the other. The start of I now gives a uniquely, since 0 ≤ a < p, and b follows. **Each q blocks at most one enlargement.**

There are (M−t+1)(M−t+2)/2 choices. For an unblocked choice, each q leaves some projected difference nonzero as a polynomial of the free parameters. Avoid the zeros of the product of those finitely many nonzero polynomials and of the individual coefficients of F. Each coefficient can be nonzero since L ≥ 2. A rational choice exists by density in the open parameter set, parametrizing the sum-zero condition by omitting the last coordinate. The projected list of length n/p is primitive. It fits a safe cone by hypothesis, with the single-ray convention at length one. As in zeros.md, dependent rows can be removed and restored if the number of rows exceeds the projected length.

## Local comparisons survive lifting

Use the signed masses Fᵣ Xᵣ at each residue r of a block. First cancel adjacent opposite live signs **within each designated interval**, recording the two-coordinate columns with entries inverse to the coefficient magnitudes, until each interval has signs of only one kind or is empty. Continue in each whole block, then lift the projected cone by the noncrossing transport in [descent.md](descent.md). No first-stage arc encloses any live position. In each distinguished interval the internal cancellations evaluate to zero on its local functional. At least one residual position survives that first stage, and all later contributions there have the winning sign. Every positive combination of the lifted columns therefore has opposite strict signs on the two distinguished windows under the same functional G (the positive multiplier λ is immaterial).

A p-period would make these windows identical, which is impossible. Every other prime period would survive projection, also impossible. The dependence pruning and denominator clearing in descent.md give the required safe basis. This proves the claim.

## Consequences

**[written proof]** If every length-(t−1) window of h is nonconstant and h is not invariant under n/p, the first two conditions can always be met. Choose a multiple s of n/p with s ≡ M modulo p, possible by squarefreeness. It generates that order-p subgroup. If every length-t window at i were positively affine equivalent to the one at i+s, the affine parameters for consecutive windows would be identical by their nonconstant overlap. One global positive affine map would take h to its shift. Its p-th iterate fixes two distinct real values, so the map is the identity, a contradiction.

In particular, at the smallest failing squarefree length, if h has **no adjacent ties**, every prime p satisfying the count for t=3 must preserve h. For the largest prime p ≥ 11 this always applies. At p=11 the count is 6 and k ≤ 5. For larger primes the count (M−2)(M−1)/2 grows faster than the number of possible prime divisors (at most M+1). More generally if the longest constant run has length r, take t=r+2 whenever the size and count conditions permit.

**[assessment]** At 210, p=7 gives only one enlargement for t=3 and three for t=2, with three other prime directions. The counting argument alone does not suffice. The exact blocking test still applies there. Even when h has a period, later rows can break it, so invariance of h alone is not a contradiction.

## Overlap at one residue, including the 210 case

**[written proof]** For n=210 the conclusion about the largest prime still holds. In a flag failing to fit under the proper-divisor hypothesis, if h has no adjacent ties then h must have period 30. Here is the extra argument, which does not require the count inequality just used.

Work modulo seven. Order the two starts so that the second is three residues ahead of the first. In addition to the disjoint enlargements we can use **length four**. The two enlarged intervals then overlap in one residue. Cut the blocks at the first enlarged start, giving intervals 0 through 3 and 3 through 6. The actual two comparisons occur in **different blocks**, because their starts differ by a nonzero multiple of 30 modulo 210. In each of these two blocks do the designated cancellation first, imposing just that block's own test. No block has two competing demands. The other blocks have no designated test.

Use parameters a,b,c,d with a+b+c+d=0 and ad ≠ 0, imposing the two strict signs as before on G=(a,b,c,d). The block coefficients are
```
F = (a,b,c,d, db/a, dc/a, d²/a).
```
The second window is scaled by d/a, of either sign. This is harmless since the two preserved signs are interpreted after division by their respective multipliers. The sum of F is −d, nonzero, and globally negating F if necessary gives positive leading mass. The rational generic choice works as before after clearing a from the denominators.

The common kernel of all these F is the span of the indicator vectors of the two length-four intervals. Both indicators are killed. For the reverse inclusion set a=1 and c=−1−b−d by homogeneity. The coordinate functions include 1,b,d,db,d², independent on any open parameter set. Thus the span of F has dimension at least five. A blocking prime must have every row of its shift difference on every block in this two-dimensional kernel. In particular each interval contains consecutive residues with equal q-difference (for the first interval use positions 0,1 and for the second use 4,5, both outside the overlap).

Here are the exact kernel comparisons. Number residues so that the original starts are 0 and 3, and write [i,L] for the indicator of L consecutive residues starting at i. The kernel for a placement with starts s,s+3 and length L is
```
K(s,L) = span([s,L], [s+3,L]).
```
This also describes disjoint placements. If a prime blocks two placements, the full cyclic difference must obey both sets of constraints. Care is needed when the block boundary moves. For disjoint windows the intervals are tied to the same actual anchors in their periodic repetitions. For overlapping placements the common kernel condition is imposed separately in each successive seven-block, so values on opposite sides of a changed boundary need not come from the same block. The following comparisons use the bi-infinite sequence of repeated blocks to account for that distinction.

* K(0,3) requires successive blocks (x,x,x,y,y,y,0). K(0,4) requires (u,u,u,u+v,v,v,v). Their intersection is zero. For K(−1,4) the comparison is the reflection of this one (reflection i ↦ 5−i permutes the triples).
* K(0,4) and K(−1,4) also have zero intersection on bi-infinite lists. In blocks starting at 0 the former reads (u,u,u,u+v,v,v,v). The latter requires positions 3,4,5 equal, forcing u=0 in every block. Positions −1,0,1 must also agree, so the preceding v vanishes.
* For length two, K(0,2), K(0,3), K(−1,3) have pairwise zero intersection by the earlier support count. K(0,4) intersects K(0,2) trivially since positions 2 and 6 must vanish. With K(−1,3) the constraints are equality on −1,0,1 and on 2,3,4 and zero at 5. Thus v=0 throughout, and the preceding position −1 forces u=0.

If two h-edges three residues apart in a seven-orbit have opposite differences, these last four placements with t=2 give four pairwise incompatible blocking conditions. There are only three other primes. Thus, for a failing flag without ties, signs of successive differences are invariant under the order-seven shift, by connectedness of the step-three cycle in each orbit.

If h is not itself invariant, the nonconstant-overlap argument above supplies a t=3 pair. Its three placements K(0,3), K(0,4), K(−1,4) have pairwise trivial intersection. All three must therefore be blocked by distinct primes q=2,3,5. Each blocking condition forces the q-difference to be constant across at least one pair of consecutive residues in every block. On that residue class of edges the sign of the h-difference is q-invariant. Translating by multiples of 30 transports this equality to **every** residue class modulo seven, since the sign is already invariant under this translation and the shifts commute. Hence signs are invariant in all four prime directions. They would be constant on the circle, impossible for a cyclic list with no ties. This proves the claimed period 30.

The first nonconstant row may have adjacent ties or may already repeat seven times. Neither possibility forces the same period on subsequent rows.

## One prime left outside a repeating row

**[written proof]** Under the same proper-divisor hypothesis let n=dq with q prime, d>1, and suppose h repeats a d-block H. If H has nonzero Fourier coefficient at a primitive d-th root of unity then the flag fits. No adjacent untiedness is required for this step.

Let W be the sum in ℝᵈ of the subspaces invariant under shift d/p for primes p dividing d. Every element of W has zero coefficient at a primitive d-th root ζ by summing a geometric progression. Thus H is outside W and so is each rotation. For each cut phase there is a relatively open family of rational functionals F annihilating W and positive on that rotation of H. The annihilator is rational and has no identically zero coordinate, as seen from the real and imaginary parts of the Fourier functional. Hence all coefficients can be chosen nonzero.

Some phase and some such F preserve variation in the remaining prime q. If not, write Y for X minus its shift by d. Every length-d window of every row of Y then lies in W, since the windows aligned at each phase are annihilated by the entire open family there. In a row y, the successive sums
```
Sᵢ = Σ_{j=0}^{d−1} ζʲ yᵢ₊ⱼ
```
are all zero. Subtracting Sᵢ from ζ Sᵢ₊₁ gives yᵢ₊d−yᵢ=0. But y is itself a difference along this shift and sums to zero over each cycle, so y vanishes. This contradicts primitivity. Choose the successful phase and a rational F preserving variation and with all entries nonzero.

Project on consecutive d-blocks by F. Each projected entry is lex-positive because the constant rows disappear and the h-row contributes positively. The length-q flag is primitive and fits by hypothesis. Lift by signed cancellation and transport as above, preserving positivity in every block. If an ordinary positive combination of lifted columns had period n/p for a prime p dividing d, its vector of residue totals modulo d would be invariant by n/p, which generates the same subgroup modulo d as d/p. This vector would lie in W, contradicting the strictly positive sum of projections. The prime q is excluded by the outer cone. Pruning finishes the proof.

In particular, at 210 a failing h without adjacent ties must be made of seven copies of a 30-block **whose primitive order-30 Fourier coefficients all vanish**. This additional restriction applies even when the 30-block is primitive. It still permits, for example, h alternating 0,1, with later rows breaking its symmetries.

## The sign list at length 210

**[written proof]** In the same failing case at 210 without adjacent ties in h, the cyclic list of signs of hᵢ−hᵢ₊₁ has period dividing six. We already know h has period 30. It remains to show that signs are invariant by the shift 42 of order five.

Suppose otherwise. Work with five-blocks, numbering residues so that some opposite signs occur at starts 0,2 in one order-five orbit (42 ≡ 2 mod 5). Again use K(s,L), now with interval starts s,s+2 and successive blocks of five. We have three placements. The disjoint length-two placement has common kernel K(0,2). For length three with one overlap use
```
F = (a,b,c, cb/a, c²/a),    a+b+c=0.
```
Its sum is −c. Setting a=1 shows rank three from 1,c,c², giving exactly the two interval indicators in the common kernel. As at seven the comparisons are in distinct actual blocks. The two possible starts give K(0,3) and K(−1,3).

Write the cyclic difference sequence in blocks starting at 0. Membership in these three kernels respectively means the following patterns, where parameters vary from block to block and the prime denotes the next block:
```
(x,x,y,y,0)
(u,u,u+v,v,v)
(w,w+z,z,z,w')
```
The last line uses w for the value on the interval starting at the preceding position −1. Any two conditions together force zero throughout, directly by equating entries. Consequently all three other primes 2,3,7 must block one placement each, or descent works.

We will also use the fact that none of the three patterns admits a nonzero sequence constant on every five-block of **any one fixed phase**. For the first pattern each such block includes a zero. For the second, its possible internal changes at the two consecutive edges 1→2 and 2→3 have sizes v and −u. At least one of the two edges must always be internal to a constant block. Thus one parameter vanishes throughout. Every five consecutive positions then include a zero. The third pattern is a translate of the second.

If any residue modulo five has the same sign at every occurrence, cut the five-blocks so that this edge is internal. Project by a generic sum-zero functional near the signed difference on that edge. All blocks are positive at h. This excludes order five by the residue-total argument. A remaining q could prevent a generic primitive projection only if its full shift difference were constant on every such block, the common kernel of the sum-zero functionals. This is impossible by the preceding paragraph applied row by row to its assigned pattern. It follows that in a failing flag **every residue must have varying signs**.

At residue 0 the first and second patterns force equality of neighboring differences under their respective prime shifts. At residue 2 the first and third do so. Since h is invariant under the order-seven shift, prime 7 must block the first pattern. Otherwise at one of these residues the signs are invariant under all three shifts of orders 2,3,7, which act transitively on that residue class. This contradicts variation.

Repeat for every residue s at which an order-five step from s to s+2 changes sign somewhere. At each such edge the same nonzero order-seven difference of the full flag must belong to K(s,2). Its residue support is the union of one or both length-two intervals starting at s,s+2. The support determines the set of starts: a pair identifies one, while four consecutive positions split uniquely into two pairs after the missing residue. Thus all sign-changing edges of the five-cycle share a vertex r.

Removing r leaves a connected path. On the other four residue classes the signs coincide as functions of the remaining CRT coordinates, since the order-five step preserves those coordinates. For each of primes 2 and 3 its assigned length-three pattern forces invariance of signs at two different residues (respectively 0 and 3, or 4 and 2). At least one lies on this path. Hence the common function is invariant under both prime shifts and already under order seven. It is constant, again a contradiction. This proves the period-six assertion.

The conclusion is about signs. The magnitudes of successive differences can still depend on the order-five coordinate.

## When the signs have least period six

**[written proof]** In the preceding no-tie case, if the signs have least period **exactly six**, h itself must have period six.

Suppose h varies under the order-five shift. Put δᵢ=hᵢ−hᵢ₊₁ and zᵢ=δᵢ₊₁/δᵢ. Then z varies under that shift, since otherwise the translates of δ are proportional, with a real factor of fifth power one. This would give invariance of δ and then of h by summing the differences around a cycle.

Every change of z under the step 42 gives a pair of length-three windows that are not positively affine equivalent. The five-block overlap test K(s,3) must therefore have a blocker. Neither 2 nor 3 can block: equality of q-differences at an interior pair in every five-block would imply q-invariance of signs there, and then everywhere by order-five sign invariance. This contradicts least sign period six. Thus 7 blocks every such pair.

In any nonconstant order-five orbit of z, at least two different edges change. For two distinct starting residues s,s′ the two corresponding kernels are spanned by length-three indicators starting respectively at residues {s,s+2} and {s′,s′+2} modulo five, with independent coefficients for all repetitions. The combined indicators are independent. Indeed any relation, with absent starts given coefficient zero, says three consecutive coefficients always sum to zero. The coefficients are then 3-periodic, and vanish on at least one full residue class modulo five, hence everywhere. The nonzero order-seven difference must therefore be supported on a **single common start residue** r, with a constant on each of its length-three intervals and zeros elsewhere. Any further changed edge must also contain this start. Consequently in each orbit of z the values away from residue r coincide, by connectivity of the path remaining after deletion of r.

First suppose some sign agrees with the sign three positions later. Each such class of edges modulo three gives two possible phases of three-blocks containing the edge internally. As before a generic sum-zero functional near that signed edge difference projects positively throughout and excludes order three. For every usable phase there must thus be a prime whose full difference is blockwise constant on the triples. A given prime can block only one phase, since constancy for two different phases forces constancy everywhere and a full shift difference sums to zero.

Prime 5 cannot do so. Otherwise δ could vary under the order-five shift only at the boundary edge class modulo three. On any orbit of these edges, δ at both neighboring edges is invariant under that shift. From zᵢ and zᵢ₋₁ it follows that δᵢ is constant along the orbit outside residue r, and also outside residue r+1, respectively. These constants agree on their overlap, forcing full invariance. This would make h invariant too. Prime 2 can block only if at most one class of signs differs from its opposite, since the order-two shift is 105, congruent to three modulo six. If just one class agrees, 7 alone cannot cover the two usable phases. If two or more agree, all three phases are usable and 2,7 cannot cover them. This is a contradiction.

Otherwise every sign is opposite to the one three steps later. Up to rotation the signs are +++---, since alternating signs have smaller period. For six-blocks starting at phases 0,1,3,4 the functional
```
x₀ − x₂ − x₃ + x₅
```
or its negative is strictly positive on all aligned h-blocks. It annihilates W for d=6, the subspace given by alternating opposite differences. As in the preceding Fourier argument, a generic choice in its annihilator descends unless a remaining prime difference lies in W blockwise.

The order-seven difference cannot do so even at one phase. Its rows consist of successive groups (a,a,a,0,0) with a varying between groups. Up to the choice of starting position the six-entry windows are
```
(a,a,a,0,0,b), (a,a,0,0,b,b), (a,0,0,b,b,b),
(0,0,b,b,b,0), (0,b,b,b,0,0).
```
In each case alternating opposite differences force every displayed entry to vanish. Thus order five would need to block at all four phases. Take a primitive sixth root ζ. For any row y of the order-five difference, the sums Sᵢ from the Fourier argument are zero at all starts in these phases. Consecutive such starts have distance one or two. For a distance of two, telescoping gives
```
0 = (yᵢ₊₆−yᵢ) + ζ (yᵢ₊₇−yᵢ₊₁).
```
Both real differences vanish since ζ is nonreal. The distance-one identity is immediate. Thus y has period six. Since the shift 42 is divisible by six, the order-five difference sums to five times itself around its orbit and also to zero. This contradicts variation of h and proves the assertion.

[Computational cross-check](../scripts/tied_kernels.py): exact modular elimination at n=210 verifies the small kernel intersection calculations above, including the cyclic boundaries. Full column rank modulo 1009 implies full rank over the rationals. The written arguments do not depend on these runs.
