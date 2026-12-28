# Scouting wave A-2 (Round 8, row A), after the first route list was exhausted

Date: 2026-12-28, 12:56–12:58 UTC. Status: [assessment]. **No result.**

State after waves 1–4: A8-1 done (the even family is no handle, D audited it), A8-2, A8-4, A8-5 dead, A8-6 turned
into Conjecture W\* (bounded position-indexed width for every K_n, so the round-7 target is probably false), A8-3
reformulated as the three models of `uniform-A.md` §4. Lesson: any lower bound must use that **a nonterminal of G
cannot compute with positions** (model 3), not only that labels are few (model 1) or that label languages are
n-independent (model 2). C and D reach the same point from the slice side: certificates on unmarked words need
several *independent global ratios* (n/2, n/3, …), i.e. several counters (`marked-slices-C.md`, D's R6/R2q).

## New routes (none equivalent to A8-1..A8-6; each checked against prompt §3 and round-7 §5)

| # | route | lemma it would give | closed-path check | kill test |
|---|---|---|---|---|
| A9-1 | **Theorem R with sublinear slack.** Extend Theorem R (l6.md) from |g_t − γ_t n| ≤ C to o(n). | a marking lemma robust to the O(1)/o(n) drift of parse boundaries | Theorem R is a proved tool, not a closed path | the GS proof: does a period P still have P_t = γ_t·|P|? |
| A9-2 | **Forcing lemma (counting locus).** For a family X, show that every parse by any G with X ⊆ L(G) ⊆ Q has a node whose two boundaries lie at the two spikes of an antipodal pair, and two such nodes for n/2 and n/3 in one parse. With A9-1 this gives a marked CFG with ≥ 3 fractional marks, so a finite language. | the non-CF proof | must not be a two-half-slice argument (closed); X needs ≥ 2 primes and variable clean value c | find a CF sandwich for X: if one exists, forcing fails |
| A9-3 | **Model 2 barrier.** Build a uniform interval grammar (n-independent label languages, arithmetic split points) for Q ∩ (ab*)*. Labels whose language is defined by their own length ("intersection over all n compatible with the length") seem to place partners. | a barrier: then only rule position-independence can matter | new model, not on any list | try the two-spike family T with labels L^{(k)} = ∩_t (locals for n = 2^t·k) |
| A9-4 | **Two-counter lower bound for a sandwich.** C's assessment, made precise: a CFL L with X ⊆ L ⊆ Q, for X the two-spike words with clean value c and spikes at distance n/2, must certify "x_s ≠ x_{s+n/2}" and "not n/q-periodic" on non-clean variants. Look for a bounded *regular image* (transducer, closure-preserving) where this becomes {a^i b^y a^j b^z a^k : j = i + k, y ≠ z}-like. | a reduction to a bounded non-CF language | closure + Parikh is closed only for semilinear images; this uses GS stratification, not Parikh | prove or refute that {a^i b^y a^j b^z a^k : j = i+k, y ≠ z} is non-CF (Bader–Moura or interchange) |
| A9-5 | **Prove Conjecture W\* for odd n.** Use the odd hierarchy (2ω(n) chords, phases per scale) and the length-encoding trick of `twolattice-A.md` §2 (chain nodes whose lengths are fractions of n). | a barrier killing the round-7 target for odd n | barrier, not closed | n = 15015 with D's counterexample vectors |
| A9-6 | **Rotation normal form.** Q is closed under conjugation. If G generates Q, then the grammar for the cyclic shift by a fixed number of a's is uniform. Combine with Lemma Δ: the derivative Δ₁x of a T-word is supported on 4 points; look for a CFG-invariant statement about the support of Δ₁x across parses. | none yet | not closed | — (weakest route; listed to meet the five-route rule) |

## Order and expected kills

A9-1 first (one wave, a clean lemma). A9-4 second: the bounded test language decides whether the "locate + compare"
obstruction is real; if it is CF, A9-2 is dead too. A9-3 and A9-5 are barrier work for the coordinator's picture.
