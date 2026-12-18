# Round 6 follow-up after the merged Rounds 6–9

**[assessment] Is Q context-free? Still open.** Neither a universal obstruction nor a grammar covering all primitive words emerged. No polynomial-ambiguity or non-context-free regular-slice resolution is claimed. This work began on 17 December, was interrupted by a usage limit, and resumed on 18 December after fetching the merged branch through b275611. The elapsed interval includes downtime.

## Strongest reviewed result

**[audited report]** For any fixed finite number of cut colors there is a bound p such that any primitive word with at least p marked positions admits one or two disjoint color-loop factors. Together they contain a mark, their linear hull contains at most p marks, and replacing both by k copies for any k ≥ 0 preserves primitivity. This closes G_sp. [Full proof](reports/sparse.md) · [independent audit](reports/sparse-audit.md).

The key is to vary a short companion of a long marked loop. For a fixed exceptional exponent, completion rigidity allows at most one bad choice in the separated case. The periodic case tracks the lengths between defects. To bound exceptional exponents uniformly, the proof compares translated copies of a long periodic match with the fixed exterior. Many exterior starts force the completion, while few give a bounded list of possible lengths. Opposite free sites need a separate equal-length pump. This controls single-word pumping, leaving arbitrary grafts between derivations unrestricted.

## One exact remaining lemma

**[conjecture, equivalent to Q not CF]** For every integer k ≥ 2 there exists a nonempty binary primitive word w such that every ordered binary parse tree yielding w with labels from {1,…,k}, label 1 reserved for the root, has the following property. Take exactly its observed rules A → BC at internal nodes and A → a or A → b at leaves. Starting at 1 these rules generate some u^e with u nonempty and e ≥ 2.

**[written proof of equivalence]** A CFG for Q in Chomsky normal form with start symbol absent from right sides would give a counterexample at its label count. Conversely, if the lemma fails for k, each primitive word has a tree whose observed rules generate only primitive words (empty output is impossible). There are finitely many rule subsets on k labels. The finite union of those safe languages is context-free and equals Q. Restricting the witnesses to 1y0y gives the stronger sufficient CL5 route of [grafts](reports/grafts.md). There is no uniform argument forcing those powers. Finite tests at one grammar size do not decide the lemma.

## How to read the remaining results

[Registry](REGISTRY.md) contains the two follow-up waves after the original registry. [Merge notes](reports/merged-followup.md) give the proof comparisons, including the omitted wraparound pair and why odd lengths transfer the seven-gap obstruction. [Two primes](reports/two-primes.md), [tower](reports/tower.md), [BIG](reports/big-followup.md), [ULP](reports/ulp-followup.md), [junctions](reports/junction.md) and [multiple cuts](reports/multicut.md) contain explicit witness families and proofs. These are **[written proof]**, without the independent audit given to G_sp. The 62 residual necklaces have [computational certificates](scripts/features.tsv). Nothing here modifies the earlier reports or claims a Lean verification.
