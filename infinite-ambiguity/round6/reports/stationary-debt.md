# Removing the signed arithmetic at stationary boundaries

**[written proof, unaudited]** We strengthen [robust-cone.md](robust-cone.md) for the actual near-square shapes. One high-degree gap can cause arbitrarily many exceptional cut records in that theorem. Here we count such a gap only once. The proof pays for stationary drift by choosing the number of copies after computing an integer modulus on a single context.

## 1. Statement

Use the shape c+Pu with signed integral zero of the divisible near-square application, including full row rank of P and the rank m−1 sublist M with antisymmetric normal f. Use the simultaneous box hypothesis of robust-cone §1 at radius α, with exceptional gaps E. Fix H≥1.

Take any signed zero assignment and any set of H scalar values. Count a gap in J if at some cut **at that gap** its signed partial total lies outside the set. Then for all sufficiently large m,

    |E| + |J| ≥ β(G,α,H) m.

For example, for each fixed bound B either linearly many coordinates must be fixed in the simultaneous box, or in every signed solution linearly many distinct gaps have some partial sum of absolute value above B. This is stronger than counting exceptional cuts in a tree with long stationary boundaries.

## 2. Choice of context

Mark the introducing nodes for E and J, then use the unmarked parts and chains of [turning-paths.md §2](turning-paths.md). As there distinguish the at most four ports of the part at all cuts, so any moving boundary in an equal pair of records is internal to the unmarked part. Partition candidates by port labels before requiring signed equality. A boundary always at the same port may have unrestricted signed values. On every other moving boundary retain the signed partial total from the H values.

Carry out [robust-cone.md §§2–4](robust-cone.md), restricting to a size range of width less than n/4, m=2n. For two moving boundaries both signed values agree. The previous proof applies. With a stationary boundary ignore its signed value altogether, retaining its real bin as before. The absent gap needs no arithmetic. For a real stationary gap h we use **three** equal candidate cuts within the good window of robust-cone §3. They exist if the chain is sufficiently long. Below we choose which two to use. The real argument of robust-cone §§4–6 works for any pair, including arbitrarily large numbers of insertions s along a progression s≡0 modulo a fixed integer, provided the large orbit prime p avoids its factors.

## 3. A one-coordinate relation

Write A for the columns in the good window after removing all those touching h. For any context between the three cuts, an annihilator of its local A columns vanishing on both moving ends is zero on all internal sites. Otherwise extend by zero in the window, contradicting (1) of robust-cone §3. The stationary site is omitted. Hence the internal labels are determined linearly by the two moving end values, which belong to a rational subspace of dimension at most two.

For at least one of the two consecutive pairs this subspace has dimension at most one. Otherwise label the common moving end by one and the extreme moving ends by zero. The two solutions combine, contradicting the same internal uniqueness on their union. Fix this context D, and write l for its positive marker increment. In the increasing circular order of its single repeated flank the end relation is either zero, supported on one coordinate, or

    x_right = A₀ x_left,    A₀=C/D₀≠0 rational in lowest terms, D₀>0.

Here left and right refer to the order in the gap list even for a right flank.

There is an integer L>0 depending on this **already chosen** context with the following property. For any row g over ℚ/ℤ annihilating the copied columns, w=Lg is zero in the repeated region except within a bounded distance of its ends in the first two cases. In the last case

    D₀ w_{i+l}=C wᵢ

throughout that region away from its ends. To see this, work first over ℚ on two consecutive copies glued at the moving site. In the coordinate-axis case the common site is forced to zero, so on three copies the middle copy has two zero ends and vanishes. In the graph case uniqueness implies proportionality by A₀ at every corresponding site. Each resulting integral equation on two or three copies belongs to the rational span of the local columns by linear algebra. Clear all denominators at once. The integer combinations give the asserted identities on w without dividing in a torsion group. No uniform bound on L is needed.

## 4. A modulus for every character

Take s divisible by 2L, p a sufficiently large prime avoiding 2Ll, and s arbitrarily large in that progression with p dividing m+sl. Write t=(m+sl)/p. Suppose g annihilates all enlarged P columns and sums to zero over the orbits of size p. The row w=Lg has the same properties. In the first two cases its support lies in a fixed-size circular interval, so it is zero by reduction modulo t. In the last case the discrepancy in the displayed recurrence is supported in such an interval, so the recurrence holds everywhere.

If w is nonzero reduce a multiple to a nonzero row over a field of prime order q. The prime q may be forced above any fixed bound chosen before p. Indeed C and D₀ are units modulo q or the recurrence forces the zero row. The sequence then has period l(q−1), and for bounded q taking p>l(q+1) forces period dividing t and a nonzero orbit sum. These are the arguments of contracting-spine §5.

On one context the left kernel on all its sites has dimension one over ℚ, generated by the row with first entry one and last entry A₀. Take q above all primes spoiling this rank or the nonzero entries of that row. Thus the enlarged field row has nonzero seam values. A zero there propagates to all copies by the recurrence on moving ends, then to their interiors by uniqueness and everywhere by the global shift.

If |A₀|≠1 apply the single-seam case of [branching-contraction.md §5](branching-contraction.md), choosing the lower bound on q to exclude divisors of C^m−D₀^m. This step allows zero entries at interior sites. In brief, an active full-rank component would have to contain the split gap and lie between consecutive supported sites of f. Its antipodal interval would be zero, hence shorter than l. Outside the first interval the field row is proportional to f. Without an active full-rank component the multipliers on the split deficient component cancel across the seam, leaving at most one transition. In both cases the recurrence holds for f outside fewer than 2l consecutive starts, hence everywhere by antisymmetry, a contradiction.

If A₀=1 or −1, the seam copies already agree since s is even. The field row on the retained original sites therefore annihilates the original P, a contradiction for q preserving its full rank. This step also handles q=p, where division by an orbit size would be invalid.

It follows that Lg=0 in all cases.

## 5. Paying for the stationary gap

Copy the original signed assignment, including all columns touching h. The equality at the moving boundary makes the residual zero off h. At h it is s times the signed contribution of the context, an integer multiple of L. Thus every character in §4 kills this residual. The positive quotient argument of robust-cone §6 already gives full rank modulo the orbit space. As in contracting-spine §6 the lattice generated by the enlarged columns and orbit indicators contains the residual by character separation. This supplies a signed integral assignment with output constant on each orbit. Add the positive assignment from robust-cone §6 after clearing denominators to get an accepted power.

This proves bounded unmarked parts and the claimed linear bound by counting. The modulus can be chosen late because only the stationary drift is multiplied by s. Drift at a moving boundary can be distributed over many distinct sites, and the same divisibility argument need not work there.

**Open issue.** Many gaps could still have large signed partial totals, or simultaneous positive changes might require fixing many gaps. The conclusion does not exclude arbitrary grammars.

**[computational]** [check_stationary_debt.py](../scripts/check_stationary_debt.py) checks 28,837 torsion solutions on three-copy examples and 1,900 progression choices. It does not check the general character argument.
