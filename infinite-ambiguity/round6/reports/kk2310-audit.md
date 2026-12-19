# Independent audit of [kk2310.md](kk2310.md)

**[Written proof with finite cases, audit passed]** The slice is context-free for every fixed positive marker count whose radical divides 2310. This uses the previously audited positive projection and divisor induction. A root must start at a marker, including when some gaps are empty.

I checked the new half-turn reduction, the three translated witnesses for d=3 and the two-visible-prime case. In the latter, the alternating kernel is controlled by an omitted residue or by the zero orbit sum for an odd hidden prime. Uniform tests may have a visible blocker. The six-site search allows that possibility, restricting coefficients outside the blocked class only to full orbits. With a diameter, the two exceptional grid counts each leave at most one bad generator step on the r-line, which has at least two unequal steps.

I reviewed and reran all three checks. The six-site search rules out a pairwise-intersecting assignment for all 588 lists. The odd triple search covers 1,493,460 placements, allowing coincident fractional parts. For alternation the graph edges encode the two CRT coordinates on each fixed grid. Connectivity propagates zero by additivity in both passes. The six rows of counts were reproduced, including 40,710 unmarked starts in the first row. The second pass succeeds for every phase.

These are separate fixed-count statements. Neither a grammar uniform in the count nor a negative result for unrestricted Q follows.
