import argparse
import csv
import json
import sys
from pathlib import Path

from .core import _decimal, audit_csv


def _same_file(first: Path, second: Path) -> bool:
    """Return whether two paths resolve to the same file or location."""
    try:
        return first.samefile(second)
    except FileNotFoundError:
        try:
            return first.resolve() == second.resolve()
        except (OSError, RuntimeError) as exc:
            raise ValueError("output path cannot be resolved safely") from exc
    except OSError as exc:
        raise ValueError("output path cannot be resolved safely") from exc


def main(argv=None):
    parser = argparse.ArgumentParser(description="Schema-driven panel CSV validation")
    parser.add_argument("csv", type=Path)
    parser.add_argument("--schema", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--strict", action="store_true", help="also fail on warnings")
    args = parser.parse_args(argv)
    try:
        if args.output is not None and any(
            _same_file(input_path, args.output) for input_path in (args.csv, args.schema)
        ):
            raise ValueError("output path must not refer to an input")
        schema = json.loads(args.schema.read_text(encoding="utf-8"),
                            parse_float=lambda value: _decimal(value, "schema number"))
        report = audit_csv(args.csv, schema)
        text = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
        if args.output:
            args.output.write_text(text, encoding="utf-8")
        else:
            print(text, end="")
        return 0 if report["ok"] and not (args.strict and report["issues"]) else 1
    except (OSError, UnicodeError, ValueError, csv.Error) as exc:
        print(f"panel-sentinel: {exc}", file=sys.stderr)
        return 2
