# Scorecard

| Test | Verdict | Measured | Sealed |
|---|---|---|---|
| 656-COUNT: conic counter calibration before Phase C<br>↳ amended: P5 slimgb; repaired counter; fresh scoring points `ba6da1440e` | 🟢 HOLD<br>🟢 P1 🟢 P2 🟢 P3 🟢 P4 🟢 P5 | P1 random 0 (leading ideal 1; -P0 no solutions); P2 Mukai 800 (vdim 800 = distin | 2026-11-20 `d9712307b9` |
| 656-POINT: triple point carries 656 conics | 🔴 FAILED<br>🟢 Q1 🟢 Q2 🔴 Q3 | Q1 HOLD: triple point 9t^3+48t^2+125t+122=0, E=(1688-1140t-1044t^2)/361 carries  | 2026-11-21 `5ab888ffae` |
| 664-POINT: 664 candidate, independent + own counters, fresh primes | 🟢 HOLD<br>🟢 R1 🟢 R2 🟢 R3 🟢 R4 🟢 R5 | R1 referee Singular counter p 20023: vdim 664, DISTINCT 664; R2 our counter p 20 | 2026-11-21 `e891e02e23` |
| 704-POINT: 704 point of the Goursat family | 🟢 HOLD<br>🟢 V1 🟢 V2 🟢 V3 | V1 referee counter p 20101: vdim 704, DISTINCT 704; V2 our counter p 20113: 704; | 2026-11-21 `987d51a5a6` |
| 736-POINT: rational 736 candidate, independent counter | 🟢 HOLD<br>🟢 D1 🟢 D2 🟢 D3 | D1 referee counter p 20201: vdim 736, DISTINCT 736; D2 p 20219: 736; D3 control  | 2026-11-21 `e04e3c3432` |
| 660-640: rational 660 and 640 candidates, independent counter | 🟢 HOLD<br>🟢 G1 🟢 G2 🟢 G3 🟢 G4 🟢 G5 | G1 F660 p 20231: vdim 660, DISTINCT 660; G2 p 20233: 660; G3 F640 p 20231: vdim  | 2026-11-21 `4baad3e0e3` |

5 HOLD · 1 FAILED · 0 VOID · 0 open. Every row was sealed (hashed) before its run; FAILED rows are results, not deletions. Verify: `python lab.py verify`.
