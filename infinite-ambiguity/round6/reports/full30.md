# The full 30-section slice

Written proof with two Z3 checks, awaiting independent audit. This supersedes
the open three-prime example in [reflected columns](reflected-columns.md).
It does **not** solve unrestricted Q.

**Claim.** For D = a(ab⁺)⁺, Q ∩ D^30 is context-free, with arbitrary lengths.

Use the 30 sections z_i and spacings 15,10,6 of reflected-columns §2.
Take a finite union of the following sound CF tests.

1. Include the equal-length sandwich of reflected-columns §2. Add the
   primitive length tuple by [all counts](all-counts.md). Include the
   single-section replacement sandwiches of reflected-columns §5 for
   each proper frame size dividing 30.
2. The disjoint and shared comparisons of reflected-columns §2, now
   including the length-difference witnesses of
   [Round 8 R6](../../../round8/reports/r6cover-D.md) §1. Write L_i for
   length, r_ij and t_ij for longest common prefix and suffix lengths.
   A shared test with center u, prefix partner p and suffix partner q
   succeeds on those two comparisons iff

       r_up + t_uq < L_u.

   Indeed these give the least possible prefix distance and least
   possible suffix distance of mismatches, including a partner ending
   early as a mismatch. A disjoint inequality can use either orientation.
3. For each u and (a,b)=(10,15) or (15,20), put q=u+a, p=u+b
   modulo 30. Use the same shared two comparisons (directions 2 and 3).
   Add either a prefix comparison of q against q−6 or a suffix comparison
   of p against p+6. Require the two comparisons at the additional
   shared vertex to have disjoint counted pieces as well, allowing a
   common mismatch bit. These are sound since they also exclude
   exponent 5. They are CF because the additional prefix comparison
   lies between the suffix of u and the suffix of q, whereas the
   additional suffix comparison lies after the prefix of p before
   returning to u. At every vertex choose the earliest prefix mismatch
   and latest suffix mismatch for the existence argument. The grammar
   need only guess witnesses, so there is no need to test optimality.
   At a common bit both letter tests, including any partner end flags,
   are finite-state checks.

All indices may be rotated, by cyclic closure at tagged section boundaries.
Suppose a primitive tuple is missed. Rotate to z_0 ≠ z_15. No direction
can have all its inequalities incident to one vertex, since erasing
that vertex's exceptional value would give a periodic tuple, addressed
by test 1. More explicitly the remaining members of its shift orbit
are equal, and every other orbit is constant.

**First finite check.** All sections outside indices divisible by 5
must satisfy z_i=z_{i+5}. The first solver query in
[check_full30.py](../scripts/check_full30.py) asserts the negation.
It uses integer equality classes v_i for whole sections, v_0=0,v_15=1,
one inequality per direction, no disjoint triple, no successful shared
test with a third disjoint inequality, and the preceding no-single-vertex
condition. Lengths are not constant (the equal case is already covered
by reflected-columns §§2–3), but invariant in some direction by test 1.
For unequal words of equal length the common prefix and suffix lengths
sum to strictly less than that length. For any three words, a shorter
common prefix against one than against the other fixes the common
prefix of the latter two at the shorter length, and likewise for suffixes.
Only a subset of these necessary identities is used. The result is unsat.

**Reduction to six.** The six sections at indices divisible by five
are invariant under neither step 15 nor step 10, since all other sections
are invariant under both. Their length tuple cannot be primitive.
Otherwise the full length tuple fails both steps and also step 6,
since step 6 would send these six entries to one constant residue class.
Apply the combinatorial R6 Cover Lemma of Round 8 to these six words.
It applies to arbitrary section contents. Thus some shared comparison
of test 3 succeeds on its first two pairs. Between its three vertices
there is an open arc of length 15 steps (from p to u or u to q).
If the four background residue classes are not all identical, two
consecutive ones among residues 1,2,3,4 differ. Inside that arc take
their representatives at offsets j and j+6 from its initial vertex,
j in {1,2,3}. These give the missing disjoint direction 5, contradicting
test 2. Hence all background sections equal z_1.

**Second finite check.** With that constant background the second
query requires existence of the R6 shared comparison just proved.
For every such success both possible extensions must fail, so

    r(q,1)+t(u,q) ≥ L_q,    r(u,p)+t(p,1) ≥ L_p.

These are precisely the two additional overlap obstructions since
q−6 and p+6 are background. The same prefix and suffix identities
on the six active words and z_1, plus equality substitution, suffice
with the other necessary conditions to give unsat. This proves coverage.

The two queries were checked using z3-solver 5.5.0. Run
`python3 scripts/check_full30.py` and also the earlier equal-case
script. No independently checked UNSAT certificate is supplied.
