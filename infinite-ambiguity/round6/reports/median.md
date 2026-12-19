# Where every parse must branch on three repeated blocks

**[written proof]** Let G be any fixed binary-alphabet grammar in Chomsky normal form whose language consists of primitive words. There are constants C and D (a positive integer) depending only on G with the following property.

Take any nonempty block U containing b and write m=|U|. Around a circle place three copies of U separated by runs of a of lengths g₀,g₁,g₂. Write R=max gᵢ−min gᵢ. Assume

* the three lengths are congruent modulo D,
* min gᵢ > 3C(m+R).

Take **any parse of any rotation** of this word. Mark one leaf in each copy of U, with the three offsets chosen freely. In the unrooted tree their median is the unique vertex at which their paths branch. Removing it separates the leaves into three consecutive circular arcs, each with one mark. There are three cuts, one between each successive pair of marks. Let vᵢ be the number of letters of gap i before its cut and uᵢ₊₁ the number after it. Thus gᵢ=vᵢ+uᵢ₊₁. If a cut is inside a block, one of these numbers is zero. Indices are modulo three.

Then **some uᵢ and some vⱼ are at most C(m+R)**. They are at different cuts. In particular at least two cuts are within C(m+R) letters of blocks, one near the end of a block and one near the beginning. No cut or parse shape is specified in advance.

There is further rigidity. Call a flank small when at most C(m+R).

1. If both flanks of one arm are small, the cut in the opposite gap is within O(m+R) of a fraction of that gap from a **fixed finite set of rational fractions** depending only on G, including 0 and 1.
2. If no arm has both flanks small, there is an arm with two large flanks receiving all but O(m+R) of the gaps on either side. Those two gap lengths must differ. On this arm the large independent pump directions in the proof below are all proportional to (1,1).

For example take U=b and gaps N,N,N+D. For arbitrarily large N the word is primitive by its three b's and unequal gaps. Every putative grammar for Q must parse it. Two median cuts are at bounded distance from markers, independently of N. In case 2 the arm between the two equal gaps is impossible.

## Why the median gives independent replacements

At the median a production A → BC has both children containing marked leaves and the third mark outside. The root has degree two and cannot be the median. The three factors, in circular order up to rotation, belong to the yield languages of B and C and the language of zx such that S derives xAz with terminal x,z. These are three fixed context-free languages for the production. For the third, reverse the root-to-A production path, appending the right sibling yields on the left and the left sibling yields on the right, as in [crossing.md §1](../../claude_round4-5_2026-11-18/reports/crossing.md). More explicitly the context variable for a left child can produce its right sibling followed by the parent's context variable, and for a right child the parent's context variable followed by its left sibling. The start-symbol context can terminate in the empty word.

**Every combination** of the three languages concatenates in this order to a primitive word, by substitution into the context and cyclic invariance. Only finitely many triples are involved. We use this independence even if the input grammar is highly ambiguous.

## Uniform control of two flanks

For one fixed factor language, freeze all letters of the blocks on that arm, marking even the a's inside blocks. They form at most 3m frozen letters, including its marked leaf. The two variable unary segments are separated by a frozen letter. Either may be empty, and we may keep an empty segment permanently empty. We obtain a representation
```
(uᵢ,vᵢ) = cᵢ + Σ λᵢⱼ Pᵢⱼ
```
with nonnegative integer coefficients, ||cᵢ||₁ ≤ K m, and distinct nonzero nonnegative integer columns from a fixed finite palette. Replacing the coefficients by any nonnegative integers preserves membership with all frozen letters unchanged.

Here are details of uniformity, adapting the [uniform skeleton argument](../../../context-free/old_campaigns/openai_2026-11-09_to_11-17/nov17_context_free_searches/tree_search_20261117.md). In a CNF parse of the nonempty factor retain paths to frozen leaves. There are O(m) branching vertices and leaves. Between these vertices, including the initial path, each production has a single continuing child and a unary sibling yield. Paths between given endpoint labels are finite-state walks emitting left or right unary lengths, since unary restrictions of nonterminal languages are regular by Parikh's theorem. For each endpoint pair the two totals therefore lie in a fixed finite union of linear sets. The left and right emissions on a path occupy the two slots immediately outside its frozen-leaf interval. Choose the component containing the actual totals, retaining the skeleton and the frozen leaf productions. Paths can be replaced independently. Slots that must stay empty have zero base and we remove periods touching them. The surviving path bases sum to O(m). Project into the two allowed slots and merge identical periods, placing any combined coefficient on a path supporting it. This proves the claimed representation. The palette and K can be chosen uniformly over the finitely many factor languages.

## Rank obstruction

Send each arm column (l,r) to the gap column l eᵢ₋₁ + r eᵢ in three dimensions. Take D divisible by the absolute values of all nonzero three-column determinants from this finite list (use 1 for an empty list). Fix B ≥ 1 exceeding the maximum absolute row sum of every invertible triple's inverse. Call a column active if its coefficient is at least B(R+1). The active gap columns have rank **less than three**. Otherwise choose an invertible triple P. The correction
```
P⁻¹ (g₀·1 − g)
```
is integral by the determinant choice, and has magnitude at most BR per coordinate. Applying it to those three coefficients leaves them nonnegative and equalizes the three gaps. Freezing the block letters makes the result a rotation of (U a^{g₀})³, a contradiction.

All base and inactive contributions total at most C₀(m+R) for a fixed C₀. Take C ≥ C₀ sufficiently large as specified below. If every left flank uᵢ exceeds C(m+R), choose one active column with lᵢ>0 per arm. The matrix of these three columns has determinant
```
l₀ l₁ l₂ + r₀ r₁ r₂ > 0.
```
The plus sign uses the odd cycle. Likewise every right flank cannot be large. Two small flanks of opposite kinds cannot be in the same gap by the lower bound on gap length. This proves the cut assertion.

## The two geometries

Relabel cyclically. Suppose u₀,v₀ are small. Then v₂ and u₁ are large. If one side of gap 1 is small, its cut is near 0 or 1 as a fraction. Otherwise both arms 1 and 2 have both flanks large. Each has a one-dimensional active span, since two independent columns on one and a column hitting the outside gap on the other would give rank three. Consequently v₁ = r u₁ + O(m+R) for a positive ratio r from a finite palette. Since u₁=g₀−v₀, this puts v₁ within O(m+R) of r g₁. Fractions larger than 1 can be replaced by 1 when approximating a point of the gap. This proves case 1.

Otherwise take u₀ small. The small right flank must be v₁, since v₀ is excluded by hypothesis and v₂ would be in the same gap as u₀. Thus v₀,u₁ are large and both flanks of arm 2 are large. We give the threshold detail to avoid inferring that a small flank is zero. Write L=m+R. The active columns of arm 2 have rank one, since a column from arm 0 hitting gap 0 would otherwise complete a basis. Their common slope r>0 satisfies
```
|v₂ − r u₂| ≤ (1+r) C₀ L.
```
Both u₂ and v₂ are within (C+1)L of min gᵢ. To force slope one we can require min gᵢ > C₁ L for a larger grammar constant C₁, since the nonunit palette slopes are finitely separated from one. The next paragraph removes the apparent dependence of C₁ on the small-flank threshold.

In fact the rank argument gives a column **on gap 0 alone**. If every active column from arm 0 hitting gap 0 also hits gap 2, and every such column from arm 1 also hits gap 1, the three columns, one from each arm including arm 2, have positive determinant. Thus one is supported on gap 0 alone. Together with the positive two-coordinate column on arm 2, this forces every active column on arms 0 and 1 to be supported on gap 0 alone by rank. Hence u₀ and v₁ are bounded by C₀ L, independently of C. Choose C once with 3C larger than all the thresholds needed above using C₀ in place of C in the proximity estimate. Then r=1. Finally, if g₁=g₂, adjust the active gap-0 singleton alone to match them. Include all positive palette entries in the divisibility defining D and take B≥1 as above. The adjustment is integral and has magnitude at most R. This again produces a cube. Thus g₁ ≠ g₂.

**[assessment]** The argument constrains a node present in every parse. It does not force an impossible position. A product can still isolate a marker or test unequal adjacent gaps. The proof uses the actual three independent arms of a median, which the arbitrary two-factor theorem does not supply.

## Sharpness on the three-marker slice [written proof]

All examples below are actual three-way products over the binary alphabet. In each, take the indicated three languages independently and concatenate in the order 0,1,2. A grammar can give them the required median by starting with the first arm followed by a variable producing the other two. Converting the arm grammars separately to CNF preserves that branch. Each string has exactly three b's, so unequal circular gaps suffice for primitivity.

* The O(R) allowance is necessary even for m=1. Use arms a^t b a^{2t}, a^u b a^v, a^{2s} b a^s with t,s,u,v positive. Their gaps are 2t+u, v+2s, s+t. The sum of the first two exceeds twice the third. Set t=s=N and u=v=R with N arbitrarily large relative to R. Every flank is at least R, and R can be an arbitrarily large multiple of D.
* Any fixed rational fraction r strictly between 0 and 1 is possible in case 1. Use b, a^t b a^{rt+e}, a^{(1−r)s+f} b a^s with t,s positive multiples of the denominator and e,f positive. The middle gap exceeds the convex combination of the outer two with weights r,1−r. Set t=s=N and choose e+f a fixed multiple of D. The middle cut fraction tends to r.
* The third cut can move freely in case 2. Use b a^u, a^v b, a^t b a^{t+e} with u,v,t nonnegative and e positive. The last two gaps differ. Fix t=N, e=D and u+v=N. Every choice of u gives the same word and a permitted median. Taking u and v proportional to N keeps both large.

The languages in these examples are CF by matching fixed numbers of a's on either side of b per recursive step and adjoining regular tails. Thus the determinant argument cannot simply be strengthened to forbid both geometries, to replace O(m+R) by O(m), or to quantize the third cut in case 2.
