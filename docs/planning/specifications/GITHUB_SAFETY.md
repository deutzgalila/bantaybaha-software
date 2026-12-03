# BantayBaha: public GitHub safety plan

**Updated:** 12 November 2026. **Status:** Required by the user's explicit privacy instruction; planning only. No repository, ignore configuration, hooks or CI have been created. The [development brief](../decisions/PROJECT_BRIEF.md) and [application/delivery plan](APPLICATION_AND_DELIVERY.md) retain the implementation hold.

The [official-source privacy research](../../research/BANTAYBAHA_GITHUB_PRIVACY.md), checked 12 November 2026, documents Git/GitHub, Vite and Docker behavior, available public-repository protections and their limitations. Recheck live provider settings when implementation is authorized.

## Public and private material

The future public repository contains application source, documentation, dependency records, placeholder configuration examples, small synthetic fixtures and approved research manifests. It must not contain actual account/report records, password hashes, sessions, recovery codes, credentials, private database dumps or operational logs. Use synthetic examples in issues, screenshots, test output and pull-request descriptions too. Project attribution intentionally included in the manuscript is distinct from private application records.

The future `.gitignore` must exclude real environment files while allowing deliberately sanitized examples, secret/key material, private backup/export paths, local database storage, runtime logs, local caches/environments and designated large generated data/model directories. Prefer path-specific exclusions: do not hide all JSON/CSV/SQL files, source-controlled migrations, lockfiles or intended synthetic fixtures. Check both excluded private examples and allowed public fixtures during later verification.

Commit an `.env.example` containing variable names and non-working placeholders only. Each installation supplies its own private configuration and initially generated credentials. Do not distribute a shared Administrator password in source, setup examples or demo fixtures.

## Controls beyond ignore rules

Treat `.gitignore` as one control rather than a guarantee. Review the actual staged content before every commit and use local secret detection before publication, backed by available GitHub scanning/push protection and CI checks. Local hooks can be bypassed; CI after a push cannot prevent that initial upload. These tools can miss private data and unsupported secret formats; a green check is not proof of safe publication. Inspect the existing tracked files and history before the first public push later. Adding ignore rules does not erase content already tracked or previously committed.

Keep server secrets out of client-visible configuration, built frontend files and public endpoints. Vite's `VITE_*` values are client-visible even if the originating environment file is ignored; also review any custom client-variable exposure. The future container build needs independently reviewed `.dockerignore` rules and appropriate artifact copying; Git ignore rules alone do not define the container build context. Prevent environment files, dumps and private local state from entering images or published build artifacts.

For public fork contributions, run ordinary tests with synthetic data and no production secrets. Do not run untrusted contributor code in a privileged workflow or expose deployment credentials to it. Review code, dependency/configuration changes and workflow changes before merging; the user remains the merge reviewer under the accepted contribution plan. Actual repository settings and available provider controls must be checked later.

## Exposure response and later verification

If a credential is published, revoke or rotate it promptly, then follow an appropriate tracked-file/history cleanup process. Removing a file in a later commit does not neutralize a leaked credential or remove all public copies. Avoid copying the exposed value into issue reports or logs. Private-data exposure requires a separately assessed removal response.

Before public release later, verify ignore-rule behavior, tracked/staged content and history, scanner configuration, frontend/build artifacts and fork workflow permissions. Document residual limits without reproducing sensitive values. This plan does not claim those checks have passed, and no secret search or repository mutation is being performed during grilling.
