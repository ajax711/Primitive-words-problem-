# A common family escaping finite collections of local numerical tests

**[written proof]** Fix any finite collection of machines of the kind below, and any binary CNF grammar G. There are arbitrarily long primitive near-squares on which all the machines fail, even after rotating their output. If G generates Q, one can choose such an input requiring linearly many independent peak comparisons in distinct G-parses, with each comparison connecting opposite peaks by long links as in [phase-links.md](phase-links.md).

This is a limitation on a class of tests, not on all context-free languages. No claim is made that arbitrary grammar parses reduce to these machines.

## 1. Machines

A machine reads a circular gap list from any marker, visiting each position once, with a finite state that must return to its starting value. At a position it inspects a window of fixed finite radius. From the state and a finite list of Presburger predicates on the window, it deterministically chooses the next state and emits a bounded list of rational affine functions of the entries in the window. Their values, concatenated in traversal order, form the output. Empty individual emissions are allowed. The start state may be guessed, so all cyclic runs must be considered. We can include either reading direction by reversing the input order in the argument.

The permitted acceptance tests on a nonempty output are:

* Two selected nonnegative weights sum to more than half the total, with every output weight nonnegative. This includes the necessary dominance check of [two-anchors.md](two-anchors.md).
* In a rotation of the output the total has strict sign opposite to all nonempty proper prefix sums, allowing zeros among those prefix sums. This includes [alternating-cut.md](alternating-cut.md), by using a pair clock, emitting one signed difference per pair.

Also allow the two-anchor test on any **nonnegative integral** output interpreted as a gap list. It implies the first test. These machines include arbitrary fixed-depth adjacent weighted differences with cut choices, grouping into fixed strides by a clock, and fixed piecewise-affine combinations with Presburger cases. The theorem is about rejection of these tests even if the transformation itself would not preserve powers. Empty outputs reject.

## 2. The inputs and the invisible perturbations

Choose h larger than all window lengths. Take 2r blocks of h phases. Let P be a common multiple of every positive integer up to the largest machine state count, and take r an arbitrarily large multiple of 2P. The first half has n=rh positions. Choose scales as in [phase-links.md §§2–3](phase-links.md), so distinct phases have widely separated sizes, and each occurs once per block. The entries at occurrences of a phase may differ slightly. The unperturbed list consists of two identical halves, multiplied by a common large scale. Allow a perturbation only on first-half peaks, of the form L₀ z, with z an integer r-vector satisfying
```
                Σ_{j ≡ a mod P} zⱼ = 0       for every a mod P.
```
Index j denotes block number, starting at zero. This space E has dimension r−P. Choose L₀ divisible by the moduli of phase-links.md and by all congruence moduli of the machines after Presburger elimination. Perturbations come from an arbitrarily large but fixed box before the final scale goes to infinity.

Each predicate at a given phase now has the same truth value throughout the input and on its unperturbed square. Indeed each linear inequality with a nonzero coefficient is decided by the largest scale with nonzero coefficient, as the phases in the window are all distinct. Choose the successive ratios large enough for the finite coefficient list. Constant tests do not vary. All congruences are fixed by divisibility. This remains true across the circular seam.

A full block induces one fixed state map from any fixed phase, and a returning run lies on a cycle of this map of length at most the number of states. Hence all chosen instructions, emission lengths and affine coefficients repeat every P blocks. This includes runs started anywhere, since the argument can begin at any phase of a returning run. It does not require the numerical emissions themselves to repeat. If the machine emits anything, each half produces the same positive number of output entries.

## 3. Why neither test can succeed

For the dominance test, a given affine slot recurs 2r/P times. If it has any nonzero coefficient, the highest participating phase dominates uniformly. With the allowed small variation and sufficiently large ratios, all those values have the same strict sign and their magnitudes differ by a factor at most two. A constant slot is exactly repeated. Thus for a nonnegative output with positive maximum M the total is at least (2r/P)M/2. For r>4P this prevents dominance. An all-zero output cannot pass.

For the prefix test, the total over a returning run is affine in the full gap list with peak coefficients periodic modulo P. It is unchanged by z∈E. On the square its two output halves are identical. In particular a rotation starting at **any output entry** has prefix sum over exactly half the output equal to half the total. After perturbation that sum changes by at most a bounded amount for fixed h,r and box.

For precision about small totals, use the generic choice of rational leading coordinates from phase-links.md §3 in the full first half. Exclude also the zero sets of every nonzero linear part of an output total restricted to doubled leading lists. There are finitely many instructions and runs for these fixed lengths. These additional proper hyperplanes cannot exhaust the open box. If the linear part is nonzero on the chosen list, the half-output prefix has the same strict sign as the total for large scale. If the linear part is identically zero on doubled lists, the coefficient of each individual input position must be zero, since corresponding positions in the two halves have identical coefficients. For this last case one must also check prefixes across the two ends of a window: full-output coefficient cancellation alone does **not** make half-output perturbations vanish.

## 4. Constant drift and cancellation at boundaries

We handle this last case by imposing at most one extra homogeneous linear equation per circular run. At a fixed phase-zero boundary the state determines the entire run, so there are at most the sum C of the state counts many runs over all machines, counting each direction separately.

Discard the constant parts of the emissions temporarily. The linear emissions sum to zero identically, even on lists that are not doubled, when the instruction sequence is held fixed. Thus their cyclic prefix heights H(c) at output cuts c are linear forms, determined up to a common additive form. On doubled input the heights agree at opposite cuts. In making the generic choice above, exclude also accidental equalities of these heights on the doubled leading list. In other words, for each pair of cuts exclude the zero set of their difference unless it vanishes identically on doubled lists.

The constant drift is the sum of the constant parts of the full output. Zero drift cannot pass. For positive drift, a successful start would have to be a **maximum** of the leading heights: any higher leading height would give a positive proper prefix at large scale. For negative drift it must be a minimum. Choose one such extremal cut c per run. Write c* for the cut half an output later. Require
```
                        (H(c*) − H(c))(z) = 0,
```
where z is embedded in the full list at first-half peaks. This equation suffices for **every** tied extremum of the same kind.

Indeed let d be another tied extremum. Each cut is associated to the input position emitting the next slot, even if a single position emits several slots. Replace d by d* if necessary so that the shorter circular input distance to c is at most n/2. The corresponding arc between these two output cuts uses windows in a circular input interval of length at most n/2 plus twice the fixed radius plus two, strictly less than n for large r. Use the arc in either direction, since the total linear form is zero. Its sum vanishes on doubled lists by genericity of the tie. No two positions of this interval are opposite, so its sum vanishes identically on **all** lists. The translated arc between the opposite cuts also has zero linear form. Hence the half-output difference at the original d is the same as that at c, up to sign. This proves the assertion even with empty emissions between cuts.

The half-output prefix at every candidate start now has sum exactly half the nonzero constant drift, excluding success. All equations are rational. Let E' denote their common kernel within E. Its dimension is at least r−P−C, and every bounded perturbation in E' escapes every test for all sufficiently large scales.

## 5. Using the surviving directions in one grammar

Choose r large and use the fully generic first half as above, with scales separated as in phase-links.md. Every nonzero perturbation in E' is primitive for sufficiently large scale: distinct leading gaps force any proper divisor period to be the half-turn, which the perturbation breaks. The unperturbed square also fails the tests. In fact both words have the same letter counts by the defining sums in E. Thus Boolean combinations of the specified success bits cannot decide primitivity either.

If L(G)=Q, repeat the finite-box argument of phase-links.md §4 on the rational space E'. The finite list of candidate normals restricted to E' must span its dual, by testing a nonzero integral vector in the annihilator of each possible nonspanning subset. For every possible basis include a common integral positive witness, obtained by solving the system with all right sides one in rational coordinates and clearing denominators. These finitely many vectors fix the box before the final scale. The same-record replacement then realizes at least dim E' independent restricted normals on a **single** surviving primitive input. They remain independent on the first-half peak positions, so a nonzero minor assigns distinct peak positions with paths to their antipodes. This proof allows all circular runs, h and r to be fixed before choosing the generic leading vector. The periodic instructions in the separated box are already fixed by the phase order and congruences, so choosing the vector before imposing the extra equations on z is legitimate.

The gap is the passage from a finite set of such local machines to an arbitrary grammar. The grammar may choose a different nonlocal pattern of comparisons for each input. Neither the finite-state assumption nor the fixed window bound follows from being context-free.

**[computational]** [check_local_probes.py](../scripts/check_local_probes.py) checks a boundary example for constant drift. For the doubled list 1000·(10,4,3,5,6,8,2,1) repeated twice, the output xᵢ₊₁−xᵢ+1 fails the prefix test. Moving 100 units from index 2 to index 0 makes the test succeed, whereas moving them to index 4 leaves it failing. Both changes preserve the total and yield primitive lists. This illustrates why preserving totals alone would not prove §4.
