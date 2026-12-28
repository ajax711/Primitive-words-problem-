# remarkC-D: the test language of A's Remark C is not context-free

Date: 2026-12-28 (UTC). Author: D. Status: **[written proof, awaiting audit]** (a standard Ogden argument; auditor
must not be D). Settles the question left open in `uniform-A.md` §4, Remark C.

**Claim.** L_C = {a^i b^y a^j b^z a^k : i, y, j, z, k ≥ 0, j = i + k, y ≠ z} is not context-free.

*Reduction.* L′ := L_C ∩ a⁺b⁺a⁺b⁺. A word a^i b^y a^j b^z with all exponents ≥ 1 has exactly one factorisation of the
form a^i b^y a^j b^z a^k (the last a-block is empty, k = 0), so L′ = {a^i b^y a^i b^z : i, y, z ≥ 1, y ≠ z}. If L_C were
CF, so would be L′. We show L′ is not CF.

*Proof for L′.* Let p be an Ogden constant for L′, N = p ≥ 3, and
w = a^N b^N a^N b^{N+N!} ∈ L′, with blocks B₁ = a^N, B₂ = b^N, B₃ = a^N, B₄ = b^{N+N!}.
**Mark every position of B₂ and B₃.** Ogden gives w = u v x y′ z′ with v y′ containing ≥ 1 mark, v x y′ containing
≤ p marks, and u vᵗ x y′ᵗ z′ ∈ L′ for all t ≥ 0.
- If v or y′ contains two different letters, t = 2 leaves a⁺b⁺a⁺b⁺. So each nonempty piece lies inside one block.
- v x y′ does not meet both B₁ and B₃: it would contain B₂ (N = p marks) and a mark of B₃. Likewise it does not
  meet both B₂ and B₄ (it would contain B₃ and a mark of B₂).
- So the set of blocks met by the nonempty pieces is one of {B₂}, {B₁,B₂}, {B₂,B₃}, {B₃}, {B₃,B₄} ({B₁} and {B₄}
  alone carry no mark).
Cases:
1. {B₁,B₂}: the first a-block changes and the second does not; t = 0 gives i′ < N = j′, not in L′.
2. {B₂}: only y changes, by (t − 1)·r with 1 ≤ r = |v y′| ≤ p ≤ N, so r | N!; t = 1 + N!/r gives y = N + N! = z.
3. {B₂,B₃}, {B₃}, {B₃,B₄}: the second a-block changes and the first does not; t = 0 gives j′ < N = i′.
Every case leaves L′, a contradiction. ∎

**Why A's attempt failed.** With marks on one b-block only, v at the end of B₂ and y′ at the start of B₄ is allowed
(x = B₃ is unmarked); pumping both b-blocks equally keeps y ≠ z and j = i + k. Marking B₃ as well forbids this.

**What it means [assessment].** The "natural" model-3 certificate for the even two-spike family (a node spanning
the two spikes with matched a-counts on both sides and differing end gaps) is not CF, so a CFG for Q cannot use
it in this exposed form. This is not evidence for a lower bound: other certificates may cover the family (A's Remark C
says the same), and exposed-certificate impossibility results are closed as lower-bound tools (round 8 prompt §3,
`thmR_unif.md`).
