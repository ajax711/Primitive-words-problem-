# Second scouting wave, Agent B: routes to super-logarithmic ambiguity

**Date:** 2026-12-27 (UTC), wave 4. **Status:** [assessment], with two short [written proof, awaiting audit] observations (O1, O2). **No result in the sense of prompt §7.**

> **Correction (2026-12-28, after agent D's audit-wave7.md §3; checked and accepted in audit-of-wave7-B.md §4).** Several verdicts below were too strong. Where the text differs, this list holds.
> - **B13 (one grammar for all m): open, not killed.** O2 concerns arbitrary CFLs, not grammars for Q. Its example has mean 1.6 members per length (M ≤ 3000), not Θ(log M). See `twin-exchange-B.md` for what is now known.
> - **B15 (global ply): open in both directions.** The kill rested on a conjectured cover that I never constructed.
> - **B10 and B12: parked, open.** For B10 no tool is known; for B12 the proofs were not read.
> - **B9:** the low-ply covers of S_N are audited near U only, so the refutation holds there only.
> - The statements "No live route remains" (Summary) and "No route survives" (Ranking) are withdrawn.

**Summary.** I examined eight new routes, none a rewording of B1–B7, aimed at a bound above C's audited Ω(log L) (`ambiguity-log.md`). Each route reduces to, or is blocked by, the same quantity: the number of distinct local types (period sets with their lattice classes) that a cover may use near a diagonal point. That is the bottleneck C names in its §9 and §12. Route by route: averaging over random words (B8) turns ply into a count of distinct forms, and that count is exactly what the shell cover keeps polylogarithmic. Multiplicative amplification (B9) is refuted at the cover level by known low-ply covers. Shamir's and Wich's lower-bound techniques (B11, B12) need certificates to be unique, and Q does not have that property. The one lever not used at the cover level is uniformity of one grammar across all m (B13). Its natural form, a counting dichotomy for the families of forms, has no basis: B13 explains why. No live route remains for B. Wave 5 is used only to record what the cover question (C's §6) needs.

## Literature actually read (abstracts and search snippets only; full texts not read)

- Wich, thesis *Ambiguity functions of context-free grammars and languages* (Stuttgart 2005), and the papers *Sublinear ambiguity* (MFCS 2000), *Sublogarithmic ambiguity* (TCS 2005), *Exponential ambiguity* (DLT 2000), *Universal inherence* (ICALP 2002). From the abstracts:
  - ambiguity functions of cycle-free CFGs coincide with inherent ambiguity functions;
  - there are inherent ambiguity functions below any computable divergent function;
  - the polynomial/exponential dichotomy holds.
  The thesis PDF was blocked by bot protection, so the lower-bound proofs themselves were not read.
- Shamir, *Some inherently ambiguous CFLs* (Inf. Control 1971), abstract: for languages of the type {s2t : t = v′ s̄ v}, the degree of ambiguity is at least the number of factorizations.
- Koechlin, FSTTCS 2022 (abstract): analytic criteria for inherent and infinite ambiguity, including interlacing bounded patterns.
- Makarov 2021 (abstract): GF(2)-grammars on bounded languages.
- Crestin's language PAL² is infinitely inherently ambiguous; I saw only the statement, not the proof.

None of these gives a growth rate for a language defined by a global arithmetic property such as primitivity. Wich's slow-growing examples are built so that their certificates are unique (linear grammars with an unambiguous turn position).

## Routes

**B8. First moment over random near-diagonal words.** *Statement:* average amb over a box around a diagonal point is large. *Deduction:* an average above f(L) gives a maximum above f(L). *Observation O1* [written proof, idealized model]: suppose every piece covers its whole half-space {ψ > 0} near the diagonal. Then for δ uniform in [−B,B]^M, E[f(δ) + f(−δ)] ≥ (1 − 1/(2B+1))·#(distinct forms ψ). The reason: a nonzero integral linear form vanishes on at most a 1/(2B+1) fraction of the box (fix the other coordinates). So averaging turns ply into the number of distinct forms. In real covers a form may be used only on some lattice cosets, and then the average is only Σ density ≥ 1. *Kill:* the count of forms, or of types × classes, is exactly C's bottleneck. The shell cover (`shell-cover-barrier.md`, audited) has polylogarithmically many forms and ply polylog on comparable blocks. Not a new lever.

**B9 [corrected: refuted near U only]. Multiplicative amplification.** *Statement:* independent certificate choices multiply, for example one per prime direction on S_N = (ab*)^{P_N²}, or concatenated gadgets. *Deduction:* a product of N choices gives ply n^{ω(1)}. *Kill:* `PA/poly_T2a.md` §2 gives convex covers of the product region with ply O(N log N Σ d_k), not ∏ d_k. `R2/tile2.md`, `R2/realise.md` and `R2/global.md` give laminar, bounded-data pair-facet covers of S_N with ply 1 per component and n^{1+o(1)} overall (audited near U). For concatenated gadgets, one certificate suffices: the word is primitive as soon as one non-periodicity is certified. So nothing multiplies at the cover level.

**B10 [corrected: parked, open]. Witnesses outside the exponent framework** (unboundedly many marker patterns, e.g. (ab|abb)^*). *Kill [assessment]:* there is no structure theorem; Lemma 3P needs bounded slices. The Ogden ceiling (`R4/reports/ogden.md`) makes every iteration lemma a weakening of "Q is CF". C's §5 shows that size-only arguments meet an arithmetic-circuit lower-bound barrier.

**B11. Shamir's factorization count.** *Statement:* amb(w) ≥ number of independent primitivity witnesses of w. *Kill:* Shamir's bound uses that each witness can be isolated and has no alternative certificate. For Q, alternative certificates exist: at any fixed generic base point there are laminar covers of ply 1 (`PA/poly_S2W.md`, `R2/tile2.md` Thm A/B). So "amb ≥ #witnesses" is false at the cover level.

**B12 [corrected: parked, open]. Wich's techniques for logarithmic and sublogarithmic ambiguity.** *Kill [assessment]:* these are upper constructions, plus lower bounds for languages designed with unique turn positions. I found no transfer to a language defined by primitivity. Parked: the proofs were not readable here.

**B13 [corrected: open]. Uniformity lever: one grammar for all m.** The shell cover uses s ≈ log² random ratio sequences per m, which a fixed grammar cannot obviously produce. *Hoped lemma:* the families of active forms of a fixed grammar have either O(1) or ≥ m^c members per slice. The O(1) case would then be killed by Siegel's lemma: c forms of height K^{O(M)} have a common nonzero integral zero of norm (MK^{M})^{c/(M−c)} = O(1), giving an uncovered word. The m^c case would give high ply by O1. *Failing step (O2)* [written proof]: by Lemma T (`PA/poly_G4.md` §3) an active form needs |ν_{x_i}| = |ν_{y_i}| for all i. This is a same-order (copy) condition between the x-half and the y-half, so the set of active ratio sequences is of the form {r : (r,r) ∈ C} with C context-free. Such sets include intersections of two CFLs. Example: sequences 2^{a_1} 3 2^{a_2} 3 ⋯ with a_{i+1} = 2a_i. The constraints on (a_1,a_2), (a_3,a_4), … and on (a_2,a_3), … are each CF, and this set has Θ(log M) members of length M. So no polynomial/exponential counting dichotomy is available. Whether some log-size family generated this way is good (detects all small δ) was not decided [open].

**B14. Super-heterogeneous base points.** *Idea:* around a diagonal point whose block sizes are spread over many scales, the valid potential trees are forced to be Cartesian-like and shallow. Then their heights are K^{depth} = poly(M), and Siegel's lemma would force many forms. *Kill:* a lattice index is a product over **all** edges, not over one path. Shallow trees, for example stars with ratio 2, still have index 2^{Θ(M)}. So pieces stay thin, and offsets give enough cosets for ply 1 per form. C's rank bound depends on types × classes, and that is not reduced. [assessment]

**B15 [corrected: open]. Cover-level global ply (C's §6), lower-bound side.** *Statement:* every global cover has a point with coordinates poly(M) and ply M^c. *Deduction:* L^c. *Assessment:* points of norm ≤ C₁ = O(M) are covered by single-point pieces (S = ∅) with ply 1. Points whose large blocks are comparable are covered by the shell construction. For mixed points, the large coordinates can carry a chain that skips the small positions. Such chains stay non-crossing, because the small positions are handled by singletons and offsets. I expect a global polylog cover to exist [conjecture], which would close the cover-level route for R_m. I did not write the construction; see wave 5.

**Ranking [withdrawn, see the correction at the top].** No route survives as a path to an outcome. B13 is the only lever that uses information a cover does not have, and its natural form fails (O2).

## Exact unresolved lemma for this track

(U) Let G be a fixed cycle-free CFG for Q. For infinitely many m, the type-4 pieces of the R_m covers derived from G either leave some word with all blocks ≤ poly(m) uncovered, or have a point with blocks ≤ poly(m) and ply ≥ m^c.

(U) implies A_G(L) ≥ L^{c′}. It must use the fact that one grammar serves all m: at the cover level it is false on shells (C's shell barrier).
