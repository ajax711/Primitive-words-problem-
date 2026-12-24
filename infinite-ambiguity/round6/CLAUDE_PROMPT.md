We are working on the open primitive-words problem. Continue the existing research in ajax711/Primitive-words-problem- on branch claude/magical-allen-ch9hzl. Use the existing checkout. Read infinite-ambiguity/round6/CLAUDE_HANDOVER.md first. It contains the research status, notation, exact remaining gaps, proof dependencies and tests.

Our preferred goal is to prove that Q, the nonempty binary words that are not proper powers, is not context-free. The unambiguous case is known and our repository has an audited finite-ambiguity proof and Lean development. The open case allows arbitrary CFG ambiguity. Unbounded parse counts across words do not imply infinitely many parses of one word. All fixed marker-count slices are already CF, including even counts. Do not restart that enumeration.

Start with reports/context-zero.md and reports/buffered-cuts.md in Round 6. We have written arguments that every sufficiently long prescribed context-length schedule has a forbidden labeling, even with bounded buffers, and that one approximate ordered parse tree covers exponentially few random doubled words with a single flip. Check the key argument yourself. Attack the quantifier gap. A parse may choose its schedule after seeing the word. Try to force a common obstruction across adaptive choices by exploiting finite variable interfaces and the minimal-ideal complete-turn insertion. A concrete sufficient target is that every CFG inside Q misses at least one word obtained by flipping the first letter of yy. Treat this as a stronger target, not an equivalence.

The independent gap-vector route ends at reports/cycle-window.md and reports/doubled-density.md. If the terminal route stalls, try combining the local inequality or congruence witnesses across compatible parses using the splice results. Account for the digit-cover examples. Never infer a contradiction merely from exponentially many shapes, and do not assume a uniform cone radius. The recent reports are written proofs awaiting review, not a solution.

Prioritize genuinely new mathematics. Conserve tokens by reading only relevant earlier work and avoiding repeated status summaries. Keep new work under infinite-ambiguity/round6, add proofs and reproducible checks, update the registry and negative handoff, and commit and push completed checkpoints to the same branch. Follow the audit checklist in infiniteambiguityprompt.md before claiming closure. Continue until solved or near your resource limit. If unresolved, give me the strongest result, exact unresolved lemma, failed assumptions and a compact next handoff.

## Where and how to save your results

Follow CLAUDE_HANDOVER.md §8 for the full checkpoint procedure. From the existing checkout run `cd "$(git rev-parse --show-toplevel)/infinite-ambiguity/round6"` and `git status -sb`. Confirm branch `claude/magical-allen-ch9hzl`. Save all new work here. Leave older campaigns intact.

After each wave, including before the usage limit, write a new `reports/<topic>.md` with the status label, precise claim, proof or failed step, evidence, limitations and next lemma. Save reproducible checks in `scripts/check_<topic>.py` when applicable. Record the command and observed results. Append up to 15 lines to `REGISTRY.md` and update `RESTART_RESULTS.md` and `NEGATIVE_HANDOFF.md` near the top with links and continuation instructions. Preserve existing work.

Use these example commands with the actual filenames and commit message. Omit the script if none was needed. Review the staged diff and exclude unrelated changes before committing.

```bash
python3 scripts/check_adaptive_schedules.py
git add -- reports/adaptive-schedules.md scripts/check_adaptive_schedules.py REGISTRY.md RESTART_RESULTS.md NEGATIVE_HANDOFF.md
git diff --cached --check
git diff --cached
git commit -m "Document the adaptive schedule result and remaining gap"
git push origin HEAD:refs/heads/claude/magical-allen-ch9hzl
git rev-parse HEAD
git ls-remote origin refs/heads/claude/magical-allen-ch9hzl
git status -sb
```

Confirm the two hashes match before reporting publication. Return the commit hash, GitHub links, test results and exact unresolved question. If pushing fails, preserve the local commit and explain the blocker. Never force-push.
