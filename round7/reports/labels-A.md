# The labels-per-interval target on the shared-gap family (Agent A, wave 5)

Date: 2026-12-28 (UTC). Status: Spine Lemma [written proof, awaiting audit]; Proposition L [written proof, awaiting
audit, with the finite case analysis checked by computer for the listed n]; §4 [assessment]. **No result.** The
shared-gap family of `audit-size-A.md` §2 is **killed as a handle** for the target "ω(1) labels per interval". That
holds for the family closed under rotation and with free block values. Every primitive word in it lies in a sound
sublanguage of K_n whose grammar has O(1) labels per interval, independent of n.

*Summary.* Target (D, `audit-size-A.md` §3): if Q is CF, each K_n has a grammar with at most |G| labels per pair of
automaton states, so ω(1) labels per interval along infinitely many n gives "Q not CF". The shared-gap vectors
x = 1_{(n/p)ℤ} + 1_{p^aℤ} force ω(n) − 1 primes to share p gaps, which defeats direct chords. A single comparison of
length β = p^a anchored at a shared gap certifies all those primes at once (the caveat in the brief). Such a certificate
needs one global position s. That position costs no labels: two spines with s as an endpoint (P[i,s] and N[s,j]) can
place every gadget at its offset from s. The Spine Lemma makes this general. Any rotation-closed family whose words are
certified by O(1) *flat* single-anchor patterns has a sound grammar with O(1) labels per interval, whatever the number
of chords in a pattern. The shared-gap family with four free block values and all rotations needs 11 patterns.
Since soundness and coverage of this family can be met with O(1) labels, no lower-bound argument that uses only those
two properties of the family can work, C's local-type count included. A handle must force nested multi-scale
certificates, or several independent anchors each carrying ω(1) partners (§4).

## 1. The model

Fix n. A *position-indexed grammar* for a language L ⊆ (ab*)ⁿ has nonterminals (λ, i, j) with 0 ≤ i ≤ j ≤ n. Every
string derived from (λ, i, j) leads the DFA for (ab*)ⁿ from state i (number of a's read) to state j. Rules may depend
on n, i, j arbitrarily. Its *label width* is max_{i,j} #{λ : (λ, i, j) is a nonterminal}. The product of a CNF grammar
G for Q with the DFA has label width at most |G| (D, `audit-size-A.md` §3). Target: **for every C, infinitely many n
have no position-indexed grammar for K_n of label width ≤ C.** That implies Q is not CF. Upper bounds below use
*gap-aligned* nonterminals (derived strings of the form a b^{x_i} ⋯ a b^{x_{j−1}}, plus O(1) auxiliary nonterminals per
interval for b-runs and gadgets). These are a special case of the model, so they are valid upper bounds.

## 2. Spine Lemma [written proof, awaiting audit]

A *flat pattern* π is a list of chords e = (o¹_e, o²_e, c_e) with offsets 0 ≤ o¹_e < n, 0 < o²_e − o¹_e < n, and sign
sets c_e ⊆ {<, =, >}. The *forward arcs* {o¹_e, o¹_e + 1, …, o²_e} (mod n) must be pairwise disjoint. For s ∈ ℤ_n,
the word x satisfies π at s if sign(x_{s+o¹_e} − x_{s+o²_e}) ∈ c_e for every e (indices mod n).

**Lemma.** For a finite set Π of flat patterns, L(Π) = {x : ∃ s, ∃ π ∈ Π, x satisfies π at s} has a gap-aligned
position-indexed grammar of label width O(|Π|), with constants independent of n and of the lengths of the patterns.

*Proof.* Labels: Free (any gaps), gadget labels G_c (7 sign sets), and per π the labels P_π, N_π and C_{π,c}.
- Gadget G_c[u, v] (u < v): a b^{y} (Free[u+1, v]) a b^{z} with sign(y − z) ∈ c. This is a CFL with O(1) auxiliary
  nonterminals per (u, v), as in `size-A.md` Theorem 1. The forward arcs are disjoint, so the inside of each chord
  contains no other chord, unless that chord wraps (next item).
- Placement. Fix s and π. Each chord gives a linear chord {u, v}, u < v, between positions s + o¹, s + o² (mod n). If
  the forward arc does not contain the word boundary (between n−1 and 0), then u = s+o¹, v = s+o² (mod n). Its linear
  interval lies entirely left of s or entirely at or right of s, so it does not contain s strictly inside. At most one
  forward arc contains the boundary, since the arcs are disjoint. For that chord, u = s + o² − n and v = s + o¹, and
  the linear interval [u, v] contains s (possibly as its endpoint v when o¹ = 0) and every
  other chord of π; outside [u, v] all gaps are free.
- Spines. N_π[s, j] derives gaps s..j−1. Rules: N_π[s, j] → N_π[s, j−1] a Bs (gap j−1 free), or N_π[s, j] → N_π[s, u] G_c[u, j−1]
  when {u, j−1} is a chord of π at s with sign set c. Symmetrically, P_π[i, s] derives gaps i..s−1, growing to the
  left. These rules are indexed by (s, j, u) and (i, s, ·). The label is only π; s is recovered as an endpoint.
- Start rules. With no wrapping chord: S → P_π[0, s] N_π[s, n] for each s. With a wrapping chord {u, v}:
  S → Free[0, u] C_{π,c}[u, v] Free[v+1, n], and C_{π,c}[u, v] → a b^{y} P_π[u+1, s] N_π[s, v] a b^{z} with
  sign(y−z) ∈ c, through O(1) auxiliary nonterminals. There is one such rule for every s for which {u, v} is the wrapping
  chord of π at s with sign set c. The rule set, not the label, records s.
Every derivation fixes one (s, π) and checks every chord of π at s, so the grammar generates exactly L(Π). The label
width is 1 + 7 + |Π|(2 + 7) plus O(1) auxiliary labels. ∎

*Soundness is a property of Π.* If every π ∈ Π is *sound*, meaning every word satisfying π at some s is primitive,
then L(Π) ⊆ K_n. An anchor pattern is sound in this sense. It has an anchor chord (s, s+β) with sign set {σ}, partner
chords (s + kₑ n/q, s + kₑ n/q + β) with sign set ∁{σ} for each prime q it covers, and direct chords (i, i + k n/p)
with sign set {<, >} for the remaining primes. If x were σ^{n/q}-invariant, the anchor and its q-partner would have
the same sign.

## 3. Proposition L: the shared-gap family needs O(1) labels [written proof, awaiting audit; case check by computer]

Let p | n be prime, p^a its exact power, d = n/p. Put type(0) = 1, type(i) = 2 for i ∈ dℤ∖{0}, type(i) = 3 for
i ∈ p^aℤ∖dℤ, and type(i) = 4 otherwise. F(n, p) is the set of vectors x with x_{s+i} = u_{type(i)} for some s ∈ ℤ_n and
u ∈ ℕ⁴. D's vector is u = (2, 1, 1, 0), s = 0.

**Primitivity.** For q ≠ p, the shift n/q sends type 1 → 3, type 2 → 4, type 3 → 3 or 1, and type 4 → 4 or 2. It preserves
p^aℤ because p^a | n/q. So x ∈ V_q iff u₁ = u₃ and u₂ = u₄. The shift d sends 1 → 2, 2 → 1 or 2, 3 → 4, 4 → 3
or 4. So x ∈ V_p iff u₁ = u₂ and u₃ = u₄. Hence x is primitive iff (u₁ ≠ u₃ or u₂ ≠ u₄) and (u₁ ≠ u₂ or u₃ ≠ u₄).
This is cross-checked by brute force for n = 1155 and 15015.

**Patterns** (offsets from s; β = m·p^a with the least m ≥ 1 making the type conditions below hold):
- A+p34 (u₁ ≠ u₃, u₃ ≠ u₄): anchor (0, β) with σ = sign(u₁ − u₃). Partners (n/q, n/q + β) for all q ≠ p; both
  endpoints have type 3, so the sign is 0 ≠ σ. p-chord (i₀, i₀ + d) with type(i₀) = 3, type(i₀ + d) = 4, placed after
  the last partner arc.
- B+p34 (u₁ = u₃ and u₃ ≠ u₄): anchor (d, d + β), σ = sign(u₂ − u₄). Partners
  (d + n/q, d + n/q + β), all of type 4. Same p-chord.
- B+p12 (u₃ = u₄, so u₁ ≠ u₂ and, if not a spike, u₂ ≠ u₄): anchor B, and p-chord (n − d, n) between a type-2 point and
  the type-1 point.
- spike (u₂ = u₃ = u₄ ≠ u₁; this vector is outside W_n): anchor (0, 1) and partners (n/q, n/q + 1) for every prime q,
  including p.

With the three values of σ (two for the spike) this is at most 11 patterns. Each is sound by the remark in §2.
`check_labels_A.py` verifies, for (n, p) = (15015, 3), (1616615, 5), (45045, 3), (1155, 3) and for each of the 70
weak orders of (u₁, …, u₄) that give primitive vectors, three things: the chosen pattern's sign constraints hold, its
chords are flat (forward arcs pairwise disjoint), and the type conditions hold. Usage: A+p34 52, B+p34 8, B+p12 8,
spike 2.

**Proposition L.** For each listed (n, p), F(n, p) ∩ K_n ⊆ L(Π) ⊆ K_n, and L(Π) has a position-indexed grammar of label
width bounded by an absolute constant. ∎ (By the Spine Lemma and the case check.)

For general (n, p) the same patterns work as soon as β exists and the arcs are flat. Both are finite conditions on
(n, p), but I have checked them only for the listed n, so I make no general claim.

*Variant (assessment, not checked).* Let the two terms rotate independently: x = 1_{s₁ + dℤ} + 1_{s₂ + p^aℤ}. The
anchor at s₁ with β ∈ p^aℤ still works, since the second term cancels in comparisons of length β. The p-chord then
depends on s₂ mod p^a. It can be a free-floating direct chord, placed by the spine anywhere in a free stretch, at the
cost of one flag bit in the spine labels. So this two-parameter family also seems to need only O(1) labels.

## 4. What a handle must do [assessment]

The covering mechanism above uses: one anchor whose position is recovered as a spine endpoint, partners at
hardwired offsets, and O(1) free-floating direct chords. A lower-bound handle for the labels target must therefore
contain words for which every sound certificate has one of these properties:
1. at least two independent anchors, each carrying ω(1) partners at offsets the other anchor does not determine. A
   spine endpoint recovers one position. An interval [s₁, s₂] recovers two, but only for gadgets placed between them.
2. or a nested multi-scale structure, as in `odd-hierarchy.md`, where chords at one scale contain chords at a finer
   scale whose positions depend on a global phase.
The natural next family superposes two shared-gap structures with independent rotations: groups of primes forced onto
p₁ gaps near s₁ and onto p₂ gaps near s₂, each group of size ω(1). It is not yet clear whether a term of one structure
spoils the other's anchor comparisons for every hardwired choice of β. If one of O(1) hardwired choices always avoids
it, the family dies the same way. I did not get further with this.

C's local-type method was not run on F(n, p). Proposition L shows it cannot give a lower bound from this family: an
O(1)-label sound grammar covers it.

## 5. Next lemma

Find a rotation-closed family 𝓕 of primitive vectors, with ω(n) → ∞, such that every sound flat-pattern set covering
𝓕 needs ω(1) patterns, and every sound certificate of a vector of 𝓕 needs two anchors with ω(1) partners each. Then
decide whether label width O(1) is impossible for 𝓕. Before that: check whether two superposed shared-gap structures
(§4) admit O(1) hardwired anchor options that always avoid each other.

Test: `python3 round7/scripts/check_labels_A.py` (about 1 s).
