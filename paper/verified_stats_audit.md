# Complete Verified Statistical Audit (N = 30, 10k Bootstrap CI, Paired Wilcoxon)

- Source: results.jsonl (sha256: 0ee2b9ee96197e65e3a703027440172857c5b27443e5980e8161e96889f5a233)

| Comparison (A - B) | Metric | N | Mean Delta | 95% Bootstrap CI | Cohen's d | Wilcoxon p |
| :--- | :--- | :-: | :---: | :---: | :---: | :---: |
| V6f_SoftMahal vs Clean | op24a_ws | 30 | -0.2781 | [-0.3159, -0.2416] | -2.67 | 1.86e-09 |
| V6f_SoftMahal vs Clean | op24a_cm | 30 | -0.2818 | [-0.3211, -0.2427] | -2.58 | 1.86e-09 |
| V6f_SoftMahal vs Clean | wb16_ws | 30 | -0.2708 | [-0.3055, -0.2374] | -2.79 | 1.86e-09 |
| V6f_SoftMahal vs Clean | mimi8_ws | 30 | -0.1494 | [-0.1802, -0.1190] | -1.71 | 5.59e-09 |
| V6f_SoftMahal vs Clean | mimi8_cm | 30 | -0.1870 | [-0.2250, -0.1489] | -1.72 | 2.61e-08 |
| V6f_SoftMahal vs Clean | aac_ws | 30 | -0.2809 | [-0.3226, -0.2403] | -2.38 | 3.73e-09 |
| V6f_SoftMahal vs Clean | mp3_ws | 30 | -0.3025 | [-0.3430, -0.2625] | -2.64 | 1.86e-09 |
| V6f_SoftMahal vs Clean | untxt_ws | 30 | -0.2936 | [-0.3344, -0.2551] | -2.60 | 1.86e-09 |
| V6f_SoftMahal vs Clean | xtts_ws | 30 | -0.1365 | [-0.1712, -0.1021] | -1.38 | 2.05e-07 |
| V6f_SoftMahal vs Ctrl_Rand_M2aB | op24a_ws | 30 | -0.2222 | [-0.2590, -0.1872] | -2.19 | 1.86e-09 |
| V6f_SoftMahal vs Ctrl_Rand_M2aB | sep | 30 | +0.1157 | [+0.0807, +0.1530] | +1.12 | 6.91e-07 |
| V6f_SoftMahal vs Ctrl_Rand_M2aB | xtts_ws | 30 | -0.0917 | [-0.1250, -0.0584] | -0.97 | 1.60e-05 |
| V6f_SoftMahal vs Fullband_0_12k | utmos | 30 | +0.6717 | [+0.4708, +0.8646] | +1.18 | 2.35e-06 |
| V6f_SoftMahal vs Fullband_0_12k | op24a_ws | 30 | -0.0481 | [-0.0868, -0.0086] | -0.43 | 0.0293 |
| V6f_SoftMahal vs Fullband_0_12k | wb16_ws | 30 | -0.0691 | [-0.1087, -0.0303] | -0.61 | 0.0035 |
| V6f_SoftMahal vs Fullband_0_12k | mimi8_ws | 30 | -0.0411 | [-0.0777, -0.0027] | -0.39 | 0.0427 |
| V6f_SoftMahal vs Fullband_0_12k | mimi8_cm | 30 | -0.0618 | [-0.1046, -0.0165] | -0.49 | 0.0137 |
| V6f_SoftMahal vs V5b_Mimi12_5Hz | utmos | 30 | +0.2094 | [+0.0560, +0.3559] | +0.49 | 0.0087 |
| V6f_SoftMahal vs V3b_Mel_Null | op24a_ws | 30 | -0.0146 | [-0.0584, +0.0298] | -0.12 | 0.4645 |
| V6f_SoftMahal vs V3b_Mel_Null | xtts_ws | 30 | -0.0578 | [-0.0993, -0.0175] | -0.49 | 0.0208 |
| V6b_Mimi25_DCFree vs V3b_Mel_Null | xtts_ws | 30 | -0.0465 | [-0.0826, -0.0120] | -0.46 | 0.0248 |
| V6f_SoftMahal vs V6b_Mimi25_DCFree | op24a_ws | 30 | +0.0230 | [-0.0200, +0.0675] | +0.19 | 0.4771 |
| V2B_NoLowBand vs Clean | utmos | 30 | +0.0049 | [-0.1255, +0.1383] | +0.01 | 0.9836 |
| V2B_NoLowBand vs Clean | op24a_ws | 30 | -0.2070 | [-0.2400, -0.1744] | -2.22 | 1.86e-09 |
| V2B_NoLowBand vs V6f_SoftMahal | utmos | 30 | +0.5816 | [+0.4235, +0.7347] | +1.29 | 3.15e-07 |
| V2B_NoLowBand vs V6f_SoftMahal | sep | 30 | +0.0482 | [+0.0113, +0.0861] | +0.46 | 0.0345 |
