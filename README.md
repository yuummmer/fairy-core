<!-- Project badges -->
[![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Rulepacks: CC0-1.0](https://img.shields.io/badge/Rulepacks-CC0%E2%80%911.0-lightgrey.svg)](rulepacks/examples/LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-informational.svg)](#)
[![pre-commit](https://img.shields.io/badge/pre--commit-enabled-brightgreen.svg)](.pre-commit-config.yaml)

# FAIRy Core

FAIRy helps research data producers and recipients validate datasets against explicit requirements before handoff, submission, or integration.

It provides local-first, rules-based preflight validation for research data and metadata, with actionable fix guidance, provenance, and packaging support for repository submission.

**FAIRy Core** is the open-source validation and packaging engine behind FAIRy. It powers the CLI and can be used by other FAIRy interfaces and workflows.

Learn more about the FAIRy project at [datadabra.com](https://www.datadabra.com/).

**Project status:** FAIRy-core is actively maintained by its
founder, Jennifer Slotnick. We welcome community contributions
and are seeking module stewards to help maintain specific
areas of the project.

See [MAINTAINERS.md](./MAINTAINERS.md) for details.

### Why FAIRy

- **Local-first:** Validate research data on your own machine without requiring a cloud service.
- **Requirements-driven:** Encode repository, institutional, and workflow-specific requirements as reusable, versioned
  rulepacks.
- **Actionable:** Identify data, metadata, and packaging problems before handoff, with findings that guide human review and
  correction.
- **Traceable:** Generate structured, shareable validation reports documenting the checks performed and their outcomes,
  supporting reproducible and independently verifiable data handoffs.
---
## Who FAIRy is for

FAIRy supports organizations and individuals involved in
preparing, evaluating, and transferring research data against
explicit requirements.

- **Journals and publishers:** Define reusable data submission
  checks and support consistent editorial and data review workflows.
- **Repositories and standards communities:** Encode submission
  requirements and community standards as versioned rulepacks.
- **Research labs and core facilities:** Validate datasets and
  associated metadata before transfer, integration, or publication.
- **Data stewards and curators:** Review validation findings and
  evidence to support consistent data acceptance decisions.
- **Scientific software and platform teams:** Integrate
  requirements-driven validation into existing data pipelines
  and handoff workflows.
---
### What's in this repo

FAIRy Core provides the CLI and reusable engine for
FAIRy's validation and packaging workflows, including
`fairy preflight` and `fairy validate`.

- ✅ Validates research data and metadata against versioned rulepacks.
- ✅ Checks relationships across datasets, including foreign-key integrity.
- ✅ Validates package requirements and referenced artifacts.
- ✅ Produces machine-readable JSON and human-readable Markdown reports
  with PASS, WARN, and FAIL outcomes.
- ✅ Supports provenance, attestation, and optional export bundles.
- 🧪 Includes example rulepacks, test fixtures, and validation scenarios.
- 🚧 Under active development; interfaces may evolve before v1.0.

> For a demonstration of project workspaces, guided fixes, and
> visual workflows, see [FAIRy Lab](https://github.com/yuummmer/fairy-lab),
> a Streamlit-based application built on the core engine.
---
## Quickstart: Validate a sample dataset

Try FAIRy locally using a small penguins dataset included
in this repository. This introductory example demonstrates
validation findings using intentionally imperfect data.

**Requirements:** Python 3.10+ and Git.

### 1. Install FAIRy Core

```bash
git clone https://github.com/yuummmer/fairy-core.git
cd fairy-core

python -m venv .venv
source .venv/bin/activate
pip install -e .

fairy --version
```

### 2. Validate the example dataset

```bash
mkdir -p .tmp

fairy validate \
  --rulepack rulepacks/examples/penguins/rulepack.yml \
  --inputs default=tests/fixtures/penguins_small.csv \
  --report-json .tmp/penguins_report.json \
  --report-md .tmp/penguins_report.md
```

### 3. Review the results

```bash
cat .tmp/penguins_report.md
```

Expected validation summary:

| Outcome | Count |
|---------|------:|
| PASS    | 8     |
| WARN    | 1     |
| FAIL    | 1     |

The example intentionally contains validation issues.
The warning and failure are expected results.

The generated reports include rulepack and software versions,
input provenance, and actionable validation findings.

### Custom input delimiters

For a tab-delimited file without a `.tsv` or `.tab` suffix, set its separator explicitly:

```bash
fairy validate --rulepack rulepack.yml \
  --inputs manifest=pe-64-manifest --delimiter manifest=tab \
  --report-json report.json
```

`--delimiter NAME=tab|comma` can be repeated for different inputs.
Use `--delimiter default=tab` with a single positional file.

Inputs without an override still use tabs for `.tsv`/`.tab`
and commas otherwise.

### Dataset identifiers

Include optional dataset identifiers (such as DOIs or repository accessions) in generated JSON and Markdown validation reports with repeatable `--dataset-identifier`:

```bash
fairy validate \
  --rulepack rulepacks/examples/penguins/rulepack.yml \
  --inputs default=tests/fixtures/penguins_small.csv \
  --dataset-identifier "GSE250346" \
  --dataset-identifier "GSM8505451" \
  --report-json .tmp/penguins_report.json \
  --report-md .tmp/penguins_report.md
```

For additional examples and command options, see the
[CLI documentation](./docs/cli.md).
---
## Choose a workflow

- **Validate (`fairy validate`):** Check one or more datasets
  against a rulepack and generate JSON and Markdown validation
  reports. Suitable for individual dataset checks, cross-dataset
  validation, and integration into existing workflows.

- **Preflight (`fairy preflight`):** Run a supported preflight
  profile to generate validation reports and associated handoff
  artifacts. Current profiles include GEO and generic
  two-input workflows.

- **Visual demonstration ([FAIRy Lab](https://github.com/yuummmer/fairy-lab)):**
  Explore project workspaces, guided fixes, and visual validation
  workflows through a Streamlit-based demonstration application.

See the [CLI documentation](./docs/cli.md) for command options
and supported profiles.
---
## Rulepacks

FAIRy Core provides the validation engine. Rulepacks define
the requirements against which datasets and packages are checked.

This separation allows validation requirements to evolve
independently of the core engine and supports reuse across
repositories, standards, institutions, and scientific workflows.

### Rulepack registry

The [FAIRy Rulepack Registry](https://github.com/yuummmer/fairy-rulepack-registry)
provides a machine-readable index for discovering rulepacks
and their versions.

Official rulepacks are maintained in separate CC0-licensed
repositories. Individual repositories document their scope,
supported requirements, and maturity.

This repository also includes small educational rulepacks
under `rulepacks/examples/` for learning and testing.

### Public rulepack repositories

| Repository | Validation domain |
|------------|-------------------|
| [GEO](https://github.com/yuummmer/fairy-rulepacks-geo) | Gene expression data submission requirements |
| [INSDC / ENA](https://github.com/yuummmer/fairy-rulepacks-insdc) | Sequence data and associated metadata |
| [Darwin Core](https://github.com/yuummmer/fairy-rulepacks-darwincore) | Biodiversity and occurrence data |
| [SORTEE-aligned](https://github.com/yuummmer/fairy-rulepacks-sortee) | Reproducibility checks for ecology and evolution research packages |

See each repository for its supported requirements, available
versions, examples, and development status.

### Example: GEO bulk RNA-seq preflight

This example uses an external, versioned GEO rulepack to
validate sample and file metadata and generate handoff artifacts.

From the `fairy-core` repository, with FAIRy installed:

```bash
# Clone the GEO rulepack repository if not already present
git clone https://github.com/yuummmer/fairy-rulepacks-geo.git \
  ../fairy-rulepacks-geo

# Run preflight
fairy preflight geo \
  --rulepack ../fairy-rulepacks-geo/rulepacks/geo_bulk_seq/v0_2_0.json \
  --samples ../fairy-rulepacks-geo/rulepacks/geo_bulk_seq/fixtures/samples.tsv \
  --files ../fairy-rulepacks-geo/rulepacks/geo_bulk_seq/fixtures/files.tsv \
  --out-dir .tmp/geo-preflight

# Review the generated report
cat .tmp/geo-preflight/preflight_report.md
```

Expected results for the provided fixtures:

- FAIL: 0
- WARN: 0
- Submission ready: True
- Exit code: 0

The output directory contains:

- `preflight_report.json` — machine-readable validation report
- `preflight_report.md` — human-readable validation report
- `manifest.json` — handoff manifest
- `artifacts/` — associated generated artifacts

Submission readiness reflects the requirements encoded in the
selected rulepack and does not guarantee repository acceptance.

For available validation rules and configuration options,
see the [Rule types reference](./docs/rule-types.md).
---
## Reports and validation evidence

FAIRy produces structured, shareable reports that support
human review, automated workflows, and reproducible data
handoffs.

### Report formats

- **JSON:** Machine-readable validation results for automated
  processing and integration.
- **Markdown:** Human-readable findings for researchers,
  curators, data stewards, and reviewers.

### Validation evidence

Reports record:

- PASS, WARN, and FAIL outcomes.
- Rule identifiers and finding details.
- FAIRy and rulepack versions.
- Input file provenance, including SHA-256 hashes.
- Validation timestamps.
- Record-level or cross-dataset violation details, where applicable.

Preflight workflows additionally generate a manifest and
associated handoff artifacts, depending on the selected profile.

### Automation

FAIRy exposes validation outcomes through CLI exit codes:

- `0` — no FAIL findings.
- `1` — one or more FAIL findings.

Automated workflows can inspect the JSON report to apply
additional acceptance criteria, including handling warnings.

See the [reporting documentation](./docs/reporting.md) and
[preflight report schema](./schemas/preflight_report_v1.schema.json)
for technical details.
---
## Documentation

- [Getting started](./docs/getting-started.md)
- [CLI usage](./docs/cli.md)
- [Rule types and configuration](./docs/rule-types.md)
- [Parameter files](./docs/params.md)
- [Understanding validation errors](./docs/understanding-errors.md)
- [Reports and validation evidence](./docs/reporting.md)
- [Handoff manifests](./docs/manifest.md)
- [Example validation exercises](./docs/katas/)

For technical specifications and architectural rationale, see
the [PRDs](./docs/prd/) and
[Architecture Decision Records](./decisions/).
---
## Development

From an activated virtual environment in the repository root:

```bash
pip install -e ".[dev]"
pre-commit install

# Run the test suite
pytest -q

# Run code quality and formatting checks
pre-commit run --all-files
```

See [CONTRIBUTING.md](./CONTRIBUTING.md) for contribution
workflows, development expectations, testing requirements,
and Developer Certificate of Origin (DCO) sign-off instructions.
---

## Repo layout
```bash
fairy-core/
├── src/fairy/          # Core validation engine and CLI
├── rulepacks/          # Educational example rulepacks
├── schemas/            # Machine-readable schemas
├── examples/           # Reference examples
├── demos/              # Demonstration workflows
├── fixtures/           # Reference fixtures
├── tests/              # Automated tests and test fixtures
├── scripts/            # Development and utility scripts
├── docs/               # Documentation and technical specifications
├── decisions/          # Architecture Decision Records
└── .github/workflows/  # Continuous integration workflows

```
---
## License

FAIRy-core uses a mixed licensing model:

- **Core engine and CLI:** Apache-2.0.
- **Official and example rulepacks:** CC0-1.0, as documented
  in their respective repositories and license files.
- **Samples and test fixtures:** CC BY-4.0, where applicable.
- **Code of Conduct:** CC BY-4.0, adapted from Contributor
  Covenant v2.1.

See:

- [LICENSE](./LICENSE) — Apache-2.0 software license.
- [LICENSES.md](./LICENSES.md) — repository licensing map.
- [NOTICE](./NOTICE) — copyright and attribution information.
- [THIRD_PARTY_LICENSES.md](./THIRD_PARTY_LICENSES.md) —
  third-party licensing information.

For commercial inquiries, contact hello@datadabra.com.

---
## Contributing

We welcome contributions from researchers, data stewards,
curators, software developers, and standards communities.

Contributions may include rulepacks, validation capabilities,
tests, documentation, and integration examples.

New contributors are encouraged to start with open issues
labeled `good first issue` or `help wanted`.

Before contributing, please review:

- [Contributing guidelines](./CONTRIBUTING.md) — development
  workflow, testing, AI-assisted contributions, licensing,
  and DCO sign-off requirements.
- [Code of Conduct](./CODE_OF_CONDUCT.md) — community
  behavior and reporting procedures.
- [Maintainers and module stewards](./MAINTAINERS.md) —
  project governance and longer-term contribution opportunities.

All new contributions require Developer Certificate of Origin
(DCO) sign-off.
---
## Citation

If you use FAIRy in research, publications, presentations,
or reproducibility workflows, please cite the version used.

Citation metadata is maintained in [CITATION.cff](./CITATION.cff)
and is also available through GitHub's "Cite this repository"
feature.
---
## Roadmap

See [ROADMAP.md](./ROADMAP.md) for planned capabilities and
development priorities, and the
[issue tracker](https://github.com/yuummmer/fairy-core/issues)
for individual enhancements, bugs, and contribution opportunities.

Development priorities evolve in response to community feedback,
scientific use cases, and project requirements.
---
## Integration examples

FAIRy can serve as a rules-based validation layer within
existing scientific data pipelines, submission systems,
and workflow orchestration tools.

See [FAIRy Integration Examples](https://github.com/yuummmer/fairy-integration-examples)
for reference implementations.

- **Workato scientific data handoff:** Demonstrates invoking
  FAIRy locally from an orchestrated workflow and routing
  downstream actions based on PASS, WARN, or FAIL outcomes.

External systems manage orchestration and downstream decisions,
while FAIRy evaluates explicit requirements and produces
structured validation evidence.
---
## Pilots and scientific collaborations

We welcome collaborations with journals, repositories,
research institutions, core facilities, and scientific
software teams interested in improving research data handoffs.

Potential collaboration areas include:

- Encoding data submission and acceptance requirements.
- Validating relationships across scientific datasets.
- Generating reproducible validation evidence.
- Integrating validation into existing scientific workflows.
- Developing and evaluating domain-specific rulepacks.

If you are interested in exploring a use case or piloting
FAIRy in your workflow, contact hello@datadabra.com.

For general technical questions or feature suggestions,
use the [issue tracker](https://github.com/yuummmer/fairy-core/issues).
