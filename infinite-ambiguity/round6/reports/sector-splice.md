# Keeping a strict comparison in smaller gaps while exchanging other sectors

**[written proof, unaudited]** We remove the peak-only support condition on the strict addition in [three-peak-splice.md §9](three-peak-splice.md) in a localization theorem. We can keep the smaller gaps responsible for strictness intact in both mixtures. The idea is to switch at **all** grammar cuts along a tree path, with alternating ownership of the pieces. One strict region then controls the normal everywhere except that region. Two different strict regions determine the whole line under the arithmetic condition below.

## 1. Statement

Use the generic near-square inputs with k fixed peak phases of three-peak-splice.md §9. The 2n cyclic gaps have lengths X=D(N(q,q)+z), with bounded integral z. Use the actual protected walk columns and a full large threshold small enough to include the selected peak columns T. Let F be the full set of large columns. Write f for the oriented antisymmetric normal of span F. We consider parses where its peak restriction is nonzero. Let H be the set of supported **peak positions** (including both antipodes), not all supported positions. Normalize f to agree with a chosen primitive integral vector on H.

The T graph contains a tree on H. Restricted to H its columns span the hyperplane perpendicular to f there. Further, any antisymmetric row nonnegative on T is proportional to f on the peaks, allowing zero or a negative scalar. These are precisely the conclusions of the threshold selection in three-peak-splice.md §9. They hold before any strict addition is assumed.

Call the open intervals between consecutive H positions sectors. Group a sector with its antipodal sector into a pair R. Coordinates of R exclude its boundary. There are |H|/2 pairs. Write F_R for the large columns incident with R. They are supported inside R ∪ H by §2 below. A witness for R is an actual independently addable protected column p incident with R and satisfying f·p>0. A strict column on H alone is already covered by the previous report.

For a positive integer L say that a witness permits correction up to index L if for some integer 1≤m≤L,

    m ℤ^H ⊆ lattice(T_H, F_R, p),

where T_H consists of the T columns supported on H. The lattice means integer linear combinations in the full coordinate space with ℤ^H extended by zeros. We prove that some finite m always works and give size-independent cases in §5. No requirement is placed on the size of the coefficients in those combinations.

For each fixed G,k,L the following conclusions hold **uniformly in n**, for the prescribed peak locations at that n.

* Parses with such a witness in R split into boundedly many classes. Within one class H and R agree, and the normalized normals agree at **every position outside R**. In particular with |R|≤2s each class spans at most 1+s dimensions.
* Parses with such witnesses in two distinct sector pairs have only boundedly many normal lines. No bound on either sector length or on the number of smaller supported positions is needed.
* If all paired large columns used in the correction have equal flank entries, index boundedness follows under the more precise conditions of §5, independently of the length of the paths through smaller gaps.

When |H|=2 there is just one sector pair, so the first conclusion adds no spatial control. We do not assume that two witnesses always exist.

## 2. Selecting one sector by a sequence of nested cuts

Choose a spanning tree on H from T. Each edge between gaps i<j comes from the unique marker chain spanning markers i+1 through j. Use the variable at the top of the chain, so the chain itself belongs to that subtree. The leaf intervals of these selected subtrees are laminar. They are distinct and their containment and sibling order depend only on their marker intervals.

For two neighboring H positions a,b in circular order take the unique tree path between them. The exclusive-or of the leaf interval indicators along that path equals the indicator of the linear marker interval between the smaller and larger endpoint. Indeed every edge indicator is the difference modulo two of the two prefix indicators at its endpoints. Use the complement if the requested sector wraps. Thus we can exchange just the marker block of that sector, including the marker after a through the marker preceding gap b, by switching between parses at every path cut.

More precisely suppose two parses have equal variables at corresponding tree cuts. Cut them at the path variables, regarding all nested cut sites as holes in their immediate enclosing pieces. The ordered hole lists agree because the marker intervals agree. Reassemble with alternating source across each cut, choosing the root source according to the wrap convention. This is a valid derivation. Its complement uses all remaining pieces. Chains remain intact. Every gap outside H comes wholly from the indicated source, since a boundary of a switched subtree cuts only gaps in H. In particular a column incident with a non-H position is owned by that position's source. No column can join different sectors off H, since the path separating one sector would put its endpoints in different pieces of the original tree. This also follows by applying the indicator identity to its two endpoints.

Only H can have split gaps. At each H position the new length differs from one original by a signed sum of changes of boundary offsets. Indeed each piece contributes the length between its two cuts in the gap, allowing the beginning and end of the gap as cuts. This holds even with multiple nested cuts in a single gap. The linear input starts at marker 1, so a wrapping exchange preserves that convention.

## 3. Propagation on an untouched sector pair

In F_R, each component away from H either attaches to H or is full rank on its own vertices. Otherwise it is a deficient component of the whole graph disconnected from the supported peaks. There is only one deficient component, by the noncrossing rank lemma. Consequently an assignment on H that extends to annihilate F_R determines all the entries on R uniquely. In particular, if a row agrees with t f on H and annihilates F_R, it agrees with t f throughout R.

Here is the useful stronger fact. Suppose g is antisymmetric, coincides with t f on H, and is nonnegative on the actual protected columns incident with R. Suppose g ranges over a fixed finite set for fixed n, so t is bounded as well. Then for sufficiently large N,

    g = t f on R.

Indeed h=g−t f vanishes on H and is antisymmetric. Restrict h to R and extend by zero. Its evaluation on X is bounded because R is closed under antipodes. This restricted row evaluates on columns meeting R exactly as h does, and ignores all other columns. On F_R it is nonnegative. To avoid any assumption about the sign on smaller columns, use the following budget. All actual columns have nonnegative f-cost by [parse-inequality.md §4](parse-inequality.md), and their total cost with multiplicities is bounded by f·X minus the bounded residual contribution. Thus on the columns meeting R the total g-cost is bounded, by adding back t times that bounded partial f-cost. Nonnegativity and finiteness force zero g-cost on every column of F_R. Now use uniqueness.

This argument uses the **original** gap vector of the source of R, even if the mixture has very different H lengths. In particular a strict witness in R that remains available forces t≥0. If t=0 it alone does not give a contradiction.

## 4. Complementary mixtures

Record H, its normalized signs and ratios, numerical T, the tree, and the chosen witness pair R by its sector indices. Record each tree cut variable and its two offsets modulo M=lcm(1,…,L). For each numerical T column keep one representative occurrence and its side of every tree cut. The number of records is bounded solely by G,k,L. No witness position in the smaller gaps is recorded. Require D divisible by M and by the projected minors needed for separation, as in three-peak-splice.md. All matrices for fixed n range over finite lists before D is chosen.

For two parses P and Q with the same record exchange a single open sector S outside R using §2. Use Y for the mixture with S from Q, the rest of the open sectors from P, and Y' for its complement. T survives in both. Each mixture keeps its own exterior source's entire R, including the witness and F_R. At H all discrepancies modulo D are divisible by M. Choose the integer representative of the needed correction on H in [0,D) at every position. By the index condition it is an integral combination of the available columns T_H, F_R and p. Reducing the coefficients modulo D makes them nonnegative and bounded and leaves a multiple of D in every gap after correction. In particular changes outside H in this repair are allowed multiples of D. The column additions are independent and preserve their own availability.

Apply the projected-minor separation argument to both corrected words. This gives nonzero antisymmetric rows g and g' from finite lists, nonnegative on the inherited columns and strictly positive on their respective words. Their peak restrictions are multiples of the recorded peak normal. In Y the coefficient t is nonnegative by §3 applied to P on R, and similarly for Y' using Q.

If t=0 then g·Y is bounded, since all discrepancies from the leading equal halves outside H are bounded. Hence g annihilates all inherited large columns by the bounded residual argument, using the original multipliers in the pieces and treating the bounded corrections as residual. Every open sector has all of its incident large columns inherited from a single source. The uniqueness argument of §3 on each individual sector now gives g=0, impossible. The same applies to g'.

Normalize both positive coefficients to one. The rows now agree on H. Their two evaluations sum to O(1), since the H errors from the two complementary assemblies cancel up to bounded corrections, and all other coordinates are within O(1) of their common equal-half background. Thus both evaluations are bounded. Both rows annihilate all inherited large columns. In Y, uniqueness forces g to agree with Q's normal on S and P's on the opposite sector. Antisymmetry therefore makes those two original normals agree on S as well. Repeat for every S outside R. This proves localization.

With two witnesses in distinct pairs, retain the two records. Their two exceptional sets are disjoint, hence all coordinates agree. This proves the claimed bound on lines.

## 5. Arithmetic of the correction

On R ∪ H the columns T_H and F_R have just one independent annihilator. Indeed T_H fixes the row on H up to scale, and §3 determines the rest. The strict p makes this matrix full rank. A nonsingular square minor therefore gives a finite m by the adjugate formula. This alone does not make the bound independent of n.

Here is a useful sufficient condition. Suppose all paired columns of F_R have equal flank entries. The T_H columns may have **arbitrary** allowed ratios. Divide each equal pair by its common entry and each singleton by its entry. Write B=lcm(1,…,K) for the common entry bound K of the protected columns. Every normalized column times B is available in the integer lattice.

In each component of the normalized F_R touching H, along a simple path to the first H vertex one can replace any unit vector at a smaller position by a signed unit vector at that H vertex modulo the normalized lattice. This uses the alternating sum along the path. In a component not touching H there is a singleton or an odd cycle by full rank, so twice any unit vector lies in the normalized lattice. Thus for some integer vector v supported on H with ℓ¹ norm at most 4K,

    2B p − B v ∈ lattice(F_R).

The vector Bv has strictly positive cost, so T_H together with Bv spans the H space and is in the correction lattice. Its nonsingular minors are bounded solely in terms of G,k. This gives the required uniform L, even when R contains arbitrarily many filler positions. It is enough to have a subcollection of F_R for which the displayed elimination of p works. In particular one only needs paths for the endpoints of p, with a way of killing twice a unit in any unattached component used. Alternatively, boundedly many columns of arbitrary ratios sufficing for the elimination give a uniform bound by the same finite-minor argument on the affected coordinates.

### A bound from the coefficients of the normal

Even unequal flank ratios are harmless for the index when the witness is supported on nonzero coefficients and the primitive integral normal has bounded maximum absolute entry A. Follow a simple path from each non-H endpoint of p to its first H vertex, using F_R. Such a path exists since the full supported component is connected and a path cannot leave the sector without meeting H. Along an edge u eᵢ + v eⱼ the vector

    eᵢ/fᵢ − eⱼ/fⱼ = (u eᵢ + v eⱼ)/(u fᵢ)

telescopes, since u fᵢ + v fⱼ = 0. Multiplication by lcm(1,…,KA) clears **all** edge denominators simultaneously regardless of path length. Thus a bounded positive multiple of p is congruent modulo the lattice to a bounded integral vector supported on H, of strictly positive cost. Together with T_H this again supplies bounded index. The same proof needs bounds only on the visited coefficients in a common integral scaling. No bound on general primitive normals is asserted.

### Why bounded column entries alone are insufficient

Consider n=r+1, H={0,n}, one large diameter e₀+eₙ, and on each half the r edges 2eᵢ+eᵢ₊₁ starting at the peak and continuing to the last position in that half. This noncrossing tree has normal fᵢ=(−2)^i for 0≤i<n and fᵢ₊ₙ=−fᵢ. Add a strict singleton p at the positive one of the two final positions. Every integral combination has f-value divisible by 2^r, so any m in §1 must be divisible by 2^r. Conversely the chain relations reduce p to 2^r e₀ modulo the large columns, using the diameter to change halves. Thus the least m is exactly 2^r.

The example is compatible with a generic repeated leading vector: assign identical positive multipliers in the two halves, and give the diameter a much larger multiplier. On one half the map from the diameter and chain multipliers to gap lengths is triangular with diagonal one, so these leading vectors contain an open set. This example concerns the lattice of the displayed columns. It does not claim that a single sound grammar realizes them for every r.

## 6. What remains

The argument permits a single exceptional antipodal pair of sectors. Both witnesses in that pair, even very far apart, might be separated by every available switch that tests this last pair. With unequal ratios on long paths the index estimate can also depend on the input. Finally a normal can vanish at all selected peaks. These are reasons the argument does not prove that Q is outside the context-free languages.

**[computational]** [check_sector_splice.py](../scripts/check_sector_splice.py) verifies the interval parity selection 63,704 times on 8,038 noncrossing trees with 2, 4, 6 and 8 supported peak positions. It checks the index example for r=1,…,64. These tests do not verify the grammar or separation argument.
