# Contributing to FAIRy-core

🎋 Thanks for your interest in FAIRy-core!

FAIRy-core is the local-first validation engine for FAIR research data. It powers rulepack-based checks and reports for datasets across domains (omics, museums, etc.).

We welcome contributions from data stewards, curators, researchers, and developers—especially around rule types, rulepacks, tests, and documentation.

> Before contributing, please read our [Code of Conduct](./CODE_OF_CONDUCT.md).

---

## Ways to contribute

There are many useful ways to help:

- **Use FAIRy-core** and open issues for bugs, confusing behavior, or rough edges.
- **Improve the engine**: rule types, report schema stability, performance.
- **Add or refine rulepacks** (especially for real repositories like ENA, GEO,
  museum standards, etc.).
- **Improve tests and fixtures**, including golden tests.
- **Improve documentation**: README, PRDs/specs, examples.

If you’re new, look for issues labeled `good first issue` or `help wanted` in the issue tracker.

### Contributing rulepacks (recommended starting point)

Rulepacks are a recommended starting point for community contributions.

**Official rulepack repositories:**

- [GEO](https://github.com/yuummmer/fairy-rulepacks-geo)
- [INSDC](https://github.com/yuummmer/fairy-rulepacks-insdc)
- [Darwin Core](https://github.com/yuummmer/fairy-rulepacks-darwincore)
- [SORTEE](https://github.com/yuummmer/fairy-rulepacks-sortee)

All official rulepacks are licensed under CC0-1.0.

See the [FAIRy Rulepack Registry](https://github.com/yuummmer/fairy-rulepack-registry)
for available rulepacks.

**Where to contribute what:**
- If you want to add or improve repository-specific checks (e.g., GEO / ENA): contribute in the relevant rulepack repo.
- If you need a new rule type / engine capability to support a rulepack: contribute here in `fairy-core`.

If you’re not sure where something belongs, open an issue and we’ll route it.
---

## Getting started

1. **Find or open an issue**
   - Check the [issue tracker](../../issues) for something interesting.
   - New contributors: start with `good first issue` or `help wanted`.
   - For new ideas, open an issue to discuss before you start coding.
   - If an issue contains ambiguous requirements or requires decisions about public interfaces, schemas, architecture, or intended user workflows, discuss the proposed approach with a maintainer before implementation.

2. **Fork and clone the repository**
   - Fork this repo on GitHub.
   - Clone your fork locally:

     ```bash
     git clone https://github.com/<your-username>/fairy-core.git
     cd fairy-core
     ```

3. **Create a feature branch**
   ```bash
   git switch -c feat/short-description

   ```

4. **Set up your environment**

    - Create and activate a virtual environment
    - Install dependencies (including dev tools) according to the README:

   ```bash
   pip install -e ".[dev]"
    ```
    - Install pre-commit hooks if configured:
    ```bash
    pre-commit install
    ```
5. **Make your changes**

   - Keep changes focused and small where possible
   - Update or add tests as needed.
   - Update documentation if behavior or APIs change

6. **Run checks locally**
   - Run the test suite (e.g. pytest).
   - Run linters/formatters (e.g. pre-commit run --all-files).

7. **Submit a Pull Request**
   - Push your branch to your fork:
    ```bash
    git push -u origin feat/short-description
    ```
   - Open a Pull Request (PR) against the main branch of yuummmer/fairy-core.
   - In the PR description, include:
        - a short summary of what you changed and why
        - a reference to the issue number (e.g. Fixes #42)
        - any notes for reviewers (breaking changes, migration notes, etc.)

Pull requests are reviewed based on maintainer availability, project priorities, readiness, and alignment with the roadmap.
Constructive follow-up questions are welcome.
---
## AI-assisted contributions

AI-assisted contributions are welcome, but contributors are responsible for everything they submit.

If you use AI or automated coding tools, please review and understand the resulting changes before opening a pull request. Make sure that:

* You have reviewed the complete diff yourself.
* You understand the changes well enough to explain and maintain them.
* Relevant tests and checks have been run and pass.
* The changes follow FAIRy-core's existing architecture and conventions.
* Generated reasoning, prompts, tool output, or other unintended artifacts have been removed.

Please don't submit automatically generated pull requests that you have not personally reviewed. PRs that appear to contain unreviewed generated output may be closed without detailed maintainer review.

### Human accountability and automated participation

FAIRy-core welcomes responsible AI-assisted contributions.
Every contribution must have an accountable human
contributor who understands, reviews, and takes
responsibility for the work submitted.

This policy applies to:

- Code and documentation contributions
- Issues and pull requests
- Discussions and comments
- Code reviews and responses to maintainer feedback
- Applications for stewardship or maintainer roles

Unattended automated submissions and communications are not accepted unless explicitly authorized by a maintainer.

Contributors must personally review AI-assisted communications before submitting them and be able to engage directly with maintainers.

Prospective maintainers and module stewards must personally express interest and engage directly with existing maintainers. Applications submitted solely through an AI agent or automated intermediary are not accepted.

Maintainers may decline or close contributions that lack sufficient human accountability, project alignment,or meaningful human review, without conducting a detailed technical review.

---

## Specs & PRDs

Product Requirements Documents (PRDs) and design specs are maintained in docs/prd/:

- Preflight Report Schema v.1.0.0
    Stable JSON schema for fairy preflight reports.

These documents serve as living "contract" documentation for downstream users and help contributors understand design decisions. If you are working on something that touches these areas, please skim the relevant PRD first and reference it in your PR.

---

## Maintainers & module stewards

At the moment, FAIRy-core is primarily maintained by the project founder.

We're interested in building a small group of module stewards (maintainers-in-training) who can help own specific areas, such as:

- Rule types and engine internals
- Rulepacks and repository-aligned checks (ENA, GEO, museum data, etc.)
- Tests and golden fixtures
- Documentation and examples

If you’re interested in a longer-term role, see [MAINTAINERS.md](./MAINTAINERS.md) and [Call for module stewards and maintainers](https://github.com/yuummmer/fairy-core/issues/34) for details on how to get involved.

---
## Licensing of contributions

By contributing to this repository, you agree that:

- Contributions to the core engine code (e.g. files under `src/fairy/**`, excluding rulepacks) are licensed under **Apache-2.0**.
- Contributions to rulepacks are licensed under **CC0-1.0**.
- Contributions to samples and test fixtures (e.g. under `samples/**` or `tests/fixtures/**`) are licensed under **CC BY-4.0**.

See [LICENSES.md](./LICENSES.md) for the repository's licensing structure.

If you are contributing code or content copied or adapted from another project, please ensure that its license is compatible with the applicable FAIRy license and include any required attribution.

### Developer Certificate of Origin (DCO)

FAIRy-core uses the [Developer Certificate of Origin (DCO), version 1.1](https://developercertificate.org/).

All new contribution commits must be signed off by their authors. By signing off, contributors certify that they have the right to submit their contributions under the applicable project license.

To sign off a commit, use:

```bash
git commit -s -m "Description of your changes"
```

This adds a `Signed-off-by` trailer to your commit message using your configured Git name and email address.

The DCO is not a copyright assignment or Contributor License Agreement (CLA). Contributors retain ownership of their contributions.

Commit authors and DCO sign-offs must use an accountable contributor identity. Placeholder identities, generic bot identities, and fabricated contact information are not acceptable.

Contributors may use established pseudonyms and GitHub-provided privacy-preserving noreply email addresses, provided they remain accountable for their contributions.

Passing automated DCO and contribution provenance checks does not guarantee acceptance. Maintainers retain discretion to request additional clarification concerning contribution provenance.
