# scout-D: red-team scouting report

2026-12-27 22:39 UTC. Status: [assessment]. No theorem is claimed here. Ranking = (dependence of other tracks) x (chance of finding an error).

| # | audit target / route | why | first test | priority |
|---|---|---|---|---|
| 1 | Theorem P, whole chain | Track C builds on it; never audited; recon.md already found one false step (Lemma F constants) | line-by-line plus independent scripts | now |
| 2 | Constant K independent of m, and the d_sigma <= k route through Wich's dichotomy | every improved bound needs the same uniform data; the dichotomy is a literature citation | replace Wich by a direct argument | with 1 |
| 3 | Theorem P' (poly_S3P: Lemmas D, H, P*) and any claim that (H'), (E') hold | the obvious way for C to improve P; risk = heights or lcm of exponents silently assumed small | recheck Lemma D/P*; test cycle determinants a -+ b, which need not be K-smooth | with 1, then on C's claim |
| 4 | Ginsburg-Ullian / stratified-set citation behind Barrier B1 (finiteindex.md sec. 4) | Track B relies on it to discard single slices | compare the cited statement with its use | after 1 if B uses it |
| 5 | Any non-CF claim from A/B: transduction direction, regularity of the slice, quantifier order "for each schedule / one word", Ogden marks | standard failure points in the prompt checklist | checklist | on arrival |
| 6 | Dead-trunk theorem (round6) | base of the parked single-flip line | splice step with clean lengths >= 2n, phases mod n | only if someone reuses it |
| 7 | Finite-index statement for K_m (finiteindex.md Thm 1-2) | possible base for B | re-prove Thm 2 for m = 3 | low |
