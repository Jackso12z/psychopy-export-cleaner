"""Command line interface for psychopy-export-cleaner."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from psychopy_export_cleaner.normalize import clean_psychopy_csv, write_clean_csv
from psychopy_export_cleaner.report import result_to_json, result_to_markdown


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="psychopy-export-cleaner",
        description="Normalize PsychoPy CSV exports into clean trial tables.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    normalize = subparsers.add_parser("normalize", help="Normalize one PsychoPy CSV export.")
    normalize.add_argument("input_csv", type=Path)
    normalize.add_argument("--out", type=Path, required=True, help="Cleaned CSV output path.")
    normalize.add_argument("--summary-out", type=Path, help="Optional summary report output path.")
    normalize.add_argument("--format", choices=("markdown", "json"), default="markdown")
    normalize.set_defaults(func=run_normalize)
    return parser


def run_normalize(args: argparse.Namespace) -> int:
    result = clean_psychopy_csv(args.input_csv)
    write_clean_csv(result, args.out)
    report = result_to_json(result) if args.format == "json" else result_to_markdown(result)
    if args.summary_out:
        args.summary_out.write_text(report, encoding="utf-8")
    sys.stdout.write(report)
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())

