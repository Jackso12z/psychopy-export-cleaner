"""PsychoPy CSV normalization."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path


OUTPUT_COLUMNS = ("participant", "trial_index", "trial_type", "stimulus", "onset", "response", "rt")

ALIASES = {
    "participant": ("participant", "participant_id", "subject", "subject_id"),
    "trial_type": ("trial_type", "condition", "code", "event"),
    "stimulus": ("stimulus", "stim_file", "image", "movie", "movie_file"),
    "onset": (
        "onset",
        "time",
        "stimulus.started",
        "image.started",
        "movie.started",
        "text.started",
    ),
    "response": ("response", "key", "key_resp.keys", "keyboard.keys"),
    "rt": ("rt", "response_time", "key_resp.rt", "keyboard.rt"),
}


@dataclass(frozen=True)
class CleanResult:
    """Cleaned rows and summary metadata."""

    rows: tuple[dict[str, str], ...]
    skipped_rows: int
    detected_columns: dict[str, str | None]


def clean_psychopy_csv(path: Path) -> CleanResult:
    """Normalize a PsychoPy CSV export into a compact trial table."""

    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        fieldnames = list(reader.fieldnames or [])
        detected = {target: _detect(fieldnames, aliases) for target, aliases in ALIASES.items()}

        cleaned: list[dict[str, str]] = []
        skipped = 0
        for source_index, row in enumerate(reader):
            if _is_empty(row):
                skipped += 1
                continue
            onset = _value(row, detected["onset"])
            if onset == "":
                skipped += 1
                continue
            cleaned.append(
                {
                    "participant": _value(row, detected["participant"]),
                    "trial_index": str(len(cleaned)),
                    "trial_type": _value(row, detected["trial_type"]),
                    "stimulus": _value(row, detected["stimulus"]),
                    "onset": onset,
                    "response": _value(row, detected["response"]),
                    "rt": _value(row, detected["rt"]),
                }
            )

    return CleanResult(rows=tuple(cleaned), skipped_rows=skipped, detected_columns=detected)


def write_clean_csv(result: CleanResult, path: Path) -> None:
    """Write normalized rows to CSV."""

    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=OUTPUT_COLUMNS)
        writer.writeheader()
        writer.writerows(result.rows)


def _detect(fieldnames: list[str], aliases: tuple[str, ...]) -> str | None:
    normalized = {field.strip().lower(): field for field in fieldnames}
    for alias in aliases:
        if alias in normalized:
            return normalized[alias]
    return None


def _value(row: dict[str, str], column: str | None) -> str:
    if column is None:
        return ""
    return (row.get(column) or "").strip()


def _is_empty(row: dict[str, str]) -> bool:
    return all((value or "").strip() == "" for value in row.values())

