# FAIRy-core Release Checklist

This checklist supports consistent, reproducible software
releases of FAIRy-core. It should be reviewed for each release
and adapted as the release process evolves.

## 1. Release preparation

- [ ] Define the release scope.
- [ ] Resolve or explicitly defer release-blocking issues.
- [ ] Determine the release version (major, minor, or patch).
- [ ] Update the version in `pyproject.toml` and any other
      applicable version declarations.
- [ ] Update `CHANGELOG.md` with changes, fixes, and any
      breaking changes.
- [ ] Review dependency and licensing changes, if applicable.

## 2. Documentation

- [ ] Review `README.md` for accuracy and current capabilities.
- [ ] Verify that documented CLI examples work.
- [ ] Review documentation affected by the release.
- [ ] Check rulepack references and documentation links.
- [ ] Update `CITATION.cff` to reflect the release.
- [ ] Review licensing and contributor governance references
      if relevant policies have changed.

## 3. Local validation

Refresh the editable installation before testing to ensure
installed package metadata reflects the intended version.

- [ ] Run `pip install -e ".[dev]"`.
- [ ] Confirm the version using `fairy --version`.
- [ ] Confirm generated reports record the correct FAIRy version.
- [ ] Run the full test suite (`pytest -q`).
- [ ] Run `pre-commit run --all-files`.
- [ ] Run representative validation and preflight workflows.
- [ ] Verify that expected reports and artifacts are generated.

## 4. Release review

- [ ] Confirm that all intended changes are committed.
- [ ] Ensure contribution commits satisfy DCO requirements.
- [ ] Open or review the release preparation pull request.
- [ ] Confirm all required GitHub Actions checks pass.
- [ ] Merge approved release changes into `main`.

## 5. Build and publish

- [ ] Confirm local `main` is up to date and clean.
- [ ] Build the distribution packages from the intended release
      commit using a clean environment.
- [ ] Validate package metadata and license information.
- [ ] Test installation of the built package in a fresh
      virtual environment.
- [ ] Create and push the corresponding Git version tag.
- [ ] Create a GitHub release with release notes.
- [ ] Publish to PyPI, if applicable.

## 6. Post-release verification

- [ ] Confirm the GitHub release points to the intended commit.
- [ ] Confirm published package metadata is correct.
- [ ] Verify installation from the published distribution,
      if applicable.
- [ ] Confirm the installed CLI reports the correct version.
- [ ] Close completed release-related issues and tasks.
- [ ] Record any follow-up issues identified during the release.
