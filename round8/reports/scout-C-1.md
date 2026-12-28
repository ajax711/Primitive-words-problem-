# scout-C-1: new language-level routes to "Q is not context-free" (Round 8, agent C, wave 0)

Date: 2026-12-28, 12:11 to 12:30 UTC. Status: [scouting]. No proof is claimed.

## 1. Literature actually read in this wave

Read (abstract, or full text where stated):
- Domaratzki, Rampersad, *Abelian primitive words* (arXiv 1006.4104), **sec. 3 read in full**. Method: AQ ∩ aabb(ab)* = {aabb(ab)^{p−2} : p prime}; an inverse morphism gives the unary prime set, which is not regular. The method needs a non-semilinear slice. For Q it is blocked by the audited Parikh barrier (`context-free/reports/closure.md` Thm B: every rational image of Q has a semilinear Parikh image).
- Petersen, *On the language of primitive words* (TCS 1996), abstract: Q and the Lyndon set are not unambiguous CF; a related language is shown non-CF with semilinear and regular sets only.
- Dömösi, Horváth, Ito, Kászonyi, Katsura, *Formal languages consisting of primitive words* (LNCS 1993), abstract: **Q satisfies the nonempty strong variant of the Bader–Moura iteration condition.** So Bader–Moura cannot prove non-CF (literature closure, matching `B_interchange.md` §6).
- Kászonyi, Katsura (Publ. Math. Debrecen 1997), abstract: Q ∩ (ab*)^n CF when n has at most three prime-power factors (superseded in the repo by all-counts).
- Horváth, *Small grammars and primitive words* (RIMS Kôkyûroku 1366, 2004), introduction read: exhaustive study of CNF grammars with ≤ 4 nonterminals generating only primitive words; conjecture still open there.
- Srivastava, Nayak et al., *Ins-robust* (arXiv 1707.01010) and *del-robust primitive words* (DAM 2016), abstracts: the non-robust parts are non-CF; these are thin subsets defined by an extra equality, not usable for Q.
- Ogden, Ross, Winklmann, *An "interchange lemma" for CFLs* (SIAM J. Comput. 1985), abstract. Bader, Moura, *A generalization of Ogden's lemma* (JACM 1982), abstract. Boasson, Horváth, *On languages satisfying Ogden's lemma* (RAIRO 1978), abstract and the construction B_P = A_P ∪ X*{aa,bb}X*: non-CF languages that are Ogden-like exist, so iteration conditions are far from characterising CF.
- Silva, *Geometric characterization of CF intersections via the inner segment dichotomy* (arXiv 2602.14722, 2026), theorem statements read (Thm 4.4, 6.1, 6.7, Def. 3.1, 6.4). Non-CF direction needs a *pump-sensitive linkage*: every pump meeting one linked segment and avoiding the other leaves L. For Q (and for NonSq ∩ NonCube) a single pump almost never leaves the language (co-sparsity, `r8_slice.md` §5), so this criterion cannot apply.
- Leroux, Penelle, Sutre, *Context-freeness problem for VAS* (LICS 2013), abstract: for VAS trace languages, CF iff every intersection with a bounded regular language is CF. Since every bounded slice of Q is CF (all-counts, audited; bounded-reduction pending audit), an analogous theorem for a class containing Q would make Q CF. Q is not known to be in any such class; recorded as a warning, not a route.
- Koechlin, *New analytic techniques for inherent ambiguity* (2022), abstract (interlacing patterns, ambiguity only).
- Nayak, Kapoor, *On the language of primitive partial words* (LATA 2015): metadata only, abstract not available.
Not accessible: Berstel, Boasson, *The set of Lyndon words is not context-free* (Bull. EATCS 63, 1997): server 503 / bot wall. What I state about it below is from memory (crossing order comparisons on a bounded slice) and is marked so. Shallit's CoWiki page: 403.

## 2. Routes (each checked against Round 8 prompt sec. 3 and Round 7 sec. 5)

**C1. Decide Q ∩ R6, R6 = (a(ab⁺)⁺)⁶, through the Cover Lemma of `R4/reports/r6.md` sec. 3.** Q ∩ R6 = R6 ∖ (squares ∪ cubes) (Theorem B1 of `round6/reports/r8_slice.md`). If the Cover Lemma holds, Q ∩ R6 is CF: then unbounded slices with two primes are provably not enough, and a non-CF proof needs at least three primes in play on an unbounded slice. If it fails, the uncovered words are the first candidate hard family on an unbounded two-prime slice. §3 check: not a two-half slice, not the chain model, not a single box; RESULTS_INDEX line 436 closes R6 only for *iteration-lemma* witnesses, not the decision. Open. **Priority 1.**

**C2. Three primes on an unbounded marked slice: R30 = (a(ab⁺)⁺)^30.** Same block form (k | 30). Question: does every non-(15,10,6)-periodic block pattern admit a certificate triple realisable by sequential/nested arcs after rotation (the analogue of N(S,±2))? A pattern for which no realisable triple exists would be the candidate witness. §3 check: open; `r6.md` §6 lists it as the reopening condition. **Priority 2, after C1.**

**C3. Cyclic Ogden (Ogden lemma for conjugation-closed CFLs).** Per-word iteration statement. Killed by the Ogden ceiling (`R4/reports/ogden.md` Thm B) and by §3 of round 7. Dead.

**C4. Lyndon transfer (Berstel–Boasson).** [from memory] Their proof uses crossing *order* comparisons on a bounded slice. Q's bounded slices are co-equality sets and are all CF; rational images of Q satisfy T1 of `transduce.md` (no forced equalities). Order comparisons cannot be produced from Q by rational maps applied to bounded slices. Dead.

**C5. Abelian-primitive style (non-semilinear slice).** Dead by the Parikh barrier (closure.md Thm B, C).

**C6. Pump-sensitive crossing linkages (Silva 2026) on NonSq ∩ NonCube.** Needs pumps that leave the language; Q ∩ R and L6 are co-sparse. Dead for the same reason as interchange (§3).

**C7. Uniform Ginsburg across the number of segments k for (a(ab⁺)⁺)^k.** Same mechanism as agent A's label target, with word-valued blocks. Left to A; recorded.

## 3. Plan
Wave 1: C1. (a) Reformulate the N-patterns as lcp/lcs inequalities; (b) SAT search for Cover-Lemma counterexamples well beyond the 49M-tuple check of r6.md (block length ≤ 5); (c) attempt a written proof, by count-vector case.
Wave 2: C2 if C1 closes as "CF"; otherwise Ogden/Ginsburg-type analysis of the uncovered family.
