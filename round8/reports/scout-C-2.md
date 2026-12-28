# scout-C-2: re-scout of language-level non-CF tools (C wave 4)

Date: 2026-12-28. Status: [assessment]. All routes of scout-C-1 are closed (C1 proved: Q ∩ R6 CF, [audited]; C2 dropped in
marked-slices-C.md; C3–C6 dead in scout-C-1). Each new route is checked against round8 §3, round7 §5 and the
barrier list in RESULTS_INDEX.md.

| # | Route | Check | Verdict |
|---|---|---|---|
| C8 | Rectangle cover / fooling set with several targets: when Alice's interval is periodic for several d_p without a common period, Bob must avoid several completions, so the cover number might grow like n^{Ω(ω(n))}, beating the O(n²) rectangles a CFG gives (ORW interchange form). | `context-free/reports/rectangles.md` Thm A: at prefix length ⌊2n/3⌋ the non-primitive completion is unique, so Q_n has a balanced cover of size 2⌈n/3⌉; the cover designer picks that split. | Dead (closed barrier). |
| C9 | Ogden on the exposed unmarked two-ratio certificate (X c R d G e V f W, marked-slices-C §2), as in D's remarkC. | Exposed-certificate impossibility is closed as a lower-bound tool (§3, thmR_unif.md). | Dead as a lower bound; at most a note for B. |
| C10 | Marked slices with markers counted c: if a regular marking has c occurrences per word, only primes dividing c are active (r8_slice Lemma B); two primes need 6 | c, i.e. D^{6j}. Fixed j: CF (R6 theorem, R30/R210 model). | Same as C2. | Dead (fixed j) / reduces to uniformity in j, which for equal-length blocks is Q itself (Q ∩ {d₁,d₂}* ≅ Q for equal-length D-words d₁ ≠ d₂). |
| C11 | Bounded languages u₁*…u_k*: Ginsburg's semilinear/stratified criterion on the exponent set of Q ∩ u₁*…u_k*. | Fixed k: the non-primitive exponent set is a union of linear sets cut out by Lyndon–Schützenberger rigidity; K_n = Q ∩ (ab*)ⁿ is CF for every n ([audited]). | Dead for fixed k; growing k is agent A's target. |
| C12 | Closure reductions (inverse morphism, rational transduction, quotients, cyclic shift) to a known non-CF set. | T1 (no forced equalities in rational images of Q) and co-sparsity; universal quotients are not CF-preserving. | Dead (closed). |
| C13 | Iteration with Kolmogorov-random witnesses / Boasson iterating systems / rational-cone position of Q. | Ogden ceiling (every iteration lemma is a weakening of CF; co-sparse Q cannot be pumped out); cone arguments are rational transductions (T1). | Dead (closed). |
| C14 | Chord lemma CH(m) for unmarked words: every primitive v of length m has one mismatch chord per prime (distance m/p, either way round), pairwise laminar, with a free cut. | Not a lower bound tool. Relevant to the positive side: CH holds in all tests (exhaustive m ≤ 18; m = 30, 210, 2310 sampled, including D's DCW counterexample family x_i = [m/p ∣ i] + [p^a ∣ i], 0 uncovered), so the DCW failure is not a failure of laminar chord systems. A CFG still cannot check two chord lengths m/p, m/q with one stack when unmarked (marked-slices-C §2). | Recorded as conjecture for B; not pursued. |

**Conclusion of the re-scout [assessment].** Every language-level tool I can identify either is already closed by a
proved barrier (rectangles, iteration, Parikh, rational transductions) or reduces to the uniformity question in
the number of blocks (agent A: the K_n label target, or D^m with m → ∞, which is Q itself). Marked structure with a
fixed number of blocks is never a witness: markers turn the global ratios into regular block counts. So a non-CF
proof needs a tool that bounds how a *fixed* grammar handles *unboundedly many* independent ratio constraints with
one stack, and the only candidate in the repository is Theorem R of l6.md, which reaches only exposed certificates.
I have no new route of that kind.
