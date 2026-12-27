# Audit of Theorem P

2026-12-27 22:39 UTC. Auditor: agent D (did not write any part of the chain). Status of this file: independent audit.

**Summary.** Theorem P is **correct**: for every cycle-free CFG G with L(G) = Q, A_G(L) = Omega(sqrt(log L / log log L)),
with an implied constant depending on G. One step of the chain as written (POLY_FINAL sec. 1 step 7, Lemma F "with the same K")
is **not justified as written**; the repair in recon.md is correct, and the theorem does not need the step at all (take m = 2p-1).
The citation of Wich's dichotomy can be removed (sec. 2). While checking the determinant bound I noticed that it is
not tight and that the log log factor seems to drop out. That is a *new claim of mine*, not part of this audit:
see `note-loglog-removal.md`; somebody else must audit it.

PA = polynomial-ambiguity/claude_2026-11-18_to_11-19/reports. A_G(L) = max over |w| <= L of amb_G(w).

## 1. Verdict per lemma

| link | verdict |
|---|---|
| Lemma 1 (R_m word primitive iff x != y) | correct |
| CNF conversion and product with a DFA do not raise tree counts (ambiguity.md 1.1, 1.2) | correct |
| Exponential case via Wich | correct if the cited theorem is as quoted; **repaired** to a self-contained argument (sec. 2) |
| Structure lemma (a)-(d), (f) without finite ambiguity (poly_P sec. 1) | correct |
| Lemma 3P (poly_P sec. 2), including distinct (skeleton, q) <-> distinct trees | correct |
| d_sigma <= k | correct, and not needed (sec. 2) |
| K = \|V''\| 2^{4\|V''\|+2} depends only on G (poly_T2b sec. 1) | correct for the R_m; false for slice families whose DFA has unbounded state per block |
| Skeleton count exp(O(n)) (poly_T2b 1(d)) | correct, not needed for Theorem P |
| Sec. 5 geometry with dependent lists, >= ceil(m/2) pieces (poly_P sec. 3) | correct |
| Theorem E (poly_T2b sec. 2), length exp(O(m^2 log mK)) | correct |
| Lemmas C, K, G (poly_G3 sec. 1) | correct; not needed for Theorem P |
| poly_G3 1(ii): inradius theta_S >= K^{-O(n)} | **unproved as stated** (Lemma H gives K^{-O(n^2)}); not used |
| Lemma F (poly_G4 sec. 2) | restriction identity correct; "valid cover with the same K" **broken**, **repaired** (offsets <= 2mK) |
| Corollary F (poly_G4), POLY_FINAL step 7 bound "2m + exp(O(p^2 log pK))" | **repaired**: m exp(O(p^2 log pK)); "ply 2 at norm 2m + K^{O(1)}" must read O(m) K^{O(1)} |
| Lemma T (poly_G4) | correct; not used |
| Lemma H (poly_S3H) | correct |
| Lemma D, Lemma P*, Theorem P' (poly_S3P) | correct as conditional statements; cosmetic fix in P* (sec. 6) |
| Final choice p ~ sqrt(log L / log log L) (step 8) | correct |

## 2. Dichotomy without Wich, and without k

Let G'' be the CNF and G_m = (G'' x D_{R_m}) x D_n, reduced, n = 2m. All tree counts in G_m are at most those in G.

*Step (a).* Suppose X -> YZ has Y, Z in the SCC of X. Then there is a context D with root X and two holes X, X.
If L(X) has a word containing a, nesting D gives words of L(G_m) with more than n letters a, impossible. Otherwise L(X) is in b+.
Let T be an X-tree with the fewest nodes; T is not of the form D(T1,T2). So the full binary D-shapes with r+1 leaves T give
distinct trees; they all have the same yield, of length O(r), and there are Catalan(r) >= 4^r/(r+1)^2 of them (r >= 1).
*Step (c).* Two distinct first-return contexts at X give 2^N trees of one word of length alpha + beta N (12/21 words).
The inserted letters are b's to the left of the inner X (block s) and to its right (block t), so the order does not matter. The X-nodes below
the top inserted X lie on one path, because side subtrees contain no node of the SCC; so the 12/21 word is read off the tree.

In either case A_G(L) >= 2^{cL} for some c > 0 and all large L (A_G is monotone and the lengths form an arithmetic progression,
up to polynomial factors). So: **either A_G(L) = 2^{Omega(L)}, or (a) and (c), hence all of Lemma 3P except d_sigma <= k, hold in every
G_m.** No polynomial bound on the ambiguity and no citation is needed.

In place of r_sigma <= n+k use a node count. In a skeleton let T_a be the nodes whose yield has an a. T_a has at most (2n-1)h nodes, at
most (2n-1)h maximal b-subtrees hang from it, and each of these has at most 2K_1 - 1 nodes. Different C-paths are node-disjoint, so
**r_sigma <= (2n-1) h 2K_1 = (2n-1)K**. Theorem E then holds with n+k replaced by 2nK, with the same form exp(O(m^2 log mK)).

## 3. Structure lemma and Lemma 3P, details checked

- The SCC annotation (s,t) is constant: X =>+ uYv =>+ u'u X v v' forces equal D_n states. Left side children read from s to s, so they
  yield b's of block s; right ones yield b's of block t. If s = 0, or s is one of the two empty blocks of R_m, there is no such child;
  the support shrinks and no crossing can appear.
- One ring rule per X, and side children with a unique tree: each violation produces two first-return contexts (F4), also when the
  two trees have different yields. A side child's tree has no nontrivial SCC node (F3).
- Bijection: a C-path from X_i to X_j has length ((j-i) mod r) + q r. The full turns are forced, so deleting them is reversible. Skeletons are
  exactly the trees with no repeated nonterminal on a path. **Different (sigma, q) are different trees**, so the ply at P,
  sum_sigma P_sigma(P - c_sigma), counts trees, and common points of p sets L_sigma with distinct sigma have at least p trees. This stays true
  if two skeletons have equal data (c, V): the family is indexed by skeletons and not by sets.
- Pair support and laminarity: two C-paths are nested through an exit node ([s',t'] in [s,t]) or have disjoint yields. No crossing.
- Constants: for R_m the minimal DFA has <= 2 useful states per block, and the D_n state is a function of the position. So each class of
  nonterminals with a fixed a-range has <= h = 4|V''| members. b-subtrees have <= K_1 = 2^{h-1} leaves, rings <= h nodes,
  ||v||_1 <= hK_1, and ||c_sigma||_1 <= (2n-1)hK_1 <= nK with K = 2hK_1. The two factors of 2 in h are the two D_R states at each end. Confirmed.

## 4. Geometry with dependent generators, details checked

- With F the face of A_sigma whose relative interior contains (w,w), w in int C_sigma puts W in span F, and V_F generates F. Lemma X
  needs only non-crossing supports and nonnegative entries, not independence. So F = A_sigma (dimension 2M-1 or 2M) or F is a facet of a full-dimensional cone.
- (Deep) is correct: the remainder e lies in a finite set, and K_0 depends on V only.
- Case 4, psi < 0: nu(c_sigma) can be negative, since nu is not nonnegative on the orthant. The step needs N! > |nu(c_sigma)|, which holds because
  N is chosen after the finitely many sigma. poly_P does not state this; it is harmless.
- Case 4, psi = 0: the layer nu = h of N V is a finite union e + N V_F, because nu(v) >= 1 for v outside F. Together with (Deep) for V_F
  this gives P(t,delta) in L <=> P(t,0) in L, which is false. Correct. psi_sigma is not the zero form: nu vanishes on W and nu != 0.
- H (type 4 with at least one point) is independent of R. For every integer delta != 0 some psi_sigma(delta) > 0, so |H| >= M+1 and the ply is
  >= ceil((M+1)/2) = ceil(m/2) at P(t,delta) or P(t,-delta). On a face with r pairs this is ceil((r+1)/2), as claimed.

## 5. Length and conclusion

- Theorem E: the qualitative point makes the system V_sigma q^sigma - V_{sigma0} q^{sigma0} = c_{sigma0} - c_sigma (sigma in S, |S| = ceil(m/2)) feasible over N,
  with at most (|S|-1) 2M <= (m-1)^2 rows. *Every* nonnegative solution gives a point of the intersection of the L_sigma. That point
  is the exponent vector of a word of Q cap R_m, so omega, N! and the depth play no role. Papadimitriou's bound gives exp(O(m^2 log mK)).
- Lemma F: the first unsupported claim is ||c_J||_1 <= n_r K. The toy grammar S -> aU, U -> BUA | a, A -> aC, C -> bC | b, B -> b puts n-2 b's
  into one block, so skeleton bounds alone cannot give it. The repair (offsets <= 2mK, and LP proximity instead of Papadimitriou) is correct:
  the right-hand side enters linearly, not to the power p^2.
- Conclusion: with m = 2p-1 there is no face and no Lemma F. log L_p <= C_G p^2 log p, and monotonicity gives the bound for all large L.

## 6. Conditional Theorem P' (poly_S3P), since C may build on it

Lemma H, Lemma D and Lemma P* are correct. In P*, the stated t = E_S ceil(dh(...)) gives d^3 where d^2 is stated; but the depth inequality only needs
t >= h(C_1 + Delta_1 s K), because |nu(x)| <= ||nu||_inf ||x||_1, and with that t the stated bound holds. No effect on P'. **Trap for later claims:**
E_S is an lcm of indices |det B|. Tree components have K-smooth determinants, but a unicyclic component has determinant prod a +- prod b, which
need not be K-smooth. "All exponents are K-smooth, so the lcm is small" therefore needs an argument for cycles.

## 7. Tests (standard library; written independently of round2/scripts/recon_checks.py)

- `round7/scripts/check_audit_theoremP_structure.py` (16 s): on 400 random slice grammars with simple rings, amb(w) = sum P_sigma(exp w - c_sigma) for all
  exponent vectors in a box (up to 540 skeletons and 10 C-paths; 181 grammars have a skeleton with more C-paths than n), plus laminarity, support, K-bounds and a weaker
  C-path bound 3nK. The 2^N claim is checked on 327 grammars with two first-return contexts (N <= 3, |w| <= 60). These use D_n alone, with no R_m factor.
- `round7/scripts/check_audit_theoremP_geometry.py` (18 s): slice lemma (819 cases); Lemma X (16,483 weighted laminar families spanning W, M <= 4);
  the case 3/4 classification with exact membership for M = 2 (250 type-4 pieces, 150 with dependent lists, 1,416 tests with psi = 0); Lemma D (17,199
  points); determinant bound; Lemma H (299 cones); toy offset. No failure.
- Not tested by machine: case 2, and full covers of NE_M coming from a grammar for Q (none is known to exist). These rest on the written proof.

## 8. Checklist and limits

Statement is inherent (all cycle-free G): yes. Slice regular, identity exact: yes. Language preserved by CNF: only epsilon is lost, and epsilon is not in Q. Primitivity of witnesses:
exact, by Lemma 1. Circularity: none. Computation as proof: no. Citations left: Papadimitriou 1981 (Cook-Gerards-Schrijver-Tardos 1986 for the repaired Cor. F),
both used in their standard form. The Lean parts (CNF, finite-ambiguity structure lemma, Lemma X) were not rebuilt here; I checked the written proofs instead.
The bound is not uniform in G: K is singly exponential in |V''|.

**Verdict: Theorem P [audited], correct with the repairs above.** The Wich-free dichotomy in sec. 2 is my own replacement, so it is itself unaudited;
Theorem P does not depend on it, because the original route (Wich's published dichotomy plus d_sigma <= k) was also checked and is correct given that citation.
