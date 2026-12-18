# Balanced excursions and the limits of finite labels

[written proof] A balanced analogue of the first-passage substitution gives a CF subset of Q. [computational] It accepts all 62 entries in the two residual lists from R4. [written proof] Even after this patch and arbitrarily deep first-passage decoding, a broad family containing the R4 union misses exponentially many primitive necklaces with growth rate 2. This obstruction also holds at a fixed **nonzero** imbalance. The conclusion concerns particular certificates only.

## 1. Balanced substitution

Use a as +1 and b as −1. Cut a nonempty balanced cyclic word at every global minimum of its prefix heights, counting each boundary only once. Each piece is a strict positive excursion (total zero and every proper nonempty prefix positive). At maxima interchange the signs.

[written proof] Accept when at either extremum the sequence of piece semilengths modulo 7 is primitive and has length at most 7. A grammar for the minimum case starts with the finite set of primitive color strings of lengths 1 through 7. Substitute for each color the strict excursions in that residue, then close under cyclic shifts. These substitutions are CF by intersecting the strict Dyck language with regular length constraints. Strict excursions are exactly the words aDb with D a Dyck word. The maximum case is its letter swap. The cyclic closure step uses the construction in OC/campaign/round1/E_constructive.md, Lemma 0 [written proof], with prefixes as in the round prompt.

The boundaries of any such concatenation are exactly its global minima. If the word were a power $x^q$, $q>1$, its root would also be balanced. Moving by one root would copy all excursions and their labels, giving a $q$-th power of a nonempty color string. This is impossible. The argument works with any finite partition into CF piece languages and any CF primitive-only test on the labels. Disjointness matters so that identical pieces cannot get different labels.

[computational] Run `python3 scripts/features.py` from round6. The output is stored in [features.tsv](../scripts/features.tsv). It gives the chosen extremum, an initial cut as a zero-based boundary, and the colors. The script checks primitivity, balance and distinctness up to rotation of the inputs in R4/scripts/builder3/miss_{26,28}.txt. It does not recompute the original exhaustive coverage claim.

|Shortest successful color length|1|2|3|4|5|6|7|
|---|---:|---:|---:|---:|---:|---:|---:|
|Number of necklaces|28|18|4|4|2|0|6|

The two length-26 words each have one maximum. The remaining 60 entries have length 28. The modulus and cutoff were selected using the data. Combining this computation with the **reported** R4 coverage gives coverage through 28 [computational].

## 2. A limitation even with arbitrary finite labels

[written proof] Fix the following parameters once, independently of input length.

* Allow D, RD, GB, RGB, BGB, PAR, EP and all block folds L* from R4/reports/builder2.md and builder3.md, with arbitrary fixed count bound B and modulus bound L. Allow either letter convention, reversal and rotations.
* For balanced words allow any fixed finite list of finite-valued functions of an entire strict excursion, at either extremum. For positive drift allow the same on the first-passage pieces of R4/reports/walk.md, Lemmas 1–3 [audited report]. Normalize negative drift by swapping letters. Each decoder may apply **any** primitive-only predicate to its cyclic label sequence. This includes further sound decodings of arbitrary depth. It also includes G by labeling the three weight types, since weight sum ±1 precludes a power.

Call the union of the allowed certificates C. This includes the R4 definition of 𝒰 and the patch of §1. The proof permits even noncomputable functions of individual pieces, but requires identical pieces to have identical labels for a given test. It does not treat arbitrary comparisons between different pieces.

**Theorem.** For a fixed prime M larger than max(B,L,5), and for each $D$ in $\{0,2M\}$, there are infinitely many n with at least
$$2^{n-O(\sqrt n\log n)}$$
primitive necklaces of length n and drift D missed by C. In particular both sets of misses have exponential growth rate 2 in the limsup sense. This estimate gives no positive lower bound on their density.

### Construction and size

Put $d=D/M$, so $d=0$ or 2. Let s run through multiples of 4 at least 8. Choose $H\ge8s$ least such that
$$p=H+s^2+2s+1\equiv -1\pmod{\operatorname{lcm}(1,\ldots,\max(2,L))}.$$
Hence $H=8s+O(1)$ and both p and p+d are odd and have no prime divisor at most L.

A chunk has s letters of each kind, begins in a and ends in b, with $r_0=s/2$ runs of each letter, exactly $h=s/4+1$ runs of length one for **each** letter. Separately for each letter choose the h singleton positions and give the remaining runs length at least two by compositions. The count of chunks is
$$
\left[\binom{r_0}{h}\binom{s-r_0-1}{r_0-h-1}\right]^2
=2^{2s-O(\log s)}
$$
by the central binomial estimates. Let V concatenate s independently chosen chunks. Form the macro
$$A(V)=a^{H+d} b V a^{2s} b^{H-1} a b^{2s+1}.$$
It has p+d letters a, p letters b, and $r=s r_0+3$ runs of each kind. No runs merge at chunk or macro joins. Each macro has length $N=2p+d$. There are $2^{N-O(s\log s)}$ choices.

### All label tests fail on a large common subfamily

Every proper nonempty prefix of A has positive height. There is a unique maximum after the run of $2s$ letters a. Indeed the height before V is $H+d-1$, each chunk returns to this height with deviation at most s, and the peak reaches $H+d-1+2s$. The suffix $F=b^{H-1}a b^{2s+1}$ descends to d with a single intermediate upward step. Write $A=P(V)F$.

For d zero the excursions from minima are the macros themselves. From maxima they are $FP(V)$, since F is constant across macros. Reversal gives the corresponding reversed excursions with signs exchanged. For d two, between successive macro peaks the word $FP(V)$ ends at a strict maximum of relative height two. Thus it gives exactly two first-passage pieces. For the reversed walk each reversed A ends at a strict maximum, by positivity of all proper nonempty prefixes of A. This also gives two pieces.

These cuts suffice even when the test can choose a rotation. In the bi-infinite repeated word of positive drift the strict records relative to all earlier heights are intrinsic and extend in both directions. The endpoint of any rotation ending at a strict maximum is such a record, since every earlier copy is shifted down by a positive amount. The pieces of that rotation are precisely those between consecutive records. Hence rotations only rotate the piece sequence. For zero drift the extremal cuts are already intrinsic.

Partition the macro choices by the tuple of labels above for every allowed function and orientation, including the G types. Each coordinate has a fixed finite range and records only one or two piece labels. A largest part has $K\ge 2^{N-O(s\log s)}$ macros. Concatenating M macros from this part always produces an M-th power of labels in every applicable test.

Choose any nonconstant sequence of M macros in this part. The longest a-runs begin exactly at the macro boundaries. Every cyclic period permutes those starts, hence is a multiple of N. As M is prime a nonzero such rotation fixing the word would make all macros identical. The word is therefore primitive. There are at least $(K^M-K)/M$ necklaces, since a rotation between two constructed words must preserve macro starts. With $n=MN$ this is the asserted bound.

### All remaining folds fail

The following checks work for **every** sequence of these macros. Counts share factor M, defeating EP and PAR. In each representation reduce a reflection $i\mapsto c-i$ modulo the length of one macro in that representation. An inequality of fixed sign at one residue, uniform over the possible macros on both sides, supplies M copies of that sign. Its reflected residue supplies M copies of the opposite sign. Each open semicircle contains both signs since M exceeds 5. Thus dominance fails. For bounded orbit counts it suffices to have at least M mismatched pairs and at least M matched positions, including any fixed points in the matched count.

* **Letters.** In the common template treat interiors of chunks as free, keeping their initial a and final b. The only possible interval of $H+d$ consecutive a's is the designated longest a-run. Likewise the only possible $H-1$ consecutive b's form the designated longest b-run. This follows from the fixed ends of each length-$2s$ chunk and the shorter fixed runs. A reflection cannot preserve both long intervals because their centers differ by $H+d/2+2s^2+2s+1/2$, strictly between $N/2$ and N. Hence one long interval is reflected onto a location containing a fixed opposite letter, giving the required strict signs. Also the long a interval cannot reflect onto all b's even with free interiors, so some matched position is forced. This excludes D and GB.
* **Run lengths.** The two unique largest lengths are $H+d$ and $H-1$. Their indices modulo $2r$ are 0 and $2s r_0+3=2r-3$, distinct and nonantipodal. No reflection fixes both. If the largest is fixed, the second cannot map to the largest. Thus a strict sign is forced in either case. There are $2sh+2>r$ singleton runs per macro. The singleton set intersects its reflection in at least $M(2(2sh+2)-2r)\ge M$ positions. This excludes RD and RGB.
* **Block vectors.** Index the lengths of a's before individual b's, or interchange a and b. The macro sizes are p and p+d. The largest two entries are at fixed, distinct indices in each macro, with lengths $H+d,2s$ or $H-1,2s+1$ respectively. All chunk runs have length at most s. The indices are fixed because each chunk has fixed counts. In the swapped convention a run crossing the chosen macro cut can be assigned by cyclic indexing, and its length is constant there. Odd macro size allows only one fixed residue under reflection, so again there is a uniform strict sign. There are r nonzero entries per macro. At least $M(p-2r)\ge M$ positions have zero on both sides, defeating BGB. No modulus $2\le\ell\le L$ divides the full block count by the choices of p, d and M. For $\ell=1$ the required single mismatched pair is impossible.

This proves the theorem. A smaller illustration in the script uses two specific words with drifts zero and 22 to check the patch and the R4 initial-letter types, respectively. It is independent of the asymptotic count.

## 3. What is lost

[assessment] On these examples the input remains primitive because the macros differ, but each decoder loses that difference before it applies its outer test. Any extension in this framework needs a mechanism comparing pieces without first replacing each by one of finitely many labels, or a decomposition outside these two walk rules. This gives no obstruction to an unrestricted CFG. Also the sentence in R4/reports/builder3.md §2 asserting primitivity of Φ from primitivity of the input reverses the soundness implication. For instance `baabbaaa` factors as `baa` and `bbaaa`, is primitive by its coprime counts 5 and 3, and has type `bb`. The construction here only uses forward soundness.
