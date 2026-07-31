"""Attny Breakfast core — lightweight OutClaw strike surface."""

from .predicates import PredicateEngine
from .patterns import PatternScanner
from .spar import ModelSparSimulator, spar_all
from .brief import BreakfastBrief

__all__ = [
    "PredicateEngine",
    "PatternScanner",
    "ModelSparSimulator",
    "spar_all",
    "BreakfastBrief",
]
