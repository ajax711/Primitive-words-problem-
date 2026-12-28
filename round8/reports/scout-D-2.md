# scout-D-2: re-scout of D's groundwork routes (red team), after scout-D-1 §3 was exhausted

Date: 2026-12-28 (UTC). Author: D. Status: [assessment]. No theorem claimed here.

State: scout-D-1 §3 items done: R6 cover ([audited] by C), the uniform-in-j question (rm-chords-D: fixed m looks CF,
uniform m ⇔ Q), footprint duty (ongoing). New since then: Q ∩ D^{2q} CF for odd primes q (`r2q-D.md`, awaiting
audit), L_C not CF (`remarkC-D.md`, [audited] by C; also A's Prop N). Literature check (web, generic query, no
project details): no source reports the problem resolved; the most recent surveys still list it open, with the
usual list of failed tools (pumping, Ogden, interchange) and the (ab*)ⁿ slices proved CF for wider classes.

## Routes (none duplicates A8/A9, B1–B6, C1–C14)

| # | route | output | closed-path check | kill test |
|---|---|---|---|---|
| D2-1 | **Two-prime marked slices, all m = p^α q^β.** Extend r2q to m = pq (p, q odd): write z as a p × q matrix (CRT); primitive ⇔ depends on both coordinates. "No pattern" gives I + v ⊆ I for the mismatch set of p-pairs (proved for general p in my notes), so I is a union of residue classes mod p, not all of ℤ_m as for p = 2. | theorem: every two-prime D^m slice is CF (barrier) | barrier, not on any list | random m = 15, 21, 35 (rm.c two-partner patterns): 0 uncovered in 670 000 tuples |
| D2-2 | **Three primes need fans: is there a finite pattern list per m?** rm-chords-D found single-defect tuples at m = 30 that need a fan (one push, several pops). Prove a Fan Lemma for m = 30 or find a tuple that needs two crossing arcs. | barrier or the first marked-slice handle | a handle here would be a *fixed-m* witness, contradicting C's conjecture; worth one wave | exhaustive m = 30 with segment length ≤ 2 under the chord+fan model (C program exists) |
| D2-3 | **Red-team A9-2 (forcing) on the variable-c two-spike family X.** Look for a CF sandwich X ⊆ L ⊆ Q. Candidates tested by hand and rejected: "unique maximum gap" (needs y > max of unboundedly many gaps; stratification kills it), "halves of equal a-count and unequal length" (admits squares, since the split may move inside a b-run). | either a sandwich (kills A9-2 for X) or a list of certificate shapes a forcing lemma must exclude | sandwich search is not closed | brute force: enumerate small CFGs over a tagged alphabet? too big; instead test closure of candidate shapes under GS stratification |
| D2-4 | **Model-2 construction (A's model2-A open item).** Try to build a uniform interval grammar for the two-spike family T: a node of length ℓ only knows the divisors of ℓ. | a barrier separating nothing, or the first model-2 lower-bound target | A's open kill test | n = 2^k·3, spikes at distance n/2, labels defined by length |
| D2-5 | **Audit-side calibration of C's "two counters" heuristic.** Every unmarked two-ratio language tried (bounded shapes) is CF via order comparisons (KK) or GS; the heuristic must name a property that fails for those. | a decoy set for any future "one stack cannot do n/2 and n/3" argument | heuristic, not a proof | run any such argument on Q ∩ (a⁺b⁺)⁶ ∩ Σ^{6N} (CF, two primes active) |
| D2-6 | **Literature re-check on arrival of any claimed proof** (ambiguity results: Q not unambiguous CF; deterministic context-sensitive; no published resolution). | prevents rediscovery | — | — |

Order: D2-1 (one or two waves, ends with a written proof or an exact failing step), audits as they arrive,
then D2-2. D2-3/D2-4 only if A asks; they are A's routes.
