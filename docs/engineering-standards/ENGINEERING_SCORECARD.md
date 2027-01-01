# Engineering Quality Scorecard

Internal Mojo Engineering Lab review standard; not an external certification.

| Category | Weight | Evidence |
|---|---:|---|
| Code quality | 15 | SOLID, DRY, maintainability, error handling |
| Architecture and API | 10 | OpenAPI, contracts, service boundaries |
| Quality and automation | 20 | Unit, Karate, browser and regression evidence |
| Security and privacy | 15 | OWASP, secrets, authorization, dependencies |
| Data and cloud | 5 | GCP IAM, data minimization, integrity |
| CI/CD | 10 | GitHub Actions, deployment and rollback |
| Observability and SRE | 10 | Datadog, health, SLOs, cost |
| AI engineering | 5 | Evaluation, permissions, human confirmation |
| Documentation | 5 | Root README and technical documents |
| Accessibility | 5 | WCAG 2.2 AA and responsive behavior |

Rate each applicable category 100 (meets), 75 (minor gaps), 50 (significant gaps), 25 (major deficiencies), or 0 (fails). Pending is not a passing score. Document and independently review any N/A justification. Normalize by applicable weights: sum(weight * rating) / sum(applicable weight). Report assessment coverage separately. No approval until all applicable categories are assessed. Target >=95/100; unresolved critical or high blocking findings override the score. Required CI and evidence must pass; owner authorizes merge.

## Copyable review record
PR / commit:
Reviewer / date:
Category ratings and evidence links:
N/A rationale:
Weighted score:
Assessment coverage:
Critical/high blockers:
Recommendations:
Decision: Pending / Approve / Request changes
README updated or rationale:
Rollback:
 
## References
[Google Engineering Practices](https://google.github.io/eng-practices/), [OWASP](https://owasp.org/), [DORA](https://dora.dev/), [Google SRE](https://sre.google/books/), [OpenAPI](https://www.openapis.org/), [WCAG](https://www.w3.org/TR/WCAG22/), [NIST SSDF](https://csrc.nist.gov/projects/ssdf), [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework).
