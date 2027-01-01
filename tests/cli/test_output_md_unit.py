import re
from pathlib import Path

from fairy.cli.output_md import emit_markdown, emit_preflight_markdown


def test_emit_markdown_creates_file(tmp_path: Path):
    md = tmp_path / "report.md"
    payload = {
        "run_at": "2025-01-01T00:00:00Z",
        "dataset_id": {"filename": "x.csv", "sha256": "0" * 64},
        "summary": {"n_rows": 1, "n_cols": 1, "fields_validated": ["a"]},
        "warnings": [],
    }
    emit_markdown(md, payload)
    assert md.exists()
    assert "FAIRy Validation Report" in md.read_text()


def test_emit_preflight_markdown_creates_file(tmp_path: Path):
    md = tmp_path / "preflight.md"
    att = {
        "rulepack_id": "demo",
        "rulepack_version": "0.0.1",
        "fairy_version": "0.0.0",
        "run_at_utc": "2025-01-01T00:00:00Z",
        "submission_ready": True,
        "fail_count": 0,
        "warn_count": 0,
        "inputs": {"samples": {}, "files": {}},
    }
    # New signature: emit_preflight_markdown(md_path, report, resolved_codes, prior_codes)
    report = {
        "schema_version": "1.0.0",
        "generated_at": "2025-01-01T00:00:00Z",
        "dataset_id": "sha256:" + "0" * 64,
        "metadata": {
            "inputs": {"samples": {}, "files": {}},
            "rulepack": {"path": "/test", "sha256": "0" * 64},
        },
        "summary": {"by_level": {"pass": 0, "warn": 0, "fail": 0}, "by_rule": {}},
        "results": [],
        "_legacy": {"attestation": att, "findings": []},
    }
    emit_preflight_markdown(md, report, resolved_codes=[], prior_codes=None)
    assert md.exists()
    txt = md.read_text(encoding="utf-8")
    assert "FAIRy Preflight Report" in txt
    assert "submission_ready" in txt


def test_preflight_markdown_table_row_survives_pipes_and_newlines(tmp_path: Path):
    md = tmp_path / "preflight.md"
    report = {
        "schema_version": "1.0.0",
        "generated_at": "2025-01-01T00:00:00Z",
        "dataset_id": "sha256:" + "0" * 64,
        "metadata": {
            "inputs": {"samples": {}, "files": {}},
            "rulepack": {"id": "demo", "version": "0.0.1"},
        },
        "summary": {"by_level": {"pass": 0, "warn": 0, "fail": 1}, "by_rule": {}},
        "results": [
            {
                "rule": "R1",
                "level": "fail",
                "count": 1,
                "samples": [
                    {
                        "row": 2,
                        "column": "a|b\nc",
                        "value": "x|y\nz|`w`",
                        "message": "bad `value`",
                    }
                ],
            }
        ],
    }
    emit_preflight_markdown(md, report, resolved_codes=[], prior_codes=None)
    lines = md.read_text(encoding="utf-8").splitlines()
    row = next(line for line in lines if line.startswith("| fail | R1 |"))
    # Split on unescaped pipes only: a table row must have exactly 4 cells.
    cells = re.split(r"(?<!\\)\|", row.strip())[1:-1]
    assert row.endswith("|") and len(cells) == 4, f"table row has {len(cells)} cells: {row!r}"
