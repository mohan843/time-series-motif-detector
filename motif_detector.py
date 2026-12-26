"""Discover repeated subsequences (motifs) in a univariate time series."""
from __future__ import annotations

import argparse
import math
from dataclasses import dataclass
from typing import Sequence


@dataclass(frozen=True)
class Motif:
    first_start: int
    second_start: int
    distance: float
    length: int


def z_normalize(values: Sequence[float]) -> tuple[float, ...]:
    if not values:
        raise ValueError("values must not be empty")
    mean = sum(values) / len(values)
    variance = sum((value - mean) ** 2 for value in values) / len(values)
    scale = math.sqrt(variance)
    return tuple(0.0 for _ in values) if scale == 0 else tuple((value - mean) / scale for value in values)


def subsequence_distance(series: Sequence[float], first: int, second: int, length: int) -> float:
    if length <= 0 or first < 0 or second < 0 or first + length > len(series) or second + length > len(series):
        raise ValueError("subsequence indexes and length must fit inside the series")
    left = z_normalize(series[first:first + length])
    right = z_normalize(series[second:second + length])
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(left, right)) / length)


def find_motifs(series: Sequence[float], length: int, *, top_k: int = 3, exclusion: int | None = None) -> list[Motif]:
    """Return the closest non-overlapping subsequence pairs."""
    if length <= 1 or length > len(series):
        raise ValueError("length must be greater than 1 and no larger than the series")
    if top_k <= 0:
        raise ValueError("top_k must be positive")
    exclusion = length if exclusion is None else exclusion
    if exclusion < 0:
        raise ValueError("exclusion must be non-negative")
    candidates = []
    for first in range(len(series) - length + 1):
        for second in range(first + 1, len(series) - length + 1):
            if second - first <= exclusion:
                continue
            candidates.append(Motif(first, second, subsequence_distance(series, first, second, length), length))
    candidates.sort(key=lambda motif: (motif.distance, motif.first_start, motif.second_start))
    selected: list[Motif] = []
    for candidate in candidates:
        if all(abs(candidate.first_start - motif.first_start) > exclusion and abs(candidate.second_start - motif.second_start) > exclusion for motif in selected):
            selected.append(candidate)
        if len(selected) == top_k:
            break
    return selected


def main() -> None:
    parser = argparse.ArgumentParser(description="Find repeated z-normalized subsequences in a time series")
    parser.add_argument("--length", type=int, default=4)
    args = parser.parse_args()
    series = [0, 1, 2, 1, 0, 4, 5, 6, 5, 4, 0, 1, 2, 1, 0]
    for motif in find_motifs(series, args.length, top_k=2):
        print(f"Motif: starts=({motif.first_start}, {motif.second_start}), length={motif.length}, distance={motif.distance:.4f}")


if __name__ == "__main__":
    main()
