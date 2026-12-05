# Primitive words: LICS manuscript package

The complete draft is [manuscript/primitive-words.pdf](manuscript/primitive-words.pdf), with editable [LaTeX source](manuscript/primitive-words.tex) and [bibliography](manuscript/references.bib). The proof establishes that no context-free grammar for primitive words has a uniform finite ambiguity bound. It does not establish non-context-freeness.

The manuscript uses the official LIPIcs class from the Dagstuhl author kit, tag `v2021.1.3`, with US English and a prepublication header. Author identity, affiliation, and ORCID remain to be supplied. The included class and associated assets retain the publisher's license. Build from `manuscript/` with:

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error primitive-words.tex
```

The draft contains the complete rank, lattice, and half-space arguments. It invokes the classical bounded-language finite-ambiguity characterization, with the precise implication stated and a proof that the repeated-letter slice has a unique positional lift preserving ambiguity. The representation theorem is established background, not claimed as a new contribution.

## Verification

The PDF builds with resolved citations and cross-references. The final log has no overfull or underfull boxes. The manuscript is nine pages including references, below the current 22-page LICS 2027 limit excluding references. All pages were rendered for visual inspection. The bibliography was checked against publisher metadata and the research notes; the corrected Ginsburg–Ullian DOI is `10.1145/321312.321318`.

On November 20, 2026, a fresh `lake build` in `finitely-ambiguous/lean/` succeeded with the pinned Lean 4.36.0 and Mathlib v4.36.0 toolchain. The build completed 6410 jobs. A temporary file importing `FiniteAmbiguity.Main`, with the commands below, was run using `lake env lean /tmp/primitive-paper-axioms.lean`:

```lean
import FiniteAmbiguity.Main
#print axioms FA.primitive_not_finitelyAmbiguous
#check FA.primitive_not_finitelyAmbiguous
```

The axiom query returned `[propext, Classical.choice, Quot.sound]`. The exact formalized theorem concerns binary words and a cycle-free CFG with language precisely equal to the primitive words. The broader alphabet and unrestricted-grammar conclusions in the paper use the explicit written reductions. A successful kernel build checks the formal statement; independent human assessment of definitions, exposition, and novelty remains important before submission.

## Before submission

Supply author names, affiliations, ORCIDs, and any funding or acknowledgments. Confirm the final scope of human mathematical review and replace the provisional last sentence of the AI-use statement with an accurate author attestation. The author reports Claude Opus 5.5 in medium mode, approximately twenty sessions of thirty minutes each, with human decomposition, prior-result selection, review of intermediate work, and continuation guidance. Complete interaction transcripts are not in the repository; the author has original chats separately. If available, export and archive them as a supplement, preserving their actual wording and distinguishing discovery chats from later work on context-freeness.

The fresh Lean build is complete; archive a stable source release and its verification commands before submission. Read the original Petersen papers if copies become available, and have a formal-language specialist review novelty and the classical interface. Those full texts were inaccessible in this research session; the later Koechlin proof was read in full. Check the live [LICS 2027 call](https://lics.siglog.org/lics27/cfp.php) before submitting, including its arXiv-posting requirement. No submission, public posting, or claim of acceptance has been made.

## Exposition revision

The abstract and introduction were revised to follow the conventional problem–prior result–theorem–method presentation of the inspected formal-language literature. The abstract omits unexplained geometric terminology and the slice formula. Established bounded-language theory is stated with attribution rather than reproved; the positional-lift application is shortened, while the rank and geometric arguments establishing the new lower bound remain complete.

The geometric approach is explicitly presented as the contribution: it turns the classical stratification restrictions into quantitative ambiguity lower bounds. This claim concerns the argument developed here, not priority for all geometric reasoning about formal languages.
