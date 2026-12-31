# Mojo Engineering Hub

**Canonical project:** [Mojo Engineering Hub — GitHub repository](https://github.com/ReggieMooreJr/MojoEngineeringLab)  
**Project:** MOJO Engineering Lab, an independent engineering portfolio  
**Owner:** Reginald L. Moore Jr.  
**Status:** In development; this file describes the documentation organization, not a deployed production service.  
**Reviewed:** 2026-12-31

## What this hub is

Mojo Engineering Hub is the central navigation point for the independent engineering portfolio. The repository name remains `MojoEngineeringLab`; “Mojo Engineering Hub” is the documentation and portfolio umbrella, not a separate verified domain or separate GitHub repository.

**Start here:** [Project README](../README.md) · [Roadmap](ROADMAP.md) · [Security policy](../SECURITY.md) · [Portfolio preview source](../public/index.html) · [Baseline tests](../tests/test_baseline.py) · [CI workflow](../.github/workflows/ci.yml).

## Engineering documentation map

| Area | Current source of truth | State |
| --- | --- | --- |
| Project introduction | [README](../README.md) | Independent portfolio baseline |
| Architecture and features | [Roadmap](ROADMAP.md) | Proposed work; architecture documentation planned |
| Full-stack frontend | [Portfolio page](../public/index.html) | Initial static baseline |
| Quality engineering | [Baseline tests](../tests/test_baseline.py) | Baseline checks only |
| CI/CD | [CI workflow](../.github/workflows/ci.yml) | CI file exists; live run results not asserted |
| Security / privacy | [Security policy](../SECURITY.md) | Baseline policy; implementation work planned |
| AI-assisted engineering | [Roadmap](ROADMAP.md) | Proposed; do not claim implemented agents |
| Data pipelines | [Roadmap](ROADMAP.md) | Planned |
| E-commerce sandbox | [Roadmap](ROADMAP.md) | Planned |
| SRE / observability | [Roadmap](ROADMAP.md) | Planned |
| Deployment | [README](../README.md) | Intentionally disabled pending isolated configuration and owner approval |

## Rules for all future documents

1. Begin new engineering documentation with a link back to **[Mojo Engineering Hub](ENGINEERING_HUB.md)**, and link to the applicable source files in this repository.
2. Keep exact repository URLs under `https://github.com/ReggieMooreJr/MojoEngineeringLab`; do not point to the original family holiday project as the engineering hub.
3. Distinguish **implemented**, **tested**, **planned**, **blocked** and **not verified**. A file's existence does not confirm its deployment or effectiveness.
4. Use synthetic test fixtures; do not copy family photographs, personal data, holiday competition records, tokens or private account details into this portfolio.
5. Changes start in reviewed pull requests. Do not merge into `main` or deploy without the owner's authorization.
6. For any new module, document purpose, architecture, setup, tests, security, observability, release/rollback, owner and evidence links.
7. Check all relative Markdown links and deployment URLs before approving a PR. Do not replace unverified live URLs with invented new hosting domains.

## Previous template provenance

The repository was cloned from the separate Moore–Ross Christmas Pick'em project. That is **source history**, not the Mojo product. The ongoing [MOJO-001 cleanup PR](https://github.com/ReggieMooreJr/MojoEngineeringLab/pull/1) removes inherited holiday application files, release workflows and documents from the new working tree. Those legacy items belong to the original repository, not to this hub. Git history may still contain historical material; review and remediate any secrets separately.

## Review checklist

- [ ] Every retained engineering document links back to this hub.
- [ ] No retained page or document misidentifies Mojo as the holiday application.
- [ ] Internal paths resolve against the proposed cleaned repository tree.
- [ ] All feature implementation statuses are evidence-based.
- [ ] No live environment is claimed or modified without verification.
- [ ] Owner reviews the diff, automated checks and privacy impacts before merge.
