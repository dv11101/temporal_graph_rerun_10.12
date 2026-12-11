#!/usr/bin/env python3
"""Rebuild paper Figures 3-8 from the CURRENT /sdp pipeline artifacts.

Run:  env -u PYTHONPATH /opt/anaconda3/bin/python3 figures/build_figures.py

Every value plotted is read from a file under /Users/anjan/Desktop/sdp. The exact
values used are written to figures/figure_data.json so each number is traceable.
The old 1,400/840-corpus numbers are included only where explicitly marked
"old corpus" (they are not re-runnable from the active pipeline).
"""
from __future__ import annotations

import argparse
import collections
import json
import re
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Patch

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / "figures"
FIG.mkdir(exist_ok=True)

C5 = "component5/output"
C6 = "component6/output"
C2 = "component2/component2_entity_relation_extraction"


def jload(rel: str):
    p = ROOT / rel
    if not p.exists():
        raise FileNotFoundError(f"required artifact missing: {p}")
    with p.open(encoding="utf-8") as fh:
        return json.load(fh)


def pct(x: float) -> str:
    return f"{100 * x:.1f}"


def save(fig, name: str):
    path = FIG / name
    fig.savefig(path, dpi=180, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("wrote", path.relative_to(ROOT))


DATA: dict = {}

# ---------------------------------------------------------------------------
# Figure 3 - extraction backbones (SciBERT, RoBERTa, PubMedBERT)
# ---------------------------------------------------------------------------
def _parse_model_comparison_md(path: Path) -> dict:
    """Parse SciBERT, RoBERTa, and PubMedBERT metrics from COMPONENT2_MODEL_COMPARISON.md."""
    txt = path.read_text(encoding="utf-8")
    models = {}
    for block in re.split(r"\n## ", txt)[1:]:
        header = block.splitlines()[0].strip()
        name = header.split("  ")[0].strip()
        ent = re.search(
            r"SciERC held-out TEST entity F1:\s*\*\*([\d.]+)\*\*\s*\(P=([\d.]+),\s*R=([\d.]+)",
            block,
        )
        rel = re.search(
            r"SciERC held-out TEST relation F1:\s*\*\*([\d.]+)\*\*\s*\(P=([\d.]+),\s*R=([\d.]+)",
            block,
        )
        nlp_m = re.search(
            r"\*\*NLP domain:\*\*.*?Entities:\s*(\d+)\s*\|\s*Relations:\s*(\d+).*?"
            r"Typed-relation share \(non-generic\):\s*\*\*([\d.]+)%\*\*",
            block,
            flags=re.S,
        )
        cov_m = re.search(
            r"\*\*COVID domain:\*\*.*?Entities:\s*(\d+)\s*\|\s*Relations:\s*(\d+).*?"
            r"Typed-relation share \(non-generic\):\s*\*\*([\d.]+)%\*\*",
            block,
            flags=re.S,
        )
        if not (ent and rel and nlp_m and cov_m):
            raise ValueError(f"Could not parse metrics for {name} in {path}")
        models[name] = {
            "entity_f1": float(ent.group(1)),
            "entity_precision": float(ent.group(2)),
            "entity_recall": float(ent.group(3)),
            "relation_f1": float(rel.group(1)),
            "relation_precision": float(rel.group(2)),
            "relation_recall": float(rel.group(3)),
            "nlp": {
                "entities": int(nlp_m.group(1)),
                "relations": int(nlp_m.group(2)),
                "typed_share_pct": float(nlp_m.group(3)),
            },
            "covid": {
                "entities": int(cov_m.group(1)),
                "relations": int(cov_m.group(2)),
                "typed_share_pct": float(cov_m.group(3)),
            },
        }
    return models


def build_fig3():
    report_path = ROOT / f"{C2}/reports/COMPONENT2_MODEL_COMPARISON.md"
    models = _parse_model_comparison_md(report_path)
    order = ["SciBERT", "RoBERTa", "PubMedBERT"]
    DATA["fig3"] = {
        "source": str(report_path.relative_to(ROOT)).replace("\\", "/"),
        "corpus": {"NLP": 2800, "COVID": 1200},
        "backbones": {k: models[k] for k in order},
    }

    fig, axes = plt.subplots(1, 2, figsize=(12.8, 5.2))
    x = np.arange(len(order))
    w = 0.35

    # Left panel: SciERC test Entity F1 and Relation F1 across all 3 backbones
    ax = axes[0]
    ent_f1 = [models[k]["entity_f1"] for k in order]
    rel_f1 = [models[k]["relation_f1"] for k in order]
    b_ent = ax.bar(x - w / 2, ent_f1, w, label="Entity F1 (n=551 sentences)",
                   color="#2b6cb0", edgecolor="black", linewidth=0.6)
    b_rel = ax.bar(x + w / 2, rel_f1, w, label="Relation F1 (n=3,248 pairs)",
                   color="#38a169", edgecolor="black", linewidth=0.6)
    for bs in (b_ent, b_rel):
        for b in bs:
            h = b.get_height()
            ax.text(b.get_x() + b.get_width() / 2, h + 0.012, f"{h:.4f}",
                    ha="center", va="bottom", fontsize=8.5, fontweight="bold")
    ax.set_xticks(x, order, fontsize=10)
    ax.set_ylabel("F1 Score (SciERC test set)")
    ax.set_ylim(0, 0.82)
    ax.set_title("SciERC Held-Out Test F1 Across Backbones")
    ax.legend(loc="upper right", fontsize=8.5)
    ax.grid(axis="y", alpha=0.25)

    # Right panel: Non-generic typed-relation share (%) on the 2,800 NLP / 1,200 COVID corpora
    ax = axes[1]
    nlp_share = [models[k]["nlp"]["typed_share_pct"] for k in order]
    cov_share = [models[k]["covid"]["typed_share_pct"] for k in order]
    b_nlp = ax.bar(x - w / 2, nlp_share, w, label="NLP (2,800 papers)",
                   color="#3182ce", edgecolor="black", linewidth=0.6)
    b_cov = ax.bar(x + w / 2, cov_share, w, label="COVID-19 (1,200 papers)",
                   color="#ed8936", edgecolor="black", linewidth=0.6)
    for bs in (b_nlp, b_cov):
        for b in bs:
            h = b.get_height()
            ax.text(b.get_x() + b.get_width() / 2, h + 1.0, f"{h:.1f}%",
                    ha="center", va="bottom", fontsize=8.5, fontweight="bold")
    ax.set_xticks(x, order, fontsize=10)
    ax.set_ylabel("Typed (Non-Generic) Relation Share (%)")
    ax.set_ylim(0, 80)
    ax.set_title("Typed Relation Share on Target Corpora")
    ax.legend(loc="upper right", fontsize=8.5)
    ax.grid(axis="y", alpha=0.25)

    fig.subplots_adjust(wspace=0.22)
    fig.suptitle("Figure 3 — Extraction Backbones: SciBERT, RoBERTa, and PubMedBERT",
                 fontsize=13, y=1.01)
    fig.text(
        0.5, -0.03,
        "Source: component2/component2_entity_relation_extraction/reports/COMPONENT2_MODEL_COMPARISON.md "
        "(active 2,800 NLP / 1,200 COVID-19 corpora; SciERC test set).",
        ha="center", va="top", fontsize=7.8,
    )
    save(fig, "fig3_extraction_backbones.png")


# ---------------------------------------------------------------------------
# Figure 4 - cumulative graph growth (cutoff-local, leakage-free)
# ---------------------------------------------------------------------------
def build_fig4():
    graphs = jload("component4/graph_summary.json")["graphs"]
    series = {}
    for dom, key in (("NLP", "NLP_2023"), ("COVID", "COVID_2022")):
        cy = graphs[key]["cumulative_by_year"]
        years = sorted(int(y) for y in cy)
        series[dom] = {
            "source_graph": key,
            "years": years,
            "nodes": [cy[str(y)]["nodes"] for y in years],
            "edges": [cy[str(y)]["edges"] for y in years],
        }
    DATA["fig4"] = series
    fig, axes = plt.subplots(1, 2, figsize=(12.4, 5.0))
    for ax, (dom, s) in zip(axes, series.items()):
        yrs = s["years"]
        c1, c2 = "#2b6cb0", "#dd6b20"
        ax.plot(yrs, s["nodes"], "-o", color=c1, label="Nodes", linewidth=2)
        ax.plot(yrs, s["edges"], "-s", color=c2, label="Edges (cumulative)", linewidth=2)
        for yy, nn, ee in zip(yrs, s["nodes"], s["edges"]):
            ax.annotate(f"{nn:,}", (yy, nn), textcoords="offset points", xytext=(0, -13),
                        ha="center", fontsize=8, color=c1)
            ax.annotate(f"{ee:,}", (yy, ee), textcoords="offset points", xytext=(0, 8),
                        ha="center", fontsize=8, color=c2)
        ax.set_ylim(0, max(s["edges"]) * 1.13)
        ax.set_title(f"{dom} — cutoff-local cumulative graph ({s['source_graph']})")
        ax.set_xlabel("Year"); ax.set_ylabel("Count"); ax.set_xticks(yrs)
        ax.legend(loc="upper left"); ax.grid(alpha=0.25)
    fig.suptitle("Figure 4 — Growth of the cumulative yearly knowledge graphs", fontsize=13)
    fig.text(0.5, -0.02,
             "Source: component4/graph_summary.json → cumulative_by_year of the deepest cutoff-local graph "
             "(NLP_2023, COVID_2022). These are cutoff-local, leakage-free views on the 2,800/1,200 corpus; "
             "they supersede the old 1,400/840 whole-corpus series.", ha="center", fontsize=7.5)
    save(fig, "fig4_graph_growth.png")


_STATS5 = None


def c5_setting(dom: str, cutoff: int, setting: str):
    """Ablation JSON is primary; extra baselines live in statistics.json."""
    global _STATS5
    d = jload(f"{C5}/ablation_{dom}.json")[str(cutoff)]
    if setting in d:
        return d[setting]
    if _STATS5 is None:
        _STATS5 = jload(f"{C5}/statistics.json")
    return _STATS5["domains"][dom][str(cutoff)]["settings"][setting]


CUTS = {"NLP": [2021, 2022, 2023], "COVID": [2020, 2021, 2022]}


def grouped_grid(settings, title, filename, note, ylim=None):
    """settings: list of (label, getter, color, hatch)."""
    fig, axes = plt.subplots(1, 2, figsize=(14.2, 5.2))
    stats_dump = {}
    for col, dom in enumerate(("NLP", "COVID")):
        ax = axes[col]
        cuts = CUTS[dom]
        x = np.arange(len(cuts))
        width = 0.82 / len(settings)
        for i, (label, getter, color, hatch) in enumerate(settings):
            vals, txt = [], []
            for c in cuts:
                s = getter(dom, c)
                vals.append(100 * s["hit_rate"])
                n_scored = s.get("n", s.get("candidate_gaps_scored", 0))
                txt.append(f"{pct(s['hit_rate'])}%" if s["hits"] == 0
                           else f"{pct(s['hit_rate'])}%\n({s['hits']}/{n_scored})")
            bs = ax.bar(x + (i - (len(settings) - 1) / 2) * width, vals, width,
                        label=label, color=color, hatch=hatch, edgecolor="black", linewidth=0.5)
            for b, t in zip(bs, txt):
                ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.6, t,
                        ha="center", va="bottom", fontsize=6.4)
            stats_dump.setdefault(dom, {})[label] = {
                str(c): {"hits": getter(dom, c)["hits"], "n": getter(dom, c).get("n", getter(dom, c).get("candidate_gaps_scored", 0)),
                         "lenient_pct": round(100 * getter(dom, c)["hit_rate"], 2)}
                for c in cuts
            }
        ax.set_xticks(x, [str(c) for c in cuts])
        ax.set_ylabel("Lenient Hit Rate (%)")
        ax.set_title(f"{dom} — Lenient Co-Mention")
        ax.grid(axis="y", alpha=0.25)
        if ylim:
            ax.set_ylim(*ylim)
        if col == 0:
            ax.legend(fontsize=7.6, ncol=2, loc="upper right")
    fig.subplots_adjust(wspace=0.18)
    fig.suptitle(title, fontsize=13.5, y=1.01)
    fig.text(0.5, -0.05, note, ha="center", va="top", fontsize=7.6)
    save(fig, filename)
    return stats_dump


# ---------------------------------------------------------------------------
# Figure 5 - fused alpha=0.5 vs semantic-only, structural-only & random (lenient)
# ---------------------------------------------------------------------------
def build_fig5():
    settings = [
        ("Semantic-only (α=0)", lambda d, c: c5_setting(d, c, "semantic_only"), "#2b6cb0", ""),
        ("Fused α=0.5", lambda d, c: c5_setting(d, c, "0.5"), "#3182ce", ""),
        ("Structural-only (α=1)", lambda d, c: c5_setting(d, c, "structural_only"), "#ed8936", "//"),
        ("Random baseline", lambda d, c: c5_setting(d, c, "random_baseline"), "#a0aec0", "\\\\"),
    ]
    DATA["fig5"] = grouped_grid(
        settings,
        "Figure 5 — Lenient Hit Rate at α = 0.5 vs Ablation Baselines",
        "fig5_hitrate_alpha05_baselines.png",
        "Source: component5/output/ablation_{NLP,COVID}.json (lenient post-cutoff token co-mention, top-75 per setting).\n"
        "Random baseline = 3-seed shuffle of α=0.5 candidate pool truncated to top-75.",
        ylim=(0, 108),
    )


# ---------------------------------------------------------------------------
# Figure 6 - velocity re-ranking (lenient)
# ---------------------------------------------------------------------------
def build_fig6():
    c6 = {dom: jload(f"{C6}/ablation_velocity_{dom}.json") for dom in ("NLP", "COVID")}
    settings = [
        ("Fused α=0", lambda d, c: c6[d][str(c)]["fused_only_alpha0"], "#2b6cb0", ""),
        ("Fused α=0.5", lambda d, c: c6[d][str(c)]["fusion_control_alpha05"], "#90cdf4", ""),
        ("Velocity corrected", lambda d, c: c6[d][str(c)]["velocity_corrected"], "#38a169", ""),
        ("Velocity legacy", lambda d, c: c6[d][str(c)].get("velocity_legacy", {"hit_rate": 0.0, "hits": 0, "candidate_gaps_scored": 0}), "#d69e2e", "//"),
        ("Random baseline", lambda d, c: c6[d][str(c)]["random_baseline"], "#a0aec0", "\\\\"),
    ]
    DATA["fig6"] = grouped_grid(
        settings,
        "Figure 6 — Mention/Citation-Velocity Re-Ranking vs Fused Ranking (Lenient)",
        "fig6_velocity_reranking.png",
        "Source: component6/output/ablation_velocity_{NLP,COVID}.json (lenient post-cutoff co-mention, top-75 per setting).\n"
        "Corrected velocity = rolling cutoff-local W(c)=[c-2,c], K=3, P95-clamped priority; legacy = fixed 2022–2024 endpoint.",
        ylim=(0, 108),
    )


# ---------------------------------------------------------------------------
# Figure 7 - alpha heatmap (lenient)
# ---------------------------------------------------------------------------
def build_fig7():
    alphas = ["0.0", "0.25", "0.5", "0.75", "1.0"]
    fig, axes = plt.subplots(1, 2, figsize=(11.8, 5.0))
    dump = {}
    im = None
    for col, dom in enumerate(("NLP", "COVID")):
        ax = axes[col]
        cuts = CUTS[dom]
        mat = np.array([[100 * c5_setting(dom, c, a)["hit_rate"] for c in cuts] for a in alphas])
        im = ax.imshow(mat, cmap="Blues", vmin=0, vmax=100, aspect="auto")
        ax.set_xticks(range(len(cuts)), [str(c) for c in cuts])
        ax.set_yticks(range(len(alphas)), alphas)
        for i in range(len(alphas)):
            for j in range(len(cuts)):
                s = c5_setting(dom, cuts[j], alphas[i])
                n_scored = s.get("n", s.get("candidate_gaps_scored", 0))
                ax.text(j, i, f"{pct(s['hit_rate'])}%\n({s['hits']}/{n_scored})",
                        ha="center", va="center", fontsize=8.5,
                        color="white" if mat[i, j] > 55 else "#1a202c")
        ax.set_title(f"{dom} — Lenient Co-Mention")
        ax.set_xlabel("Cutoff year")
        ax.set_ylabel("α (structural weight)")
        dump[dom] = {
            a: {str(c): {"hits": c5_setting(dom, c, a)["hits"],
                         "n": c5_setting(dom, c, a).get("n", c5_setting(dom, c, a).get("candidate_gaps_scored", 0)),
                         "lenient_pct": round(100 * c5_setting(dom, c, a)["hit_rate"], 2)}
                for c in cuts}
            for a in alphas
        }
    fig.colorbar(im, ax=axes, fraction=0.025, pad=0.03, label="lenient hit rate %")
    fig.subplots_adjust(wspace=0.22, right=0.87)
    fig.suptitle("Figure 7 — Lenient Hit Rate (%) by Fusion Weight α Across Cutoffs",
                 fontsize=13.5, y=1.01)
    fig.text(
        0.47, -0.05,
        "Source: component5/output/ablation_{NLP,COVID}.json, top-75 per cell. "
        "Lenient post-cutoff co-mention; α=0 = SPECTER-only (semantic), α=1 = Node2Vec-only (structural).",
        ha="center", va="top", fontsize=7.8,
    )
    DATA["fig7"] = dump
    save(fig, "fig7_alpha_heatmap.png")


# ---------------------------------------------------------------------------
# Figure 8 - alpha curves with random baseline (lenient)
# ---------------------------------------------------------------------------
def build_fig8():
    alpha_labels = ["0.0", "0.25", "0.5", "0.75", "1.0"]
    alphas = [0.0, 0.25, 0.5, 0.75, 1.0]
    fig, axes = plt.subplots(1, 2, figsize=(12.6, 5.1))
    dump = {}
    for col, dom in enumerate(("NLP", "COVID")):
        ax = axes[col]
        colors = ["#2b6cb0", "#ed8936", "#38a169"]
        placed: dict[int, list[float]] = {i: [] for i in range(len(alphas))}
        all_vals = [[100 * c5_setting(dom, c, a)["hit_rate"] for a in alpha_labels] for c in CUTS[dom]]
        for k, (c, vals) in enumerate(zip(CUTS[dom], all_vals)):
            ax.plot(alphas, vals, "-o", color=colors[k], linewidth=2, label=f"cutoff {c}")
            for i, (a, v) in enumerate(zip(alphas, vals)):
                above_blocked = any(0 < (other[i] - v) < 5.0 for other in all_vals)
                offset_y = -12 if (above_blocked and v > 5.0) else 7
                label_y = v + (2.0 if offset_y > 0 else -3.0)
                if any(abs(label_y - u) < 3.5 for u in placed[i]):
                    continue
                placed[i].append(label_y)
                ax.annotate(f"{v:.1f}", (a, v), textcoords="offset points",
                            xytext=(0, offset_y), ha="center", fontsize=7.8, color=colors[k])
        rand = np.mean([100 * c5_setting(dom, c, "random_baseline")["hit_rate"] for c in CUTS[dom]])
        ax.axhline(rand, ls="--", color="#718096", linewidth=1.5,
                   label=f"random ≈{rand:.2f}%")
        ax.set_xticks(alphas, ["0", "0.25", "0.5", "0.75", "1"])
        ax.set_xlabel("α (structural weight)")
        ax.set_ylabel("Lenient Hit Rate (%)")
        ax.set_title(f"{dom} — Lenient Co-Mention")
        ax.grid(alpha=0.25)
        ax.legend(fontsize=8.0, loc="upper right")
        ax.set_ylim(0, 108)
        dump[dom] = {
            "random_baseline_mean_pct": round(float(rand), 2),
            "cutoffs": {
                str(c): [round(100 * c5_setting(dom, c, a)["hit_rate"], 2) for a in alpha_labels]
                for c in CUTS[dom]
            },
        }
    fig.subplots_adjust(wspace=0.20)
    fig.suptitle("Figure 8 — Lenient Hit Rate vs Fusion Weight α", fontsize=13.5, y=1.01)
    fig.text(
        0.5, -0.05,
        "Source: component5/output/ablation_{NLP,COVID}.json (lenient post-cutoff co-mention). "
        "α=0 semantic-only; α=1 structural-only.\n"
        "Dashed line = 3-seed random baseline averaged across cutoffs.",
        ha="center", va="top", fontsize=7.8,
    )
    DATA["fig8"] = dump
    save(fig, "fig8_alpha_curves.png")


# ---------------------------------------------------------------------------
def build_pdf():
    pngs = ["fig3_extraction_backbones.png", "fig4_graph_growth.png",
            "fig5_hitrate_alpha05_baselines.png", "fig6_velocity_reranking.png",
            "fig7_alpha_heatmap.png", "fig8_alpha_curves.png"]
    out = FIG / "figures_3_8.pdf"
    with PdfPages(out) as pdf:
        cover = plt.figure(figsize=(11, 8.5))
        cover.text(0.08, 0.92, "Figures 3–8 — Pipeline Evaluation Results",
                   fontsize=20, weight="bold", va="top")
        lines = [
            "",
            "Scope: active corpus (2,800 NLP / 1,200 COVID-19) with cutoff-local views,",
            "lenient post-cutoff token co-mention hits (both entities' surface tokens",
            "co-occurring in a post-cutoff paper), and velocity re-ranking. Exact values",
            "are stored in figures/figure_data.json.",
            "",
            "Figure 3  Extraction backbones — SciBERT, RoBERTa & PubMedBERT (F1 & typed share)",
            "Figure 4  Cumulative graph growth, cutoff-local leakage-free views",
            "Figure 5  Lenient hit rate at α=0.5 vs ablation baselines",
            "Figure 6  Lenient velocity re-ranking vs fused ranking",
            "Figure 7  Lenient hit-rate heatmap over α × cutoff",
            "Figure 8  Lenient hit rate vs α with random baseline",
        ]
        cover.text(0.08, 0.87, "\n".join(lines), fontsize=11.5, va="top", family="monospace")
        cover.patch.set_alpha(0.0)
        pdf.savefig(cover); plt.close(cover)
        for name in pngs:
            img = plt.imread(FIG / name)
            h, w = img.shape[:2]
            f = plt.figure(figsize=(12, 12 * h / w))
            plt.imshow(img); plt.axis("off")
            pdf.savefig(f, bbox_inches="tight"); plt.close(f)
    print("wrote", out.relative_to(ROOT))


def main():
    parser = argparse.ArgumentParser(description="Rebuild paper Figures 3–8.")
    parser.add_argument("--fig3-only", action="store_true",
                        help="Rebuild only Figure 3 and update fig3 in figure_data.json.")
    args = parser.parse_args()

    if args.fig3_only:
        fig_data_path = FIG / "figure_data.json"
        if fig_data_path.exists():
            DATA.update(jload("figures/figure_data.json"))
        build_fig3()
        with fig_data_path.open("w", encoding="utf-8") as fh:
            json.dump(DATA, fh, indent=2)
        print("wrote", fig_data_path.relative_to(ROOT))
        return

    build_fig3()
    build_fig4()
    build_fig5()
    build_fig6()
    build_fig7()
    build_fig8()
    with (FIG / "figure_data.json").open("w", encoding="utf-8") as fh:
        json.dump(DATA, fh, indent=2)
    print("wrote", (FIG / "figure_data.json").relative_to(ROOT))
    build_pdf()


if __name__ == "__main__":
    main()
