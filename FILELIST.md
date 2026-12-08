# FILELIST

Moki & Julio (AI-assisted) · version 1.0

## In plain words

Every file in this package: what it is for, where it came from in the working folder, and whether it was changed on the way ("yes": see PATCHES.md), copied byte for byte ("no"), or written for this release ("new").

303 files.

| file | purpose | source | sanitised |
|---|---|---|---|
| `.zenodo.json` | archive metadata for Zenodo (added after the version 1.0 archive) | new | new |
| `CITATION.cff` | citation metadata | new | new |
| `CORRECTIONS.md` | our corrections and two literature corrections | new | new |
| `FILELIST.md` | this list | new | new |
| `LICENSE` | CC BY 4.0 licence text (copied from the Y56 atlas release, unchanged) | new | new |
| `LICENSE-CODE` | MIT licence, coverage list adapted (MIT text copied from the Y56 atlas release) | new | new |
| `MANIFEST.sha256` | sha256 of every other file | new | new |
| `PAPER.md` | the write-up | new | new |
| `PATCHES.md` | every change made to a copied file | new | new |
| `README.md` | front page | new | new |
| `SCORECARD.md` | the sealed tests as a table, generated from the lab ledger | new | new |
| `SCORECARD.svg` | the same table as a picture, shown on the front page | new | new |
| `TECHNICAL.md` | the previous front page, kept word for word (technical detail) | new | new |
| `brand/doi.svg` | badge image | `new` | new |
| `brand/lab.svg` | badge image | `new` | new |
| `brand/licence.svg` | badge image | `new` | new |
| `figures/CAPTIONS.md` | caption, alt text and data sources of the figure (added after the version 1.0 archive) | new | new |
| `figures/conic-counts.svg` | hero figure: exact conic counts and real conics of the six surfaces (added after the version 1.0 archive) | new | new |
| `figures/make_figures.py` | draws the figure from shipped transcripts (added after the version 1.0 archive) | new | new |
| `bars/AMENDMENT-656-COUNTa.md` | sealed bar (byte-identical to the sealed file) | `AMENDMENT-656-COUNTa.md` | no |
| `bars/BAR-656-COUNT.md` | sealed bar (byte-identical to the sealed file) | `BAR-656-COUNT.md` | no |
| `bars/BAR-656-POINT.md` | sealed bar (byte-identical to the sealed file) | `BAR-656-POINT.md` | yes |
| `bars/BAR-660-640.md` | sealed bar (byte-identical to the sealed file) | `BAR-660-640.md` | no |
| `bars/BAR-664-POINT.md` | sealed bar (byte-identical to the sealed file) | `BAR-664-POINT.md` | no |
| `bars/BAR-704-POINT.md` | sealed bar (byte-identical to the sealed file) | `BAR-704-POINT.md` | no |
| `bars/BAR-736-POINT.md` | sealed bar (byte-identical to the sealed file) | `BAR-736-POINT.md` | no |
| `code/656/arbcert.out` | script | `exactub/arbcert.out` | no |
| `code/656/arbcert.py` | script | `exactub/arbcert.py` | no |
| `code/656/disc.out` | script | `build/runs/disc.out` | no |
| `code/656/disc.sing` | script | `build/disc.sing` | no |
| `code/656/exactpts.gp` | script | `math/exactpts.gp` | no |
| `code/656/exactpts.out` | script | `math/exactpts.out` | no |
| `code/656/fields.gp` | script | `exact/fields.gp` | no |
| `code/656/grp.out` | script | `build/runs/grp.out` | no |
| `code/656/grp_export.gp` | script | `build/grp_export.gp` | no |
| `code/656/grp_id.g` | script | `build/grp_id.g` | no |
| `code/656/iso.py` | script | `referee/iso.py` | no |
| `code/656/lattice.gp` | script | `exactub/lattice.gp` | no |
| `code/656/lattice.out` | script | `exactub/lattice.out` | no |
| `code/656/meet.out` | script | `math/meet.out` | no |
| `code/656/meet.sing` | script | `math/meet.sing` | no |
| `code/656/mksing.py` | script | `exactub/mksing.py` | no |
| `code/656/nl1_check.py` | script | `build/nl1_check.py` | no |
| `code/656/nl_groups.gp` | script | `build/nl_groups.gp` | no |
| `code/656/nl_groups.out` | script | `build/runs/nl_groups.out` | no |
| `code/656/node.gp` | script | `referee/node.gp` | no |
| `code/656/numconics.py` | script | `verify/numconics.py` | no |
| `code/656/realforms.py` | script | `verify/realforms.py` | no |
| `code/656/recog2.gp` | script | `exact/recog2.gp` | no |
| `code/656/recog2_final.out` | script | `exact/recog2_final.out` | no |
| `code/656/replay.out` | script | `exactub/replay.out` | no |
| `code/656/replay.sing` | script | `exactub/replay.sing` | no |
| `code/656/run_gp.sh` | script | `exactub/run_gp.sh` | yes |
| `code/656/run_sing.sh` | script | `exactub/run_sing.sh` | yes |
| `code/656/runs/lead_realcheck_e.out` | transcript | `referee/runs/lead_realcheck_e.out` | no |
| `code/656/runs/smooth.out` | transcript | `referee/runs/smooth.out` | no |
| `code/656/smooth.sing` | script | `referee/smooth.sing` | no |
| `code/656/snf.gp` | script | `referee/snf.gp` | no |
| `code/660-640/discown.gp` | script | `cert660/discown.gp` | no |
| `code/660-640/discown.out` | transcript | `cert660/discown.out` | no |
| `code/660-640/had640.gp` | script | `cert660/had640.gp` | no |
| `code/660-640/had640.out` | transcript | `cert660/had640.out` | no |
| `code/660-640/isocheck640.gp` | script | `cert660/isocheck640.gp` | no |
| `code/660-640/isocheck640.out` | transcript | `cert660/isocheck640.out` | no |
| `code/660-640/isocheck660.gp` | script | `cert660/isocheck660.gp` | no |
| `code/660-640/isocheck660.out` | transcript | `cert660/isocheck660.out` | no |
| `code/660-640/lattice640.gp` | script | `cert660/lattice640.gp` | no |
| `code/660-640/lattice640.out` | transcript | `cert660/lattice640.out` | no |
| `code/660-640/lattice660.gp` | script | `cert660/lattice660.gp` | no |
| `code/660-640/lattice660.out` | transcript | `cert660/lattice660.out` | no |
| `code/660-640/mksing640.gp` | script | `cert660/mksing640.gp` | no |
| `code/660-640/mksing660.gp` | script | `cert660/mksing660.gp` | no |
| `code/660-640/mksingN.gp` | script | `cert660/mksingN.gp` | no |
| `code/660-640/realpic640.gp` | script | `cert660/realpic640.gp` | no |
| `code/660-640/realpic640.out` | transcript | `cert660/realpic640.out` | no |
| `code/660-640/realpic660.gp` | script | `cert660/realpic660.gp` | no |
| `code/660-640/realpic660.out` | transcript | `cert660/realpic660.out` | no |
| `code/660-640/replay640.out` | transcript | `cert660/replay640.out` | no |
| `code/660-640/replay640.sing` | script | `cert660/replay640.sing` | no |
| `code/660-640/replay660.out` | transcript | `cert660/replay660.out` | no |
| `code/660-640/replay660.sing` | script | `cert660/replay660.sing` | no |
| `code/660-640/run_gap.sh` | script | `cert660/run_gap.sh` | yes |
| `code/656/run_gap.sh` | script | copy of `code/660-640/run_gap.sh` (added after the clean-room rebuild) | no |
| `code/660-640/run_gp.sh` | script | `cert660/run_gp.sh` | yes |
| `code/660-640/run_sing.sh` | script | `cert660/run_sing.sh` | yes |
| `code/660-640/sym640.g` | script | `cert660/sym640.g` | no |
| `code/660-640/sym640.out` | transcript | `cert660/sym640.out` | no |
| `code/660-640/sym660.g` | script | `cert660/sym660.g` | no |
| `code/660-640/sym660.out` | transcript | `cert660/sym660.out` | no |
| `code/664/ballcert.out` | script | `cert664/ballcert.out` | no |
| `code/664/ballcert.py` | script | `cert664/ballcert.py` | no |
| `code/664/ballreal.out` | script | `cert664/ballreal.out` | no |
| `code/664/ballreal.py` | script | `cert664/ballreal.py` | no |
| `code/664/compare.gp` | script | `cert664/compare.gp` | no |
| `code/664/compare.out` | script | `cert664/compare.out` | no |
| `code/664/exact.gp` | script | `cert664/exact.gp` | no |
| `code/664/exact.out` | script | `cert664/exact.out` | no |
| `code/664/gramx.gp` | script | `cert664/gramx.gp` | no |
| `code/664/group.out` | script | `cert664/group.out` | no |
| `code/664/group.py` | script | `cert664/group.py` | no |
| `code/664/lattice664.gp` | script | `cert664/lattice664.gp` | no |
| `code/664/lattice664.out` | script | `cert664/lattice664.out` | no |
| `code/664/mknl.sing` | script | `r664/mknl.sing` | no |
| `code/664/mksing664.py` | script | `cert664/mksing664.py` | no |
| `code/664/realpic.gp` | script | `cert664/realpic.gp` | no |
| `code/664/realpic.out` | script | `cert664/realpic.out` | no |
| `code/664/replay664.out` | script | `cert664/replay664.out` | no |
| `code/664/replay664.sing` | script | `cert664/replay664.sing` | no |
| `code/664/run_exact_all.gp` | script | `cert664/run_exact_all.gp` | no |
| `code/664/run_gp.sh` | script | `cert664/run_gp.sh` | yes |
| `code/664/run_sing.sh` | script | `cert664/run_sing.sh` | yes |
| `code/664/sing1.sing` | script | `r664/sing1.sing` | no |
| `code/704/bb.gp` | script | `cert704/bb.gp` | no |
| `code/704/bbext.gp` | script | `cert704/bbext.gp` | no |
| `code/704/degtgram.gp` | script | `cert704/degtgram.gp` | no |
| `code/704/disc704.gp` | script | `cert704/disc704.gp` | no |
| `code/704/eform.gp` | script | `cert704/eform.gp` | no |
| `code/704/eform.out` | script | `cert704/eform.out` | no |
| `code/704/fields704.gp` | script | `cert704/fields704.gp` | no |
| `code/704/geo704.g` | script | `cert704/geo704.g` | no |
| `code/704/geo704.gp` | script | `cert704/geo704.gp` | no |
| `code/704/geo704.out` | transcript | `cert704/geo704.out` | no |
| `code/704/gram704.gp` | script | `cert704/gram704.gp` | no |
| `code/704/gram704.out` | script | `cert704/gram704.out` | no |
| `code/704/hit704.gp` | script | `cert704/hit704.gp` | no |
| `code/704/iso.py` | script | `cert704/iso.py` | no |
| `code/704/isocheck.gp` | script | `cert704/isocheck.gp` | no |
| `code/704/lattice704.gp` | script | `cert704/lattice704.gp` | no |
| `code/704/lattice704.out` | script | `cert704/lattice704.out` | no |
| `code/704/mksing704.gp` | script | `cert704/mksing704.gp` | no |
| `code/704/recog704.gp` | script | `cert704/recog704.gp` | no |
| `code/704/recog704.out` | script | `cert704/recog704.out` | no |
| `code/704/replay704.out` | script | `cert704/replay704.out` | no |
| `code/704/replay704.sing` | script | `cert704/replay704.sing` | no |
| `code/704/run3.gp` | script | `cert704/run3.gp` | no |
| `code/704/run_gap.sh` | script | `cert704/run_gap.sh` | yes |
| `code/704/run_gp.sh` | script | `cert704/run_gp.sh` | yes |
| `code/704/run_sing.sh` | script | `cert704/run_sing.sh` | yes |
| `code/704/smooth704.out` | script | `cert704/smooth704.out` | no |
| `code/704/smooth704.sing` | script | `cert704/smooth704.sing` | no |
| `code/704/sym704.g` | script | `cert704/sym704.g` | no |
| `code/704/sym704.gp` | script | `cert704/sym704.gp` | no |
| `code/704/sym704.out` | script | `cert704/sym704.out` | no |
| `code/704/sym704gap.g` | script | `cert704/sym704gap.g` | no |
| `code/704/sym704gap.out` | script | `cert704/sym704gap.out` | no |
| `code/736/degtgram736b.gp` | script | `cert736/degtgram736b.gp` | no |
| `code/736/degtgram736b.out` | script | `cert736/degtgram736b.out` | no |
| `code/736/disc736.gp` | script | `cert736/disc736.gp` | no |
| `code/736/gram736.gp` | script | `cert736/gram736.gp` | no |
| `code/736/gram736.out` | script | `cert736/gram736.out` | no |
| `code/736/gramfix736.gp` | script | `cert736/gramfix736.gp` | no |
| `code/736/gramfix736.out` | script | `cert736/gramfix736.out` | no |
| `code/736/grp736.gp` | script | `cert736/grp736.gp` | no |
| `code/736/isocheck736.gp` | script | `cert736/isocheck736.gp` | no |
| `code/736/isocheck736.out` | script | `cert736/isocheck736.out` | no |
| `code/736/lattice736.gp` | script | `cert736/lattice736.gp` | no |
| `code/736/lattice736.out` | script | `cert736/lattice736.out` | no |
| `code/736/mksing736.gp` | script | `cert736/mksing736.gp` | no |
| `code/736/realpic736.gp` | script | `cert736/realpic736.gp` | no |
| `code/736/realpic736.out` | script | `cert736/realpic736.out` | no |
| `code/736/recog736.gp` | script | `cert736/recog736.gp` | no |
| `code/736/recog736.out` | script | `cert736/recog736.out` | no |
| `code/736/replay736.out` | script | `cert736/replay736.out` | no |
| `code/736/replay736.sing` | script | `cert736/replay736.sing` | no |
| `code/736/rho.py` | script | `r736/rho.py` | no |
| `code/736/run_gap.sh` | script | `cert736/run_gap.sh` | yes |
| `code/736/run_gp.sh` | script | `cert736/run_gp.sh` | yes |
| `code/736/run_sing.sh` | script | `cert736/run_sing.sh` | yes |
| `code/736/smooth736.out` | script | `r736/smooth736.out` | no |
| `code/736/smooth736.sing` | script | `r736/smooth736.sing` | no |
| `code/736/sym736.g` | script | `cert736/sym736.g` | no |
| `code/736/sym736.out` | script | `cert736/sym736.out` | no |
| `code/README.md` | exact re-check commands | new | new |
| `code/counter/conic_count.py` | script | `build/conic_count.py` | no |
| `code/counter/conics_through_P.py` | script | `build/conics_through_P.py` | no |
| `code/counter/count_pipeline.sh` | script | `build/count_pipeline.sh` | yes |
| `code/counter/msout_info.py` | script | `build/msout_info.py` | no |
| `code/counter/ppt/ppt_batch1.log` | script | `familymap/runs/ppt_batch1.log` | yes |
| `code/counter/ppt/ppt_batch2.log` | script | `familymap/runs/ppt_batch2.log` | yes |
| `code/counter/ppt/ppt_members.py` | script | `familymap/ppt_members.py` | yes |
| `code/counter/referee/mk.sh` | script | `referee/mk.sh` | no |
| `code/counter/referee/rcount.sing` | script | `referee/rcount.sing` | no |
| `code/counter/referee/run.sh` | script | `referee/run.sh` | yes |
| `code/counter/referee/runs/gen_p20021_s1.out` | transcript | `referee/runs/gen_p20021_s1.out` | no |
| `code/counter/referee/runs/gen_p20021_s1.sing` | transcript | `referee/runs/gen_p20021_s1.sing` | no |
| `code/counter/referee/runs/lead640_G3.out` | transcript | `referee/runs/lead640_G3.out` | no |
| `code/counter/referee/runs/lead640_G3.sing` | transcript | `referee/runs/lead640_G3.sing` | no |
| `code/counter/referee/runs/lead640_G4.out` | transcript | `referee/runs/lead640_G4.out` | no |
| `code/counter/referee/runs/lead640_G4.sing` | transcript | `referee/runs/lead640_G4.sing` | no |
| `code/counter/referee/runs/lead660_G1.out` | transcript | `referee/runs/lead660_G1.out` | no |
| `code/counter/referee/runs/lead660_G1.sing` | transcript | `referee/runs/lead660_G1.sing` | no |
| `code/counter/referee/runs/lead660_G2.out` | transcript | `referee/runs/lead660_G2.out` | no |
| `code/counter/referee/runs/lead660_G2.sing` | transcript | `referee/runs/lead660_G2.sing` | no |
| `code/counter/referee/runs/lead660_G5.out` | transcript | `referee/runs/lead660_G5.out` | no |
| `code/counter/referee/runs/lead660_G5.sing` | transcript | `referee/runs/lead660_G5.sing` | no |
| `code/counter/referee/runs/lead664_R1.out` | transcript | `referee/runs/lead664_R1.out` | no |
| `code/counter/referee/runs/lead664_R1.sing` | transcript | `referee/runs/lead664_R1.sing` | no |
| `code/counter/referee/runs/lead664_R3.out` | transcript | `referee/runs/lead664_R3.out` | no |
| `code/counter/referee/runs/lead664_R3.sing` | transcript | `referee/runs/lead664_R3.sing` | no |
| `code/counter/referee/runs/lead704_V1.out` | transcript | `referee/runs/lead704_V1.out` | no |
| `code/counter/referee/runs/lead704_V1.sing` | transcript | `referee/runs/lead704_V1.sing` | no |
| `code/counter/referee/runs/lead736_D1.out` | transcript | `referee/runs/lead736_D1.out` | no |
| `code/counter/referee/runs/lead736_D1.sing` | transcript | `referee/runs/lead736_D1.sing` | no |
| `code/counter/referee/runs/lead736_D2.out` | transcript | `referee/runs/lead736_D2.out` | no |
| `code/counter/referee/runs/lead736_D2.sing` | transcript | `referee/runs/lead736_D2.sing` | no |
| `code/counter/referee/runs/lead736_D3.out` | transcript | `referee/runs/lead736_D3.out` | no |
| `code/counter/referee/runs/lead736_D3.sing` | transcript | `referee/runs/lead736_D3.sing` | no |
| `code/counter/referee/runs/mukai_p20021_s12.out` | transcript | `referee/runs/mukai_p20021_s12.out` | no |
| `code/counter/referee/runs/mukai_p20021_s12.sing` | transcript | `referee/runs/mukai_p20021_s12.sing` | no |
| `code/counter/referee/runs/tgt_p20021_r1_s11.out` | transcript | `referee/runs/tgt_p20021_r1_s11.out` | no |
| `code/counter/referee/runs/tgt_p20021_r1_s11.sing` | transcript | `referee/runs/tgt_p20021_r1_s11.sing` | no |
| `code/counter/referee/runs/tgt_p20029_s21.out` | transcript | `referee/runs/tgt_p20029_s21.out` | no |
| `code/counter/referee/runs/tgt_p20029_s21.sing` | transcript | `referee/runs/tgt_p20029_s21.sing` | no |
| `code/counter/run_ms.sh` | script | `build/run_ms.sh` | yes |
| `code/counter/run_msg.sh` | script | `build/run_msg.sh` | yes |
| `code/counter/variants/abcde_diag/conic_count.py` | script | `r736/conic_count.py` | no |
| `code/counter/variants/efam/conic_count_f.py` | script | `familymap/conic_count_f.py` | no |
| `code/counter/variants/s5_dwork/conic_count.py` | script | `r660/conic_count.py` | no |
| `code/counter/vdim_lead.py` | script | `build/vdim_lead.py` | no |
| `code/decoder/c656.py` | script | `design/probe/c656.py` | no |
| `code/decoder/c736.py` | script | `r736/c736.py` | no |
| `code/decoder/decode514.py` | script | `referee/decode514.py` | no |
| `code/family/curves.gp` | script | `familymap/curves.gp` | no |
| `code/family/genus.gp` | script | `familymap/genus.gp` | no |
| `code/family/meet2.gp` | script | `familymap/meet2.gp` | no |
| `code/family/meet2.out` | script | `familymap/runs/meet2.out` | no |
| `code/lean/Conic656Disc.lean` | script | `LEAN/k3lean/Conic656Disc.lean` | no |
| `code/lean/Conic656DiscControl.lean` | script | `LEAN/k3lean/Conic656DiscControl.lean` | no |
| `code/lean/K2.txt` | script | `lean656/K2.txt` | no |
| `code/lean/S20.txt` | script | `lean656/S20.txt` | no |
| `code/lean/dump.gp` | script | `lean656/dump.gp` | yes |
| `code/lean/h.txt` | script | `lean656/h.txt` | no |
| `code/lean/lean-toolchain` | script | `LEAN/k3lean/lean-toolchain` | no |
| `code/lean/mklean.py` | script | `lean656/mklean.py` | no |
| `code/mirror/disc.out` | script | `mirror/runs/disc.out` | no |
| `code/mirror/disc.sing` | script | `mirror/disc.sing` | no |
| `code/mirror/iso.gp` | script | `mirror/iso.gp` | yes |
| `code/mirror/iso.out` | script | `mirror/runs/iso.out` | no |
| `code/mirror/m1.gp` | script | `mirror/m1.gp` | yes |
| `code/mirror/m1.out` | script | `mirror/runs/m1.out` | no |
| `code/mirror/run_gp.sh` | script | `mirror/run_gp.sh` | yes |
| `code/mirror/run_sing.sh` | script | `mirror/run_sing.sh` | yes |
| `code/stage.sh` | copies data files next to the scripts that read them | new | new |
| `data/640/exact640.gp` | data | `cert660/exact640.gp` | no |
| `data/640/gd640.gp` | data | `cert660/gd640.gp` | no |
| `data/640/gram640_cert.gp` | data | `cert660/gram640_cert.gp` | no |
| `data/640/iso640_perm.gp` | data | `cert660/iso640_perm.gp` | no |
| `data/656/conics656.json` | data | `design/probe/conics656.json` | no |
| `data/656/conics_cert.json` | data | `exactub/conics_cert.json` | no |
| `data/656/dec_s1_gram.gp` | data | `referee/runs/dec_s1_gram.gp` | no |
| `data/656/exact_conics.txt` | data | `exact/exact_conics.txt` | no |
| `data/656/fam_minus_gram.gp` | data | `verify/runs/fam_minus_gram.gp` | no |
| `data/656/gram_cert.gp` | data | `exactub/gram_cert.gp` | no |
| `data/656/ns656.gp` | data | `design/probe/ns656.gp` | no |
| `data/656/perm_dec1_to_famminus.npy` | data | `referee/runs/perm_dec1_to_famminus.npy` | no |
| `data/656/valsE400.gp` | data | `exact/valsE400.gp` | no |
| `data/660/exact660.gp` | data | `cert660/exact660.gp` | no |
| `data/660/gd660.gp` | data | `cert660/gd660.gp` | no |
| `data/660/gram660_cert.gp` | data | `cert660/gram660_cert.gp` | no |
| `data/660/iso660_perm.gp` | data | `cert660/iso660_perm.gp` | no |
| `data/664/conics5.13.json` | data | `r664/conics5.13.json` | no |
| `data/664/conics664.gp` | data | `r664/conics664.gp` | no |
| `data/664/conics_exact.txt` | data | `cert664/conics_exact.txt` | no |
| `data/664/gram_exact.gp` | data | `cert664/gram_exact.gp` | no |
| `data/664/hipol.gp` | data | `cert664/hipol.gp` | no |
| `data/664/lat664.gp` | data | `r664/lat664.gp` | no |
| `data/664/ns660.gp` | data | `r664/ns660.gp` | no |
| `data/664/planes_exact.txt` | data | `cert664/planes_exact.txt` | no |
| `data/664/realconics_h1.txt` | data | `cert664/realconics_h1.txt` | no |
| `data/664/realconics_h2.txt` | data | `cert664/realconics_h2.txt` | no |
| `data/664/realstructs.json` | data | `cert664/realstructs.json` | no |
| `data/664/reps_exact.txt` | data | `cert664/reps_exact.txt` | no |
| `data/704/degt704.gp` | data | `cert704/degt704.gp` | no |
| `data/704/exact704.gp` | data | `cert704/exact704.gp` | no |
| `data/704/gd704.gp` | data | `cert704/gd704.gp` | no |
| `data/704/gram704_cert.gp` | data | `cert704/gram704_cert.gp` | no |
| `data/704/iso704_perm.gp` | data | `cert704/iso704_perm.gp` | no |
| `data/704/vals.gp` | data | `cert704/vals.gp` | no |
| `data/736/conics5.10.json` | data | `r736/conics5.10.json` | no |
| `data/736/exact736.gp` | data | `cert736/exact736.gp` | no |
| `data/736/gd736.gp` | data | `cert736/gd736.gp` | no |
| `data/736/gram736_cert.gp` | data | `cert736/gram736_cert.gp` | no |
| `data/736/gram736_raw.gp` | data | `cert736/runs/gram736_raw.gp` | no |
| `data/736/iso736_perm.gp` | data | `cert736/iso736_perm.gp` | no |
| `data/736/ns736.gp` | data | `r736/ns736.gp` | no |
| `data/736/vals.gp` | data | `cert736/vals.gp` | no |
| `data/README.md` | what each data file is | new | new |
| `data/family/nsgen.gp` | data | `familymap/runs/nsgen.gp` | no |
| `data/family/tgen.gp` | data | `familymap/runs/tgen.gp` | no |
| `paper.pdf` | the paper typeset as a PDF (title page, maths, figures); made from the Markdown by tools/make_pdf.py | new | new |
| `references/PRIOR-ART-660-640.md` | document | `gate/PRIOR-ART-660-640.md` | yes |
| `references/PRIOR-ART-656-EQ.md` | prior-art report | `gate/PRIOR-ART-656-EQ.md` | yes |
| `references/PRIOR-ART-664-704.md` | prior-art report | `gate/PRIOR-ART-664-704.md` | yes |
| `references/PRIOR-ART-736-QM.md` | prior-art report | `gate/PRIOR-ART-736-QM.md` | yes |
| `scores/score_656count.log` | scoring log of a sealed test | `build/runs/score_656count.log` | no |
| `scores/score_656point.log` | scoring log of a sealed test | `build/runs/score_656point.log` | no |
| `scores/score_664.log` | scoring log of a sealed test | `r664/runs/score_664.log` | no |
| `scores/score_704.log` | scoring log of a sealed test | `familymap/runs/score_704.log` | no |
| `scores/score_736.log` | scoring log of a sealed test | `r736/runs/score_736.log` | no |
| `scores/score_660_640.log` | scoring log of a sealed test | `r660/runs/score_660_640.log` | no |
| `scores/score_664.sh` | scoring script of a sealed test | `score_664.sh` | no |
| `scores/score_704.sh` | scoring script of a sealed test | `score_704.sh` | no |
| `scores/score_736.sh` | scoring script of a sealed test | `score_736.sh` | no |
| `scores/score_660_640.sh` | scoring script of a sealed test | `score_660_640.sh` | no |
| `tools/make_pdf.py` | typesets the paper as paper.pdf (Markdown, KaTeX, print to PDF) | new | new |

Written with AI assistance.
