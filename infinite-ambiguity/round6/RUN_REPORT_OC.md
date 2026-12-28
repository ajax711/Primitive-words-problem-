# December 28 run report

**The unrestricted primitive words conjecture is open.** Work is in
`infinite-ambiguity/round6` on `claude/magical-allen-ch9hzl`.
All new claims below are written proofs awaiting independent review.
The supplied one-counter manuscript is an external input. The first
checkpoint was rebased onto the newer Round 7 and 8 work at f02f0bb.

## Main findings

* [Mixed tests](reports/mixed-tests.md), 4da23c5, and
  [joint obstruction](reports/joint-obstruction.md), 542402a. Equation
  (7) of the supplied paper gives a fixed synchronized code freezing
  counter answers. A forest rank bound and commuting differences separate
  Q from Boolean mixtures with bounded parse counts and the specified
  restricted path tests, even with letter-count advice.
* [Stack cost](reports/stack-cost.md), 801088f, and
  [affine spines](reports/affine-spines.md), 0c2f554. The same primitive
  input can force many stack-prediction errors, complicated paths and
  many period sets. [Flexible contexts](reports/elastic-contexts.md),
  a39765b, gives an independent obstruction for a common speed interval.
* [Log records](reports/log-records.md), c3f0b34. The Round 7 logarithmic
  lower bound can count distinct sets of period vectors, even in a
  grammar with exponential ambiguity.
* [Reflected columns](reports/reflected-columns.md), cfb7595 and
  [full 30](reports/full30.md), 6eca24c. A positive construction addresses
  the three-prime example reopened by Round 8. The proposed result is
  Q ∩ (a(ab⁺)⁺)^30 context-free. The two Z3 scripts returned three
  unsat results in total. No independently checked proof traces or Lean
  formalization. Use z3-solver 5.5.0 for check_reflected_columns.py
  and check_full30.py. Other scripts for this run use standard Python.
  Commands are in REGISTRY.md.

## Next work

Audit full30 first, particularly whether the length-difference witnesses
at two shared endpoints can always be implemented by the indicated
nested comparisons. For the unrestricted problem audit joint-obstruction
§§3–5. To get a negative solution requires a new reason why a single
grammar cannot realize the simultaneous costs. A CFG may use arbitrarily
many records and branch at every scale. The positive slice proof uses
a fixed finite list of section indices and does not provide a uniform
grammar as that list grows.
