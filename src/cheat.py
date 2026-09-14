"""Cheat mode, used by peer reviewers to exercise every feature.

Every toggle must be safe to trigger from any state at any time.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class CheatState:
    """Currently active cheats."""

    enabled: bool = False
    invincible: bool = False
    ghosts_frozen: bool = False
    speed_boost: bool = False

    def toggle(self) -> None:
        """Turn cheat mode on or off."""
        raise NotImplementedError


# Key label -> human readable description, shown on the instructions
# screen and in the HUD when cheat mode is on.
CHEAT_KEYS: dict[str, str] = {
    "F1": "Toggle cheat mode",
    "F2": "Toggle invincibility",
    "F3": "Skip current level",
    "F4": "Freeze / unfreeze ghosts",
    "F5": "Add one life",
    "F6": "Toggle speed boost",
    "F7": "Eat all pacgums",
    "F8": "Add 1000 points",
}
