# A uniform bound on one-sided chains with varying integral ratios

**[written proof, unaudited]** We solve both extension problems in [boundary-recurrence.md](boundary-recurrence.md) for a class of one-sided contexts. The positive target is allowed to change on a whole orbit. The signed target is obtained in the orbit quotient, without solving for signed zero on the enlarged shape. The argument uses the original antisymmetric normal even though the enlarged shape need not have one.

## 1. Statement

Use the divisible near-square inputs and the protected shape c+Pu of [local-rank-pump.md §7](local-rank-pump.md), with m=2n gaps, for sufficiently large N at fixed m. We need the following properties only.

* There is a signed integral solution c+Pz=0. There is a sublist F with Fy=1 strictly positively.
* A sublist M of P has rank m−1 with a nonzero antisymmetric normal f. Its pair edges are noncrossing in circular gap order. Thus exactly one component is deficient, supporting f everywhere on that component and nowhere else. Indeed a row value propagates uniquely along each pair edge, and a singleton forces zero.

Consider a descending path where each step sheds one marker leaf on the left and descends right. Ignore a possible first step involving the missing gap zero. For each shed leaf between gaps i and i+1 require only that its local P list contains a column (dᵢvᵢ,vᵢ) with dᵢ an integer at least two and vᵢ a positive integer.

Then the number of consecutive such steps is bounded in terms of G alone. The dᵢ can change at every step. No matching of positive partial totals is assumed. The selected columns need not belong to F or M. Singletons are allowed. There is a reflected version with left and right exchanged, keeping the fictitious gap out of the selected leaves.

## 2. Selecting and inserting a context

Let K bound entries, L=lcm(1,…,K). At each cut retain the grammar interface and the two boundary partial totals inside the subtree for c+Pz modulo L. There are at most H such records for a fixed grammar. Among H+1 consecutive cuts after shedding leaves, two agree. The intervening context sheds l leaves, 1≤l≤H. We may assume n>H, since smaller trees already have bounded size.

Insert s extra copies immediately above the hole, after the original context. This splits a single gap, called the seam, into two ends joined by sl successive selected edges. The right boundary stays fixed. All original columns are retained, with seam incidences assigned to the side where they occurred. All choices of nonnegative integral coefficients remain grammatical. With signed z copied as well, the resulting vector of bases plus contributions is divisible by L at every gap. This follows by substitution of equal partial residues, including the persistent right boundary.

Write b=sl and h=m+b. Choose a large prime p not dividing l, and take s arbitrarily large with p dividing h. Put t=h/p. Require t>m+3. Gap positions are cyclic modulo h. Let V be the space of lists constant on the order-p orbits, equivalently of period t. Write P',c' for the enlarged shape. The finitely many lower bounds on p below depend on the original shape and the chosen context only.

## 3. A positive orbit target

At the original seam the contribution from outside the hole is exactly from the last shed leaf. Its parent splits at the seam, and no ancestor of that parent has this interior split as a boundary. Move the leading weights of its right singletons onto their identical occurrences in the final extra copy. This restores those contributions at the far end. The paired contribution x left at the initial end belongs to [0,1]. The far end now needs x.

Number the inserted edges 0 through b−1, starting at gap 0 and ending at gap b in this local numbering. Write rⱼ=1/dⱼ for the ratio of right to left contribution on the selected edge. On the last edge only replace this by

    r* = max(r_{b−1}, x).

This ratio is available by mixing paired columns at that leaf. Indeed if x exceeds the selected ratio, some original pair there has ratio at least x because its collection of pairs contributes x on the right and at most one in total on the left. The final extra leaf is identical. Mix according to fractions of the left contribution. Write Rⱼ for the resulting ratios, with Rⱼ=rⱼ except at the last edge.

Choose t>m+l+3. Increase the target by 1/8 on the orbit of gap 0 and change it by δ on the orbit of gap b. These orbits are distinct, and except for their indicated endpoints they lie strictly inside the inserted interval. Consecutive modified sites are at least three positions apart since their cyclic separations alternate between m and t−m. Set X₀=x and propagate

    Xⱼ₊₁ = Rⱼ (1 + [j ≡ 0 mod t]/8 + δ [j ≡ b mod t] − Xⱼ).

Here Xⱼ₊₁ is the right contribution of the edge. We need X_b=x+δ.

For −1/2≤δ≤1/2 all values after the initial one and before the last are in [0,3/4]. Indeed the first step has strictly positive available left contribution even for x=1. Each ordinary step brings the value back to at most 1/2, so every subsequent modified step receives at most 1/2. All edge contributions are positive for δ>−1/2. At δ=−1/2 the last two steps are unmodified and X_{b−1}≤1/2, so

    X_b ≥ r*/2 ≥ x/2 ≥ x−1/2.

This is strict for x<1. For x=1 it is also strict because X_{b−2}>0 (the preceding step is ordinary since t>m+l+3 and m≥4). Thus X_{b−1}<1/2. At δ=1/2 we have X_b≤r*≤x+1/2. Continuity supplies a solution with δ>−1/2. The equation is affine rational after taking rational original leading weights.

Let F' consist of the resulting positive support. We have a strictly positive assignment on F' with image in V. All inserted selected edges except possibly the last belong to F'. No agreement of the original and new constant targets is needed.

## 4. Propagating a recurrence around the entire circle

Use the same construction over the rationals or the additive group ℚ/ℤ. Suppose g annihilates the inserted selected columns except possibly the last and has zero sums on the order-p orbits. Write w=Lg. Through the first b−1 edges

    wⱼ₊₁ = −dⱼ wⱼ.

This follows by multiplication by L/vⱼ, without dividing in a torsion group. Put A=∏(−dⱼ) over one copy. Since every l consecutive factors in the repeated chain have the same product, the row

    wᵢ₊ₗ − A wᵢ

vanishes except on a circular interval of at most m+l+1 consecutive positions. Its orbit sums are zero. Take t>m+l+3, so each orbit meets this interval at most once. Thus the recurrence holds everywhere. Over the rationals |A|>1 forces w=0 by cyclic iteration. Consequently span F'+V is full.

## 5. Killing torsion using the original normal

Now let g in (ℚ/ℤ)^h annihilate **all** of P' and have zero orbit sums. We prove Lg=0. If w=Lg is nonzero, multiply it by its order divided by a prime q dividing that order. Identify the resulting nonzero row with a row a over the field of order q. It annihilates P', has zero orbit sums and satisfies both recurrences of §4.

We can force q above any fixed bound Q by taking p sufficiently large. Indeed A is nonzero modulo q or the shift recurrence forces a=0. The row has period l(q−1). If p>l(Q+1) and q≤Q, its period divides gcd(h,l(q−1)), hence divides t, and its orbit sum is p times its entry, impossible. Take Q large enough to preserve the ranks of all original M components, all nonzero entries of a primitive integral f on its support, and to exceed K and |A^m−1|. These choices precede s.

All entries of a are nonzero. A zero propagates by the l-shift to an index in the long inserted chain, since that shift visits a full residue class modulo gcd(h,l). There it propagates in both directions along the selected edges since q>K. These include representatives of all such classes, forcing the entire row to vanish.

Any full-rank component of M avoiding the split gap would still have full rank modulo q on unchanged sites, contradicting nonzero entries. Thus at most one full-rank component exists. If present it is the complement of the deficient component, so both vertex sets are antipodally invariant. This is impossible for two disjoint connected noncrossing components, since paths between alternating antipodal endpoints must intersect. Hence M is connected and f is nonzero everywhere.

For clarity, renumber the original gaps along the **unchanged** arc as 0,…,m with the seam appearing at both 0 and m. The inserted arc returns from m to 0. On splitting this one vertex the original connected M graph has at most two components, each touching a seam copy. If there are two, they occupy a prefix and suffix of 0,…,m. Otherwise a vertex of the component of m preceding one of the component of 0 would give alternating endpoints. Noncrossing persists because the retained edges occur in the enlarged marker tree.

Duplicate f at 0 and m. This row and the restriction of a annihilate the retained M edges. On each component they are proportional by propagation, including an isolated seam copy. Thus write fᵢ=c₁aᵢ on a prefix and fᵢ=c₂aᵢ on the suffix, using equal constants for a connected graph. Since f₀=fₘ and a₀=A^s aₘ, we have c₂=A^s c₁.

It follows that on the original m-circle

    fᵢ₊ₗ = A fᵢ    modulo q

except possibly for starts whose l-step interval traverses the prefix/suffix transition. Indeed within a piece this is immediate. Crossing the duplicated seam from suffix to prefix uses an extra sl steps on the enlarged circle, giving the factor A^(s+1) compensated by the ratio of constants. More formally extend the suffix through m by the prefix shifted by m, using aᵢ₊ₘ₊ₛₗ at the shifted position i+m for each original prefix index i, with multiplier c₁ (equivalently use multiplier c₂ on the geometric continuation through the seam). On this whole interval the recurrence for f follows from that of a with the stated rescaling. The possible bad starts are at most l consecutive sites. Antisymmetry of f makes the set of actual failures antipodally invariant, so it is empty since l<n. Iterating gives A^m=1 modulo q, contrary to the choice of Q. This proves Lg=0.

## 6. Integral realization

Let Λ be the lattice generated by P' and the integral orbit indicators spanning V. It has full rank by §4. Every character into ℚ/ℤ vanishing on Λ is a row g from §5. It kills c' because c'+P'z' is divisible by L by §2 and Lg=0. Hence c' lies in Λ, by separation in the finite abelian quotient (or Smith normal form). We have a signed integral assignment with output in V.

Increase negative coefficients outside F' by sufficiently large multiples of a common integer, compensating their images modulo V by signed integral changes on F'. Such a common integer exists by rational full rank in §4 and clearing denominators. Add enough copies of the positive rational assignment in §3 after clearing its denominators. The output remains in V and now all coefficients are nonnegative integers. This gives an accepted p-th power, a contradiction.

## 7. Scope

This excludes a long contracting chain even if the multipliers, exterior determinants and successive products have no common bound. A chain with alternating expansion and contraction, denominators not cancelled by a uniform multiplier, or a marker spine with large side subtrees need not satisfy the hypotheses. The proof does not establish that every candidate grammar must have a chain of the required kind.

## 8. Rational ratios with bounded movement in one direction per prime

Fix B≥0 integral. Replace the selected pair hypothesis by selected pairs (uᵢ,vᵢ) with dᵢ=uᵢ/vᵢ≥2 rational. For each prime r≤K choose a sign εᵣ such that on **every contiguous subinterval** of the proposed chain

    εᵣ ∑ valᵣ(dᵢ) ≥ −B.

Here val is the exponent in the numerator minus that in the denominator after reduction. Signs may differ by prime and by chain. Then the same bound holds with dependence also on B. In particular every fixed rational contraction of this strength is covered, as are arbitrary variations with compatible signs. No bound is placed on total height.

Use L=lcm(1,…,K) times the product of r^(2B) over primes r≤K in the cut records. Write A=C/D in lowest terms with D>0. For every window of length l among the first b−1 inserted edges, the selected edge equations imply

    D wᵢ₊ₗ − C wᵢ = 0,     w=Lg.

Indeed express D eᵢ₊ₗ−C eᵢ as a rational combination of the window's pair columns. The coefficient on edge j is D/vⱼ times the product of −d over the remaining suffix. Each suffix and each complementary prefix consists of at most two subintervals of the chosen tile. If εᵣ=1 the suffix valuation is ≥−2B. If εᵣ=−1 the prefix valuation is ≤2B, so the suffix valuation plus valᵣ(D) is ≥−2B as well, by subtraction from the total. Multiplication by L clears all coefficients. This proves the claimed torsion identity without illicit division.

The orbit argument propagates this identity everywhere. In §5 a nonzero row modulo q requires both C,D nonzero modulo q since they are coprime. Use C/D in that field, and take Q exceeding |C^m−D^m| in addition to the other bounds. To propagate nonvanishing along individual inserted edges, use that a annihilates P' and q>K. These changes suffice for the rest of the proof.

**[computational]** [check_contracting_spine.py](../scripts/check_contracting_spine.py) tests exact positive extensions, rational window coefficients, and the modular seam rescaling. No test establishes the grammar conclusion.
