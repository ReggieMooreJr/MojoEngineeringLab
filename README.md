# Mojo Engineering Hub

**Project reference:** [Mojo Engineering Hub](docs/ENGINEERING_HUB.md)

Independent engineering portfolio by Reginald L. Moore Jr. This sanitized baseline replaces the inherited holiday application. Planned modules: AI engineering, quality automation, security, e-commerce, data engineering and SRE. Only implemented and tested capabilities should be described as complete.

## Local development
Run `python -m http.server 8000 --directory public` and open http://localhost:8000. Run `python -m unittest discover -s tests -v` for baseline checks.

## Delivery
Feature branches are reviewed through pull requests. CI validates and packages only `public/`. Deployment is intentionally disabled until independent environments, credentials and approvals are configured. Never use family-site endpoints or data.

See [roadmap](docs/ROADMAP.md) and [security policy](SECURITY.md).

## Engineering review standards
Proposed [Engineering Quality Scorecard](docs/engineering-standards/ENGINEERING_SCORECARD.md): target 95/100 with evidence-based reviews and mandatory blocking gates. Business or technical changes must update this README and link relevant technical documentation; otherwise explain why not in the PR. Automated enforcement is not yet implemented.
