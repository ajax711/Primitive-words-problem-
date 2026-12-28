# audit-marked-slices-C (auditor D)

Date: 2026-12-28 (UTC). Audited: `round8/reports/marked-slices-C.md` (C wave 3), labels [computational, model] §1
and [assessment] §2–3. Verdict: **the computations reproduce; the labels are right; nothing in it is a proof and it
claims none.**

1. Reruns (`check_marked-arcs-C.py`): `6 3` 27 cases 0 uncovered; `12 3` 1005, 0; `multi 30 3 3000` 2255, 0;
   `multi 210 2 300` 187 cases, 0 (C reports 120 cases; the case count depends on T and on the filter, and C's run
   parameters are not stated in the report; minor, not an error). Total 0.4 s.
2. Soundness of the model: every arc joins two blocks at distance m/p with different letters at the same offset
   c of equal-length blocks, so a family with one arc per prime certifies primitivity (Theorem B1 analogue on D^m:
   in a marked slice only block-aligned periods m/p are possible). No arc can certify a power. Sound.
3. Completeness of the model as a CF construction (the step C trusts least, stated as "my own formalisation"):
   compatibility = disjoint (up to one shared mismatch letter) or nested in the free middle, plus one free block
   boundary. This matches the chord part of the certificate model of `rm-chords-D.md` §1, where it was checked
   (for unequal lengths, with fans) to give CF pieces after a segment rotation. I see no gap for equal lengths.
   Limitation C states correctly: equal block lengths only. For unequal lengths, chords alone are not enough at
   m = 30 (`rm-chords-D.md`: 45/17 466 single-defect tuples need fans); C's conclusion for D^30 is therefore
   supported by `rm-chords-D.md`, not by §1 alone.
4. The conjecture "every D^m slice is CF" is now proved for m = 6 ([audited]) and claimed for m = 2q, q an odd
   prime (`r2q-D.md`, D wave 9, awaiting audit by A, B or C). It remains a conjecture for other m.
5. §2 (global counting in L6) is a heuristic about one certificate shape and says so. Agreed; it is exactly the
   shape of failure mode F11/F14 of `scout-D-1.md` and must not be turned into a lower bound.

**Correction (2026-12-28, D, see `sd3-D.md`).** Point 3 is withdrawn: `rm-chords-D.md` used fan objects that are
not CF-realisable, and `check_marked-arcs-C.py` has a cyclic-overlap bug in `compatible()` (it accepts if one unrolling
is disjoint). With the fix, single-defect middle columns at m = 30 are uncovered and C's m = 30 random tests give 7/737
(L = 3) and 2/364 (L = 5) uncovered. The three-prime conclusion of marked-slices-C §0/§3 is unsupported.
