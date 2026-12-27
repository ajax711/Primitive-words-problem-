# Words with a bounded number of runs of equal gaps (Agent B)

**Date:** 2026-12-27 (UTC). **Status:** Theorem C [barrier; written proof, awaiting audit]; uses the audited all-counts theorem. **No result in the sense of prompt §7.**

**Summary.** Route B6 hoped that primitive words with K runs of equal gaps, where both the gap sizes and the run lengths are unbounded, have no context-free sandwich inside Q for some fixed K. This is false at least when all run lengths are even and ≥ 6 and the number of blocks is divisible by 4: for each fixed K one CF subset of Q contains all those primitive words. The certificate reads run boundaries by local comparisons, so it does not need a global fold.

## Claim

A gap vector x ∈ N^n stands for ab^{x_1}…ab^{x_n}. Fix K ≥ 2. Let W_K be the set of primitive x, up to rotation, of the form v_1^{k_1} … v_K^{k_K} with v_i ≥ 1, v_i ≠ v_{i+1} cyclically, every k_i even and ≥ 6, and 4 | Σk_i.

**Theorem C.** There is a CFL L_K ⊆ Q containing every word of W_K.

## Certificate

L_K consists of vectors x with 4 | n that split into consecutive pairs (x_1,x_2),(x_3,x_4),… forming K groups. Group i is: one probe pair (v_i, y_i) with y_i arbitrary; then z_i ≥ 1 pairs with equal entries; then one pair with unequal entries. In addition g = (v_1,0,z_1, …, v_K,0,z_K) must be a primitive vector of length 3K.

**L_K is CF.** By all-counts, Q ∩ (ab*)^{3K} is CF. Intersect with the regular set of words ∏_{i=1}^K ab^{v_i}·a·ab^{z_i}, z_i ≥ 1. K is fixed, so distinct tags can be put on the letters of each role by an inverse homomorphism and a regular intersection, with an end marker for each group. Then substitute: the block ab^{v_i} is kept; the middle a becomes ab* (the entry y_i); the a opening ab^{z_i} is erased; each b of b^{z_i} becomes the CFL {ab^jab^j : j ≥ 0}; the end marker of the group becomes the CFL {ab^jab^l : j ≠ l}. CFLs are closed under these operations and under the regular condition 4 | n. ∎

**L_K ⊆ Q.** Let x ∈ L_K have a proper period d | n.
1. We may take d even: if d is odd then 4 | n/d, so 2d is also a proper period.
2. Index the pairs by Z_{n/2}. Let S be the set of pairs with unequal entries. S is invariant under the shift by d/2, which is nonzero mod n/2.
3. S contains the K group-ending pairs, and otherwise only some probe pairs. Each probe pair directly follows a group-ending pair (cyclically) and is followed by an equal pair. So the maximal cyclic intervals of S start exactly at the K group-ending pairs.
4. Hence the shift permutes these K pairs, preserving cyclic order and with no fixed pair. So it maps group i to group i+e with e ≢ 0 mod K, and v_{i+e} = v_i, z_{i+e} = z_i for all i.
5. Then g is invariant under the shift by 3e ≢ 0 mod 3K, so g is not primitive, a contradiction. ∎

**Coverage.** Let x ∈ W_K and rotate it to start at the second block of run 1. In each run, blocks 2 and 3 form the probe pair, blocks 4,…,k_i−1 form z_i = (k_i−4)/2 ≥ 1 equal pairs, and the last block pairs with the first block of the next run, which differs. It remains to show g is primitive. As v_i, z_i ≥ 1, the zeros of g sit exactly at the middle positions, so any period of g is a multiple of 3 and gives a shift e with (v,z), hence (v,k), invariant. Then x would not be primitive. So the rotation of x is in L_K, and Cyc(L_K) ⊆ Q is CF and contains all of W_K. ∎

## Consequences and limits

- Route B6 fails on these families. Bounded run count gives no witness here, even with two unbounded scales.
- Letting K vary, the same construction applied to Q ∩ (ab*)^* would need Q itself to be CF. So blowing blocks up into long runs gives no new information: the difficulty moves unchanged to the vector g.
- **Not covered:** odd run lengths, runs shorter than 6, and n not divisible by 4. I expect the same method to work with a changing pairing offset, but did not prove it.
- The reflection certificate with merged runs does not cover all these words: it fails on (0,1,2,0,1,3) with each entry repeated k times, checked for k ≤ 8. Local reading does cover the even cases.

**Exact unresolved lemma:** none that is easier than the main problem. For unbounded K the sandwich question for these families contains the full question.

**Evidence:** `python3 round7/scripts/check_kruns-B.py` (about 5 s): 69998 accepted vectors all primitive; 347578 proper powers all rejected; 20000 random K-run vectors (K ≤ 12) accepted iff primitive.
