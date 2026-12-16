import json

import pytest

from fairy.validation.rulepack_runner import run_rulepack, write_markdown


def test_large_findings_keep_all_rows_in_json(tmp_path):
    data = tmp_path / "data.csv"
    data.write_text("value\n" + "bad\n" * 10_000, encoding="utf-8")
    rules = [
        {"id": "known", "type": "enum", "column": "value", "allow": ["ok"], "severity": "warn"},
        {"id": "distinct", "type": "unique", "columns": ["value"], "severity": "fail"},
        {"id": "present", "type": "required", "columns": ["value"], "severity": "fail"},
    ]
    pack = {"id": "preview", "version": "1", "resources": [{"pattern": "data.csv", "rules": rules}]}
    report = run_rulepack({"default": data}, pack, tmp_path / "pack.yml", "2026-01-01T00:00:00Z")
    before = json.dumps(report)
    markdown = write_markdown(report)

    assert json.dumps(report) == before
    evidence = {r["id"]: r["evidence"] for r in report["resources"][0]["rules"]}
    rows = list(range(1, 10_001))
    assert evidence["known"]["out_of_set"]["rows"] == rows
    assert evidence["distinct"]["duplicates"][0]["rows"] == rows[1:]
    assert "- PASS: 1\n- WARN: 1\n- FAIL: 1" in markdown
    assert "[WARN] known" in markdown and "[FAIL] distinct" in markdown
    assert "(count=10000)" in markdown
    assert "(count=9999)" in markdown
    assert markdown.count("Showing first 10 rows") == 2
    assert ", 9999," not in markdown
    assert len(markdown) < 2000


def render(evidence, rule_type="range"):
    rule = {"id": "example", "type": rule_type, "status": "FAIL", "evidence": evidence}
    return write_markdown({"resources": [{"rules": [rule]}]})


@pytest.mark.parametrize("size", [1, 10, 11])
def test_range_preview_boundary(size):
    rows = list(range(1, size + 1))
    markdown = render({"out_of_bounds": {"rows": rows, "count": size}})
    assert f"Out of bounds rows {rows[:10]} (count={size})" in markdown
    assert ("Showing first 10 rows" in markdown) == (size > 10)


def test_regex_previews_rows_and_examples_separately():
    samples = [{"row": n, "value": f"bad-{n}"} for n in range(1, 8)]
    markdown = render(
        {
            "regex": "x",
            "mode": "matches",
            "rows": list(range(1, 8)),
            "count": 7,
            "samples": samples,
        },
        "regex",
    )
    assert "(count=7)" in markdown
    assert "bad-5" in markdown and "bad-6" not in markdown
    assert "Showing first 5 examples" in markdown
    assert "Showing first 10 rows" not in markdown


def test_required_counts_distinct_rows_not_cells():
    evidence = {"count": 4, "nullish": {"rows_by_column": {"a": [1, 2], "b": [2, 3]}}}
    assert "rows [1, 2, 3] (count=3)" in render(evidence, "required")


def test_missing_artifacts_count_records_separately_from_references():
    missing = [{"row": i // 2 + 1, "reference": f"file-{i}"} for i in range(12)]
    markdown = render({"missing": missing, "missing_count": 12}, "referenced_artifacts")
    assert "Missing references: 12" in markdown
    assert "Affected rows: 6" in markdown
    assert "Showing first 5 missing artifacts" in markdown
    assert "file-4" in markdown and "file-5" not in markdown


@pytest.mark.parametrize("key", ["invalid_url_rows", "empty_or_whitespace_rows"])
def test_direct_row_evidence_is_bounded(key):
    markdown = render({key: list(range(1, 101))})
    assert "(count=100)" in markdown
    assert "Showing first 10 rows" in markdown
    assert ", 11," not in markdown
