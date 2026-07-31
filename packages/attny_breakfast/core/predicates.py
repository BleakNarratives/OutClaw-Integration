"""Element gates: what CAN / CANNOT happen — no vibes, just logic."""

from __future__ import annotations

from typing import Dict, List, Any


class PredicateEngine:
    """Lean port of OutClaw predicate_core + expanded claim families."""

    def __init__(self) -> None:
        self.rules: Dict[str, Dict[str, Any]] = {
            "1983": {
                "need": ["color_of_law", "deprivation_of_right"],
                "remedy": "Federal civil action under 42 U.S.C. § 1983 is element-complete.",
            },
            "241": {
                "need": ["two_or_more", "conspire_rights"],
                "remedy": "18 U.S.C. § 241 conspiracy-against-rights theory is element-complete.",
            },
            "242": {
                "need": ["color_of_law", "willful_deprivation"],
                "remedy": "18 U.S.C. § 242 color-of-law deprivation theory is element-complete.",
            },
            "oath_breach": {
                "need": ["sworn_duty", "willful_neglect_or_malfeasance"],
                "remedy": "Administrative/statutory oath-breach liability is element-complete.",
            },
        }

    def evaluate(
        self,
        *,
        color_of_law: bool = False,
        deprivation: bool = False,
        willful_deprivation: bool = False,
        duty: bool = False,
        misconduct: bool = False,
        two_or_more: bool = False,
        conspire_rights: bool = False,
    ) -> List[Dict[str, Any]]:
        flags = {
            "color_of_law": color_of_law,
            "deprivation_of_right": deprivation,
            "willful_deprivation": willful_deprivation or deprivation,
            "sworn_duty": duty,
            "willful_neglect_or_malfeasance": misconduct,
            "two_or_more": two_or_more,
            "conspire_rights": conspire_rights,
        }
        out: List[Dict[str, Any]] = []
        for claim, meta in self.rules.items():
            missing = [k for k in meta["need"] if not flags.get(k)]
            ok = not missing
            out.append(
                {
                    "claim": claim,
                    "can_happen": ok,
                    "verdict": "[CAN HAPPEN]" if ok else "[CANNOT HAPPEN]",
                    "remedy_or_bar": meta["remedy"] if ok else f"Barred — missing: {', '.join(missing)}",
                    "missing": missing,
                }
            )
        return out

    def scorecard(self, **kwargs: bool) -> Dict[str, Any]:
        rows = self.evaluate(**kwargs)
        wins = [r for r in rows if r["can_happen"]]
        losses = [r for r in rows if not r["can_happen"]]
        return {
            "live_theories": wins,
            "barred_theories": losses,
            "breakfast_verdict": (
                f"{len(wins)} live theory(ies) survive the element gate; "
                f"{len(losses)} die on missing elements. "
                + (
                    "Counsel's 'nothing here' line is breakfast cereal."
                    if wins
                    else "Facts still incomplete — do not file on vibes."
                )
            ),
        }
