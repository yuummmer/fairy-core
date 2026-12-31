import json
import subprocess
import sys

import pytest


def _run(*args):
    return subprocess.run(
        [sys.executable, "-m", "fairy.cli", *args], text=True, capture_output=True
    )


def test_fk_pass(tmp_path):
    out = tmp_path / "out.json"
    r = _run(
        "validate",
        "--rulepack",
        "tests/fixtures/art-collections/rulepack.yaml",
        "--inputs",
        "artworks=tests/fixtures/art-collections/artworks_pass.csv",
        "--inputs",
        "artists=tests/fixtures/art-collections/artists.csv",
        "--report-json",
        str(out),
    )
    assert r.returncode == 0
    data = json.loads(out.read_text())
    assert data["summary"]["fail"] == 0


def test_fk_fail(tmp_path):
    out = tmp_path / "out.json"
    r = _run(
        "validate",
        "--rulepack",
        "tests/fixtures/art-collections/rulepack.yaml",
        "--inputs",
        "artworks=tests/fixtures/art-collections/artworks_fail_missing_artist.csv",
        "--inputs",
        "artists=tests/fixtures/art-collections/artists.csv",
        "--report-json",
        str(out),
    )
    assert r.returncode == 1


@pytest.mark.parametrize("named_inputs", [True, False])
def test_validate_extensionless_tsv(tmp_path, named_inputs):
    manifest = tmp_path / "manifest"
    manifest.write_text("sample-id\tabsolute-filepath\ns1\t/tmp/s1.fastq.gz\n", encoding="utf-8")
    csv_file = tmp_path / "other.csv"
    csv_file.write_text("sample-id,absolute-filepath\ns2,/tmp/s2.fastq.gz\n", encoding="utf-8")
    rulepack = tmp_path / "rulepack.json"
    rulepack.write_text(
        json.dumps(
            {
                "id": "required-columns",
                "resources": [
                    {
                        "pattern": "*",
                        "rules": [
                            {
                                "id": "columns",
                                "type": "required",
                                "columns": ["sample-id", "absolute-filepath"],
                            }
                        ],
                    }
                ],
            }
        ),
        encoding="utf-8",
    )
    report = tmp_path / "report.json"

    if named_inputs:
        inputs = ["--inputs", f"manifest={manifest}", "--inputs", f"other={csv_file}"]
        override = "manifest=tab"
    else:
        inputs = [str(manifest)]
        override = "default=tab"
    r = _run(
        "validate",
        "--rulepack",
        str(rulepack),
        *inputs,
        "--delimiter",
        override,
        "--report-json",
        str(report),
    )

    assert r.returncode == 0, r.stderr
    assert json.loads(report.read_text(encoding="utf-8"))["summary"]["pass"] == (
        2 if named_inputs else 1
    )


@pytest.mark.parametrize(
    ("overrides", "message"),
    [
        (["tab"], "expects name=tab or name=comma"),
        (["manifest=space"], "expects name=tab or name=comma"),
        (["unknown=tab"], "unknown input"),
        (["manifest=tab", "manifest=comma"], "specified more than once"),
    ],
)
def test_validate_rejects_invalid_delimiter(tmp_path, overrides, message):
    manifest = tmp_path / "manifest"
    manifest.write_text("id\tpath\ns1\t/tmp/file\n", encoding="utf-8")
    rulepack = tmp_path / "rulepack.json"
    rulepack.write_text("{}", encoding="utf-8")
    options = [arg for override in overrides for arg in ("--delimiter", override)]

    r = _run("validate", "--rulepack", str(rulepack), "--inputs", f"manifest={manifest}", *options)

    assert r.returncode == 2
    assert message in r.stderr


def test_validate_single_dataset_identifier(tmp_path):
    out_json = tmp_path / "report.json"
    out_md = tmp_path / "report.md"

    r = _run(
        "validate",
        "--rulepack",
        "rulepacks/examples/penguins/rulepack.yml",
        "--inputs",
        "default=tests/fixtures/penguins_small.csv",
        "--dataset-identifier",
        "GSE250346",
        "--report-json",
        str(out_json),
        "--report-md",
        str(out_md),
    )

    assert r.returncode == 1
    data = json.loads(out_json.read_text(encoding="utf-8"))
    assert data["metadata"]["dataset_identifiers"] == ["GSE250346"]
    assert "default" in data["metadata"]["inputs"]

    md = out_md.read_text(encoding="utf-8")
    assert "## Dataset Identifiers\n- `GSE250346`" in md


def test_validate_multiple_dataset_identifiers_preserve_order_duplicates_and_trimming(tmp_path):
    out_json = tmp_path / "report.json"
    out_md = tmp_path / "report.md"

    r = _run(
        "validate",
        "--rulepack",
        "tests/fixtures/art-collections/rulepack.yaml",
        "--inputs",
        "artworks=tests/fixtures/art-collections/artworks_pass.csv",
        "--inputs",
        "artists=tests/fixtures/art-collections/artists.csv",
        "--dataset-identifier",
        "  GSE250346  ",
        "--dataset-identifier",
        "doi:10.1234/my dataset",
        "--dataset-identifier",
        "GSE250346",
        "--dataset-identifier",
        "id`with`ticks\nand\rnewlines",
        "--report-json",
        str(out_json),
        "--report-md",
        str(out_md),
    )

    assert r.returncode == 0, r.stderr
    data = json.loads(out_json.read_text(encoding="utf-8"))
    assert data["metadata"]["dataset_identifiers"] == [
        "GSE250346",
        "doi:10.1234/my dataset",
        "GSE250346",
        "id`with`ticks\nand\rnewlines",
    ]
    assert set(data["metadata"]["inputs"].keys()) == {"artworks", "artists"}
    assert len(data["attestation"]["inputs"]) == 2
    assert all(item["sha256"] for item in data["attestation"]["inputs"])
    assert data["attestation"]["rulepack"]["id"]

    md = out_md.read_text(encoding="utf-8")
    inputs_idx = md.index("## Inputs")
    ids_idx = md.index("## Dataset Identifiers")
    findings_idx = md.index("## Findings for ")
    assert inputs_idx < ids_idx < findings_idx
    assert "- `GSE250346`" in md
    assert "- `doi:10.1234/my dataset`" in md
    assert "- `` id`with`ticks\\nand\\rnewlines ``" in md


def test_validate_without_dataset_identifiers_omits_field_and_section(tmp_path):
    out_json = tmp_path / "report.json"
    out_md = tmp_path / "report.md"

    r = _run(
        "validate",
        "--rulepack",
        "tests/fixtures/art-collections/rulepack.yaml",
        "--inputs",
        "artworks=tests/fixtures/art-collections/artworks_pass.csv",
        "--inputs",
        "artists=tests/fixtures/art-collections/artists.csv",
        "--report-json",
        str(out_json),
        "--report-md",
        str(out_md),
    )

    assert r.returncode == 0, r.stderr
    data = json.loads(out_json.read_text(encoding="utf-8"))
    assert "dataset_identifiers" not in data["metadata"]
    md = out_md.read_text(encoding="utf-8")
    assert "## Dataset Identifiers" not in md


@pytest.mark.parametrize("bad_identifier", ["", "   ", "\t\n"])
def test_validate_rejects_empty_dataset_identifier(tmp_path, bad_identifier):
    r = _run(
        "validate",
        "--rulepack",
        "tests/fixtures/art-collections/rulepack.yaml",
        "--inputs",
        "artworks=tests/fixtures/art-collections/artworks_pass.csv",
        "--inputs",
        "artists=tests/fixtures/art-collections/artists.csv",
        "--dataset-identifier",
        bad_identifier,
    )

    assert r.returncode == 2
    assert "--dataset-identifier cannot be empty or whitespace-only" in r.stderr
