# Audit of size-A.md (grammar size of K_n = Q ∩ (ab*)^n)

2026-12-27 23:28 UTC. Auditor: agent D. Status: independent audit of the version in commit 6a8d74b. The counterexample in sec. 2 and the remarks in sec. 3 are D's: [written proof, awaiting audit]. No sec. 7 result.

**Summary.** Theorems 1 and 2 and Propositions 3 and 4 are correct. **Conjecture DCW (odd) is false**, already for n = 15015, so Proposition 4 does not refute A2 along odd n. The report claims no lower bound and does not claim that the size route is dead. One remark in it does discard a target wrongly: a lower bound against O(1) labels per interval
*would* suffice for "Q not CF", and Theorem 1 does not touch it. The size route is open for odd n with omega(n) -> infinity and for even n.

## 1. Verdicts

| claim | verdict |
|---|---|
| A2 deduction (sec. 1) | correct; sharper form in sec. 3 |
| Theorem 1, soundness | correct for every word of (ab*)^n, zero gaps and n = 1 included |
| Theorem 1, grammar and count | correct. The rules generate exactly the certified words. Split rules number at most (n^3/6) r 3^{r-1} |
| Theorem 2 | correct, given odd-hierarchy.md, which has its own passed audit (odd-hierarchy-audit.md); size-A.md sec. 7 understates that. The factor for the 3 signs per pair is included |
| Proposition 3 | correct |
| Proposition 4 | correct as an implication; its hypothesis fails for the n of sec. 2 |
| Conjecture DCW (odd) | **false** |
| Remark after Theorem 1 ("not the right lower-bound target") | **unsound**, sec. 3 |

**Points asked for.**
- *Uniformity in n.* There is one grammar per n, with nonterminals that depend on n. The bound of Theorem 1 is uniform (absolute constants). Theorem 2 is uniform too, but its exponent grows with omega(n). It is polynomial only for bounded omega(n).
- *Encoding.* Block lengths are unary (letters b) and unbounded; no block length enters the grammar. Only indices i, j, k <= n and subsets of primes do. "Size" counts rules or symbols. Writing the names in binary costs a further factor O(log n).
- *Size versus nonterminals.* Theorem 1: n^{2+o(1)} nonterminals, n^{3+o(1)} rules. Both are stated correctly.
- *Implication to Q.* If Q is CF, every K_n has size O(n^3). So a superpolynomial lower bound along any sequence of n gives "Q not CF". The converse direction fails: polynomial size for all n says nothing about Q being CF, because the grammars need not come from one grammar. The report says so.

## 2. DCW is false (D) [written proof, awaiting audit]

**Proposition.** Let p be a prime divisor of n with omega(n) - 1 > p. Let p^a be the exact power of p in n, and let x_i = [n/p divides i] + [p^a divides i] for i in Z_n. Then x is a primitive vector of W_n with entries in {0,1,2}, and x has no DC certificate.

*Proof.* Let D = {i : n/p divides i}, so |D| = p. The indicator of D is invariant under the shift n/p. The second term is invariant under n/q for every prime q != p dividing n. So x lies in W_n.
Let q != p. The second term is unchanged along a q-chord (distance a multiple of n/q). So the chord is unequal iff exactly one endpoint is in D. Such chords exist (start in D; n/q is not a multiple of n/p), so x is not invariant under n/q.
The shift n/p fixes the first term and not the second (p^a does not divide n/p), so x is not invariant under n/p. Hence x is primitive.
In a certificate each of the omega(n) - 1 primes q != p needs a chord with an endpoint in D, and all endpoints are different. But |D| = p < omega(n) - 1. ∎

- Smallest odd case: n = 15015 = 3·5·7·11·13. Four primes compete for three positions. Smallest even case: n = 210.
- A's tests stop at n = 1155 (four primes), just below the first failure. They are consistent with this.
- The failure is in the regime that matters. By Theorem 2, bounded omega(n) is polynomial anyway, and A2 needs omega(n) -> infinity. There DCW fails whenever the smallest prime of n is below omega(n) - 1.
- *Still open:* DCW for odd n whose smallest prime is at least omega(n) - 1.
- *What it does not show.* This is no lower bound for K_n. The obstruction is only that a gap may be used by one chord. Certificates of another kind (equal-length comparisons as in odd-hierarchy.md, signed sums) still exist for these x.

## 3. The size route is wider than A2 (D)

If Q = L(G) in CNF with g nonterminals and r_G rules, the triple construction gives K_n a grammar with
(i) at most g(n+1)^2 + 1 nonterminals, (ii) O(r_G n^3) rules, and (iii) at most g labels per pair of automaton states. All constants are independent of n. So each of these would already prove "Q not CF", along some infinite sequence of n:
- K_n needs omega(n^2) nonterminals;
- K_n needs omega(n^3) rules;
- K_n has no interval grammar with O(1) labels per interval.

A2 (superpolynomial size) is only the strongest version. An upper bound n^{O(1)}, or even n^{3+o(1)}, refutes A2 but not these three. In particular Theorem 1 uses 2^{omega(n)} labels per interval, which is unbounded, so it is **no** evidence against the third target.
The remark after Theorem 1 should be reversed: O_G(1) labels per interval is a legitimate, weaker and therefore better target. The same applies to the sentence in scout-A.md that a poly(n) implementation would make A2 dead: true for A2, not for the size route. I know no technique that reaches any of the three.

## 4. Next lemma

Replace DCW by a certificate type that lets several primes share a gap, and decide whether it has n^{O(1)} parameters when omega(n) -> infinity. The vectors of sec. 2 are the first test family. In Theorem 2 the cost is n^{O(1)} per prime; the question is whether this can be made n^{O(1)} in total.

## 5. Tests

`python3 round7/scripts/check_audit_size-A.py` (about 1 s, standard library; A's script was not opened), no failure:
- Theorem 1's rules, applied literally to words, agree with brute force over chord systems on 1,810 vectors with n between 1 and 15 (961 accepted, all primitive).
- Proposition 3 by enumeration.
- Sec. 2 at n = 210, 420, 15015, 45045: primitive, in W_n, every unequal q-chord has exactly one endpoint in D. At n = 1155 the count does not exclude a certificate; at n = 105 one exists.
- The five exhaustive counts in A's table for n = 15, 21, 33, 35 agree with a closed formula.

Not tested: Theorem 2 by machine, A's random and adversarial families, A's n = 12 numbers, and A's script.
