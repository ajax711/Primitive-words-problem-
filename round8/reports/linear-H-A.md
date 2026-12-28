# Wave 14 (agent A3): route A10-2 on H — linear certificates (cyclic closures of linear CFLs) against H

Date: 2026-12-28, 17:49–17:56 UTC. Status: Prop. PS, Prop. PB [written proof]; §1 [standard facts]; §2–3 checks
[computational]; §4 [assessment, proof sketch only]. **No result.** The A10-2 statement for H ("no finite union of
cyclic closures of linear CFLs, each ⊆ Q, contains H") is neither proved nor refuted. What is proved: pumping alone
cannot prove it, and the exact case that remains is a statement about finite automata reading the mirror-pair sequence
of a random word (§4).

## 1. The class

- A language is linear iff it is accepted by a nondeterministic finite automaton with two heads that start at the two
  ends of the word and move inward independently (standard). A linear derivation pairs left emissions with right
  emissions along one spine. Inside a run of a's the pairing may be skewed (any monotone correspondence).
- Every sound certificate of Rounds 7–8 lies in Cyc(Lin). This includes NonSq: rotate a non-square so that it starts
  at the mismatch, giving σ M τ N with |M| = |N| and σ ≠ τ, which is linear (T → x T y | τ).
- A balanced token fold on axis t (chord j = tokens j and t − j) with a finite automaton reading the chord sequence is
  the special case in which the two heads move token for token. Inside each chord they compare the two runs.
  I call a derivation **faithful** on axis t if:
  - every pump (a repeated nonterminal on the spine) whose two sides lie inside runs has its sides in the runs A and t − A;
  - the pump has |v| = |x| when r_A = r_{t−A};
  - when r_A ≠ r_{t−A}, the pump has |v| = |x|, or it is one-sided inside the longer run.
  This is what the run-comparison grammars (Lemma DF, G_R, WFC, Theorem S) produce.

## 2. Prop. PS: on the special axis, pumping gives a square

H as in `H-positive-A.md` §1, with sites s₁ (x has 01, x′ has 10) and s₂ (x has 10, x′ has 01), runs L or L + D,
and D divisible by (cN)!. Here N is the pumping constant of the grammar and c bounds the emission per spine step.
Let t* = s₁ + s₂ + 1.

**Prop. PS.** If a linear K ⊆ Q has a faithful derivation, on axis t*, of a rotation of an H word with L ≥ cN, then
pumping produces a square in K. This is a contradiction, so on axis t* no faithful derivation exists.
*Proof.*
- Chord (s₁, t* − s₁) = (s₁, s₂ + 1) joins x[s₁] = 0 and x[s₂ + 1] = 0, so it is matched with runs L, L. Its matched
  part has length L ≥ cN, so it contains a symmetric pump of some length p. Pump it D/p times: runs s₁ and s₂ + 1 both
  grow by D.
- Chord (m + s₁ + 1, t* − m − s₁ − 1) = (m + s₁ + 1, m + s₂) joins x′[s₁ + 1] = 0 and x′[s₂] = 0, also matched. Pump it
  likewise: runs m + s₁ + 1 and m + s₂ grow by D.
- These two pumps lie in disjoint spine segments, so they combine.
- Result: in x the sites become 11 and 11; in x′ they become 11 and 11. All other runs are unchanged, so the run vector
  is (y, y), a square. It lies in K by pumping, contradicting K ⊆ Q. ∎

## 3. Prop. PB: on every other axis, pumping cannot reach a power

For an axis t let cmp^t_A = sign(v_A − v_{t−A}).

**Prop. PB.** Consider a faithful derivation on axis t of an H word, and any combination of in-run pumps with exponents
≥ 1. If cmp^t has no proper period, every word obtained is primitive.
*Proof.*
- In-run pumps do not change the number of tokens. Let r′ be the new run vector and g′_A = r′_A − r′_{t−A}.
- Symmetric pumps leave g′ unchanged. One-sided pumps on the longer run only increase |g′| in the direction of its
  sign. So sign(g′_A) = cmp^t_A for every A.
- If the new word were a power, r′ would have a proper period d. Then g′ has period d (since t − (A + d) = (t − A) − d),
  and so cmp^t has period d. Contradiction. ∎

**Which axes have periodic cmp^t?** For a near-square, cmp^t_{i+m} − cmp^t_i ≠ 0 at i = s₁ unless t − s₁ is a defect
position (mod m). So m-periodicity forces t ≡ t* (mod m). Random content excludes the other periods.
Check (`check_linear-H-axes_A.py`): in 9 H words (2m = 120, 400, 800) the only axis with a periodic cmp^t is
exactly t* (period m), every time.

**Consequence.** Pumping, with in-run pumps on faithful derivations, kills exactly the axis t*. On every one of the
other 2m − 1 axes, all pumped words are primitive. So a pumping proof of A10-2 must exploit unfaithful derivations,
skewed pumps, or token-spanning pumps. Against a genuine fold reading chord types with finite side data, it cannot
succeed. That case needs a counting argument, as in C's Theorem V (audited), but for **arbitrary** finite side data and
not only bounded window counts.

## 4. The remaining case, stated exactly [assessment]

**Regular-chord lemma (open).** Let A be a DFA over a finite chord alphabet: pairs of run classes, i.e. sign
comparison plus residues mod ℓ. Suppose every chord sequence that A accepts is the fold of a primitive cyclic word.
Then A rejects the chord sequence of some H word on every axis t ≠ t*.

Proof sketch, and its gap:
- s, the chord sequence of a random H word, is long and random. So the states A visits infinitely often form a closed
  class R under all labels (the recurrent class of a random walk).
- The chord sequence of an odd power u^k is B^{(k−1)/2} B_half, where B is the chord block of one period. Its windows
  at the two fixed points can be chosen equal to those of s, because k is odd and the two windows fall into different
  parts of B.
- So one wants to steer A through B^{(k−1)/2} B_half from the start state to the end state of s. The gap: B is read
  (k + 1)/2 times from different states, so one block has to steer several states at once. A permutation automaton
  (for example one tracking c_P mod M) has no synchronising word.
- For such automata the argument would have to use soundness. A permutation automaton that accepts s and is sound must
  reject every power, and one has to show that this cannot happen with s random. I have no proof of that.
- **Battery check of the sketch:** Lemma D (exactly one mismatched chord) and WFC have an absorbing "too many" state,
  which s enters, so the sketch correctly says nothing about them. The sketch never claims that a sound CF set is not
  CF; it only argues about a DFA that is assumed to accept s.

Skewed linear derivations (heads not moving token for token) are not covered even by the sketch. In a skewed stretch
the pumps are not faithful. Prop. PS's idea, freedom to change single runs, then suggests pumping toward a square, but
the partner runs of the pumps have to be controlled. I did not do this.

## 5. Next lemma

Prove the regular-chord lemma for permutation automata, i.e. automata computing counts mod M along the chord sequence.
Equivalently: a sound certificate cannot be "fold + counter mod M". Lemma W suggests why: a power's window counts are
divisible by k, and k can be any prime not dividing M, so counts mod M carry no information about k. Turning this into
a proof needs a power word whose chord sequence the automaton maps to the same state as s.
