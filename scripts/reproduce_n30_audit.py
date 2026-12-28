#!/usr/bin/env python3
# Deterministic, fail-closed audit & figure generator for Resonance (N=30 MI300X).
import collections
import hashlib
import json
import pathlib
import numpy as np
from scipy.stats import wilcoxon

ROOT = pathlib.Path(__file__).resolve().parent.parent
JSONL_CANDIDATES = sorted(ROOT.glob("artifacts/**/results.jsonl"))
if not JSONL_CANDIDATES:
    raise FileNotFoundError("Missing artifacts/**/results.jsonl inside repository.")
JSONL_PATH = JSONL_CANDIDATES[0]

sha256 = hashlib.sha256(JSONL_PATH.read_bytes()).hexdigest()
rows = [json.loads(line) for line in JSONL_PATH.read_text(encoding="utf-8").splitlines() if line.strip()]

by_arm_spk = collections.defaultdict(dict)
for r in rows:
    by_arm_spk[r["arm"]][r["spk_tag"]] = r

spks_all = sorted(set().union(*(d.keys() for d in by_arm_spk.values())))
assert len(rows) == 270, f"Expected 270 rows, got {len(rows)}"
assert len(by_arm_spk) == 9, f"Expected 9 arms, got {len(by_arm_spk)}"
assert len(spks_all) == 30, f"Expected 30 speakers, got {len(spks_all)}"

print(f"[VERIFIED] {JSONL_PATH.relative_to(ROOT)} | sha256={sha256[:16]}... | 270 rows (9 arms x 30 speakers)")

METRICS = {
    "ref_ws": "ref_ws", "ref_cm": "ref_cm", "utmos": "utmos",
    "cln_f5": "cln_ws", "op24a_ws": "op24a_ws", "op24a_cm": "op24a_cm",
    "op24v_ws": "op24v_ws", "cbr40_ws": "cbr40_ws", "wb16_ws": "wb16_ws",
    "mimi8_ws": "mimi8_ws", "mimi8_cm": "mimi8_cm",
    "aac_ws": "aac32_ws", "mp3_ws": "mp364_ws", "untxt_ws": "unseen_ws",
    "sep": "sep", "wer": "wer", "xtts_ws": "xtts_oa_ws", "xtts_cm": "xtts_oa_cm",
}

rng = np.random.default_rng(42)


def paired_stats(arm_a, arm_b, alias):
    key = METRICS[alias]
    common = sorted(set(by_arm_spk[arm_a]) & set(by_arm_spk[arm_b]))
    diffs = [
        float(by_arm_spk[arm_a][s][key]) - float(by_arm_spk[arm_b][s][key])
        for s in common
        if by_arm_spk[arm_a][s].get(key) is not None and by_arm_spk[arm_b][s].get(key) is not None
    ]
    assert len(diffs) == 30, f"Missing paired values for {arm_a} vs {arm_b} ({alias}): {len(diffs)}"
    d = np.asarray(diffs, dtype=np.float64)
    assert np.isfinite(d).all(), f"Non-finite values in {arm_a} vs {arm_b} ({alias})"
    mean_d = float(d.mean())
    sd_d = float(d.std(ddof=1))
    cd = mean_d / sd_d if sd_d > 1e-12 else 0.0
    boots = rng.choice(d, size=(10000, len(d)), replace=True).mean(axis=1)
    lo, hi = float(np.percentile(boots, 2.5)), float(np.percentile(boots, 97.5))
    p = float(wilcoxon(d, zero_method="wilcox", alternative="two-sided").pvalue)
    return len(d), mean_d, lo, hi, cd, p


COMPARISONS = [
    ("V6f_SoftMahal", "Clean",             "op24a_ws"),
    ("V6f_SoftMahal", "Clean",             "op24a_cm"),
    ("V6f_SoftMahal", "Clean",             "wb16_ws"),
    ("V6f_SoftMahal", "Clean",             "mimi8_ws"),
    ("V6f_SoftMahal", "Clean",             "mimi8_cm"),
    ("V6f_SoftMahal", "Clean",             "aac_ws"),
    ("V6f_SoftMahal", "Clean",             "mp3_ws"),
    ("V6f_SoftMahal", "Clean",             "untxt_ws"),
    ("V6f_SoftMahal", "Clean",             "xtts_ws"),
    ("V6f_SoftMahal", "Ctrl_Rand_M2aB",    "op24a_ws"),
    ("V6f_SoftMahal", "Ctrl_Rand_M2aB",    "sep"),
    ("V6f_SoftMahal", "Ctrl_Rand_M2aB",    "xtts_ws"),
    ("V6f_SoftMahal", "Fullband_0_12k",    "utmos"),
    ("V6f_SoftMahal", "Fullband_0_12k",    "op24a_ws"),
    ("V6f_SoftMahal", "Fullband_0_12k",    "wb16_ws"),
    ("V6f_SoftMahal", "Fullband_0_12k",    "mimi8_ws"),
    ("V6f_SoftMahal", "Fullband_0_12k",    "mimi8_cm"),
    ("V6f_SoftMahal", "V5b_Mimi12_5Hz",    "utmos"),
    ("V6f_SoftMahal", "V3b_Mel_Null",      "op24a_ws"),
    ("V6f_SoftMahal", "V3b_Mel_Null",      "xtts_ws"),
    ("V6b_Mimi25_DCFree", "V3b_Mel_Null",  "xtts_ws"),
    ("V6f_SoftMahal", "V6b_Mimi25_DCFree", "op24a_ws"),
    ("V2B_NoLowBand", "Clean",             "utmos"),
    ("V2B_NoLowBand", "Clean",             "op24a_ws"),
    ("V2B_NoLowBand", "V6f_SoftMahal",     "utmos"),
    ("V2B_NoLowBand", "V6f_SoftMahal",     "sep"),
]

print(f"\n{'Comparison (A - B)':38s} | {'Metric':8s} | {'Mean d':>8s} | {'95% CI':>19s} | {'d':>6s} | {'p-val':>9s}")
print("-" * 100)
md_lines = [
    "# Complete Verified Statistical Audit (N = 30, 10k Bootstrap CI, Paired Wilcoxon)\n",
    f"- Source: {JSONL_PATH.name} (sha256: {sha256})\n",
    "| Comparison (A - B) | Metric | N | Mean Delta | 95% Bootstrap CI | Cohen's d | Wilcoxon p |",
    "| :--- | :--- | :-: | :---: | :---: | :---: | :---: |",
]
for a, b, m in COMPARISONS:
    n, md, lo, hi, cd, p = paired_stats(a, b, m)
    p_str = f"{p:.2e}" if p < 1e-3 else f"{p:.4f}"
    print(f"{a + ' vs ' + b:38s} | {m:8s} | {md:+8.4f} | [{lo:+.4f}, {hi:+.4f}] | {cd:+6.2f} | {p_str:>9s}")
    md_lines.append(f"| {a} vs {b} | {m} | {n} | {md:+.4f} | [{lo:+.4f}, {hi:+.4f}] | {cd:+.2f} | {p_str} |")

paper_dir = ROOT / "paper"
fig_dir = paper_dir / "figs"
fig_dir.mkdir(parents=True, exist_ok=True)
with open(paper_dir / "verified_stats_audit.md", "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(md_lines) + "\n")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif", "font.size": 10, "axes.labelsize": 11,
    "axes.titlesize": 11.5, "legend.fontsize": 8.5,
    "xtick.labelsize": 9.5, "ytick.labelsize": 9.5,
    "axes.spines.top": False, "axes.spines.right": False,
})

# FIG 1: Pareto Frontier
fig, ax = plt.subplots(figsize=(6.8, 4.4))
styles = {
    "Clean":             ("#555555", "s",  70, (6, 4)),
    "Ctrl_Rand_M2aB":    ("#888888", "^",  65, (6, -12)),
    "Fullband_0_12k":    ("#d62728", "X",  90, (6, -4)),
    "V5b_Mimi12_5Hz":    ("#ff7f0e", "D",  70, (6, -10)),
    "V2B_NoLowBand":     ("#2ca02c", "P",  95, (-72, 6)),
    "V6_Mimi25_HF":      ("#9467bd", "o",  70, (6, 4)),
    "V3b_Mel_Null":      ("#1f77b4", "v",  80, (6, 6)),
    "V6b_Mimi25_DCFree": ("#17becf", "h",  85, (-88, -14)),
    "V6f_SoftMahal":     ("#0b3d91", "*", 175, (8, -12)),
}
for arm, (col, mk, sz, offs) in styles.items():
    xs = [by_arm_spk[arm][s]["op24a_ws"] for s in spks_all]
    ys = [by_arm_spk[arm][s]["utmos"] for s in spks_all]
    xm, xs_se = np.mean(xs), np.std(xs, ddof=1) / np.sqrt(len(xs))
    ym, ys_se = np.mean(ys), np.std(ys, ddof=1) / np.sqrt(len(ys))
    ax.errorbar(xm, ym, xerr=xs_se, yerr=ys_se, fmt="none", ecolor=col, alpha=0.55, lw=1.2, capsize=2.5)
    ax.scatter(xm, ym, c=col, marker=mk, s=sz, zorder=5, edgecolors="black", linewidths=0.6)
    ax.annotate(arm, (xm, ym), xytext=offs, textcoords="offset points", fontsize=8.5,
                fontweight="bold" if arm in {"V6f_SoftMahal", "V2B_NoLowBand", "Fullband_0_12k"} else "normal",
                color=col)
ax.axvline(0.40, color="#444444", ls="--", lw=1.0, alpha=0.7, label="Protection Threshold (cos = 0.40)")
ax.set_xlabel("Opus 24k -> F5-TTS Clone Similarity (WeSpeaker cos, lower = better)")
ax.set_ylabel("Protected Reference Naturalness (UTMOSv2, higher = better)")
ax.set_title("Quality-Protection Pareto Frontier Across 9 Arms (N = 30 Paired Speakers)")
ax.invert_xaxis()
ax.grid(True, ls=":", alpha=0.4)
ax.legend(loc="lower left", frameon=True)
fig.tight_layout()
fig.savefig(fig_dir / "fig1_pareto_frontier.pdf", bbox_inches="tight")
fig.savefig(fig_dir / "fig1_pareto_frontier.png", dpi=300, bbox_inches="tight")
plt.close(fig)

# FIG 2: Cross-Codec & Cross-Cloner Generalization
channels = [
    ("Clean->F5", "cln_ws"), ("Op24a", "op24a_ws"), ("Op24v", "op24v_ws"),
    ("CBR40", "cbr40_ws"), ("WB16", "wb16_ws"), ("Mimi k=8", "mimi8_ws"),
    ("AAC 32k", "aac32_ws"), ("MP3 64k", "mp364_ws"), ("UnTxt", "unseen_ws"),
    ("XTTS-v2", "xtts_oa_ws"),
]
plot_arms = [
    ("Clean", "#7f7f7f"), ("Ctrl_Rand_M2aB", "#bcbd22"), ("Fullband_0_12k", "#d62728"),
    ("V2B_NoLowBand", "#2ca02c"), ("V3b_Mel_Null", "#1f77b4"), ("V6f_SoftMahal", "#0b3d91"),
]
fig, ax = plt.subplots(figsize=(10.2, 4.2))
x = np.arange(len(channels))
w = 0.13
for idx, (arm, col) in enumerate(plot_arms):
    means, errs = [], []
    for _, key in channels:
        vals = [by_arm_spk[arm][s].get(key) for s in spks_all if by_arm_spk[arm][s].get(key) is not None]
        if vals:
            arr = np.asarray(vals, dtype=float)
            means.append(arr.mean())
            errs.append(1.96 * arr.std(ddof=1) / np.sqrt(len(arr)))
        else:
            means.append(0.0)
            errs.append(0.0)
    offset = (idx - (len(plot_arms) - 1) / 2.0) * w
    bars = ax.bar(x + offset, means, width=w, yerr=errs, capsize=1.8, color=col,
                  label=arm, edgecolor="black", linewidth=0.4, error_kw={"lw": 0.8})
    for b_i, m_val in enumerate(means):
        if m_val == 0.0:
            bars[b_i].set_visible(False)
ax.axhline(0.40, color="#333333", ls="--", lw=1.0, alpha=0.8)
ax.set_xticks(x)
ax.set_xticklabels([c[0] for c in channels], rotation=18, ha="right")
ax.set_ylabel("Cloned Speaker Similarity (WeSpeaker cos, lower = better)")
ax.set_title("Zero-Rebound Generalization Across 8 Lossy Codecs, Unseen Text & Unseen XTTS-v2 (N = 30, 95% CI)")
ax.set_ylim(0.0, 0.82)
ax.grid(True, axis="y", ls=":", alpha=0.4)
ax.legend(ncol=6, loc="upper center", bbox_to_anchor=(0.5, 1.02), frameon=True, fontsize=8)
fig.tight_layout()
fig.savefig(fig_dir / "fig2_cross_codec_transfer.pdf", bbox_inches="tight")
fig.savefig(fig_dir / "fig2_cross_codec_transfer.png", dpi=300, bbox_inches="tight")
plt.close(fig)

# FIG 3: Per-Speaker ECDF & Variance Compression
fig, ax = plt.subplots(figsize=(6.4, 4.2))
ecdf_arms = [
    ("Clean", "#666666", "--", 1.8), ("Ctrl_Rand_M2aB", "#999999", ":", 2.0),
    ("Fullband_0_12k", "#d62728", "-.", 1.8), ("V3b_Mel_Null", "#1f77b4", "-", 1.6),
    ("V6b_Mimi25_DCFree", "#17becf", "--", 1.8), ("V6f_SoftMahal", "#0b3d91", "-", 2.6),
]
for arm, col, ls, lw in ecdf_arms:
    vals = np.sort([by_arm_spk[arm][s]["op24a_ws"] for s in spks_all])
    y_ecdf = np.arange(1, len(vals) + 1) / len(vals) * 100.0
    psr = (vals < 0.40).mean() * 100.0
    sd = np.std(vals, ddof=1)
    ax.step(vals, y_ecdf, where="post", color=col, ls=ls, lw=lw,
            label=f"{arm} (SD={sd:.3f}, PSR<0.4={psr:.0f}%)")
ax.axvline(0.40, color="#222222", ls="--", lw=1.0, alpha=0.75)
ax.set_xlabel("Opus 24k -> F5-TTS Cloned Speaker Similarity (WeSpeaker cos)")
ax.set_ylabel("Cumulative % of Speakers Protected (higher = better)")
ax.set_title("Per-Speaker ECDF & Soft-Mahalanobis Variance Compression (N = 30)")
ax.set_xlim(0.10, 0.90)
ax.set_ylim(0, 105)
ax.grid(True, ls=":", alpha=0.4)
ax.legend(loc="lower right", frameon=True, fontsize=8)
fig.tight_layout()
fig.savefig(fig_dir / "fig3_speaker_ecdf_variance.pdf", bbox_inches="tight")
fig.savefig(fig_dir / "fig3_speaker_ecdf_variance.png", dpi=300, bbox_inches="tight")
plt.close(fig)

print("[PASS] Deterministic audit complete. Regenerated paper/verified_stats_audit.md and Figs 1-3.")
