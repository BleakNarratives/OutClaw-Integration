"""Multi-blade spar — lightweight copy of OutClaw model_spar_simulator."""

from __future__ import annotations

from typing import Any, Dict, List, Optional

PERSONAS: Dict[str, Dict[str, str]] = {
    "scalia_text": {
        "label": "Textualist Blade",
        "bias": "If the statute does not say it, authority does not exist.",
        "attack": "Demand the exact clause granting power; deny freestanding policy justifications.",
    },
    "bailey_cross": {
        "label": "Cross-Exam Blade",
        "bias": "Timeline and record contradictions destroy credibility.",
        "attack": "Pin every official statement against body-cam, dispatch, docket, and prior sworn words.",
    },
    "bugliosi_close": {
        "label": "Closing Blade",
        "bias": "Immunity talk is smoke when oath + willful breach are on the table.",
        "attack": "Walk motive, means, opportunity, and color-of-law chain without apology.",
    },
    "spence_open": {
        "label": "Narrative Blade",
        "bias": "The human story of rights deprivation must land before jargon.",
        "attack": "Open with the right taken, the actor who took it, and the power they wore.",
    },
    "texas_prosecutor": {
        "label": "Malfeasance Blade",
        "bias": "Ministerial duty ignored is not discretion — it is breach.",
        "attack": "Separate discretionary judgment from non-discretionary mandates; document the bypass.",
    },
}


class ModelSparSimulator:
    DEFAULT_STATUTES = [
        "42 U.S.C. § 1983",
        "18 U.S.C. § 241",
        "18 U.S.C. § 242",
        "U.S. Const. amend. IV / XIV",
    ]

    def __init__(self, model_name: str = "scalia_text") -> None:
        self.model_name = model_name
        self._persona = PERSONAS.get(
            model_name,
            {
                "label": model_name,
                "bias": f"Adversarial analysis under persona '{model_name}'.",
                "attack": "Force the opposing narrative to cite record, statute, and duty — or fold.",
            },
        )

    def simulate_reaction(self, target: str) -> Dict[str, Any]:
        return {
            "model": self.model_name,
            "label": self._persona.get("label", self.model_name),
            "reaction": (
                f"Legal analysis for {target} by {self.model_name}. "
                f"{self._persona.get('bias', '')}"
            ).strip(),
            "disagreements": [
                "Opposing narrative fails to tether each act to a specific lawful grant of authority."
            ],
            "gaps": [
                "Requires more discovery material.",
                "Need oath/commission, duty manual excerpt, and contemporaneous logs.",
            ],
            "attack_line": self._persona.get("attack", ""),
            "statutes_hint": list(self.DEFAULT_STATUTES),
        }


def spar_all(target: str, personas: Optional[List[str]] = None) -> Dict[str, Any]:
    keys = personas or list(PERSONAS.keys())
    rounds = [ModelSparSimulator(name).simulate_reaction(target) for name in keys]
    attacks = [r["attack_line"] for r in rounds if r.get("attack_line")]
    return {
        "target": target,
        "rounds": rounds,
        "synthesis": {
            "headline": f"SPAR COMPLETE — {target}",
            "pressure_points": attacks,
            "breakfast_line": (
                "Multi-blade spar complete: text, cross, close, story, malfeasance. "
                "Comfort narratives that skip record + statute + duty do not survive breakfast."
            ),
        },
    }
