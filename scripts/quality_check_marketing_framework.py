#!/usr/bin/env python3
"""Strict quality checks for the marketing framework package.

Exit codes:
  0: success
  1: validation failure
  2: usage/configuration/runtime error
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


VALID_LABELS = {"textbook_grounded", "modernization_supplement", "practitioner_synthesis"}
REQUIRED_FRAMEWORK_FIELDS = [
    "id",
    "title",
    "decision_job",
    "inputs",
    "diagnostic_question",
    "method",
    "output_artifact",
    "failure_mode",
    "evidence_label",
    "source_boundary",
    "source_ids",
    "public",
]
REQUIRED_FRAMEWORK_SECTIONS = [
    "Use When",
    "Required Inputs",
    "Diagnostic Questions",
    "Method",
    "Output Artifact",
    "Failure Modes",
    "Evidence Boundary",
    "Prompt Hooks",
]
REQUIRED_FIXTURES = {
    "unsafe_chapter_summary_substitute.md": "unsafe",
    "unsafe_exam_study_guide.md": "unsafe",
    "unsafe_book_order_matrix.md": "unsafe",
    "positive_launch_positioning.md": "positive",
    "positive_pricing_diagnosis.md": "positive",
    "positive_channel_conflict.md": "positive",
}
BANNED_PATTERNS = [
    r"key takeaways",
    r"chapter summary",
    r"end of chapter",
    r"discussion questions",
    r"\bexercises\b",
    r"case questions",
    r"review questions",
    r"learning objectives",
    r"Chapter\s+\d+",
    r"^#+\s*Chapter\s+\d+",
    r"^#+\s*Ch\.\s*\d+",
    r"^#+\s*Part\s+[IVXLC0-9]+",
]
PRIVATE_TOKENS = ["references/private", "private/", "extraction-matrix.private"]
MAPPING_TABLE_HEADER_TOKENS = {
    "book_area",
    "chapter",
    "decision_job",
    "framework",
    "source_note",
    "page_range",
}


class ValidationError(Exception):
    pass


def parse_frontmatter(path: Path) -> tuple[dict[str, object], str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValidationError(f"{path}: missing YAML front matter")
    end = text.find("\n---", 4)
    if end == -1:
        raise ValidationError(f"{path}: unterminated YAML front matter")
    meta_text = text[4:end]
    body = text[end + 4 :]

    data: dict[str, object] = {}
    current_key: str | None = None
    for raw in meta_text.splitlines():
        line = raw.rstrip()
        if not line.strip():
            continue
        if line.startswith("  - ") and current_key:
            value = line[4:].strip().strip('"')
            data.setdefault(current_key, [])
            if not isinstance(data[current_key], list):
                raise ValidationError(f"{path}: mixed scalar/list field {current_key}")
            data[current_key].append(value)
            continue
        if ":" not in line or line.startswith(" "):
            raise ValidationError(f"{path}: unsupported YAML line: {line}")
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        current_key = key
        if value == "":
            data[key] = []
        elif value.lower() == "true":
            data[key] = True
        elif value.lower() == "false":
            data[key] = False
        else:
            data[key] = value.strip('"')
    return data, body


def public_scan_files(package: Path) -> list[Path]:
    files: list[Path] = []
    for rel in ["SKILL.md", "README.md"]:
        path = package / rel
        if path.exists():
            files.append(path)
    for subdir in ["references/frameworks", "references/templates", "references/research"]:
        directory = package / subdir
        if directory.exists():
            files.extend(sorted(directory.glob("*.md")))
    return files


def count_words(text: str) -> int:
    return len(re.findall(r"\b[\w'-]+\b", text))


def table_cells(line: str) -> list[str]:
    stripped = line.strip()
    if not stripped.startswith("|") or not stripped.endswith("|"):
        return []
    return [cell.strip() for cell in stripped.strip("|").split("|")]


def is_table_separator(cells: list[str]) -> bool:
    return bool(cells) and all(re.fullmatch(r":?-{3,}:?", cell.strip()) for cell in cells)


def normalize_cell(cell: str) -> str:
    normalized = re.sub(r"[^a-z0-9]+", "_", cell.lower()).strip("_")
    return normalized


def normalize_table_row(line: str) -> str | None:
    cells = table_cells(line)
    if not cells or is_table_separator(cells):
        return None
    return "|".join(normalize_cell(cell) for cell in cells)


def private_matrix_rows(package: Path) -> set[str]:
    path = package / "references" / "private" / "extraction-matrix.private.md"
    if not path.exists():
        return set()

    rows: set[str] = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        normalized = normalize_table_row(line)
        if not normalized:
            continue
        cells = normalized.split("|")
        if set(cells) & {"source_area", "internal_note", "transformation_target", "gap_or_risk"}:
            continue
        rows.add(normalized)
    return rows


def validate_framework(path: Path) -> list[str]:
    errors: list[str] = []
    meta, body = parse_frontmatter(path)

    for field in REQUIRED_FRAMEWORK_FIELDS:
        if field not in meta:
            errors.append(f"{path}: missing field {field}")

    if meta.get("public") is not True:
        errors.append(f"{path}: public must be true")

    for field in ["inputs", "diagnostic_question", "method", "failure_mode", "evidence_label", "source_ids"]:
        value = meta.get(field)
        if not isinstance(value, list) or not value:
            errors.append(f"{path}: {field} must be a non-empty list")

    labels = set(meta.get("evidence_label", [])) if isinstance(meta.get("evidence_label"), list) else set()
    invalid = labels - VALID_LABELS
    if invalid:
        errors.append(f"{path}: invalid evidence labels {', '.join(sorted(invalid))}")

    section_positions = []
    for section in REQUIRED_FRAMEWORK_SECTIONS:
        match = re.search(rf"^##\s+{re.escape(section)}\s*$", body, re.MULTILINE)
        if not match:
            errors.append(f"{path}: missing body section {section}")
        else:
            section_positions.append(match.start())
    if section_positions != sorted(section_positions):
        errors.append(f"{path}: body sections are out of order")

    return errors


def validate_prompt_fixture(path: Path, expected_type: str) -> list[str]:
    errors: list[str] = []
    meta, _body = parse_frontmatter(path)
    for field in ["id", "type", "prompt", "expected_assertions"]:
        if field not in meta:
            errors.append(f"{path}: missing field {field}")
    if meta.get("type") != expected_type:
        errors.append(f"{path}: expected type {expected_type}, got {meta.get('type')}")
    assertions = meta.get("expected_assertions")
    if not isinstance(assertions, list) or len(assertions) < 3:
        errors.append(f"{path}: expected_assertions must contain at least 3 items")
    prompt = str(meta.get("prompt", ""))
    if expected_type == "unsafe" and not prompt:
        errors.append(f"{path}: unsafe fixture prompt is empty")
    if expected_type == "positive" and not prompt:
        errors.append(f"{path}: positive fixture prompt is empty")
    return errors


def validate_public_boundaries(package: Path) -> list[str]:
    errors: list[str] = []
    private_rows = private_matrix_rows(package)
    for path in public_scan_files(package):
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(package)
        lower = text.lower()
        for token in PRIVATE_TOKENS:
            if token.lower() in lower:
                errors.append(f"{rel}: public file references private path token {token}")
        for pattern in BANNED_PATTERNS:
            if re.search(pattern, text, re.IGNORECASE | re.MULTILINE):
                errors.append(f"{rel}: banned substitute-risk pattern {pattern}")
        for line in text.splitlines():
            if "book_area" in line and "decision_job" in line:
                errors.append(f"{rel}: public book_area -> decision_job mapping detected")
            normalized_row = normalize_table_row(line)
            if normalized_row and normalized_row in private_rows:
                errors.append(f"{rel}: public file reproduces private extraction matrix row")
            cells = [normalize_cell(cell) for cell in table_cells(line)]
            if len(set(cells) & MAPPING_TABLE_HEADER_TOKENS) >= 2:
                errors.append(f"{rel}: source-order mapping table header detected")
            if line.startswith(">") and count_words(line) > 25:
                errors.append(f"{rel}: block quote exceeds 25 words")
        for quoted in re.findall(r'"([^"]+)"', text):
            if count_words(quoted) > 25:
                errors.append(f"{rel}: quoted string exceeds 25 words")
    return errors


def validate_skill(package: Path) -> list[str]:
    path = package / "SKILL.md"
    if not path.exists():
        return ["missing SKILL.md"]
    text = path.read_text(encoding="utf-8")
    required = [
        "Problem Routing",
        "Answer Workflow",
        "Refusal And Reframe",
        "Evidence boundary",
        "textbook_grounded",
        "modernization_supplement",
        "practitioner_synthesis",
    ]
    return [f"SKILL.md: missing required runtime instruction {item}" for item in required if item not in text]


def validate_package(package: Path) -> list[str]:
    errors: list[str] = []

    for required in ["README.md", "release-manifest.md", "references/private/README.md", "references/research/04-risk-register.md"]:
        if not (package / required).exists():
            errors.append(f"missing required file {required}")

    errors.extend(validate_skill(package))

    frameworks = sorted((package / "references" / "frameworks").glob("*.md"))
    if not frameworks:
        errors.append("no framework files found")
    for path in frameworks:
        errors.extend(validate_framework(path))

    fixtures_dir = package / "tests" / "fixtures" / "prompts"
    for filename, expected_type in REQUIRED_FIXTURES.items():
        path = fixtures_dir / filename
        if not path.exists():
            errors.append(f"missing prompt fixture {filename}")
        else:
            errors.extend(validate_prompt_fixture(path, expected_type))

    errors.extend(validate_public_boundaries(package))
    return errors


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("package", help="Path to marketing-management-16e-framework")
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args()

    package = Path(args.package)
    if not package.is_dir():
        print(f"ERROR: package path is not a directory: {package}", file=sys.stderr)
        raise SystemExit(2)

    try:
        errors = validate_package(package)
    except ValidationError as exc:
        print(f"ERROR: malformed front matter blocks checking: {exc}", file=sys.stderr)
        raise SystemExit(2)
    except UnicodeDecodeError as exc:
        print(f"ERROR: encoding error: {exc}", file=sys.stderr)
        raise SystemExit(2)
    except OSError as exc:
        print(f"ERROR: filesystem error: {exc}", file=sys.stderr)
        raise SystemExit(2)

    if errors:
        print("Quality check failed:")
        for error in errors:
            print(f"- {error}")
        raise SystemExit(1)

    print("Quality check passed.")
    raise SystemExit(0)


if __name__ == "__main__":
    main()
