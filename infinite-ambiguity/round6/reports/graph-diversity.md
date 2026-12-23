# Exponentially many different gap graphs are necessary

**[Written proof, uses the token lemma in uniform-pairs.md §1]** Fix any binary CNF grammar G with L(G) ⊆ Q. No condition on ambiguity is used. We associate a graph to each parse starting at an a, with one vertex per gap. A loop marks an independently increasable gap. An edge records two gaps that can be increased together. The graph forgets the amounts, slopes, multiplicities, labels and tree shape.

There exist integers N₀ and R>1 and constants p, ε, c>0 with p<1 such that the following holds for every N≥N₀ and every sufficiently large n. Independently put length RN in each gap with probability p and N otherwise. For **every** fixed graph F on the n labeled vertices,
```
 Pr[there exists a G-parse whose graph differs from F
    by at most εn edge additions or deletions] ≤ exp(−cn).
```
An edit may also add or remove a loop. The constants are independent of F,n,N. In particular if G generates Q, even choosing just one parse per primitive input on these two gap lengths requires exponentially many graphs at pairwise linear edit distance. This is diversity **across inputs**, with no implication that a single input has many parses.

## 1. A fixed finite description of the possible increments

Keep the a leaves of a parse and their ancestors. Suppressing one-child steps gives a binary tree with n leaves. There are at most 2n−1 chains of one-child steps, counting the chain above the first branching and allowing empty chains. The steps in a chain add b's to the two sides of the same marker interval, thus in a fixed pair of gaps. Before the first marker we allow a dummy gap 0 of forced length zero.

For every pair of endpoint variables, the possible pairs of total flank lengths of a chain form a fixed semilinear set. Indeed follow a finite walk of binary rules from the upper to the lower variable, requiring the sibling to derive only b's. Its possible unary lengths are regular by Parikh's theorem. Emit that many copies of a left or right symbol as appropriate. The walk language is regular and its Parikh image gives precisely the totals, since the right attachments only reverse order. Include the empty walk when applicable.

Fix finite linear decompositions once and for all, omitting zero periods. For each actual chain choose a containing component and a representation by its base and nonnegative integer multiples of its periods. All choices work in the theorem. A chain touching gap 0 has zero base there and we discard periods touching 0, whose multipliers must be zero. Every simultaneous choice of the remaining multipliers still gives an accepted word by replacing the chains at their fixed interfaces. Put a loop at each vertex with a one-coordinate period, and a simple edge for each two-coordinate period, including available periods of multiplicity zero. There are fewer than 2n simple edges. Let K≥1 bound all entries in the finite decompositions. Each edge contribution at one endpoint is at most K times its contribution at the other.

We need one fixed token CFL, independent of n. Take D a common multiple of all positive singleton increments (use 1 for an empty list). Reduce each singleton multiplier modulo D divided by its increment. Record its bounded remainder as rigid weight and put a flexible token of **zero** base weight in that gap, allowing any multiple of D. Equivalently emit a zero-weight flag even for multiplier zero. Two-coordinate periods give rigid weights for the selected multiplicities. This is a CFL: at each chain choose its component and singleton remainders in finite control, emit the base and remainders on the corresponding sides, and use one wrapping production per two-coordinate period to emit its two weights on opposite sides, iterating freely. Then pass to the branching rule or marker at the lower endpoint. The first-marker restriction can be enforced by tracking whether the interval contains the first marker, allowing no emission on its external left. Emit positive rigid weights as strings of unit tokens. Each expansion is sound by the chain description.

The [token lemma](uniform-pairs.md) §1 still applies to zero-weight flexible tokens. Its proof uses nonnegative prefix weights, the presence bit for flexibility and the marker count. An empty-weight token remains a leaf in the token grammar. A light gap capable of reaching N still needs a flexible token. No estimate on the number of tokens in a gap is needed here. Consequently for some δ>0 and all large n, at least δn gaps have rigid weight >N/2 whenever the weights are congruent modulo D and all gaps can reach lengths ≥N in that residue. The sum of bases and singleton remainders over the whole word is at most Bn for a grammar constant B.

## 2. Many vertices must lack loops on typical inputs

Choose R≡1 modulo D, to be fixed below. Write S for vertices without loops. For each edge whose endpoints both have loops, reduce **every** associated multiplier modulo D. This preserves residues and only decreases the rigid weights. At a looped vertex we can recover the original length by its flexible token. No other vertex changes. The new total of bases, remainders and reduced edge contributions is at most B' n for another fixed constant, because each chain has boundedly many periods. All remaining edge contributions touch S, so their total is at most (1+K) times the original total length on S. Thus for M long gaps in the input,
```
 δ n N/2 ≤ B' n + (1+K) N (|S| + R M).
```
Set a=δ/(8(1+K)), decreasing δ to at most 1 if necessary. For N≥8B'/δ and RM≤an we get |S|≥2an. This estimate holds for every parse of this input. The order of choices matters: a is independent of R.

## 3. High gaps with small neighbors

First consider any fixed reference graph J having fewer than 2n simple edges and at least 2an vertices without loops. Choose an integer d≥4/a. At least an vertices lack loops and have simple degree ≤d, by the degree sum. Call these centers. Now fix R≡1 modulo D with R>2Kd and take p=a/(2R). Except with probability exponentially small in n we have RM≤an by the binomial tail bound.

Let H>d be a constant to be fixed. Call vertices of degree >H hubs, at most 4n/H of them. A center is selected if it is long and every nonhub neighbor in J is short. The expected number selected is at least bn where b=ap(1−p)^d>0, independent of H. Changing a single length changes the count by at most H+1 since hub lengths are ignored. By the bounded differences inequality the probability of fewer than bn/2 selected centers is at most
```
                     exp(−b²n/(2(H+1)²)).
```

Suppose a parse graph differs from J in at most bn/16 edits. Discard selected centers incident with any edit. At least bn/4 survive on the high-probability event. Each still lacks a singleton increment, has length RN, and can receive at most KdN from its nonhub neighbors. Across all survivors, the contributions from hubs total at most 4K n RN/H, since each hub spends at most RN across all its edges. Thus the original bases alone must satisfy
```
                  B n ≥ (bn/4)(RN−KdN) − 4K n RN/H.
```
Take H>max(d,64K/b) and N large enough that bRN/16>B. This is impossible. The argument uses the hub set of J throughout, so changes in degrees elsewhere do not affect the bound.

For an arbitrary F, set ε=b/32. If no graph satisfying the two reference conditions lies within εn edits, only the exceptional event RM>an can contribute. Otherwise fix any such J before drawing the input. Every graph within εn of F lies within bn/16 of J. The preceding concentration bound now proves the theorem, absorbing the sum of the two tail bounds into exp(−cn) for large n.

## 4. Consequences and limitation

Under this product distribution the gap list is primitive with probability tending to one exponentially fast. For a proposed period m dividing n with m≤n/2, revealing the first m bits forces all remaining bits, with probability at most max(p,1−p)^{n/2}. Sum over at most n choices. The two gap lengths are distinct, and the a markers force the same power criterion on the binary expansion.

If G generates Q, take any one parse per primitive list, with any permitted graph choices. A maximal family of chosen graphs at pairwise distance >εn covers all the chosen graphs by its radius εn balls. It therefore has size at least (1−o(1))exp(cn). More generally any selection of exp(o(n)) reference graphs, even with linear edit tolerance εn, covers only exponentially small probability mass.

This excludes a uniform construction using few fixed patterns of available increments, even with arbitrary numerical choices inside each pattern. A CFG can itself have exponentially many tree shapes and choices of chain components. The count alone gives no contradiction. The question left by this proof is whether those patterns can be selected by one finite grammar while every permitted choice of the chain multipliers remains sound.

## 5. A sound grammar attaining exponential diversity

The exponential order itself is possible even for an unambiguous grammar inside Q. Take n divisible by four, consecutive disjoint pairs of positive gaps, the first pair equal and all remaining pairs unequal in either direction. A power with root of d markers would induce period gcd(n/2,d) in the pair list, by shifting 2d markers. For even d the sharper shift by d markers gives period d/2. For odd d we have d | n/4, so d<n/2. Thus either kind of proper root repeats the unique tie, impossible.

Use disjoint variables for the three comparison signs. For a pair of gaps of lengths i,j generate the first marker, then
```
                  b^{min(i,j)} a b^{min(i,j)}
```
with the positive matched recursion C → b C b | b a b. In the strict cases attach a nonempty unary run on the larger side, outside the recursion but after the first marker on the left. Use a right-linear grammar for the extra run. Concatenate a tie, one strict pair and any number of two-strict-pair groups. The markers and signs determine all choices, and the difference and minimum determine the two lengths uniquely.

For clarity one can use CNF rules A → a, B → b, C → B D, D → C B | E B, E → a, with separate copies per sign. The strict middle is F → U C or F → C U according to sign, where U → B U | b. Pair roots have rules P → A F or P → A C for the tie. Combine the two strict alternatives by copying their root rules into one strict-pair variable, and use binary concatenation for the list (one initial tie followed by an odd number of strict pairs). The chain to the second marker in each pair has base (1,1), matched period (1,1), and, for strict pairs, one extra unit of base and a singleton period at the larger endpoint. These are exact linear components for those interfaces. No chain between pairs adds b's.

On the same two lengths N,RN, take the initial tie short. Every subsequent orientation is possible independently. The graphs contain all pair edges and a loop on precisely the larger endpoint of each strict pair. Two orientation strings differing in t places therefore give graphs at distance 2t. For m=n/2−1 orientation bits, greedy deletion of Hamming balls of radius floor(m/4) retains exponentially many strings: a ball has at most (4/3)^m 3^{m/4} < 2^m elements by the binomial theorem, with an exponential ratio. This example occupies exponentially small probability under the independent sampling in §3. It realizes the packing conclusion alone, leaving the full coverage requirement intact.

**[Finite check]** Enumerating all lists over {1,2} for n=4,8,12,16,20 and filtering for the stated tie condition gave 4,16,64,256,1024 lists respectively. For each binary expansion w the string (ww) with its first and last letters removed did not contain w.
