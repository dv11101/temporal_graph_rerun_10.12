#!/usr/bin/env python3
"""Component 6 — Step 4: Evaluate velocity re-ranking via lenient validation.

Uses the lenient post-cutoff co-mention check (matching
OLDCODE/component6/04_evaluate.py): a pair (u, v) counts as a hit if both
entities' >=4-char surface tokens co-occur in any post-cutoff paper's
title/abstract.

Evaluates up to five settings per (domain, cutoff) using C1 cutoff-local views:
  1. fused_only_alpha0       C5 alpha=0 gaps (top-75)
  2. fusion_control_alpha05  C5 alpha=0.5 gaps (top-75)
  3. velocity_corrected      C6 rolling cutoff-local velocity reranked (top-75)
  4. velocity_legacy         C6 legacy endpoint reranked (if present)
  5. random_baseline         3-seed ([42, 123, 456]) random top-75 draw

Output (under ``component6/output/`` or ``COMP6_OUTPUT_DIR``, atomic writes):
  - ablation_velocity_{domain}.json
  - ablation_velocity_{domain}.md
  - top_velocity_gaps_{domain}_latest.json

Runtime: CPU only.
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

import component5.common as c5  # noqa: E402
from component6 import common as c  # noqa: E402
from evaluation.validation_common import mcnemar, wilson_ci  # noqa: E402

TOP_K_EVAL = c.TOP_K_EVAL  # 75
RANDOM_SEEDS = list(c.RANDOM_SEEDS)  # [1..10] -> 750 draws per cutoff
DEGENERATE_WARN_PAIRS = 10

SETTINGS = (
    "fused_only_alpha0",
    "fusion_control_alpha05",
    "velocity_corrected",
    "velocity_legacy",
    "random_baseline",
)

DISPLAY = {
    "fused_only_alpha0": "fused_only alpha=0 (C5)",
    "fusion_control_alpha05": "fusion control alpha=0.5 (C5)",
    "velocity_corrected": "velocity corrected (C6 re-ranked)",
    "velocity_legacy": "velocity legacy (2022–2024 endpoint)",
    "random_baseline": "random_baseline",
}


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


def _load_pairs(path: Path, label: str, *, required: bool = True) -> list[dict]:
    """Load a gap/rerank JSON list."""
    if not path.exists():
        if not required:
            return []
        raise FileNotFoundError(
            f"{label} file missing: {path}\n"
            "Run component5/04_fuse_and_rank.py and component6/01–03 "
            "with the matching --canonical-source first."
        )
    data = c.load_json(path)
    if not isinstance(data, list):
        raise ValueError(f"{label} file must be a JSON list: {path}")
    return data


def evaluate_gaps(gap_list: list[dict], ent_surfaces: dict[str, set[str]],
                  paper_idx: dict[str, set[str]]) -> dict[str, Any]:
    """Score a list of gap dicts against post-cutoff paper index (lenient)."""
    hits = []
    misses = []
    for g in gap_list:
        u = str(g.get("entity_a", ""))
        v = str(g.get("entity_b", ""))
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
                    "alpha", "year", "vel_u", "vel_v", "priority"):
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
        "n": scored,
        "hits": len(hits),
        "misses": len(misses),
        "candidate_gaps_scored": scored,
        "hit_rate": round(hit_rate, 4),
        "ci95": [round(ci_lo, 4), round(ci_hi, 4)],
        "top_hits": hits[:TOP_K_EVAL],
        "top_misses": misses[:TOP_K_EVAL],
    }


def _paired_mcnemar(res_a: dict[str, Any], res_b: dict[str, Any]) -> dict[str, Any]:
    def _hit_map(res: dict[str, Any]) -> dict[str, bool]:
        out: dict[str, bool] = {}
        for row in res.get("top_hits", []):
            out[c.pair_key(row["entity_a"], row["entity_b"])] = True
        for row in res.get("top_misses", []):
            out[c.pair_key(row["entity_a"], row["entity_b"])] = False
        return out

    ma, mb = _hit_map(res_a), _hit_map(res_b)
    shared = sorted(set(ma) & set(mb))
    b = sum(1 for k in shared if ma[k] and not mb[k])
    c_cnt = sum(1 for k in shared if not ma[k] and mb[k])
    chi2, pval = mcnemar(b, c_cnt)
    return {
        "n_shared": len(shared),
        "b": b,
        "c": c_cnt,
        "chi2": round(chi2, 4),
        "p_value": round(pval, 6),
    }


def evaluate_random_baseline(gap_list: list[dict], ent_surfaces: dict[str, set[str]],
                             paper_idx: dict[str, set[str]],
                             seeds: list[int] = RANDOM_SEEDS) -> dict[str, Any]:
    """Random draw of TOP_K_EVAL from candidate pool, pooled over seeds."""
    if len(gap_list) < 2:
        return {
            "n": 0, "hits": 0, "misses": 0, "candidate_gaps_scored": 0,
            "hit_rate": 0.0, "ci95": [0.0, 0.0], "top_hits": [],
            "note": "fewer than 2 gaps for random baseline",
        }

    per_seed_results = []
    for seed in seeds:
        rng = random.Random(seed)
        shuffled = list(gap_list)
        rng.shuffle(shuffled)
        per_seed_results.append(
            evaluate_gaps(shuffled[:TOP_K_EVAL], ent_surfaces, paper_idx)
        )

    hit_rates = [r["hit_rate"] for r in per_seed_results]
    total_hits = sum(int(r["hits"]) for r in per_seed_results)
    total_scored = sum(int(r["candidate_gaps_scored"]) for r in per_seed_results)
    pooled_hr = total_hits / total_scored if total_scored else 0.0
    ci_lo, ci_hi = wilson_ci(total_hits, total_scored)

    return {
        "n": total_scored,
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


def _empty_result(setting: str, pool: Path) -> dict[str, Any]:
    return {
        "n": 0,
        "hit_rate": 0.0,
        "hits": 0,
        "misses": 0,
        "candidate_gaps_scored": 0,
        "elapsed_seconds": 0.0,
        "top_hits": [],
        "setting": setting,
        "pool": str(pool),
        "note": "no gaps available",
    }


def _complete(result: Any) -> bool:
    return isinstance(result, dict) and all(
        s in result for s in ("fused_only_alpha0", "fusion_control_alpha05",
                              "velocity_corrected", "random_baseline")
    )


# ── main evaluation per (domain, cutoff) ──────────────────────────────────

def evaluate_domain_cutoff(domain: str, cutoff: int, view: Any) -> dict[str, dict]:
    """Run lenient validation for fused vs velocity vs random at one cutoff."""
    t0 = time.time()
    entities = view.entities
    test_extracted = view.test_records("extracted")
    ent_surfaces = _entity_surface_map(entities)
    paper_idx = _build_paper_index(test_extracted, cutoff)

    print(f"    Loaded: {len(entities)} train entities, "
          f"{len(test_extracted)} post-cutoff extracted records")
    print(f"    Post-cutoff papers (year > {cutoff}): {len(paper_idx)}")
    if len(paper_idx) == 0:
        print("    [WARNING] No post-cutoff papers — all evaluations will be 0")

    results: dict[str, dict] = {}

    def run_setting(name: str, path: Path, alpha: float, *, required: bool = True) -> list[dict]:
        all_pairs = _load_pairs(path, name, required=required)
        if not all_pairs:
            results[name] = _empty_result(name, path)
            print(f"    {name}: skipped (missing {path.name})")
            return []
        top_pairs = all_pairs[:TOP_K_EVAL]
        if len(top_pairs) < DEGENERATE_WARN_PAIRS:
            print(f"    [WARNING] Only {len(top_pairs)} pairs for {name} at cutoff {cutoff}")
        ts = time.time()
        r = evaluate_gaps(top_pairs, ent_surfaces, paper_idx)
        r["elapsed_seconds"] = round(time.time() - ts, 2)
        r["setting"] = name
        r["alpha"] = alpha
        r["pool"] = str(path)
        results[name] = r
        print(f"    {name}: hit_rate={r['hit_rate']:.2%} "
              f"({r['hits']}/{r['candidate_gaps_scored']})")
        return all_pairs

    fused0 = run_setting(
        "fused_only_alpha0",
        c5.gap_path(domain, cutoff, c.HEADLINE_ALPHA),
        c.HEADLINE_ALPHA,
    )
    run_setting(
        "fusion_control_alpha05",
        c5.gap_path(domain, cutoff, c.FUSION_CONTROL_ALPHA),
        c.FUSION_CONTROL_ALPHA,
    )
    vel_corrected = run_setting(
        "velocity_corrected",
        c.rerank_path(domain, cutoff, c.HEADLINE_ALPHA),
        c.HEADLINE_ALPHA,
    )
    run_setting(
        "velocity_legacy",
        c.rerank_path(domain, cutoff, c.HEADLINE_ALPHA, legacy=True),
        c.HEADLINE_ALPHA,
        required=False,
    )

    cand_path = c5.candidate_path(domain, cutoff)
    if cand_path.exists():
        pool = _load_pairs(cand_path, "candidate pool", required=False)
        pool_path = cand_path
    else:
        pool = vel_corrected if vel_corrected else fused0
        pool_path = c.rerank_path(domain, cutoff, c.HEADLINE_ALPHA)

    if pool:
        ts = time.time()
        rand = evaluate_random_baseline(pool, ent_surfaces, paper_idx)
        rand["elapsed_seconds"] = round(time.time() - ts, 2)
        rand["setting"] = "random_baseline"
        rand["pool"] = str(pool_path)
        results["random_baseline"] = rand
        print(f"    random_baseline: hit_rate={rand['hit_rate']:.2%} "
              f"({rand['hits']}/{rand['candidate_gaps_scored']}) "
              f"CI95={rand['ci95']} seeds={len(rand['seeds'])}")
    else:
        results["random_baseline"] = _empty_result("random_baseline", pool_path)

    results["mcnemar_vel_vs_fused0"] = _paired_mcnemar(
        results["velocity_corrected"], results["fused_only_alpha0"]
    )

    print(f"    cutoff {cutoff} done in {time.time() - t0:.1f}s")
    return results


# ── writers ─────────────────────────────────────────────────────────────────

def write_ablation_md(domain: str, by_cutoff: dict[str, dict],
                      metadata: dict[str, Any], view: Any,
                      latest_cutoff: int, path: Path) -> None:
    cutoffs = sorted(by_cutoff, key=lambda k: int(k))
    lines = [
        f"# Component 6 — Ablation Results (Lenient): {domain}",
        "",
        f"**Domain:** {domain}  ",
        f"**Cutoffs:** {', '.join(cutoffs)}  ",
        f"**Top-K per setting:** {TOP_K_EVAL}  ",
        f"**Canonical source:** `{metadata['canonical_source']}`  ",
        f"**Citation path:** {metadata['citation_path']}  ",
        f"**Velocity window (corrected):** {metadata['window']['corrected']}  ",
        "**Validation:** Post-cutoff co-mention check (lenient, OLDCODE methodology)  ",
        f"**Generated:** {metadata['generated_at']}  ",
        "",
        "## Hit Rate by Setting × Cutoff",
        "",
        "| Setting | " + " | ".join(f"Cutoff {k}" for k in cutoffs) + " |",
        "|---|" + "---|" * len(cutoffs),
    ]

    best = {
        k: max((by_cutoff[k].get(s, {}).get("hit_rate", 0.0) for s in SETTINGS),
               default=0.0)
        for k in cutoffs
    }
    for name in SETTINGS:
        cells = []
        for k in cutoffs:
            val = by_cutoff[k].get(name)
            if val is None or val.get("candidate_gaps_scored", 0) == 0:
                cells.append("—")
            else:
                hr = val.get("hit_rate", 0.0)
                h = val.get("hits", 0)
                s = val.get("candidate_gaps_scored", 0)
                cell = f"{hr:.1%} ({h}/{s})"
                if hr == best[k] and hr > 0:
                    cell = f"**{cell}**"
                cells.append(cell)
        lines.append(f"| {DISPLAY[name]} | " + " | ".join(cells) + " |")

    lines += [
        "",
        f"## Top Velocity Gaps — Latest Cutoff {latest_cutoff}",
        "",
    ]

    vel_latest_path = c.rerank_path(domain, latest_cutoff, c.HEADLINE_ALPHA)
    vel_gaps = _load_pairs(vel_latest_path, "latest velocity gaps", required=False)[:10]
    if vel_gaps:
        crosswalk = view.crosswalk
        lines.append("| Rank | Entity A | Entity B | Fused | vel_u | vel_v | Priority |")
        lines.append("|---|---|---|---|---|---|---|")
        for i, g in enumerate(vel_gaps, 1):
            u = str(g.get("entity_a", ""))
            v = str(g.get("entity_b", ""))
            iu, iv = crosswalk.get(u, {}), crosswalk.get(v, {})
            sf_u = iu.get("surface_form") or g.get("surface_form_a", "")
            sf_v = iv.get("surface_form") or g.get("surface_form_b", "")
            lines.append(
                f"| {i} | {u}<br><small>{sf_u} [{iu.get('type', '')}]</small> | "
                f"{v}<br><small>{sf_v} [{iv.get('type', '')}]</small> | "
                f"{g.get('fused_score', 0):.4f} | "
                f"{g.get('vel_u', 0):.4f} | "
                f"{g.get('vel_v', 0):.4f} | "
                f"{g.get('priority', 0):.4f} |"
            )
    else:
        lines.append(f"(No velocity gaps file for {domain} {latest_cutoff})")

    lines += [
        "",
        "## Notes",
        "",
        f"- **Validation mode:** lenient post-cutoff co-mention (Eq. 18, matching OLDCODE).",
        f"- **Random baseline** draws {TOP_K_EVAL} pairs uniformly across seeds {RANDOM_SEEDS}.",
        "- **Bold cells** indicate the best hit rate for that cutoff.",
        "",
    ]
    path.write_text("\n".join(lines), encoding="utf-8")


def build_top10(domain: str, cutoff: int, view: Any,
                by_cutoff: dict[str, dict]) -> list[dict]:
    """Top-10 corrected velocity pairs at the latest evaluated cutoff."""
    source = c.rerank_path(domain, cutoff, c.HEADLINE_ALPHA)
    pairs = _load_pairs(source, "corrected reranked gaps")[:10]
    crosswalk = view.crosswalk
    scored = (by_cutoff.get(str(cutoff), {}).get("velocity_corrected") or {})
    hit_map = {}
    for bucket in ("top_hits", "top_misses"):
        for r in scored.get(bucket, []):
            hit_map[c.pair_key(str(r.get("entity_a", "")), str(r.get("entity_b", "")))] = bool(
                r.get("materialized_post_cutoff")
            )

    enriched: list[dict[str, Any]] = []
    for rank, g in enumerate(pairs, 1):
        u, v = str(g.get("entity_a", "")), str(g.get("entity_b", ""))
        iu, iv = crosswalk.get(u, {}), crosswalk.get(v, {})
        row: dict[str, Any] = {
            "rank": rank,
            "entity_a": u,
            "entity_b": v,
            "surface_form_a": iu.get("surface_form") or g.get("surface_form_a", ""),
            "surface_form_b": iv.get("surface_form") or g.get("surface_form_b", ""),
            "type_a": iu.get("type", ""),
            "type_b": iv.get("type", ""),
            "structural_score": g.get("structural_score"),
            "semantic_score": g.get("semantic_score"),
            "fused_score": g.get("fused_score"),
            "vel_u": g.get("vel_u"),
            "vel_v": g.get("vel_v"),
            "priority": g.get("priority"),
            "alpha": g.get("alpha", c.HEADLINE_ALPHA),
            "year": g.get("year", cutoff),
            "cutoff": cutoff,
            "velocity_path": str(source),
        }
        key = c.pair_key(u, v)
        if key in hit_map:
            row["materialized_post_cutoff"] = hit_map[key]
        enriched.append(row)
    return enriched


# ── main ────────────────────────────────────────────────────────────────────

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Component 6 Step 4 — lenient validation of velocity re-ranking"
    )
    parser.add_argument("--force", action="store_true",
                        help="redo evaluation even if cutoff is in ablation JSON")
    parser.add_argument("--domain", type=str, choices=list(c.CUTOFFS),
                        help="single domain (default: both)")
    parser.add_argument("--cutoff", type=int,
                        help="single cutoff year (default: all for domain)")
    parser.add_argument("--canonical-source", type=str, default=None,
                        help="root of C1 cutoff views (preprocessing/output); "
                             "sets COMP6_CANONICAL_SOURCE before validation")
    args = parser.parse_args()

    if args.canonical_source:
        resolved = str(Path(args.canonical_source).resolve())
        os.environ["COMP6_CANONICAL_SOURCE"] = resolved
        os.environ["COMP5_CANONICAL_SOURCE"] = resolved

    tracemalloc.start()
    t_start = time.time()
    np.random.seed(42)
    random.seed(c.SEED)

    domains = [args.domain] if args.domain else list(c.CUTOFFS)
    out_dir = c.output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)

    for domain in domains:
        valid_cutoffs = list(c.cutoffs_for(domain))
        requested = [args.cutoff] if args.cutoff is not None else list(valid_cutoffs)
        if args.cutoff is not None and args.cutoff not in valid_cutoffs:
            raise ValueError(
                f"cutoff {args.cutoff} not valid for {domain}: {valid_cutoffs}")

        print(f"\n{'=' * 64}")
        print(f"  Domain: {domain}   cutoffs: {requested}")
        print(f"{'=' * 64}")

        ablation_json = c.ablation_path(domain)
        existing: dict[str, Any] = {}
        if ablation_json.exists():
            loaded = c.load_json(ablation_json)
            if isinstance(loaded, dict):
                existing = loaded

        domain_results: dict[int, dict[str, dict]] = {}
        views: dict[int, Any] = {}
        for cutoff in requested:
            key = str(cutoff)
            previous = existing.get(key)
            if not args.force and _complete(previous):
                print(f"\n  Cutoff {cutoff}: already evaluated — skipping "
                      "(use --force to redo)")
                domain_results[cutoff] = previous
                continue

            print(f"\n  Cutoff {cutoff}")
            view = c.view(domain, cutoff)
            views[cutoff] = view
            domain_results[cutoff] = evaluate_domain_cutoff(domain, cutoff, view)

        by_cutoff: dict[str, dict[str, dict]] = {
            str(k): domain_results[k] for k in sorted(domain_results)
        }
        for key, value in existing.items():
            if (key != "_metadata" and key not in by_cutoff
                    and str(key).isdigit() and int(key) in valid_cutoffs
                    and isinstance(value, dict) and _complete(value)):
                by_cutoff[key] = value
        by_cutoff = {k: by_cutoff[k] for k in sorted(by_cutoff, key=lambda x: int(x))}

        metadata: dict[str, Any] = {
            "domain": domain,
            "validation_mode": "lenient",
            "primary_metric": "lenient_co_mention",
            "top_k": TOP_K_EVAL,
            "seeds": RANDOM_SEEDS,
            "headline_alpha": c.HEADLINE_ALPHA,
            "fusion_control": c.FUSION_CONTROL_ALPHA,
            "citation_path": c.citation_path(domain),
            "window": {
                "corrected": (f"W(c)=[c-{c.WINDOW_YEARS - 1}, c], "
                              f"K={c.WINDOW_YEARS}, mean-of-deltas"),
                "window_years": c.WINDOW_YEARS,
                "legacy": f"{c.LEGACY_WINDOW[0]}–{c.LEGACY_WINDOW[1]} endpoint",
            },
            "canonical_source": str(c.canonical_source()),
            "settings": list(SETTINGS),
            "cutoffs_evaluated": [int(k) for k in by_cutoff],
            "generated_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
            "seconds": round(time.time() - t_start, 3),
        }
        payload: dict[str, Any] = dict(by_cutoff)
        payload["_metadata"] = metadata
        c.write_json_atomic(ablation_json, payload)
        print(f"\n  Ablation JSON: {ablation_json}")

        latest = max(int(k) for k in by_cutoff)
        if latest not in views:
            views[latest] = c.view(domain, latest)

        write_ablation_md(domain, by_cutoff, metadata, views[latest],
                          latest, c.ablation_md_path(domain))
        print(f"  Ablation markdown: {c.ablation_md_path(domain)}")

        top10 = build_top10(domain, latest, views[latest], by_cutoff)
        c.write_json_atomic(c.top_gaps_path(domain), top10)
        print(f"  Top-10 corrected gaps (cutoff {latest}): {c.top_gaps_path(domain)}")

    elapsed = time.time() - t_start
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    print(f"\n{'=' * 64}")
    print(f"  Done. Total time: {elapsed:.1f}s  Peak memory: {peak / 1048576:.1f} MiB")
    print(f"{'=' * 64}")


if __name__ == "__main__":
    main()
