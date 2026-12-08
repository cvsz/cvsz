#!/usr/bin/env python3
"""Validate the ZEAZDEV portfolio catalog and profile README."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
CATALOG = ROOT / "docs" / "PORTFOLIO-CATALOG.md"

EXPECTED = {
    "ZEAZDEV Core & Platform": 23,
    "AI, Agents & Knowledge": 41,
    "Commerce, Finance & Business": 36,
    "Developer Tools, APIs & Security": 21,
    "Apps, Media, Gaming & Collaboration": 30,
    "Education, Samples & Documentation": 13,
    "Infrastructure, Devices & Systems": 4,
    "Portfolio, Governance & Templates": 5,
    "Needs Classification": 3,
    "Archived / Legacy": 15,
}
METRICS = {
    "Repositories discovered": 191,
    "Active (not archived)": 176,
    "Archived": 15,
    "Categorized active repositories": 173,
    "Needs manual classification": 3,
}


def fail(message: str) -> None:
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def read_metric(text: str, label: str) -> int:
    match = re.search(
        rf"^\|\s*{re.escape(label)}\s*\|\s*(\d+)\s*\|$",
        text,
        re.MULTILINE,
    )
    if not match:
        fail(f"Missing snapshot metric: {label}")
    return int(match.group(1))


def main() -> None:
    if not README.is_file():
        fail("README.md not found")
    if not CATALOG.is_file():
        fail("docs/PORTFOLIO-CATALOG.md not found")

    readme = README.read_text(encoding="utf-8")
    catalog = CATALOG.read_text(encoding="utf-8")

    for label, expected in METRICS.items():
        actual = read_metric(catalog, label)
        if actual != expected:
            fail(f"{label}: expected {expected}, found {actual}")

    headings = list(re.finditer(r"^## (.+?) \((\d+)\)$", catalog, re.MULTILINE))
    actual_counts: dict[str, int] = {}
    all_names: list[str] = []

    for index, heading in enumerate(headings):
        section_name = heading.group(1)
        declared_count = int(heading.group(2))
        section_end = headings[index + 1].start() if index + 1 < len(headings) else len(catalog)
        section_text = catalog[heading.end():section_end]
        names = re.findall(r"^- \[`([^`]+)`\]", section_text, re.MULTILINE)
        actual_counts[section_name] = len(names)
        all_names.extend(names)
        if len(names) != declared_count:
            fail(
                f"Section '{section_name}': heading says {declared_count}, "
                f"but contains {len(names)} entries"
            )

    if set(actual_counts) != set(EXPECTED):
        missing = sorted(set(EXPECTED) - set(actual_counts))
        unexpected = sorted(set(actual_counts) - set(EXPECTED))
        fail(f"Section set mismatch; missing={missing}, unexpected={unexpected}")

    for section, expected in EXPECTED.items():
        if actual_counts[section] != expected:
            fail(f"Section '{section}': expected {expected}, found {actual_counts[section]}")

    duplicates = sorted({name for name in all_names if all_names.count(name) > 1})
    if duplicates:
        fail(f"Duplicate repository names: {', '.join(duplicates)}")

    if len(all_names) != METRICS["Repositories discovered"]:
        fail(f"Inventory has {len(all_names)} entries, expected 191")

    categorized = sum(actual_counts[name] for name in list(EXPECTED)[:8])
    manual = actual_counts["Needs Classification"]
    archived = actual_counts["Archived / Legacy"]
    if categorized != METRICS["Categorized active repositories"]:
        fail(f"Categorized active total is {categorized}, expected 173")
    if categorized + manual != METRICS["Active (not archived)"]:
        fail("Active inventory does not reconcile with categorized + manual entries")
    if categorized + manual + archived != METRICS["Repositories discovered"]:
        fail("Total inventory does not reconcile with active + archived entries")

    workflow_dir = ROOT / ".github" / "workflows"
    forbidden_secret_names = ("POLIEDBC_PAT", "GPG_PASSPHRASE", "GPG_SIGNING_KEY")
    for workflow_path in sorted(workflow_dir.rglob("*.yml")) + sorted(workflow_dir.rglob("*.yaml")):
        workflow_text = workflow_path.read_text(encoding="utf-8")
        for secret_name in forbidden_secret_names:
            if secret_name in workflow_text:
                fail(f"{workflow_path.relative_to(ROOT)} references sensitive secret {secret_name}")

    required_link = "[**Open the full portfolio catalog**](docs/PORTFOLIO-CATALOG.md)"
    if required_link not in readme:
        fail("Profile README is missing the portfolio catalog link")

    print(
        "PASS: 191 unique repositories; 176 active; 15 archived; "
        "173 categorized; 3 pending classification; all 10 section counts match."
    )


if __name__ == "__main__":
    main()
