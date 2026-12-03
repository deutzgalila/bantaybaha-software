# BantayBaha: access-control planning interview

**Status:** Q58 accepted on 11 November 2026: three account roles—Reporter, Researcher, Administrator—with Administrator handling report moderation, plus anonymous guest browsing. Q59 public Reporter registration and Q60 username/password with server-managed sessions and a shared website/API origin are now accepted. Q61 restricts raw research downloads to Researcher permission; Q62 requires Administrator review before report publication; Q63 accepts explicit role combinations without automatic Researcher inheritance. Q64 accepts minimal registration fields; Q65 accepts own-report corrections/withdrawal with revisions; Q66 accepts one active Researcher replay controller. Q67 accepts saved-code recovery for Reporter-only accounts and protected owner recovery for staff; Q68 accepts protected initial owner setup; Q69 accepts paused replay restoration. Q70 accepts public display names/generated aliases; Q71 accepts configurable retention/deletion and notice; Q72 accepts session/reauthentication/audit defaults. Q73 resolves inactive cleanup: automatic 180-day deletion applies to Reporter-only accounts; staff use manual review while preserving an active Administrator. Implementation checks and purpose-specific privacy handling remain to be specified. Earlier four-role proposals are superseded. This file distinguishes accepted responsibilities from unresolved account, login, and data-access policies; no authorization has been implemented. The development brief owns accepted project decisions.

**Execution hold (12 November 2026):** The user requires a separate verification series after grilling. Planning completion is not implementation authorization. Keep work to planning documents/source checks until later user instructions.

## Accepted context

- The project is a software-only simulation research platform; hardware and field validation are future work.
- The current presentation target is the connected core accepted in Q50.
- Local operation is required; Render + Neon is the initial free online target.
- Q56 accepts one active researcher-controlled replay per installation. All viewers see the same scenario and simulation time.
- Q52 places saved-scenario selection/replay/inspection in the interface. Preparation, configuration, training, and batch evaluation use documented commands.
- Q57 selects a public GitHub repository. Contributors can fork and submit pull requests without invitations. The user reviews and merges upstream. Repository access does not confer application access.
- Q58 accepts Reporter, Researcher, and Administrator, with report moderation assigned to Administrator. Guests may browse the public simulation map without an account.
- Q59 accepts public self-registration as Reporter, with staff roles assigned by Administrator and seeded local presentation accounts.
- Q60 accepts app username/password login, revocable server-side sessions, a protected browser cookie, and one website/API origin. Q67 subsequently defines recovery.
- Q61 requires Researcher permission for raw simulation datasets and experiment exports. Guests/Reporters retain public map, charts, forecasts, and permitted report summaries. Separate research-artifact publication remains possible.
- Q62 puts submissions in Pending, visible to their author and Administrator. Administrator approves/rejects public display with a reason, preserving original observation time, age, and submitted content.
- Q63 allows explicit combinations of the three roles. Administrator does not automatically receive Researcher controls; public registration grants Reporter only.
- Q64 requires username/password with an optional public display name; no additional profile fields initially.
- Q65 permits own-report corrections and withdrawal. Preserve revisions; corrected content returns to Pending and is hidden until reapproved; withdrawal hides public display while internal history follows the retention policy still to be defined.
- Q66 allows one active Researcher replay controller with release, transfer, or explicit recorded takeover.
- Q67 accepts saved single-use recovery codes for Reporter-only accounts. Losing password and code means creating a new account without old private records. Staff recovery uses a verified owner process; promotion invalidates ordinary recovery codes.
- Q68 accepts protected setup of the initial owner account with Administrator + Researcher, subsequent Administrator staff assignments, and preserving at least one active Administrator. Credentials are private per installation.
- Q69 restores the last saved replay position in Paused state after a controller disconnect/service restart; a Researcher explicitly resumes. Downtime does not advance scenario time.
- Q70 shows the optional public display name, otherwise a generated alias. Login usernames stay private; public names do not imply verified identity.
- Q71 accepts proposed configurable retention: reports/revisions 90 calendar days; app audit/security logs 30 days; accounts after 180 inactive days. Provide a privacy notice before collection and self-service account deletion; separately document provider logs/backups. Purely synthetic archives remain separate.
- Q72 accepts 30-minute idle/12-hour absolute sessions, revocation on logout/recovery/suspension, fresh password checks for sensitive account/role changes, and Administrator-only non-secret audit views.
- Q73 accepts automatic inactive cleanup for Reporter-only accounts and manual review for staff, preserving an active Administrator.
- These are accepted design decisions; no accounts or authentication have been implemented.

## Terms and source-backed design principles

Authentication establishes an account's identity. Authorization determines whether it may perform a particular action on a particular resource. Application permissions must be enforced on the server, including record ownership checks; hiding controls in the interface is insufficient. Unspecified access should be denied. [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html).

RBAC groups permissions into roles. A hierarchy is optional: distinct job responsibilities can use separate permission sets. [NIST RBAC FAQ](https://csrc.nist.gov/projects/role-based-access-control/faqs).

Public forks are separate repositories. Forking does not grant write access to the upstream repository. Application accounts remain a separate system. [GitHub forks](https://docs.github.com/en/pull-requests/reference/forks), [personal repository permissions](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/permission-levels-for-a-personal-account-repository).

## Accepted access profiles — Q58

| Profile | Accepted responsibility | Detailed boundary still to decide |
| --- | --- | --- |
| Guest / Visitor | Browse public map, charts, forecasts, and permitted published report summaries without an account | Q70 defines public author display; raw research downloads require Researcher permission (Q61) |
| Reporter | Submit observations; inspect, correct, and withdraw their own reports; browse public views | Q62/Q65 require review/review-again for publication and preserved revisions; Q70/Q71 define identity/retention; staff-cleanup exception is pending Q73 |
| Researcher | Operate saved scenarios; inspect and download raw simulation records and experiment outputs (Q61) | Q66 requires one active replay controller with explicit recorded handoff/takeover. Q69 restores saved position Paused after disconnect/restart; exact control detection/lease timing and exports remain technical work. Training/configuration still use documented commands |
| Administrator | Manage accounts/staff assignments; approve/reject report publication with reasons (Q62) | Q68 permits existing Administrators to assign/revoke staff roles while preserving one active Administrator; Q67 defines protected staff recovery. Q72 restricts non-secret audit access to Administrator; Q71 sets 30-day app-log retention. Staff cleanup is pending Q73. Research controls/downloads require an explicit Researcher role. |

The three stored account roles are **Reporter, Researcher, and Administrator**. Guest is anonymous browsing, not a fourth account role. The earlier separate Moderator proposal is superseded: Administrator handles report moderation for the course project. Motorist, commuter, delivery rider, and student need no separate roles when their permitted actions are identical.

Q63 settles role combinations: an account may have multiple explicitly assigned roles. Administrator does not automatically inherit Researcher controls; it needs the Researcher role for those actions. Each team member may have an individual account; the number of team members does not determine the role count. Do not add a configurable role-builder to the course scope.

## Current RBAC design tree

| Decision branch | Question | Current state |
| --- | --- | --- |
| Responsibility bundles | Q58: Reporter, Researcher, Administrator plus guest browsing? | Accepted; Administrator also moderates reports. Exact permission matrix remains open. |
| Account admission and public preview | Q59: public Reporter registration; Administrator assigns staff roles | Accepted, with seeded local presentation accounts. Earlier administrator-created-only proposal is superseded. |
| Login architecture | Q60: username/password, revocable server sessions, protected cookie, shared website/API origin | Accepted; recovery, lifecycle, fields, and exact session policy remain open. |
| Public/restricted research data | Q61: Researcher permission required for raw research downloads | Accepted; public summary views remain accessible. Exact export content/format is a later technical specification. |

The first round does not decide account invitation mechanics, recovery, moderation states, report edit windows, per-run permissions, role inheritance details, or destructive rights. Answers reshape the next frontier.

## Downstream decisions to grill after the first round

- What each role may read, create, update, withdraw, moderate, export, or delete; distinguish ownership from access to another account's resources.
- Who may assign/revoke each role; initial administrator bootstrap, ownership transfer, and recovery.
- Whether shared-replay control needs one active operator, and how conflicting controls are resolved.
- Report publication/review, visibility reasons, corrections, disputes, and historical attribution.
- Scope of researcher access to saved runs, raw observations, underlying reference depths, configurations, models, and evaluation artifacts.
- Whether any role can change validated experimental records, and what an amendment must preserve.
- Account suspension, session revocation, password reset/recovery, and ordinary profile changes.
- Audit visibility and retention, including role changes and actions affecting the shared replay.
- Local and hosted accounts/configuration, test credentials, and version-control boundaries.
- Meaningful authorization checks for allowed and forbidden operations during implementation.

No role is granted, no authentication service is introduced, and no external account is created by this planning note. Complete the interview and confirm the consolidated understanding before implementing its unsettled design.


## Clarification of Q58–Q60 — accepted design, pending detailed policies

### Role distinction for presentation

Present three account roles: Reporter contributes observations; Researcher operates scenarios and inspects experiments; Administrator manages accounts, role assignments, and report moderation. Guests browse the public simulation map without an account. Q58 accepts this course-scale structure. Exact grants, record ownership, shared-replay authority, and administrator delegation remain follow-up decisions. Administrative account management does not imply permission to rewrite submitted evidence or experimental results.

### What account admission means

The earlier administrator-created-only option means every account is manually provisioned. A visitor could browse, but someone wanting to report would need an administrator to create their account. That option was never accepted.

Q59 accepts public Reporter registration for the complete system, with privileged staff roles assigned by authorized administrators. A registrant does not choose a staff role. Seeded local demonstration accounts support the presentation independently of registration. This account workflow does not introduce a human-participant study or make real-user activity research evidence.

Accepted Q59 journey: open website → browse labelled simulation → choose a report action → sign in/register if necessary → return to the intended reporting action. Staff routes additionally require the appropriate permission. Q64 accepts username/password plus optional display name. Q62/Q65 settle review and corrections; exact public identity, retention, and lifecycle details remain open.

### Login architecture

Q60 accepts the [researched architecture](../../research/BANTAYBAHA_LOGIN_ARCHITECTURE.md): first-party username/password login with a revocable server-side session and protected browser cookie. Accounts and sessions belong to the backend; authorization is checked for each protected action. Password hashing, CSRF protection, throttling, and recovery require deliberate implementation.

Q60 accepts a same-origin deployment: FastAPI serves the built React frontend and API under one website address, with Neon as the hosted database. This refines the accepted Render + Neon provider target and supersedes separate public frontend/API origins as the default. Local development can use Vite's API proxy; local reproduction uses local PostgreSQL. The hosted application still needs actual resource and behavior checks.

### Privacy notice and research consent

The [privacy and research-consent note](../../research/BANTAYBAHA_PRIVACY_AND_RESEARCH_CONSENT.md) separates notice about actual account/report processing from consent where it is the lawful basis, and from consent for participation in a human study. A privacy-notice acknowledgment is not blanket research consent. Current evaluation remains simulated forecasts plus researcher-controlled functional verification. No human study or institutional ethics exemption is asserted. Later participant recruitment requires the applicable institutional process before collection.

The proposed interface provides a persistent privacy-notice link on preview pages and relevant notice before registration/report collection. Avoid a full research-consent form as an automatic gate to viewing the map. Actual data fields, purposes, recipients, retention, and consent mechanisms need specification before public data collection.


## Q58 decision record

The user accepted the revised three-role recommendation after requesting justification for the baby thesis. A separate Moderator is excluded from the current role set. At Q58 acceptance, admission and login were still open. Q59 and Q60 are now accepted below; Q61 data access was subsequently accepted; privacy/recovery details remain open. No accounts are provisioned and no human-participant evaluation is introduced by the role decision.


## Q59–Q60 accepted

The user accepted both interactive recommendations. Public visitors may register as Reporters; staff roles are assigned by Administrator. Seeded local demo accounts support the presentation. Login uses app usernames/passwords, revocable server-side sessions, a protected browser cookie, and one website/API origin. No email/Google login dependency is required by this selection. Q64 subsequently settles the minimal account fields. Recovery and initial staff setup are now accepted in Q67/Q68. Session lifetime and privacy processing details remain open.

### Q61–Q63 accepted — scope of this round

| Question | Accepted decision |
| --- | --- |
| Q61 — Research-data access | Researcher permission required for raw simulation datasets and experiment exports; guests/Reporters get the public map, charts, and permitted public report summaries. Research-artifact publication remains a separate decision. |
| Q62 — Report publication | Submissions start pending; Administrator approval is required for public visibility. Preserve original observation time, report age, and submitted content. Moderation does not reset freshness or change forecasts. |
| Q63 — Role combinations | Accounts may hold explicitly assigned combinations of the three roles. Administrator does not automatically inherit Researcher controls; public registration grants Reporter only. Detailed delegation and initial owner setup follow later. |


## Q61–Q63 decision record

The user accepted all three interactive recommendations. Raw readings, simulated reference depths, and experiment exports require Researcher permission in the app. Reports are Pending before publication; Administrator review decides approval/rejection with a reason. Original observation time, ageing, and submitted content are preserved. Moderation never changes numerical forecasts. Accounts may combine explicitly assigned roles; no automatic Researcher inheritance for Administrator.

Pending reports are visible to their author and Administrator. Access for a Researcher who does not also hold Administrator permission is not granted by Q61's numerical research-data rule. Real account identities, credentials, and sessions are not research exports.

### Q64–Q66 accepted

| Question | Accepted decision |
| --- | --- |
| Q64 — Registration fields | Require username/password, with an optional public display name; no additional profile fields initially. Exact visibility, recovery, and privacy-processing/retention rules remain follow-up work. |
| Q65 — Reporter corrections and withdrawal | Reporters can correct/withdraw their own reports. Preserve corrections as revisions, return corrected content to Pending before publication, and hide withdrawn reports from public display while retaining verification history. Never silently overwrite original content or reset freshness through moderation. |
| Q66 — Shared-replay control | One Researcher account actively controls the replay at a time. Other viewers and Researchers observe it; release, transfer, or explicit logged takeover changes the controller. Disconnect/recovery timing is specified later. |


## Q64–Q66 decision record

The user accepted all three recommendations. Registration collects a username/password and optional public display name. No email/phone/provider dependency or additional identity fields are required initially. Public author presentation is still a separate decision.

Reporters may correct or withdraw only their own reports. Corrections preserve the original in revision history, return corrected content to Pending, and hide public display until approval. Withdrawal removes public display while internal history is retained under the retention policy still to be agreed. Neither action silently overwrites original evidence. Moderation never resets observation age or changes numerical forecasts.

One Researcher account controls shared replay play/pause, speed, and scenario selection. Other users observe the shared state. Control changes through release, transfer, or an explicit recorded takeover. One-controller policy does not block other permitted activities, such as report submission or research downloads. Disconnect, service-restart, and resumption semantics are next decisions.

### Q67–Q69 accepted

| Question | Accepted decision |
| --- | --- |
| Q67 — Account recovery | Saved one-use recovery code for Reporter-only accounts; no password/code/proof means creating a new account without old private records. Elevated accounts use verified owner-assisted recovery outside public HTTP routes; promotion invalidates ordinary recovery codes. Accepted; see the recovery research and its contact-free limitations. |
| Q68 — Initial privileged accounts | Create the initial owner account via a protected setup command with Administrator + Researcher. Existing Administrators assign/revoke staff roles; preserve at least one active Administrator. No shared or published privileged credentials. |
| Q69 — Replay reconnect/restart | Resume from the last saved simulation position in Paused state after a controller disconnect/service restart; a Researcher explicitly resumes or takes control. Downtime does not advance the simulation clock. |


The [account-recovery research](../../research/BANTAYBAHA_ACCOUNT_RECOVERY.md) supports the proposed saved-code mechanism and records its contact-free limitations. This is not a claim of complete NIST compliance or MFA. Q67 accepts the user-facing recovery policy; Q68 separately accepts initial privileged-account setup. Their requirements still need implementation and verification.


## Q67–Q69 decision record

The user accepted all three recommendations. Reporter-only recovery uses a saved single-use code; successful recovery replaces that code, invalidates existing sessions, and requires normal login with the replacement password. No proof means a new Reporter account with no transfer of old private reports. Researcher/Administrator recovery uses the protected owner procedure; role promotion invalidates ordinary Reporter recovery codes. The contact-free notification limitation remains disclosed in the recovery research; this is not MFA or a full NIST-compliance claim.

Create the initial owner account through protected setup with Administrator + Researcher. Existing Administrators can assign/revoke staff roles while preserving at least one active Administrator. Credentials are private and installation-specific; no privileged password is committed or shared publicly. Team members use individual accounts.

After controller loss or service restart, restore the last committed scenario position Paused and release stale control. A Researcher explicitly takes control/resumes. Simulation time does not advance during downtime; observations, forecasts, and report ageing remain on the scenario clock. Controller detection and audit/recording timestamps use wall-clock metadata, not simulated time. Timeout thresholds and transaction/retry behavior will be documented technical configuration.

### Q70–Q72 accepted

| Question | Accepted decision |
| --- | --- |
| Q70 — Public report identity | Show optional public display name; use a generated alias if blank. Keep login username private. Displayed names are not identity verification. |
| Q71 — Data lifecycle and notice | Provide privacy information before signup/report submission and through the public preview. Proposed configurable retention: reports/revisions 90 calendar days, app audit/security logs 30 days, account deletion after 180 inactive days. Self-service account deletion removes account-linked personal data and sessions, subject to a documented purpose-specific retention rule. Purely synthetic research artifacts remain separate. These numbers are project proposals, not statutory requirements. |
| Q72 — Sessions and security actions | Proposed configurable sessions: 30-minute idle and 12-hour absolute expiry, immediate revocation on logout/recovery/suspension, fresh password check for sensitive account/role changes, and Administrator-only non-secret security/audit views. Record role/moderation/replay-control changes. |


## Q70–Q72 decision record

The user accepted all three recommendations. Public reports show the optional display name, otherwise a generated alias; login usernames remain private. Administrator can associate reports with accounts for moderation. A public display name is not verified identity.

Provide actual-processing privacy information before signup/report submission, with a link from public preview. Q71 accepts configurable application-managed limits: reports and revisions 90 calendar days from submission, app audit/security logs 30 calendar days, and accounts after 180 inactive days. These are project defaults, not legally mandated durations. All retention clocks use real time, independent of replay time. Define deletion of account-linked data/sessions, provider logs, backups, and restored-backup deletion handling before collection. Preserve only separately identified purely synthetic research archives; real user activity is not automatically research data. A notice acknowledgment is not blanket research consent, and purpose-specific lawful bases remain to be documented.

Q72 accepts 30-minute idle and 12-hour absolute expiry on actual time, immediate session revocation on logout/recovery/suspension, and fresh password authentication for sensitive account/role actions. Background polling must not defeat idle expiry. Losing a controlling Researcher's valid authorization ends their replay control and uses the Q69 pause/recovery policy. Administrator-only audit views cover role, moderation, and replay-control events; passwords and recovery/session secrets are never recorded.

**Resolved in Q73:** Apply the 180-day inactive-account automatic deletion rule only to Reporter-only accounts. Accounts with Researcher or Administrator roles receive manual Administrator review, preserving at least one active Administrator. Report/revision and application-log retention still apply to staff activity; this is not permission for indefinite retention of unrelated staff data.


## Q73 and Q75 access-policy updates

The user accepted Reporter-only automatic inactive cleanup and manual staff review (Q73). They also accepted scenario-bound test observations only for the current course release (Q75). Report submission and moderation must preserve the run/road association and scenario observation time. Public pages and report forms label these as test/simulation observations. Actual-road reporting is outside the current mode; it would require a separate explicit scope decision. Real accounts and logs still follow the agreed privacy/lifecycle rules.

The main role/admission/recovery/session decisions are now recorded. Detailed API permissions, deletion behavior, control leases, and security handling will be specified and verified against them during implementation; no new role or public-data access is implied by routine technical choices.
