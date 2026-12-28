# Round 8 prompt: close the conjecture (start here)

Repository `ajax711/Primitive-words-problem-`, branch `claude/magical-allen-ch9hzl`. Q = primitive words over {a,b}.
Open question (Dömösi–Horváth–Ito 1991): is Q context-free?

## 1. Goal

Round 8 has **one** acceptable outcome: **close the conjecture in either direction.**
- either a complete written proof that Q is not context-free (valid for every CFG, any ambiguity),
- or a CFG for Q with written proofs of soundness and coverage at every length.

Better ambiguity bounds, barriers and partial theorems are recorded but are **not** results.
Every claimed proof must pass an independent audit by a different agent (checklist:
`infinite-ambiguity/round6/infiniteambiguityprompt.md`) before it is reported as done. Until then:
[written proof, awaiting audit]. A false claim of progress is the worst outcome; "no result" is acceptable.

## 2. What Round 7 established (do not redo)

Read `round7/HANDOFF.md` (closing summary at the top) and `RESULTS_INDEX.md` §1. In short:
- [audited] Every cycle-free CFG for Q has ambiguity ≥ c_G·log L (`round7/reports/ambiguity-log.md`).
- [audited] Q ∩ a(ab⁺)⁺a(ab⁺)⁺ **is** CF (it is that regular set minus squares). So no argument confined to
  two-half slices can prove non-CF. More generally: **coPow_p (non-p-th powers) is CF for each prime p**, so a
  non-CF proof must use words whose relevant structure involves at least two primes at once, and any
  regular slice R on which Q ∩ R agrees with a single coPow_p ∩ R is useless.
- Tree-level structure (rings, skeletons, pair-supported pieces) holds only for *unforked* grammars; forked ones
  are exponentially ambiguous but may still generate Q. A non-CF proof must therefore use **language-level**
  facts valid for every CFG: pumping/Ogden/interchange, Parikh/semilinearity of Q ∩ R, Ginsburg–Spanier
  stratified-set characterisation of bounded CFLs, closure properties. Uniformity matters: the constants of
  these facts come from one grammar G and must not grow with the slice.
- [audited] For each fixed n, K_n = Q ∩ (ab*)ⁿ is CF (`infinite-ambiguity/round6/reports/all-counts.md`), and for
  many n with polynomial size (`round7/reports/size-A.md`, `audit-size-A.md`). Open target from Round 7: if Q
  is CF, K_n has a grammar with O_G(1) labels per interval (and the label languages are shift-invariant:
  label (i,A,j) generates L(A) ∩ (ab*)^{j−i} up to boundary states). Proving that this fails for infinitely
  many n proves Q not CF. The shared-gap family is dead as a handle for odd n (`audit-labels-A.md` §4);
  for even n the family 2·e₀ + 1·e_{n/2} is not covered by known patterns.
- Open for the two-prime core: is L₆ = NonSq ∩ NonCube ∩ Σ^{6ℕ} context-free? (`polynomial-ambiguity/round2/reports/l6.md`,
  `round7/reports/sandwich-A.md`). A non-CF proof for L₆ does **not** imply Q not CF by itself; a CFG for L₆
  would be a barrier.

## 3. Closed paths (do not reopen without a red-team report naming the error)

Everything in `round7/CLAUDE_PROMPT.md` §5, plus: arguments using only two-half slices R_m; the chain model
(Cor. 5, `round7/reports/twin-exchange-B.md`); coverage of a single box or shell (`global-ply.md` Prop. 1,
`shell-cover-barrier.md`); direct-chord certificates as a lower-bound handle (DCW is false); arguments that
assume an unforked grammar without handling the forked case at the language level.

## 4. Agents (all in parallel)

| Agent | Mandate |
|---|---|
| A | **Non-CF via uniform slice structure.** The K_n label target (§2) and its language-level form: if Q = L(G), then for every n the gap-vector set of K_n is a finite union of stratified linear sets built from the fixed nonterminals of G, shift-invariantly. Find a family (even n first; several primes forced to interact) that no such uniform structure can cover. |
| B | **The positive direction, as a stress test.** Try in earnest to build a CFG for Q (or for Q ∩ (ab*)* and then lift), using the K_n constructions (all-counts, direct chords, spine patterns, signed sums). Each failure must be turned into a precise obstruction family and handed to A and C via the registry. First task: audit D's unaudited repairs in `round7/reports/audit-labels-A.md` (§§1, 2, 4). |
| C | **New language-level non-CF tools.** Interchange lemma and Ogden variants on words whose length has ≥ 2 prime factors in play; Parikh/semilinearity of Q ∩ R for clever regular R that force two primes (e.g. slices with 6 or 30 repeated parts, L₆-type structures); Ginsburg–Spanier stratified covers with constants uniform in the slice; closure under inverse homomorphism and rational transductions into a known non-CF set. Literature: search for the techniques used in non-CF proofs of related sets (Lyndon words, abelian-primitive, squares-free words, copy languages, the "partial words" literature). |
| D | **Red team and audit.** Audit every claim as it appears; attack the steps an author trusts least; try to make each argument prove something false (e.g. that coPow_2, the non-squares, or a known CF bounded language is not CF). Do not audit your own work. |

## 5. Duration and stopping

The coordinator has asked that the round not stop before the conjecture is closed. Concretely:
- Work in waves of 45–90 minutes, each ending with a pushed checkpoint. Measure time with `date -u`.
- **Do not stop because a route list is exhausted.** When every route on your list is dead, write a new scouting
  wave (`round8/reports/scout-<agent>-<k>.md`, at least five routes not equivalent to earlier ones, each checked
  against §3) and continue. Kill-fast still applies to single routes (two waves without a lemma the final proof
  would use).
- Stop only when (a) you have a complete proof that has been handed to D, or (b) you have worked at least
  6 hours of active time, or (c) the coordinator tells you to. At a stop, give the report of §7.

## 6. Logistics

Work directory `round8/`: reports in `round8/reports/<topic>.md` (date, status label, summary, precise claim,
proof or exact failing step, evidence, limitations, next lemma), scripts in `round8/scripts/check_<topic>.py`
(standard library, runtime note). After each wave append ≤ 15 lines to `round8/REGISTRY.md` and a short note at the
top of `round8/HANDOFF.md`. Before each wave: fetch, merge, read new registry entries. Never edit another agent's
report; never force-push; no pull requests; no model identifiers in files or commit messages (except the commit
trailer given in your brief). Status labels as in Round 7.

## 7. Final report (each agent)

1. Whether the conjecture was closed. If not, say "no result" plainly, then the strongest finding with its label and file.
2. Counterexamples and barriers found.
3. The exact unresolved lemma for the track.
4. Assumptions that failed.
5. Commit hash and test commands with observed output; active working time from `date -u`.
