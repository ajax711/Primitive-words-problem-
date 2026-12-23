# Two strict sectors do not suffice without the arithmetic hypothesis

**[written proof, unaudited]** We construct **one fixed CFL inside Q** with two peak phases and two distinct strict sector pairs. On one generic near-square it admits arbitrarily many independent normal lines, even though every parse exhibited has a strict singleton in each pair. The correction indices in [sector-splice.md](sector-splice.md) grow exponentially. Thus the counterexample there at the level of matrices extends to actual grammar parses. In particular removing the bounded-index assumption from that report's two-witness conclusion is false.

## 1. Binary format

Use blocks of four gaps

    a b^x a b^y a b^z a b^v

with nonnegative lengths. Call x the data. Use y>z as a start flag and y<z otherwise. Form four segments in order A,B,A',B'. Each segment has a start block followed by a positive **even** number r of ordinary blocks. Use r local to the segment unless specified. The flag gaps and v are otherwise free. There are exactly four start flags.

In a power whose prime exponent is odd, that prime divides the block count since it divides the marker count. The shift by one copy thus preserves the grouping and the prime divides four, impossible. An even exponent gives a square. The block count is even, so the half turn preserves the grouping. It sends the first flag to the third, since the two equal halves have equal flag counts. Thus in any square A=A' and B=B' block for block.

## 2. A fixed language

Write x₀,…,xᵣ for the data in a segment. Independently in each segment take positive integers c₁,…,cᵣ. Take wᵢ=4 throughout, except that in A and A' independently choose **exactly one** j in {1,…,r} with wⱼ=12. At the same choice set εⱼ₋₁=1, with all other ε zero. In B and B' all ε are zero.

Use positive integers t,u,u',s,h. Define three parameters for each segment by the table.

| segment | P | tag | excess |
|---|---|---|---|
| A | t+u | 2 | 4s |
| B | u | 6 | 0 |
| A' | t+u' | 0 | 0 |
| B' | u' | 0 | 12h |

Generate precisely

    x₀ = P + ε₀ + w₁ c₁
    xᵢ = cᵢ + εᵢ + wᵢ₊₁ cᵢ₊₁      (1 ≤ i < r)
    xᵣ = cᵣ + tag + excess.

This is context-free uniformly in all lengths. For precision, after the opening marker of A, put the b^t part first. Its partner in A' also comes first, immediately after the opening marker there. Inside this matched pair put b^u first and its partner immediately after the opening marker of B. After the second b^t do the same for u' between A' and B'. Thus these three equal wrappers are nested or disjoint. They can require positive exponents by making the first step mandatory.

After those initial contributions, the rest of each segment is a concatenation of r units

    b^{εᵢ₋₁} b^{wᵢ cᵢ} Lᵢ₋₁ b^{cᵢ}          (i=1,…,r)

followed by the tag and excess in unary and Lᵣ. Here Lᵢ is the rest of block i after its data, followed by the opening marker of the next block if one exists. The last Lᵣ before another segment includes its opening marker, so the wrapper endpoints above lie at the required cuts. Each Lᵢ is context-free by ordinary unary comparison. Each unit is a single fixed-ratio wrapping recursion about Lᵢ₋₁. The sequence of unit types is regular, recording parity, the flag at the beginning, and whether the unique choice has been made. This describes a fixed grammar by concatenation, wrapping and substitution into regular languages. The two choices of j are **not synchronized** by the grammar.

## 3. Why no square can occur

Set W₀=1, Wᵢ=∏_{l=1}^i wₗ. Elimination of c gives

    P = Σ_{i=0}^r (−1)^i Wᵢ xᵢ − E − Wᵣ(tag + excess),
    E = Σ_{i=0}^{r−1} (−1)^i Wᵢ εᵢ.

This uses even r. E is (−4)^{j−1} for an A-type segment, zero otherwise.

Suppose the two halves coincide. Let r be the common A length parameter and l the common B length parameter. Subtract the expressions for P in the combination A−B−A'+B'. The left side is zero. Denote by Z the A minus A' difference of the two weighted data sums **minus** the corresponding difference of E. The B data cancel. Therefore

    Z = 6·4^r + 12·4^r s − 6·4^l + 12·4^l h.                 (1)

If the two A choices differ, let i be the earlier one. The data weights agree through i−1 and all later data coefficients are multiples of 4^i. The difference of E is divisible by 4^{i−1} but not by 2·4^{i−1}. Thus the exact exponent of two in Z is 2(i−1). On the right, if l<r it is 2l+1 since the B coefficient −6+12h is twice an odd integer. If l≥r the right side is divisible by 2·4^r. Both are impossible.

If the choices agree, Z=0. When r≠l the lower power of four on the right has coefficient twice an odd integer, so cannot cancel. When r=l the right side is 12·4^r(s+h)>0. This proves soundness for every generated word. In particular the tags prevent a short B chain from cancelling a disagreement deep in a long A chain.

## 4. One generic near-square with r independent comparisons

Now choose the same even r≥2 for all four segments, and choose the same j in A and A' for each of the parses to be exhibited. The half has n=8(r+1) gaps. Use as the two peak phases x₀ of A and B. Take the unperturbed halves identical, all entries DN times positive integral leading lengths q. Increase just x₀ of A by D.

The leading lengths can satisfy all the genericity and small filler conditions of three-peak-splice.md §9 for the fixed grammar. To see the required open region, take the A peak larger than the B peak by a fixed positive fraction, and all nonpeak data very small. Within each data tail take qᵢ>20 qᵢ₊₁ for 1≤i<r. Choose flag inequalities strictly as required, using small lengths. These open conditions allow the finite exceptional spans to be avoided, shrinking filler ratios as needed, and rational choices can be scaled to integers.

Take D divisible by 24·4^r in addition to the earlier requirements. Set s=h=D/(24·4^r). For any choice j solve the segment equations backwards from cᵣ, then recover P. All cᵢ are positive of order N for large N by the tail inequalities. The difference of the recovered P values in the combination A−B−A'+B' is now

    D − 12·4^r(s+h) = 0.

Set u=P_B, u'=P_B' and t=P_A−P_B=P_A'−P_B'. All three are positive of order N since the two peak sizes are separated and the data tails sufficiently small. This gives r parses of **the same primitive word**.

On data positions take the row with coefficients (−1)^i Wᵢ multiplied by the segment signs +,−,−,+, and extend by zero on the other gaps. It is antisymmetric and evaluates to D. It annihilates each cᵢ column and the t,u,u' columns. These pair columns form a spanning tree on the data positions, namely the four chains joined by the three wrappers. Their perpendicular there is one-dimensional. The flag gaps have large independent directions spanning their coordinates, from the common part and the strict excess of each comparison, and v is free. Thus the row is the unique oriented large-column normal up to scaling. On A positions i=1,…,r, dividing column i by (−4)^i gives entries 1 for i<j and 3 for i≥j. Subtracting successive rows isolates the first r−1 coordinates, and the final row has last entry 3. The r rows are independent.

For the correspondence to actual trees use separate variables for each wrapper with recursive step b^w U b, a nonrecursive base giving its interior, and separate unary progression variables for the final excesses. The mandatory first step can be outside the recursion. Binarize by fresh intermediate variables and introduce terminal variables for letters. The regular sequence of units can use a right-linear control with each transition emitting one whole unit. Following such a transition to the rest sheds markers, so it cannot make a repeatable b-only step on a marker chain. No recursive call goes from a wrapper interior back to that wrapper. The only recurring marker-chain steps on the data gaps are the specified wrappers, with b-only siblings of fixed lengths. Repeated final unary excesses give progression increments 4 and 12 by using those step sizes in the unary decomposition. Finite tag and choice bits are fixed terminals. Unit rules for finite choices can be inlined. These conventions realize the stated large columns by the protected decomposition, up to bounded residual steps. Thresholds can be taken below the finitely many positive limiting multiplicities for fixed r. The excesses are bounded in N and give strict independently addable columns, not large ones.

## 5. The two correction indices

The supported peaks H are exactly the four segment starts in the data sequence. The A and A' open sectors form one pair, and B and B' the other. The positive strict addition 4 at the last A datum and the positive strict addition 12 at the last B' datum each have row cost 12·4^r. In either sector-pair lattice of sector-splice.md §1 every other generator has zero cost. Since the row is 1 at the first peak, any index m is divisible by 12·4^r. Conversely the chain relations reduce the witness to a signed 12·4^r multiple of its own peak unit. The three equal wrappers transport that multiple to every peak up to sign. Thus the least index in either pair is exactly 12·4^r.

This is an obstruction to **dropping** the index condition. It does not answer the original question. The language uses four regularly positioned starts identified by strict local comparisons. A grammar for Q must also handle inputs where such a flag pattern is absent.

## 6. Exponentially many normal lines, varying independently in both pairs

The same construction can be strengthened. Keep the four-flag format and the equations for the data, with these changes.

* In **each** segment choose an arbitrary binary list of length half its even parameter. Each bit chooses (8,24) or (24,8) for the next pair of w entries. At the position immediately before the first edge of such a pair set ε to zero for the first choice, and to 1 in A,A' or 2 in B,B' for the second choice. All other ε are zero.
* Both unprimed segments have tag 4, both primed segments tag zero. The only excesses are 8s in A and 8h in B', with s,h positive.

This is still one fixed grammar using a regular list of unit types. Write U_r = 8^r 3^{r/2}, the final product for every list of length r/2. For a putative square let Z_A be the difference of the weighted data sums minus the difference of E as before, and define Z_B likewise. Equation (1) becomes

    Z_A − Z_B = U_r (4 + 8s) + U_l (−4 + 8h).

If the first mismatch in the A lists is at zero-based bit j, the exact exponent of two in Z_A is 6j. Indeed the E term has leading difference ±U_{2j}, and the first affected data weight is divisible by 2^{6j+3}. Later E terms are divisible by 2^{6j+6}. The corresponding exponent in Z_B for a first mismatch at j is 6j+1. If both pairs disagree the two valuations differ, so the smaller one survives subtraction. The right side for r≠l has exponent 3 min(r,l)+2, which is 2 modulo 6. For r=l it is strictly positive and divisible by 2^{3r+3}, beyond every possible mismatch exponent. Thus disagreements are impossible, and when there are none the right side is still nonzero. This proves soundness.

In §4 take qᵢ>30 qᵢ₊₁ on the tails, take D divisible by 16 U_r and set s=h=D/(16 U_r). The very same backwards solution works for **every** pair of binary lists copied to their corresponding primed segments. On this one word there are 2^r distinct lines. The normalized row on a segment depends on each bit in exactly one coordinate, the data index 2j+1, because the two-step products agree. Varying the A and B lists separately therefore gives an affine cube of dimension r, and the linear span has dimension r+1 including the common peak coordinate. The strict indices are now 8 U_r by the same calculation as in §5. This explicitly defeats a reduction to a bounded union of classes in which just one sector pair can vary, if there is no arithmetic condition: each class fixing one pair has at most 2^{r/2} of these lines.

An arithmetic feature distinguishes the examples from a proposed counterexample to the conjecture. The **soundness** arguments work for all derivations, but the **simultaneous realization** arguments use a large common multiple D. They do not prove coverage of arbitrary residues, arbitrary input shapes or all primitive words.

**[computational]** [check_two_sector_example.py](../scripts/check_two_sector_example.py) reconstructs all parameters of the data equations at r=12 with s=h=1 (12 and 4,096 lines respectively). It rejects 4,320 and 1,040,400 putative square equations for even segment parameters from 2 through 8, three choices of each excess parameter, and a fixed polynomial test sequence of data. These are arithmetic checks. The universal claim uses the written proof.
