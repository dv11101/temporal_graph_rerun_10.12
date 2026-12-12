#!/usr/bin/env python3
"""Component 5 — summary statistics runner (lenient co-mention validation).

Runs the same lenient post-cutoff co-mention evaluation as ``05_evaluate.py``
(no strict, strict-rel, trajectory, or extra baseline rankers) across all
(domain, cutoff) pairs and writes:

    <COMP5_OUTPUT_DIR>/statistics.json
    <COMP5_OUTPUT_DIR>/statistics.md

CLI: --canonical-source PATH, --domain, --cutoff, --force. All writes atomic.
"""
from __future__ import annotations

import argparse
import importlib.util
import os
import random
import sys
import time
import tracemalloc
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
PROJECT_ROOT = HERE.parent
for _p in (str(PROJECT_ROOT), str(HERE)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import common  # noqa: E402


def _load_eval_module():
    spec = importlib.util.spec_from_file_location(
        "comp5_eval05", HERE / "05_evaluate.py")
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_eval05 = _load_eval_module()

SETTING_ORDER = [str(a) for a in _eval05.ALPHA_SWEEP] + [
    s[0] for s in _eval05.ABLATION_SETTINGS
]


def evaluate_unit(domain: str, cutoff: int, view: Any) -> dict[str, Any]:
    """Evaluate all alpha sweep + OLDCODE-style ablations using lenient co-mention."""
    cr = _eval05.evaluate_domain_cutoff(domain, cutoff, view)
    settings: dict[str, dict[str, Any]] = {}
    for k, v in cr["alpha_sweep"].items():
        row = dict(v)
        row["setting"] = k
        row["pool"] = str(common.gap_path(domain, cutoff, float(k)))
        settings[k] = row
    for k, v in cr["ablations"].items():
        if k not in SETTING_ORDER:
            continue
        row = dict(v)
        row["setting"] = k
        if k == "structural_only":
            row["pool"] = str(common.gap_path(domain, cutoff, 1.0))
        elif k == "semantic_only":
            row["pool"] = str(common.gap_path(domain, cutoff, 0.0))
        else:
            row["pool"] = str(common.candidate_path(domain, cutoff))
        settings[k] = row
    paired_tests = {
        k: v for k, v in cr["ablations"].items() if k.startswith("mcnemar_")
    }
    return {"settings": settings, "paired_tests": paired_tests}


def write_statistics_md(payload: dict[str, Any], path: Path) -> None:
    meta = payload["metadata"]
    lines = [
        "# Component 5 — Validation statistics (lenient co-mention)",
        "",
        f"**Generated:** {meta['generated_at']}  ",
        f"**Top-K per setting:** {meta['top_k']}  ",
        f"**Seeds:** {meta['random_seeds']}  ",
        f"**Canonical source:** `{meta['canonical_source']}`  ",
        "",
        "Validation uses post-cutoff token co-mention (lenient, matching "
        "OLDCODE/component5/05_evaluate.py).",
        "",
    ]
    for domain, cutoffs in payload["domains"].items():
        for cutoff, unit in sorted(cutoffs.items(), key=lambda kv: int(kv[0])):
            lines += [
                "---",
                "",
                f"## {domain} — cutoff {cutoff}",
                "",
                "| Setting | Pool | Hit Rate (Lenient) | 95% Wilson CI | Hits / Scored |",
                "|---|---|---:|---:|---:|",
            ]
            settings = unit["settings"]
            best = max((r.get("hit_rate", 0.0) for r in settings.values()), default=0.0)
            for name in SETTING_ORDER:
                r = settings.get(name)
                if r is None:
                    continue
                cell = f"{r['hit_rate']:.1%}"
                if r.get("hit_rate") == best and best > 0:
                    cell = f"**{cell}**"
                ci = r.get("ci95")
                ci_txt = f"[{ci[0]:.1%}, {ci[1]:.1%}]" if ci else "—"
                pool_name = Path(r.get("pool", "")).name
                lines.append(
                    f"| {name} | `{pool_name}` | {cell} | {ci_txt} | "
                    f"{r['hits']}/{r['candidate_gaps_scored']} |"
                )
            paired = unit.get("paired_tests", {})
            if paired:
                lines.append("")
                for pname, pv in paired.items():
                    lines.append(
                        f"- `{pname}`: n_shared={pv['n_shared']}, "
                        f"b={pv['b']}, c={pv['c']}, p={pv['p_value']}"
                    )
            lines.append("")

    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Component 5 — summary statistics across cutoffs (lenient)")
    parser.add_argument("--canonical-source", type=str, default=None,
                        help="root of C1 cutoff views (preprocessing/output); "
                             "sets COMP5_CANONICAL_SOURCE")
    parser.add_argument("--domain", type=str, choices=list(common.CUTOFFS),
                        help="single domain (default: both)")
    parser.add_argument("--cutoff", type=int,
                        help="single cutoff year (default: all for domain)")
    parser.add_argument("--force", action="store_true",
                        help="redo settings even if statistics.json has them")
    args = parser.parse_args()

    if args.canonical_source:
        os.environ["COMP5_CANONICAL_SOURCE"] = str(
            Path(args.canonical_source).resolve())
    common.require_cutoff_mode()

    tracemalloc.start()
    t_start = time.time()
    random.seed(42)

    out_dir = common.output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    stats_json = out_dir / "statistics.json"
    stats_md = out_dir / "statistics.md"
    existing = common.load_json(stats_json) if stats_json.exists() else {}
    if not isinstance(existing, dict):
        existing = {}
    domains_out: dict[str, dict[str, dict]] = dict(existing.get("domains", {}))

    domains = [args.domain] if args.domain else list(common.CUTOFFS)
    for domain in domains:
        all_cutoffs = list(common.cutoffs_for(domain))
        if args.cutoff is not None:
            if args.cutoff not in all_cutoffs:
                raise ValueError(
                    f"cutoff {args.cutoff} not valid for {domain}: {all_cutoffs}")
            cutoffs = [args.cutoff]
        else:
            cutoffs = all_cutoffs

        print(f"\n{'=' * 64}")
        print(f"  Domain: {domain}   cutoffs: {cutoffs}")
        print(f"{'=' * 64}")

        domain_units: dict[str, dict] = domains_out.setdefault(domain, {})
        for cutoff in cutoffs:
            key = str(cutoff)
            if not args.force and key in domain_units:
                print(f"  Cutoff {cutoff}: already in statistics.json — skipping "
                      "(use --force to redo)")
                continue
            view = common.CutoffView(domain, cutoff)
            view.validate()
            print(f"\n  Cutoff {cutoff}")
            domain_units[key] = evaluate_unit(domain, cutoff, view)

    payload = {
        "metadata": {
            "generated_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
            "top_k": _eval05.TOP_K_EVAL,
            "random_seeds": list(_eval05.RANDOM_SEEDS),
            "alpha_sweep": list(_eval05.ALPHA_SWEEP),
            "validation_mode": "lenient",
            "primary_metric": "lenient_co_mention",
            "canonical_source": str(common.canonical_source()),
            "settings_order": SETTING_ORDER,
        },
        "domains": domains_out,
    }
    common.write_json_atomic(stats_json, payload)
    write_statistics_md(payload, stats_md)
    print(f"\n  Statistics JSON: {stats_json}")
    print(f"  Statistics markdown: {stats_md}")

    elapsed = time.time() - t_start
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    print(f"\n{'=' * 64}")
    print(f"  Done. Total time: {elapsed:.1f}s  Peak memory: {peak / 1048576:.1f} MiB")
    print(f"{'=' * 64}")


if __name__ == "__main__":
    main()
