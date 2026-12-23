# Long links that carry the square mismatch

**[written proof]** We strengthen [distributed-gaps.md](distributed-gaps.md) in two ways. The large paired increments can be forced to join **the same position in different blocks**, with a density independent of the ratios of the different scales. And on the same inputs one can force an entire path of such increments **from the mismatched gap to its antipode**. The second statement uses [parse-inequality.md](parse-inequality.md). Neither argument assumes bounded ambiguity.

## 1. Statement

Fix a CNF grammar G inside Q. Write the gaps of the word ∏ ab^{xᵢ} in 2r consecutive blocks of h positions each, with n=rh positions in a half. Number positions within each block by phases 1 through h. Order the phases arbitrarily by size, using H for the largest phase. For each fixed h and all sufficiently large r we can choose generic rational leading lengths in the first half, repeated in the second, and perturb just **one** gap of phase H. Every such input is primitive. The same leading lengths work for all choices of that gap and either sign of the perturbation.

The following hold in **every** parse. Use the fixed chain decomposition in §2.

* There is a noncrossing matching of at least c(h,G)r pairs joining equal phases in distinct blocks. Each pair permits a two-sided change by a bounded direction, with a multiplier at least a constant times the length of its endpoints. The constants here are independent of r. These pairs can be changed independently at their fixed chain interfaces.
* The defective gap and its opposite are connected by an odd path using **only phase H**, all of whose links are tight for the oriented inequality of this parse. In particular every step has marker distance at least h and divisible by h, even on the circle. At each step the original parse has linearly many actual bounded loops achieving the extreme ratio allowed there. For this part, linear means in the final scale for fixed r,h and leading lengths.
* If G generates Q, there is also **one input** with perturbations on phase H only admitting at least r parses with linearly independent restrictions of the normals to that phase. One can assign these parses distinct first-half H positions, each connected to its opposite by such a path in its assigned parse. The paths in different parses need not be disjoint.

Thus the long links cannot all be detached from the mismatch. We do not prove that the path contains a positive fraction of the matching, or that its length in edges grows. In particular a direct comparison is still possible.

## 2. A uniform density bound for equal phases

Use the construction in [parse-inequality.md §2](parse-inequality.md). At each vertex of the binary marker tree the one-child chain adds b's on the two sides of the interval of markers below it. A bounded residual walk with protected visits, plus nonnegative multiples of simple cycles and unary progression increments, represents the original pair of lengths. At the same interfaces we can choose all multipliers independently. There are finitely many chain types, including the branching or terminal rule below the chain. For chains starting at the first marker restrict to no left attachments. A paired column with endpoints i<j comes from the unique vertex with marker interval i+1 through j, using marker and gap numbers 1,…,2n. Write K≥1 for a common integer bound on entries, bases and column counts per vertex. Put L=lcm(1,…,K) and D=L^h.

For this section m=2n can be any sufficiently large multiple of h. Let S₁,…,Sₕ be the phase scales in increasing order of size (relabel the phases for this purpose). Fix ε=1/1000. Suppose
```
           |xᵢ − S_{phase(i)}| ≤ ε S_{phase(i)},       D divides xᵢ.
```
The least scale and all successive ratios are sufficiently large depending on G,h,m. There is **no upper bound** on the scales or their ratios. Call a gap bad if at least ε times its scale comes from paired columns to its own phase. We show that at least βm gaps are bad, with β depending only on G,h.

### A repeated context

Use the full binary marker tree. Each node emits the left part of its chain, then its two child trees (or one marker), then the right part of its chain. Treat each chain part as one token of its actual weight, including zero. Color each cut by the following finite information:
* the phase and bad bit of the last marker, or a special initial state before any marker,
* the prefix weight in the current gap modulo D and its integer quotient on division by ε times that gap's scale.

The quotient is bounded by 1001. Record both exterior colors at each node and its grammar interface, including whether the interval starts at the first marker. Let F bound the number of states. It is independent of m and the scales.

Suppose two nodes on a descending path have equal states and the intervening off-path subtrees contain no bad markers. The context v [hole] y can be repeated t times, since the grammar variables at its ends agree. At least one of v,y contains a marker. On each side containing markers, both bounding cuts are in good gaps of the same phase: the final marker on the side is good and the two colors agree. Each added join concatenates an end prefix and a start suffix. Before any further modifications its length differs from the original start length by less than ε times the scale and stays divisible by D. The two exterior pieces still have their old surroundings. All added markers are good. The original phases continue periodically because each moving side adds a multiple of h markers. The same argument applies when a cut is immediately before a marker.

Choose t as in [distributed-gaps.md §3](distributed-gaps.md). If l>0 markers are added in one repetition, prescribe m' = m+(t−1)l divisible by more than m distinct primes not dividing hl, by CRT. There is a bound T(m,h) on the required t, by taking a maximum over l≤m. Some such prime p has no two bad positions congruent modulo m'/p: choosing one colliding pair per prime otherwise gives a forest on at most m vertices, since each prime's edge has displacement nonzero modulo the full power of that prime in m', while all other edges have displacement zero there. These orbits preserve phase.

### Keeping the stationary gap small

If one side has no markers, all its added tokens are in a single stationary gap. Before the first marker they have weight zero and need no treatment. Otherwise retain one original occurrence of each context rule. On every extra occurrence contributing to the stationary side, reduce its singleton multipliers on that side modulo D. Reduce paired multipliers there modulo D as well **unless their other endpoint is in a strictly smaller phase**. In the latter case keep them unchanged. All of these tokens come from the ancestor chain of the hole, as every off-path child contains a marker. The opposite endpoint of each pair is therefore on the moving side. The original copy retains its contributions and all changed totals preserve residues.

If the stationary phase has scale S, the retained smaller partners cost at most K times their total lengths per copy, hence at most O_G(Tm) times the next smaller scale in total, or zero at the smallest phase. The reduced multipliers and bases cost O_G(TmD). We may make the total extra length <εS by choosing the scales as specified. The net increase is divisible by D because the unaltered side originally had weight zero modulo D.

A gap on the moving side loses at most 2ε times its scale in contributions from the same phase, since any altered gap consists of at most two pieces from good original gaps. Losses from strictly smaller partners are also <ε times its scale, by the scale ratios. There are no losses on that side in contributions to larger phases. The stationary gap is distinct from the moving joins because the hole contains a marker. These estimates work also when both sides move, when no reductions are needed.

### Filling the orbits upwards

All current lengths are within 5ε times their own scale of the target and are divisible by D. Every good gap receives at most 2ε times its scale from same-phase columns (in the stationary gap allow an additional ε). Bases and contributions from smaller partners each cost <ε times the scale by further increasing the least scale and ratios. These bounds only require finitely many inequalities depending on G,h,m,T,D.

Process phases in increasing order. At phase j, length changes caused by all earlier stages have size <ε Sⱼ at each gap: the total cost at a larger endpoint is at most K times the total absolute changes deliberately made at smaller endpoints, which will be ≤12ε m' times the largest preceding scale. Require the successive ratios to exceed 12Km' as well. At each good position of phase j more than Sⱼ/2 therefore remains in singleton columns or paired columns to strictly larger phases. These contributions may be spread over many columns. Use them in batches as follows.

At entry to the stage every unprocessed length is a multiple of Mⱼ=L^{h−j+1}. In each orbit copy the length at its unique bad position if present, or any current length in the orbit otherwise. Every requested change is a multiple of Mⱼ of size at most 12ε Sⱼ. For a usable column contributing a per unit at this position, change its multiplier in batches of Mⱼ/a. This is integral and divisible by Mⱼ/L. Increases are unrestricted. For decreases, rounding down to batches loses less than Mⱼ per column, so the available decrease exceeds 12ε Sⱼ once the least scale is sufficiently large. No two positions of this phase use one column, and every effect elsewhere is at a larger phase in multiples of Mⱼ/L. Thus the divisibility induction and the error bound are preserved. Bad positions need no deliberate changes and all earlier phases stay fixed.

The final list is a p-th power in the grammar, a contradiction. This proves that the repeated context cannot occur. As in the binary tree count of distributed-gaps.md, a subtree without bad markers has at most 2^F leaves. The tree joining k>0 bad markers has at most 2k−1 unary stretches, each shedding at most F such subtrees. Hence m≤k+(2k−1)F2^F. This proves the claimed density.

### Extracting the matching

Sum each contribution divided by the scale of its own endpoint. The equal-phase columns contribute at least βεm in total. There are at most 2Km columns. Discarding those with multiplier below βε Sⱼ/(8K²) on phase j loses at most βεm/2. Every retained column accounts for at most 2(1+ε) in total. At any vertex the number retained is bounded by 8K²(1+ε)/(βε). Greedy selection now gives the matching in §1. The proof uses the same scale on the two ends of each retained link, so its constants do not deteriorate with the ratios.

## 3. Restricting the comparison to peaks

Call the 2r positions of phase H peaks. Fix h,r and write W for the space of equal halves on **just the peaks**, of dimension r. Use [parse-inequality.md](parse-inequality.md) with its modulus enlarged to a multiple of D, calling the result L₀. Its input has form
```
                       x = L₀ (N(q,q) + z).
```
For a fixed perturbation box, each parse has an oriented antisymmetric normal f with f·z>0. Its columns all have nonnegative f-value and every column used with multiplicity proportional to N has value zero, since the total signed budget after removing the bounded base is bounded independently of N.

We can make the following additional generic choice. In units of the highest scale, choose the r leading peak values v in the open ε/2 neighborhood of the all-ones vector so that (v,v) avoids the spans of **all subsets of peak-only columns whose spans do not contain W**. There are finitely many columns for fixed h,r and the bad intersections are proper subspaces of W. Keep a positive distance λ from those spans. Choose the next highest scale sufficiently small relative to the peak scale that the sum of all nonpeak lengths, times K, is less than λ/8 times the peak scale. For h=1 this condition is empty. Choose successive smaller scales with ratios as required by §2. Use small enough open neighborhoods to retain all strict conditions and distance at least λ/2. Avoid the additional finite hyperplanes of parse-inequality.md in the full n-dimensional box. Take rational coordinates, clear denominators to get q and rescale the phase centers accordingly. These choices do not depend on z. For sufficiently large N the hypotheses of §2 hold, including the modulus, and unequal halves give primitive words.

Let S be the peak scale in the resulting word. Select only columns **supported wholly on the peaks** with multiplicity ≥ηS, where η>0 is sufficiently small depending on the finite column count and λ. Denote the selected matrix in peak coordinates by U. Then
```
                            W ⊆ span U.
```
Indeed, the normalized peak vector is within o(1) of its chosen leading value as N grows. Its residual base costs o(1) after normalization. All mixed columns together cost at most K times the nonpeak total divided by S. The omitted peak-only columns cost at most 2mK²η in maximum norm. Taking that below λ/8 rules out every forbidden span. This argument needs the small total of the fillers, not just pointwise smallness.

If z is supported on peaks, f·z>0 implies its restriction g to peaks is nonzero. We have gU=0. By the noncrossing rank lemma in parse-inequality.md §3, U has rank exactly 2r−1. For clarity, each connected component of the selected graph loses at most one dimension by its spanning tree equations. A deficient component has a null vector nonzero everywhere on it. Extend by zero. Since W is in the span, the vector is antisymmetric on the peaks, hence that component contains entire antipodal pairs. Two such components would give crossing paths. Consequently **the support of g is one connected component using only selected peak columns**. There is no need to go through a filler, even though the original normal may be nonzero there too.

At a one-position defect that position belongs to the component. Each selected edge in it links coefficients of opposite sign. Its endpoint ratio is forced by the null equation, and every available b-only detour obeys the corresponding one-sided inequality by parse-inequality.md §4. The path to the opposite coefficient therefore has odd length. These are actual chain locations with linearly many bounded extremal loops by the argument of §6 there: a large paired multiplier comes from erased cycles on the chain, and the bounded signed budget leaves only boundedly many positive-cost cycles in disjoint constant-size batches of the original walk. In particular every link represents a comparison made at a marker interval of size divisible by h.

### A quantitative attachment even when the path is short

Write s=|supp g|. Inside this support there is a matching of at least c₀ s tight peak links with multipliers ≥c₀ S for a constant c₀>0 depending only on G. Here use all positive-multiplicity columns, not just U. At a supported peak all but a bounded amount of its length comes from zero-cost columns, since f is integral and the base and positive-cost budget are bounded for fixed h,r and box. Such a column cannot be a singleton or join a zero coefficient. Contributions from fillers can be kept below S/8 in total by further shrinking their scales. Thus at least sS/2 is contributed on the support by tight peak-to-peak columns for large N.

There are at most 2s distinct such pairs by noncrossing, each from just one marker interval with at most K columns. Discarding multipliers below S/(16K²) loses at most sS/4 in total. Each remaining column contributes at most 3S and each vertex is incident to at most 32K² of them. Greedy matching proves the claim. Edges of this matching lie in the same tight connected component as the defect, but need not lie on a particular simple path. The estimate is linear in s, which may be much smaller than r.

## 4. All peak positions represented on one input

Now suppose G generates Q. The finite universe of candidate normals for fixed h,r is independent of the perturbation bound B. Restrict them to the r first-half peaks. Choose B large enough to include the following finite witnesses, embedded on those peaks with all other entries zero.

* For each nonspanning subset of the restricted vectors include a nonzero integral vector orthogonal to that subset.
* For every independent ordered r-tuple of restricted rows, let M be its square matrix. Include a positive integer multiple of M⁻¹ times the all-ones vector that clears all denominators.

Take N sufficiently large for this box. The restricted normals realized on inputs with nonzero first-half peak perturbations must span: otherwise a witness of the first kind gives an uncovered primitive word. Choose r independent realized rows. Their witness of the second kind has strictly positive value under every one of them. By the same-record replacement of parse-inequality.md §5, **all r normals occur on this one word**. This uses a common positive solution, avoiding a loss of half the rows from testing only a vector and its negative.

A nonzero determinant term assigns each row a distinct nonzero position. Thus every first-half peak is assigned to a parse whose restricted support connects it to its antipode. One can choose the parses distinct without requiring the chain decomposition to be unique: fix the unary types and cycle erasure choices for the initial parses, and in the replacement keep all visited vertices and intercomponent edge types as in that proof. More directly, two independent normals cannot arise from the same actual tree even under different unary type choices. On any intercomponent step the chosen length either has a unique type or we may fix a disjoint unary decomposition into singletons and eventual residue progressions from the outset. With this choice the cycle record is determined by the actual tree and its oriented ray is unique. The replacement uses the same disjoint types.

For any two assigned peaks the corresponding endpoints alternate on the circle. Their two paths, drawn as chords in their respective parses and then overlaid, must either share a vertex or cross. This is a joint restriction across parses, not a violation of noncrossing within one parse.

## 5. Avoiding the previous positive construction

For any prescribed depth k choose h divisible by 2^k. For any fixed finite family of positive weights used uniformly at each layer of adjacent absolute differences, take the successive scale ratios sufficiently large also for those weights. At depth d≤k each output uses a block of 2^d consecutive entries with distinct phases. Its largest phase determines its value up to a small relative error, since all other entries are at much smaller scales. In particular every block containing a peak gives at least half the product of the minimum branch weights times S, and no output exceeds a constant times S. There are 2r distinct blocks containing a peak, for every cyclic offset. For r sufficiently large no two outputs can sum to more than half the whole output. This excludes every such projection followed by [two-anchors.md](two-anchors.md), including depth zero. The number of peaks can be arbitrarily large.

**[assessment]** The density argument controls all phases together. The rank argument attaches a separate matching of size proportional to the supported peaks to the inequality. A sparse supported set still permits most of the global matching to sit elsewhere. The next question is whether one grammar can realize the full independent family of §4 with that concentration for every r and h. No contradiction with unrestricted ambiguity has yet been obtained.
