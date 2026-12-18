# When do mismatch chords have to share endpoints?

Use [scout.md F5](../../../context-free/reports/scout.md). At each prime p dividing n choose one pair of unequal letters whose indices agree modulo n/p. Forbid alternating endpoints of two chords around the circle.

**[written proof] by finite enumeration** For arbitrary alphabets, requiring six distinct endpoints already fails at n=30. Take
`ABCDCDCDCDCDCDCDDCDCDCDCDCDCDC`.
The accompanying [verifier](../scripts/thirty.py) uses zero-based indexing. For p = 2,3,5 the respective numbers of unequal pairs are 2,22,40, so the list is primitive. Among the 1760 triples, 52 survive the strict crossing test, all with a repeated endpoint. For example (0,15),(0,10),(0,6) works with one shared endpoint. This does not refute F5 or disprove context-freeness of any slice.

**[computational]** For the original crossing rule the following counterexample searches returned UNSAT. Counts are rounds of clause generation before UNSAT. These are solver results without independently checked DRAT certificates.

| n | possible chords | binary | arbitrary alphabet |
|---|---:|---:|---:|
|6|9|1|2|
|30|105|6|36|
|42|189|13|63|
|60|210|19|62|
|105|630|23|236|
|210|1365|456|3545|

Run `python scripts/rainbow.py binary 6 30 42 60 105` and replace binary by any for unrestricted letters. Uses python-sat 1.9.dev27. The variable on each chord records inequality. Require some mismatch per prime, and rotate a generator mismatch for the first prime to start at zero. In binary mode enforce XOR of endpoint bits and fix the first bit. At each model try all compatible tuples by recursive filtering. If one exists, forbid its simultaneous inequalities and all dihedral images. Otherwise form connected components of chords labelled equal. If any inequality is internal to one component, the equality path plus this inequality is inconsistent. Forbid it and its images. Otherwise component names are a counterexample (in binary mode use the original bits). Every added clause excludes the current model and holds for every genuine counterexample. No alphabet size bound beyond n is necessary.

[assessment] The distinction matters for comparisons on strings. Shared endpoints may require simultaneous access to multiple offsets. Even a general theorem on these chords would need an extra argument to produce a uniform grammar.
