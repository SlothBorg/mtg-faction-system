"""Faction relationships mapped onto MTG's five-color wheel."""

from .colors import Color
from .factions import Faction, create_factions, related

__all__ = ["Color", "Faction", "create_factions", "related"]
