# Time-Series Motif Detector

A dependency-free time-series mining toolkit that discovers repeated subsequences, or motifs, using z-normalized Euclidean distance and an exclusion zone to avoid trivial overlapping matches.

## Problem statement

Repeated shapes in sensor readings, system telemetry, and business signals can reveal recurring behavior, even when the same pattern appears at different absolute levels. Motif discovery searches for similar local windows without requiring labels or a forecasting model, making it useful for exploratory anomaly detection and pattern mining.

## Features

- Z-normalized subsequence comparison for scale-invariant shape matching.
- Euclidean distance scoring between candidate windows.
- Exclusion zones to suppress trivial self-matches and overlapping duplicates.
- Top-k motif ranking with deterministic tie-breaking.
- Convergence-free, interpretable computations using the Python standard library.
- CLI demonstration, sample time series, and unit tests.

## Technology stack

- Python 3.10+
- Standard library: `argparse`, `dataclasses`, and `math`
- No external runtime dependencies

## Installation

```bash
git clone https://github.com/mohan843/time-series-motif-detector.git
cd time-series-motif-detector
python -m unittest discover -s tests -v
```

## Execution

Detect two repeated patterns from the built-in series:

```bash
python motif_detector.py --length 4
```

Use the detector from Python:

```python
from motif_detector import find_motifs

series = [0, 1, 2, 1, 0, 4, 5, 6, 5, 4, 0, 1, 2, 1, 0]
motifs = find_motifs(series, length=5, top_k=2)
for motif in motifs:
    print(motif.first_start, motif.second_start, motif.distance)
```

The default exclusion zone equals the window length. Increase it when you want more separation between reported motif pairs.

## Sample output

```text
Motif: starts=(0, 5), length=4, distance=0.0000
Motif: starts=(5, 10), length=4, distance=0.0000
```

The sample series is stored in `data/sample_series.csv` and contains two repetitions of the same waveform at different vertical levels.

## Project structure

```text
time-series-motif-detector/
├── motif_detector.py
├── data/
│   └── sample_series.csv
├── tests/
│   └── test_motif_detector.py
├── requirements.txt
└── README.md
```

## Future improvements

- Add a matrix-profile implementation for faster large-series search.
- Support multivariate time series and dimension-wise distances.
- Add missing-value handling and robust normalization options.
- Export motif intervals and similarity scores as JSON or CSV reports.
- Add motif-based anomaly scoring for windows with no close neighbors.

## License

This project is released for educational and portfolio use.
