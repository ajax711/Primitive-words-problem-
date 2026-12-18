# Moving both cuts still requires long windows

**[written proof]** Consider finitely many products of arbitrary languages. For lengths divisible by six, suppose each accepted pair uses designated positions (one in each factor for each test), aligned across the factors at distance n/2 for the square test and jn/3 for the cube test, j=1 or 2. Positions may be arbitrary functions of the individual factor, with alignment guaranteed on the product. Allow finite choices by finite labels on the factors. Require an actual mismatch across the aligned positions within radius R₂(n) and R₃(n), respectively, meaning that the two positions of each test are translated by a common signed offset of magnitude at most its radius. Even allowing any rotation and any balanced cut, coverage of primitive words forces

    R₂(n) + R₃(n) ≥ n/18 − O(1)

for all sufficiently large multiples of six. In particular no pair of sublinear windows suffices. This applies when inequality of window labels implies inequality of the underlying aligned windows.

Split products by factor lengths modulo six and by the finite choices. For X,Y of lengths m,s with local indices i,k in one test, alignment means m−i+k = c(m+s), c=1/2 or j/3. Hence i−(1−c)m = k−cs is a constant on the product by independence. Within either factor of length l the designated positions are thus separated by ±l/6 plus a bounded constant.

Take n=6d, d≥3, with b precisely at 0,2d,4d and 1,3d+1. A power exponent would divide five and the five circular gaps are unequal, so the word is primitive. Every square mismatch endpoint is 0 modulo d and every cube mismatch endpoint is 1 modulo d. In the longer factor, 3d ≤ l ≤ 4d. The separation of its designated positions is therefore at circular distance at least d/3−O(1) from 0 modulo d, forcing the claimed bound.

**[assessment]** This blocks replacing the phase colors in products.md with local comparisons even when both cuts move freely. A general CF product need not designate any aligned positions. The blocked step is to certify both exclusions without two such local tests.
