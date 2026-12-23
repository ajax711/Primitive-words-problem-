# Several prime exponents in one parse

**[written proof]** Here the leading block repeats *exactly*, with one changed gap in the entire word. There is no genericity requirement on the leading lengths. We obtain a simultaneous constraint on every parse, without assuming the grammar has bounded ambiguity. We also give a rank bound that depends on the number of different primes, not their sizes.

## 1. Statement

Let a fixed binary CNF grammar G generate only primitive words. Take m=bh gaps, b≥2, in b consecutive blocks of h positions. Call one position within a block the peak. Take the same positive integer lengths in every block with peak length S strictly greater than all others. Increase exactly one peak i by D>0. All the original lengths are multiples of D. The modulus D can be chosen in advance from G,m, and the lengths can then grow arbitrarily. This input is primitive because the largest gap is unique.

Write t=ω(b), the number of distinct primes dividing b. For each parse there are **simultaneous** rational vectors gₚ on the m gaps, one per prime p dividing b, with:

* gₚ(i)=1. On every orbit of the shift by m/p their entries sum to zero.
* Every column of the parse decomposition in §2 has nonnegative dot product with **every** gₚ.
* For sufficiently large S, with the sum of all nonpeak lengths small compared with S, the peak positions at which at least one of the vectors is nonzero carry a matching of tight two-sided comparisons covering a constant fraction of those positions. A tight comparison has zero dot product with every gₚ. There is also a tight link incident with i itself. The comparisons are between peaks at distances divisible by h. Each is witnessed by repeated bounded loops in the given tree.

Let s be the size of that union of peak supports, and d the rank of the t rows **restricted to peaks**. Then
```
                       t ≤ d log₂ s,       s ≥ t+1.
```
In particular if d is bounded then the matching size grows at least exponentially in t/d. A single shared direction would require at least 2^t supported peaks. If the directions are independent, s≥t+1 still applies. These statements concern one parse, not a selection over all inputs.

## 2. Simultaneous separation from the period spaces

Use the protected walk decomposition of [parse-inequality.md §2](parse-inequality.md). For clarity, write x=c+Pu, with c the bounded residual bases, u integral and nonnegative. Include as columns all base totals of simple cycles on the actual used edge types within each chain, and the singleton increments of the used progression types. The residual walks preserve a visit to each used vertex and an occurrence of each used type. Thus extra cycles can be inserted at their retained starts, and excess unary increments can be put on protected edges. Every replacement of the multipliers by nonnegative integers is sound. In particular every nonnegative addition to u is legal. The matrix need not have independent columns.

Fix p and let Vₚ denote the subspace constant on shift orbits for m/p. For a suitable common D we have
```
                    −x ∉ Vₚ + cone(P).
```
Indeed, write B for the integer matrix of differences along that shift, with kernel Vₚ. If BPv=−Bx has a nonnegative real solution it has one supported on independent columns of BP, by successively eliminating dependencies while preserving nonnegativity. Choose an invertible row minor on those columns. Its determinant divides D if D is a common multiple of the nonzero absolute minors for all possible P,p. These are finite choices for fixed G,m. Since x is a multiple of D, the solution is integral by Cramer's rule. The empty support case is immediate as well. Then x+Pv gives an accepted p-th power.

Equivalently by the rational theorem of alternatives there is a rational gₚ annihilating Vₚ with gₚP≥0 and gₚ·x>0. The repeated leading vector belongs to Vₚ. Hence gₚ(i)>0 and we may normalize it to one. For each possible P,p choose such a normalized witness once if it exists. This choice depends only on P,p,i and **not** on the leading values, since the strict condition after normalization reduces to D>0. There are finitely many witnesses for fixed m,G. Use all the witnesses for the actual P at the same time. In particular
```
              Σⱼ uⱼ (gₚ·Pⱼ) = D − gₚ·c.
```
Since all summands are nonnegative, any column strictly positive for at least one prime has bounded multiplier, independently of S for fixed G,m. This argument does not rely on uniqueness of a supporting normal. The vectors only certify available increments, and need not give a sufficient test for primitivity.

## 3. Links that are tight for every prime

For each peak j write vⱼ=(gₚ(j))ₚ. At i this vector is all ones. The t rows restricted to peaks have zero sums on p-orbits of the b positions, because the shift by m/p preserves the selected phase. In particular for each prime there is a negative entry on the orbit of i away from i. These orbits intersect only at i, proving s≥t+1.

Take the nonpeak total <S/(8K), where K bounds column entries and column counts per chain as in [phase-links.md](phase-links.md). For fixed G,m take S sufficiently large. All mixed contributions to peaks together cost <S/8. Bases and columns strict somewhere cost <S/8 altogether by §2. At every peak j with vⱼ nonzero, at least S/2 must therefore come from peak-only columns tight for every prime. Such a column cannot be a singleton, and its other endpoint l satisfies
```
                        a vⱼ = −a' vₗ
```
for the two positive entries a,a'. In particular l is supported and has the same set of nonzero prime coordinates as j. A link incident with the defect propagates all prime constraints at once.

On these s vertices there are at most 2s distinct noncrossing pairs and at most K columns per pair. Discarding multipliers below S/(16K²) loses at most sS/4 in total. The remaining columns have total contribution at least sS/4, each contributes at most 4S, and each vertex is incident to at most 32K² of them. A greedy matching has size at least a constant times s. Separately, a column at i has multiplier at least S/(4mK²) by counting the incident columns before discarding. One can insist on including this link by removing at most two conflicting matching edges and retaining a positive fraction, adjusting the constant for small s.

For actual loops, every paired column counted with positive multiplicity came from erased cycles on a chain. A multiplier proportional to S supplies a chain of length at least proportional to S. In disjoint batches of |V(G)| consecutive steps of that chain take a contiguous simple cycle. Its base and all progression increments are among the columns of §2. The signed value of the remaining walk for each gₚ is bounded below by the value of a bounded simple path with base lengths: all removed cycles and all progression increments have nonnegative value. Summing over the bounded number of chains, the same signed budget shows that only boundedly many of the chosen cycles can be strict for any prime. The rest are tight for every prime. On a tight pair with nonzero vectors both sides must be nonempty and a positive unary excess is impossible. Thus these are actual bounded two-sided loops with the stated simultaneous ratio. The conclusion is uniform over parses for fixed G,m as S increases.

## 4. A rank versus support bound

Here is a separate linear algebra lemma. On a cyclic set of size b, take a nonzero row for each of t different primes dividing b. Require its sum on each orbit of order p to vanish for the corresponding prime p. Write s for the union support size and d for the rank. Then t≤d log₂ s. No common distinguished position is required.

For each point of the union count the rows nonzero there. If the minimum count is k, every point has another point of the union in at least k different prime directions, by the zero-sum equations. A subset with that property has at least 2^k points. Indeed express the cyclic set in prime-power CRT coordinates. Moving by b/p changes only the p-coordinate. For k>0 choose a varying coordinate in one of these directions and slice by its value. At least two slices are occupied. Within each slice every point retains at least k−1 directions, so induction gives the bound.

Choose a point attaining the minimum. Removing the k rows nonzero at that point drops rank by at least one, since evaluation there is nonzero on the row span and annihilates all remaining rows. Apply induction on rank to the remaining rows, whose union still has size at most s. Thus
```
                  t ≤ k + (d−1) log₂ s ≤ d log₂ s.
```
The case of no remaining rows needs no logarithm of zero. Applying the lemma to the restricted rows proves §1.

## 5. Scope and a sharpness warning

For fixed h a grammar can already handle the one-defect inputs on infinitely many highly composite block counts. Take b divisible by 4 and by every prime dividing h. Test one designated phase of the h-blocks. On this phase require the first adjacent pair unequal and every subsequent disjoint pair equal. Ignore all other phases. This is a fixed CFL by finite counting modulo the block conditions and independent unary comparisons. If a binary p-th power existed for prime p, then p divides bh and hence b by construction. The shift bh/p preserves the phase. It induces a power on the designated list, impossible: for odd p the root has even block count, and for p=2 the root has even block count since 4 divides b. In either case the unique unequal pair would repeat. A finite union over rotations handles every location of the defect.

Even at the level of the rows alone, the linear support regime can occur. For 4 dividing b take the designated phase indexed from 0, with defect at 0. Use the rows
```
                  gₚ = e₀ − e₁ − e_{b/p} + e_{b/p+1}.
```
These have the required orbit sums. The pairs are disjoint for distinct primes because their starts are distinct even integers. The rows have rank t and union support 2(t+1). They are nonnegative on a singleton excess at 0 and zero on all equal-pair increments. Thus many primes alone need not force a large connected component at the defect.

This example depends on h. The obstruction still sought is to one grammar that works across arbitrary spacings and arbitrary changes of the fillers. The exact repeated background here and the generic one of phase-links.md are different families. Their conclusions must not be combined on the same input without further argument.

## 6. A common input for the square path and odd-prime constraints

**[written proof]** We can combine the two arguments by changing the perturbation and restricting the matrix. This variant distinguishes the scales at which the square and the odd powers must be excluded.

Take b=2r with r odd and as many distinct odd prime factors as desired. Keep the fillers (nonpeak phases) exactly repeated in every block. Use the same widely separated phase scales as [phase-links.md §2](phase-links.md), with the total filler length negligible relative to a peak. Number peaks 0,…,2r−1 and prescribe their lengths
```
                 Xⱼ = D (N q_{j mod r} + (−1)^j).
```
Here q is a generic positive integer vector of r distinct entries as close in ratio to one as needed below. Fillers have lengths divisible by D. By increasing N we may approximate any fixed sufficiently small ratios of filler scales to the nominal peak scale, rounding fillers to multiples of D. The multiples and inequalities in phase-links.md §2 can be imposed simultaneously by enlarging D. A period of the full list must preserve the peaks by size, hence translate blocks. Since q is distinct it must preserve j mod r when N is large. The only possible proper divisor shift on the peaks is r, excluded by the alternating term. Thus these are primitive words. As in phase-links.md §5 one can choose h large and divisible enough to escape any prescribed finite depth of the weighted pairing tests there.

### Restrict the allowed additions

In any parse retain as matrix P* **only columns fully supported on peaks**. Keep the other multipliers at their given values. Apply §2 to X, P* and each prime p dividing 2r, using a common D clearing the minors of all these matrices too. A successful correction here would produce a power in the full grammar because all fillers repeat identically. Obtain nonzero rational rows gₚ on just the peaks, annihilating the corresponding period space, with gₚP*≥0 and gₚ·X>0.

There is a finite list of candidate rows independent of q, the filler sizes and N: take rational generators of the polyhedral cone given by the weak conditions, with both signs of lineality generators. Strict positivity on X holds for at least one generator. This lets us fix the required smallness conditions before choosing q. The one-defect normalization of §2 is **not** used here.

### Two distinct budgets on the same matrix

For p=2, g₂ is antisymmetric on antipodes. Consequently its value on X comes solely from the alternating term and is bounded independently of N. In the full decomposition restricted to peak coordinates, the fixed contributions from mixed columns have norm bounded by K times the filler total, plus the bounded residual bases. We cannot drop this error when deciding which columns are tight. Instead use the following rank argument.

Choose the normalized vector v of leading peak lengths, close to the all-ones vector, avoiding the finite exceptional spans in phase-links.md §3. Choose the filler ratios still smaller, as there. Let S be the nominal peak scale, so X/S tends to (v,v). Take U consisting of peak-only columns with multiplier ≥ηS, for η small relative to the distance from the exceptional spans. As proved there, U spans the equal-halves space W in the sense W⊆span U. To conclude that g₂ annihilates U, first choose η with strict room in the omitted-column estimate, **then** shrink the filler ratios further. The positive entries of g₂P* have a fixed positive lower bound when present, by finiteness. Since
```
     g₂P*u* = g₂·X − g₂·(residual bases and mixed contributions),
```
the absolute upper bound on this nonnegative quantity is O(1) plus a constant times the filler total. Make it smaller than ηS times the minimum positive entry for large N. Thus g₂U=0. The noncrossing rank lemma gives rank 2r−1 and one connected peak component supporting g₂. Every nonzero position of g₂ connects to its antipode by an odd path of selected peak columns. These are links in the decomposition. The O(1) budget for actual detours from §3 need not hold with these mixed contributions.

For each odd p dividing r, the shift 2r/p is even. Therefore the alternating term itself has period 2r/p and makes zero contribution to gₚ·X. Define the folded row
```
                aₚ(j)=gₚ(j)+gₚ(j+r),       0≤j<r.
```
Then aₚ·q>0. In particular aₚ is nonzero and gₚ is not proportional to g₂. The row aₚ has zero sum on each order-p orbit of the r positions: the corresponding union upstairs consists of two order-p orbits, as p is odd. Since the null space on the left of U is exactly the line through g₂, **some column of U is tight for the square constraint but strictly positive for this odd-prime constraint**, for every odd p. That column need not be in the connected component supporting g₂.

### How many separate directions are needed?

Let d be the rank of the folded odd-prime rows and s their union support. With t=ω(r), §4 gives t≤d log₂ s. Also s≥t+1 for t>0: choose for each prime a pair of supported points in one nonzero orbit. These edges form a forest by the prime-power displacement argument of phase-links.md §2. The matrix of odd-prime rows evaluated on U has rank at least d, since any combination vanishing on U is proportional to g₂ and hence has zero fold. Thus at least d distinct selected columns are needed for a nonsingular minor of that size. The square row adds one more independent direction on peak space.

There is a stronger count on the union of supports upstairs. Put Vⱼ=(gₚ(j)) over all primes including two, and s* = |{j : Vⱼ ≠ 0}|. The matching estimate of §3 applies with a small change. Let τ be the minimum strictly positive value of any candidate row on any compatible column, using 1 if none exists. The total multiplier mass of columns strict for some row is bounded by the sum of the signed budgets divided by τ. Since every candidate row annihilates the constant vector, by choosing v sufficiently close to one and filler ratios sufficiently small, that total times 2K is less than S/8 for large N. This choice uses only fixed finite data, so it precedes the choice of generic v and of η. Shrink the fillers again after choosing η as above. Each supported position therefore spends at least S/2 on paired peak columns tight for **all** the rows, and the same counting gives a matching of size at least c(G)s*. No claim of an O(1) budget is needed for this count.

This gives simultaneous tight links, an antipodal path, and independent odd-prime directions in a single parse. A remaining obstruction to a contradiction is that odd-prime costs may occur away from the antipodal component or on columns at a smaller positive scale than the common tight matching. The estimates allow both.

**[computational]** [check_prime_controls.py](../scripts/check_prime_controls.py) verifies the five-prime example and enumerates 19,683 three-direction systems on a Boolean cube with entries 0,±1, normalized to one at the origin and antisymmetric in each row's own direction. Minimum union support was 8,5,4 for rank 1,2,3 respectively. This tests examples of the rank bound only.
