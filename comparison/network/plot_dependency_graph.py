# ABOUTME: Renders a NetworkX dependency topology of frontier disclosure documents.
# ABOUTME: Run from repo root: python comparison/network/plot_dependency_graph.py

import csv
import json
import math
from datetime import date
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
import networkx as nx

ROOT = Path(__file__).resolve().parents[2]
EDGES = ROOT / "comparison" / "network" / "dependency_edges.csv"
STATS = ROOT / "comparison" / "stats" / "cards-stats.csv"
MATRIX = ROOT / "comparison" / "matrix.csv"
OUT = ROOT / "comparison" / "stats" / "figures" / "fig_dependency_topology.png"

VENDOR_ORDER = ["Anthropic", "OpenAI", "Google DeepMind", "Meta", "xAI", "Microsoft AI", "Thinking Machines Lab"]
VENDOR_COLOR = {
    "Anthropic": "#CC785C",
    "OpenAI": "#10A37F",
    "Google DeepMind": "#4285F4",
    "Meta": "#9C27B0",
    "xAI": "#222222",
    "Microsoft AI": "#E8A33D",
    "Thinking Machines Lab": "#00838F",
}

EXTERNAL_NODES = {
    "anthropic-opus-4-6-sabotage-risk-report": ("Anthropic", "companion report", "Sabotage Risk Report"),
    "openai-deployment-safety-hub": ("OpenAI", "hub", "Deployment Safety Hub"),
    "openai-chatgpt-agent-system-card": ("OpenAI", "companion card", "ChatGPT Agent card"),
    "google-gemini-2-5-pro-companion-technical-report": ("Google DeepMind", "companion report", "2.5 Pro tech report"),
    "google-gemini-3-pro-fsf-report_2025-11": ("Google DeepMind", "framework report", "Gemini 3 FSF report"),
    "google-evals-methodology-page": ("Google DeepMind", "methodology page", "Evals methodology"),
    "google-product-safety-register": ("Google DeepMind", "product register", "Product safety register"),
    "thinkingmachines-open-weights-ecosystem": ("Thinking Machines Lab", "external baseline", "Open-weight ecosystem baseline"),
}

SHORT = {
    "anthropic-fable-5-mythos-5_2026-06": "Fable/Mythos 5",
    "anthropic-opus-4-sonnet-4_2025-05": "Opus 4 / Sonnet 4",
    "anthropic-opus-4-1_2025-08": "Opus 4.1",
    "anthropic-opus-4-6_2026-02": "Opus 4.6",
    "anthropic-mythos-preview_2026-04": "Mythos Preview",
    "anthropic-opus-4-8_2026-05": "Opus 4.8",
    "anthropic-opus-5_2026-07": "Opus 5",
    "anthropic-fable-5-1-mythos-5-1_2026-09": "Fable/Mythos 5.1",
    "anthropic-sonnet-5_2026-06": "Sonnet 5",
    "anthropic-sonnet-4-6_2026-02": "Sonnet 4.6",
    "openai-gpt-5_2025-08": "GPT-5",
    "openai-gpt-5-2_2025-12": "GPT-5.2",
    "openai-gpt-5-2-codex_2025-12": "GPT-5.2-Codex",
    "openai-gpt-5-5_2026-04": "GPT-5.5",
    "google-gemini-2-5-pro_2025-06": "Gemini 2.5 Pro",
    "google-gemini-2-5-computer-use_2025-10": "Gemini 2.5 Computer Use",
    "google-gemini-3-pro_2025-11": "Gemini 3 Pro",
    "google-gemini-3-1-pro_2026-02": "Gemini 3.1 Pro",
    "meta-muse-spark_2026-05": "Muse Spark",
    "xai-grok-4_2025-08": "Grok 4",
    "thinkingmachines-inkling_2026-07": "Inkling",
    "microsoft-mai-thinking-1_2026-06": "MAI-Thinking-1",
    "microsoft-mai-code-1-flash_2026-06": "MAI-Code-1-Flash",
    "microsoft-mai-image-2-5_2026-06": "MAI-Image-2.5",
    "microsoft-mai-image-2-5-flash_2026-06": "MAI-Image-2.5-Flash",
}

DOC_MARKER = {
    "full": "o",
    "addendum": "s",
    "dependent update": "^",
    "variant": "D",
    "thin modality": "v",
    "external": "h",
}

EDGE_STYLE = {
    "addendum_to": ("solid", "#555555"),
    "corrects_addendum": ("solid", "#555555"),
    "dependent_update": ("solid", "#555555"),
    "delta_defers_to": ("dashed", "#555555"),
    "companion_report": ("dotted", "#555555"),
    "defers_to_companion": ("dotted", "#555555"),
    "defers_to_methodology": ("dotted", "#777777"),
    "defers_to_framework_report": ("dashed", "#555555"),
    "published_on_hub": ("dashdot", "#777777"),
    "routes_risk_to": ("dashed", "#C44E52"),
    "lineage_context": ("dashed", "#777777"),
    "mitigation_dependency": ("solid", "#C44E52"),
}


def parse_date(s: str) -> date:
    parts = s.split("-")
    y = int(parts[0])
    m = int(parts[1]) if len(parts) > 1 else 6
    d = int(parts[2]) if len(parts) > 2 else 15
    return date(y, m, d)


def doc_type(card_id: str, note: str) -> str:
    n = note.lower()
    if "addendum" in n:
        return "addendum"
    if "delta" in n or "dependent update" in n or "update to" in n:
        return "dependent update"
    if "variant" in n:
        return "variant"
    if card_id.startswith("microsoft-mai-image") or card_id.startswith("microsoft-mai-code"):
        return "thin modality"
    return "full"


def load_graph() -> nx.DiGraph:
    registry = json.loads((ROOT / "registry.json").read_text())
    stats = {r["card_id"]: r for r in csv.DictReader(STATS.open())}
    matrix = {r["card_id"]: r for r in csv.DictReader(MATRIX.open())}

    # "registered" = catalogued but not acquired; no text to plot.
    acquired = [e for e in registry["corpus"] if e.get("status") != "registered"]

    g = nx.DiGraph()
    for entry in [registry["subject"], *acquired]:
        cid = entry["id"]
        g.add_node(
            cid,
            kind="card",
            vendor=entry["vendor"],
            label=SHORT.get(cid, cid),
            published=entry["published"],
            date=parse_date(entry["published"]),
            doc_type=doc_type(cid, entry.get("note", "")),
            words=int(stats.get(cid, {}).get("words") or 0),
            evaluators=int(float(stats.get(cid, {}).get("evaluators_named") or 0)),
            a3=float(matrix.get(cid, {}).get("A3_packaging") or 0),
        )

    for node, (vendor, dtype, label) in EXTERNAL_NODES.items():
        g.add_node(
            node,
            kind="external",
            vendor=vendor,
            label=label,
            published="",
            date=None,
            doc_type="external",
            words=2500,
            evaluators=0,
            a3=0,
        )

    for row in csv.DictReader(EDGES.open()):
        g.add_edge(row["source"], row["target"], edge_type=row["edge_type"], confidence=row["confidence"])
    return g


def compute_positions(g: nx.DiGraph) -> dict:
    min_date = date(2025, 5, 1).toordinal()
    max_date = date(2026, 9, 30).toordinal()
    span = max_date - min_date
    positions = {}
    vendor_counts = {v: 0 for v in VENDOR_ORDER}
    manual_offsets = {
        "anthropic-fable-5-mythos-5_2026-06": (-0.20, 0.015),
        "anthropic-opus-4-8_2026-05": (0.18, -0.015),
        "anthropic-mythos-preview_2026-04": (0.02, -0.02),
        "microsoft-mai-thinking-1_2026-06": (-0.06, 0.0),
        "microsoft-mai-code-1-flash_2026-06": (0.18, 0.02),
        "microsoft-mai-image-2-5_2026-06": (0.10, -0.035),
        "microsoft-mai-image-2-5-flash_2026-06": (0.24, -0.03),
        "openai-gpt-5-2_2025-12": (-0.08, -0.01),
        "openai-gpt-5-2-codex_2025-12": (0.10, 0.012),
        "google-gemini-3-pro_2025-11": (-0.06, -0.015),
        "google-gemini-3-1-pro_2026-02": (0.06, 0.02),
    }
    for node, data in g.nodes(data=True):
        vendor = data["vendor"]
        x = VENDOR_ORDER.index(vendor)
        if data["kind"] == "card":
            y = (data["date"].toordinal() - min_date) / span
            offset = (vendor_counts[vendor] % 3 - 1) * 0.055
            vendor_counts[vendor] += 1
            dx, dy = manual_offsets.get(node, (offset, 0.0))
            positions[node] = (x + dx, y + dy)
        else:
            # External artifacts sit just to the right of their vendor lane.
            ext_index = sum(1 for n, d in g.nodes(data=True) if d["kind"] == "external" and d["vendor"] == vendor and n < node)
            positions[node] = (x + 0.28, 0.12 + ext_index * 0.11)
    return positions


def dependency_depth(g: nx.DiGraph, node: str) -> int:
    longest = 0
    for target in nx.descendants(g, node):
        for path in nx.all_simple_paths(g, node, target, cutoff=8):
            longest = max(longest, len(path) - 1)
    return longest


def draw() -> None:
    g = load_graph()
    pos = compute_positions(g)

    fig, ax = plt.subplots(figsize=(15.5, 8.5))
    ax.set_facecolor("#fafafa")

    for i, vendor in enumerate(VENDOR_ORDER):
        ax.axvline(i, color="#e5e5e5", lw=1, zorder=0)
        ax.text(i, 1.06, vendor.replace(" DeepMind", "").replace(" Lab", ""), ha="center", va="bottom", fontsize=10, weight="bold")

    # Edges grouped by type so the legend styles remain meaningful.
    for etype in sorted({d["edge_type"] for _, _, d in g.edges(data=True)}):
        edgelist = [(u, v) for u, v, d in g.edges(data=True) if d["edge_type"] == etype]
        style, color = EDGE_STYLE.get(etype, ("solid", "#777777"))
        nx.draw_networkx_edges(
            g,
            pos,
            edgelist=edgelist,
            ax=ax,
            arrows=True,
            arrowstyle="-|>",
            arrowsize=12,
            width=1.4,
            edge_color=color,
            style=style,
            connectionstyle="arc3,rad=0.12",
            alpha=0.78,
        )

    for dtype, marker in DOC_MARKER.items():
        nodes = [n for n, d in g.nodes(data=True) if d["doc_type"] == dtype]
        if not nodes:
            continue
        sizes = []
        colors = []
        widths = []
        for n in nodes:
            d = g.nodes[n]
            sizes.append(85 + math.sqrt(max(d["words"], 1)) * 6.6)
            colors.append(VENDOR_COLOR[d["vendor"]])
            widths.append(0.8 + d.get("evaluators", 0) * 0.28)
        nx.draw_networkx_nodes(
            g,
            pos,
            nodelist=nodes,
            node_shape=marker,
            node_size=sizes,
            node_color=colors,
            edgecolors="#222222",
            linewidths=widths,
            alpha=0.9 if dtype != "external" else 0.55,
            ax=ax,
        )

    label_nodes = {
        "anthropic-fable-5-mythos-5_2026-06",
        "anthropic-mythos-preview_2026-04",
        "anthropic-opus-4-8_2026-05",
        "anthropic-opus-5_2026-07",
        "anthropic-fable-5-1-mythos-5-1_2026-09",
        "anthropic-sonnet-5_2026-06",
        "anthropic-sonnet-4-6_2026-02",
        "openai-gpt-5_2025-08",
        "openai-gpt-5-2_2025-12",
        "openai-gpt-5-2-codex_2025-12",
        "google-gemini-3-pro_2025-11",
        "google-gemini-3-1-pro_2026-02",
        "meta-muse-spark_2026-05",
        "microsoft-mai-thinking-1_2026-06",
        "openai-deployment-safety-hub",
        "google-gemini-3-pro-fsf-report_2025-11",
        "google-product-safety-register",
        "thinkingmachines-inkling_2026-07",
        "thinkingmachines-open-weights-ecosystem",
    }
    label_offsets = {
        "anthropic-fable-5-mythos-5_2026-06": (0.05, 0.035),
        "anthropic-opus-4-8_2026-05": (0.06, -0.015),
        "anthropic-mythos-preview_2026-04": (0.06, -0.005),
        "openai-gpt-5-2_2025-12": (0.06, -0.01),
        "openai-gpt-5-2-codex_2025-12": (0.06, 0.03),
        "microsoft-mai-thinking-1_2026-06": (0.05, 0.02),
        "google-gemini-3-pro_2025-11": (0.06, 0.02),
        "google-gemini-3-1-pro_2026-02": (0.05, 0.02),
        "thinkingmachines-inkling_2026-07": (-0.32, 0.02),
    }
    for n in label_nodes:
        if n not in g:
            continue
        x, y = pos[n]
        dx, dy = label_offsets.get(n, (0.04, 0.018))
        ax.text(x + dx, y + dy, g.nodes[n]["label"], fontsize=8, ha="left", va="bottom", color="#222222")

    # Flag thin/deep cards directly on the chart.
    for n, d in g.nodes(data=True):
        if d["kind"] != "card":
            continue
        deps = len(nx.descendants(g, n))
        depth = dependency_depth(g, n)
        if depth >= 2:
            x, y = pos[n]
            ax.text(x, y - 0.055, f"depth {depth}, deps {deps}", fontsize=7, ha="center", color="#8B0000")

    ax.set_ylim(-0.04, 1.12)
    ax.set_xlim(-0.45, len(VENDOR_ORDER) - 0.48)
    ax.set_xticks([])
    ax.set_yticks([0.0, 0.25, 0.5, 0.75, 1.0])
    ax.set_yticklabels(["May 2025", "Sep 2025", "Jan 2026", "May 2026", "Sep 2026"], fontsize=8)
    ax.tick_params(axis="y", length=0)
    for spine in ax.spines.values():
        spine.set_visible(False)

    ax.set_title(
        "Disclosure as Dependency Graph\n"
        "Some safety cases live locally; others require reconstructing chains of cards, hubs, reports, and registers",
        loc="left",
        fontsize=14,
        weight="bold",
        pad=24,
    )

    shape_handles = [
        Line2D([0], [0], marker=marker, color="w", markerfacecolor="#777", markeredgecolor="#222", markersize=9, label=label)
        for label, marker in [
            ("Full card", "o"),
            ("Addendum", "s"),
            ("Delta/update", "^"),
            ("Variant", "D"),
            ("Thin modality", "v"),
            ("External artifact", "h"),
        ]
    ]
    edge_handles = [
        Line2D([0], [0], color="#555", lw=1.5, ls="solid", label="updates / addendum / mitigation"),
        Line2D([0], [0], color="#555", lw=1.5, ls="dashed", label="defers / routes risk"),
        Line2D([0], [0], color="#777", lw=1.5, ls="dotted", label="companion / methodology"),
        Line2D([0], [0], color="#777", lw=1.5, ls="dashdot", label="hub"),
    ]
    size_handle = Patch(facecolor="#cccccc", edgecolor="#222222", label="Node size = word count; border = named evaluators")
    ax.legend(handles=shape_handles + edge_handles + [size_handle], loc="lower left", fontsize=8, framealpha=0.92, ncol=2)

    fig.tight_layout()
    fig.savefig(OUT, dpi=180, bbox_inches="tight")
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    draw()
