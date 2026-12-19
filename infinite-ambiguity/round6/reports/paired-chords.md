# Resolving alternating signs at 210 markers

**[Written proof with a finite case split]** Assume Q ∩ (ab*)ᵐ is context-free at every proper divisor m>1 of 210. Every primitive flag of length 210 with a positive constant leading row and strictly alternating lexicographic signs of Xᵢ−Xᵢ₊₁ fits a safe admissible basis.

Combined with [alternating.md](alternating.md), this shows that in any failing flag at 210, the **first nonconstant row must contain equal cyclic neighbors**. This concerns that row, not necessarily equality of the full coordinate tuples.

## The two failures imply a symmetry

All positions are cyclic modulo N=210. Write Dₚ X for X minus its shift by N/p. Partition into pairs starting at even positions. Their signed differences, with sign chosen to make all positive, exclude order two by summing over the pairs: an order-two period swaps parity and equalizes the totals. If the list of differences is primitive, fit it by the hypothesis at 105 and lift as in [descent.md](descent.md). Explicitly, in each pair record the smaller lexicographic entry on the column (1,1) and lift the outer columns to the winning endpoints in their original order. This preserves the differences and cannot introduce crossings. A remaining prime period would induce the corresponding outer period. The odd-start pairing works identically.

Thus in a failing flag there are odd primes p,q dividing N with Dₚ X constant within every even-start pair and D_q X constant within every odd-start pair. They are distinct: a common difference constant in both pairings would be globally constant, hence zero by summing around its shift orbit. Since odd-prime steps are even and differences commute,
```
D_q Dₚ X = Dₚ D_q X
```
is constant within both pairings. It too sums to zero and therefore vanishes. It follows that **every p-mismatch can be translated by any multiple of N/q**, and vice versa. A p-mismatch is also present at both positions of its even-start pair, and a q-mismatch at both positions of its odd-start pair.

## Three disjoint comparisons

Let r be the remaining odd prime. Fix any r-mismatch at generator step N/r. Rotate its first position to zero. If this interchanges the pair phases, also exchange p and q. With sorted endpoints the r-chord is now Z=(0,N/r).

Choose a p-mismatch and use its even pair start. Translate modulo N/q to obtain an even representative a in [0,N/q). Likewise choose an odd representative b in [0,N/p) from a q-mismatch. All the chords in the following families join unequal tuples:
```
A = { {i,i+N/p} : i=a+j(N/q)+d,  0≤j<q, d=0,1 },
B = { {i,i+N/q} : i=b+j(N/p)+d,  0≤j<p, d=0,1 }.
```
The indices are reduced modulo N. For every choice of these data there exists a chord from each family such that together with Z they are disjoint in endpoints and noncrossing. Here is the full finite case count from [scripts/paired_chords.py](../scripts/paired_chords.py). It discards chords meeting or crossing Z, then counts all compatible pairs from the remaining two lists. On sorted endpoints the excluded strict orders are a<c<b<d and c<a<d<b for chords (a,b),(c,d).

|p|q|r|Choices of a,b|Minimum number of compatible pairs|
|---|---|---|---:|---:|
|3|5|7|735|4|
|3|7|5|525|4|
|5|3|7|735|4|
|5|7|3|315|20|
|7|3|5|525|4|
|7|5|3|315|20|

The 3,150 cases cover all possibilities regardless of the values, number of rows or coincidences among other entries. This is a finite geometric calculation, not enumeration of binary words.

## Completing the basis

Select an edge (i,i+1) and its translate by 105 avoiding the six used positions. At most 24 starting indices are forbidden. These two new chords cannot cross any chord because they join consecutive positions on the circle. Their comparison signs are opposite, ruling out order two. The three earlier comparisons rule out orders p,q,r.

For each of the five disjoint chords put a column of ones at its endpoints and a unit column at the larger endpoint. On unused positions put unit columns. Each two-position block is invertible, and the supports are noncrossing. The coefficients are lex-positive: the smaller entry is positive by the leading row and the difference is positive by choice. All positive real combinations preserve the five strict inequalities. This constructs a safe admissible basis directly, contradicting failure.

**[Assessment]** This last argument requires only strict alternation in the full flag and the outer result at 105. The deduction about the first nonconstant row additionally uses the earlier reductions under the proper-divisor hypothesis. Adjacent ties can break the alternation argument, and no implication for unrestricted Q is asserted.

## A condition that also handles adjacent ties

**[written proof]** Let S be the list of the three possible signs of the **full lexicographic differences** Xᵢ−Xᵢ₊₁. Suppose the leading row is positive. A failing flag at 210 cannot have S primitive, nor can the only prime direction preserving S be an odd prime q. No proper-divisor assumption is needed for this particular assertion.

For primitive S, use [independent.md](independent.md) to choose nonneighboring witness sites in the sign list. At each site preserve the sign by the adjacent two-coordinate construction above. In case of equality use only the shared column, with no unit column there. Different signs in a prime orbit exclude that prime period even when one sign is zero.

In the second case S consists of q copies of a primitive list of length d=210/q. This length has three prime divisors. Choose nonneighboring sign witnesses modulo d. Fix an unequal q-pair in the actual flag, at positions k and k+d. These occupy the same residue modulo d. Each selected sign site i modulo d can be lifted to an adjacent pair starting at i+td avoiding both positions: at most two of the q lifts are forbidden. For two sites witnessing prime p on the quotient we must also ensure the starts differ by a multiple of 210/p, rather than merely d/p. To do so, translate **all** selected sites by the same multiple of 210/q after choosing the unique lifts congruent to zero modulo q. The congruences are compatible by CRT, and the p-witness differences are then multiples of qd/p. At most one selected adjacent pair can meet the residue of k modulo d, by nonadjacency. Thus at most two common translations are forbidden and q≥3 suffices. The resulting adjacent pairs are disjoint, avoid the q-chord endpoints and cannot cross it. The same columns preserve the q-mismatch and all selected signs, giving a safe fit.

Consequently any remaining failure with a positive leading row requires the sign list to be invariant under the half-turn or under at least two distinct odd-prime directions. This constraint concerns the full tuple signs, whereas the no-tie reduction concerns only the first nonconstant row.
