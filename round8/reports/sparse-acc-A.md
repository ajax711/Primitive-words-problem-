# Wave 5: two small lemmas on fractional structure (Agent A, Round 8, routes A9-1 and A9-4)

Date: 2026-12-28, 12:58–13:02 UTC. Status: Lemma SA and Proposition N [written proof, awaiting audit]; §3
[assessment]. **No result.**

## 1. Lemma SA (2-sparse accumulation; Theorem R of l6.md with linear slack)

Let G′ be a CFG over Σ × {0, 1} in which every word has exactly k marks. For a word of length n with marks at
p₁ < … < p_k write g(w) = (g₀, …, g_k) for its gap vector (g₀ = p₁, g_t = p_{t+1} − p_t − 1, g_k = n − 1 − p_k) and
ĝ(w) = g(w)/n.

**Lemma SA.** If L(G′) is infinite, then some accumulation point of {ĝ(w) : w ∈ L(G′)} has at most two positive
coordinates.

*Proof.* Map unmarked letters to c and marked letters to μ. The image M is a CFL inside the bounded language
c*μc*⋯μc*, and the map w ↦ g(w) factors through it, so the image of L(G′) under g is the exponent set E of M.
By Ginsburg–Spanier, E is a finite union of stratified linear sets c₀ + ℕP₁ + ⋯ + ℕP_r, where every period P_i ∈ ℕ^{k+1}
has at most two nonzero coordinates. Since L(G′) is infinite and each g-fibre is finite (the word length is
|g| + k and Σ is finite), E is infinite, so some linear set in it has a nonzero period P. The points c₀ + jP lie in E,
and (c₀ + jP)/(|c₀ + jP| + k) → P/|P| as j → ∞. This limit has at most two positive coordinates. ∎

**Corollary (Theorem R with slack).** If every word of L(G′) satisfies |g_t − γ_t n| ≤ εn + C for fixed γ, and
at least three indices have γ_t > ε, then L(G′) is finite. (Every accumulation point has those three coordinates
≥ γ_t − ε > 0.) The proof of Theorem R in `l6.md` is the case ε = 0.

*Use.* Lemma SA allows parse boundaries to drift by εn. It does not by itself apply to a grammar for Q: a marked grammar
obtained from G by marking nodes also marks nodes in all the other parses and words, and those markings supply the
2-sparse accumulation points. A forcing statement (A9-2) would have to make *every* marked word fractional. I see no way to do that, and the
round-7 result that two-half slices are CF shows that forcing fails on every slice of bounded shape.

## 2. Proposition N: "locate the antipode and compare" is not context-free

**Proposition N.** L_≠ = {a^i b^y a^j b^z a^k : i, y, j, z, k ≥ 1, j = i + k, y ≠ z} is not context-free.

*Proof.* L_≠ ⊆ a⁺b⁺a⁺b⁺a⁺, and on that set the exponent vector e = (i, y, j, z, k) is determined by the word. If L_≠ were
CF, its exponent set E would be a finite union of stratified linear sets S_ℓ = c_ℓ + Σ ℕP_{ℓ,t}: periods have support
of size ≤ 2, and no two periods of one set have crossing supports {α, γ}, {β, δ} with α < β < γ < δ. Index the
coordinates 1, …, 5. Let m be the lcm of all nonzero period coordinates, and M larger than every coordinate of every c_ℓ.
Take e* = (i, z + D, i + k, z, k) with i, k, z > M and D = m. Then e* ∈ E, so e* ∈ S_ℓ for some ℓ, and e* = c_ℓ + Σ n_t P_t.
1. Since i > M ≥ (c_ℓ)₁, some used period P touches coordinate 1. P ≥ 0 and every point of S_ℓ has j = i + k, so
   P₃ = P₁ + P₅. With support ≤ 2, P has support {1, 3}. Likewise k > M gives a period with support {3, 5}.
2. Since z > M, some used period P′ touches coordinate 4. If P′ also touches 1 or 5, then P′₃ = P′₁ + P′₅ > 0 and
   the support has three elements. If it touches 3, then P′₃ > 0 = P′₁ + P′₅, impossible. If it touches 2, its support
   {2, 4} crosses the support {1, 3} of the period found in step 1 (1 < 2 < 3 < 4), which stratification forbids. So
   P′ = d·e₄ with d ≥ 1, and d | m.
3. Then e* + (D/d)·P′ ∈ S_ℓ ⊆ E, and it has z-coordinate z + D = y. Contradiction with y ≠ z. ∎

(The step "P₃ = P₁ + P₅" uses that c_ℓ + P and c_ℓ + 2P both lie in E, so P preserves j − i − k = 0.)

*What it shows.* The natural uniform certificate for the even two-spike family (one node spans the two spikes and has
exactly half the a's, and its end gaps differ) is not context-free, even in a bounded shape. A grammar for Q must
avoid it. On two-half slices with regular clean parts it does so by the disjunction "the end gaps differ, or the two
halves have different lengths" (round 7, audited). Proposition N says that this disjunction, or a similar one, is
forced. It is no lower bound for Q.

## 3. Assessment

Both lemmas are about bounded shapes and are proved with the stratification half of Ginsburg–Spanier. On Q they
need a family where the disjunctive escape is impossible. That requires the clean parts to be non-regular (variable
c), and then the words leave every bounded shape. I have no route from here to a contradiction. A9-2 and A9-4 are
therefore stopped as routes; Lemma SA and Proposition N are recorded as tools.

Check: Proposition N is a short exact proof; a brute-force sanity check is not meaningful for a non-CF statement. Lemma SA
follows Theorem R line by line.
