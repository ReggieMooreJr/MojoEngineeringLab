# Architecture baseline

The initial portfolio is a static, responsive site served from public/. Browser JavaScript filters capabilities; no backend, account, payment or AI integration is live. The source repository and Actions provide evidence. Build artifacts contain only allowlisted public assets.

## Decisions
- ADR-001: isolate the new portfolio from inherited family services and data.
- ADR-002: static-first public UI; add APIs behind separately deployed, authenticated services.
- ADR-003: keep credentials out of client bundles; use synthetic data, sandbox payments and isolated storage.
- ADR-004: foundation PRs target main in dependency order; no automatic production deployment. Establish protected dev/UAT/prod promotion after baseline approval.

## Trust boundaries
Public browser -> static hosting. Future API, identity provider, data store and model provider are separate boundaries and require threat models, scoped credentials, rate limits, audit logging and integration tests before activation.
