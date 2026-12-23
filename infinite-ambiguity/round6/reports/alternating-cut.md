# A one-counter test for the alternating perturbation

**[written proof]** The simultaneous prime inequalities in [prime-controls.md §6](prime-controls.md) have a concrete limitation. At every fixed spacing h a single context-free language inside Q covers those test words on an infinite sequence of block counts with unboundedly many prime factors. The grammar does not have to calculate any prime factors.

## 1. The test

Start with a gap list of length 2r and allow rotation by any number of gaps. Group into consecutive pairs and form
```
                   dⱼ = x₂ⱼ − x₂ⱼ₊₁,      0≤j<r.
```
Accept if every nonempty proper prefix of d has positive sum and the total is negative. Also accept after changing all signs. One signed unary counter implements this by pushing and cancelling on successive gap letters, inspecting the sign only at pair boundaries and guessing the last pair. Cyclic closure allows the cut to move.

If the gap list has a proper root of even length, d repeats, and the sum after one root is a positive fraction of the total with the same sign. This is forbidden. If a root has odd length its exponent is even, and the alternating sum over two consecutive copies vanishes. This is forbidden too. Hence the language is sound.

## 2. Generic near-square coverage

Let r be odd. Consider a list whose leading lengths consist of two copies of a generic r-vector q, scaled by a large positive integer N and perturbed by bounded integers z. Here genericity need only exclude the vanishing alternating sums of proper positive even-length cyclic intervals of (q,q). Each exclusion is proper: an interval of even length less than r has distinct coordinates, and a longer proper even interval reduces to its complementary shorter one since the full alternating sum is zero.

The unperturbed d has zero total and the r partial sums at positions 0 through r−1 are distinct. Rotate by whole pairs just after a minimum, so all proper partial sums become positive. Equivalently a maximum makes them negative. At sufficiently large N these strict signs survive the perturbation. If the total alternating sum of z is nonzero choose the appropriate extremum and sign, obtaining acceptance. In particular every single-gap defect is covered. For r=1 only the nonzero total is needed.

## 3. Fixed spacing

Take 2r blocks of h gaps. Require rad(h) to divide 2r, where rad is the product of the distinct prime divisors. This is a fixed modular condition. Read only the first gap of each block in the test. For a prime exponent p of the original gap list we have p dividing 2rh, hence p divides 2r by the modular condition. The shift 2rh/p preserves the selected phase. Its projection would be a power, so the test stays sound. Allow rotations to choose the phase. The alternating peak perturbation of prime-controls.md §6 has total alternating sum 2rD. Its generic peak values can obey all exclusions above, so the test accepts it. This works for arbitrarily large odd r divisible by all odd prime factors of h.

In particular h may be any fixed power of two, in which case every odd r works. More generally, if half the marker count n has bounded 2-adic valuation, use the finite union for h=2^{v₂(n)}. The projected half-count is odd. On generic near-squares this covers every perturbation having a nonzero alternating total on at least one such phase, including every single defect. It does not cover all perturbations. A zero alternating total on each observed phase defeats this test.

**[computational]** [check_local_probes.py](../scripts/check_local_probes.py) checked all 66,429 lists of even length 2 through 10 over {0,1,2}. The test accepted 5,870, all primitive. It also accepted all 100 one-coordinate changes by ±1 on the chosen generic doubled lists of odd half-counts 1 through 9. [Local probes](local-probes.md) gives a family of failures even after combining finitely many local transformations.
