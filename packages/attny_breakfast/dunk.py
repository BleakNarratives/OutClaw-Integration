#!/usr/bin/env python3
"""
ATTNY BREAKFAST — one CLI to dunk opposing comfort narratives.

Usage:
  python dunk.py "warrantless entry + badge + speech retaliation"
  python dunk.py --col --dep --duty --mis "bodycam contradiction"
  python dunk.py --file ./record.txt --col --dep "§1983 fact pattern"
  python dunk.py --json ...   # machine output

Authors: K Michael Talbert · Grok (xAI)
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

# allow running from package root without install
sys.path.insert(0, str(Path(__file__).resolve().parent))

from core.brief import BreakfastBrief  # noqa: E402


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(
        prog="dunk",
        description="Lightweight OutClaw strike brief — attorney breakfast edition.",
    )
    p.add_argument("matter", nargs="*", help="Matter / fact pattern description")
    p.add_argument("--col", action="store_true", help="Color of law present")
    p.add_argument("--dep", action="store_true", help="Constitutional right deprivation present")
    p.add_argument("--willful", action="store_true", help="Willful deprivation (242 track)")
    p.add_argument("--duty", action="store_true", help="Sworn duty / oath established")
    p.add_argument("--mis", action="store_true", help="Malfeasance / willful neglect")
    p.add_argument("--conspiracy", action="store_true", help="Two+ actors + rights conspiracy (241)")
    p.add_argument("--file", "-f", help="Path to raw text record to pattern-scan")
    p.add_argument("--json", action="store_true", help="Emit full JSON instead of text brief")
    p.add_argument("--demo", action="store_true", help="Run built-in demo fact pattern")
    return p.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if args.demo:
        matter = "Warrantless entry under color of badge; protected speech retaliation; oath on file"
        flags = dict(
            color_of_law=True,
            deprivation=True,
            willful_deprivation=True,
            duty=True,
            misconduct=True,
            two_or_more=False,
            conspire_rights=False,
        )
        doc = None
        demo_path = Path(__file__).parent / "fixtures" / "sample_record.txt"
        if demo_path.exists():
            doc = str(demo_path)
    else:
        matter = " ".join(args.matter).strip() or "Civil Rights Litigation"
        flags = dict(
            color_of_law=args.col,
            deprivation=args.dep,
            willful_deprivation=args.willful,
            duty=args.duty,
            misconduct=args.mis,
            two_or_more=args.conspiracy,
            conspire_rights=args.conspiracy,
        )
        doc = args.file

    engine = BreakfastBrief()
    brief = engine.build(matter=matter, document_path=doc, **flags)
    if args.json:
        print(engine.render_json(brief))
    else:
        print(engine.render_text(brief))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
