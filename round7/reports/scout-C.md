# scout-C: routes to a better ambiguity bound for Q

Date: 2026-12-27 (UTC). Status: [assessment]. Agent C, scouting wave.

**Summary.** Seven routes to a bound better than Theorem P (Ω(√(log L / log log L))). R1, a local matrix-rank
argument, was found while trying to repair the coordinator's sketch (R2). It looks strictly stronger and simpler
and is worked out in `ambiguity-log.md`. Target of every route: A_G(L) = Ω(f(L)) with
f(L)/√(log L / log log L) → ∞ for every cycle-free G with L(G) = Q (outcome 2 of the prompt).

Common setting: slice R_m, M = m−1, exponent points (x,y) ∈ ℕ^{2M}, forbidden diagonal Δ = {x = y}, pieces
L_σ = c_σ + ℕV_σ with laminar pair supports and entries ≤ K(G).

**R1. Local rank (chosen).** Let F(h,δ) be the number of pieces at the point (ω+h, ω+δ), for h, δ in a box [0,B)^M
and a random base ω. F vanishes exactly at h = δ. If F ≤ p, then Π_{k≤p}(1−F/k) is the identity matrix, so
B^M ≤ (1+rank F)^p. For generic ω of size exp(O(M)) each piece is, on the box, a function of the class of
(h,δ) modulo a lattice of rank ≥ 2M−1 (Lemma X), so rank F ≤ exp(O(M))·B. This gives p ≥ M/2 at length exp(O(M)),
i.e. Ω(log L). *Barriers:* it never uses a common point of several lattices or cones, so neither p² source of
`poly_S3P.md` §2 occurs. It is not a bounded-slice argument (M grows), and it uses rank of a local matrix, not
rectangle covers or densities.

**R2. Coordinator's sketch: random, scale-separated base point plus one universal modulus E.**
Would give Ω(log L / log log L). The depth part is right (union bound over exp(O(M log K)) normals) and is reused in R1.
The lattice part has a real gap at danger point 1. Take a component whose only top connection is a balanced twin edge
g(e_{x_j}+e_{y_j}), with x_j, y_j continued by two mirrored descending chains and one closing edge between their
ends (e.g. the path x_M, x_{M−1}, …, x_1, y_M). It is non-crossing, passes the scale test, has no singleton, and its
cycle determinant is a difference of two products of Θ(M) entries. The lcm of such numbers is not exp(O(M))
(already lcm_{e≤M}(2^e−1) = exp(Θ(M²))), so no E = exp(O(M)) kills all of them. Reordering the scales does not
help: Erdős–Szekeres leaves non-crossing descending chains of length ≥ √M. Not refuted as a statement, but the
proposed proof fails exactly there. Superseded by R1.

**R3. Siegel selection.** Replace the adaptive choice of independent facet forms ψ_σ by a pigeonhole: if they have
rank < M/2, a common integral zero δ ≠ 0 of size K^{O(M)} exists and is uncovered. Correct and cheap, removes the
height part of p², but still needs a common lattice (gap of R2).

**R4. Divisibility count.** If all pieces were cosets of subspaces of F_2^n of codimension ≤ w avoiding 0, then
Σ_v Π_k (k−F(v)) = p! is divisible by 2^{n−pw}, giving p ≥ (n−p)/w. Works only for one common modulus; the moduli of
real pieces are different large primes. R1 is the version that survives (rank instead of divisibility).

**R5. Global rank of the matrix (x,y) ↦ amb(w).** Fails: one skeleton can link x_i with y_{M+1−i} for all i, so the
rank of a single unambiguous piece is already full. The restriction to a generic local box in R1 is essential.

**R6. Slices with many periods (ab\*)^n, n highly composite.** Needed to beat log L. Barriers: the ply lemma fails
for period classes of size > 2 (`poly_T2a.md`), and by T1-P1 such slices have caps φ(n) or need uniform covers.
R1 alone cannot exceed Θ(log L) here because the number of local types is exp(Θ(n)). Second priority.

**R7. Lower bound for a face of the cover with polynomial facet heights** (hypotheses (H′),(E′) of Theorem P′).
No way to force such a face is known; the chain examples of `poly_T2b.md` §1 are realisable. Dropped.

**Ranking:** R1, then R6, then R2 with new input. R3–R5 and R7 are dropped.
