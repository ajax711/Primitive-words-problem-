# Independent audit of [kk210.md](kk210.md)

**[Written proof, audit passed]** For each divisor n > 1 of 210 the regular slice Q ∩ (ab*)ⁿ is context-free. The marker count forces every root boundary to align with a marker even when gaps vanish. This gives exactly the exponent test of [flags.md §1](flags.md). I checked its finite-cover argument, the scalar two-prime base, squarefree witness selection, [zeros.md](zeros.md) and the projection lift in [descent.md](descent.md). Disjointness for the initial cancellations is required only at actual occurrences. Even with adjacent selected residues the annihilator of the allowed functionals is the path-edge span, and a spare vertex allows positive coefficient sum.

I reran six.py, paired_chords.py and twin.py. The two six-phase survivors and the minima for all 3,150 paired-chord cases agree. Independently I used both layers of p-chords, propagating equality and inequality across twins and forcing equality on every compatible opposite chord of a known mismatch. All 120 required cases (p,r equal to 2 and one of 3,5,7 in either order, all starts) force a prescribed mismatch equal.

In §6 the union of two choices omits a residue, so the alternating kernel cannot change any coefficient. For the single forced prime, choose the lift a **after** finding the unequal p-chord so it starts at a+1. Swapping the lift preserves the diameter. Both p-chord endpoints then have parity opposite a, and the forbidden starts of parity a indeed have residues a or a−1 modulo p.

The proof gives separate fixed-count languages. It leaves unrestricted Q open.
