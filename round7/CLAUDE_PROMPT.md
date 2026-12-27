# Round 7 prompt: primitive words (start here)

You are picking up a long-running research project in the repository `ajax711/Primitive-words-problem-`, branch `claude/magical-allen-ch9hzl`. Work in the existing checkout. This file tells you what the project is, where it stands, what to work on, how to organise the work, and what does and does not count as a result. Read all of it before you start.

---

## 1. The problem

Over Σ = {a, b}, a nonempty word is **primitive** if it is not of the form u^k with k ≥ 2. Let **Q** be the set of primitive words. The open question, posed by Dömösi, Horváth and Ito in 1991, is: **is Q context-free?** Almost everyone expects the answer to be no. The long-term goal of the project is a proof that Q is not context-free. A sound and complete CFG for Q would also settle it, but every structural result so far points away from that.

"Infinitely ambiguous grammar for Q" in older files means any CFG for Q with no bound on ambiguity. Since every finite ambiguity bound is already excluded, that case is equivalent to the full question.

## 2. What is already settled (do not redo)

| Result | Status | Where |
|---|---|---|
| No unambiguous CFG generates Q | literature (Petersen) | `RESULTS_INDEX.md` |
| No k-ambiguous CFG generates Q, for any fixed k | proved, audited, Lean-formalised (not peer reviewed) | `finitely-ambiguous/`, `finite_ambiguity_LICS_paper/` |
| Theorem P: every cycle-free CFG for Q has ambiguity Ω(√(log L / log log L)) | proved, not audited | `RESULTS_INDEX.md` line "Theorem P", `polynomial-ambiguity/` |
| Q is not linear (Horváth); K_m = Q ∩ (b*a)^m b* is not linear | proved | `context-free/reports/finiteindex.md` Thm 1 |
| K_m is metalinear of width 2 for prime m | proved | `finiteindex.md` Thm 2 |
| Q ∩ (ab*)^n is CF for every fixed n | proved, audited | `infinite-ambiguity/round6/reports/all-counts.md` |
| Bounded CF slices of Q have finite index (Barrier B1) | proved, modulo a literature citation | `finiteindex.md` §4 |
| Q is not in FR (fixed-rate metalinear / ultralinear) | audited | `context-free/reports/density.md` |

## 3. Where the last round ended (Round 6, single-flip program)

Read `infinite-ambiguity/round6/CLAUDE_HANDOVER.md` **§0 only**; it is self-contained. Summary:

- **Proved (written, unaudited).** Let α be w^K with one letter flipped, |w| = n. If L(G) ⊆ Q generates α, then every ancestor of the flipped leaf has a "dead" key: its nonterminal derives no clean periodic segment of the same phase class with length ≥ 2n. So some nonterminal is a *two-margin long detector* at the flip.
- **Missing step (detector escape).** For every finite set of CFLs there are n (divisible by high powers of small primes), w and a flip f such that no language in the set is a detector at f. This step would give "Q not CF".
- **Why the line stalled.** Inside a detector the same dead-trunk structure reappears, so detector escape is the original problem one grammar level down. It splits into two open lemmas: (L1) the pinned long predictor and (L2) the bridge dichotomy for linear detectors. Both are stated exactly in the handover §0.
- **Barriers found** (each with proof):
  - The CF language Y_run = {aᵐ b v b aʳ : m > r} refutes every phase-uniform predictor lemma.
  - The centered language {x a y : |x| = |y|} and, in general, L_{s,e} = {u : s^{e+1} divides |u|, u not an s-th power} satisfy every local dead-trunk condition. Consequently any single-flip proof needs n with unbounded s-adic valuations and a flip chosen after seeing w.
  - The first-return language certifies short siblings.

The single-flip line is **parked**, not refuted. Use it only as a source of parts (see §4).

## 4. Goal of Round 7

Round 7 has **exactly two acceptable outcomes**:

1. **Close the conjecture**: a complete proof that Q is not context-free, or a complete CFG for Q with soundness and coverage proved at every length.
2. **A strictly better bound on the ambiguity of CFGs for Q**: an explicit improvement on Theorem P's Ω(√(log L / log log L)) (see §7 for the exact bar).

Everything else is a means to one of these two ends, not an end in itself.

**This is not a continuation of Round 6.** Do not just pick up the last open lemma. Run an aggressive, broad search for *any* viable route to one of the two outcomes, including routes nobody in this repository has tried. Candidate directions (a starting list, not a limit):

- **New proof techniques for non-context-freeness**: tools from the literature on copy and power languages, such as Ogden variants with full-period insertion, the interchange lemma with periodic constraints, Parikh-image and semilinearity arguments on cleverly chosen regular intersections, and pumping across adaptive witnesses. Search the literature (Consensus, the web) for what has been proved about Q, the language of non-primitive words, Lyndon words, and similar sets, and for the tools used there.
- **Closure-property reductions**: find a regular language R, a rational transduction, a homomorphism or an inverse homomorphism that sends Q to a language already known to be non-CF. Many earlier attempts failed on easy targets; a non-obvious target language is the point.
- **Structural restrictions that might be all of CF on Q's slices**: metalinear or finite-index results (`context-free/reports/finiteindex.md`), since a proof that Q is not of finite index is a step toward ambiguity and structural bounds.
- **Ambiguity amplification**: push Theorem P via better counting of forced distinct parse trees, polynomial facet heights (conditional Theorem P′ in `PA/poly_S3P.md`, which gives Ω(log L / log log L) if made unconditional), or new witness families.
- **Round 6 pieces**: use them only if they plug directly into a route above. The lemmas L1 and L2 (Round 6 handover §0) are allowed targets only if you have a new idea for them.

**Required first step for every agent: a 60-minute scouting wave.** Each agent lists at least five candidate routes. For each route it writes one paragraph: the statement it would prove, why it would imply one of the two outcomes, and the specific known barrier it must avoid (§5). Kill every route that hits a closed path. Rank the survivors and commit the list as `round7/reports/scout-<agent>.md`. Then work the top route.


## 5. Closed or parked paths: do not reopen

Each of these has a written proof or audit showing it cannot work as stated:

- Enumerating fixed marker counts n, or any argument confined to one bounded slice, **for finite index** (Barrier B1). For *metalinearity* a single slice is allowed.
- One-scale Dickson families (near-constant, ray, V_e) to refute linearity or metalinearity of Q_n (Barrier B2).
- Pumping or Ogden arguments on near-constant words (finiteindex §0b).
- Phase-uniform predictor lemmas (refuted by Y_run).
- Lemmas about a single trunk node or edge for a fixed residue class of n (refuted by the valuation barrier).
- Union bounds over phases built from fixed-phase short-lift bounds (refuted by a·Dyck, Proposition B).
- Ginsburg's theorem applied separately to the clean slice and the flipped slice.
- Counting parse shapes across inputs without fixing the order of quantifiers; assuming polynomial ambiguity or a uniform number of shapes; treating a finite union of cones as one cone.
- Rectangle covers, the interchange lemma alone, generating functions, density alone (see the barrier list in `RESULTS_INDEX.md`).
- Building a grammar for Q (no supporting evidence).

If you believe one of these closures is wrong, say so in a separate red-team report, with the precise error. Do not silently work around it.

## 6. Logistics

**Agents.** Run **four agents in parallel**:

| Agent | Mandate |
|---|---|
| A | Close the conjecture: closure reductions and new non-CF techniques (literature-driven) |
| B | Close the conjecture: structural route (metalinear, finite index, Parikh/slice arguments), aiming beyond them at full non-CF |
| C | Better ambiguity bounds: improve Theorem P, or make P′ unconditional |
| D | Red team: attack the other agents' claims as they appear, and audit the prerequisites they rely on (Theorem P first, since C builds on it) |

Each agent does its own scouting wave (§4), so the four agents may end up on different routes than their labels suggest. That is fine, as long as each route aims at one of the two outcomes. Agent D must not audit its own work.

**Duration.** Each agent runs about **8 hours of active work**, in **waves of 60–90 minutes**. Every wave ends with a committed checkpoint (§8). Rules:
- **Kill fast.** If a route goes two waves with no progress toward one of the two outcomes (no new lemma that the final proof would actually use), drop it and move to the next route on the scout list. Do not polish a stalled route.
- If a route turns out to need a closed path from §5, drop it immediately and record why.
- If you think you have a complete proof of either outcome, stop and hand it to Agent D for audit before claiming it.

**Coordination.** Agents share nothing except the repository. Before each wave, run `git pull` and read new entries at the top of `round7/REGISTRY.md`. Never edit another agent's report; add your own.

**Token discipline.** Read only the files your route needs. Do not reread the whole repository, do not re-derive settled results, and do not write repeated status summaries.

## 7. What counts as a result (exact)

**Only these two things count as a Round 7 result:**

1. **Closing the conjecture.**
   - Either a complete written proof that Q is not context-free, valid for every CFG (any ambiguity, any size).
   - Or a CFG for Q, with written proofs of soundness (every generated word is primitive) and coverage (every primitive word is generated), at every length.
2. **A strictly better ambiguity bound.** A complete written proof that every CFG for Q (or every cycle-free CFG for Q, matching Theorem P's setting) has ambiguity A_G(L) ≥ f(L) for infinitely many L, where f(L)/√(log L / log log L) → ∞. Examples that qualify:
   - Ω((log L)^c) for any c > 1/2;
   - Ω(log L / log log L), the conditional P′, made unconditional;
   - any polynomial or super-polynomial lower bound.

   A bound for a restricted grammar class does **not** qualify unless the class contains all CFGs for Q.

In addition, either result must pass an independent audit by a different agent, using the checklist in `infinite-ambiguity/round6/infiniteambiguityprompt.md`, before it is reported as done. Until then label it [written proof, awaiting audit].

**Does not count as a result** (it may still be recorded, but report it as no result):
- Partial or intermediate theorems (not metalinear, not of finite index, lemma L1, new structure lemmas) unless they come with the deduction of one of the two outcomes.
- Barriers, counterexamples to methods, and refuted lemmas. They are worth recording, but they are not results.
- Reductions or reformulations, however clean, that leave the main gap open.
- Conjectures, heuristics, proof sketches, and numerical or random-sample evidence.
- Bounds equal to or weaker than Theorem P, or bounds that rely on an unproved assumption (polynomial ambiguity, uniform cone radius, an unchecked literature claim).
- Anything restricted to a fixed n, a fixed residue class of n, or a bounded slice, unless it is part of a complete proof of an outcome.
- Re-proofs of anything in §2.

**Status labels:** [written proof, awaiting audit], [audited], [computational], [barrier], [conjecture], [assessment]. Only [audited] items of type 1 or 2 above count as Round 7 results.


## 8. Where and how to save work

- Work directory: `round7/` at the repository root. Reports go in `round7/reports/<topic>.md`, scripts in `round7/scripts/check_<topic>.py` (standard library preferred, with a runtime note).
- Each report starts with the date, status label, a one-paragraph summary, then: precise claim, proof or the exact failing step, evidence, limitations, next lemma.
- After each wave, append at most 15 lines to `round7/REGISTRY.md` and add a short note at the top of `round7/HANDOFF.md`. Create both files on the first wave.
- Leave older campaigns intact. Edit Round 6 files only to add a pointer.
- Checkpoint commands:

```bash
cd "$(git rev-parse --show-toplevel)"
git pull --no-rebase origin claude/magical-allen-ch9hzl
python3 round7/scripts/check_<topic>.py
git add -- round7/reports/<topic>.md round7/scripts/check_<topic>.py round7/REGISTRY.md round7/HANDOFF.md
git diff --cached --check
git commit -m "<what was proved or found>"
git push origin HEAD:refs/heads/claude/magical-allen-ch9hzl
git rev-parse HEAD
git ls-remote origin refs/heads/claude/magical-allen-ch9hzl
```

- Confirm the two hashes match before reporting. Never force-push. If a push is rejected, merge the remote branch (`git pull --no-rebase`) and push again.
- Commit messages and files must not contain model identifiers. Do not open pull requests unless asked.

## 9. Final report (each agent, at the end)

Give, briefly:
1. Whether either outcome (§7) was reached. If not, say "no result" plainly, then give the strongest intermediate finding with its status label and file.
2. Any counterexample or barrier found.
3. The exact unresolved lemma for the track, stated precisely.
4. Which assumptions failed.
5. The commit hash and test commands with their observed output.

If nothing new was proved, say so plainly. That is an acceptable outcome; a false claim of progress is not.
