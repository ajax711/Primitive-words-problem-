# Independent audit of [the five-prime theorem](kk-five.md)

**[Written proof with finite cases, audit passed]** For each fixed positive count with at most five distinct prime divisors, the marker slice is context-free. The earlier audited reductions cover prime powers and the nonalternating cases. I checked the remaining alternating argument, including [large-blockers.md](large-blockers.md).

The two opposite pairing phases give the required odd offset. The mixed difference makes both remaining arrays additive on each grid. Fixing both nonzero grids before taking fractional ranks ensures the same order representation is used for both connectivity implications. The rank map preserves endpoint coincidences and the carry in either displacement. The checker requires connectivity on every residue before marking, which suffices for the fixed grids.

The row and column estimates, the parity exclusion at the two ends of the p-arc, and the separate 2310 case cover the stated large orders. The remaining displacement ranges exhaust the three small pairs. I reviewed the chord masks and component merges and rebuilt and reran [five_orders.cpp](../scripts/five_orders.cpp). All 2250, 750 and 2500 cases passed.

The resulting lower bound of 30030 concerns possible exceptional fixed counts. It does not decide unrestricted Q.
