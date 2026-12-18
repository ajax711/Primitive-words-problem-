# A bounded-slice obstruction to ULP and bounded maximum multiplicity

**[written proof]** ULP of [r9_ulp §0](r9_ulp.md) is not context-free. The four-run question SL-STRAT there need not be decided. Use eight runs. More generally, fix c ≥ 1. No CFL on positive-drift words can accept every word with a unique longest canonical piece and reject every word with more than c longest pieces. The conclusion also holds for a language whose behavior is specified only on the positive-drift words of the slice below.

## Proof

Give a weight +1 and b weight −1. A forward cut precedes a rotation with all nonempty prefix sums positive. Write r = c+3 and take the regular language of exactly r pairs of nonempty runs, starting with a and ending with b. For

    w = ∏ (a^{A_i} b^{B_i}),    A_i > B_i ≥ 1,

the cuts in pair i occur before its first A_i−B_i letters. Indeed a later starting point either starts on b or reaches nonpositive height at the end of the pair. From an earlier starting point the suffix of this pair is strictly positive in every nonempty prefix, and so is each succeeding pair, then the remaining initial a's. Thus each pair contributes A_i−B_i−1 singleton pieces and one piece of length 2B_i+1. The number of longest pieces is precisely the multiplicity of the largest B_i. All cyclic rotations give the same answer.

Suppose the proposed language is CF. Color the runs with 2r distinct letters in their fixed order by taking inverse letter homomorphism and regular intersection. By the bounded CFL theorem of Ginsburg and Spanier [published], the exponent set is a finite union of linear sets whose period vectors have at most two nonzero entries. Equivalently, on this distinct-letter bounded language one can read the support bound directly from a parse tree by pumping its elementary contexts. Only the former result is needed. Let C bound all base entries and all period entries of one finite representation.

Take M > C+1, set every A_i = 3M, and let B = (M+1,M,…,M). The word must be accepted. In a component containing this point, some period used with positive coefficient increases B₁, since B₁ exceeds the base. Subtract that period once. All run lengths remain positive and every ascent is still longer than its descent. Now B₁ ≤ M and at most one other B_i decreased. At least r−2 = c+1 copies of M remain, contradicting rejection. This proves the theorem, including c=1. The reversed cut convention gives the reversed language, with the corresponding regular slice reversed.

## Limit and checks

[assessment] The deletion need not make a power. For example subtracting two from B₁ alone leaves a unique shortest b-run. A power would repeat that run. Thus Q can accept the resulting word and the proof gives no contradiction for Q. This also explains why searching for interleaving periods in four coordinates missed this obstruction.

[computational] Run `python3 scripts/ulp-check.py` from round6. It compares all the indicated single-period subtractions in a finite box against the forward cut implementation merged in Round 9. The proof does not depend on these tests.

The script checked 2742, 3510, 4278 and 5046 subtractions at c = 1, 2, 3 and 4 respectively, with no failures.
