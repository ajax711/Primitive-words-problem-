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

The single-flip line is **parked**, not refuted. Do not make it your main track (see §5).

## 4. Goal of Round 7

The main aim is a **genuinely new, fully proved intermediate theorem** on the way to "Q is not CF". In priority order:

1. **Q is not metalinear** (not a finite union of products of linear languages). Stronger targets: Q is not of finite index, or Q is not metalinear of width 2. This is the main track. It is concrete, and unlike finite index, metalinearity can in principle be refuted inside a single bounded slice. Tools already in place: Lemma S (structure of linear/metalinear exponent sets) and Lemma F (face criterion), both in `context-free/reports/finiteindex.md` §§1–2. The repo's stated next step is a two-parameter Dickson / multi-scale argument; one-scale families provably fail (Barrier B2, §5 there). The first concrete question: **is Q ∩ (ab*)^6 linear?** Either answer is a result. The natural candidate obstruction: a period-2 certificate and a period-3 certificate can only be nested if they share a coordinate (checked by hand in Round 6 notes; recheck it).
2. **L1 as a standalone theorem about CFLs.** The statement is in handover §0. It needs no link to Q to be interesting. Evidence: 6000 random grammars produced no counterexample (`infinite-ambiguity/round6/scripts/search_pinned.py`). Proving the linear-grammar case alone counts.
3. **Ambiguity lower bounds.** Improve Theorem P (Ω(√(log L/log log L))) toward a polynomial bound, or prove the conditional P′ (`PA/poly_S3P.md`) unconditionally.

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

**Agents.** Run **three agents in parallel**, each on its own track and its own report files:

| Agent | Track | First task |
|---|---|---|
| A (main) | §4.1 metalinear / finite index | Decide linearity of Q ∩ (ab*)^6 (exact cover search plus proof), then attempt a two-parameter Dickson criterion |
| B | §4.2 pinned predictor L1 | Prove L1 for linear grammars via the two-head automaton reformulation (`round6/reports/local-detectors.md` §6) |
| C | Audit and red team | Independently check, in order: dead-trunk Theorem 2 and Lemma 1, cf-predictor Theorem A and Proposition C, local-detectors Proposition E and the valuation barrier, Theorem P. Write one audit report per item |

Agent C must not have written the material it audits. If you have only one agent, run track A and spend about 20% of the time on C's first item.

**Duration.** Each agent runs about **6 hours of active work**, organised in **waves of 60–90 minutes**. Every wave ends with a written, committed checkpoint (§8). Stopping rules:
- If two consecutive waves produce no new proved lemma, no verified counterexample and no new barrier, stop that track. Write the handoff and switch to the next track in §4.
- If a track hits a closed path from §5, stop and record the fact; do not push on.
- Stop at once and report if you find what looks like a complete solution. It needs an audit before it is claimed.

**Coordination.** Agents share nothing except the repository. Before each wave, run `git pull` and read new entries at the top of `round7/REGISTRY.md`. Never edit another agent's report; add your own.

**Token discipline.** Read only the files named in this prompt and their direct dependencies. Do not reread the whole repository, do not re-derive settled results, and do not write repeated status summaries.

## 7. What counts as a result, and what does not

**Counts:**
- A theorem with a complete written proof, every step justified, and the quantifiers explicit. Mark it [written proof]. It becomes [audited] only after a different agent checks it and writes an audit report.
- A counterexample or decision verified by **exact** computation (exact arithmetic, exhaustive or certified search) with a script that reproduces it. Mark it [computational].
- A barrier: a proof that a stated method cannot work, ideally with an explicit object that defeats it.
- A precise reduction, *if it reduces difficulty* (the target lemma is strictly more tractable than what it replaces, and you say why).

**Does not count:**
- Conjectures, heuristics or "proof sketches" presented as results. They may be recorded, labelled [conjecture] or [assessment].
- Numerical evidence (random sampling, small-n experiments) presented as proof. It is evidence only.
- Reformulations equivalent in difficulty to the original. The Round 6 detector classification is an example, see handover §0.
- Restating or re-proving anything listed in §2.
- Results that depend on an unproved assumption without saying so (polynomial ambiguity, uniform cone radius, a literature claim not checked).
- Anything about a fixed n or a fixed residue class of n presented as evidence about all of Q, unless the claim itself is about that slice.
- A claim of closure without an audit pass following the checklist in `infinite-ambiguity/round6/infiniteambiguityprompt.md`.

**Status labels to use:** [written proof], [audited], [computational], [barrier], [conjecture], [assessment].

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
1. The strongest result obtained, with its status label and file.
2. Any counterexample or barrier found.
3. The exact unresolved lemma for the track, stated precisely.
4. Which assumptions failed.
5. The commit hash and test commands with their observed output.

If nothing new was proved, say so plainly. That is an acceptable outcome; a false claim of progress is not.
