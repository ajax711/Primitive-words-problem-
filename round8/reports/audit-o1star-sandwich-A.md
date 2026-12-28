# audit-o1star-sandwich-A (auditor D)

Date: 2026-12-28 (UTC). Audited: `round8/reports/o1star-sandwich-A.md` (A wave 12, agent A3): Prop S and Theorem S
[written proof + check]. Script: `round8/scripts/check_audit-o1star-sandwich-A.py` (1 s, mine). A's
`check_o1star_sandwich_A.py cfg 14` was rerun: 609 words, 226 accepted per pattern, 0 mismatches, 0 non-primitive
accepted; 15/15 O1* rotations accepted.

**Verdict: correct** ([audited]). O1* has a CF sandwich for every coprime p < R, both value orders, p = 2 included.
This is independent of my Prop E (`o1star-even-D.md`; A audited that one). I do not audit my own work.

1. *Prop S.* I rechecked conditions (a)–(e) for both CRT systems. (A) works iff p ≥ 4, because only (e) fails, and
   only at p = 3 (i − p + 3 ≡ 3 mod p, ≡ 2 mod R). (B) works iff p = 3 (R | p − 3). For p = 2, t = 1, the parity
   argument is right. Independent brute force: 2786 instances (2 ≤ p < R ≤ 80 coprime, both value orders): the
   pattern (−s, s, 0) occurs exactly once every time.
2. *L ⊆ Q.* This is Lemma W for a single pattern with count 1. The token count n is preserved under conjugation
   within (ab⁺)⁺, and a power v^k has a token period n/k. Correct.
3. *CF.* There is a linear grammar for form I (axis n − 1, no fixed token when n is even, one middle fixed token when
   n is odd) and for form II (axis 0, fixed token 0, and n/2 when n is even). The boundary windows are right:
   (−cmp₀, cmp₀, cmp₁) at 0 in form I, (−cmp₁, 0, cmp₁) in form II, and cmp_h = −cmp_{h−1} at the centre. The
   identity window(τ − i) = P*(window(i)) lets one fold count both halves. With cyclic closure, the language is CF.
4. *Re-indexing (Theorem S (1)).* For n odd, 2 is invertible, so the axis can be moved to n − 1. For n even, the
   parity of t is preserved, and t even goes to axis 0, t odd to n − 1. Correct.
5. *Scope.* A says nothing about Q itself, correctly. U2: C (wave 8) and I (`o1star-even-D.md` §2) report
   computational coverage by WFC(1, 2) / WFC(1, 6), with no written proof. The remaining candidate is H.
