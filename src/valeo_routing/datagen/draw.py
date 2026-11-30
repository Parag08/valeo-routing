"""Weighted draws on a shared random.Random."""
from __future__ import annotations

import random
from typing import Dict, Sequence, TypeVar

T = TypeVar("T")


def pick(rng: random.Random, weights: Dict[str, float]) -> str:
    """Pick a key of `weights` with probability proportional to its value."""
    keys = list(weights)
    return rng.choices(keys, weights=[weights[k] for k in keys])[0]


def pick_weighted(rng: random.Random, items: Sequence[T], weights: Sequence[float]) -> T:
    return rng.choices(list(items), weights=list(weights))[0]


def count_for_day(rng: random.Random, mean: float, sd_factor: float) -> int:
    """Poisson-ish daily count: rounded gaussian with sd = factor * sqrt(mean)."""
    return max(0, int(round(rng.gauss(mean, sd_factor * mean ** 0.5))))
