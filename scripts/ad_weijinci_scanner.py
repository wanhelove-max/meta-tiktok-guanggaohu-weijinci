#!/usr/bin/env python3
"""CLI entrypoint for EN/CN Ad Copy Prohibited-Word & Meta/TikTok/GMC Rejection Scanner."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ad_weijinci.core import format_markdown, scan_ad_copy


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan EN/CN ad copy for Meta/TikTok/GMC rejection triggers.")
    parser.add_argument(
        "--text",
        default="Are you overweight? 100% guaranteed to lose 15 lbs in 7 days! 全网最低价，彻底治愈，仅剩最后1件，点击就送！",
        help="Ad copy text to scan",
    )
    parser.add_argument("--json", action="store_true", help="Output structured JSON")
    args = parser.parse_args()

    res = scan_ad_copy(args.text)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print(format_markdown(res))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
