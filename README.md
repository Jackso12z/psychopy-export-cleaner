# psychopy-export-cleaner

`psychopy-export-cleaner` normalizes wide PsychoPy CSV exports into compact trial
tables that are easier to inspect, version, and feed into analysis scripts.

## Features

- detects common PsychoPy columns such as `participant`, `condition`,
  `image.started`, `key_resp.keys`, and `key_resp.rt`
- removes empty rows and rows without stimulus onset
- writes a stable trial table with participant, trial index, condition, stimulus,
  onset, response, and reaction time
- produces Markdown or JSON summaries for CI logs and methods supplements

## Install

```bash
pip install psychopy-export-cleaner
```

For development:

```bash
python -m pip install -e ".[dev]"
```

## Usage

```bash
psychopy-export-cleaner normalize psychopy_export.csv \
  --out clean_trials.csv \
  --summary-out clean_summary.md
```

## Why this exists

PsychoPy exports are flexible but often messy: wide columns, blank rows, and
task-specific naming conventions can make downstream scripts fragile. This tool
creates a small, predictable trial table before alignment or statistics.

## Data policy

Use synthetic examples in issues and tests. Do not upload participant IDs,
clinical exports, or private experiment logs.

## License

MIT

