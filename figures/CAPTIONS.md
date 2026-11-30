# conic-records: figure caption and sources

The figure is drawn by `figures/make_figures.py` (run `python figures/make_figures.py` from the repository root;
Python 3.11 and matplotlib 3.11, about a second). It reads only transcripts shipped in this repository and asserts what
it reads; no number is typed in by hand. Added after the version 1.0 archive; it is a picture of shipped results, not
evidence.

## `figures/conic-counts.svg` (hero)

**Point.** Of the six surfaces, the 656 surface is the one whose conics are all real: every one of its 656 conics can
be drawn.

**Caption.** Exact conic counts of the six surfaces (blue) and, for each, the most real conics with real points on any
real form we computed (orange). Of the five surfaces whose real forms were computed, only the 656 surface has every
conic real and drawable, the real record. Real forms here are those induced by projective maps; the 704 surface's real
model is untested. The dashed line is Degtyarev's ceiling of 800 conics on a smooth quartic, reached by the Mukai
quartic (800 in our counter's calibration run).

**Alt text.** Horizontal bar chart. For the 656, 664, 704, 736, 660 and 640 surfaces a blue bar gives the exact number
of conics. An orange bar below gives the most real conics with real points found: 656 (all of them) for the 656
surface, then 36, 40, 28 and 44 for the 664, 736, 660 and 640 surfaces; the 704 surface is marked "real model
untested". A dashed line at 800 marks the most conics any smooth quartic can hold.

**Sources.**

| element | file | field |
|---|---|---|
| exact counts 656, 664, 704, 736, 660, 640 | `code/656/lattice.out`, `code/664/lattice664.out`, `code/704/lattice704.out`, `code/736/lattice736.out`, `code/660-640/lattice660.out`, `code/660-640/lattice640.out` | `N = ...` and `#{v : v^2 = -2, v.h = 2} = ...` (the script asserts they agree and that the run ended with `LATTICE_DONE`) |
| 656 real conics with real points: all 656 | `code/656/arbcert.out` | `(E) conics: 656`; `(B) ... (all certified > 0)` (all conics real); every `orbit k conic rep/res` line ends in `indefinite` (each real conic has real points); the script asserts all three |
| 664: 36 | `code/664/ballreal.out` | `with real points 12` (structure h1), `with real points 36` (structure h2); largest kept |
| 736: 40 | `code/736/realpic736.out` | `real conics with real points: 10 of 20` (class 1), `40 of 40` (class 2); largest kept |
| 660: 28 | `code/660-640/realpic660.out` | `real conics with real points: 0 of 0`, `0 of 0`, `28 of 32`; largest kept |
| 640: 44 | `code/660-640/realpic640.out` | `16 of 32`, `24 of 32`, `44 of 48`, `16 of 32` (class 5 has no real points); largest kept |
| 704: untested | none | no real-form transcript is shipped (README, "Loose ends") |
| 800 | `scores/score_656count.log` | block `== P2 Mukai`, `vdim (with multiplicity) = 800` |
| "Degtyarev's ceiling", "real forms induced by projective maps" | `README.md` | "Credit" and "Loose ends" |
