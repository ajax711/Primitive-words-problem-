# A uniform obstruction to local gap adjustments

**[written proof]** Fix any binary CNF grammar G with L(G) ⊆ Q. No ambiguity restriction is imposed. We work with the chain representations of [graph-diversity.md §1](graph-diversity.md). The result concerns every parse and every choice of linear components and representations in it. A large multiplier means one proportional to gap scale, not just a period available somewhere in the grammar.

## 1. Statement

Prescribe any integer step bound w≥1 and any integer window radius R≥w. There exist an integer period h>2R+1, an integer modulus D≥1, distinct positive rational numbers q₀,…,q_{h−1} in (1,2), and positive constants ε,θ,κ,δ depending on G,w,R and the fixed decompositions. For sufficiently large m divisible by h, and N sufficiently large depending on m, consider
```
             a b^{x₀} ⋯ a b^{x_{m−1}},
             |xᵢ/N − q_{i mod h}| < ε,      D divides xᵢ.
```
Use linear distances in the gap list. A two-gap column is long if the distance of its endpoints is greater than w. Draw an edge for each **short** two-gap column (distance ≤w) with multiplier at least θN, and a loop for each singleton column meeting that threshold after the consolidation below.

Every parse has at least one of the following properties:

1. At least δm distinct long pairs carry a column with multiplier ≥κN.
2. At least δm centers i with this property. In the graph induced on [i−R,i+R], clipped to the input, the component of i has a nonzero left null vector for its columns, nonzero at i. In particular it has no singleton loop. From i there is a path of edges of length at most w per step to a vertex outside that interval, staying inside until the last step.

In the second case the null vector is nonzero at every vertex of that local component. Its signs alternate across edges and the entry ratios are fixed by their increments. No signed combination of the large short and singleton columns internal to the window can change just gap i. The constants are uniform in m. The theorem does not say a single δ works for all w,R.

This goes beyond a large matching: arbitrarily many independent small groups, even with arbitrary local comparisons inside each group, cannot account for every large change in these parses. Section 5 gives primitive near-squares in this domain that also escape any prescribed finite depth of the [two-anchor](two-anchors.md) pairing construction.

## 2. Columns and local changes

Keep the a leaves of the parse and their ancestors. Contract one-child chains. At each vertex of the resulting full binary tree, the chain just above it has a fixed linear description of the numbers of b's added before and after the marker interval of the vertex. There are finitely many descriptions: walks between grammar variables with b-only siblings have semilinear pairs of flank lengths. Choose a containing linear component for each chain, discarding columns adding a leading b before the first marker. Every choice of nonnegative integer multipliers is legal with those same interfaces. There are 2m−1 vertices. The number of columns per vertex, their entries, and all bases are bounded in terms of G. A pair joining gaps i<j comes from a vertex spanning precisely markers i+1 through j (markers numbered from zero), so each pair occurs at only one vertex.

For each gap and each singleton increment size consolidate all its units on one available occurrence, setting the other multipliers for that size to zero. This preserves the word, is legal at fixed interfaces, and never changes paired multipliers. Allow any choice of the retained occurrence.

Write Wᵢ for the window in §1. Call i adjustable if eᵢ belongs to the real span of the graph columns (short and singleton only) entirely in Wᵢ, using the threshold θN. There are only finitely many possible matrices up to translations and deletion of duplicate columns. Choose an integral solution for D eᵢ on each successful matrix by clearing denominators simultaneously. Let J≥1 bound the absolute coefficients. Pick a representative occurrence for each column used. Any one occurrence can participate in at most 2R+1 such solutions since its endpoint must be in each window.

Thus arbitrary simultaneous changes by multiples of D of magnitude ≤ρN on adjustable vertices, **with zero net change everywhere else**, are legal for ρ>0 sufficiently small, for example ρ=θ/(4J(2R+1)). Add the signed solutions with the appropriate integer factors. No multiplier decreases by more than θN/4. The argument works with any subset of the large columns designated as usable as long as it certifies the indicated adjustments.

Take h>2R+1 and choose q in the open cube off finitely many proper linear subspaces: in each consecutive window of ≤2R+1 phases, the restricted vector must avoid every proper column span of the corresponding dimension, allowing auxiliary unit columns as well. The phases are distinct there, so positive rational choices exist, also with all q entries distinct. Let λ>0 be a lower bound for these distances in the maximum norm. We may impose additional finite open genericity conditions as in §5.

At any vertex in a window, contributions from short paired columns below threshold and consolidated singletons below threshold sum to at most C_w θN, with C_w fixed, since each pair has boundedly many columns. This also bounds all short below-threshold contributions at a vertex, whether or not the other endpoint is in the window. Choose θ with C_w θ<λ/8. Now fix ρ as above and choose α,ε>0 with
```
                 10(α+ε) < min(ρ,λ,1).
```
Call a gap dirty if the total contribution there of **all** long columns exceeds αN. Call a gap bad if dirty or not adjustable. We prove that at least βm gaps are bad for a constant β>0.

## 3. Pumping with movable boundaries

Here the scale N may be much larger than m. We give the finite-state details to keep β independent of both.

Replace each contracted tree vertex by a rule emitting a left token, its two child trees (or its one marker at a leaf), then a right token. A token stands for the entire contribution on its side of that chain. Keep tokens even at weight zero. The rule stores the chain type, its endpoint variables, the terminal or branching production, which singleton multipliers are positive and which columns are designated large. The actual weights and multipliers accompany the particular tree but are **not** part of the finite labels. In the initial tree designate all large columns. On pumping, only the designations for short and singleton columns are needed.

We can impose the following checks by finite annotations, so that copying a context between two vertices with identical states preserves them.

* Track the vertex's number of marker descendants capped at w+1. A token can report its designated short columns with the signed offset to the other endpoint, since their distance is the number of these markers. It also reports designated singletons and the positive singleton sizes. Forbid positive singleton sizes repeated in one gap. Before the first marker require no positive contribution (use the first-marker flag and the restricted chain choices).
* Label each marker by its gap's phase modulo h and bad bit. Check phase succession, starting at zero and ending at h−1. For each gap collect the finite set of reported columns from its tokens, measured relative to that gap. Require that every gap labeled good has a successful adjustment test using the reports in its window. This uses a finite alphabet of gap summaries and bounded lookahead, hence is a regular check. Reports from the two ends of a column are made by the same tree rule.
* These regular checks on the token yield can be implemented by the initial and final automaton states at each subtree, with transitions verified at each rule. The capped subtree sizes and original grammar interfaces are included in the vertex state. Only the original tree must satisfy the numerical definition of badness. In copies, the good bits certify a span, not a numerical test on the new total.

Color each cut in the token yield by the last marker's phase and bad bit, the weight since that marker modulo D, and the integer part of that weight divided by αN. Use a special color before the first marker. The number of colors is bounded independently of m,N since the original weights are nonnegative and every gap is at most 3N. Include both exterior cut colors in the vertex state.

Suppose two equal-state vertices occur on a downward path and no marker in their intervening off-path branches is bad. The repeated context has yield v [hole] y. At least one of v,y contains a marker because the contracted tree is full binary. The inner vertex spans more than w markers: otherwise the capped counts could not agree. Pump to v^t [hole] y^t for t≥1, copying the original multipliers initially.

On each moving side (one with markers), both bounding cuts are in good gaps of the same phase, since the final marker there is good and the cut colors agree. All newly added markers are good. At a join between copies the gap consists of an end prefix and a start suffix. Its length differs from the original start gap by less than αN and agrees modulo D. The two outer pieces of the repeated side retain their old surroundings. This description also works if a bounding cut is immediately before a marker.

There is one potential problem: a side without markers can repeatedly lengthen one stationary gap. The following modification controls it.

* No positive singleton contribution occurs on a stationary side. Otherwise doubling the context would duplicate a positive size in one gap, forbidden by the preserved finite check.
* Every token on a stationary side comes from the ancestor chain of the hole, since each off-path subtree contains a marker. Its paired columns are long: all these ancestors span more than w markers. Keep the original multipliers on one occurrence of each such rule and reduce its paired multipliers modulo D on the extra copies. The partner tokens are on the moving side. The operation changes no designated short column or singleton. All contributions on the extra stationary copies are now bounded per token by a grammar constant, including bases. Their total is O_G(tm), and the stationary gap stays divisible by D because the side's original weight was zero modulo D by the cut colors.
* On the moving side every affected piece belongs to a good gap of the original tree. Each such gap loses at most αN from these reductions, or at most 2αN at a join made from two gaps. Its residue is unchanged. The stationary gap is distinct from the moving side's seams since the hole contains markers.

For fixed m we only need bounded t depending on m, not N. Take N so large that the extra stationary cost is ≤αN. Consequently every resulting gap is divisible by D and within (ε+3α)N of its phase target. Each good gap still admits its signed local solution, since the finite checks were preserved and all designated short and singleton multipliers remain at least θN.

Let l be the number of added markers per repetition, 1≤l≤m, divisible by h by the phase check. Choose t such that M=m+(t−1)l is divisible by more than m distinct primes not dividing hl. This is possible by the Chinese remainder theorem, and the maximum required t over l≤m is finite. For some such prime p no two bad positions are congruent modulo M/p. Indeed, otherwise choose an edge between bad positions for each prime. These edges form a forest: in a cycle all displacements except the one for p are divisible by the full p-part of M, contradicting closure. There are at most m bad positions.

Each orbit modulo M/p stays in one phase, since h divides M/p. Copy the bad length to its orbit if present, or any one length of the orbit otherwise. Every change requested is at a good position, divisible by D and smaller than ρN. By §2 these changes are legal simultaneously. We obtain a p-th power in G, impossible.

Finally let H bound the number of vertex states including cut colors. A subtree without bad markers has at most 2^H leaves. In the subtree connecting the root to k>0 bad markers there are k−1 binary branchings, and each of at most 2k−1 unary stretches sheds at most H subtrees without bad markers. Otherwise a repeated state would give the forbidden context. Thus m≤k+(2k−1)H2^H. This proves the claimed uniform β for large m.

## 4. Extracting paths or long edges

If at least βm/(2(2R+1)) positions are dirty, the total long contribution is linear in mN. There are at most C m columns of bounded entries, so a linear number have multiplier ≥θ' N for a sufficiently small fixed θ'>0. Each pair occurs with bounded multiplicity. Set κ=min(θ,θ'). Only short columns enter the local graph.

Otherwise at least βm/2 bad centers have no dirty gap in their windows. Each is nonadjustable. In its induced graph of short large edges and large singleton loops the component of the center is deficient, with a left null vector nonzero everywhere by the spanning tree equations. If no short large edge leaves this component for outside the window, the restriction of x/N to the component is within
```
                    α + C_w θ + O_G(m/N)
```
of its internal column span. These errors account respectively for all long contributions, the remaining small columns and the bases. The phase target on this subset is at distance at least λ from that proper span: extend its columns to the full window by adding independent unit columns on omitted vertices (include these auxiliary matrices in the genericity exclusions of §2). This contradicts the choice of constants and large N. There must be a short large edge leaving the window, proving alternative 2. Take δ smaller than the two resulting densities.

### Disjoint paths of prescribed length

Set R=w². In alternative 1 each endpoint can belong to at most 3/κ of the counted pairs because its gap length is at most 3N. Greedy selection gives a matching of size proportional to m. In alternative 2 take a simple escaping path from each center. It needs more than w steps. Its first w edges are inside the window, with the alternating null-vector signs. Choosing centers more than 2R apart loses a factor of at most 4R+1. Thus there are linearly many vertex-disjoint such paths, each of w edges. The constant may depend on w. Neither alternative permits all large changes to be implemented by separate groups of bounded size and bounded span on this family.

## 5. The same inputs escape bounded iteration of the earlier construction

Fix any depth k. Choose h as above and divisible by 2^k. For each d≤k and cyclic start in the h-list, form the result of d layers of absolute differences of adjacent disjoint pairs, on the 2^d consecutive entries starting there. Each result is positive after finitely many additional hyperplane exclusions: a zero would give a signed sum of distinct coordinates with coefficients ±1 equal to zero. This also covers any prescribed finite collection of choices of positive integer weights on the two arguments of each difference, applied uniformly at a given layer. Let μ>0 be the minimum result and U the maximum. Shrink ε so the results on the normalized actual gaps stay between μ/2 and 2U by continuity. The finitely many possible cut offsets are covered because each output uses a consecutive block from the circle.

For large m each resulting list, including depth zero, has total weight at least (m/2^k)μN/2 and maximum at most 2UN. No two chosen entries can then exceed half the total in sum. But in [two-anchors.md](two-anchors.md) the two selected lengths together must strictly exceed the sum of all the others. This prevents acceptance after any of these projections, irrespective of the block lookup parameter K. This exclusion concerns only that construction.

Take m=2n with n any sufficiently large multiple of h. Inside the open boxes around the repeated h phases, choose distinct positive rational first-half coordinates avoiding also the finitely many hyperplanes in [parse-inequality.md](parse-inequality.md) for this n. Clear denominators by a common factor P, giving the leading integer vector u. Use
```
                  x = L (T(u,u) + z)
```
with L divisible by both moduli and z any bounded integral perturbation with unequal halves. This is the earlier near-square form with its scale and perturbation multiplied by L divided by its modulus. Here the scale N in §1 is LTP. All requirements hold for sufficiently large T. Every such word is primitive by distinctness of the leading coordinates. If G generates Q, all these inputs must have parses. The earlier whole-parse inequality and the present alternatives then hold on the **same trees**. When using the cycle decomposition of parse-inequality.md, the bounded residual walks with retained vertices and used types give a finite family of linear components per interface, so they too are eligible in §2.

**[assessment]** Neither alternative yet contradicts the inequality. A dependency path escaping a window need not be in the particular component that witnesses the antipodal defect. The threshold N here is allowed to grow very quickly with m, since the proof uses the Chinese remainder theorem before fixing the final scale. No unconditional separation of Q from CFLs follows.

## 6. Forcing long edges alone on a repeated sequence of scales

**[written proof]** For every w there is also a family forcing a matching of at least c m long pairs, **without** the path alternative. The ratios of gap lengths are bounded independently of m, though the ratio bound here depends on G and w. Each gap grows on scale N.

Choose h>w, optionally divisible by 2^k as in §5. Choose h positive rational phases qⱼ>1, ordered in any permutation, such that each exceeds 8K times the sum of all smaller phases, where K≥1 bounds the column entries. Impose also the finite nonvanishing conditions in §5. Although well separated inside one copy, the phases repeat throughout the input. No individual gap can dominate the sum of the others for large m.

Set R=hw. Use exactly the adjustment test of §2 on this window, with threshold θ so small that C_w θ<1/8. Choose ρ as before, and α,ε with 10(α+ε)<min(ρ,1), decreasing ε also to preserve the strict ordering between distinct phases. Section 3 applies verbatim with the upper bound 3N replaced by (1+max qⱼ)N in the cut colors. That proof needs neither genericity on windows nor h>2R+1. Thus at least βm gaps are bad.

Suppose a center has no dirty position in its window. At any vertex reached from it in fewer than h short steps, all short neighbors are still in the window and none has the same phase, since h>w. Either this vertex has a large singleton or it has a large short edge to a **strictly larger phase**. Indeed, otherwise its length divided by N is at most
```
       α + C_w θ + O_G(m/N) + 2K Σ_{qⱼ smaller} (qⱼ+ε).
```
For the last term there are at most two neighbors of each smaller phase, and each incident contribution is controlled by the length spent at the other endpoint. This bound is strictly below the required q-value minus ε for sufficiently small ε and large N. Take ε small relative to 1/(Kh) as well.

Following larger phases therefore reaches a large singleton in at most h−1 steps. Its unit vector is in the local span. Going backwards along each two-coordinate column puts the preceding unit vector in the span too. Thus the center is adjustable and clean, so cannot be bad. This proves that at least βm/(2R+1) gaps are dirty. The long-mass argument and greedy matching in §4 give the assertion, with a matching constant independent of m.

The construction of primitive near-squares in §5 applies unchanged, as does the failure of every prescribed bounded depth of pairing followed by the two-anchor test. For a grammar generating Q this forces long links on **dense lists of growing gaps**, with the whole-parse inequality available at the same time. It does not force the long links to belong to the support of that inequality, nor does the matching constant stay fixed as w increases.

**[computational]** [check_distributed_gaps.py](../scripts/check_distributed_gaps.py) verifies the projection obstruction on 256 primitive 128-gap lists with one defect, using both repeated scales and a common large offset. It checks both cyclic pairings and weights (1,1), (2,1), (1,2) independently through depth three, totaling 66,304 nodes including the original lists. This tests §5's exclusion mechanism only. It does not test the pumping proof or claim genericity for a particular grammar.
