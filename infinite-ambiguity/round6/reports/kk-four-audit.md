# Independent audit of [kk-four.md](kk-four.md)

**[Written proof, audit passed]** The extension gives a context-free language for each fixed positive count with at most four distinct prime factors. I checked the changes against the [audited divisor argument](kk210-audit.md).

In the reduction, every prime shift is a whole-block shift. A nonzero row difference for each prime excludes a proper hyperplane even inside the positive orthant. The projected rows can be shortened and restored as in zeros.md. Reverse order at shared blocks and opposite orders along parallel connections give a noncrossing lift. Each lifted column projects to an outer column before denominator clearing, so strict positivity preserves every outer exclusion. The marker identity applies also with empty gaps.

The numerical bounds cover all choices of visible orders. For the three translated odd chords at d=2, the exceptional case is exactly {3,5,7}. For d=3 the hidden orders omit three, so the stated spacings suffice even at the smallest possibilities. In the neighboring layers, the half-turn pairs every slot of one run with a slot of the other run and flips parity. Thus equality within the two corresponding parity groups propagates one mismatch to at least floor(L/2) diameters. The fixed generator chord meets at most two, giving the required contradiction for L≥7. I reran paired_chords.py and twin.py successfully for the finite exceptions.

This does not supply a uniform grammar or rule out an exceptional count with five or more distinct prime factors.
