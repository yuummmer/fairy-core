import csv
from copy import deepcopy

from fairy.validation.rulepack_runner import run_rulepack, write_markdown


def _orders_report(tmp_path, customer_ids, *, severity="fail", field="id"):
    orders = tmp_path / "orders.csv"
    customers = tmp_path / "customers.csv"
    customers.write_text("id\nC000\n", encoding="utf-8")
    with orders.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["customer_id"])
        writer.writerows([value] for value in customer_ids)

    rule = {
        "id": "orders_have_customers",
        "type": "foreign_key",
        "severity": severity,
        "from": {"table": "orders", "field": "customer_id"},
        "to": {"table": "customers", "field": field},
    }
    return run_rulepack(
        inputs_map={"orders": orders, "customers": customers},
        rulepack={"resources": [{"pattern": "orders.csv", "rules": [rule]}]},
        rp_path=tmp_path / "rulepack.yaml",
        now_iso="2026-01-01T00:00:00Z",
    )


def test_foreign_key_failure_shows_mapping_and_distinct_missing_values(tmp_path):
    report = _orders_report(tmp_path, ["C000", "C002", "C001", "C002"])
    md = write_markdown(report)

    assert "### [FAIL] orders_have_customers — foreign_key" in md
    assert "Source: `orders.customer_id`" in md
    assert "Target: `customers.id`" in md
    assert "Estimated missing count: 2" in md
    assert "Missing values:\n- `C001`\n- `C002`" in md
    assert "C000" not in md
    assert "Showing first" not in md


def test_foreign_key_preview_uses_total_beyond_json_sample_without_mutating_it(tmp_path):
    report = _orders_report(tmp_path, [f"C{i:03}" for i in range(1, 61)])
    original = deepcopy(report)
    md = write_markdown(report)

    assert "Estimated missing count: 60" in md
    assert "`C005`" in md
    assert "C006" not in md
    assert "Showing first 5 of 60 missing values" in md
    assert report == original


def test_foreign_key_warning_at_limit_is_not_truncated(tmp_path):
    report = _orders_report(tmp_path, ["C001", "C002", "C003", "C004", "C005"], severity="warn")
    md = write_markdown(report)

    assert "### [WARN] orders_have_customers — foreign_key" in md
    assert "`C005`" in md
    assert "Showing first" not in md


def test_foreign_key_empty_and_multiline_ids_each_have_one_visible_item(tmp_path):
    md = write_markdown(_orders_report(tmp_path, ["", "C`01\n# other"]))

    assert "- _(empty)_" in md
    assert "- `` C`01\\n# other ``" in md
    assert "\n# other" not in md


def test_foreign_key_pass_and_configuration_error_have_no_missing_values(tmp_path):
    passed = write_markdown(_orders_report(tmp_path, ["C000"]))
    error = write_markdown(_orders_report(tmp_path, ["C001"], field="unknown"))

    assert "[PASS] orders_have_customers" in passed
    assert "Error: column_not_found" in error
    for md in (passed, error):
        assert "Estimated missing count" not in md
        assert "Missing values:" not in md
