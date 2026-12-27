# Audit of Agent B, waves 1-3 (scout-B, foldaxis-B, kruns-B)

2026-12-27 22:40 UTC. Auditor: agent D. Status: independent audit. B claims no result in the sense of prompt sec. 7, and none is implied here.

**Summary.** All proved items are correct. One status is overstated: route B5 is not killed as a statement, it is *equivalent* to the main problem.

| claim | verdict |
|---|---|
| S1 index threshold 1 + log2 n | correct |
| S2 decoding lift | correct (d odd gives 4 \| 2m/d, so 2d is a proper even period) |
| S3 the (2-eps)^n lemma is false | correct |
| "B5 is killed by S2 and S3" | **overstated**, see below |
| "B6 killed" | correct only as B qualifies it: even runs >= 6 and 4 \| n; the other residues are open |
| B3 "killed" | [assessment] only, as B says; not checked |
| Theorem A with the count n prod(1 - p^{-v_p}) | correct |
| Corollary (some rotation has a primitive central difference) | correct; the written proof skips a parity point, supplied below |
| Lemma 1 (L_T in Q, linear CF) and the consequence of Conjecture R | correct |
| Theorem C (sandwich for K equal runs) | correct, given the audited all-counts theorem at n = 3K |

**B5.** S3 refutes only the lemma hoped for. The statement "primitive x in {N,M}^n, all n, N, M, has no sandwich" stays open, and it is equivalent to "Q is not CF":
if Q is CF, then Q is a sandwich. Conversely, if L is a sandwich, then L cap {ab,abb}* contains every primitive word of {ab,abb}* (take N=1, M=2) and
only primitive words, so Q cap {ab,abb}* is CF, hence Q is CF (known equivalence, poly_T1.md T1-P2). Unbounded N, M give a reformulation, not a weaker target.

**Parity gap in the corollary.** Rotating by r changes the axis c by 2r. For even n only axes of one parity are central (c odd, for the pairing of i with n-1-i), and Theorem A
does not say which parity the good axes have. Repair: let n = 2^v n', n' odd. If v >= 2, at least 2^{v-1} - 1 >= 1 odd classes mod 2^v are allowed; combine with the
other primes by CRT. If v = 1, period n/2 fails for D^c unless c k = r (mod n) for every odd k with x^(k) != 0. If only k = n/2 occurs, x^(k) is real, so the bad c are even and
all odd c pass the test at 2. Otherwise some such k has q = n'/gcd(n',k) > 1, and the bad c for p = 2 lie in one class mod 2q. Among odd c the primes p | n' allow
at least prod(p^{v_p} - 1) classes mod n', and the class mod q removes some of them. Not all: pick a prime p | q; at least two classes mod p^{v_p} are allowed, and if they all
agree with the bad class mod the p-part of q, then p^{v_p} - 1 <= p^{v_p - 1}, which is impossible for p >= 3. So one choice at p avoids the bad class mod q. Checked by brute force below.

**Theorem C, steps attacked.** (i) Several parses of one x: harmless, since soundness holds for any parse with g primitive. (ii) y_i = v_i or not: the start of each maximal
S-interval is still the group-ending pair, because z >= 1. (iii) A nonzero shift cannot fix a group-ending pair, so e != 0 mod K, and z_i is the gap between consecutive
group-ending pairs minus 2. (iv) CF closure: the substitution erases one tagged a, which is allowed. (v) Coverage: k_i even and >= 6 gives z_i = (k_i - 4)/2 >= 1. No flaw.

**Tests.** `round7/scripts/check_audit_B.py` (5 s, written without reading B's scripts): Theorem A and the central form on 83,564 primitive vectors; Theorem C with all parses enumerated:
44,632 accepted vectors, all primitive, and 108 coverage cases. B's three scripts were rerun: they pass, with the counts B reports. The large C++ run (n up to 26) was not repeated.
