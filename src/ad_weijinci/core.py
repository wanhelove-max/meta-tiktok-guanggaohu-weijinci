"""Core EN/CN Ad Copy Prohibited-Word & GMC/Meta Rejection Scanner."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

DEFAULT_CONFIG_PATH = Path(__file__).resolve().parents[2] / "configs" / "prohibited_words_cn_en.json"


def load_rules(path: Path = DEFAULT_CONFIG_PATH) -> Dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def scan_ad_copy(text: str) -> Dict[str, Any]:
    cfg = load_rules()
    lower = text.lower()
    hits: List[Dict[str, Any]] = []
    penalty = 0

    for rule in cfg["rules"]:
        matched = [t for t in rule["terms"] if t.lower() in lower]
        if matched:
            hits.append({
                "id": rule["id"],
                "severity": rule["severity"],
                "category": rule["category"],
                "matched_terms": matched,
                "rewrite_suggestion": rule["rewrite"],
            })
            penalty += 25 if rule["severity"] == "高危拒审" else 12

    score = max(0, 100 - penalty)
    verdict = "PASS" if not hits else ("HIGH_RISK_REJECT" if score < 60 else "REVIEW_NEEDED")

    return {
        "updated_at": cfg["updated_at"],
        "compliance_score": score,
        "verdict": verdict,
        "hit_count": len(hits),
        "hits": hits,
        "tools_url": cfg["tools_url"],
        "ad_accounts_url": cfg["ad_accounts_url"],
    }


def format_markdown(report: Dict[str, Any]) -> str:
    lines = [
        f"# WANHE 中英广告违禁词与防拒审检测报告（{report['updated_at']}）",
        f"- 预审安全分: **{report['compliance_score']} / 100** | 判定: `{report['verdict']}`",
    ]
    if not report["hits"]:
        lines.append("- ✅ 未检出高危违禁词（表述稳健；送审前请同步核对独立站运费与退换货政策一致性）。")
    else:
        lines.append(f"- ⚠️ 共命中 **{report['hit_count']}** 类审核高危/提醒规则：")
        lines.append("")
        for h in report["hits"]:
            joined = "`, `".join(h["matched_terms"])
            lines.append(f"- **[{h['severity']}] {h['category']}**")
            lines.append(f"  - 命中词：`{joined}`")
            lines.append(f"  - 高转化合规改写建议：{h['rewrite_suggestion']}")
    lines += [
        "",
        f"- 在线 130+ 分行业违禁词雷达 + 保本 ROAS + 18 项 GMC 预审：{report['tools_url']}",
        f"- Meta / TikTok / Google 企业户免费极速加急通道：{report['ad_accounts_url']}",
    ]
    return "\n".join(lines)
