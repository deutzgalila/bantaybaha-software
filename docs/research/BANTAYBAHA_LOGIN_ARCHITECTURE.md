# BantayBaha login architecture research

**Decision disposition:** Q60 accepts username/password, server-side sessions, protected cookies, and the same-origin website/API architecture. Q59 accepts public Reporter registration with administrator-assigned staff roles. The earlier unaccepted-proposal descriptions below retain research history; exact recovery and permission policies remain open.

**Researched:** 11 November 2026. **Status:** recommendation for discussion; no implementation or accepted role policy. Context: React/Vite/TypeScript, FastAPI, PostgreSQL, required local reproducibility, an initial Render/Neon deployment, and approximately twenty days to demonstrate the connected research core.

## Recommendation

Use **application username/password login with server-side sessions** for the course release. Keep the login boundary in FastAPI and store accounts and revocable sessions in PostgreSQL. Use established password-hashing libraries and browser security controls; do not invent cryptography. This is a project-specific judgment: a reproducible demonstration with seeded local accounts benefits from avoiding required Google access, inbox access, and email delivery during login. Public self-registration can use the same architecture. Running locally and online does not itself require a managed authentication provider.

Prefer one browser origin for the built frontend and API. This requires a small adjustment to the initial separate Render static-site/API plan, explained below. Authentication method, account registration, permissions, and public-preview access remain separate decisions.

## Options compared

| Method | Useful properties | Cost to this project | Judgment |
| --- | --- | --- | --- |
| First-party username/password + server session | Works with local PostgreSQL and seeded accounts; no identity-provider or mail request during ordinary login | Team owns credential security, throttling, recovery, session handling, and dependency updates | Best fit for the bounded course release if these controls are included |
| Google OpenID Connect, directly or through managed auth | Delegates Google credential authentication; users avoid another application password | Requires Google connectivity/accounts, OAuth project configuration, registered callbacks, token validation, and application permission mapping | Good later option if actual users prefer Google; not necessary for local/hosted parity |
| Email magic link or OTP | Removes the application's ordinary password-entry flow | Depends on inbox access and email delivery; adds token expiry, resend limits, redirects, and delivery troubleshooting | Poor default for a time-constrained demonstration without established email infrastructure |

Google documents project credentials, redirect configuration, and ID-token validation. Managed auth can supply integration features, but it does not decide BantayBaha roles. Do not assume that any provider's present free tier guarantees future capacity or unrestricted use. [Google OpenID Connect](https://developers.google.com/identity/openid-connect/openid-connect).

As a concrete email example, Supabase supports both links and email OTPs. Its built-in mail service is for limited testing, with recipient restrictions and rate limits; production delivery requires appropriate SMTP configuration. This illustrates why “passwordless” does not mean “dependency-free.” It is not a recommendation to add Supabase alongside Neon. [Passwordless email sign-in](https://supabase.com/docs/guides/auth/auth-email-passwordless), [Supabase SMTP](https://supabase.com/docs/guides/auth/auth-smtp).

## Proposed credential and session boundary

FastAPI verifies the supplied password against an **Argon2id hash**. OWASP recommends memory-hard password hashing; plaintext, reversible password encryption, and plain SHA-256 password hashes are inappropriate. FastAPI's current tutorial uses `pwdlib[argon2]`, making it a documented candidate to evaluate and pin during implementation. Its JWT example does not make JWT mandatory for this application. Benchmark hashing on the deployment target. [OWASP password storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), [FastAPI password hashing](https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/).

After successful authentication, issue a cryptographically random opaque session secret. Store a one-way verifier in PostgreSQL with the account association and lifecycle information. The browser holds the secret; it does not hold authoritative roles. Use sufficient entropy, rotate on authentication/privilege transitions, expire on the server, and revoke on logout, suspension, or recovery. Hashing a random session secret uses different requirements from hashing a human password. PostgreSQL persistence also avoids making sessions depend on one API process's memory. [OWASP session management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html).

Deliver that secret in a host-only **HttpOnly, Secure, SameSite=Lax** cookie over production HTTPS, with an appropriate lifetime and path; consider the `__Host-` prefix when its requirements are met. `HttpOnly` prevents JavaScript reading the cookie, while `Secure` restricts transmission to HTTPS. These controls reduce particular risks; XSS can still perform actions through a victim's browser. [MDN secure cookies](https://developer.mozilla.org/en-US/docs/Web/Security/Practical_implementation_guides/Cookies).

Avoid JWTs in `localStorage` as the default: browser JavaScript can read that storage, and revocation is simpler with the proposed server session. JWTs have valid uses elsewhere; this single application does not need them merely because it has a separate React frontend. [OWASP session management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html).

## Resolve the Render origin issue before implementation

`frontend.onrender.com` and `api.onrender.com` are different origins **and different sites**: `onrender.com` appears in the Public Suffix List. This conclusion follows from the browser's registrable-domain definition of a site. A `SameSite=Lax` API cookie therefore cannot support ordinary cross-site frontend fetches in this arrangement. [Public Suffix List](https://publicsuffix.org/list/public_suffix_list.dat), [MDN site definition](https://developer.mozilla.org/en-US/docs/Glossary/Site).

Prefer **one Render web service where FastAPI serves the Vite production build and `/api`**. FastAPI supports static files; SPA routing needs explicit treatment so API errors do not become HTML responses. Alternatively, retain the static site with a verified same-origin `/api` reverse proxy. Render documents external rewrite destinations, but that documentation alone does not establish correct authenticated POST, cookie forwarding, and caching behavior: prove those before relying on it. [FastAPI static files](https://fastapi.tiangolo.com/tutorial/static-files/), [Render rewrites](https://render.com/docs/redirects-rewrites).

Separate cross-site hosting could require `SameSite=None; Secure`, credentialed fetches, exact CORS permissions, and browser third-party-cookie compatibility. CORS does not override cookie policy. This additional testing is avoidable with one origin. FastAPI requires explicit allowed origins, methods, and headers when credentials are enabled. [MDN Set-Cookie](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie), [FastAPI CORS](https://fastapi.tiangolo.com/tutorial/cors/).

For local development, use Vite's `/api` development proxy to FastAPI. Document localhost cookie settings separately; never carry an HTTP development exception into production. The reproducible local profile uses local PostgreSQL, while the hosted backend uses Neon. Keep database credentials in backend configuration, never Vite's browser bundle, and configure verified TLS for Neon connections. [Vite proxy](https://vite.dev/config/server-options#server-proxy), [Neon secure connections](https://neon.com/docs/connect/connect-securely).

## Minimum security work remains necessary

Protect state-changing requests with a validated CSRF token and origin checks; include login/logout in the design. Keep GET requests free of mutations. SameSite is additional protection, not a complete CSRF design. [OWASP CSRF prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html).

Use generic failed-login responses, throttling, long-password/passphrase support, and safe authentication logging without passwords or session secrets. **Recovery remains unresolved**: choose a trustworthy recovery channel, evidence requirements, administrator/owner bootstrap, and session-revocation policy before claiming complete account management. Administrator-assisted recovery is possible for a controlled cohort, but an arbitrary claimant must not receive a reset. Public self-registration increases the importance of a usable recovery policy. [OWASP authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html).

## Admission, roles, and public preview

Account admission is a **product decision**, not a consequence of RBAC. A useful full-system proposal is public self-registration for the ordinary Reporter role, with staff accounts/roles explicitly assigned by authorized administrators; seeded local accounts support the defense. Administrator-created-only accounts remain a smaller release option. Neither policy is accepted by this research note. A public registrant must never self-select Moderator, Researcher, or Administrator. FastAPI must check authorization on every protected request and enforce ownership where relevant. [OWASP authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html).

A public map preview is independently configurable. Recommendation: allow anonymous access to explicitly published simulation views, while requiring authentication for submissions, private records, moderation, replay controls, and account administration as approved in the access-policy discussion. Requiring login before every screen is also possible, but changing that gate does not require changing the recommended login architecture. These visibility choices remain unaccepted product decisions.

If Google login is added later, validate identity server-side, use Google's stable `sub` identifier, preserve explicit account-linking rules, and issue the same application session afterward. Identity-provider authentication must never automatically grant privileged application roles. [Google OpenID Connect](https://developers.google.com/identity/openid-connect/openid-connect).
