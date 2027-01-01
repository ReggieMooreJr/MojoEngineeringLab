# Datadog observability and production setup

## Account and cost
Visit https://www.datadoghq.com/ and https://www.datadoghq.com/pricing/. Create an account and select the available free trial or free tier if offered for your region and product. Infrastructure Free does not imply free Browser RUM, Logs or Synthetics. Confirm product pricing, retention, quotas and trial expiration before enabling ingestion. Do not enter payment details unless you accept the terms. This PR does not create an account.

## Browser monitoring
In Datadog create a Browser RUM application, select your site region, copy its application ID and browser client token (never an API key). Configure GitHub repository variables DD_RUM_APPLICATION_ID, DD_RUM_CLIENT_TOKEN, DD_SITE (e.g. datadoghq.com), DD_RUM_ENABLED=true. Default is disabled. Browser client tokens are public by design. Set allowed origins where supported. Start at 10% sampling, session replay 0%, user interactions off, resource and long-task collection on. Review consent requirements and privacy before enabling; never send picks, identity, credentials or family data. The shared service is injected into every packaged HTML page. No monitoring starts locally unless configured. See https://docs.datadoghq.com/real_user_monitoring/browser/setup/ .

## Production deployment
Proposed host: GitHub Pages, not the family Surge site. Enable Pages with GitHub Actions as source, configure github-pages environment protection and branch restrictions. Set repository variable PRODUCTION_DEPLOY_ENABLED=true only after owner approval and host verification. The workflow deploys only public/ assets after unit tests, then runs read-only Karate checks against the deployment URL. No automatic rollback: on failure disable deployments, inspect logs and redeploy the last known-good commit through an approved revert. Configure PROD_API_HEALTH_URL only after the NFL API exists; the initial smoke suite validates the homepage and optional health endpoint.

## Validation
Check the production workflow, Karate reports, browser console and RUM explorer. Verify no duplicate SDK loads and no personal data. RUM may be blocked by consent or browser extensions. No live validation has been performed in this PR.
