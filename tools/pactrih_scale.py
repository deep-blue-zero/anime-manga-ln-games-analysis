"""The PACTRIH ordinal score domain: 0 to 10 in steps of one half, 21 values.

Shared by the Git audit and the standalone study commands. Every value has one
spelling: a whole score is an ``int`` (``5``) and an intermediate score is a
``float`` ending in ``.5`` (``5.5``). Halves are exact in binary, so no
comparison here needs a tolerance. Anything else is refused, never rounded.
"""

from __future__ import annotations

from typing import Any

SCORES = tuple(units // 2 if units % 2 == 0 else units / 2 for units in range(21))
_BY_TEXT = {str(score): score for score in SCORES}
DOMAIN = "0 to 10 in steps of 0.5"


def is_score(value: Any) -> bool:
    """True only for a permitted value in its one spelling; refuses bool, 5.0 and NaN."""

    if type(value) is int:
        return 0 <= value <= 10
    return type(value) is float and 0 < value < 10 and value % 1 == 0.5


def is_half(value: int | float) -> bool:
    """Whether a permitted score lies between two integer anchors."""

    return type(value) is float


def parse_score(text: str) -> int | float:
    """Read one published cell. The text must be exactly what ``str`` writes."""

    if not isinstance(text, str) or text not in _BY_TEXT:
        raise ValueError(f"expected a score from {DOMAIN}, got {text!r}")
    return _BY_TEXT[text]


def half_units(value: int | float) -> int:
    """The score as an exact whole number of half points, for exact arithmetic."""

    if not is_score(value):
        raise ValueError(f"expected a score from {DOMAIN}, got {value!r}")
    return int(value * 2)


def mean_text(one: int | float, two: int | float) -> str:
    """The exact mean of two scores as published: 5.0, 5.5, or 5.75 with a half point."""

    return str((one + two) / 2)
