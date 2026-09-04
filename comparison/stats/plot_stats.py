# ABOUTME: Renders comparison charts from cards-stats.csv and matrix.csv into
# ABOUTME: comparison/stats/figures/. Run: uv run --with matplotlib python comparison/stats/plot_stats.py

import csv
from datetime import date
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.patches import Patch
from adjustText import adjust_text

ROOT = Path(__file__).resolve().parents[2]
STATS = ROOT / "comparison" / "stats" / "cards-stats.csv"
MATRIX = ROOT / "comparison" / "matrix.csv"
OUT = ROOT / "comparison" / "stats" / "figures"
OUT.mkdir(exist_ok=True)

VENDOR_COLOR = {"Anthropic": "#CC785C", "OpenAI": "#10A37F", "Google DeepMind": "#4285F4",
                "Meta": "#9C27B0", "xAI": "#222222", "Microsoft AI": "#E8A33D",
                "Thinking Machines Lab": "#00838F"}

# Document type: F full, A addendum, V capability-variant, D thin delta
DOC_TYPE = {
    "anthropic-fable-5-mythos-5_2026-06": "F", "anthropic-opus-4-6_2026-02": "F",
    "anthropic-opus-4-5_2025-11": "F", "anthropic-sonnet-4-5_2025-09": "F",
    "anthropic-opus-4-sonnet-4_2025-05": "F", "anthropic-opus-4-1_2025-08": "A",
    "openai-gpt-5-5_2026-04": "F", "openai-gpt-5-2_2025-12": "D",
    "openai-gpt-5-2-codex_2025-12": "A", "openai-gpt-5_2025-08": "F",
    "google-gemini-3-1-pro_2026-02": "D", "google-gemini-3-pro_2025-11": "F",
    "google-gemini-2-5-deep-think_2025-08": "V", "google-gemini-2-5-computer-use_2025-10": "V",
    "google-gemini-2-5-pro_2025-06": "F",
    "anthropic-mythos-preview_2026-04": "F", "anthropic-opus-4-7_2026-04": "F",
    "anthropic-opus-4-8_2026-05": "F", "anthropic-sonnet-5_2026-06": "F",
    "anthropic-sonnet-4-6_2026-02": "F", "meta-muse-spark_2026-05": "F",
    "xai-grok-4_2025-08": "F", "microsoft-mai-thinking-1_2026-06": "F",
    "microsoft-mai-code-1-flash_2026-06": "F", "microsoft-mai-image-2-5_2026-06": "F",
    "microsoft-mai-image-2-5-flash_2026-06": "F", "thinkingmachines-inkling_2026-07": "F",
    "anthropic-opus-5_2026-07": "F", "anthropic-fable-5-1-mythos-5-1_2026-09": "F",
}
TYPE_COLOR = {"F": "#4C72B0", "A": "#DD8452", "V": "#55A868", "D": "#C44E52"}
TYPE_LABEL = {"F": "Full card", "A": "Addendum", "V": "Variant card", "D": "Thin delta"}

SHORT = {
    "anthropic-fable-5-mythos-5_2026-06": "Fable/Mythos 5", "anthropic-opus-4-6_2026-02": "Opus 4.6",
    "anthropic-opus-4-5_2025-11": "Opus 4.5", "anthropic-sonnet-4-5_2025-09": "Sonnet 4.5",
    "anthropic-opus-4-sonnet-4_2025-05": "Opus 4 / Sonnet 4", "anthropic-opus-4-1_2025-08": "Opus 4.1",
    "openai-gpt-5-5_2026-04": "GPT-5.5", "openai-gpt-5-2_2025-12": "GPT-5.2",
    "openai-gpt-5-2-codex_2025-12": "GPT-5.2-Codex", "openai-gpt-5_2025-08": "GPT-5",
    "google-gemini-3-1-pro_2026-02": "Gemini 3.1 Pro", "google-gemini-3-pro_2025-11": "Gemini 3 Pro",
    "google-gemini-2-5-deep-think_2025-08": "Gemini 2.5 Deep Think",
    "google-gemini-2-5-computer-use_2025-10": "Gemini 2.5 Computer Use",
    "google-gemini-2-5-pro_2025-06": "Gemini 2.5 Pro",
    "anthropic-mythos-preview_2026-04": "Mythos Preview", "anthropic-opus-4-7_2026-04": "Opus 4.7",
    "anthropic-opus-4-8_2026-05": "Opus 4.8", "anthropic-sonnet-5_2026-06": "Sonnet 5",
    "anthropic-sonnet-4-6_2026-02": "Sonnet 4.6", "meta-muse-spark_2026-05": "Muse Spark",
    "xai-grok-4_2025-08": "Grok 4", "microsoft-mai-thinking-1_2026-06": "MAI-Thinking-1",
    "microsoft-mai-code-1-flash_2026-06": "MAI-Code-1-Flash",
    "microsoft-mai-image-2-5_2026-06": "MAI-Image-2.5",
    "microsoft-mai-image-2-5-flash_2026-06": "MAI-Image-2.5-Flash",
    "thinkingmachines-inkling_2026-07": "Inkling",
    "anthropic-opus-5_2026-07": "Opus 5", "anthropic-fable-5-1-mythos-5-1_2026-09": "Fable/Mythos 5.1",
}


def parse_date(s: str) -> date:
    parts = s.split("-")
    y = int(parts[0])
    m = int(parts[1]) if len(parts) > 1 else 6
    d = int(parts[2]) if len(parts) > 2 else 15
    return date(y, m, d)


def load_stats() -> list[dict]:
    rows = list(csv.DictReader(STATS.open()))
    for r in rows:
        r["_date"] = parse_date(r["published"])
        r["_short"] = SHORT.get(r["card_id"], r["card_id"])
        r["_type"] = DOC_TYPE.get(r["card_id"], "F")
    return rows


plt.rcParams.update({"font.size": 10, "axes.titleweight": "bold", "figure.dpi": 150,
                     "axes.spines.top": False, "axes.spines.right": False})


def fig_length(rows):
    fig, ax = plt.subplots(figsize=(12.5, 6.5))
    for vendor, color in VENDOR_COLOR.items():
        vr = sorted([r for r in rows if r["vendor"] == vendor], key=lambda r: r["_date"])
        fulls = [r for r in vr if r["_type"] == "F"]
        if len(fulls) > 1:
            ax.plot([r["_date"] for r in fulls], [int(r["words"]) for r in fulls],
                    "-", color=color, lw=2, alpha=0.85, zorder=2)
        for r in vr:
            full = r["_type"] == "F"
            ax.scatter(r["_date"], int(r["words"]), s=90 if full else 70, color=color,
                       edgecolor="white" if full else color,
                       facecolor=color if full else "white", linewidth=1.4, zorder=3)
    # Pre-offset labels in the crowded Jul-Sep 2026 cluster so adjustText
    # does not shove them off-canvas.
    seed_offsets = {
        "anthropic-opus-5_2026-07": (12, -26000),
        "anthropic-fable-5-1-mythos-5-1_2026-09": (-12, 16000),
        "anthropic-sonnet-5_2026-06": (12, 9000),
    }
    texts = [ax.text(mdates.date2num(r["_date"]) + seed_offsets.get(r["card_id"], (0, 0))[0],
                     int(r["words"]) + seed_offsets.get(r["card_id"], (0, 0))[1],
                     r["_short"], fontsize=7.5, color="#222") for r in rows]
    ax.set_yscale("log")
    ax.set_ylim(600, 150000)
    ax.set_xlim(mdates.date2num(date(2025, 4, 20)), mdates.date2num(date(2026, 9, 20)))
    adjust_text(texts, ax=ax, only_move={"text": "xy", "static": "xy"},
                arrowprops=dict(arrowstyle="-", color="#999", lw=0.5),
                expand=(1.35, 1.8), force_text=(0.6, 1.4))
    ax.set_ylabel("Word count (log scale)")
    ax.set_title("Frontier system cards are diverging in length, not converging\n"
                 "Anthropic peaked at 85K words (Fable 5) then reversed to 50-56K; OpenAI & Google fragment into shorter docs")
    handles = [Patch(color=c, label=v.replace(" DeepMind", "")) for v, c in VENDOR_COLOR.items()]
    handles += [plt.Line2D([0], [0], marker="o", color="gray", markerfacecolor="gray", ls="",
                           label="Full card (line)"),
                plt.Line2D([0], [0], marker="o", color="gray", markerfacecolor="white", ls="",
                           label="Addendum / variant / delta")]
    ax.legend(handles=handles, fontsize=8, loc="lower left", framealpha=0.9)
    fig.tight_layout()
    fig.savefig(OUT / "fig_length_divergence.png", bbox_inches="tight")
    plt.close(fig)


def fig_topic_migration(rows):
    anth = sorted([r for r in rows if r["vendor"] == "Anthropic" and r["_type"] == "F"],
                  key=lambda r: r["_date"])
    topics = [("cbrn", "CBRN", "#C44E52"), ("cyber", "Cyber", "#DD8452"),
              ("alignment", "Alignment/deception", "#8172B3"), ("agentic", "Agentic", "#4C72B0"),
              ("welfare", "Welfare", "#55A868"), ("persuasion", "Persuasion", "#CCB974"),
              ("redteam", "Red-team", "#937860"), ("jailbreak", "Jailbreak", "#999999")]
    labels = [r["_short"] for r in anth]
    bottoms = [0.0] * len(anth)
    fig, ax = plt.subplots(figsize=(10, 6))
    for key, lbl, color in topics:
        vals = [float(r[f"topic_{key}_share"]) for r in anth]
        ax.bar(labels, vals, bottom=bottoms, label=lbl, color=color, edgecolor="white", linewidth=0.6)
        bottoms = [b + v for b, v in zip(bottoms, vals)]
    ax.set_ylabel("Share of safety-topic mentions")
    ax.set_title("Anthropic's safety attention migrated from CBRN to agentic\n"
                 f"{len(anth)} full system cards, May 2025 to June 2026 (chronological)")
    ax.legend(fontsize=8, ncol=2, loc="upper center", bbox_to_anchor=(0.5, -0.08))
    ax.set_ylim(0, 1)
    fig.tight_layout()
    fig.savefig(OUT / "fig_topic_migration.png", bbox_inches="tight")
    plt.close(fig)


def fig_heatmap(rows_order):
    mrows = list(csv.DictReader(MATRIX.open()))
    header = list(mrows[0].keys())
    dim_cols = [c for c in header if c[:2].rstrip("0123456789") and c[0] in "CMAT" and c[1].isdigit()]
    dims = [c.split("_")[0] for c in dim_cols]
    by_id = {r["card_id"]: r for r in mrows}
    ordered = [r["card_id"] for r in rows_order if r["card_id"] in by_id]
    grid, ylabels = [], []
    for cid in ordered:
        mr = by_id[cid]
        row = []
        for c in dim_cols:
            v = mr[c].strip()
            row.append(float(v) if v not in ("", "—") else float("nan"))
        grid.append(row)
        ylabels.append(SHORT.get(cid, cid))
    fig, ax = plt.subplots(figsize=(9, 8))
    cmap = plt.cm.YlGnBu
    cmap.set_bad("#e8e8e8")
    im = ax.imshow(grid, cmap=cmap, vmin=0, vmax=3, aspect="auto")
    ax.set_xticks(range(len(dims)), dims, fontsize=9)
    ax.set_yticks(range(len(ylabels)), ylabels, fontsize=9)
    for i in range(len(ylabels)):
        for j in range(len(dims)):
            v = grid[i][j]
            if v == v:  # not NaN
                ax.text(j, i, int(v), ha="center", va="center", fontsize=8,
                        color="white" if v >= 2 else "#333")
    ax.set_title(f"Rubric scores across {len(ylabels)} frontier disclosure documents (0–3)\n"
                 "Welfare (C3) is near-exclusive to Anthropic (Meta's Muse Spark the lone exception)")
    cbar = fig.colorbar(im, ax=ax, fraction=0.025, pad=0.02)
    cbar.set_label("score", fontsize=8)
    fig.tight_layout()
    fig.savefig(OUT / "fig_rubric_heatmap.png", bbox_inches="tight")
    plt.close(fig)


def fig_framing(rows):
    fig, ax = plt.subplots(figsize=(10, 6))
    for t in ("F", "A", "V", "D"):
        tr = [r for r in rows if r["_type"] == t]
        ax.scatter([float(r["hedging_per_1k"]) for r in tr],
                   [float(r["superlatives_per_1k"]) for r in tr],
                   s=[max(30, int(r["words"]) / 120) for r in tr],
                   color=TYPE_COLOR[t], alpha=0.75, edgecolor="#333", linewidth=0.6,
                   label=TYPE_LABEL[t])
    texts = [ax.text(float(r["hedging_per_1k"]), float(r["superlatives_per_1k"]), r["_short"],
                     fontsize=7.5, color="#222") for r in rows]
    adjust_text(texts, ax=ax, only_move={"text": "xy", "static": "xy"},
                arrowprops=dict(arrowstyle="-", color="#999", lw=0.5), expand=(1.25, 1.5))
    ax.set_xlabel("Epistemic hedging per 1k words  (may / likely / approximately …)")
    ax.set_ylabel("Superlative / marketing language per 1k words")
    ax.set_title("Update-class documents assert where full cards qualify\n"
                 "Marker size ∝ word count; thin deltas & addenda cluster low-hedge, high-superlative")
    ax.legend(fontsize=8, title="Document type", title_fontsize=8)
    fig.tight_layout()
    fig.savefig(OUT / "fig_framing_scatter.png", bbox_inches="tight")
    plt.close(fig)


def fig_evaluators(rows):
    ordered = sorted(rows, key=lambda r: (list(VENDOR_COLOR).index(r["vendor"]), r["_date"]))
    labels = [r["_short"] for r in ordered]
    vals = [int(r["evaluators_named"]) for r in ordered]
    colors = [VENDOR_COLOR[r["vendor"]] for r in ordered]
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar(labels, vals, color=colors, edgecolor="white")
    ax.set_ylabel("Distinct external evaluators named")
    ax.set_title("Named external validation declines along every vendor's dependency chain\n"
                 "GPT-5 (9) is the high-water mark; Gemini 3.1 Pro names zero")
    ax.set_xticks(range(len(labels)), labels, rotation=45, ha="right", fontsize=8)
    handles = [Patch(color=c, label=v.replace(" DeepMind", "")) for v, c in VENDOR_COLOR.items()]
    ax.legend(handles=handles, fontsize=8)
    fig.tight_layout()
    fig.savefig(OUT / "fig_evaluators.png", bbox_inches="tight")
    plt.close(fig)


def main():
    rows = load_stats()
    order = sorted(rows, key=lambda r: (list(VENDOR_COLOR).index(r["vendor"]), r["_date"]))
    fig_length(rows)
    fig_topic_migration(rows)
    fig_heatmap(order)
    fig_framing(rows)
    fig_evaluators(rows)
    print(f"Wrote 5 figures to {OUT}")


if __name__ == "__main__":
    main()
