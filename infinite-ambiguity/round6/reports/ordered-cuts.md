# Large changes of the three central offsets

**[written proof, unaudited]** We extend [central rigidity](central-rigidity.md) to some arbitrarily separated cuts. There is a directed cycle obstruction to the splice. In particular at a fixed central production with independent one-sided pumps at all three cuts, representatives of different normal lines have to form a strictly increasing chain in all three offsets within each fixed residue class. This is a necessary condition on parses in unrestricted grammars inside Q. Availability of the pumps is a hypothesis on the selected interfaces.

## 1. Statement

Use the near-square inputs and central rule A → B C of central-rigidity.md. Take a nondegenerate triangle, meaning the three parts B, C and the exterior each have between 1 and n markers inclusive. Mark its three seams by the preceding gap index, identifying the initial boundary with the last gap when needed. For the initial boundary the usual offset is zero. The three indices are distinct. At each seam there is a preceding part and a following part in circular order.

A seam is flexible if there is a fixed grammar derivation adding just w>0 copies of b there and returning to the same interface. For instance the three possibilities at the seams before B, between B and C, and after C respectively include

    B ⇒* b^w B or A ⇒* b^w A
    B ⇒* B b^w or C ⇒* b^w C
    C ⇒* C b^w or A ⇒* A b^w.

If the cut before B precedes the first marker we never add a prefix. Use this convention only when both parses cut there. For a common marker cut of zero this is automatic. Use one witness per flexible seam. The loops can be nested so any independent nonnegative counts are allowed. The central production remains available inside any wrapping of A. These particular witnesses depend only on G and the rule.

Take two parses P and P' at the same n,q,N,D with the same central production and marker cuts. The bounded defects may differ. Let dᵢ be the offset in P' minus that in P at seam i. Fix D as in central-rigidity.md, enlarged to be divisible by the witness lengths. There are constants K>1 and ε>0, independent of N, with the following test.

* A seam may be left untreated if |dᵢ| ≤ εN and D divides dᵢ.
* At every other seam require flexibility and wᵢ dividing dᵢ. For dᵢ>0 require the following part to switch from P to P' before the preceding part. For dᵢ<0 require the preceding part to switch first.

If the precedence graph is acyclic, **the two normal lines coincide**. Moreover at every treated seam with |dᵢ|>KεN the common normal vanishes. No upper bound is needed on these treated differences.

Consequently, when all seams are flexible and offsets agree modulo their witness lengths, different normal lines require all three differences strictly positive or all three strictly negative. Indeed one can treat every nonzero difference. If the offsets agree modulo D then the differences must even all exceed εN in absolute value, since ignoring one small seam breaks the cycle. Thus after choosing one representative per line in a fixed D-residue class, sorting by any offset sorts identically by both others. In particular, if qᵢ denotes the leading length at a seam, the number of such representatives is at most 1 + (DN minᵢ qᵢ + O(1))/(εN). Neither ε nor D is claimed uniform in n. The strict ordering without the quantitative separation needs only the fixed grammar moduli.

## 2. Splicing with corrections

Choose a topological order and switch one part at a time. Write e_L,e_R in {0,1} for whether the preceding and following parts at a given seam have switched. In the mixed word its gap length equals the full length in the following source plus

    (e_L − e_R) dᵢ.

This is just the difference of the supplied prefix and the prefix expected by the supplied suffix. At a cut before the first marker take the whole last gap from the exterior source instead, with no splice error or loop. At a treated seam this correction is always nonpositive. Add exactly its absolute value by the fixed loop. At untreated seams leave the error. All resulting gaps are divisible by D, even when a treated offset difference is divisible only by wᵢ. The mixed vector is within εN + O(1) per coordinate of DN(q,q).

Use the original chain decompositions of the three parts and **record each new loop separately** as a singleton column wᵢ times its coordinate vector. Do not recompute the decompositions after the splice. The old multipliers and the new ones are independently adjustable because the loops wrap the chosen interfaces. Noncrossing persists. Use a threshold ηDN on original multipliers just as in central-rigidity.md, and threshold KεN/wᵢ on added loop counts, including equality. In making the finite span exclusions and choosing right inverses include all the additional singleton columns. They introduce no new directions beyond the coordinate axes.

Choose K greater than twice the maximum infinity operator norm of the full-rank right inverses times the largest witness length (use 1 if there are no witnesses), and larger than 1. First choose η small enough that the omitted original columns, normalized by DN, contribute less than one third the least distance of (q,q) from spans missing W. Then choose ε sufficiently small that (3K+1)ε/D is below another third of this distance and Kε < ηD. The omitted loop contributions total at most 3KεN. Thus the large span contains W. If full rank it can subtract the actual error εN + O(1) by integral changes strictly smaller than every included multiplier for large N. That would give a square. So every mixed large span is a hyperplane by noncrossing and the antipodal component argument.

Consecutive stages have unchanged original columns on the other two parts. Any changed correction is at an endpoint of the switched part, so **assign it to that part** for this comparison, regardless of which variable supplied it. The correction at the third seam does not change. The deletion lemma of central-rigidity.md §1 therefore identifies both hyperplanes with W plus the very same outside span. This proves coincidence.

Every treated seam with |dᵢ|>KεN is split at some intermediate stage. Its included singleton forces the common normal to vanish there. When all nonzero differences are treated the actual errors have infinity norm at most DB, where B bounds both defects. In this case replace KεN by the **constant** K(DB+1) for the loop inclusion threshold in the entire proof. Omitted corrections are now bounded and each included multiplier still exceeds the correction cost. Hence every treated difference above this constant forces vanishing.

## 3. A restriction on the triangle

At least two seam coefficients of the normal are nonzero. Its support is one connected component containing antipodes. With no supported seam it would be confined to the open interior of one arc, which contains no antipodal pair. With only one supported seam its antipode lies in the opposite closed arc and cannot be reached without visiting another seam. Thus in the acyclic case at most one treated difference can exceed KεN.

Thus with full treatment and no directed cycle the **second largest absolute difference is O(1)**, uniformly in N. For example, with all three seams flexible, common witness residues and one offset held fixed, the remaining two offsets cannot both vary by more than K(DB+1) between any two parses.

In particular, for a family with all three seams flexible and fixed residues modulo D, any two members with two macroscopic offset differences (larger than KεN) must have **all three differences of the same strict sign and larger than εN in magnitude**, even if they have the same normal. Otherwise ignore small seams and apply the acyclic test.

The test does not rule out a cyclic order constraint. In that case the first switch necessarily produces an excess at one of its boundaries, and a one-sided addition cannot remove it. Nor does an arbitrary grammar have to offer a one-sided loop at these interfaces. The argument isolates two ways the unrestricted problem still escapes.

**[computational]** [check_ordered_cuts.py](../scripts/check_ordered_cuts.py) tests the ordering argument on 2,744 combinations of signed differences and treated subsets. Exactly 54 admit no order, all three seams treated with like strict signs. It checks the switch arithmetic only.
