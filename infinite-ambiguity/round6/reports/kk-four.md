# Up to four distinct prime factors

**[Written proof]** For each fixed n ≥ 1 with at most four distinct prime factors, Q ∩ (ab*)ⁿ is context-free. The first possible exceptional count is therefore at least 2310. Each n has its own language. No closure under an infinite union is asserted.

We extend the [210 proof](kk210.md), using its section numbers below. A power in this slice has each copy starting at a marker, so the exact test is primitivity of the list of gap lengths, including zero gaps. For n=1 the whole slice qualifies.

## Reduction and unchanged arguments

Write h for the product of the distinct primes of n>1. A primitive flag on n positions groups into h blocks of size n/h. For each p dividing h, two blocks h/p apart differ in some row, since this is precisely shift n/p. Choose a common strictly positive rational linear functional on the blocks avoiding the finitely many hyperplanes of these differences. The projected flag is primitive. A safe fit there lifts by [descent.md, projection and reconstruction](descent.md) with no cancellations. In detail the positive masses subdivide each outer demand in reverse cyclic neighbor order and match its ends in opposite orders. Every outer column occurs, so any period n/p would project to a forbidden period h/p. As in §1 one can append ones and then drop them. Thus it suffices to induct on squarefree counts.

Use §§1–3 unchanged with the following bounds. The two-prime base covers arbitrary primes. In §3 when d=6 with two hidden primes, m≥35. For a single visible odd prime and many phases, a pair of different signs also lifts by choosing one common residue modulo m. Its two edges are disjoint because m>1, and each forbidden vertex rules out at most two phases. For d with at least two primes and d≠6 the nonneighboring witness argument applies as written.

Section 6 applies verbatim because an odd product of two or three distinct primes is at least 15, greater than the union bound of twelve, and correcting two forced directions leaves at most one. For §5 with both hidden primes odd the only numerical inequality is 2⌈r/p⌉<r for odd primes r>p≥3. Indeed 2⌈r/3⌉≤2(r+2)/3<r for r≥5. The separate-layer diameter argument there also works for every odd prime. It remains to justify the following three replacements.

## Section 4, d an odd prime

The distinct-blocker count leaves only d=3 and three hidden primes u<v<w. The commuting differences give translations of each generator mismatch by the other two directions. Normalize the circle to circumference one. Fix the u-chord of length 1/u and divide its complementary arc into two open intervals of length (1−1/u)/2 ≥ 1/4.

If u≥5 then v≥7 and w≥11. Place the v-chord strictly inside the first interval and the w-chord strictly inside the second. This works since 1/v+1/(uw) and 1/w+1/(uv) are both below 1/4, the second term in each sum being the spacing of available starts. If u=2, instead use the two open semicircles bounded by the diameter. Now v≥5 and w≥7, and both sums are below 1/2. In either case m≥70 and at most twelve phases are excluded for lifting the two signs.

## Section 4, d=2

With two hidden primes the original four-translate exclusion applies. With three, write p<q for the two blockers and r for the remaining odd prime. By [paired-chords.md](paired-chords.md) the p-chord can be translated by steps 1/q and the q-chord by steps 1/p, independently. Fix the r-chord from 0 to 1/r.

* If p≥5, at most 2⌈q/p⌉<q closed p-arcs contain an r-endpoint, by counting translated starts in intervals of length 1/p. Choose one avoiding both. Now each of the four endpoints belongs to at most one translated closed q-arc since 1/q<1/p. At least one of the p choices avoids all four.
* If p=3 and 1/r+1/q<1/3, put the p-start strictly between 1/r−1/3 and 0. The interval is longer than 1/q. This nests the r-arc strictly inside the p-arc. The complementary open arc of length 2/3 contains a full q-arc since 1/q+1/3<2/3.
* Otherwise p=3 and {q,r}={5,7}, since 1/5+1/11<1/3. This is exactly the finite 210 case in paired-chords.md.

The disjoint chords leave a sign witness for the half-turn. Each used vertex spoils at most two starts modulo n/2 for antipodally paired adjacent comparisons. For two hidden primes n/2≥15>8 and for three n/2≥105>12.

## Section 5, a pair of neighboring layers

Let the hidden orders be 2 and an odd prime L. For L=3,5 use the audited [twin check](../scripts/twin.py). Assume L≥7. In the two layers of §5 one direction has the same equality relation on corresponding lines in both layers by duplication. The other varies in at least one layer. Hence we can call the layers A,B so that A has an unequal diameter and B has a nonconstant L-line. Index each layer by slots modulo 2L, in cyclic order A₀,B₀,A₁,B₁,… . Diameters add L slots and L-lines are the parity classes.

Suppose every unequal A-diameter crosses every unequal B-line chord. A generator mismatch in B spans two slots and has just two A-points in its short arc. Hence **at most two** A-diameters are unequal.

Fix one unequal A-diameter. It separates the B-slots into two runs of length L. Within either run, all B-values of a given slot parity coincide, since otherwise their chord misses the diameter. The opposite run is the translate by L. Pairing slots across runs by this translation, each parity group in the first run gives at least ⌊L/2⌋ corresponding diameters.

* If the duplicated direction is order two, B has an unequal diameter. Its entire parity group of diameters is unequal by constancy at both ends. Duplication gives at least ⌊L/2⌋ unequal A-diameters.
* If the duplicated direction is order L, the same within-run parity equalities hold in A on the **same slot sets**. Thus the group containing the chosen unequal A-diameter consists entirely of unequal A-diameters.

Both contradict the upper bound of two. This gives the two disjoint noncrossing chords and completes the induction.
