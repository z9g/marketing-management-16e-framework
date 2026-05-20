#!/usr/bin/env python3
"""Merge public research notes for the marketing framework package.

Exit codes:
  0: success
  1: strict validation failure
  2: usage/configuration/runtime error
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


VALID_LABELS = {"textbook_grounded", "modernization_supplement", "practitioner_synthesis"}


def fail(message: str, code: int = 1) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(code)


def parse_frontmatter(path: Path) -> dict[str, object]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    if end == -1:
        return {}
    data: dict[str, object] = {}
    current_key: str | None = None
    for raw in text[4:end].splitlines():
        line = raw.rstrip()
        if not line.strip():
            continue
        if line.startswith("  - ") and current_key:
            data.setdefault(current_key, [])
            value = line[4:].strip().strip('"')
            if isinstance(data[current_key], list):
                data[current_key].append(value)
            continue
        if ":" in line and not line.startswith(" "):
            key, value = line.split(":", 1)
            key = key.strip()
            value = value.strip()
            current_key = key
            if value:
                data[key] = value.strip('"')
            else:
                data[key] = []
    return data


def extract_research_labels(text: str) -> set[str]:
    labels = set(re.findall(r"Evidence label:\s*`?([a-z_]+)`?", text))
    labels.update(re.findall(r"evidence_label:\s*`?([a-z_]+)`?", text))
    return labels


def extract_source_ids(text: str) -> set[str]:
    ids = set(re.findall(r"source_id:\s*`?([A-Za-z0-9_.:-]+)`?", text))
    ids.update(re.findall(r"source_ids?:\s*`?([A-Za-z0-9_.:-]+)`?", text))
    return ids


def has_ordered_source_reconstruction(text: str) -> bool:
    patterns = [
        r"^#+\s*Chapter\s+\d+",
        r"^#+\s*Ch\.\s*\d+",
        r"^#+\s*Part\s+[IVXLC0-9]+",
        r"book_area\s*[-|>]+\s*decision_job",
    ]
    return any(re.search(pattern, text, re.IGNORECASE | re.MULTILINE) for pattern in patterns)


def merge(package: Path, strict: bool) -> str:
    research_dir = package / "references" / "research"
    frameworks_dir = package / "references" / "frameworks"

    if not research_dir.is_dir():
        fail(f"missing research directory: {research_dir}")
    if not frameworks_dir.is_dir():
        fail(f"missing frameworks directory: {frameworks_dir}")

    research_files = sorted(research_dir.glob("*.md"))
    if not research_files:
        fail("no research files found")
    if not (research_dir / "01-source-boundaries.md").exists():
        fail("missing 01-source-boundaries.md")

    rows: list[str] = []
    all_labels: set[str] = set()
    all_source_ids: set[str] = set()

    for path in research_files:
        text = path.read_text(encoding="utf-8")
        if "references/private" in text or "extraction-matrix.private" in text:
            fail(f"public research file references private content: {path}")
        if has_ordered_source_reconstruction(text):
            fail(f"research file appears to reconstruct source order: {path}")

        labels = extract_research_labels(text)
        source_ids = extract_source_ids(text)
        all_labels.update(labels)
        all_source_ids.update(source_ids)
        if strict and not labels:
            fail(f"research file lacks evidence label: {path}")
        if strict and not source_ids:
            fail(f"research file lacks source_id: {path}")
        invalid = labels - VALID_LABELS
        if invalid:
            fail(f"invalid evidence labels in {path}: {', '.join(sorted(invalid))}")
        rows.append(f"| {path.name} | {', '.join(sorted(labels)) or 'none'} | {len(source_ids)} |")

    framework_rows: list[str] = []
    for path in sorted(frameworks_dir.glob("*.md")):
        meta = parse_frontmatter(path)
        framework_rows.append(
            f"| {meta.get('id', path.stem)} | {meta.get('decision_job', 'missing')} | "
            f"{', '.join(meta.get('evidence_label', [])) if isinstance(meta.get('evidence_label'), list) else meta.get('evidence_label', 'missing')} |"
        )

    output = [
        "# Merged Marketing Research Summary",
        "",
        "## Research Files",
        "",
        "| File | Evidence Labels | Source IDs |",
        "|---|---|---:|",
        *rows,
        "",
        "## Public Framework Metadata",
        "",
        "| Framework | Decision Job | Evidence Labels |",
        "|---|---|---|",
        *framework_rows,
        "",
        f"Evidence labels observed: {', '.join(sorted(all_labels))}",
        f"Source IDs observed: {len(all_source_ids)}",
    ]
    return "\n".join(output) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("package", help="Path to marketing-management-16e-framework")
    parser.add_argument("--strict", action="store_true")
    parser.add_argument("--output", help="Optional output file")
    args = parser.parse_args()

    package = Path(args.package)
    if not package.is_dir():
        fail(f"package path is not a directory: {package}", code=2)

    try:
        output = merge(package, args.strict)
    except UnicodeDecodeError as exc:
        fail(f"encoding error: {exc}", code=2)

    if args.output:
        Path(args.output).write_text(output, encoding="utf-8")
    else:
        print(output, end="")


if __name__ == "__main__":
    main()
