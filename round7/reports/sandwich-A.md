# Route A1, the two-exponent sandwich: killed

Date: 2026-12-27 (UTC). Status: Lemma S [audited] (D, `audit-shell-cover.md`); the kill in §3 is an [assessment]. No result.

**Summary.** For a finite set P of primes let Q_P be the nonempty words that are not p-th powers for any p ∈ P.
Route A1 asked whether every CFL L with Q ⊆ L ⊆ Q_{{2,3}} must fail to exist (call this ¬SW(2,3)). If so, Q would not be CF.
Section 1 records the exact logical position: ¬SW(P) for some finite P implies "Q not CF". It is not known to follow
from "Q not CF", and it fails for every |P| = 1. Section 2 proves a small lemma: inside the single-flip program of round 6, a sandwich grammar
is constrained only on a set of residues of the spliced length modulo |P|-dependent periods. So the deadness that
drives the dead-trunk theorem is weaker for a sandwich than for Q, and the route is harder than the main problem,
not easier. Route killed after one wave. No lemma here would be used by a final proof, except as a warning.

## 1. Statement and logical position

Definition. SW(P): there is a CFL L with Q ⊆ L ⊆ Q_P.

1. If Q is CF then SW(P) holds for every P (take L = Q). So ¬SW(P) for one finite P implies that Q is not CF.
2. SW({p}) holds for every prime p, because coPow_p = Q_{{p}} is CF (`context-free/reports/devil.md` T1).
   So any proof of ¬SW(P) must use two exponents at once.
3. SW({2,3}) holds iff some CFL lies between Q and Q_{{2,3}}. If Q_{{2,3}} is CF, then SW({2,3}) holds.
   Q_{{2,3}} is CF iff L₆ = Q_{{2,3}} ∩ Σ^{6ℕ} is CF. Off the lengths divisible by 6, Q_{{2,3}} agrees with coPow_2 or coPow_3
   on each residue class of the length modulo 6, and CFLs are closed under intersection with these regular classes and
   under finite union. The CF status of L₆ is open (`R2/l6.md`).
4. ¬SW({2,3}) is not known to follow from "Q is not CF" (no converse is known; a proof of strictness would need SW({2,3})
   together with "Q is not CF"). So the route may ask for more than the conjecture. (Wording corrected after D's audit, O2.)

## 2. Lemma: the dead-trunk constraint for a sandwich grammar [audited] (by D, `audit-shell-cover.md`)

Setting of round 6 (`infinite-ambiguity/round6/reports/dead-trunk.md`, Theorem 2): w ∈ {a,b}ⁿ primitive, α = w^K with the
letter at position f flipped, G a CNF grammar. A node (A, h, j) of a parse of α is an ancestor of the flipped leaf with
window α[h, j) of length L₀ = j − h. A clean segment of class (h, j) is a factor of w^∞ starting at a phase ≡ h and ending
at a phase ≡ j (mod n).

**Lemma S.** Let ℓ ≡ L₀ (mod n) be the length of a clean segment of class (h, j) derived by A. Replacing the subtree of
(A, h, j) by a derivation of that segment gives a word of L(G) equal to w^M with M = K + (ℓ − L₀)/n.

*Proof.* The flip lies inside α[h, j), so α[0, h) and α[j, Kn) are factors of w^K at phases 0 → h and j → 0. Concatenating
them with a clean segment from phase h to phase j gives a factor of w^∞ from phase 0 to phase 0, of length Kn − L₀ + ℓ,
which is a multiple of n. So it equals w^M with M as stated. ∎

**Consequence.** If L(G) ⊆ Q, every clean segment derivable by an ancestor with ℓ ≥ 2n is forbidden, since every M ≥ 2
gives a power. This is the deadness of round 6. If only L(G) ⊆ Q_P, a segment is forbidden only when some p ∈ P divides
M = K + (ℓ − L₀)/n. For P = {2,3} that excludes 4 of the 6 classes of (ℓ − L₀)/n modulo 6. An ancestor may derive clean
segments of every length whose M is coprime to 6. So the sandwich grammar meets a residue-restricted deadness only, and a
detector for a sandwich grammar must only reject those residue classes. Every obstruction to detector escape for Q
(the centred language, the L_{s,e} family and the first-return language of `local-detectors.md`) remains an obstruction,
since each meets the relevant clean segments only in a restricted way (corrected wording): the centred language with n
odd contains no clean segment of the relevant classes (Prop. E there), the first-return language has no lift of length
≥ 2n (Prop. D), and L_{s,e} is only stated to contain no power of a word of small s-valuation. The residue restriction only adds room
for the grammar.

## 3. Assessment and kill

- ¬SW({2,3}) is not known to follow from the conjecture (§1.4). In the only proof program with a precise missing step (single flip),
  the two-exponent version has strictly weaker hypotheses (Lemma S). No simplification appears.
- A CF sandwich (a CFG for L₆, or another L) would be a barrier, not a result. The natural certificates fail: two chords
  of lengths n/2 and n/3 force three linked lengths ({b^{2k} a b^{k} a b^{3k}}-type intersections), and the rooted
  forms share an endpoint for single-flip words of u⁶. I found no construction.
- By the kill-fast rule the route is dropped. If anyone revisits L₆, the first question is whether L₆ is CF; R2's
  Theorems R and S rule out only certificate-exposing and "one chord plus regular" grammars.
