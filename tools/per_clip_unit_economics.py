#!/usr/bin/env python3
"""Compare effective cost per usable AI video clip:
monthly resetting subscriptions vs non-expiring pay-as-you-go credit packs.

Usage:
  python3 tools/per_clip_unit_economics.py --clips 10 30 80 --reroll-rate 0.35
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass


@dataclass(frozen=True)
class Plan:
    name: str
    billing: str  # "monthly_reset" or "non_expiring"
    price_usd: float
    clips_included: int


PLANS: list[Plan] = [
    Plan("Typical Single-Model Sub ($35/mo, resets monthly)", "monthly_reset", 35.0, 35),
    Plan("Google AI Ultra Tier ($249.99/mo, resets monthly)", "monthly_reset", 249.99, 125),
    Plan("Multi-Model Non-Expiring Pack ($20 / ~20 fast clips)", "non_expiring", 20.0, 20),
    Plan("Multi-Model Non-Expiring Pack ($49 / ~55 fast clips)", "non_expiring", 49.0, 55),
]


def effective_cost_per_usable_clip(plan: Plan, monthly_usable_clips: int, reroll_rate: float) -> float:
    raw_clips_needed = max(1, round(monthly_usable_clips * (1.0 + reroll_rate)))
    if plan.billing == "monthly_reset":
        # Even if you only need 10 clips, you pay at least 1 month of subscription.
        months_or_packs = max(1, (raw_clips_needed + plan.clips_included - 1) // plan.clips_included)
        total_spend = months_or_packs * plan.price_usd
    else:
        # Non-expiring packs amortize cleanly across months with zero expiry waste.
        unit = plan.price_usd / plan.clips_included
        total_spend = raw_clips_needed * unit
    return total_spend / monthly_usable_clips


def main() -> None:
    parser = argparse.ArgumentParser(description="AI video per-clip unit economics calculator")
    parser.add_argument("--clips", nargs="+", type=int, default=[10, 25, 60, 120], help="Usable clips/month")
    parser.add_argument("--reroll-rate", type=float, default=0.30, help="Re-roll overhead (default 0.30 = 30%%)")
    args = parser.parse_args()

    print(f"Assumed re-roll overhead: {args.reroll_rate:.0%}\n")
    header = f"{'Plan':<54} | " + " | ".join(f"{c:>4} clips/mo" for c in args.clips)
    print(header)
    print("-" * len(header))
    for plan in PLANS:
        cols = [
            f"${effective_cost_per_usable_clip(plan, c, args.reroll_rate):>8.2f}/clip"
            for c in args.clips
        ]
        print(f"{plan.name:<54} | " + " | ".join(cols))


if __name__ == "__main__":
    main()
