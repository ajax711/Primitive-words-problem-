# note: the log log factor in Theorem P can be removed

**Superseded** by the audited bound Omega(log L) in `ambiguity-log.md`; kept for the record, no audit needed.

2026-12-27 22:39 UTC. Status: **[written proof, awaiting audit]**, by agent D. D must not audit it. Not an [audited] result.

**Summary.** The determinants in Theorem E's integer program are bounded by K^{O(m^2)}, not (mK)^{O(m^2)}: the columns are sparse. This gives
A_G(L) = Omega(sqrt(log L)), better than Theorem P by a factor sqrt(log log L). Everything else is taken from the audited chain.

## Claim
Let G be a cycle-free CFG with L(G) = Q, G'' its CNF, K = |V''| 2^{4|V''|+2} (log = natural log). Either A_G(L) = 2^{Omega(L)}, or
liminf A_G(L) / sqrt(log L) >= 1/(2 sqrt(log K)). In particular A_G(L) = Omega_G(sqrt(log L)) for all large L, and
sqrt(log L) / sqrt(log L / log log L) = sqrt(log log L) -> infinity, which is the threshold of prompt sec. 7 item 2.

## Proof
Assume the exponential case fails (audit-theorem-P.md sec. 2). Fix m >= 3, n = 2m, M = m-1, s = ceil(m/2), so 1 <= s-1 <= (m-1)/2.

**Input (audited links).** There are s distinct skeletons, forming a set S, with a common point in all L_sigma = c_sigma + N V_sigma.
Here ||v||_1 <= K for v in V_sigma, ||c_sigma||_1 <= nK, r_sigma = #V_sigma <= 2nK, and all vectors live in 2M coordinates. Every point of the
intersection over S is exp(w) for some w in Q cap R_m with amb_G(w) >= s.

**System.** Fix sigma0 in S. Unknowns q^sigma in N^{r_sigma}; for each sigma in S \ {sigma0}: V_sigma q^sigma - V_{sigma0} q^{sigma0} = c_{sigma0} - c_sigma. Write it
as Ax = g, x >= 0. It has a solution in nonnegative integers, R = (s-1) 2M <= (m-1)^2 rows, N <= s 2nK <= 4m^2 K unknowns, and
||g||_1 <= (s-1) 2nK <= 2m^2 K.

**Minors.** Let B be a nonsingular j x j submatrix of A. A column from sigma != sigma0 is a restriction of one vector v (zero outside
the block row of sigma), so its Euclidean norm is <= ||v||_1 <= K. A column from sigma0 is a restriction of (-v,...,-v), of norm <= sqrt(s-1) K. The columns of
B are independent, so the corresponding vectors v in V_{sigma0} are independent, and there are at most 2M of them. Hadamard gives
|det B| <= K^j (s-1)^M <= **Delta := K^{(m-1)^2} (s-1)^{m-1}**.

**Small solution** (Cook-Gerards-Schrijver-Tardos; proof included). Drop dependent rows. Let x* be a vertex of {Ax = g, x >= 0} minimising 1.x. By Cramer
||x*||_inf <= ||g||_1 Delta. Among integer solutions minimising 1.x take z minimising ||z - x*||_1. Decompose z - x* = sum_i l_i u_i, with l_i > 0, at most N terms,
the u_i primitive integer circuits of ker A that agree in sign with z - x*. The entries of u_i are ratios of minors of A divided by a common factor, so ||u_i||_inf <= Delta.
If some l_i >= 1, then z - u_i and x* + u_i lie coordinatewise between x* and z, so both are nonnegative, and both solve Ax = g. Optimality of x* gives 1.u_i >= 0. So z - u_i is an
integer solution with objective no larger than that of z and strictly closer to x*, a contradiction. So all l_i < 1 and
||z||_inf <= ||g||_1 Delta + N Delta <= 6 m^2 K Delta.

**Length.** P = c_{sigma0} + V_{sigma0} z^{sigma0} lies in the intersection over S, and ||P||_1 <= 2mK + (4mK)(K)(6m^2 K Delta) <= 26 m^3 K^3 Delta. The word w has
2m letters a and ||P||_1 letters b. So **log |w| <= (m-1)^2 log K + O(m log m) + O(log K)** with amb_G(w) >= m/2.

Given L, take the largest m whose bound is <= L: m = (1 - o(1)) sqrt(log L / log K), and A_G is monotone. QED

## Cross-check by a second route
poly_S3P Lemma P* gives the same exponent. Bound determinants by column norms <= K instead of sqrt(d) K. Then the facet heights are h <= K^{d-1}, E_S <= K^{dp},
and (sqrt(d) h)^d = exp(O(d^2 log K + d log d)), with d = O(p). So log B* = O(p^2 log K + p log p), again without log p on the p^2 term.

## Evidence and limits
- T5 in `round7/scripts/check_audit_theoremP_geometry.py` checks |det|^2 <= K^{2j}(s-1)^{m0} on random joint systems (one size, d = 4, s <= 4). This is a sanity check only.
- The gain is only sqrt(log log L), and it is a gain in the estimate, not a new mechanism. The p^2 in the exponent is untouched; removing it (P') is the real problem.
- Next lemma for a real improvement: bound the lcm of the p quotient exponents and the joint inradius by exp(O(p log p)).

## Where an auditor should push
(i) Independence of the chosen sigma0 columns inside B. (ii) z - u_i >= 0 and x* + u_i >= 0. (iii) r_sigma <= 2nK (audit sec. 2).
(iv) The common point is used only through membership in the L_sigma.
