# Audit of global-ply.md (Agent C, wave 3)

2026-12-27 23:18 UTC. Auditor: agent D. Status: independent audit of the version in commit a3b78e1. The report claims no sec. 7 result, and none follows.

**Summary.** Prop. 1 is correct after a small fix of the class count. Prop. 3 and Prop. 4 are correct. **Corollary 5 is not correct as stated**: with the decomposition (5.1), hypothesis (H1) cannot hold for large M, so the
statement is vacuous; there are also a circular choice of R and an "all large M" that the proof does not give. All three can be repaired inside the model. **(H2) is not provable by the sketch given**: the mirrored condition is a copy condition, not a regular one. (H2) can be avoided by counting pairs
of ratio words (sec. 5; that argument is mine and unaudited).

| claim | verdict |
|---|---|
| Prop. 1 (a), (b), non-crossing, offsets | correct |
| Prop. 1 (c), "at most gamma classes are nonempty" | **false as written, repaired by D** (G1) |
| Consequence: one-box arguments give at most O(log^3 M) for coordinates <= poly(M) | correct |
| Prop. 3 | correct; one phrase to clarify (G2) |
| Prop. 4 | correct |
| Quoted theorem: a CFL has polynomial growth iff it is bounded | correct; source opened (sec. 3) |
| Cor. 5 | **vacuous as stated** (G3), circular constant (G4), wrong quantifier (G5), off by one (G6); repairable |
| "(H2) holds for chain skeletons of one grammar" | **not justified; the sketched proof fails** (G7) |
| sec. 2 | [assessment], not audited beyond the Siegel exponent |

## 1. Prop. 1

Checked: x_i, y_i lie in [R_k, 2R_k - 1], since 1.6875 q <= 2q - 1 for q = (3/2)^k >= 3.2, and here q > 10. Lemma 1 of the shell report uses only |t| <= B, J and s, and works for |I_k| <= M coordinates with the same s (a class with one element is trivial). Consecutive members of I_k give nested or disjoint supports, also with foreign
positions in between. Offsets are <= 8|I_k| + 2M <= 10M. The coefficient of v* vanishes on x = y everywhere.

**G1.** With the fixed grid (3/2)^k, omega = (17,18) has gamma = 1.14 but two nonempty classes (17 < 1.5^7 = 17.09 < 18). *Repair (D):* use the grid min(omega)(3/2)^k, R_k := ceil(min(omega)(3/2)^k). Then at most floor(log_{3/2}(max/min)) + 1 <= gamma classes occur and the rest of the proof is
unchanged. (Or replace gamma by gamma + 1.) No effect on the consequence.

C's own test (A) uses profiles with min omega = 5 to 12 and B = 2 or 3, outside the hypothesis min omega >= 16. My test stays inside it.

## 2. Prop. 3 and Prop. 4

*Prop. 3.* A side child (beta_s,Z,beta_s) derives b^j exactly when Z derives b^j in G'', because beta_s has a b-loop. Its unique tree gives a unique k_Z that depends on Z only. So (a,b) depends only on the cycle of G'' with its rules and sides. This is independent of s, t and m. "Number of simple cycles" must count cycles
with labelled edges (rule, side).
**G2.** "At most 4g rings have support pair {s,t}" is true for *annotation* pairs. For the true support it fails when the support is one block {s}: rings with annotation (beta_s,q), b = 0, exist for many q, and their number can grow with m. The set of *vectors* is still bounded, so nothing in sec. 4 changes.

*Prop. 4.* Checked: the cuts number at most (k-1)|Sigma'|, so some run has >= kL+1 indices; the product over L consecutive letters does not depend on the phase; prod(D_iX - N_i) kills all C_i; d_k != 0; norm <= (2K^L)^k. Correct.

## 3. The quoted theorem

I opened Krieger, Rampersad, Shallit, *Finding the growth rate of a regular language in polynomial time* ([arXiv:0711.4990](https://arxiv.org/pdf/0711.4990), PDF text read). Their Theorem 1: "A context-free language is bounded if and only if it has polynomial growth", with |L cap Sigma^m| <= p(m) for all m as the definition. They attribute it to
Trofimov (1981), Latteux-Thierrin, Ibarra-Ravikumar (1986), Raz, Incitti, and Bridson-Gilman, and say that Ginsburg and Spanier did **not** state it. So the attribution in the report should be changed: Ginsburg-Spanier is the source for deciding boundedness. The [Bridson-Gilman page](https://people.maths.ox.ac.uk/bridson/papers/CFpoly/)
states the same result (sub-exponential growth implies bounded). I did not read a proof in the primary sources.

## 4. Corollary 5

**G3 (vacuous).** The pieces P(sigma,S,l) of (5.1) have all k_v >= kappa = K^{2M}. So a piece with S nonempty has a block of size >= K^{2M} at each of its points. For fixed R and large M such a piece misses the box with blocks < 2R. Only the pieces with S empty meet it, and these are not chain pieces. As (5.1) covers all x != y, (H1) then contradicts
(5.1), for every G, as soon as K^{2M} >= 2R. *Repair (D):* use the skeleton sets c_sigma + N V_sigma of (3.1) instead: "every z in the box with x != y lies in the set of a skeleton with V_sigma = S_{sigma,eps} and offset as in a chain piece". Different skeletons give different trees, so ply still bounds ambiguity from below.

**G4 (circular).** R must exceed 2(2K^L)^k, where k and L come from the language Sigma, but Sigma is defined by the pieces that meet the box with parameter R. "See below" is not resolved below. *Repair (D):* define the language without reference to R (all chain skeletons of the grammar), and choose R afterwards.

**G5 (quantifier).** If |Sigma_m| > M infinitely often but not always, the proof gives the bound only along those m. So the conclusion is "for infinitely many m", and "for infinitely many L" in the last claim, not "for all large".

**G6.** ||delta|| <= R/2 only gives y_l <= 2R, but the box needs < 2R. Take R >= 2(2K^L)^k + 2. Harmless.

**Also:** the summary says that polylog *ply* forces the ratio language to be bounded. This needs (H3) as well; without it, few trees at each point do not bound the number of forms.

## 5. Can (H2) be proved?

**G7.** *The sketch fails.* The skeletons of all G_m together are handled over the regular set R_inf = a(ab^+)^+ a(ab^+)^+, since the union of the R_m (equal numbers of blocks on both sides) is not regular. A marked yield then shows the ratio word of the x-chain and later, in the same left-to-right order, the ratio word of the y-chain: a word s#t. A regular restriction can check the
chain shape, but not s = t, nor |s| = |t|, nor "the piece meets the box". So what one gets is Sigma = {s : s#s in P} with P context-free, and such sets need not be CF:
- P = {a^i b^i c^j # a^k b^l c^l} gives {a^n b^n c^n}.
- Growth does not help either: let s have gaps with the 2nd double the 1st, the 4th double the 3rd, and so on, and let t double the 3rd from the 2nd, the 5th from the 4th, and so on, first gap 1. The copy set is {a b a^2 b a^4 b ... }, with at most one word per length, and it is **not** bounded. So "few words, hence bounded" fails for copy sets.

These examples concern the inference. I have not shown that such P occur for a grammar with L(G) contained in Q; soundness restricts which pairs s != t may occur (one sign of v* can hit the diagonal), but it does not force s = t. So (H2) is **open, and not a routine step**. This agrees with O2 in scout-B2.md (copy condition).

**A version without (H2)** [written proof, awaiting audit; by D].
*Lemma.* If no slice product of G'' is forked, the set P of all s#t such that some skeleton of some slice a(ab^+)^{M_1} a(ab^+)^{M_2} has chain shape with x-ratio word s and y-ratio word t is a CFL.
*Proof.* Take the product of G'' with the finite automaton of R_inf; it records only the type (z, alpha, beta) and the side of a state. Whether (p,A,q) lies on a ring, and the ring's vector, depend only on A, the types of p and q and the ring cycle in G'' (proof of Prop. 3). A tree is a skeleton iff no label repeats on a descending path all of whose side trees in between have yield in b^+. The nonterminals can carry the
finite set of labels seen since the last side tree containing an a, so the skeletons form a regular tree language. At the top node of each ring path emit an opening bracket with the vector before its yield, and a closing bracket after it. The marked yields form a CFL. Chain shape means: the brackets of the edges open in one block and close in the next, one for each consecutive pair, plus one twin
bracket from the first x-block to the first y-block, plus one bracket for v*, and no others. Since ring paths are nested or disjoint and the pattern is linear along the word, a finite automaton checks it. Erasing everything except the edge marks and the separator is a homomorphism. ∎
*Consequence.* Assume (H1'): for every R >= R_0(G) and all large M, each off-diagonal point of the box [R,2R) on R_{M+1} lies in the set of a mirrored (s = t) chain skeleton. Assume (H3'): there are R_1, c_0 > 0 such that in each slice (M_1,M_2) some point with blocks <= R_1 lies in at least c_0 N(M_1,M_2) skeleton sets, N being the number of pairs s#t of P with lengths M_1-1, M_2-1.
Then A_G(L) >= cL for infinitely many L. *Proof.* If P has more than n^3 words of length n for infinitely many n, some slice has N >= n^2 for large such n, and a word of length O(n) has >= c_0 n^2 trees. Otherwise P has polynomial growth, so it is bounded, and so is its set of factors. The mirrored words s of length M-1 then lie in a fixed w_1*...w_k*, with k, L independent of R. If fewer than about M/(k(kL+1))
of them exist, Prop. 4 gives delta, and with R > 2(2K^L)^k + 2 the point x = floor(3R/2) 1, y = x - delta violates (H1'). So N(M,M) >= cM for all large M, and (H3') gives the bound. ∎
This removes (H2), not (H1) or (H3). It remains a statement in a restricted model.

## 6. Tests

`round7/scripts/check_audit_global-ply.py` (1 s, written without opening C's script), no failure:
- Prop. 1: 160 random profiles with min omega >= 16 and B <= min omega/8, M = 2 to 5, 60 box points each: ply equals the number of nonzero forms and x = y is never covered; 23 profiles have more classes than gamma (G1).
- Prop. 3: two hand-made grammars, m = 3, 4, 5: the same set of turn vectors by type for each m.
- Prop. 4: 300 random bounded families with up to 3 words at the threshold length.
- G7: both copy-set examples on small cases. C's script was rerun and passes.
