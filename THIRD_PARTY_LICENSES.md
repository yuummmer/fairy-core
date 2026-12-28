# Third-Party Dependency Licenses

FAIRy-core relies on separately licensed Python packages. These dependencies retain their respective licenses and copyright notices.

The following inventory reflects the resolved runtime dependencies in the audited Python 3.12 Linux environment. Actual versions and dependencies may vary by platform and installation date.

## Direct runtime dependencies

| Package | Audited version | License |
|---|---|---|
| pandas | 2.3.3 | BSD-3-Clause |
| PyYAML | 6.0.3 | MIT |
| python-dateutil | 2.9.0.post0 | Apache-2.0 / BSD dual licensing |
| jsonschema | 4.25.1 | MIT |
| pydantic | 2.12.5 | MIT |

## Transitive runtime dependencies

| Package | Audited version | License |
|---|---|---|
| annotated-types | 0.7.0 | MIT |
| attrs | 25.4.0 | MIT |
| jsonschema-specifications | 2025.9.1 | MIT |
| numpy | 2.4.0 | BSD-3-Clause AND 0BSD AND MIT AND Zlib AND CC0-1.0 |
| pydantic-core | 2.41.5 | MIT |
| pytz | 2025.2 | MIT |
| referencing | 0.37.0 | MIT |
| rpds-py | 0.30.0 | MIT |
| six | 1.17.0 | MIT |
| typing-extensions | 4.15.0 | PSF-2.0 |
| typing-inspection | 0.4.2 | MIT |
| tzdata | 2025.3 | Apache-2.0 |

## Scope

This inventory documents runtime dependencies for the audited environment.

Development, testing and optional tooling dependencies are not included in this table.

Dependencies are installed separately through Python package management rather than incorporated into FAIRy-core's source code.

Consult each dependency's distributed license files for authoritative licensing terms, copyright notices and attribution requirements.

This inventory does not replace the original dependency licenses.
