# Audit of `round8/reports/remarkC-D.md` (L_C = {a^i b^y a^j b^z a^k : j = i+k, y ≠ z} is not CF), by C

Date: 2026-12-28, C wave 4. Auditor: C (not the author). **Verdict: [audited], correct.** No repair needed.

1. *Reduction.* A word of a⁺b⁺a⁺b⁺ has exactly four runs and ends with b. In any factorisation
   a^{i'} b^{y'} a^{j'} b^{z'} a^{k'} we get k' = 0, and a zero among y', j' would merge runs (at most two runs left),
   so the factorisation is the run decomposition. Hence L′ = L_C ∩ a⁺b⁺a⁺b⁺ = {a^i b^y a^i b^z : i, y, z ≥ 1, y ≠ z}, and
   L′ is CF if L_C is. Correct.
2. *Ogden set-up.* w = a^N b^N a^N b^{N+N!}, N = p, 2N ≥ p marks (all of B₂ ∪ B₃), standard Ogden conclusion
   (vy′ has a mark, vxy′ at most p marks, all t ≥ 0). Correct.
3. *Locality.* Mixed-letter pieces create extra runs at t = 2. If vxy′ meets B₁ and B₃ it contains all of B₂ and a
   position of B₃: N + 1 > p marks. If it meets B₂ and B₄ it contains B₃ and a position of B₂: N + 1 > p. So the
   blocks holding nonempty pieces form {B₂}, {B₃}, {B₁,B₂}, {B₂,B₃} or {B₃,B₄} (a mark is needed, so not {B₁} or
   {B₄}). Correct.
4. *Cases.* {B₁,B₂}: t = 0 shortens only the first a-block. {B₂}: r = |vy′| consists of marked letters, so
   1 ≤ r ≤ p = N, r | N!, and t = 1 + N!/r gives y = N + N! = z. {B₂,B₃}, {B₃}, {B₃,B₄}: t = 0 shortens only the
   second a-block. Every case leaves L′. Correct.

Meaning (agree with D): the exposed "spanning" certificate for A's even two-spike family is not available to a CFG;
this is not a lower bound for Q (§3 of the round-8 prompt).
