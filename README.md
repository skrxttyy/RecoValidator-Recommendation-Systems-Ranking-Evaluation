# RecoValidator

Offline ranking metrics and a train-only popularity baseline over a fixed eligible catalog.

```bash
python -m venv .venv
# Activate the environment, then:
python -m pip install -r requirements.txt
python -m recovalidator
python -m unittest discover -s tests -v
```

`--data path.json` accepts the schema in `examples/input.json`.
`--output path.json` sets the report location (default: `results/report.json`).
Source: `recovalidator/core.py`; checks: `tests/`; inputs: `examples/`.

Input rankings must use the same eligible catalog. Excludes seen items and users without eligible positives. The caller supplies the chronological split; no online engagement claim.

The checked-in report is an executed demonstration, not a real-world benchmark.
Seed: 42 where randomness is used. Python 3.12.
