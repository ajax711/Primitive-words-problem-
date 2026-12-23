# Digit comparisons on nearly equal gaps

**[written proof, unaudited]** We remove the decreasing-tail requirement of [digit-cover.md](digit-cover.md) for a family of lengths. One fixed CFL inside Q accepts every data discrepancy on a neighborhood of equal data sizes for each such length, without common divisibility. The neighborhood may shrink with length. Both the four-start condition and this quantitative qualification are important.

## 1. Statement

Use the binary four-gap blocks and four segments A,B,A',B' of [two-sector-example.md](two-sector-example.md) §1. The data are the first gap of every block. Use the same flag inequalities, but every segment now has an even number of blocks of the form 4m+2 (m≥1). The four parameters need not agree in the grammar. The proof excluding odd prime exponents and aligning any square still applies.

For every fixed m≥1 there exists ε_m>0 such that, if all four parameters equal m and all data are between (1−ε_m)N and (1+ε_m)N for sufficiently large N, the grammar accepts whenever some corresponding data differ. The flag inequalities must hold. The sizes of the three other gaps per block are unrestricted. Thus all gaps may be arbitrarily close in ratio to one. The grammar may accept additional primitive words.

## 2. Modify the slot layout

Use the machinery of digit-cover.md §§1–3 with R=4096, b=12, otherwise the same choices of λ, α, β, γ, sign and modes. In particular a first terminal digit must have valuation below 7. Use K_A in {256,512} for both A segments and K_B in {32,64} for both B segments. Write K for the relevant value.

The data indices are 0,…,4m+1. First use 4m edges in one of two layouts, chosen globally:

* m four-edge slots, or
* a two-edge slot, m−1 four-edge slots and a two-edge slot.

The second layout includes two two-edge slots when m=1. For a slot give the consecutive **prefix products** relative to the beginning of that slot. The weights themselves are the successive quotients starting from 1. All quotients are positive integers.

    two-edge:             K, R
    four-edge type I:     a, a, K, R       with a=8 or 16
    four-edge type II:    K, a, a, R       with a=K or 2K

Use one common type for all four-edge slots, with the low or high choice independently coding bit 0 or 1. Use bit offsets only in four-edge slots. Every slot starts at an even data index, and all products within it after the first step are divisible by 8. The terminal slot for the digit rule is index 4m, weighted by R^M where M is the number of slots (m or m+1).

There is one further edge to datum x_{4m+1}. Set v=R−1 and u_K=R−K. Choose a common shift τ in {0,…,v−1} independently for each segment **type**, using identical shifts on corresponding segments. Generate for positive integer c

    x_{4m+1} = v c + τ + ρ,        0≤ρ<v.

At position 4m add u_K c to the usual terminal formula, keeping the terminal tag, excess and offsets at 4m. This is a fixed-ratio wrapper around the remaining part of block 4m and the next marker, then a bounded suffix. Consequently the effective terminal datum in the previous identities is

    x*_{4m} = x_{4m} − u_K floor((x_{4m+1}−τ)/v).

Use different names for c and the two matching variables u,u' in the initial contributions of digit-cover.md. All choices of shift, K, layout and type form a finite union. All lists inside each choice require only finite control in addition to the earlier wrappers.

In a square the effective terminal data coincide in corresponding segments. A bit disagreement changes only prefix products divisible by 8 at intermediate data, and leaves each slot's total product fixed. Therefore the valuation proof in digit-cover.md §3 applies verbatim with M in place of its slot count. This proves soundness.

## 3. Why the equations can be realized near equality

First set every datum to one in the real leading equations, ignoring bounded offsets, the rounding error and for now the excesses. The last edge leaves effective terminal amount

    t_K = 1 − u_K/v = (K−1)/(R−1).

Backward solution across an edge of weight w maps the amount z on its right to 1−wz on its left. A slot of even length has composite map z ↦ 1−K+Rz for **all** the listed choices, by their alternating prefix sums. This fixes t_K. All intermediate amounts are positive and less than one: given the left value strictly between zero and one, the forward recurrence z=(1−left)/w stays strictly in that interval, and the slot map has unique preimage of t_K. Thus the initial P values are t_{K_A} and t_{K_B}, with t_{K_A}>2t_{K_B}. This accommodates either λ and leaves strictly positive values of both u variables and of t.

For fixed m there are finitely many layouts and bit lists. The weighted sums are linear in the effective data. For corresponding choices the difference of these sums, including the λ factor, has size at most C_m(ε_m N+1) since the rounding errors are bounded. The digit-cover.md §4 choice of excesses is bounded by another constant depending on m times this bound plus a constant. All offsets are bounded. Backward evaluation of the finitely many linear recurrences thus changes every recovered amount from its equal-data value times N by at most C'_m(ε_m N+1). Choose ε_m small enough and then N large enough to retain positivity everywhere. This also ensures positive c on the last edge. These bounds are simultaneous over all the choices used below.

## 4. Detection of every data discrepancy

Suppose all choices with copied bits on corresponding segments give Z=0 in digit-cover.md §4, using the effective terminal data. Varying λ separates the A and B comparisons. Fix one type of segment and write Δᵢ for its data minus its partner's.

In type I, changing one bit isolates a nonzero multiple of the difference of the discrepancies at the first and second interior positions of that slot. Type II isolates the second and third. The unshifted layout links positions 4j+1 through 4j+3. The shifted layout links 4j+3 through 4j+5 wherever the four-edge slot fits. Hence Δ₁,…,Δ_{4m−1} have one common value d, also for m=1.

Vary τ through a complete residue system. The difference of the two terminal floors must be constant, as all other terms are unchanged. Its average is Δ_{4m+1}/v by summing floors over a full period. Thus Δ_{4m+1}=v h for an integer h and the effective discrepancy at 4m is Δ_{4m}−u_K h.

For a constant discrepancy d on positions through 4m−1 and effective terminal discrepancy t_K d, the weighted sum is t_K d by the fixed point calculation. Therefore our zero equations read

    0 = Δ₀ − d + t_K d + R^M (Δ_{4m} − u_K h − t_K d).

For fixed K, the two distinct M force the bracket and the preceding constant term to vanish separately. Varying K now gives d=Δ₀=0 and h=Δ_{4m}=0. This proves that any actual data discrepancy allows Z≠0. Encode that integer exactly by the plain or digit choice of digit-cover.md §4. That argument only needs powers R^M at slot boundaries, the bit offsets at valuation below 3, and R divisible by 128 with R/128>λ. All hold here. The data and parameters are integral, and §3 gives the required positivity. This proves the claimed coverage.

## 5. Scope

For a unit discrepancy at the first A datum, all 2^{2m} copied-bit choices in the unshifted layout work with Z=1 and give distinct rows. This works even at equal baseline data. The family still has four starts. In fact for block streams with four explicit start labels, once those labels are available the two halves can be compared by simpler nondeterministic mismatch tests. The point here is the mechanism generating the many comparison rows in one sound grammar, not the difficulty of testing an explicitly marked pair. A general primitive word need not admit the required grouping or the flag pattern.

**[computational]** [check_balanced_digit_cover.py](../scripts/check_balanced_digit_cover.py) checks strict leading positivity and the exact fixed point on 1,512 lists of weights at m=1,…,6, and full rank in all twelve cases (two K families per m) after scaling the last discrepancy by v. These tests are separate from the universal proof.
