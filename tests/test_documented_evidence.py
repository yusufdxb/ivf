"""Documentation that names evidence must match the files in the tree."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
# These three describe the v0.1.0-rc1 tag, so their ids and digests live at that tag.
TAG_DOCS = {"v0.1.0-rc1.md", "independent-rc1-reproduction.md", "ivf-v0.1.0-rc1.md"}
DOCS = [ROOT / "README.md", *sorted(p for p in (ROOT / "docs").rglob("*.md") if p.name not in TAG_DOCS)]
FLAGSHIP = "cartpole-v1-physx-vs-newton"

pytestmark = pytest.mark.reproduction


def test_referenced_evidence_bundles_exist() -> None:
    pattern = re.compile(r"(?:artifacts|validation)/evidence/[a-z0-9-]+-\d{8}T\d{6}Z-[0-9a-f]{8}")
    references = {(doc.name, ref) for doc in DOCS for ref in pattern.findall(doc.read_text())}
    assert references
    assert sorted(r for r in references if not (ROOT / r[1]).is_dir()) == []


def test_manifest_guide_pins_match_the_shipped_captures() -> None:
    guide = (ROOT / "docs" / "manifests.md").read_text()
    pins = re.findall(r"path: (artifacts/\S+)\n\s+bundle_sha256: ([0-9a-f]{64})", guide)
    assert pins
    for path, digest in pins:
        assert digest in (ROOT / path / "COMPLETE").read_text(), path


def test_documented_validity_check_count_matches_the_flagship_record() -> None:
    (record,) = (ROOT / "artifacts" / "evidence").glob(f"{FLAGSHIP}-*/validity.json")
    expected = str(json.loads(record.read_text())["n_checks"])
    for name in ("README.md", "docs/case-study.md", "docs/review-in-five-minutes.md"):
        counts = re.findall(r"\b(\d+) checks\b", (ROOT / name).read_text())
        assert counts and set(counts) == {expected}, name


def test_verdict_example_matches_the_shipped_record() -> None:
    schema = (ROOT / "docs/evidence-schema.md").read_text()
    section = schema.split("## `verdict.json`", 1)[1]
    example = json.loads(section.split("```json", 1)[1].split("```", 1)[0])
    shipped = json.loads(
        (ROOT / "validation/evidence" / example["run_id"] / "verdict.json").read_text()
    )
    shipped.pop("description")
    assert example == shipped
