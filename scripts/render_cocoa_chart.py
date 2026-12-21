#!/usr/bin/env python3
"""Render the Ghana vs Ecuador cocoa chart + a one-line summary.

Proof-of-concept for running Data Race production on GitHub Actions
(free on public repos) instead of a laptop that must stay on.
Input:  data/cocoa_ghana_ecuador.csv  (verified ICCO figures only)
Output: outputs/cocoa_ghana_ecuador.png, outputs/summary.md
"""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
rows = list(csv.DictReader(open(ROOT / "data/cocoa_ghana_ecuador.csv")))
seasons = [r["season"] for r in rows]
ghana = [int(r["ghana_kt"]) for r in rows]
ecuador = [int(r["ecuador_kt"]) for r in rows]
gaps = [g - e for g, e in zip(ghana, ecuador)]

x = range(len(seasons))
fig, ax = plt.subplots(figsize=(9, 5.06), dpi=200)  # 16:9
fig.patch.set_facecolor("#0b1f3a")
ax.set_facecolor("#0b1f3a")
w = 0.38
b1 = ax.bar([i - w / 2 for i in x], ghana, w, label="Ghana", color="#f2b705")
b2 = ax.bar([i + w / 2 for i in x], ecuador, w, label="Ecuador", color="#2ec4b6")
for bars in (b1, b2):
    for bar in bars:
        ax.annotate(f"{int(bar.get_height())}k",
                    (bar.get_x() + bar.get_width() / 2, bar.get_height()),
                    ha="center", va="bottom", color="white", fontsize=11)
for i, gap in enumerate(gaps):
    ax.annotate(f"gap {gap}k", (i, max(ghana[i], ecuador[i]) + 55),
                ha="center", color="#ffd166", fontsize=11, fontweight="bold")
ax.set_xticks(list(x), seasons, color="white", fontsize=12)
ax.tick_params(colors="white")
for spine in ax.spines.values():
    spine.set_visible(False)
ax.set_ylim(0, max(ghana) * 1.22)
ax.set_ylabel("Cocoa production (thousand tonnes)", color="white")
ax.set_title("30,000 tonnes apart for the second season running\nGhana vs Ecuador — race for world No. 2 cocoa producer",
             color="white", fontsize=14, fontweight="bold", pad=14)
ax.legend(frameon=False, labelcolor="white")
ax.text(0, -0.14, "Source: ICCO Quarterly Bulletin Vol. LI No.2 (2022/23–2023/24); ICCO Annual Report 2024/25",
        transform=ax.transAxes, color="#9fb3c8", fontsize=8)
plt.tight_layout()
out = ROOT / "outputs"
out.mkdir(exist_ok=True)
fig.savefig(out / "cocoa_ghana_ecuador.png", facecolor=fig.get_facecolor())

summary = (
    f"# Cocoa: Ghana vs Ecuador\n\n"
    f"Latest season {seasons[-1]}: Ghana {ghana[-1]}k t, Ecuador {ecuador[-1]}k t — "
    f"gap {gaps[-1]}k t (previous gaps: {', '.join(str(g) + 'k' for g in gaps[:-1])}).\n\n"
    f"Sources: " + "; ".join(sorted({r['source'] for r in rows})) + "\n"
)
(out / "summary.md").write_text(summary)
print(summary)
