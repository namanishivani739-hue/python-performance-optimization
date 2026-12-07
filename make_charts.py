import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

d = json.load(open("results/benchmark_results.json"))
rows = d["functions"]
names = [r["case"].split(" (")[0] for r in rows]
o = [r["orig_ms"] for r in rows]
n = [r["opt_ms"] for r in rows]

fig, ax = plt.subplots(figsize=(9, 5))
x = range(len(names)); w = 0.38
ax.bar([i - w/2 for i in x], o, w, label="Original", color="#d9534f")
ax.bar([i + w/2 for i in x], n, w, label="Optimized", color="#2e8b57")
ax.set_yscale("log"); ax.set_ylabel("Time (ms, log scale)")
ax.set_xticks(list(x)); ax.set_xticklabels(names, rotation=35, ha="right", fontsize=8)
ax.set_title("Execution time per function: before vs after"); ax.legend()
plt.tight_layout(); plt.savefig("results/chart_time_comparison.png", dpi=150); plt.close()

p = d["pipeline"]
fig, ax = plt.subplots(figsize=(5, 4))
ax.bar(["Original", "Optimized"], [p["orig_s"], p["opt_s"]], color=["#d9534f", "#2e8b57"])
for i, v in enumerate([p["orig_s"], p["opt_s"]]):
    ax.text(i, v, f"{v:.3f}s", ha="center", va="bottom")
ax.set_ylabel("Seconds"); ax.set_title(f"End-to-end pipeline ({p['improvement_pct']:.1f}% faster)")
plt.tight_layout(); plt.savefig("results/chart_pipeline.png", dpi=150); plt.close()
