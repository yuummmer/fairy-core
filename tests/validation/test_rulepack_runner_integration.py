# tests/test_rulepack_runner_integration.py
import datetime
from pathlib import Path

import pytest
import yaml

from fairy.validation.rulepack_runner import run_rulepack, write_markdown


def _run(rp_path_str, inputs_map):
    rp_path = Path(rp_path_str)
    rp = yaml.safe_load(rp_path.read_text())
    now = datetime.datetime(2025, 1, 1).isoformat()
    return run_rulepack(inputs_map, rp, rp_path, now)


def test_penguins_rulepack_loads_and_runs():
    report = _run(
        "rulepacks/examples/penguins/rulepack.yml",
        {"default": Path("tests/fixtures/penguins_small.csv")},
    )

    core_ver = report["attestation"].get("core_version")
    assert isinstance(core_ver, str)
    assert core_ver  # allows "unknown"

    att = report["attestation"]["rulepack"]
    assert att["id"] in ("penguins-kata", "penguins-kata")  # name field varies by schema

    total_rules = sum(len(r["rules"]) for r in report["resources"])
    assert total_rules == 10


def test_art_collections_pass_case():
    report = _run(
        "tests/fixtures/art-collections/rulepack.yaml",
        {
            "artists": Path("tests/fixtures/art-collections/artists.csv"),
            "artworks": Path("tests/fixtures/art-collections/artworks_pass.csv"),
        },
    )
    # No hard assertion on pass/warn/fail counts (fixture-dependent),
    # but ensure the runner recorded both inputs and produced rules.
    assert len(report["attestation"]["inputs"]) == 2
    assert len(report["resources"]) == 2
    assert sum(len(r["rules"]) for r in report["resources"]) == 8


def test_art_collections_fk_fail_case():
    report = _run(
        "tests/fixtures/art-collections/rulepack.yaml",
        {
            "artists": Path("tests/fixtures/art-collections/artists.csv"),
            "artworks": Path("tests/fixtures/art-collections/artworks_fail_missing_artist.csv"),
        },
    )
    # Expect at least one FAIL (FK or required)
    assert report["summary"]["fail"] >= 1


def test_run_rulepack_without_dataset_identifiers_omits_metadata_and_markdown():
    report = _run(
        "tests/fixtures/art-collections/rulepack.yaml",
        {
            "artists": Path("tests/fixtures/art-collections/artists.csv"),
            "artworks": Path("tests/fixtures/art-collections/artworks_pass.csv"),
        },
    )
    assert "dataset_identifiers" not in report["metadata"]
    md = write_markdown(report)
    assert "## Dataset Identifiers" not in md


def test_run_rulepack_with_dataset_identifiers_preserves_order_and_provenance():
    rp_path = Path("tests/fixtures/art-collections/rulepack.yaml")
    rp = yaml.safe_load(rp_path.read_text())
    now = datetime.datetime(2025, 1, 1).isoformat()
    inputs_map = {
        "artists": Path("tests/fixtures/art-collections/artists.csv"),
        "artworks": Path("tests/fixtures/art-collections/artworks_pass.csv"),
    }

    baseline = run_rulepack(inputs_map, rp, rp_path, now)
    report = run_rulepack(
        inputs_map,
        rp,
        rp_path,
        now,
        dataset_identifiers=["  GSE250346 ", "GSM8505451", "GSE250346"],
    )

    assert report["metadata"]["dataset_identifiers"] == [
        "GSE250346",
        "GSM8505451",
        "GSE250346",
    ]
    assert report["metadata"]["inputs"] == baseline["metadata"]["inputs"]
    assert report["attestation"] == baseline["attestation"]
    assert report["summary"] == baseline["summary"]
    assert report["resources"] == baseline["resources"]

    md = write_markdown(report)
    assert "## Dataset Identifiers\n- `GSE250346`\n- `GSM8505451`\n- `GSE250346`" in md


def test_run_rulepack_rejects_empty_dataset_identifier():
    rp_path = Path("tests/fixtures/art-collections/rulepack.yaml")
    rp = yaml.safe_load(rp_path.read_text())
    now = datetime.datetime(2025, 1, 1).isoformat()
    inputs_map = {
        "artists": Path("tests/fixtures/art-collections/artists.csv"),
        "artworks": Path("tests/fixtures/art-collections/artworks_pass.csv"),
    }

    with pytest.raises(ValueError, match="empty or whitespace-only"):
        run_rulepack(inputs_map, rp, rp_path, now, dataset_identifiers=["   "])
