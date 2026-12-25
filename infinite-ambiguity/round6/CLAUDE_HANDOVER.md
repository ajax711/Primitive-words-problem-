# Primitive words research handover for Claude

Repository [ajax711/Primitive-words-problem-](https://github.com/ajax711/Primitive-words-problem-/tree/claude/magical-allen-ch9hzl) · branch `claude/magical-allen-ch9hzl` · work directory `infinite-ambiguity/round6/` · last research commit `140f879` (see §0). This handover supersedes the older “latest” sections of the running logs. All report links below are relative to Round 6.

## 0. Update, 25 Dec 2026: the single-flip program and its exact missing step

The latest commits run from `6acea75` to `140f879`. Read this section first. It replaces the "last active line" advice in §3 and §6.

**What is proved** (written proofs, not independently audited). Notation: α is w^K with one letter flipped at position f, where |w| = n, K is large and the flip is b→a.
1. [Dead trunk](reports/dead-trunk.md), Theorem 2. In every parse of α by a CNF grammar G with L(G) ⊆ Q, every ancestor (A, h, j) of the flipped leaf is dead: A derives no clean segment of w^∞ from a phase ≡ h to a phase ≡ j (mod n) of any length ℓ ≥ 2n, because otherwise a splice yields a power w^M ∈ L(G).
2. The root's window extends about Kn/2 on each side of a central flip, so some ancestor's window extends ≥ 2n on both sides of f. That ancestor's language is a **two-margin long detector at f**: it contains α[h, j) and no clean segment of class (h, j) with length ≥ 2n ([local detectors](reports/local-detectors.md) §4).
3. Consequently Q is not CF follows from **(MISSING)** below: take 𝒯 = {L(A) : A ∈ V}.
4. Negative results: they fix the form (MISSING) must take, and rule out several tempting shortcuts.
   - [Predictor](reports/predictor.md): regular predictors are confined to bounded residues.
   - [CF predictor](reports/cf-predictor.md):
     - Theorem A: short lifts never predict deep, for any language.
     - Y_run = {aᵐ b v b aʳ : m > r} refutes every phase-uniform predictor lemma.
     - a·Dyck shows CF tails are polynomial.
   - [Local detectors](reports/local-detectors.md):
     - The centered language {xay : |x|=|y|} (n odd), and in general L_{s,v_s(n)} = {u : s^{v_s(n)+1} divides |u|, u not an s-th power}, satisfy every local dead-trunk condition while containing all single-flip words. So any proof needs n with unbounded s-adic valuations, and a flip chosen after seeing w.
     - The first-return language certifies short siblings, so Case B cannot be done edge by edge.
     - A search of 6000 random grammars found no counterexample to the pinned lemma.

**(MISSING): the exact statement still to prove.**

> *Detector escape.* Let 𝒯 be a finite set of context-free languages. There are infinitely many n, which may be required to satisfy v_s(n) → ∞ for every small prime s, such that for some primitive w ∈ {a,b}ⁿ and some position f with w[f] = b the following holds. No T ∈ 𝒯 contains a window α[h, j) of α = w^K (K large, with the letter at f flipped to a) with f − h ≥ 2n and j − f ≥ 2n, unless T also contains a clean segment of w^∞ of length ≥ 2n from a phase ≡ h to a phase ≡ j (mod n).

**Conjectured mechanism** (the detector classification, local-detectors §5). A single CFL T can be such a detector at f only by testing the flipped letter at a fixed rational fraction p/q of the window. Each such test requires w[f + kn/q] = b for k = 1, …, q−1. Apart from that, T can only use extreme-feature tests (Y_run type), which catch a vanishing fraction of flips. If this holds, choosing f with w[f + n/s] = a for every small prime s escapes all of 𝒯. That implication is proved in §5.

**Why it is hard** (local-detectors §7). Inside T, the path from the flip up to T's root is again a dead trunk, so (MISSING) is the same problem one grammar level down. It splits into two concrete open lemmas; proving both proves (MISSING):
- **(L1) Pinned long predictor** ([cf-predictor](reports/cf-predictor.md) §6). For every CFL Y and fixed phase i, conditioned on w[i−1] = b, the following probability tends to 0: some j has Y ∋ w^∞[i, j) with length ≥ 2n and j−i deep (mod n), and every lift ending at phase j that Y contains starts after a b. This handles trunk edges whose clean sibling is long.
- **(L2) Bridge dichotomy** (local-detectors §6). This handles trunks whose siblings are all short. For a two-head automaton on the periodic stream pair (h, j), either the bridge phases (configurations that read the flipped letter, are reachable, and still accept) are spread over ≫ log n phases, making deadness cost probability ≤ n^{−2−ε}; or they sit at boundedly many fixed fractions of the window. The intermediate regime, with about log n bridges, is the obstacle.

**Do not retry.**
- Phase-uniform predictor lemmas: they are false.
- Lemmas about a single trunk node or edge for a fixed residue class of n: the valuation barrier refutes them.
- Union bounds over phases built from fixed-phase short-lift bounds: Proposition B refutes them.
- Ginsburg's theorem on the bounded slices alone: it does not link the clean slice to the flipped slice.

## 1. What we are trying to prove

Over Σ={a,b}, a nonempty word w is primitive if it cannot be written u^k with u nonempty and k≥2. Write Q for the set of primitive words. Our preferred goal is a proof that **Q is not context-free**. A complete grammar or PDA for Q, proved sound and complete at every length, would also solve the problem. The question remains open in this repository.

The target is an arbitrary context-free grammar with no bound on ambiguity. The earlier phrase “unrestricted grammar” meant an unrestricted choice of CFG, not a Type-0 grammar. A negative proof can assume a fixed binary CNF grammar G with L(G)=Q and derive an accepted power or a missed primitive word. Many intermediate lemmas assume only L(G)⊆Q. Coverage must then be invoked separately.

* **Unambiguous is settled.** The repository credits Petersen (1994/96). See [results index](../../RESULTS_INDEX.md) and [briefing](../../context-free/BRIEFING.md).
* **Every fixed ambiguity bound is settled in the repository.** See [proof](../../finitely-ambiguous/PROOF.md), [structural audit](../../finitely-ambiguous/AUDIT_structure.md), [geometric audit](../../finitely-ambiguous/AUDIT_geometry.md), [Lean project](../../finitely-ambiguous/lean/) and [manuscript](../../finite_ambiguity_LICS_paper/). For a cycle-free k-ambiguous candidate, m=2k+1 gives a regular witness slice forcing at least ⌈m/2⌉ trees on some word. The repository records audits and a Lean formalization. I did not rebuild Lean during the latest research run. Do not call it peer-reviewed.
* **Unbounded ambiguity remains.** Any cycle-free CFG for Q would have arbitrarily large numbers of parse trees across words. This does not imply one word has infinitely many trees. Even the polynomial ambiguity question is listed as open in the [separate campaign](../../polynomial-ambiguity/round2/RESEARCH_NOTE.md). Do not assume polynomial ambiguity or a uniform bound on the number of shapes when attacking the full problem.

## 2. Established barriers worth knowing first

1. [All fixed marker counts](reports/all-counts.md) and [audit](reports/all-counts-audit.md) prove that for **every** fixed positive n, Q ∩ (ab*)ⁿ is CF, including even n and zero-length gaps. The construction certifies failure of every prime period by nested signed tests. Grammars depend on n. No enumeration of n can establish the desired negative result. The infinite union requires uniform control.
2. [Products](reports/products.md) and [audit](reports/products-audit.md) solve the earlier balanced product question R6 for arbitrary factors, with a separate [effective construction](reports/effective-products.md). A product decomposition alone supplies no CF recognizers for the factors.
3. [Two sectors](reports/two-sector-example.md), [digit cover](reports/digit-cover.md) and [balanced digit cover](reports/balanced-digit-cover.md) show how sound fixed CFLs with special flags can encode exponentially many different comparison normals, even near equal gaps or at unit discrepancies. The flags restrict possible powers. Never assume a polynomial number of normals, uniform small lattice indices, or that deleting flag assumptions is harmless.
4. [Two anchors](reports/two-anchors.md), [alternating cut](reports/alternating-cut.md) and [prime packets](reports/prime-packets.md) explain why dominant gaps, simple alternating tests and bounded summaries of repeated frames have been difficult to turn into a general contradiction.

## 3. Start here if time is short

**Superseded by §0** for the single-flip line, which is the most recent. The material below is still valid background.

The **last active line** uses terminal words and a finite semigroup. Read [context-zero](reports/context-zero.md) §§1–3 and then [buffered cuts](reports/buffered-cuts.md). These are short and independent of all the gap arithmetic. They are written proofs awaiting independent review. This is the preferred starting point.

The **strongest gap-based line** ends with [cycle window](reports/cycle-window.md) and [doubled density](reports/doubled-density.md). Read their statements and limitations before unpacking the dependencies in §5 below. These are also written proofs awaiting independent review.

For navigation use [negative handoff](NEGATIVE_HANDOFF.md), [restart results](RESTART_RESULTS.md), [registry](REGISTRY.md) and [original assignment](infiniteambiguityprompt.md). The first two are reverse-chronological logs with old recommendations still present. The root index predates much of Round 6. Do not spend the first session rereading the entire repository or rederiving completed slices.

## 4. Terminal-word route in detail

Trim G. Let R(x,y) be the relation on variables with A R(x,y) B iff A ⇒* x B y. A schedule is a list of nonnegative left/right lengths with positive sum at each step. Label each pair by terminal words of those lengths. Compose the relations in outside-to-inside order. A zero product means no possible sequence of variables at those checkpoints. The unsplit relation can be larger than the split product.

**Context-zero claim.** For some H depending only on G, every schedule of H pairs admits a zero labeling, regardless of the lengths. Suppose the semigroup generated by all labelings of one schedule contains no zero. A minimal ideal supplies a nonempty idempotent e with a diagonal state A, and eSe is a group. Use an e-loop twice inside an accepted word w. If the total lengths per schedule are a,b and |w|=m, read am and bm letters in the respective directions on periodic copies of w at the cut between the loops. Their product starts and ends with e. A positive power returns to e. Inserting that many complete turns yields w^(1+k(a+b)), a contradiction. A finite Ramsey argument on sets of attainable products on intervals turns the repetition lemma into the arbitrary-schedule statement.

**Buffered extension.** A state stores (A,u,v), two bounded pending strings, reading the right side backwards. Transitions satisfy ux=lu′ and vy=rv′ where A ⇒* l B reverse(r). Four idempotent copies allow shifting the nominal cuts ahead by the pending lengths. The same complete-turn argument applies. Read the proof for empty sides and the distinction between nominal and actual cuts.

**Tree consequence.** For any fixed positional tolerance B, any fixed ordered full binary reference tree T on n leaves covers an exponentially small fraction of random words. Coverage allows a parse to represent all but γn of its node intervals within endpoint error B, and allows γn Hamming changes, for some γ(G,B)>0. It also holds for a random half repeated twice with a fixed letter flip at the first site. Those words are all primitive because the mismatch set with the half-turn consists of exactly one antipodal pair and the half-turn fails. The proof finds many disjoint bounded tree parts with a forbidden labeling and keeps disjoint phases after identifying opposite positions. A checkpoint spacing of 4B+1 is used.

**Exact gap.** This forces exponentially many widely separated trees across inputs. A CFG may have exponentially many trees and can choose them after seeing the input. Counting across inputs gives no contradiction, even if the ambiguity on one input is enormous. A zero labeling for each schedule is not a single labeling defeating every schedule. Do not interchange those quantifiers.

## 5. Gap route and dependencies

Encode a word beginning at a marker as ∏ᵢ ab^{xᵢ}. For m markers it is a power iff the circular gap list is invariant under a shift m/p for some prime divisor p of m. The protected decomposition of a parse retains marker leaves and contracts unary marker-bearing chains. A shape gives x=c+Pu with independently reassignable nonnegative integer multipliers u. Columns have bounded positive entries on one or two gaps and paired columns are noncrossing. Fixed bases, orientations and column locations matter.

* [Parse inequality](reports/parse-inequality.md) and [joint rank](reports/joint-rank.md) are the entry points. On generic 2n-marker near-squares an active span contains the identical-halves space W and has rank 2n−1 with a single antisymmetric normal. Two distinct deficient components containing antipodes would cross. A finite-difference argument across the **union** of parses forces one input to need n independent normals. No parse inherits another's available columns.
* For the two-scale version use x=D(N²1+N(q,q)+z), with fixed marker count, generic integral q, D divisible as required by the finitely many candidate lattices, bounded z with unequal halves and N sufficiently large. See [linear middle](reports/linear-middle.md) §2 and [local rank pump](reports/local-rank-pump.md) §7. P has full row rank, signed integral zero is available, and 1 is in its nonnegative cone. Distinguish M, the actual large columns, from F, the positive support at the constant leading direction. F may lose many dimensions.
* [Periodic pump](reports/periodic-pump.md) §2 explains how full projected cone and integer feasibility modulo the orbit-constant space V give an actual accepted power. A rational adjustment alone is insufficient. [Boundary recurrence](reports/boundary-recurrence.md) handles unbounded ratios on the dual side. [Local adjustment](reports/local-adjustment.md) uses rounding with bounded local repairs.
* [Contracting spine](reports/contracting-spine.md), [two-flank contraction](reports/two-flank-contraction.md), [turning paths](reports/turning-paths.md) and [branching contraction](reports/branching-contraction.md) progressively handle changing ratios, two moving ends, jumps and branches. The sparse modular seam argument in branching-contraction §5 is used later. It exploits the original antisymmetric normal after splitting one or two sites.
* [Robust cone](reports/robust-cone.md) is the general real step. At a tree window, approximate a two-variable support function at each cut, telescope the error, and force mass of orbit-zero rows into the repeated interior. [Stationary debt](reports/stationary-debt.md) isolates the arithmetic at a persistent boundary. [Prime forests](reports/prime-forests.md) §§3–5 treat large-prime characters by propagating along parent edges. The case q=p uses s divisible by p−1, where s is the number of inserted copies and p the orbit prime.
* [Modular interior](reports/modular-interior.md) §4 handles any fixed finite list of small primes. If the window has no internal annihilator modulo q^b with a unit entry, then fixed boundary residues determine internal labels modulo q. The finite test persists at every insertion length. Compare two longer walks of equal length obtained by inserting loops on opposite sides of a position, which forces interior periodicity after reduction.
* **[Cycle window](reports/cycle-window.md)** uses two pumps, first on the ordered cycle vertices to bound unbalanced cycle lengths, then with a larger finite prime cutoff. For each fixed α>0 and order threshold R, every sufficiently large divisible near-square shape has linearly many independent bounded-support rows g with Pᵀg≥0 and 0≤g·1<α||g||₁, or linearly many disjoint bounded-support congruences at one prime power Q₀≥R. Constants depend on α,R. The first rows may be strictly positive at 1. Congruences apply to outputs of that shape.
* **[Doubled density](reports/doubled-density.md)** turns this into exponential scarcity for one shape on X=(Y,Y)+Z, with independent uniform integer Yᵢ in [T(1−δ),T(1+δ)]. It allows a small linear number of changes bounded by 2T. Here signed zero is unnecessary. The rank hypotheses hold with high probability for the specified one-defect experiment. The additional condition that the cone approaches 1 within δ/2048 is **not** known for all such parses. It holds in the divisible two-scale experiment, a different distribution.

## 6. What I would try next

**Priority 1. Attack adaptive scheduling, not individual trees.** Work with the exact two-tape relations in §4. For a finite family of checkpoint choices, record all reachable buffered states, including which cuts can be joined in the same derivation. Try to prove a zero-product or recurrent-diagonal lemma for a union of schedules chosen on the fly. A useful first experiment is to search small Boolean relation automata for examples where each fixed schedule has a zero but adaptive scheduling avoids every zero. A counterexample to the abstraction is valuable. It is not automatically a grammar for Q.

**Concrete sufficient target.** Prove that for each fixed G inside Q there is a length h and y∈{a,b}^h such that flipping the first letter of yy gives a word outside L(G). These are the words 1u0u and 0u1u up to naming the letters. This target is stronger than non-context-freeness of Q. Check the earlier CL5 material in [rounds 4–5](../claude_round4-5_2026-11-18/reports/cl5neg.md) and [Round 6 residue analysis](reports/r9_residue.md). Avoid assuming the target equivalent to the original question.

**Priority 2. Combine witnesses across compatible shapes.** Use [central rigidity](reports/central-rigidity.md), [three-peak splice](reports/three-peak-splice.md) and [sector splice](reports/sector-splice.md). Ask whether changing a local inequality or congruence while keeping a shared grammar interface allows a recombination producing a power. A credible bridge must handle exponentially many shapes and the digit-cover counterexamples. Keep all divisibility thresholds explicit.

**Failure checks.** Watch for switching the order of quantifiers, treating a finite union of cones as one cone, assuming interchangeable shifts under a grammar cut, or interpreting a density bound with unspecified exponent as beating the Catalan count. Keep the two-scale and random experiments distinct. A complete positive answer must prove soundness and coverage at every length. A complete negative answer must apply to every CFG.

## 7. Files, tests and workflow

Stay under `infinite-ambiguity/round6/`. Put new reports in `reports/`, checks in `scripts/`, and append short entries to `REGISTRY.md`. Update `NEGATIVE_HANDOFF.md` and `RESTART_RESULTS.md` for substantive progress. The user has requested committing and pushing completed checkpoints to the named branch. Check the current worktree first and preserve unrelated edits. Use the original prompt's audit checklist for a claimed resolution. The recent scripts test finite ingredients, not the general theorems.

Quick reproduction from Round 6, all standard library unless marked otherwise.

    python3 scripts/check_context_zero.py
    python3 scripts/check_buffered_cuts.py
    python3 scripts/check_cycle_window.py
    python3 scripts/check_modular_interior.py
    python3 scripts/check_prime_forests.py
    python3 scripts/check_doubled_density.py
    python3 scripts/check_robust_cone.py  # NumPy and SciPy

Recent research commits, newest first, are f5579b5, 4f15302, 779866c, 36b57f1, 73b9a8a, b99a040, 999cb2a, fff9010, b061772 and 911cb41. Use the reports for full proofs. The latest two scripts previously passed 2,349 buffered insertions, 480,552 checkpoint comparisons, 593 minimal-ideal examples and 3,456 power insertions. No independent audit of those two general arguments is claimed.

## 8. Where and how to save each result

Save each research wave in the existing checkout of `ajax711/Primitive-words-problem-` on `claude/magical-allen-ch9hzl`. In this workspace the folder is `/workspace/Primitive-words-problem-/infinite-ambiguity/round6/`. From anywhere in the checkout run the following and confirm the branch and existing edits before writing.

```bash
cd "$(git rev-parse --show-toplevel)/infinite-ambiguity/round6"
git status -sb
git branch --show-current
git log -3 --oneline
```

Use a new descriptive filename for each distinct result. The following names illustrate a future investigation of adaptive schedules.

| Save here, relative to Round 6 | What to write |
|---|---|
| `reports/adaptive-schedules.md` | Date, status, exact claim and quantifiers, dependencies, proof or counterexample, limits and next unresolved lemma. For a failed route give the first failing step and a witness if available. |
| `scripts/check_adaptive_schedules.py` | Reproducible checks when applicable. Document dependencies, inputs, random seeds, command and observed counts in the report. Include small tables or certificates there. Omit raw logs. |
| `REGISTRY.md` | Append at most 15 lines per wave covering the approach, status, links, result and obstacle. |
| `RESTART_RESULTS.md` | Put the latest substantive result near the top with links and its effect on the conjecture. |
| `NEGATIVE_HANDOFF.md` | Add a dated continuation note near the top. Give the exact remaining gap, failed assumptions, next experiment and reproduction commands. Preserve earlier notes. |

Use the status labels in `infiniteambiguityprompt.md` §4. Separate **[written proof]**, **[computational]**, **[assessment]** and **[conjecture]**. Use **[audited report]** only after independent review and **[Lean-checked]** only for a verified formal result. Link the evidence. Keep previous campaigns unchanged.

### Save locally and publish to GitHub

Replace the example paths and commit message with the actual work. For a proof-only checkpoint omit the script command and script path. Run checks and review the staged diff before committing. If a check fails, investigate and document any remaining failure.

```bash
python3 scripts/check_adaptive_schedules.py
git status --short
git add -- reports/adaptive-schedules.md scripts/check_adaptive_schedules.py REGISTRY.md RESTART_RESULTS.md NEGATIVE_HANDOFF.md
git diff --cached --check
git diff --cached
```

Confirm that the staged changes contain only intended work. Preserve unrelated edits, including previously staged changes. Then run the commit and push from the verified branch.

```bash
git commit -m "Document the adaptive schedule result and remaining gap"
git push origin HEAD:refs/heads/claude/magical-allen-ch9hzl
git rev-parse HEAD
git ls-remote origin refs/heads/claude/magical-allen-ch9hzl
git status -sb
```

A commit saves a local checkpoint. A push sends it to GitHub. Verify that the two commit hashes match. If the branch advanced, fetch and inspect the new work before integrating it. Never force-push. If blocked, retain the local commit and report the hash, error and what remains unpublished.

Before the session limit, save even partial progress with its correct status. Return the verified commit hash, links to the report and handoff, checks run, strongest finding and exact open question. The [Round 6 folder on GitHub](https://github.com/ajax711/Primitive-words-problem-/tree/claude/magical-allen-ch9hzl/infinite-ambiguity/round6) is the shared record.
