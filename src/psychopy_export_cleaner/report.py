"""Summary reports for PsychoPy export cleaning."""

from __future__ import annotations

import json

from psychopy_export_cleaner.normalize import CleanResult


def result_to_json(result: CleanResult) -> str:
    payload = {
        "cleaned_rows": len(result.rows),
        "skipped_rows": result.skipped_rows,
        "detected_columns": result.detected_columns,
    }
    return json.dumps(payload, indent=2, sort_keys=True) + "\n"


def result_to_markdown(result: CleanResult) -> str:
    lines = [
        "# PsychoPy Export Cleaner Report",
        "",
        f"- Cleaned rows: {len(result.rows)}",
        f"- Skipped rows: {result.skipped_rows}",
        "",
        "## Detected Columns",
        "",
        "| Output field | Source column |",
        "| --- | --- |",
    ]
    for field, column in result.detected_columns.items():
        lines.append(f"| {field} | {column or ''} |")
    return "\n".join(lines) + "\n"

