# What changes after merges #2 and #3

[assessment] Read against b275611. Report numbers below refer to the merged files in this directory. The unsolved question remains whether Q is context-free.

## A sharp answer to r9_ulp §3.4 [written proof]

Fix **one** canonical factorization as in r8_tower §§1–2. Assume all finite nonempty factor lists are realizable by concatenation and powers factor as repeated lists, including their roots in the domain. This holds for positive-drift first passages and separately for excursions at the cyclic minimum. For either scheme, a finite family of type maps admits sound operators covering every primitive class in the domain **if and only if at least one individual map is injective**, when the type-language tests are unrestricted.

Here is the missing construction even when the joint encoding is injective. For each of k ≥ 1 noninjective maps choose two distinct pieces f_i,g_i that it identifies. Choose distinct primes p_i, all larger than k, set P = ∏ p_i and m = kP. Fill positions in the i-th residue class mod k (0 ≤ i < k) by

    F[i + k j] = f_i if p_i divides j, and g_i otherwise,    0 ≤ j < P.

Translation by m/p_i changes only row i, and it changes that row somewhere. All other rows are fixed because their primes divide P/p_i. Thus the i-th type list repeats p_i times. Yet the list F is primitive. Any period preserves the nonempty set of positions changed by translation by m/p_i, contained entirely in row i. So it is a multiple of k. Writing it as k h, the singleton zero residue in each row forces every p_i to divide h, so m divides the period. This also handles identical collision pairs in several rows. The concatenation is primitive by power compatibility, while no sound operator in the family can accept it even up to rotation. Indeed accepting a repeated type sequence would also accept the power obtained by repeating representatives of one period. Varying the primes gives unbounded lengths.

Conversely, an injective map permits the test “the type list is primitive,” by canonical factorization. This is only an existence claim about arbitrary tests. It provides no grammar for the test. The negative direction strengthens U2 without assuming a common collision. It says nothing about a union using different cut schemes on the same word. Compare the sharp alphabet bound in relabel.md.

## Two corrections with explicit witnesses

**r8_slice §§2–4 [written proof].** The block equivalence B1 holds. The listed forward linear comparisons omit cyclic edges. On x x y x y y the square pair (2,5) and cube pair (2,6) share block 2. At any differing offset of equal-length x,y, block 6 is the previous cube neighbor, so compare its prefix and block 5's suffix. Both counters may use the same letter. H′ only addresses its restricted linear ranges. Co-sparsity alone also gives no pumping theorem. See two-primes.md for the full marked-segment proof, including unequal lengths. It proves CF for the entire slice without asserting CF of a difference of two CFLs.

**r7_utower §§1–3 [written proof].** Its finite search used at most five gaps, short ordinary pumps and finitely many exponents. The inference excluding all bounded slices fails. The seven-gap proof in tower.md applies also to the mixed T/U tower defined in r7_utower §1. On odd length the absolute drift is odd and positive, and the next length is that absolute drift. Therefore no balanced step ever occurs. The regular filter of tower.md contains only odd lengths and enforces this after deletion too. This proves non-context-freeness of that mixed tower, without contradicting the tabulated finite searches.

## Other dependencies [assessment]

- r9_residue §3 correctly permits substitution at matching nonterminals without shared coordinates. Its induction uses subtrees with arbitrary nonterminal roots. The position-count barrier of r8_bar4 cannot rule out that closure. The independent regular-context substitutions in splice.md still require a restricted context language.
- r9_bigpda §1 forces the tail generator to vanish by its two-coordinate support bound. This applies to the fixed rotation. It gives no converse to closure under cyclic shifts. Theorem NI there is scoped to the four-block slice, so the registry's broader exclusion of all bounded-slice approaches is unsupported by that argument.
- The separation in features.md supplements r8_tower's collision theorem by simultaneously treating bounded fold tests. The seven-gap result concerns the specified deterministic tower only. Neither implies a negative result for arbitrary CFGs.
