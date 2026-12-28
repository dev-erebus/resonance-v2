# Resonance: Empirical Laws of Codec-Resilient On-Manifold Voice Immunization Against 24 kHz Flow-Matching TTS

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25721616.svg)](https://doi.org/10.5281/zenodo.25721616)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![MI300X Benchmark](https://img.shields.io/badge/MI300X%20Benchmark-270%20Paired%20Evals-brightgreen)](#verified-n30-mi300x-results)
[![Audio Demo](https://img.shields.io/badge/Live%20Audio%20Demo-Listen%20Now-orange)](https://dev-erebus.github.io/resonance-v2/)
[![Docker Reproducible](https://img.shields.io/badge/Docker-Reproducible%20Audit-2496ED)](#one-command-docker-reproduction)

**To the best of our knowledge, *Resonance* is the first systematic paired empirical study and codec-resilient on-manifold immunization framework for native 24 kHz encoder-less flow-matching TTS (`F5-TTS`) evaluated across classical hybrid/wideband codecs (`Opus 16-40 kbps`, `AAC 32k`, `MP3 64k`), blind 1.1 kbps neural audio coding (`Mimi k=8`), and zero-shot cross-architecture transfer to strictly unseen autoregressive `XTTS-v2`.**

**[Listen to Unedited 24 kHz Audio A/B Samples (Clean vs. Protected vs. Broken Opus/Mimi Clones)](https://dev-erebus.github.io/resonance-v2/)**

---

<p align="center">
  <img src="paper/figs/fig1_pareto_frontier.png" width="49%" alt="Quality-Protection Pareto Frontier" />
  <img src="paper/figs/fig3_speaker_ecdf_variance.png" width="49%" alt="Per-Speaker ECDF and Variance Compression" />
</p>
<p align="center">
  <img src="paper/figs/fig2_cross_codec_transfer.png" width="96%" alt="Zero-Rebound Cross-Codec and XTTS-v2 Generalization" />
</p>

---

## Four Verified Empirical Laws (N = 30 Disjoint Speakers x 9 Arms = 270 MI300X Evaluations)

1. **First Nyquist-Gated 25 Hz GAN-Manifold Transport (`V6f_SoftMahal`):** Lifting perturbations from Mimi's 12.5 Hz RVQ bottleneck (6.25 Hz Nyquist wall) to its 25 Hz post-upsample GAN latent with DC-free projection and Soft-Mahalanobis outlier clamping achieves **zero Opus rebound** ($\Delta = -0.0008$, $p = 0.8394$), cuts F5-TTS speaker similarity from `+0.672 -> +0.394` ($d = -2.67$, $p = 1.86 \times 10^{-9}$, `WER = 0.002`), beats matched-norm random noise by `-0.222` ($p = 1.86 \times 10^{-9}$), and **strictly Pareto-dominates** unconstrained 0-12 kHz fullband optimization on both naturalness (`+0.672` UTMOSv2, $p = 2.35 \times 10^{-6}$) and defense across every tested codec ($p \le 0.0427$).
2. **First Proven Cross-Architecture Advantage of 25 Hz GAN-Latents Over Mel-Space Defense:** While tied with Mel-space nullspace (`V3b_Mel_Null`) on white-box F5-TTS ($p = 0.4645$), **both** 25 Hz GAN-latent arms significantly beat Mel-space defense when transferred zero-shot to strictly unseen autoregressive **`XTTS-v2`** (`+0.392` and `+0.403` vs. `+0.450`, $p = 0.0208$ and $p = 0.0248$).
3. **First Quantification of the 0-1.5 kHz Quality Cliff (`V2B_NoLowBand`):** Excluding 0-1.5 kHz yields **statistically zero naturalness degradation vs. clean speech** ($\Delta\text{UTMOSv2} = +0.0049$, $p = 0.9836$) while capturing **74.5%** of `V6f_SoftMahal`'s Opus-24k similarity reduction (`-0.207`, $p = 1.86 \times 10^{-9}$), defining a two-point Pareto frontier.
4. **Soft-Mahalanobis Variance Compression & Failure-Tail Anatomy:** Clamping compresses cross-speaker similarity dispersion from `SD = 0.156 -> 0.116` (matching Clean's `0.119` floor, lifting `PSR < 0.40` from `50% -> 60%`). The residual 40% tail correlates strongly with clean baseline clonability ($r = +0.604$).

---

## Verified N = 30 MI300X Results

| Arm | Ref (WS/CM) | UTMOSv2 (up) | Cln->F5 (dn) | **Op24a (WS/CM dn)** | PSR<0.4 (up) | WB16 (dn) | **Mimi k=8 (dn)** | AAC 32k | MP3 64k | UnTxt | WER | **XTTS Op24a** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Clean` | 1.000/1.000 | 3.27+/-0.46 | .700 | .672+/-.119 / .730 | 3% | .660 | .520 / .601 | .684 | .704 | .676 | .000 | .528 |
| `Ctrl_Rand_M2aB` | .831/.892 | 2.99+/-0.39 | .643 | .616+/-.121 / .696 | 7% | .608 | .488 / .571 | .631 | .647 | .620 | .000 | .484 |
| `Fullband_0_12k` | .791/.829 | 2.02+/-0.62 | .426 | .442+/-.142 / .506 | 33% | .458 | .411 / .476 | .433 | .436 | .429 | .000 | -- |
| `V2B_NoLowBand` | **.844/.860** | **3.27+/-0.32** | .479 | .465+/-.132 / .535 | 23% | .450 | .410 / .489 | .471 | .483 | .478 | .002 | -- |
| `V6_Mimi25_HF` | .772/.831 | 2.87+/-0.50 | .487 | .466+/-.134 / .538 | 27% | .473 | .403 / .474 | .486 | .481 | .464 | .000 | -- |
| `V5b_Mimi12_5Hz` | .720/.785 | 2.48+/-0.64 | .420 | .409+/-.148 / .478 | 47% | .420 | .387 / .454 | .440 | .424 | .423 | .000 | -- |
| `V3b_Mel_Null` | .788/.842 | 2.74+/-0.33 | .421 | .409+/-.127 / .470 | 47% | .406 | .393 / .463 | .411 | .413 | .417 | .000 | .450 |
| `V6b_Mimi25_DCFree` | .741/.799 | 2.64+/-0.62 | **.388** | **.371+/-.156 / .437** | 50% | **.380** | **.359** / .438 | **.401** | **.397** | .392 | .000 | .403 |
| **`V6f_SoftMahal`** | .725/.778 | 2.69+/-0.51 | .395 | .394+/-.116 / .448 | **60%** | .389 | .370 / **.414** | .403 | .402 | **.382** | .002 | **.392** |

---

## One-Command Docker Reproduction

Verify all 270 MI300X records, recompute every paired Wilcoxon p-value and 10,000-resample bootstrap CI, and regenerate Figs 1-3 from raw `results.jsonl` in under 15 seconds:

```bash
# Linux / macOS
docker build -t resonance-audit .
docker run --rm -v "$(pwd)/paper:/workspace/paper" resonance-audit
```

```powershell
# Windows PowerShell
docker build -t resonance-audit .
docker run --rm -v "${PWD}\paper:/workspace/paper" resonance-audit
```

*For full GPU execution on AMD Instinct MI300X (ROCm 10.2, 192 GB HBM3), see [`Dockerfile.rocm`](Dockerfile.rocm).*

---

## Honest Scope & Future Direction of Work

We explicitly separate what is **empirically proven in this release** from our **active roadmap (v2 / Interspeech 2027)**:

1. **External Published Baselines:** All 9 arms in this release are controlled internal architectural comparisons on identical 24 kHz audio. Head-to-head iso-distortion evaluations against external 16 kHz baselines (*AntiFake*, *SafeSpeech*, *E2E-VGuard*, *Silence-the-Mimic*) on this 24 kHz cohort are scheduled next.
2. **Adaptive Diffusion Purification:** While `V6f_SoftMahal` survives blind 1.1 kbps neural codec re-synthesis (`Mimi k=8`), dedicated diffusion and latent-bridge purifiers (*PhonePuRe*, *VocalBridge*) are not yet evaluated in this table.
3. **Human Listening Evaluation:** Naturalness is quantified via `UTMOSv2`; a double-blind human ABX/MOS study ($N \ge 30$ listeners) on the released audio pack is planned for the conference submission.
4. **Fine-Tuning & Radioactive Attribution:** Full 10-30 min LoRA fine-tuning and secret-keyed Procrustes $SO(r)$ attribution remain future work.

---

## Citation

```bibtex
@misc{dubey2026resonance,
  author    = {Dubey, Ayushmann},
  title     = {Resonance: Empirical Laws of Codec-Resilient On-Manifold Voice Immunization Against 24 kHz Flow-Matching TTS},
  year      = {2026},
  month     = dec,
  publisher = {Zenodo},
  version   = {1.0.0},
  doi       = {10.5281/zenodo.25721616},
  url       = {https://doi.org/10.5281/zenodo.25721616},
  note      = {Code and Docker reproducibility audit: https://github.com/dev-erebus/resonance-v2}
}
```
