#!/usr/bin/env python3
"""
Component 5 — Step 5: Evaluate ranked gaps via retrospective validation (lenient).

Uses the lenient post-cutoff co-mention check (matching OLDCODE/component5/05_evaluate.py):
a gap pair (u, v) counts as a hit if both entities' >=4-char surface tokens
co-occur in any post-cutoff paper's title/abstract.

Consumes the C1 cutoff-local views (via ``--canonical-source`` or
``COMP5_CANONICAL_SOURCE``) and the gap files produced by ``04_fuse_and_rank.py``
for each domain (NLP: 2021, 2022, 2023; COVID: 2020, 2021, 2022).

For each (domain, cutoff), runs:
    1. Alpha sweep: alpha in [0.0, 0.25, 0.5, 0.75, 1.0] — load the top-75
       gaps from 04 and score post-cutoff co-mention hit rate.
    2. Ablations:
       - structural_only = alpha=1.0 gaps
       - semantic_only   = alpha=0.0 gaps
       - random_baseline = shuffle alpha=0.5 gaps across seeds [42, 123, 456],
                           truncate each to top-75, report mean hit rate.

Output (all under ``common.output_dir()``, JSON written atomically):
    ablation_{domain}.json
    ablation_{domain}.md
    top_gaps_{domain}_latest.json   (top-10 at latest evaluated cutoff, alpha=0.5)

Runtime: CPU only, no torch/transformers/faiss needed (post-ranking eval).
Seeded: numpy.random.seed(42), random.seed(42).
"""
from __future__ import annotations

import argparse
import os
import random
import re
import sys
import time
import tracemalloc
from collections import defaultdict
from pathlib import Path
from typing import Any

import numpy as np

HERE = Path(__file__).resolve().parent
PROJECT_ROOT = HERE.parent
for _p in (str(PROJECT_ROOT), str(HERE)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import common  # noqa: E402
from baselines import token_overlap_baseline  # noqa: E402
from evaluation.validation_common import mcnemar, wilson_ci  # noqa: E402

ALPHA_SWEEP = list(common.ALPHAS)
ABLATION_SETTINGS = [
    ("structural_only", 1.0),
    ("semantic_only", 0.0),
    ("token_overlap", None),    # lexical baseline from shared candidate pool
    ("random_baseline", None),  # 10-seed draw from shared candidate pool
]

TOP_K_EVAL = common.TOP_K_EVAL  # 75
RANDOM_SEEDS = list(range(1, 11))  # 10 seeds (750 draws per cutoff)
DEGENERATE_WARN_PAIRS = 10


# ── lenient co-mention helpers (OLDCODE methodology) ──────────────────────

def _entity_surface_map(entities: list[dict]) -> dict[str, set[str]]:
    """canonical_id -> set of lowercase alphabetic surface tokens (>=4 chars)."""
    m: dict[str, set[str]] = defaultdict(set)
    for e in entities:
        canon = e.get("canonical_id", "")
        if not canon or canon == "None":
            continue
        surf = str(e.get("surface_form", "")).lower()
        for tok in re.findall(r"[a-z]+", surf):
            if len(tok) >= 4:
                m[canon].add(tok)
    return dict(m)


def _build_paper_index(papers: list[dict], cutoff: int) -> dict[str, set[str]]:
    """paper_id -> set of lowercase tokens (>=4 chars) for post-cutoff papers."""
    idx: dict[str, set[str]] = {}
    for rec in papers:
        yr = int(rec.get("year", 0) or 0)
        if yr <= cutoff:
            continue
        pid = str(rec.get("paper_id", ""))
        if not pid:
            continue
        txt = (str(rec.get("title", "")) + " " +
               str(rec.get("abstract", ""))).lower()
        idx[pid] = {t for t in re.findall(r"[a-z]+", txt) if len(t) >= 4}
    return idx


def _get_canonical_id_info(entities: list[dict],
                           crosswalk: dict | None = None) -> dict[str, dict]:
    """canonical_id -> {surface_form, type} (preferring crosswalk, else entities)."""
    info: dict[str, dict] = {}
    freq: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    type_counts: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    for e in entities:
        cid = e.get("canonical_id", "")
        if not cid:
            continue
        surf = e.get("surface_form", "")
        typ = e.get("type", "Other")
        freq[cid][surf] += 1
        type_counts[cid][typ] += 1
    for cid in freq:
        best_surf = max(freq[cid].keys(), key=lambda s: freq[cid][s])
        best_type = max(type_counts[cid].keys(), key=lambda t: type_counts[cid][t])
        info[cid] = {"surface_form": best_surf, "type": best_type}
    if crosswalk:
        for cid, cw in crosswalk.items():
            if isinstance(cw, dict):
                info[cid] = {
                    "surface_form": cw.get("surface_form") or info.get(cid, {}).get("surface_form", ""),
                    "type": cw.get("type") or info.get(cid, {}).get("type", "Other"),
                }
    return info


def check_materialization(u: str, v: str,
                          ent_surfaces: dict[str, set[str]],
                          paper_idx: dict[str, set[str]]) -> bool:
    """Return True if both u and v's surface tokens co-occur in any post-cutoff paper."""
    u_surf = ent_surfaces.get(u, set())
    v_surf = ent_surfaces.get(v, set())
    if not u_surf or not v_surf:
        return False
    for p_tokens in paper_idx.values():
        if u_surf & p_tokens and v_surf & p_tokens:
            return True
    return False


def load_gaps(gaps_path: Path) -> list[dict]:
    """Load a gaps JSON file. Returns list of gap dicts, or empty list on error."""
    if not gaps_path.exists():
        return []
    try:
        data = common.load_json(gaps_path)
        return data if isinstance(data, list) else []
    except Exception:
        return []


def evaluate_gaps(gap_list: list[dict], ent_surfaces: dict[str, set[str]],
                  paper_idx: dict[str, set[str]]) -> dict[str, Any]:
    """Score a list of gap dicts against post-cutoff paper index (lenient)."""
    hits = []
    misses = []
    for g in gap_list:
        u = g.get("entity_a", "")
        v = g.get("entity_b", "")
        if not u or not v:
            continue
        materialized = check_materialization(u, v, ent_surfaces, paper_idx)
        record: dict[str, Any] = {
            "entity_a": u,
            "entity_b": v,
            "materialized_post_cutoff": materialized,
        }
        for key in ("surface_form_a", "surface_form_b",
                    "structural_score", "semantic_score", "fused_score",
                    "alpha", "year", "pre_cutoff_cooccurrences"):
            if key in g:
                record[key] = g[key]
        if materialized:
            hits.append(record)
        else:
            misses.append(record)

    scored = len(hits) + len(misses)
    hit_rate = len(hits) / scored if scored > 0 else 0.0
    ci_lo, ci_hi = wilson_ci(len(hits), scored)
    return {
        "hits": len(hits),
        "misses": len(misses),
        "candidate_gaps_scored": scored,
        "hit_rate": round(hit_rate, 4),
        "ci95": [round(ci_lo, 4), round(ci_hi, 4)],
        "top_hits": hits[:TOP_K_EVAL],
        "top_misses": misses[:TOP_K_EVAL],
    }


def paired_mcnemar(res_a: dict[str, Any], res_b: dict[str, Any]) -> dict[str, Any]:
    """Paired McNemar test over candidate pairs shared between two top-K lists."""
    def _hit_map(res: dict[str, Any]) -> dict[str, bool]:
        out: dict[str, bool] = {}
        for row in res.get("top_hits", []):
            out[common.pair_key(row["entity_a"], row["entity_b"])] = True
        for row in res.get("top_misses", []):
            out[common.pair_key(row["entity_a"], row["entity_b"])] = False
        return out

    ma, mb = _hit_map(res_a), _hit_map(res_b)
    shared = sorted(set(ma) & set(mb))
    b = sum(1 for k in shared if ma[k] and not mb[k])
    c = sum(1 for k in shared if not ma[k] and mb[k])
    chi2, pval = mcnemar(b, c)
    return {
        "n_shared": len(shared),
        "b": b,
        "c": c,
        "chi2": round(chi2, 4),
        "p_value": round(pval, 6),
    }


def evaluate_random_baseline(gap_list: list[dict], ent_surfaces: dict[str, set[str]],
                             paper_idx: dict[str, set[str]],
                             seeds: list[int] = RANDOM_SEEDS) -> dict[str, Any]:
    """Draw TOP_K_EVAL random pairs from the shared candidate pool per seed."""
    if len(gap_list) < 2:
        return {
            "hits": 0, "misses": 0, "candidate_gaps_scored": 0,
            "hit_rate": 0.0, "ci95": [0.0, 0.0], "top_hits": [],
            "note": "fewer than 2 gaps for random baseline",
        }

    per_seed_results = []
    for seed in seeds:
        shuffled = list(gap_list)
        rng = random.Random(seed)
        rng.shuffle(shuffled)
        top_k_random = shuffled[:TOP_K_EVAL]
        per_seed_results.append(evaluate_gaps(top_k_random, ent_surfaces, paper_idx))

    hit_rates = [r["hit_rate"] for r in per_seed_results]
    total_hits = sum(int(r["hits"]) for r in per_seed_results)
    total_scored = sum(int(r["candidate_gaps_scored"]) for r in per_seed_results)
    pooled_hr = total_hits / total_scored if total_scored else 0.0
    ci_lo, ci_hi = wilson_ci(total_hits, total_scored)

    return {
        "hits": total_hits,
        "misses": total_scored - total_hits,
        "candidate_gaps_scored": total_scored,
        "hit_rate": round(pooled_hr, 4),
        "ci95": [round(ci_lo, 4), round(ci_hi, 4)],
        "per_seed_hit_rates": hit_rates,
        "top_hits": per_seed_results[0]["top_hits"] if per_seed_results else [],
        "seeds": list(seeds),
        "note": f"pooled over {len(seeds)} random draws of {TOP_K_EVAL} from candidate pool",
    }


# ── main evaluation per (domain, cutoff) ──────────────────────────────────

def evaluate_domain_cutoff(domain: str, cutoff: int, view: Any) -> dict[str, Any]:
    """Run lenient alpha sweep + ablations for one (domain, cutoff)."""
    t_start = time.time()

    entities = view.entities
    test_extracted = view.test_records("extracted")
    ent_surfaces = _entity_surface_map(entities)
    paper_idx = _build_paper_index(test_extracted, cutoff)

    print(f"    Loaded: {len(entities)} train entities, "
          f"{len(test_extracted)} post-cutoff extracted records")
    print(f"    Post-cutoff papers (year > {cutoff}): {len(paper_idx)}")
    if len(paper_idx) == 0:
        print("    [WARNING] No post-cutoff papers — all evaluations will be 0")

    sweep_results: dict[str, dict] = {}
    for alpha in ALPHA_SWEEP:
        gaps_path = common.gap_path(domain, cutoff, alpha)
        gaps = load_gaps(gaps_path)

        if not gaps:
            print(f"    [WARNING] No gaps file for alpha={alpha} at cutoff {cutoff}: "
                  f"{gaps_path.name} — skipping")
            sweep_results[str(alpha)] = {
                "hit_rate": 0.0, "hits": 0, "misses": 0,
                "candidate_gaps_scored": 0, "elapsed_seconds": 0.0,
                "top_hits": [], "note": "no gaps file",
            }
            continue

        top_gaps = gaps[:TOP_K_EVAL]
        if len(top_gaps) < DEGENERATE_WARN_PAIRS:
            print(f"    [WARNING] Only {len(top_gaps)} gaps for alpha={alpha} "
                  f"at cutoff {cutoff} (fewer than {DEGENERATE_WARN_PAIRS})")

        t0 = time.time()
        result = evaluate_gaps(top_gaps, ent_surfaces, paper_idx)
        result["elapsed_seconds"] = round(time.time() - t0, 2)
        result["alpha"] = alpha
        result["gaps_file"] = gaps_path.name
        sweep_results[str(alpha)] = result

        print(f"    alpha={alpha}: hit_rate={result['hit_rate']:.2%} "
              f"({result['hits']}/{result['candidate_gaps_scored']}) "
              f"time={result['elapsed_seconds']}s")

    ablation_results: dict[str, dict] = {}

    structural = sweep_results.get("1.0", {}).copy()
    structural["setting"] = "structural_only"
    ablation_results["structural_only"] = structural

    semantic = sweep_results.get("0.0", {}).copy()
    semantic["setting"] = "semantic_only"
    ablation_results["semantic_only"] = semantic

    cand_path = common.candidate_path(domain, cutoff)
    cand_pool = load_gaps(cand_path)
    pool_source = cand_path.name
    if not cand_pool:
        cand_path = common.gap_path(domain, cutoff, 0.5)
        cand_pool = load_gaps(cand_path)
        pool_source = cand_path.name

    if cand_pool:
        t0 = time.time()
        lex_pairs = token_overlap_baseline(domain, cutoff, cand_pool, view, top_k=TOP_K_EVAL)
        lex_result = evaluate_gaps(lex_pairs, ent_surfaces, paper_idx)
        lex_result["elapsed_seconds"] = round(time.time() - t0, 2)
        lex_result["setting"] = "token_overlap"
        lex_result["pool"] = pool_source
        ablation_results["token_overlap"] = lex_result
        print(f"    token_overlap: hit_rate={lex_result['hit_rate']:.2%} "
              f"({lex_result['hits']}/{lex_result['candidate_gaps_scored']}) "
              f"CI95={lex_result['ci95']}")

        t0 = time.time()
        random_result = evaluate_random_baseline(cand_pool, ent_surfaces, paper_idx)
        random_result["elapsed_seconds"] = round(time.time() - t0, 2)
        random_result["setting"] = "random_baseline"
        random_result["pool"] = pool_source
        ablation_results["random_baseline"] = random_result
        print(f"    random_baseline: hit_rate={random_result['hit_rate']:.2%} "
              f"({random_result['hits']}/{random_result['candidate_gaps_scored']}) "
              f"CI95={random_result['ci95']} seeds={len(random_result['seeds'])}")
    else:
        for name in ("token_overlap", "random_baseline"):
            ablation_results[name] = {
                "hit_rate": 0.0, "hits": 0, "misses": 0,
                "candidate_gaps_scored": 0, "ci95": [0.0, 0.0],
                "elapsed_seconds": 0.0, "top_hits": [], "setting": name,
                "note": "no candidate pool file",
            }

    ablation_results["mcnemar_sem_vs_token"] = paired_mcnemar(
        semantic, ablation_results["token_overlap"])
    ablation_results["mcnemar_sem_vs_alpha05"] = paired_mcnemar(
        semantic, sweep_results.get("0.5", {}))

    elapsed = time.time() - t_start
    print(f"    Cutoff {cutoff} done in {elapsed:.1f}s")

    return {
        "cutoff_year": cutoff,
        "post_cutoff_range": f"{cutoff + 1}–{common.LATEST_YEAR[domain]}",
        "alpha_sweep": sweep_results,
        "ablations": ablation_results,
        "elapsed_seconds": round(elapsed, 2),
    }


# ── writers ─────────────────────────────────────────────────────────────────

def write_ablation_md(domain: str, cutoffs: list[int],
                      restructured: dict[str, dict], view: Any,
                      latest_cutoff: int, md_path: Path) -> None:
    settings_order = [str(a) for a in ALPHA_SWEEP] + [s[0] for s in ABLATION_SETTINGS]

    lines = [
        f"# Component 5 — Ablation Results: {domain}",
        "",
        f"**Domain:** {domain}  ",
        f"**Gap source:** `04_fuse_and_rank.py` (FAISS-ranked, top-{TOP_K_EVAL} per setting)  ",
        "**Validation:** Post-cutoff co-mention check (lenient, OLDCODE methodology)  ",
        f"**Canonical source:** `{common.canonical_source()}`  ",
        f"**Generated:** {time.strftime('%Y-%m-%d %H:%M:%S')}  ",
        "",
        "## Hit Rate by Setting × Cutoff",
        "",
        "| Setting | " + " | ".join(f"Cutoff {c}" for c in cutoffs) + " |",
        "|---|" + "---|" * len(cutoffs),
    ]

    best_per_cutoff: dict[int, float] = {}
    for cutoff in cutoffs:
        c_data = restructured.get(str(cutoff), {})
        best_per_cutoff[cutoff] = max(
            (c_data.get(s, {}).get("hit_rate", 0.0) for s in settings_order),
            default=0.0,
        )

    display_names = {
        "0.0": "α=0.0 (semantic-only)",
        "0.25": "α=0.25",
        "0.5": "α=0.5 (default)",
        "0.75": "α=0.75",
        "1.0": "α=1.0 (structural-only)",
        "token_overlap": "token_overlap (lexical)",
    }

    for setting in settings_order:
        cells = []
        for cutoff in cutoffs:
            val = restructured.get(str(cutoff), {}).get(setting)
            if val is None:
                cells.append("—")
            else:
                hr = val.get("hit_rate", 0.0)
                h = val.get("hits", 0)
                s = val.get("candidate_gaps_scored", 0)
                ci = val.get("ci95")
                ci_txt = f" [{ci[0]:.1%}, {ci[1]:.1%}]" if ci else ""
                cell = f"{hr:.1%} ({h}/{s}){ci_txt}"
                if hr == best_per_cutoff.get(cutoff, -1) and hr > 0:
                    cell = f"**{cell}**"
                cells.append(cell)
        lines.append(f"| {display_names.get(setting, setting)} | " + " | ".join(cells) + " |")

    lines += [
        "",
        f"## Top Gaps — Latest Cutoff {latest_cutoff} (alpha=0.5)",
        "",
    ]

    top_gaps_path = common.gap_path(domain, latest_cutoff, 0.5)
    top_gaps = load_gaps(top_gaps_path)[:10]
    if top_gaps:
        canon_info = _get_canonical_id_info(view.entities, view.crosswalk)
        lines.append("| Rank | Entity A | Entity B | Structural | Semantic | Fused |")
        lines.append("|---|---|---|---|---|---|")
        for i, g in enumerate(top_gaps, 1):
            u = g.get("entity_a", "")
            v = g.get("entity_b", "")
            info_u = canon_info.get(u, {})
            info_v = canon_info.get(v, {})
            lines.append(
                f"| {i} | {u}<br><small>{info_u.get('surface_form', g.get('surface_form_a', ''))} "
                f"[{info_u.get('type', '')}]</small> | "
                f"{v}<br><small>{info_v.get('surface_form', g.get('surface_form_b', ''))} "
                f"[{info_v.get('type', '')}]</small> | "
                f"{g.get('structural_score', 0):.4f} | "
                f"{g.get('semantic_score', 0):.4f} | "
                f"{g.get('fused_score', 0):.4f} |"
            )
    else:
        lines.append(f"(No gaps file for {domain} {latest_cutoff} alpha=0.5)")

    lines += [
        "",
        "## Notes",
        "",
        f"- **Alpha sweep:** {ALPHA_SWEEP}  ",
        f"- **Ablations:** {', '.join(s[0] for s in ABLATION_SETTINGS)}  ",
        f"- **Top-K evaluated per setting:** {TOP_K_EVAL}  ",
        f"- **Random baseline seeds:** {RANDOM_SEEDS}  ",
        "- **Bold cells** indicate the best hit rate for that cutoff.  ",
        "- **Structural-only** (α=1.0) and **semantic-only** (α=0.0) are included in the alpha sweep.  ",
        "- **Random baseline** draws top-75 across seeds 1..10 from the filtered unlinked candidate pool and reports pooled hit rate and 95% Wilson CI.  ",
        "- **Token-overlap** ranks the same filtered candidate pool by Jaccard overlap of ≥4-character surface-form tokens (top-75).  ",
        "",
        "## Input Files",
        "",
        "Gap files: `component5/output/gaps/{domain}_{cutoff}_alpha{alpha}.json` (from 04)  ",
        "Cutoff views: `preprocessing/output/{domain}_{cutoff}_{train,test}/`  ",
        "",
    ]
    md_path.write_text("\n".join(lines), encoding="utf-8")


def write_top_gaps(domain: str, view: Any, latest_cutoff: int,
                   out_path: Path) -> bool:
    """Write top-10 gaps for the latest evaluated cutoff at alpha=0.5."""
    top_gaps_path = common.gap_path(domain, latest_cutoff, 0.5)
    top_gaps = load_gaps(top_gaps_path)[:10]
    if not top_gaps:
        return False
    canon_info = _get_canonical_id_info(view.entities, view.crosswalk)
    enriched = []
    for g in top_gaps:
        u = g.get("entity_a", "")
        v = g.get("entity_b", "")
        enriched.append({
            "entity_a": u,
            "entity_b": v,
            "surface_form_a": canon_info.get(u, {}).get("surface_form") or g.get("surface_form_a", ""),
            "surface_form_b": canon_info.get(v, {}).get("surface_form") or g.get("surface_form_b", ""),
            "type_a": canon_info.get(u, {}).get("type", ""),
            "type_b": canon_info.get(v, {}).get("type", ""),
            "structural_score": g.get("structural_score"),
            "semantic_score": g.get("semantic_score"),
            "fused_score": g.get("fused_score"),
            "alpha": g.get("alpha", 0.5),
            "year": g.get("year", latest_cutoff),
        })
    common.write_json_atomic(out_path, enriched)
    return True


# ── main ───────────────────────────────────────────────────────────────────

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Component 5 Step 5 — evaluate gaps via lenient retrospective validation")
    parser.add_argument("--canonical-source", type=str, default=None,
                        help="root of C1 cutoff views (preprocessing/output); "
                             "sets COMP5_CANONICAL_SOURCE")
    parser.add_argument("--domain", type=str, choices=list(common.CUTOFFS),
                        help="single domain (default: both)")
    parser.add_argument("--cutoff", type=int,
                        help="single cutoff year (default: all for domain)")
    parser.add_argument("--force", action="store_true",
                        help="redo evaluation even if ablation JSON exists")
    args = parser.parse_args()

    if args.canonical_source:
        os.environ["COMP5_CANONICAL_SOURCE"] = str(
            Path(args.canonical_source).resolve())
    common.require_cutoff_mode()

    tracemalloc.start()
    t_start = time.time()
    np.random.seed(42)
    random.seed(42)

    domains = [args.domain] if args.domain else list(common.CUTOFFS)
    out_dir = common.output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)

    for domain in domains:
        all_cutoffs = list(common.cutoffs_for(domain))
        if args.cutoff is not None:
            if args.cutoff not in all_cutoffs:
                raise ValueError(
                    f"cutoff {args.cutoff} not valid for {domain}: {all_cutoffs}")
            cutoffs = [args.cutoff]
        else:
            cutoffs = all_cutoffs

        print(f"\n{'=' * 60}")
        print(f"  Domain: {domain}   cutoffs: {cutoffs}")
        print(f"{'=' * 60}")

        missing_files: list[str] = []
        for cutoff in cutoffs:
            for alpha in ALPHA_SWEEP:
                gp = common.gap_path(domain, cutoff, alpha)
                if not gp.exists():
                    missing_files.append(str(gp))
        if missing_files and not args.force:
            raise FileNotFoundError(
                f"Missing gaps files for {domain}. Run 04_fuse_and_rank.py first.\n"
                + "\n".join(f"  - {m}" for m in missing_files[:5])
                + (f"\n  ... (+{len(missing_files) - 5} more)" if len(missing_files) > 5 else "")
            )

        ablation_json = out_dir / f"ablation_{domain}.json"
        existing: dict[str, Any] = {}
        if ablation_json.exists():
            try:
                existing = common.load_json(ablation_json)
            except Exception:
                existing = {}

        restructured: dict[str, dict] = {}
        for k, v in existing.items():
            if k != "_metadata" and isinstance(v, dict):
                restructured[k] = v

        views: dict[int, Any] = {}
        for cutoff in cutoffs:
            key = str(cutoff)
            print(f"\n  Cutoff year: {cutoff}")
            if not args.force and key in restructured:
                print(f"    Already evaluated (cutoff {cutoff} in ablation JSON) "
                      "— skipping (use --force to redo)")
                continue

            view = common.CutoffView(domain, cutoff)
            view.validate()
            views[cutoff] = view
            cr = evaluate_domain_cutoff(domain, cutoff, view)
            restructured[key] = {
                **cr["alpha_sweep"],
                **cr["ablations"],
            }

        evaluated_cutoffs = sorted(int(k) for k in restructured if str(k).isdigit())
        restructured["_metadata"] = {
            "domain": domain,
            "cutoffs_evaluated": evaluated_cutoffs,
            "alpha_sweep": ALPHA_SWEEP,
            "ablations": [s[0] for s in ABLATION_SETTINGS],
            "validation_mode": "lenient",
            "primary_metric": "lenient_co_mention",
            "top_k_evaluated": TOP_K_EVAL,
            "random_seeds": RANDOM_SEEDS,
            "canonical_source": str(common.canonical_source()),
            "generated_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
        }
        common.write_json_atomic(ablation_json, restructured)
        print(f"\n  Ablation JSON: {ablation_json}")

        latest_cutoff = max(evaluated_cutoffs) if evaluated_cutoffs else max(cutoffs)
        if latest_cutoff not in views:
            views[latest_cutoff] = common.CutoffView(domain, latest_cutoff)
            views[latest_cutoff].validate()

        md_path = out_dir / f"ablation_{domain}.md"
        write_ablation_md(domain, evaluated_cutoffs, restructured,
                          views[latest_cutoff], latest_cutoff, md_path)
        print(f"  Ablation markdown: {md_path}")

        top10_out_path = out_dir / f"top_gaps_{domain}_latest.json"
        if write_top_gaps(domain, views[latest_cutoff], latest_cutoff, top10_out_path):
            print(f"  Top-10 latest gaps: {top10_out_path}")
        else:
            print(f"  [WARNING] No gaps file for {domain} {latest_cutoff} alpha=0.5 — "
                  "skipping top_gaps output")

    elapsed_total = time.time() - t_start
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    print(f"\n{'=' * 60}")
    print(f"  Done.  Total time: {elapsed_total:.1f}s")
    print(f"  Peak memory: {peak / 1024 / 1024:.1f} MiB")
    print(f"{'=' * 60}")


if __name__ == "__main__":
    main()
