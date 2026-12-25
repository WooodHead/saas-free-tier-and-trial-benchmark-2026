#!/usr/bin/env python3
"""Check SaaS free-tier, free-trial, and quote-only norms across 24 categories (zero dependencies)."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "category_entry_models_2026.csv"


def load_rows() -> list[dict[str, str]]:
    with DATA_PATH.open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compare free-tier, trial, and quote-only adoption across 31,298 SaaS products."
    )
    parser.add_argument("--category", help="Category name (case-insensitive substring match)")
    parser.add_argument("--list", action="store_true", help="List all 24 categories")
    args = parser.parse_args()

    rows = load_rows()
    if args.list or not args.category:
        print(f"{'Category':<20} {'Products':>8} {'Median':>8} {'Free%':>7} {'Trial%':>7} {'Quote%':>7}")
        print("-" * 64)
        for r in rows:
            print(
                f"{r['category']:<20} {int(r['product_count']):>8,d} "
                f"${float(r['median_start_usd']):>6.2f} "
                f"{float(r['free_tier_pct']):>6.1f}% "
                f"{float(r['free_trial_pct']):>6.1f}% "
                f"{float(r['quote_only_pct']):>6.1f}%"
            )
        return 0

    needle = args.category.strip().lower()
    matches = [r for r in rows if needle in r["category"].lower()]
    if not matches:
        raise SystemExit(f"No category matched '{args.category}'. Run with --list to see options.")

    for r in matches:
        ft = float(r["free_tier_pct"])
        tr = float(r["free_trial_pct"])
        qo = float(r["quote_only_pct"])
        print(f"Category: {r['category']} ({int(r['product_count']):,d} verified software products)")
        print(f"  Median start price: ${float(r['median_start_usd']):.2f}/mo")
        print(f"  Free tier:          {ft:.1f}%")
        print(f"  Free trial:         {tr:.1f}%")
        print(f"  Quote-only plan:    {qo:.1f}%")
        if ft >= 55:
            hint = "Strong self-serve expectation — a capped free tier is common in this category."
        elif qo >= 35:
            hint = "High enterprise share — pair transparent entry pricing with a custom/team tier."
        elif tr >= 19:
            hint = "Time-boxed free trials are above average here — keep onboarding fast."
        else:
            hint = "Balanced mix — test a tight free quota or short trial against paid-only."
        print(f"  Takeaway:           {hint}")
        print("")
    print("Full 2026 pricing benchmark & CSV: https://audit.windtask.com/pricing-data")
    print("Free 10-point landing page check:  https://audit.windtask.com/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
