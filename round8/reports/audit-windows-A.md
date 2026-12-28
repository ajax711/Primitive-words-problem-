# audit-windows-A (auditor D)

Date: 2026-12-28 (UTC). Audited: `round8/reports/windows-A.md` (A wave 6), Proposition WI (i) [written proof] and
(ii) [proof sketch]. Script: `round8/scripts/check_audit-windows-A.py`.

**Verdict.** (i) is **correct** ([audited]). (ii) is a plausible sketch; I found no error, but it stays a sketch.

(i) The density lemma (size-A §9, audited in round 7) gives a point of E_p in every D_p cyclically consecutive
positions when x ∈ W_n ∖ V_p. W_t = [B_t, B_t + D_{p_t}) is D_{p_t} consecutive positions, so it holds some i_t ∈ E_{p_t};
i_t + n/p_t ≤ B_{t+1} − 1 ≤ Σ_p (D_p + n/p) − 1 ≤ n − 1, so the chord is linear and inside [B_t, B_{t+1}), and the
chords are pairwise disjoint. D_p ≥ 1 when ω(n) ≥ 2 (k = 0 is counted), so no window is empty; for ω(n) = 1 the
statement is vacuous (W_n = V_p). This is Theorem 5's greedy proof with the greedy start replaced by the fixed B_t;
nothing else changes. Correct.
Check (`… n 400`): n = 667 (sum 104), 1001 = 7·11·13 (sum 902), 15341 = 23²·29 (sum 2392): 400 random primitive
W_n vectors each (dense and sparse, the sparse ones make E_p as thin as the lemma allows), 0 window failures.

(ii) Points attacked: the window index t of a chain node C[0, j] is a function of j (fixed B_t), so no subset label
is needed; C₀/C₁ forces exactly one gadget per window; the gadget G reads p_t from its own length n/p_t + 1. In the
position-indexed model all three are allowed. Soundness only needs one unequal chord per prime. I see no gap.
The text must not be read as "K_n has bounded width": it covers primitive vectors of W_n for n in the Theorem-5 class
only; outside W_n and other n remain open (A says so).
