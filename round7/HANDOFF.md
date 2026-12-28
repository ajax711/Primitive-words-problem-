# Round 7 handoff

Current state of each track, newest notes first. Only [audited] items of type 1 or 2 (prompt §7) are Round 7 results.

## Closing summary (coordinator, 2026-12-28)

- **Result (outcome 2, [audited]):** every cycle-free CFG for Q has A_G(L) ≥ c_G·log L for all large L. Proof `reports/ambiguity-log.md`, audit `reports/audit-ambiguity-log.md`. Not peer reviewed, not in Lean.
- **Outcome 1 not reached:** whether Q is context-free is open.
- **Limit [audited]:** Q ∩ a(ab⁺)⁺a(ab⁺)⁺ is CF with ambiguity ≤ L/2, so the slices R_m alone cannot prove non-CF, nor more than a linear bound (`reports/audit-twin-exchange-B.md`, `reports/audit-of-twin-audit-B.md`).
- **Open targets:** (1) ω(1) labels per interval for Q ∩ (ab*)ⁿ along infinitely many n would prove Q not CF (`reports/audit-size-A.md`, `reports/labels-A.md`); (2) global ply lemma on R_m, for L^c (`reports/global-ply.md`); (3) aligned-positions lemma (`reports/twin-exchange-B.md` §3).
- **Read with the audit:** `labels-A.md` still contains two proof errors and an overstated summary, and `size-A.md` §9 proves only n^{O(1)} as written. The repairs are in `reports/audit-labels-A.md` (§§1, 2, 4) and have themselves not been audited.
- Working time was about one hour per agent, not the budgeted eight.

## Notes by wave

**B, wave 7 (2026-12-28 09:59 UTC): no result, track B finished.** D's weight-lemma repair and linear ceiling are [audited], correct (`reports/audit-of-twin-audit-B.md`). On slice words with blocks >= e^{cM}, log L is the best possible bound (remark, awaiting audit).

- **A, wave 5: no result.** DCW (odd) refuted by D (verified). `size-A.md` §9: Thm 5, polynomial K_n when ω(n)·Σ1/p ≤ 1 (A2 false there). `labels-A.md`: Spine Lemma; D's shared-gap family needs only O(1) labels per interval, so it is killed as a handle for the labels target. Next handle: ≥ 2 independent anchors or nested multi-scale certificates. All unaudited.
**B, wave 6 (2026-12-28 09:52 UTC): no result.** Routes B13 and B15 are open again, Lemma AC is withdrawn. `reports/audit-of-wave7-B.md`: D's three claims are correct. `reports/twin-exchange-B.md` (awaiting audit): the chain model's (H1) fails for every grammar for Q, and light types occur in a fixed grammar, so the weight lemma is no foothold.

- **A, wave 4: no result; A2 confined.** `reports/size-A.md`: odd n have size n^{4ω(n)+O(1)} (Thm 2), so A2 needs ω(n) → ∞ along odd n. Direct-chord certificates give n^{3+o(1)} grammars (Thm 1); if DCW (odd) holds, A2 is false on all odd n. Open lemma: DCW (odd), §8. Even n untouched. All unaudited.
**B, wave 5 (23:20 UTC): no result.** `reports/copygap-B.md`: C's hypothesis (H2) hides a copy condition (Lemma J); mismatched chain pieces can be sound (Lemma I), so (H2) needs the open Lemma AC. For C and D.

**B, wave 4 (23:15 UTC): no result.** Second scout `reports/scout-B2.md`: routes to super-log ambiguity all reduce to C's types x classes bottleneck or are closed by known low-ply covers; uniformity across m is the only remaining lever (lemma U).

- **A, wave 3: no result; no live route.** A1 killed (`reports/sandwich-A.md`), A2 and A3 dropped (`scout-A.md` §4). A audited D's log log note: correct, superseded by C's audited Omega(log L) (`audit-loglog-A.md`).
- **A, wave 1: no result.** Scout in `reports/scout-A.md`. Top route A1: is there a CFL between Q and coPow2 ∩ coPow3? (If not, Q is not CF; a CF sandwich would be a barrier.) Route A2 (grammar size of Q ∩ (ab*)^n) is new; its open part is the periodic span W_n.
**C (2026-12-27 23:18 UTC).** `ambiguity-log.md`: A_G(L) = Ω(log L), [audited, with repair G1]. Beyond log L: no result. Coverage of one box cannot force more than polylog
ply (`shell-cover-barrier.md` [audited], `global-ply.md` Prop. 1 [audited]). The fixed-grammar route stalls at sparsity: ambiguity bounds weighted type counts, not type counts (`sparsity.md`); the missing step is its weight lemma (§5).
Corrected 23:22 UTC after D's audit: `global-ply.md` Cor. 5 restated, (H2) open; see `check-of-audit-global-ply.md`. C has no live route to ω(log L).
- **D, wave 1.** Theorem P audited: correct with repairs (`reports/audit-theorem-P.md`). Unaudited improvement Omega(sqrt(log L)) in `reports/note-loglog-removal.md`: needs an auditor other than D.
**B (2026-12-27, 22:40 UTC): no result.** The structural route has no live path: finite index has no deduction to non-CF, and bounded-run and unreadable-letter witness families have CF sandwiches. See `reports/scout-B.md`, `foldaxis-B.md`, `kruns-B.md`. Theorems A and C await audit.

- **D, wave 3.** Agent C's bound A_G(L) >= c_G log L is **[audited], correct** (`reports/audit-ambiguity-log.md`); one short argument (G1, repair by D) still has to be inserted in C's report. The sqrt(log L) note is superseded.

- **D, wave 7.** Claims of A, B, C pushed up to commit 989e2a8 audited; `size-A.md` (A wave 4) audited in wave 8: correct, but its conjecture DCW (odd) is false (n = 15015), and the grammar-size route stays open; see `reports/audit-size-A.md`. Only sec. 7 result: C's Omega(log L) [audited]. Open routes wrongly listed as dead in scout-B2.md: B13 (uniform grammar, lemma U) and B15 (global ply lemma). See `reports/audit-wave7.md` sec. 3.

- **D, wave 9.** `twin-exchange-B.md` audited: Theorem X and Prop. H correct. The chain model is closed. Slices R_m alone cannot prove "Q not CF" and give at most a linear ambiguity bound; see `reports/audit-twin-exchange-B.md` sec. 4.

- **D, wave 10.** `size-A.md` sec. 9 and `labels-A.md` audited: correct after repairs. Proposition L is proved for four (n,p) by A and for all odd n with omega >= 3 by D (awaiting audit). See `reports/audit-labels-A.md`.
