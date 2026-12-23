# One sound grammar for the entire widely separated near-square family

**[written proof]** The equal-growth alternative in [diameter-splice.md](diameter-splice.md) can occur uniformly, even when the marker count has arbitrarily many odd prime factors. We construct a **single** CFL inside Q covering every primitive input in the widely separated near-square test, for every count and every order of sizes, once the scale is sufficiently large. At one fixed comparison variable it realizes a full set of n linearly independent normals. Thus the obstruction in that test cannot come just from accommodating those normals in one grammar.

The basic idea is to spend part of each of two gaps ruling out odd powers. The remaining lengths serve as addresses into the two intervening strings. Equal wrapping lets both addresses move together.

## 1. The language

Fix any positive integer K, for instance 8. Work first with a word cut at an a, in the form
```
                   a b^A Y a b^B Z
```
where Y,Z belong to (ab*)* and A,B are nonnegative integers. Guess the second a in the display. Thus A and B are complete gaps, and Y,Z are ordinary binary strings, possibly empty. In particular |Y| counts both kinds of letters.

For a string Y define
```
            H(Y) = number of b letters in Y.
```
Use the auxiliary string ^Y$ padded on the right with dots, with all three auxiliary symbols distinct and outside the alphabet. Let F(Y,j) be the K letters starting at zero-based position Kj. All j≥0 are allowed. Set r=A−H(Y), s=B−H(Z). Accept when some integer t≥1 satisfies
```
        0 ≤ r−t,         0 ≤ s−t,
                    F(Y,r−t) ≠ F(Z,s−t).
```
Take cyclic closure for arbitrary input cuts. The constants stay fixed as the marker count grows.

### Context-free implementation

For each of finitely many block values U the language of b^d Y with Y empty or starting at a, d=H(Y)+j and F(Y,j)=U at an allowed address, is context-free. The following details matter because comparing two unrestricted counters would not suffice.

* If Kj≤|Y|+1, mark the addressed position in ^Y$ with finite control, verifying the following K-symbol block including any padding. Count preceding symbols modulo K and require residue zero. While reading, pop one unit of the initial b-stack for each K preceding symbols and one for each b of Y. These charges add to j+H(Y). Require exact exhaustion.
* If Kj>|Y|+1, the block must be all dots. Continue the same finite-control simulation beyond the end of ^Y$ with virtual dots until the chosen multiple of K, charging one stack unit per K preceding symbols. Require exact exhaustion. Virtual symbols are epsilon moves. The initial b-run and Y are delimited unambiguously since a nonempty Y begins with a.

For distinct U,V use the concatenation of the first marker a, a variable generating b^t I_U b^t for t≥1, and the second lookup language b^e Z for V. Here I_U generates b^d Y a, with the last a split off by a separate rule. This gives A=t+d, B=t+e. Finite union and cyclic closure preserve context-freeness. All auxiliary symbols are for the tests only.

## 2. Soundness including odd powers

Each ordinary gap of Y is at most H(Y), strictly smaller than A. Likewise every ordinary gap of Z is strictly smaller than B. Thus the global maximum occurs only at the two selected markers. In a p-th power each gap length occurs a multiple of p times, since every copy starts at a marker. A power would therefore have to be a square, with A=B and the two selected markers at corresponding positions. This forces Y=Z and r=s. The two queried blocks would agree, a contradiction. Rotation preserves powers, so the cyclic closure is sound too.

The full charge H matters. For example, replacing it by ceil(|Y|/2) admits a misaligned square even with j=0 on both sides. Take A=5, B=1, Y=(ab)(ab⁵), Z empty. The word is (ab⁵ab)², yet both residuals are 1 and the initial blocks differ at K=8.

## 3. Coverage

Suppose r,s≥1. If r≠s take t=min(r,s). Exactly one block then starts with ^, so the input is accepted. If r=s, acceptance is equivalent to disagreement among the first Kr symbols of the two padded strings. In particular if
```
                      Kr ≥ min(|Y|,|Z|)+2,
```
then every pair of unequal strings is distinguished, including when one is a proper prefix of the other. When r=s and Y=Z the word is a square. Thus on this domain the grammar is exact.

Now take any fixed n≥2 and positive integer vector q with largest coordinate strictly greater than the sum of all the others. Take any fixed D≥1 and bounded perturbations z as in diameter-splice.md. Rotate the 2n gaps to put the two copies of that largest coordinate first in each half. Both residuals grow like
```
                 DN (max q − sum of the others) + O(1).
```
The lengths of the intervening strings are DN times the sum of the others plus O(1). For K=8 the coverage inequality holds for all large N whenever the largest coordinate exceeds 9/8 times the sum of the others. In particular the **same language** covers the entire widely separated family of diameter-splice.md, independently of n and of the ordering. For any prescribed factor 1+ε, choosing K>1/ε suffices. The scale threshold can depend on n,q,D and the perturbation bound.

## 4. A single comparison variable with n independent normals

Use the unrotated grammar, with the largest coordinate first. For this part choose q generically as in diameter-splice.md for the grammar itself, and use its modulus D. Let the input perturbation be z=e₁. Thus A=B+D and Y=Z consists of n−1 marked gaps of lengths DNq₂,…,DNqₙ. All these gaps eventually exceed K(D+2).

Use one Boolean block test in addition to the general block comparisons: the left block contains neither a nor $, and the right contains at least one of them. This is just a union of pairs of distinct block values, so it can have a single separate equal-wrapping variable with the two Boolean languages for its inner and exterior tests. The base I splits off its final a before the lookup grammar runs, so that the lookup recursion cannot span the full n-marker interior. For t≥1 the rule for the wrapping variable can be written as A₀ → b A₀ b | b I b. Use fresh auxiliaries for binarization and separate lookup variables. At the common variable I the yield is b^d Y a, with no trailing b's. The exterior lookup contains n−1 markers and cannot add a b-only recursion on the diameter. For n≥2 the only b-only loops along the diameter have equal growth. Unit-rule or empty-word handling for lookup languages can be done inside their separate grammars, retaining I → J a for the nonempty lookup.

For j=0,…,n−1 put
```
         pⱼ = 1 + j + DN Σ_{l=2}^{j+1} q_l,
         uⱼ = floor(pⱼ/K).
```
Position pⱼ is an a in ^Y$ or the final $ for j=n−1. Use e=H(Y)+uⱼ, d=e+D and t=B−e, which is positive for large N. The right block sees the marked position. The left block D blocks later lies entirely in b's or padding. Thus the same variable I is available at n different cuts on the same input.

The inner imbalance d has leading form
```
              d/(DN) = Σ_{l=2}^n q_l + (1/K) Σ_{l=2}^{j+1} q_l + O(1/N).
```
By equation (1) of diameter-splice.md the normal, normalized at the first gap, has first-half coordinates
```
              (1, −1−1_{l≤j+1}/K for l=2,…,n).
```
Here we exclude collisions of the displayed leading forms with different candidate forms, finitely many proper hyperplanes as before. The sign at gap one is positive since z=e₁. Consecutive differences isolate each coordinate after the first, so these n vectors are independent. This example attains the equal-growth alternative with unbounded marker counts, including odd prime factors. The construction and soundness in §§1–3 do not depend on the earlier normal theorem.

## 5. Checks and limitation

**[computational]** [check_two_anchors.py](../scripts/check_two_anchors.py) checks all 212,993 choices of two cuts with the first marker at position zero on binary words of lengths 2 through 15. With K=8 it accepts 7,236 cuts and agrees with direct primitivity on all 7,268 cuts satisfying the coverage condition. It also checks the failed half-length variant, 140 single defects and 70 comparison offsets for n=2,3,5,6,9,15,30.

This does not give a grammar for all of Q. For instance the cyclic gap list (2,2,2,2,3) is primitive by its unique maximum. Of the three unselected gaps at least two lie on one side, already costing at least four, beyond either possible anchor. No rotation or K repairs that obstruction. A negative argument based on the near-square method now needs inputs outside this uniform coverage region or an interaction with the grammar's obligations elsewhere.

## 6. A uniform extension to comparable gaps

There is a further sound CFL for inputs whose **differences** have the required separation. For any CFL of marked gap lists inside Q there is another such CFL on lists of length divisible by four: pair adjacent gaps, replace each pair (x,y) by |x−y|, and test the resulting marked list in the first language. Allow either cyclic pairing by rotation.

For the pushdown implementation, simulate one output marker per pair. Guess the longer gap. If the first is longer, process a guessed excess prefix as output b's in the simulated machine, then compare the remaining lengths for equality above a fresh stack delimiter. If the second is longer, first match the entire first gap against a prefix of the second, then simulate the excess. This realizes exactly the absolute differences, including zero. For soundness let a proposed root have d markers on a list of length 4l. An even d repeats whole pairs. For odd d we have d dividing l, so shifting by 2d markers repeats whole pairs nontrivially. In either case the output is a power. The divisibility condition prevents losing a square whose root has an odd marker count.

Apply this to §§1–3. Fix any even n≥4. Set qᵢ=M+vᵢ with M arbitrarily large, vᵢ nonnegative distinct integers and v₁>4Σ_{i>1}vᵢ. The ratio of largest to smallest qᵢ can now be arbitrarily close to one. In either cyclic pairing of the repeated leading list the difference involving v₁ dominates the sum of all other differences in its half by a factor greater than three. For large N the signs within pairs are fixed by the leading list. Write δᵢ=zᵢ−zᵢ₊ₙ, extending with δᵢ₊ₙ=−δᵢ.

If the two projected halves agree for both pairings then δᵢ=δᵢ₊₁ on every cyclic edge, including the edge n to n+1. Antisymmetry forces δ=0. Thus **every nonzero perturbation of the half-differences** survives one pairing. The resulting list has a uniquely largest leading difference in each half, so any power must be a square for large N. Its halves disagree, and the coverage calculation of §3 accepts it (no distinctness of the smaller leading values is needed). This uses one fixed language for all these n,M and bounded perturbations. Comparable sizes alone therefore do not avoid this construction. The general case of distributed variation remains open.

**[computational]** The same script checks all 7,368 nonzero first-half perturbations from {−1,0,1} for n=4,6,8 with second-half perturbations zero, M=250,000, N=4, D=1, v=(5n²,1,…,n−1). The scale assumption matters. With unit separation between ordinary lengths, the perturbation (1,1,−1,−1) at n=4 can reverse the order of the adjacent ordinary gaps and escape both projected comparisons.
