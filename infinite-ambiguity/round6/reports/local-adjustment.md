# A linear number of gaps resist short independent adjustments

**[written proof, unaudited]** This gives a height-free conclusion directly on the actual multiplicities of every parse. It does not require selecting a basis, bounding the gap degrees of the whole graph, or assuming a bound on rank loss. It uses a different way of proving the finite tests of [local-rank-pump.md](local-rank-pump.md).

## 1. Statement

Fix a binary CNF grammar inside Q, a positive integer r and a real δ>0. Take a shape c+Pu with P of full row rank, signed integral zero and a sublist F with Fy=1 strictly positively. Call gap i adjustable if eᵢ belongs to the real span of at most r columns of F having yⱼ≥δ. There exists β(G,r,δ)>0 such that at least βm gaps are **not adjustable** for sufficiently large m.

In particular on the divisible inputs of [local-rank-pump.md §7](local-rank-pump.md), for sufficiently large m and then sufficiently large N, **every parse** has at least βm gaps i for which

    eᵢ is outside the span of every set of ≤r columns
    with actual multiplicities ≥ δ D N².

Thus even a full-rank region with arbitrarily high path ratios cannot be covered everywhere by short independent corrections at a fixed positive fraction of the leading scale. The fraction β can depend on both r and δ.

## 2. Internal corrections in a part

Mark the introducing nodes of the nonadjustable gaps. Consider an unmarked part with at most four ports as in local-rank-pump §2. Let A be the F columns assigned there on internal and port rows. Every internal gap is adjustable globally. The graph of columns with yⱼ≥δ has degree at most Δ=max(1,⌈1/δ⌉), counting incidences with multiplicity, since all nonzero entries are positive integers and the total is one.

Call the ports and all internal gaps at distance at most r from a port in that graph special. Their number is bounded by h=4(1+Δ+⋯+Δ^r), where the sum runs over distances zero through r. Every nonspecial gap i has a signed rational correction wᵢ on A with

    A wᵢ = eᵢ.

Indeed keep only the connected component of i in a witnessing sublist. It cannot reach a port, and columns meeting internal gaps occur inside. Choose an independent witness. With K bounding column entries, there are only finitely many matrices up to row permutation with at most r columns and at most 2r incident rows. Thus the coefficients have bounded absolute value W and common denominator L₁ depending only on K,r. A column appears in at most R such witnesses for a uniform R, since all their centers are within distance r of an endpoint in the degree-bounded graph. Every used column has weight at least δ.

## 3. Rounding while preserving real port totals

For the port test only, append a unit slack at each port to A, writing the resulting matrix as B. The restriction of y together with port slacks is a nonnegative vector v with Bv=1. We show that v is a convex combination of exact nonnegative grid solutions with one fixed denominator depending only on G,r,δ. This concerns the given vector v. Other vertices of this polytope may have arbitrarily large denominators.

Choose an integer t so large that

    (1+4KWR)/t < δ.

Start with tv. Keep every variable between its initial floor and ceiling, freezing it upon hitting an integer. Preserve all row equations with right side t initially. Permanently drop any nonspecial row with at most four unfrozen incident variables. When there is a nonzero direction on unfrozen variables preserving retained equations, move to the two endpoints of its feasible interval with probabilities giving mean equal to the current point. Each branch freezes at least one variable. Iterate until the retained matrix has independent unfrozen columns.

If f columns remain unfrozen, at most 2f/5 retained nonspecial rows remain, since every column meets at most two rows. Therefore f≤h+2f/5 and f≤2h. The remaining variables are rational with uniformly bounded denominators by a nonsingular minor with integral right side. This includes the case f=0. Let b be the terminal vector divided by t. We have

* E[b]=v and |bⱼ−vⱼ|≤1/t,
* (Bb)ᵢ=1 on special rows and |(Bb)ᵢ−1|≤4K/t otherwise, by the number of unfrozen terms at the instant of dropping.

Extend wᵢ by zeros on the slacks. Replace b by

    b' = b + ∑ nonspecial i (1−(Bb)ᵢ) wᵢ.

Now Bb'=1. The correction at any affected column is at most 4KWR/t in absolute value. Its original weight was at least δ, so it remains positive. All untouched entries are nonnegative. The common grid denominator can be taken to be t times L₁ times the lcm of all possible nonzero absolute minors of size at most 2h with entries bounded by K (including 1). The correction is affine, so E[b']=v. This proves the claimed finite convex decomposition, including simultaneous recovery of the original real port totals in expectation.

## 4. Finite tests and the pump

We detail why no unbounded arithmetic information is required on a new part. Retain the port identities and distinguish the at most h special gaps with distinct colors, verifying uniqueness as in local-rank-pump §3. They need not be redetected by distances. Require for every other gap a correction on at most r columns of A with coefficients from the fixed finite palette of §2. This is a finite tree test. For a distinguished gap guess the at most r column occurrences and their coefficients, and check the row sums after clearing denominators by accumulating boundary sums. All partial sums are bounded because at most r terms are used. Complement and project a distinguished failure to test every gap.

Record the set of column types restricted to the special rows, ignoring multiplicities. This is finite. Since every nonspecial unit vector is available, the left kernel consists of the kernel rows on this small matrix extended by zeros. Use a fixed rational basis H for these rows. There is also a uniform lifting modulus L. First solve on the special rows using one occurrence per selected independent type and clearing minors there. Take L to be a common multiple of the needed minor denominators times L₁, so those solutions for an L-divisible vector in the span are integral multiples of L₁. The remaining nonspecial coordinates are divisible by L₁ and can be repaired individually by the corrections. This proves lifting on every passing part.

For positive feasibility use precisely the grid tests in local-rank-pump §3 with the denominator of §3 above. Record attainable grid port totals and the set of subsets attainable with each column positive. The convex decomposition replaces the vertex argument there. For each new column transfer the old combination using an old column with its same subset, ensuring positive use in at least one positive-weight term. Average these solutions. This gives strict positivity and the original real port totals. No degree or margin test is needed on the pumped part.

Retain the original signed coefficients modulo L and the port residues as there. If the part is sufficiently large, repeat a context with equal states. No special color can acquire an extra distinct gap since each occurs exactly once. The H labels of retained occurrences persist, including on boundary gaps, by keeping colors at the interfaces. Thus the projection repair of local-rank-pump §4 applies verbatim using full rank of P and the lifting modulus above. In detail the projection keeps exterior coordinates other than ports and H on the part. Copied coefficients give a residual divisible by L with projected value s times a fixed vector for s added copies. Use the original projected P to cancel that value on retained occurrences by L-divisible coefficients when s is a multiple of a fixed integer T. The remaining residual lifts locally.

Every annihilating row on the pumped F is supported on the special gaps and the fixed exterior. Hence a bounded number of positions contains all supports independently of s. Choose s divisible by T so the new length has more prime factors than the square of that bound by CRT, avoiding T and the increment length. One prime has no collision in this set on its order-p orbits. No nonzero annihilating row can sum to zero on all these orbits, giving an accepted power by periodic-pump §2. Consequently the part size is bounded. The marked tree decomposition of local-rank-pump §6 proves §1.

## 5. Actual multiplicities

For fixed m, suppose violations persist for arbitrarily large N. Pass to a fixed shape, fixed subset of columns above the threshold, and a converging subsequence of u/(DN²), bounded because each column has a positive integer entry. Its limit gives Fy=1 on its strictly positive support. Every threshold column survives with weight at least δ. Full rank and signed zero hold by [linear-middle.md §2](linear-middle.md) and its divisibility choices. This contradicts §1 with the same β. The proof uses the original parse coefficients throughout this limit.

**Remaining gap.** A single long tree of paired columns with a singleton at one end may have full rank but require long corrections far from that end. A deficient component can also make many gaps nonadjustable at once. Neither is ruled out. The result controls short corrections even when other paths have unrestricted ratios.

**[computational]** [check_local_adjustment.py](../scripts/check_local_adjustment.py) checks 36,042 terminal outcomes with exact rational arithmetic on weighted stars with singleton corrections, preserving a special center and recovering the input in expectation. It uses coupled rounding for free singletons. It does not check the general finite tests or the grammar argument.
