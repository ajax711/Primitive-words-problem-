# An interval circuit for the chord search

**[written proof]** For even n the existence of the [F5](rainbow.md) witnesses at a given labelling admits a monotone circuit on mismatch bits. A diameter must be chosen for 2. Split the odd primes between the two closed semicircles. Each remaining chord must belong to one semicircle if it avoids crossing the diameter, and choices on the two sides never cross.

For each closed clockwise interval [i,i+l] with l ≤ n/2 and each subset S of the odd primes, let D be the existence of a noncrossing selection for S inside the interval. The empty subset always succeeds. For nonempty S take an OR over the following possibilities.

* Shorten the interval by one step from either end.
* Select an unequal p-chord from i to i+d, with p in S and d a positive multiple of n/p at most l. Partition the other primes arbitrarily between the intervals [i,i+d] and [i+d,i+l] and require D in each.

If i is used, take the longest selected chord from i. All other chords lie on one of the indicated intervals since alternating endpoints are forbidden. This proves completeness including shared endpoints. The reverse implication follows by gluing the two families. For singleton S it suffices to add the chord only at l=d since shortening already handles the rest. The number of states is O(n² 2^s) for s odd primes, with O(n² 3^s Σ p) terms in all.

[Implementation](../scripts/halfdisc.py) uses only forward implications to D and forbids every successful diameter and split. This suffices since a true selection forces its state and otherwise we may set every state to its intended meaning. The extra star clauses require each position to be on a constant prime line for at least one prime, since otherwise all witnesses could start there. A nonconstant line gives a mismatch from every one of its points. Equality along each line is transitive, with global transitivity checked lazily as in rainbow.md.

**[computational]** With python-sat 1.9.dev27 use `.venv/bin/python scripts/halfdisc.py binary 6 30 42 60 210` or replace binary with any. The first four lengths returned UNSAT in both modes. Large lengths are recorded separately upon completion. These runs alone do not prove a general theorem on witness selection.

## Length 210 with proof replay [computational]

The binary run used 41,586 conflicts. The unrestricted run used 30 rounds of extra transitivity constraints and 642,815 conflicts. Both returned UNSAT. The independent lazy search in rainbow.md did too. A separate export to standalone CaDiCaL 2.1.2 produced the following LRAT certificates. To bound the unrestricted alphabet in this export, take a recoding preserving primitivity with the fewest colors. Merging any two colors creates a prime period. Each prime can certify at most one unordered pair since some unequal step in that direction must become equal. Thus the number of pairs is at most four, giving at most three colors [written proof, [relabel.md](relabel.md)]. Any witness in the recoding is also a witness before recoding. The export allows four colors encoded in two bits, and permutes colors to prescribe the distinct colors at the chosen diameter. This is separate from the unrestricted transitivity method.

Run `bash scripts/replay.sh binary 210` and `bash scripts/replay.sh any 210` from round6. Set CADICAL to the path to CaDiCaL if necessary. The script creates a fresh local replay directory. The generated traces are large (150 and 523 MiB) and are not in Git. These are the observed SHA-256 values, DIMACS first and LRAT second in each case.

```
binary
2f62fc1565b1f972d30f73d0f16cb04bda4f6e754dfd8169a3b20994249abdd3
ccf8fd9036eb9ea5ab0ebd6e39011ae0ed8a6622b3b41944d359994f1f3f5b99
verified empty clause 370861 after 127780 additions

any
5e89329afb0f4e60a7defc09c3c7cd1e84409b5c1169ef075ce88f6eadd589fd
320f71e721e4a030d98a073f698f5ed8afc56f0da1a86d3e4a2857ed7ef1ac1f
verified empty clause 666137 after 412973 additions
```

[Checker](../scripts/rup.cpp) negates each proposed clause and follows positive unit-propagation hints from earlier clauses to a contradiction. It ignores deletions because earlier clauses remain consequences, disallows negative hints, and requires a verified empty clause. Both traces passed. This checks the SAT inference, leaving the translation and checker implementation subject to ordinary code review. No Lean verification is claimed.

[computational] Also UNSAT at 330 in the binary interval solver (100,483 conflicts).

[computational] Binary interval search at 420 returned UNSAT (413,048 conflicts).

## Additional binary replay [computational]

On December 19 the checker successfully replayed the two larger binary traces from the previous session. Regenerating each DIMACS file from the committed generator gave the same hash as the file supplied to the checker. Run `bash scripts/replay.sh binary 330` or `bash scripts/replay.sh binary 420`. Allow several GiB for the latter. As above, each block lists the DIMACS hash first and the text LRAT hash second.

```
330 binary
a36aead6761df469b566fa5206e59ddb46bc3da88d55604b1bca30dd72c87c22
1330add536c057e1773b791077c1cf1ed0d9c8e189f3058ab80436e71e84c26b
verified empty clause 1266077 after 573236 additions

420 binary
8282eada73580d4149a79dc4d592884645783b6018423cb47c43934232e628a8
132c9346d27fb103b529b1d19c500afea26ea232e482c5acde60de3bd97e1273
verified empty clause 3232694 after 2287898 additions
```

No completed unrestricted-alphabet result was recovered at 330 or 420. The binary certificates alone do not establish those cases.
