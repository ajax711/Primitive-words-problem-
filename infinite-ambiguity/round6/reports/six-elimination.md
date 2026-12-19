# Excluding a first nonconstant row of least period six at 210

**[Written proof with a finite rank calculation]** Assume Q ∩ (ab*)ᵐ is context-free at every proper divisor m > 1 of 210. In the [flag criterion](flags.md) consider a flag beginning with a positive constant row. Let h be its first nonconstant row. If h has least period six and no adjacent ties, the flag fits a safe admissible basis, irrespective of all later rows.

Together with [tied-windows.md](tied-windows.md) this eliminates the **least sign period six** branch. The cyclic signs of hᵢ−hᵢ₊₁ in a failing flag without adjacent ties must therefore alternate or repeat with period three. Periods of the signs and periods of h are different conditions.

## Three families of projections

Use the block projection, cancellation and noncrossing lift proved in [descent.md](descent.md) and [tied-windows.md](tied-windows.md). Write δᵢ=hᵢ−hᵢ₊₁, numbering positions modulo six. A phase s means blocks start at s and every block length thereafter. Suppose the flag fails. We construct tests that must each be blocked by q=5 or q=7. A blocker means that **every** functional in the indicated linear space annihilates each aligned block of each row of
```
Y_q = X − shift_{210/q}(X).
```
These lists of tuples are nonzero by the definition of a flag. Indeed, absent such a blocker, choose a rational functional in the allowed open set avoiding all remaining prime periods and zero entries. Each period to avoid forbids a proper linear subspace. The internal comparisons below exclude the primes removed by the projection. All tests annihilate constants, so their strict signs on h survive regardless of later rows.

**W_s.** Use six-blocks and the span of
```
(1,0,−1,−1,0,1), (0,1,1,0,−1,−1).
```
This is the annihilator of the sum of the order-two and order-three invariant subspaces in six coordinates. If h is not annihilated by this span, every phase is usable. Choose a functional positive on the rotated h. The projected blocks stay positive under positive recombination, contradicting either period by summing residue totals. The span annihilates h exactly when h is a sum of a period-three and a period-two row.

**K_ij.** Suppose δᵢ and δᵢ₊₃ have opposite signs. In coordinates starting at i take the span of
```
(1,−1,−1,0,0,1), (0,0,1,1,−1,−1).
```
If this span does not annihilate the corresponding rotation of h, choose a generic functional positive there. Cut at i+j with j in {0,2,3,5}, rotating the coefficient lists left by j. Neither adjacent pair at i or i+3 straddles the cut. The two coefficients in each pair are negatives of each other. Cancel on these pairs first, then in the whole block. As in tied-windows.md the signs of both neighboring differences are preserved in every positive combination. Since 105 is three modulo six, this excludes order two. Each functional has zero sums on each parity, so positivity of the total excludes order three. This test is unchanged as a family by replacing i by i+3 and adjusting the cut.

Unavailability due to annihilating h means
```
δᵢ = −δᵢ₊₃ = hᵢ₊₂ − hᵢ₊₅.
```
This cannot happen for two distinct i modulo three: rotating to i=0,1, the equations give h₂=h₀, h₄=h₀, h₃=h₁ and h₅=h₁, contradicting least period six.

**T_s.** Use triples starting at phase s modulo three, with the full sum-zero space on a triple. A sufficient condition is a strict comparison in the same direction at the same two local positions in both triples of h. A neighborhood of the signed comparison is then positive on both. This excludes order three by the residue totals. Discard a phase if Y₂ is constant within each aligned triple in every row. At most one phase is discarded since two different phases force a globally constant difference, necessarily zero. Even one discarded phase requires that δᵢ and δᵢ₊₃ agree at both interior edge classes. For an undiscarded usable phase, a blocker q must have Y_q constant within all the triples. Equivalently, on six-blocks starting at s test the four differences on edges 0,1,3,4.

## The finite incompatibilities

In each row of the next table it is impossible to assign all the tests to two blockers. Subscripts are written inline, for example K03 means i=0,j=3. Rotation of the whole system preserves the conclusion.

|Tests|Size checked|All subsets of that size surviving the rank test|
|---|---:|---|
|W2 W5 K03 K05 K10 K12 K13 K15|4|W2 W5 K10 K15 / W2 W5 K12 K13 / K03 K05 K10 K12 / K10 K12 K13 K15|
|W5 T0 T1|2|none|
|K02 K05 T1 T2|2|K02 K05 / K02 T2 / K05 T2|

Here is a reproducible exact rank certificate. Use the field modulo 211. Every row of Y_q sums to zero over the 35 six-blocks separately at each offset because 210/q is divisible by six. Append these six sum equations to the integer equations of a proposed group of tests. To exclude a nonzero real solution it suffices to show full column rank modulo 211, since a nonzero maximal minor modulo 211 is nonzero over the integers.

The block shift is diagonalizable in this field: there are 35 distinct roots of z³⁵=1, and the sum equations exclude z=1. In mode z the coordinates at block b are zᵇ times a fixed six-vector. A row v at phase s reduces to the six entries
```
v[(l−s) mod 6] · (z if l<s else 1),     0 ≤ l < 6.
```
The factor z accounts for crossing into the next block. [scripts/six_modes.py](../scripts/six_modes.py) enumerates all subsets of the indicated size and retains a subset if some nontrivial mode has rank below six. It also checks that no retained subset can add another test or have a surviving complement. This is sufficient: the larger of two assigned groups has at least the checked size, and dropping equations cannot increase rank. Run `python3 scripts/six_modes.py` from round6. This is an exact finite calculation, not a Lean formalization.

## Exhaustion for least period six

First suppose W is usable. If all three opposite edge pairs have opposite signs, at least two K families are usable by the annihilation calculation. Rotate those two to indices 0,1 and apply the first table row. Otherwise each same-sign opposite pair makes two T phases positive by including that edge internally. If just one pair agrees in sign, the other two opposite signs preclude any discarded T phase. If two or more agree, all three phases are positive and at most one is discarded. In either case two usable T phases remain. Rotate them to 0,1 and apply the second row.

Finally suppose W annihilates h. Write
```
hᵢ = u_{i mod 3} + (−1)^i t.
```
Here t is nonzero and u is nonconstant by least period six. No T phase is discarded because the order-two difference on h alternates with nonzero amplitude. A triple starting at s is usable whenever uₛ differs from uₛ₊₂, by comparing its first and last entries. If all three phases work, two blockers cannot cover them: each can be constant on at most one phase. Otherwise rotate the missing phase to 1, so u₀=u₁≠u₂. The two interior edges of the triple starting at 1 must each have opposite signs to their translates by three, or that phase would work too. In particular K at i=1 is usable since δ₁+δ₄=2(u₁−u₂) is nonzero. After shifting the origin to 1 we have K at 0 and T at 1,2. The third table row finishes the proof.

**[Assessment]** The argument uses the periodicity of h to guarantee uniform signs in the repeated blocks. It does not settle the cases of least period two or three, the longer periods allowed by tied-windows.md, or adjacent ties in h.

## A shorter obstruction for period-three signs

**[written proof]** In fact the sign list cannot have period three either, even when h has a longer period. More generally, suppose that two distinct edge classes modulo three have a uniform strict direction within each class (the two directions need not agree). Then the flag fits.

Every phase of the triple partition contains at least one of those edges internally, so all three T tests are positive. Counting the order-two blocker as well, failure requires the three primes 2,5,7 to block distinct phases, since constancy on two phases forces a zero difference. In particular for each of the three primes q the support of Y_q meets **all three** residues modulo three. Indeed some aligned triple has a nonzero constant value in some row.

Now cut triples so a uniform edge is first. Use the functional (a,−a,b) with b positive. Cancel the first two positions before using the third. The winning endpoint preserves its strict comparison on every positive recombination. This alone excludes order three by the unequal residue totals, since shifting by 70 cycles the classes. The leading projection is positive, and a generic rational choice of a,b preserves all three remaining prime directions. Otherwise one Y_q would have to vanish on the third residue, impossible. Projection and lifting finish the proof.

Combining this with the previous period-six elimination and tied-windows.md, the **only remaining sign pattern without adjacent ties is strict alternation**. A constant sign is impossible by summing the differences around the circle. Alternation alone does not force the magnitudes or the entries of h to repeat every two positions.
