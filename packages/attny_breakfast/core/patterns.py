"""Document pattern scan — port of bleak_playbook RealLegalAnalyzer, trimmed."""

from __future__ import annotations

import os
import re
from typing import Dict, List, Any, Optional


class PatternScanner:
    def __init__(self) -> None:
        self.target_patterns: Dict[str, List[str]] = {
            "civil_rights_1983": [r"1983", r"color\s+of\s+law", r"deprivation\s+of\s+rights"],
            "criminal_conspiracy_241": [r"\b241\b", r"conspiracy\s+against\s+rights"],
            "criminal_deprivation_242": [r"\b242\b", r"deprivation\s+under\s+color"],
            "procedural_defenses": [r"immunity", r"good\s+faith", r"discretionary"],
            "administrative_breaches": [r"\boath\b", r"ministerial", r"mandate", r"jurisdiction"],
            "fourth_amendment": [r"warrantless", r"probable\s+cause", r"unreasonable\s+search"],
            "retaliation": [r"retaliat", r"first\s+amendment", r"protected\s+speech"],
        }

    def scan_text(self, text: str, source: str = "<stdin>") -> Dict[str, Any]:
        lines = text.splitlines()
        report: Dict[str, Any] = {
            "source_document": source,
            "total_lines_scanned": len(lines),
            "matches_found": {},
        }
        for idx, line in enumerate(lines):
            clean = line.strip()
            if not clean:
                continue
            for category, patterns in self.target_patterns.items():
                for pattern in patterns:
                    if re.search(pattern, clean, re.IGNORECASE):
                        report["matches_found"].setdefault(category, []).append(
                            {
                                "line_number": idx + 1,
                                "matched_pattern": pattern,
                                "context": clean[:500],
                            }
                        )
        return report

    def scan_file(self, path: str) -> Optional[Dict[str, Any]]:
        if not os.path.exists(path):
            return None
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            return self.scan_text(f.read(), source=path)

    def hit_summary(self, report: Dict[str, Any]) -> Dict[str, int]:
        found = report.get("matches_found") or {}
        return {k: len(v) for k, v in found.items()}
