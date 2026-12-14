#!/usr/bin/env python3
"""Zero-dependency unit-economics & margin guard calculator for AI video pipelines.

Compares multi-model per-clip upstream API cost against target AOV and refund/retry
overhead so teams maintain >=30% net margin without juggling four $200/mo subscriptions.

Multi-model single-wallet workspace: https://vidle.org/
UGC 3-second ad hook picker: https://hyperframes.net/tools/ugc-ad-hook-format-picker
"""
from __future__ import annotations

import json
import sys

BENCHMARK_MODELS = {
    "veo3-fast-5s": {"usd_per_clip": 0.45, "avg_retries": 1.35, "strength": "Native audio + realistic physics"},
    "kling-v2-5s": {"usd_per_clip": 0.35, "avg_retries": 1.40, "strength": "Motion control + start/end frames"},
    "seedance-pro-5s": {"usd_per_clip": 0.28, "avg_retries": 1.30, "strength": "Fast stylized commercial cuts"},
    "wan-i2v-5s": {"usd_per_clip": 0.18, "avg_retries": 1.50, "strength": "Budget high-volume social clips"},
}


def evaluate_pack(pack_price_usd: float, clips_included: int, model_key: str, payment_fee_pct: float = 0.045) -> dict[str, object]:
    m = BENCHMARK_MODELS.get(model_key, BENCHMARK_MODELS["kling-v2-5s"])
    api_cost = round(clips_included * m["usd_per_clip"] * m["avg_retries"], 2)
    payment_fee = round(pack_price_usd * payment_fee_pct + 0.30, 2)
    net_profit = round(pack_price_usd - api_cost - payment_fee, 2)
    net_margin_pct = round((net_profit / pack_price_usd) * 100.0, 1) if pack_price_usd > 0 else 0.0
    return {
        "model": model_key,
        "pack_price_usd": pack_price_usd,
        "clips_included": clips_included,
        "estimated_api_cost_usd": api_cost,
        "payment_fee_usd": payment_fee,
        "net_profit_usd": net_profit,
        "net_margin_pct": net_margin_pct,
        "healthy_margin_ge_30pct": net_margin_pct >= 30.0,
    }


if __name__ == "__main__":
    price = float(sys.argv[1]) if len(sys.argv) > 1 else 29.0
    clips = int(sys.argv[2]) if len(sys.argv) > 2 else 30
    results = [evaluate_pack(price, clips, k) for k in BENCHMARK_MODELS]
    print(json.dumps(results, indent=2))
