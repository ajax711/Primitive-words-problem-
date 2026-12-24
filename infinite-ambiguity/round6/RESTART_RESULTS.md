# Round 6 restart, December 18–23, 2026

**The context-freeness of Q remains open.** This run proved the arbitrary-language product conjecture from the previous campaign and found a separation when a product must center its cut near a square mismatch. Neither result decides whether arbitrary cuts with context-free factors suffice.

## What unrestricted parses must contain

[Cycle window](reports/cycle-window.md) eliminates the third case of modular-interior. For every fixed α>0 and order threshold R, every sufficiently long divisible near-square parse has linearly many independent bounded-support dual inequalities nearly tight at one or linearly many disjoint bounded-support congruences at one prime power ≥R. The first pump on the cycle's own tree bounds cycle length before a larger finite prime cutoff is chosen. Then a second pump uses that bound. Read §§2–4 and the cited modular-interior and prime-forests steps. Written proof awaiting independent review. Run `python3 scripts/check_cycle_window.py`. The unresolved issue is coverage by the union of shapes. Density and support bounds depend on α,R.

[Modular interior](reports/modular-interior.md) replaces the small-prime source count with actual congruences modulo arbitrary fixed prime powers, and separates the remaining large-prime component case. Read §§1, 3 and 4. A window with no internal primitive modular row has uniquely determined reduced labels for fixed boundary residues. Comparing equal-length loop insertions forces interior periodicity after reduction. Run `python3 scripts/check_modular_interior.py`. Written proof awaiting independent review. The constants depend on the target congruence order and comparison height. Full-rank components without a bounded cycle certificate and the narrow cone case remain possible.

[Prime forests](reports/prime-forests.md) removes depth and signed-record assumptions from the arithmetic argument. Read §§1 and 7 for the unconditional alternative on divisible near-squares. Every parse has linearly many bounded seedless source components at some small prime or linearly many independent bounded-support dual inequalities nearly tight at one. Constants depend on α and the seed test size. Forests are chosen separately for each small prime. Check §§3–5, including characteristic p and the sparse seam argument in branching-contraction §5. Run `python3 scripts/check_prime_forests.py`. Written proof awaiting independent review. The witnesses can coexist with full near-square coverage locally. A next target is how they fit together across a single grammar.

[Stationary debt](reports/stationary-debt.md) strengthens robust-cone for near-squares. Count exceptional signed partial totals by distinct gaps, so a single persistent gap can no longer account for many exceptions. A modulus computed after selecting a context suffices for the drift concentrated at that gap. Read robust-cone, then branching-contraction §5 for the sparse modular step. Check §§3–5 independently and run `python3 scripts/check_stationary_debt.py`. Written proof awaiting independent review. The moving-boundary mismatch and failure of a fixed-radius box remain open.

[Robust cone](reports/robust-cone.md) is independent of the path assumptions. At any fixed radius, either linearly many gaps must be fixed to fit a simultaneous box in the column cone around one, or linearly many signed partial totals escape any fixed number of records. The proof uses two-variable support functions, approximate telescoping and orbit mass separation. Check the stationary-gap deletion in §3 and the quotient separation in §6. Written proof awaiting independent review. Run `python3 scripts/check_robust_cone.py` with SciPy. The open issues are the arithmetic alternative and very narrow cones.

[Branching contraction](reports/branching-contraction.md) allows a bounded depth of branches, cycles and singleton components around the paths, provided incoming ratios sum to at most a fixed ρ<1 at every gap. A linear number of terminals is necessary. Section 5 extends the modular seam argument to sparse supports. Check §4 for the dependence on depth in backwards integer propagation. The real box argument does not require bounded depth. Written proof awaiting independent review. Run `python3 scripts/check_branching_contraction.py`.

[Turning paths](reports/turning-paths.md) supersedes the adjacency and factor-two restrictions of two-flank contraction. A disjoint directed path cover of the whole gap graph using integral contractions needs linearly many paths, even with arbitrary jumps and changes of circular direction. A rational extension uses one-sided prime valuations. The new ingredient is varying the copied weights gradually, leaving room for orbit corrections deep in the inserted copies. Read §§2–4 carefully, especially the case of one path visiting both flanks. Written proof awaiting independent review. Run `python3 scripts/check_turning_paths.py`. The open cases include branching and reversals of which end of a comparison has the larger weight.

[Two-flank contraction](reports/two-flank-contraction.md) extends contracting-spine to arbitrary branching with no leading margin or connectivity assumption. In every near-square parse a linear number of leaf lists lack an integral comparison (dv,v) with d≥2. There is also a rational version under the one-direction valuation condition. Read contracting-spine §§5–8 first, then check the half-weight construction and seam rescaling independently. Run `python3 scripts/check_two_flank_contraction.py`. Written proof awaiting independent review. Next investigate mixed directions or chains skipping leaf positions. The conclusion about missing comparisons is compatible with many large non-leaf adjustments.

[Contracting spine](reports/contracting-spine.md) resolves both extension problems for a one-sided marker chain shedding single leaves with available ratios (dᵢvᵢ,vᵢ), integers dᵢ≥2. The length is uniformly bounded in every near-square parse. Section 8 covers rational ratios under a one-direction bound on each prime valuation. We change two orbits of the positive target and solve signed integrality directly modulo the orbit space. The antisymmetric original normal excludes large torsion via rescaling across a split seam. Check §§3 and 5 especially. Written proof awaiting independent review. Run `python3 scripts/check_contracting_spine.py`. Next try chains with alternating growth and contraction or a second moving boundary. The argument needs a global recurrence on the enlarged circle and a positive target compatible with all shifted copies.

[Local adjustment](reports/local-adjustment.md) gives a second height-free result. For every fixed r and δ>0 every parse of the divisible near-squares has linearly many gaps whose unit vectors cannot be spanned by ≤r columns of actual multiplicity ≥δDN². The key is floating-variable rounding preserving special rows exactly, then repairing dropped rows with local witnesses. Written proof awaiting independent review. Check §§3–4 and run `python3 scripts/check_local_adjustment.py`. Long paths with few independent corrections remain possible. Try combining the recurrence below with the case of long paths where the two affine boundary equations propagate their values almost deterministically.

[Boundary recurrence](reports/boundary-recurrence.md) removes the height restriction from the orbit step. Seven identical cut records on a chain avoiding kernel pins force a context whose two boundary vectors satisfy a nonzero polynomial recurrence under repetition. A Laurent polynomial kills both flanks away from their ends, and large primes exclude all surviving Fourier modes. Consequently either leading rank loss is linear or linearly many cuts escape any fixed number of numerical records, jointly measuring positive and signed partial totals. Written proof awaiting independent review. Run `python3 scripts/check_boundary_recurrence.py`. Next target §5, showing that some usable context retains both feasibility equations along an arithmetic progression even with changing boundary totals. The dual recurrence alone gives no such extension.

**Latest negative result** in [local-rank-pump.md](reports/local-rank-pump.md), especially §7, supersedes the global height condition below. A two-boundary subtree with one hole has at most four ports. A local pump preserves leading feasibility and repairs exterior arithmetic by choosing the repetition count on an arithmetic progression. Thus rank loss plus the maximum number of disjoint high-ratio paths is linear. Every parse of a generic two-scale near-square has linearly many independent intermediate columns or linearly many disjoint high-ratio paths on large columns. Constants depend on the requested height. Check the finite-state grid argument in §3 and the signed projection in §4 independently. Run `python3 scripts/check_local_rank_pump.py`. Written proof without independent audit. A next target is repeated use across more than two scales, taking care that constant leading feasibility need not persist on smaller faces.

[Linear middle scale](reports/linear-middle.md) strengthens periodic-pump.md. Read both. A full bounded-height column basis permits finite-state signed-zero verification, so counting deficient components gives a semilinear set. Fixed loss cannot persist, hence loss is linear. Every parse of a generic two-scale near-square has unbounded path height or linearly many intermediate multiplicities independent modulo the constant leading face, in the precise quantifier order in §2. Written proof awaiting independent review. This is a constraint on all grammars inside Q, not a resolution.

**Latest negative argument** in [periodic-pump.md](reports/periodic-pump.md) §§1–7. Read this first. On sufficiently divisible near-constant inputs with arbitrarily many markers, every parse must lose unboundedly many independent directions on its positive constant face or have simple paths with unbounded accumulated ratio height. This uses a grammar of shapes, signed zero, finite tests and Dickson pumping with additive equations, then kills all orbit obstructions on a different word. Written proof awaiting independent review. Check `python3 scripts/check_periodic_pump.py`. Do not mistake the constant face for the full active span on generic near-squares. Investigate nested leading scales or extend pumping to large row spaces without encoding each row as a separate sign label. The arithmetic counterexamples below show why ignoring large path ratios is hazardous.

[Balanced digit cover](reports/balanced-digit-cover.md) shows that even comparable data allow exponentially many comparisons with unit discrepancy. Read two-sector-example.md, digit-cover.md and then this report. All three are written proofs without independent audit. The essential restriction still present is the four flags, which reduce possible powers to aligned squares. A negative argument should address why an arbitrary grammar must handle infinitely many possible prime exponents with no such alignment. For a concrete witness family revisit prime-packets.md and try to vary the number of repeated frames while retaining all grammar cut interfaces. Run `python3 scripts/check_balanced_digit_cover.py`.

[Digit cover](reports/digit-cover.md) answers the residue question for the four-start construction. A fixed sound CFL detects any nonzero bounded data discrepancy for the given separated tails, with no common modulus required. Exponential comparison diversity persists at unit discrepancy. Read after two-sector-example.md. The open issues are unrestricted flag patterns and gap sizes. Written proof awaiting independent review. Run `python3 scripts/check_digit_cover.py`.

**Read [the two-sector counterexample](reports/two-sector-example.md) first, especially §6.** The bounded-index hypothesis of sector-splice.md cannot simply be dropped, even for one fixed grammar inside Q with two strict sectors. Tags and distinct exponents of two enforce compatible choices in any putative square. At high common divisibility both sectors can vary independently on one word with exponentially many normals. Written proof awaiting independent review. Run `python3 scripts/check_two_sector_example.py`. Investigate whether a full grammar is constrained by having to cover arbitrary residues and inputs without the four-start pattern. Do not equate rejecting one construction with proving non-context-freeness.

Read [sector exchanges](reports/sector-splice.md) after three-peak-splice §9. A path of nested or disjoint tree cuts can exchange one open sector. A strict witness involving smaller gaps in an untouched antipodal sector pair fixes the orientation there. Under bounded integer correction index the record then determines the normal outside that pair. Two distinct witness pairs determine the whole line. The proof is unaudited. Next investigate the case of only one strict sector pair, particularly whether a second choice of supported peak boundaries can split it while preserving a bounded record. Also account for normals vanishing on peaks and for the exponential index example in §5. Run `python3 scripts/check_sector_splice.py`.

Read [three-peak splice](reports/three-peak-splice.md), especially §§4, 6, 8 and 9. This supersedes the shared central triangle requirement for the covered cases. Exchange at the top or bottom of a chain comparing two large gaps. A finite record retains the same peak columns in both mixtures. Opposite errors cancel after normalizing the separating rows on peaks. The outside deletion lemma recovers the normal on each exchanged arc. For any fixed k the resulting bound C(G,k) covers all parses with a strict peak-only addition, including diameters. It does not control normals vanishing on the peaks. Target the remaining case where the peak restriction is nonzero but all available peak-only increments are tight. Try replacing the strict addition in §9 by a bounded combination involving fillers, taking care of both modular repair and orientation. Run `python3 scripts/check_three_peak_splice.py`. Written proof without independent audit.

[Cyclic transfer](reports/cyclic-transfer.md) now handles some strictly ordered offsets. Read it after ordered-cuts.md. For each single switch separate the mixed word from squares by a dual row. Outside directed paths force inequalities that telescope around the three switches. Complementary mixtures instead force tightness on shared directed cycles. The next target is different large patterns on the same triangle. Check whether switching between different patterns forces a common normal via the six mixed cones. The eight-position graph in §4 defeats the first path test alone. Missing unilateral pumps and changing central rules or marker cuts still matter. Run `python3 scripts/check_cyclic_transfer.py` for the graph cases. Written proof awaiting independent review.

[Ordered cuts](reports/ordered-cuts.md) extends the central splice to widely separated offsets with independent one-sided pumps. At fully flexible triangles different lines require all three offsets to move strictly together within a fixed witness residue class. Written proof without independent audit.

[Central rigidity](reports/central-rigidity.md) gives a real splice constraint for near-squares. Any two branches of the central rule determine the normal. All parses with the same central rule and nearby congruent cuts have the same normal line. Written proof without independent audit. See [the handoff](NEGATIVE_HANDOFF.md) for what still prevents a contradiction.

[Joint rank](reports/joint-rank.md) forces one word near an R-fold repetition on which the common space of large adjustments across selected parses is exactly the identical-frame space. A determinant assigns h spanning trees to distinct parse components. The finite-difference proof handles arbitrary ambiguity. Written proof without independent audit. It does not permit exchanging adjustments between trees.

[Independent prime obstructions](reports/prime-packets.md) forces full rank across arbitrarily many primes in **one parse**. Each prime needs a distinct scale of actual repetitions and a disjoint long link incident with its own changed positions. For any k cuts, the same primitive word shares exact transition counts and all linear prefix extrema with at least 2^{t−k}−1 powers on every arc, for bounded deterministic machines reading both ways. Written proof without independent audit. Arbitrary stack actions remain outside that observation model.

[Uniform paired pumping](reports/uniform-pairs.md) is a written proof without independent audit. It applies to every parse of every CNF grammar whose language is contained in Q. On sufficiently many long, congruent gaps of comparable size, a positive fraction of the gaps participate in disjoint pairs allowing independent changes by a common bounded ratio. The density bound is uniform in the gap length. No sparse annotations or bound on ambiguity is assumed. The last section gives an unambiguous grammar demonstrating why the one-defect examples alone cannot finish the proof. The exact unrestricted product lemma below remains open.

[Simultaneous loops](reports/simultaneous-loops.md) and [one common code](reports/common-code.md) force linear numbers of sites admitting loops with the input word itself as period, up to rotation, on a coded family. [Nested alignment](reports/nested-alignment.md) puts those sites on actual shorter-period paths and forces agreement at both cuts to any prescribed finite radius while preserving prescribed finite observations. These are written proofs conditional on uniform paired pumping, without independent audit.

[Offset construction](reports/phase-escape.md) shows why even local agreement to a prescribed radius can leave every insertion primitive. The unresolved step is exact alignment or another way to exploit the actual paths.

[Gap graph diversity](reports/graph-diversity.md) gives an exponential lower bound across inputs, even with linear edge-edit tolerance and only two fixed gap lengths. Each graph records which gaps admit independent increases and which pairs admit joint increases. A single unambiguous grammar inside Q attains exponential diversity on a restricted family. This written proof has not been independently audited.

[Repeated copies](reports/repeated-graphs.md) extends the graph bound to arbitrarily many rotated copies of a single random period inside a grammar loop. At most 3m−4 noncrossing edges can join equal phases among m≥2 copies, sharp for period length at least m. A positive fraction of copies must escape any prescribed sufficiently small exponential collection of local dependency patterns. The same pattern may still recur throughout one word. Written proof without independent audit.

[Independent changes inside loops](reports/period-rank.md) uses the equal-phase bound on entire connected components. For n suitably chosen gap sizes scaled by N, every two-sided loop on m rotated copies allows simultaneous integer changes of radius proportional to N on all but at most 12m of the mn gaps, with possible compensation at reserved gaps. A sound grammar can allow changes on every flank gap when the exterior forces a unique tie. Written proof without independent audit.

[Whole-parse inequalities](reports/parse-inequality.md) builds on the finite-ambiguity geometry. Near a generic square one oriented inequality governs all available cycle detours on a parse, even through unused variables. At a single defect every parse connects the two opposite gaps by an odd path of actual extremal two-sided loops. Opposite defects require incomparable sets of available increments. Different sets can still coexist in one grammar. Written proof without independent audit.

[Diameter splicing](reports/diameter-splice.md) forces a direct comparison between opposite gaps on widely separated near-square inputs. Splicing at a variable with unequal growth bounds the number of oriented inequalities per opposite pair by a grammar constant. One input must exhibit either linearly many opposite pairs across parses or linearly many inequalities requiring equal growth there. A prefix-sum example explains the second case for power-of-two marker counts. Written proof without independent audit.

[Two long gaps](reports/two-anchors.md) shows that the equal-growth alternative is attainable uniformly. A single sound CFL covers every primitive word in the widely separated near-square family for all marker counts at sufficiently large scale. At one variable the grammar realizes n independent normals. Comparing absolute differences also covers comparable gaps with a dominant deviation at even half-counts. The construction misses general primitive lists. Written proof without independent audit.

[Distributed gap lengths](reports/distributed-gaps.md) forces, on comparable gaps, a linear matching of long links or linearly many disjoint paths of prescribed length. Repeating a fixed sequence of separated scales forces the long matching alone. The same near-squares escape every prescribed finite depth of the weighted pairing and two-anchor tests. The matching constant depends on distance. It remains unknown how the long links interact with the antipodal defect. Written proof without independent audit.

[Links on the defect path](reports/phase-links.md) forces a path from a perturbed peak to its opposite using only other peaks. Every step has length divisible by a prescribed block size. The density of equal-phase links is uniform in the scale ratios. If Q is context-free, one input realizes independent inequalities assigning every first-half peak to such a path in a corresponding parse. The number of peaks in a single inequality's support is still uncontrolled. Written proof without independent audit.

[Simultaneous prime constraints](reports/prime-controls.md) gives a family of necessary inequalities on one parse. For t prime directions represented by rows of rank d with union support s, t≤d log₂ s. A second family places an antipodal path and independent odd-prime constraints on the same input, at different scales. This does not preclude high rank. Written proof without independent audit.

[Alternating cuts](reports/alternating-cut.md) gives a sound counter test covering generic near-squares with nonzero alternating perturbation at odd half-counts. [Local probes](reports/local-probes.md) constructs primitive inputs and squares indistinguishable by any fixed finite family of the specified cyclic numerical machines using dominance or prefix tests. On one surviving input a hypothetical grammar must realize at least r−O(1) independent peak comparisons. This is a restricted-model separation. No reduction of general CFGs to those machines is known. Written proofs without independent audit.

## All fixed marker counts are covered

[Proof](reports/all-counts.md) · [Independent audit](reports/all-counts-audit.md) · [Uniform support obstruction](reports/support-density.md)

For every fixed positive integer n, Q ∩ (ab*)ⁿ is context-free. The proof covers even counts, repeated prime factors and zero gaps. This supersedes all earlier numerical bounds below. A fixed marker count cannot witness non-context-freeness. The construction uses a sublinear number of gap positions. No single PDA can expose such a sound sparse support on arbitrarily long inputs. An arbitrary grammar need not expose sparse supports, and the exact unrestricted product lemma below remains open.

## Arbitrary-language products [audited report]

Let Q consist of the nonempty binary strings that are not powers uᵉ with u nonempty and e ≥ 2. A balanced cut of a length-n circular word is a reading XY with n/3 < |X| ≤ 2n/3. For n ≥ 2, **finitely many pairs of arbitrary languages Lᵢ,Mᵢ suffice** so that

* every word in every Lᵢ Mᵢ is primitive, even when the two factors come from different source lengths,
* every primitive word has a balanced cut with X in Lᵢ and Y in Mᵢ for some i.

This proves R6 of [crossing.md §2](../claude_round4-5_2026-11-18/reports/crossing.md). The [full proof](reports/products.md) and [independent audit](reports/products-audit.md) are part of this report. The letters a,b can be added separately. The empty string and longer unary words are excluded.

The key is to move the two cut boundaries in opposite directions, leaving antipodal mismatches at the two centers. These mismatches exclude even exponents. For an odd power with root length d, if the longer piece has length at least 2d, it determines d by Fine–Wilf. It predicts at most two short partners, or the two pieces must have matching periodic extensions. Otherwise the only possible exponent is three, and the lengths are comparable. The proof compares aligned windows at two fractional positions in this case. As the cuts move, either there are many distinct windows to color or the windows have short periods and their phase words can be colored instead. Counting independent color constraints across cuts gives a failure probability below 2⁻³ⁿ for each sufficiently long word. Summation gives one finite coloring for every length. The proof treats the shorter exceptions by singleton products.

[Written proof](reports/effective-products.md) gives a separate, unaudited strengthening. The same covering goal can be achieved with deterministic linear-space tests on each piece. This still leaves a gap to pushdown recognition.

## Exact remaining lemma [conjecture]

For **every** finite family of pairs of context-free binary languages Lᵢ,Mᵢ satisfying Lᵢ Mᵢ ⊆ Q for all i, there is some w in Q of length n ≥ 2 for which no rotation XY with n/3 < |X| ≤ 2n/3 has X in Lᵢ and Y in Mᵢ for a common i.

This lemma is **equivalent** to Q not being context-free. If a family refutes the lemma, the cyclic closure of its finite union of products, with the two letters added, is Q and is context-free. Conversely a grammar for Q in Chomsky normal form supplies a pair for each nonterminal A. The first language consists of its yields and the second of zx for contexts xAz derived from the start. The latter is context-free by reversing the path of productions to A as in [crossing.md §1](../claude_round4-5_2026-11-18/reports/crossing.md). Substitution and rotation give soundness. Descending to a larger child while the current yield exceeds 2n/3 finds a balanced node. This proves the equivalence without any bound on ambiguity.

## Witnesses and limits

* [All mismatch centers](reports/only-center.md). On a circle of length 4d put b at −d,0,d and a elsewhere. The only antipodal mismatches are 0 and 2d. For any proposed finite CF product family and arbitrarily large suitable d, **all** balanced cuts near either mismatch fail, even within a fixed positive fraction of the length depending on the family. Presburger stability would otherwise admit a rotated cube. A cut at d can succeed. This last fact is the reason the example does not prove the remaining lemma.
* [Phase labels](reports/center.md). Rotations of aᴺb rule out a Boolean combination of finitely many CF tests for the particular phase coloring. [Local tests](reports/altcolors.md) need combined square and cube radii at least n/18−O(1).
* [CL5](reports/tail-graph.md). Finitely many arbitrary color classes D suffice to cover all 1y0y by the power-free products (1D)(0D). [Group tests](reports/group-tests.md) fail to separate some such word from its odd power. Neither result handles all CF classes.
* [Bounded slices](reports/zeros.md). At a least failing squarefree length, a flag witnessing failure must begin, after zero rows, with a positive constant row. [Independent witnesses](reports/independent.md) and [block descent](reports/descent.md) explain the reduction. Exact comparisons in the tied case can erase a prime direction.
* [Noncrossing witnesses](reports/rainbow.md). The 30-position list in that report forces shared endpoints. [Interval search and proof replay](reports/halfdisc.md) check the less restrictive rule at specific lengths. These checks do not imply a grammar uniform in length.

The [registry](REGISTRY.md) records the approach families, earlier merged results and where each route stopped. The restart begins at “Restart 2026-12-18”. The computational certificates are reproducible locally. Large generated traces are excluded from Git.

## Further continuation, December 19

Two new results address gaps left by the restart. Both are **[written proof]**, without independent audit. The exact remaining lemma above is unchanged.

**Every parse has a constrained three-way split.** In [median.md](reports/median.md) the branch is obtained by marking one position in each of three copies of the same block U separated by long unary spacers. It exists in every CNF parse, whatever the locations of earlier balanced cuts. Under the congruence and length hypotheses there, at least two of its three cut points must be near the blocks. The proof uses independent substitutions in all three arms. If all left flanks or all right flanks were large, an invertible integer matrix would let the grammar equalize the spacers and generate a cube. The examples at the end of the report show why this new constraint alone cannot rule out every parse.

**A restriction at 210 markers.** The slice here is Q ∩ (ab*)²¹⁰, with unbounded run lengths. This differs from the finite SAT checks on words of length 210. Assume the corresponding slices at all proper divisor counts greater than one are context-free. A failure at 210 would have a [flag](reports/flags.md) describing the run lengths at successive scales. By [zeros.md](reports/zeros.md) its initial nonzero row must be constant. Let h be its first nonconstant row. [Tied windows](reports/tied-windows.md) proves the following necessary conditions if every pair of cyclic neighbors in h is unequal.

* h repeats a 30-entry block seven times. In that block all Fourier coefficients at primitive 30th roots vanish.
* The signs of hᵢ−hᵢ₊₁ repeat with period dividing six. If the least sign period is six, h itself repeats a six-entry block.

The argument varies the placement of two short comparisons. A prime whose variation disappears for all allowed projections imposes a linear constraint on each difference row. Several placements impose mutually incompatible constraints. The [finite check](scripts/tied_kernels.py) verifies the relevant intersections at 210, independently of the written calculations. Adjacent ties and surviving symmetries broken only in later rows have not been eliminated. Finding a flag that fits no safe basis would suffice to prove Q non-context-free. Conversely, success on this one slice would still leave the full problem open.

## Further reduction at 210 markers

**[Written proofs with finite case checks, not independently audited]** Under the same proper-divisor hypothesis, the first nonconstant row h of a failing flag at 210 **must have adjacent equal entries**. This supersedes the earlier list of possibilities without adjacent ties.

1. [Six-block tests](reports/six-elimination.md) exclude least period six for an untied h. Applied to the earlier reduction, this removes least sign period six. A separate three-block argument excludes period-three signs.
2. [Alternating rows](reports/alternating.md) reduces strict sign alternation to an actual two-valued alternation. [The rank checker](scripts/six_modes.py) tests the projection families over the field modulo 211.
3. [Paired chords](reports/paired-chords.md) excludes strict sign alternation directly, so step 2 is an independent intermediate restriction and is unnecessary for this last implication. Failure of the two neighboring pairings would force two distinct prime differences to be invariant under each other's shifts. This gives enough freedom to choose three disjoint noncrossing odd-prime witnesses and two untouched adjacent pairs excluding the half-turn. The [case enumerator](scripts/paired_chords.py) checks all 3,150 configurations.

There is also a restriction when adjacent entries of h coincide. Take the signs of the differences of the **entire tuples**, consulting later rows as needed. For a failure, that sign list must be invariant under the half-turn or under at least two distinct odd-prime directions. The unrestricted product lemma above remains open.

## The 210-marker case is closed

[Proof](reports/kk210.md) · [Independent audit](reports/kk210-audit.md) · [Paired layers checker](scripts/twin.py)

The full tuple signs, including ties, give a context-free slice for every divisor of 210 above one. The key in the half-turn case is that a nonzero coefficient in every projection obstruction forces a single exceptional sign site. This supersedes the earlier restrictions on failures. The general product lemma remains open.

## Four distinct prime factors

The [general proof](reports/kk-four.md) passed [independent audit](reports/kk-four-audit.md). It extends the result to every fixed positive n with at most four distinct prime factors, including repeated powers of those primes. A counterexample using Q ∩ (ab*)ⁿ would therefore need n ≥ 2310. This lower bound does not imply a counterexample exists. The exact remaining lemma and witnesses above still apply.

## The 2310-marker case is closed

[Proof](reports/kk2310.md) · [Independent audit](reports/kk2310-audit.md)

The result includes every fixed positive marker count using only prime factors from {2,3,5,7,11}. The first possible exception is now at least 2730. A new argument propagates equality along connected bipartite graphs twice, avoiding a search over gap lengths.

## Arbitrary odd counts with five distinct prime factors

[Extension](reports/kk-five-odd.md) · [Independent audit](reports/kk-five-odd-audit.md)

All odd counts with at most five distinct prime factors are covered. For five factors the remaining case has strict alternation, so only even counts can fail. A [separate unaudited bound](reports/large-blockers.md) further requires a pairing blocker of order three or five. These conclusions concern fixed marker counts. The equivalent product lemma above is still open.

## All counts with at most five distinct prime factors

[Five-prime theorem](reports/kk-five.md) · [Independent audit](reports/kk-five-audit.md) · [Order checker](scripts/five_orders.cpp)

Every fixed positive n with at most five distinct prime divisors gives a context-free language Q ∩ (ab*)ⁿ. This settles the remaining alternating cases above. The smallest possible exceptional count is now 30030. The argument compresses the order of the endpoints on two fixed grids, covering unbounded prime sizes in 5500 finite cases plus direct estimates. It leaves the unrestricted problem and the equivalent product lemma open.

## Six odd prime factors

[Proof](reports/kk-six-odd.md) · [Independent audit](reports/kk-six-odd-audit.md)

All odd positive marker counts with at most six distinct prime factors are covered. The new argument uses coverings of the unequal pairs in the sign list to find two suitable hidden directions. In particular any odd exception is at least 3·5·7·11·13·17·19 = 4849845. The overall bound remains 30030.

[Even six-factor restrictions](reports/kk-six-even.md) are a separate written argument without independent audit. Among squarefree six-factor counts a failure must have sign period 2, a product of two primes other than the product 6, or an even product of three primes. The period-six check uses local translations on two layers and zero triple differences on the two remaining grids.

## General result for every odd count

[Proof](reports/odd-hierarchy.md) · [Written audit](reports/odd-hierarchy-audit.md)

All odd positive marker counts are covered by one construction. It works directly with disjoint comparisons of gap lengths. The bound on the number of odd prime factors is removed. The finite control still depends on the marker count.

[Even hierarchy](reports/even-hierarchy.md) is a separate partial argument without independent audit. It covers arbitrarily many prime factors and confines possible failures of this comparison method to specified endings of the scale sequence. The first sign period being even suffices for squarefree counts with at least four prime factors. The exact unrestricted product lemma above is unchanged.

## Why the comparison method does not directly give a uniform PDA

[Support density](reports/support-density.md) proves that a context-free language marking the positions that suffice on their own to force primitivity must mark a linear fraction on every sufficiently long accepted decoration. This contradicts the logarithmic endpoint bound of the odd construction. The report also gives a necessary condition on independent substitutions in every CFG parse. The unrestricted product lemma remains open.
