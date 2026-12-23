# Forced opposite gaps and splicing two complete parses

**[written proof]** Assume G is a fixed binary CNF grammar inside Q. We use [parse-inequality.md](parse-inequality.md) with its generic near-square inputs, notation and chain decomposition. No restriction on ambiguity is used.

For each n≥2 choose q with very widely separated coordinates, in **any prescribed order of size**. On the inputs
```
                   x = D (N(q,q) + z),    ||z||∞ ≤ B,
```
every parse must directly connect two opposite gaps by a chain of the marker tree. This also applies to perturbations z supported away from the largest gap. At the chain, equal growth of the two gaps is possible. If unequal growth is possible anywhere on it, splicing gives a uniform bound, independent of n, on the number of oriented inequalities at that particular opposite pair.

Consequently, if L(G)=Q, for some constant C depending only on G, at least one of the following must hold at each n, for sufficiently large B and then N:

* At least n/(2C) distinct opposite pairs occur as these direct comparisons across the parses.
* At least n/2 distinct oriented inequalities occur **only** with direct comparison chains on which every b-only loop grows both gaps equally.

The alternatives need not be exclusive. Section 4 explains why unequal growth matters.

## 1. Forcing a diameter

Index gaps cyclically, using 1,…,2n for the linear order. Let K bound the entries of the finite simple-cycle and unary progression columns from the earlier proof. Choose the integer q so that each coordinate exceeds 4K times the sum of all smaller coordinates. This is an open condition before clearing denominators. In addition to the earlier genericity exclusions we impose finitely many more in §2. For each variable A admitting a loop
```
                      A ⇒* b^u A b^v,       u ≠ v,
```
choose one such witness and put w_A=u−v. Require D also divisible by every |w_A|. This does not affect the earlier proof. Either flank is allowed to be empty.

For a parse let f be its primitive integral oriented normal and F its active columns. Choose k∈{1,…,n} with maximal qₖ among the nonzero coordinates of f in the first half. Antisymmetry puts k+n in the support too. Consider the contributions to gap k. The bounded residual walk contributes O(1). The columns with positive f-value contribute O(1) for fixed n,D,B, since their multipliers are bounded by the signed budget D f·z−f·b, where b is the residual vector. A zero-value column contributing to k must join it to another supported vertex of opposite sign. Unless that vertex is k+n, its total contribution at k is bounded, after summing over all such columns, by
```
                  2K DN Σ_{qⱼ<qₖ} qⱼ + O(1).
```
Indeed each unit spent at the other endpoint buys at most K at k. This bound is less than half the leading length. Hence the pair k,k+n receives order N copies of a bounded column. That column must have equal entries by antisymmetry. As in §6 of the earlier proof, the original chain contains linearly many actual bounded equal-growth loops. One can decrease the active threshold η in the earlier proof so the column belongs to F.

A column on this pair can arise only on the chain spanning precisely markers k+1,…,k+n. Two different diameters would cross, so no other opposite pair can carry a two-sided column in this parse. In particular with z=eᵢ and qᵢ largest, k=i and the direct comparison is at the defect itself. This strengthens the odd-path conclusion for this choice of sizes.

## 2. What is measured at a cut

At any variable A on this chain, write the subtree yield as
```
           b^l a b^{Y₁} a ⋯ a b^{Y_{n−1}} a b^r ,
```
where Yⱼ=x_{k+j}. Write d=l−r. The rest of the derivation supplies the exterior difference e=(xₖ−l)−(x_{k+n}−r). Thus d+e=xₖ−x_{k+n}. Divide the coefficients by fₖ, which may have either sign, and set hⱼ=f_{k+j}/fₖ for 1≤j<n. Then
```
                   d = −DN Σⱼ hⱼ q_{(k+j) mod n} + O(1),             (1)
```
where residue zero denotes n. The constant may depend on n,q,D,B but is uniform over all parses and all positions on the chain.

To see this, split the chain at that occurrence. Decompose the walks on the subtree side by erasing simple cycles and keeping bounded simple paths. Do the same on the exterior side, counting all steps of all chains once. Splitting one chain adds at most one extra bounded path. Every cycle or progression used has nonnegative f-value by the original parse record, including those on either part of the split chain. The sum of both sides is D f·z, and each side is bounded below by the negative of a fixed constant from its bounded paths. Hence each side is bounded above too. The inner value divided by fₖ is d+Σ hⱼYⱼ, proving (1).

For fixed k the vector h determines the entire normal up to scalar. For each k exclude equalities between the right-hand leading linear forms in (1) for distinct possible h. There are finitely many rational forms by the finite-column construction, and the coordinates used in the sum are all distinct. These exclusions therefore remove only proper hyperplanes. At fixed k two distinct h now force differences d separated by order N.

## 3. The splice

Suppose A occurs on this chain and has a chosen unequal-growth witness. Then fₖ w_A>0 by the detour inequality. Thus the sign of fₖ is fixed for this A. Put
```
                        C = max(1, Σ_A |w_A|)
```
over variables with such a witness. We show that at fixed k, at most C distinct oriented normals can have a parse visiting one of these variables on the chain.

First choose one parse per such normal with z=sign(fₖ)eₖ. This is allowed by the same-record realization in parse-inequality.md §5: its construction preserves the protected visited vertices on every chain, not just the list of available directions. We take B≥1. For each parse choose one witnessing A on the chain and record A and d modulo |w_A|.

If two different normals have the same record, their h differ, since the sign of fₖ is fixed. Their off-anchor gaps are identical and (1) separates their d values. Write σ=sign(w_A). Use the inner subtree from the parse of smaller σd and the exterior from that of larger σd. This is a legitimate substitution at A. All gaps except k,k+n agree with the repeated leading list. The signed difference at the opposite pair is
```
                  D − |d₁−d₂| < 0
```
for N sufficiently large. It is divisible by |w_A|. Repeating the chosen witness at the splice adds |w_A| to the signed difference each time. Reaching zero makes the full word a square, contradicting soundness. This proves the bound, including across different marker trees.

If G generates Q, choose B large enough that the realized normals span the n-dimensional antisymmetric space. More explicitly, for every nonspanning subset of the finite universe of candidate normals choose a nonzero integral half-difference orthogonal to that subset, and include all these witnesses as first-half perturbations in the box. If the realized set failed to span, one witness would be primitive yet uncovered. Thus there are at least n distinct normals. Fewer than n/(2C) diameters account for fewer than n/2 normals with any unequal-growth realization, giving the stated alternative.

**One input suffices at half the bounds.** Enlarge B to include a perturbation z off all candidate normal hyperplanes and its negative. Both give primitive words. Each of the n or more normals above is positive on one of these two perturbations. The same-record construction realizes at least n/2 distinct normals on one word. Thus a single input has either at least n/(4C) distinct diameters across its parses or at least n/4 distinct normals with only equal-growth realizations. This uses the preservation of the actual visited variables when changing z, so the bound from the splice applies to all these parses.

## 4. A limitation of the splice for equal growth

**[written proof]** For each fixed power of two n≥2, a sound grammar can have n−1 different oriented normals at **one** diameter and **one** common variable. This family depends on n. It explains a difficulty with trying to remove the witness from §3.

Use 2n markers and the gap list
```
                       (t+d, Y, t+e, Z),
```
where t≥1, Y,Z have n−1 positive entries each, and Sⱼ denotes the sum of the first j entries, including S₀=0. Allow independently
```
         Sⱼ(Y) < d < Sⱼ₊₁(Y)   for some 0≤j≤n−2,
         e = Sᵢ(Z)              for some 0≤i≤n−1.
```
If the word is a power it is a square because 2n is a power of two and each copy starts at a marker. A square would require Y=Z and d=e, impossible since the prefix sums strictly increase.

For fixed n these choices are context-free. After the first a use A generating b^t I b^t by equal wrapping, then concatenate the exterior b^e followed by the n−1 marked Z gaps. Here I is b^d followed by the n−1 marked Y gaps and a final a. A stack counts d down across j complete gaps and a nonempty proper prefix of the next, then ignores the remaining b's while checking the marker count. The exterior checks an exact prefix sum in the same manner. Use separate variables for both languages. In I split off the final a by a binary rule before recognizing the rest, so its prefix-counting recursion cannot itself span all n inner markers. The only recursion along the diameter is equal wrapping. Binarization with fresh variables keeps this property.

Take k=1 with q₁ dominant, z=e₁, Y=Z=DN(q₂,…,qₙ). For every 0≤j≤n−2 set e=Sⱼ(Z), d=e+D and t=DNq₁−e. All choices work for large N. At the common variable just inside the wrapping (the base of the recursion), d has leading form Sⱼ(Y). Choose q generically as in §2, also excluding collisions with these prefix forms. Equation (1) then forces h to be −1 on the first j positions and zero elsewhere. The sign of f₁ is positive. Thus these are n−1 distinct normals. The mixed choices are all sound: a substitution can put d on either side of e but cannot turn a strict interior prefix into a complete prefix, and equal wrapping leaves d−e unchanged.

This is a fixed-count example. It does not show how to exclude odd powers with unbounded marker counts, or how one grammar could realize the required alternatives for every input.

**[computational]** [check_diameter_splice.py](../scripts/check_diameter_splice.py) enumerates entries of Y,Z from 1 through 3, both t=1,2 and all permitted d,e. All 36 configurations for n=2 and 17,496 for n=4 gave primitive binary words. Dropping the power-of-two condition allows a cube already at n=3: take t=2, d=1, e=0, Y=(2,3), Z=(3,2). The gaps are (3,2) repeated three times.
