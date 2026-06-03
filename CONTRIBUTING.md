# Contributing

Useful contributions:

- Add aliases for common PsychoPy Builder component names.
- Add synthetic examples of unusual but public-safe exports.
- Improve documentation for event-alignment workflows.

Run checks:

```bash
python -m pip install -e ".[dev]"
python -m ruff check .
python -m pytest
```

