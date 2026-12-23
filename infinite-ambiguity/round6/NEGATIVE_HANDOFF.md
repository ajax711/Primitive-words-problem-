# Continuing the negative direction

Read [ordered cuts](reports/ordered-cuts.md) after central rigidity. The new splice handles arbitrarily large offset changes when unilateral gap additions can repair the deficits in an acyclic order. For a common nondegenerate central triangle with all three pumps and fixed witness residues, different normal lines force all three offsets to move strictly together. In the acyclic case even the second largest absolute change is bounded independently of N. The next targets are the directed cycle and missing pumps. Try assessing whether a surplus at the first switched seam can be cancelled via a large signed adjustment elsewhere in the unswitched parts. Do not assume one-sided pumps exist. Run `python3 scripts/check_ordered_cuts.py` for the order check.

Work in `infinite-ambiguity/round6` on `claude/magical-allen-ch9hzl`. Read `infiniteambiguityprompt.md`, the top of `RESTART_RESULTS.md`, then `reports/parse-inequality.md`, `reports/joint-rank.md` and `reports/central-rigidity.md`. The open target is to rule out **every** CFG for binary primitive words Q. All fixed marker counts are already CF. The new results are written proofs awaiting independent review. Finite differences of a union of affine sets force one word near a squarefree R-fold repetition whose large parse adjustment spaces intersect exactly in the identical-frame space. In the square case every parse has one antisymmetric normal, and the same input needs n independent normals for 2n markers. Deleting any one central branch preserves the projected large span, so parses with the same central production, marker cuts and nearby congruent offsets can actually be spliced and must have the same normal line. Attack the escaping case of different central descriptions, especially comparable gaps with many prime factors. Try to exploit how the same nonterminal can be used at different marker cuts across inputs. Do not assume one parse can use another’s columns, or that the offset tolerance is uniform in n. Read `reports/two-anchors.md` before using dominant gaps and `reports/prime-packets.md` before reducing stack behavior to bounded summaries. Save and push new work in round6.

## Concrete checks

Run these from round6. They use only Python's standard library.

    python3 scripts/check_joint_rank.py
    python3 scripts/check_central_rigidity.py
    python3 scripts/check_prime_packets.py

The second check finds counterexamples immediately if deletion is extended beyond half the circle. The first checks the combinatorial ingredients, not the Euler trail or grammar arguments. In joint-rank §5 distinguish full rank on a direct sum from full rank separately on each summand.

## One candidate next step

Fix a central production and marker triangle. For each of its three parts consider all realizable triples consisting of the interior gaps and the two partial boundary lengths, with the exterior treated as a context from the start to the central nonterminal. These sets combine independently at the rule. For fixed marker count they are semilinear. A mixed choice whose opposite gap differences can be cancelled by the outside columns would generate a square. Seek an obstruction to covering all generic comparable near-squares by these products **uniformly** in the marker count. The crucial extra constraint is that the same part language recurs for every triangle with that interface. A bound that depends arbitrarily on the marker count cannot contradict the fixed-count constructions. This is a research direction, not a proved reduction to a smaller class.
