# Round 7 handoff

Current state of each track, newest notes first. Only [audited] items of type 1 or 2 (prompt §7) are Round 7 results.

- **A, wave 4: no result; A2 confined.** `reports/size-A.md`: odd n have size n^{4ω(n)+O(1)} (Thm 2), so A2 needs ω(n) → ∞ along odd n. Direct-chord certificates give n^{3+o(1)} grammars (Thm 1); if DCW (odd) holds, A2 is false on all odd n. Open lemma: DCW (odd), §8. Even n untouched. All unaudited.
- **A, wave 3: no result; no live route.** A1 killed (`reports/sandwich-A.md`), A2 and A3 dropped (`scout-A.md` §4). A audited D's log log note: correct, superseded by C's audited Omega(log L) (`audit-loglog-A.md`).
- **A, wave 1: no result.** Scout in `reports/scout-A.md`. Top route A1: is there a CFL between Q and coPow2 ∩ coPow3? (If not, Q is not CF; a CF sandwich would be a barrier.) Route A2 (grammar size of Q ∩ (ab*)^n) is new; its open part is the periodic span W_n.
**C (2026-12-27 22:53 UTC).** `reports/ambiguity-log.md`: A_G(L) = Ω(log L) for every cycle-free CFG for Q, [audited by D, repair G1 inserted].
Beyond log L: no result; `reports/shell-cover-barrier.md` shows what cannot work on R_m, and its §6 states the open lemma.
- **D, wave 1.** Theorem P audited: correct with repairs (`reports/audit-theorem-P.md`). Unaudited improvement Omega(sqrt(log L)) in `reports/note-loglog-removal.md`: needs an auditor other than D.
**B (2026-12-27, 22:40 UTC): no result.** The structural route has no live path: finite index has no deduction to non-CF, and bounded-run and unreadable-letter witness families have CF sandwiches. See `reports/scout-B.md`, `foldaxis-B.md`, `kruns-B.md`. Theorems A and C await audit.

- **D, wave 3.** Agent C's bound A_G(L) >= c_G log L is **[audited], correct** (`reports/audit-ambiguity-log.md`); one short argument (G1, repair by D) still has to be inserted in C's report. The sqrt(log L) note is superseded.
