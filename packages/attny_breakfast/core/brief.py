"""Assemble the one-page dunk brief counsel reads with their coffee — then loses their appetite."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from .predicates import PredicateEngine
from .patterns import PatternScanner
from .spar import spar_all


DISCLAIMER = (
    "NOT LEGAL ADVICE. Educational / structural research tool only. "
    "No attorney-client relationship. Verify everything against primary law and competent counsel."
)


class BreakfastBrief:
    def __init__(self) -> None:
        self.predicates = PredicateEngine()
        self.scanner = PatternScanner()

    def build(
        self,
        *,
        matter: str,
        color_of_law: bool = False,
        deprivation: bool = False,
        duty: bool = False,
        misconduct: bool = False,
        two_or_more: bool = False,
        conspire_rights: bool = False,
        willful_deprivation: bool = False,
        document_text: Optional[str] = None,
        document_path: Optional[str] = None,
    ) -> Dict[str, Any]:
        score = self.predicates.scorecard(
            color_of_law=color_of_law,
            deprivation=deprivation,
            willful_deprivation=willful_deprivation,
            duty=duty,
            misconduct=misconduct,
            two_or_more=two_or_more,
            conspire_rights=conspire_rights,
        )
        spar = spar_all(matter)
        scan: Optional[Dict[str, Any]] = None
        if document_path:
            scan = self.scanner.scan_file(document_path)
        elif document_text:
            scan = self.scanner.scan_text(document_text, source="<inline>")

        live = [r["claim"] for r in score["live_theories"]]
        dunk_lines = self._dunk_lines(matter, live, score, spar, scan)

        return {
            "meta": {
                "pack": "attny_breakfast",
                "generated_utc": datetime.now(timezone.utc).isoformat(),
                "disclaimer": DISCLAIMER,
                "tagline": "No Laptop. No team. No fixed address. No problem.",
            },
            "matter": matter,
            "element_gate": score,
            "spar": spar,
            "document_scan": {
                "summary": self.scanner.hit_summary(scan) if scan else {},
                "raw": scan,
            },
            "dunk": dunk_lines,
            "next_moves": self._next_moves(live, scan),
        }

    def _dunk_lines(
        self,
        matter: str,
        live: List[str],
        score: Dict[str, Any],
        spar: Dict[str, Any],
        scan: Optional[Dict[str, Any]],
    ) -> List[str]:
        lines = [
            f"MATTER: {matter}",
            score["breakfast_verdict"],
            spar["synthesis"]["breakfast_line"],
        ]
        if live:
            lines.append(f"LIVE THEORIES ON THE TABLE: {', '.join(live).upper()}")
            lines.append(
                "If opposing counsel says 'no claim,' make them walk each missing element on the record — "
                "or watch the theory stay live."
            )
        else:
            lines.append(
                "No theory is element-complete yet. That is a facts problem, not a universe problem. "
                "Gather oath, color-of-law proof, and the exact right deprived."
            )
        if scan and scan.get("matches_found"):
            cats = list(scan["matches_found"].keys())
            lines.append(f"RECORD HITS: {', '.join(cats)}")
            if "procedural_defenses" in cats:
                lines.append(
                    "Immunity / good-faith / discretion language spotted — treat as contested fact, not a shield."
                )
        for pt in (spar.get("synthesis") or {}).get("pressure_points") or []:
            lines.append(f"PRESSURE: {pt}")
        return lines

    def _next_moves(self, live: List[str], scan: Optional[Dict[str, Any]]) -> List[str]:
        moves = [
            "Lock primary sources: statute text, oath/commission, duty manual, contemporaneous logs.",
            "Build a one-page timeline: act → actor → power worn → right hit → record cite.",
            "Draft anti-gaslight system prompt from local anchors only (no polite hedge language).",
        ]
        if "1983" in live:
            moves.append("Stage § 1983 complaint skeleton: actors, capacity, rights, damages, prayer.")
        if "oath_breach" in live:
            moves.append("Locate bond / administrative grievance path for oath-breach track.")
        if scan and "procedural_defenses" in (scan.get("matches_found") or {}):
            moves.append("Immunity brief: clearly-established right + willfulness packet.")
        return moves

    def render_text(self, brief: Dict[str, Any]) -> str:
        bar = "=" * 64
        parts = [
            bar,
            "  ATTNY BREAKFAST — OUTCLAW LIGHTWEIGHT DUNK PACK",
            bar,
            brief["meta"]["disclaimer"],
            "",
            *brief["dunk"],
            "",
            "-- NEXT MOVES --",
            *[f"  {i+1}. {m}" for i, m in enumerate(brief["next_moves"])],
            "",
            brief["meta"]["tagline"],
            bar,
        ]
        return "\n".join(parts)

    def render_json(self, brief: Dict[str, Any]) -> str:
        return json.dumps(brief, indent=2)
