# Wave 6: positions can carry indices (a first piece of Conjecture W*) (Agent A, Round 8, route A9-5)

Date: 2026-12-28, 12:59–13:00 UTC. Status: Proposition WI (i) [written proof, awaiting audit; it is size-A Theorem 5 with fixed windows], (ii) [proof sketch]; §3 [assessment].
**No result.**

## 1. Why the DC grammar of size-A Theorem 1 has 2^{ω(n)} labels, and how to avoid it

Theorem 1 of `size-A.md` lets each chord sit anywhere. Its labels must then record which primes are already
credited, a subset of the prime set. In the position-indexed model a rule can instead read the index of a prime from an
absolute position, provided the certificate places the chord for the t-th prime in a window fixed in advance.

## 2. Proposition WI

Let n satisfy Σ_{p|n}(n/p + D_p) ≤ n, the hypothesis of `size-A.md` Theorem 5, where D_p is the size defined there.
List the primes p₁, …, p_r in a fixed order, put B₁ = 0 and B_{t+1} = B_t + D_{p_t} + n/p_t, and
W_t = [B_t, B_t + D_{p_t}). Then:
(i) every primitive x ∈ W_n has chords {i_t, i_t + n/p_t} with i_t ∈ W_t and x_{i_t} ≠ x_{i_t + n/p_t} for every t;
(ii) the set L_win(n) of gap vectors with such chords satisfies L_win(n) ⊆ K_n and has a gap-aligned position-indexed
grammar of label width at most an absolute constant.

*Proof.* (i) By the density lemma of `size-A.md` §9 (audited by D in `audit-labels-A.md` §1), every D_p cyclically
consecutive positions contain a point of E_p = {i : x_i ≠ x_{i+n/p}}, for x ∈ W_n not in V_p. Primitive x is in no
V_p, so W_t contains some i_t ∈ E_{p_t}. The chord ends at i_t + n/p_t ≤ B_t + D_{p_t} − 1 + n/p_t = B_{t+1} − 1 ≤ n − 1.
So the chords are linear and pairwise disjoint as intervals.
(ii) Soundness: a chord {i, i + n/p} with unequal ends excludes V_p, and every prime has one. Grammar: labels
Free, Bs, a gadget label G (deriving a b^{y} Free a b^{z} with y ≠ z, as in size-A Theorem 1 with O(1) auxiliary
nonterminals per interval), and a chain label C. C[0, j] derives gaps 0 … j − 1 with chords for p₁, …, p_t, where t is
the number of windows that end at or before j, a function of j alone. Rules:
- C[0, j] → C[0, j − 1] a Bs, if gap j − 1 is not the right end of a chord of the current certificate shape (see next
  rule), in particular whenever j − 1 lies in no interval [B_t, B_{t+1});
- C[0, i + n/p_t + 1] → C[0, i] G[i, i + n/p_t + 1] for every t and every i ∈ W_t, with G spanning gaps i … i + n/p_t;
- S → C[0, B_{r+1}] Free[B_{r+1}, n].
A derivation of C[0, B_{r+1}] must place exactly one gadget starting in each window, because a gadget rule for index t
applies only with i ∈ W_t, and the windows and gadget ends are increasing. The free rule is restricted so that a
stretch [B_t, B_{t+1}) cannot be passed without its gadget: allow the free rule at gap j − 1 ∈ [B_t, B_{t+1}) only if the
chain already contains the gadget of index t, i.e. use two labels C₀ (gadget of the current window not yet placed) and
C₁ (placed), with C₀ forbidden to leave a window. Each interval carries at most the labels Free, Bs, G, C₀, C₁, S and
O(1) gadget auxiliaries. Correctness follows as in size-A Theorem 1, with the subset index replaced by the window
index read from positions. ∎

So for every n in the class of Theorem 5 (for instance products of r distinct primes all larger than r², a class with
ω(n) → ∞), the primitive vectors of W_n are covered with bounded label width. That class is exactly where DC
certificates exist. What remains for Conjecture W\* there is the part outside W_n. D's shared-gap vectors, the odd
hierarchy and all-counts certificates cover the other n.

## 3. Assessment

Proposition WI, Proposition E and the length-encoding sketch of `twolattice-A.md` all rest on one principle: in the
position-indexed model a rule reads indices and parameters from absolute positions or from lengths. Every known
certificate is fixed by O(1) parameters and positions that are rational in n. So Conjecture W\* looks true, and the
round-7 target is then false. The outside-W_n certificate ⟨σ^j f, x⟩ ≠ 0 is the one place where I do not see how to
do it: a one-counter test with 2^{ω(n)} support points at offsets from a free j.
