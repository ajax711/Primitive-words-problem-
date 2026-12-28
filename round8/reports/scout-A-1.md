# Scouting wave A-1 (Round 8, row A: non-CF via uniform slice structure)

Date: 2026-12-28, 12:11–12:19 UTC. Status: [assessment] throughout, except the facts marked [proof sketch].
**No result.**

Read before scouting: round7 `size-A.md`, `labels-A.md`, `audit-size-A.md`, `audit-labels-A.md`, `sandwich-A.md`,
infinite-ambiguity/round6 `all-counts.md`, polynomial-ambiguity/round2 `l6.md` (Theorem R, Lemma F).

## 0. What a single grammar G really forces on all K_n (the facts row A may use)

Let G be any CFG in CNF for Q (forked or not, any ambiguity), N its nonterminals, g = |N|. Let M be the DFA of
(ab*)^* that counts a's. For a nonterminal A and k ≥ 0 put L_A^{(k)} = L(A) ∩ b*(ab*)^k and L_A^{(k),0} = L(A) ∩ (ab*)^k.
1. (*Labels.*) The product G × M restricted to n a's is a grammar for K_n whose nonterminals are (A, i, j), with at most
   g per pair i ≤ j, and L(A, i, j) = L_A^{(j−i)} for i ≥ 1, L_A^{(j),0} for i = 0. [proof: standard product]
2. (*n-independence.*) These label languages do not depend on n, and the rule set {(A,i,j) → (B,i,k)(C,k,j) : A → BC}
   does not depend on n either. The position-indexed model of round 7 drops both facts: there, rules and label
   languages may depend on (n, i, j) arbitrarily. Everything proved in round 7 about O(1) label width (Spine Lemma,
   Proposition L, L') lives in the weaker model. Spines place partners at offsets n/q, which depend on n.
3. (*Uniform pump coefficients.*) A pump (A,i,j) ⇒* u (A,i,j) v of G × M has u, v ∈ b*: all path nodes carry the same
   state pair (i, j), so a pump-minimal one has |uv| ≤ C_G := 2^{O(g)}, with C_G independent of n. Hence the
   Ginsburg–Spanier periods of K_n can be taken of the form c·e_{i−1} + d·e_{j−1} with 0 ≤ c, d ≤ C_G, pairwise
   non-crossing within a linear set. The constant vectors are not uniformly bounded (a's can be pumped across
   different n, so gaps of size Θ(n) occur in pump-minimal trees). [proof sketch; written out only if used]
4. (*Theorem R of l6.md.*) No CFG marks ≥ 3 points at fixed fractions of the length. This is the only known
   statement that uses n-independence against "positions at offsets n/q".

## 1. Routes (each checked against round8 prompt §3 and round7 §5)

| # | route | new lemma it would give | check vs closed paths | first test |
|---|---|---|---|---|
| A8-1 | **Difference anchors on the even residual.** The even family x = c + α e_0 + γ e_{n/2} (audit-labels-A §4) and the even cases of F(n,p) where D's patterns fail. Use Δ_β x (y_i = x_i − x_{i+β}); for gcd(β,n)=1, x ∈ V_p iff Δ_β x ∈ V_p. A 4-point comparison D(s) ≠ D(s+n/2) with local equalities at s+n/q, s+n/2+n/q certifies all primes at once. | kill or confirm the only named even handle | not on any list: a covering test for a family in the position-indexed model | brute force n ≤ 60, all values, all rotations |
| A8-2 | **Two interleaved anchors.** labels-A §4 item 1: superpose two shared-gap structures with independent rotations s₁, s₂ so that each anchor has ω(1) partners interleaved with the other's. Test whether O(1) hard-wired difference-anchor patterns always avoid each other. | a family needing two anchors, or its kill | open item of labels-A §5 | enumerate the anchor conflicts for n = 2·3·5·7·11 and 2·3·5·7·11·13 |
| A8-3 | **n-uniform labels.** Use fact 2: a label's language cannot depend on n. A spine for K_n checks partners at s + n/q; in G the same label must accept the same segments inside K_{n'} for every n'. Combine with Theorem R: show that any O(1)-label cover of a suitable family forces some label to *expose* ≥ 3 fractional points, hence a finite language. | the uniform lower bound itself | not closed: Theorem R was used only for L₆ certificates, never against label languages of Q | formalise "exposure" for a label; test on the spine grammar of labels-A |
| A8-4 | **Uniform GS coefficients (fact 3).** Decide whether "periods with coefficients ≤ C, non-crossing" constrains K_n beyond being CF. | a coefficient lower bound | language-level, uniform; not closed | inspect the grammars of size-A Thm 1 and all-counts for their pump coefficients |
| A8-5 | **Cross-length rectangle fooling.** For each balanced node of a parse, Ctx × Inside is a rectangle inside Q, and Inside may come from any n. Look for a fooling family that is fooling for every balanced cut simultaneously. | ω(n²) rectangles per n | finite-slice rectangle covers are closed; this one is infinite and cross-length, so not literally on the list | exhaustive search of simultaneous fooling sets for n ≤ 12 |
| A8-6 | **Barrier: O(1) width for all K_n.** If every K_n has a position-indexed grammar of bounded width, the round-7 labels target is dead and only fact 2 (n-independence) remains as a lever. Try to build such grammars from all-counts with spines and difference anchors. | a barrier (would redirect A8-3) | not closed | try n = 12, 30, 60, 210 |

## 2. Expected kills, said in advance

- A8-4 is likely dead at once: the gadget and counter grammars of size-A Thm 1 and all-counts use pumps with
  coefficients 0 or 1, so the uniform coefficient bound is met with C = 1 by grammars that exist for every n.
- A8-5 is likely dead: for x ≠ y the crossed words x_I y_{I^c} and y_I x_{I^c} are both primitive whenever I
  contains (or avoids) every position where x and y differ, and a balanced I with this property usually exists.
- A8-1 is a kill test, not a lower-bound route; it is listed because the coordinator named the even family.
- A8-3 is the only route that uses fact 2. It is the main route of this round for row A.

## 3. Order of work

Wave 2: A8-1 and the quick kills A8-4, A8-5 (scripts). Wave 3–4: A8-3, with A8-2 as its source of test families.
A8-6 in parallel as the falsification test of A8-3.
