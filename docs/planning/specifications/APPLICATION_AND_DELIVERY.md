# BantayBaha: application and delivery planning

**Updated:** 12 November 2026. **Status:** Q85–Q96 accepted as planning requirements. Q97 confirmed whole-system shared understanding; the interview is complete and the later verification series remains pending. The consolidated system plan is the current entry point; the development brief preserves decision context.

**Execution hold:** The user requires a separate verification series after grilling. Finishing this interview or confirming the shared understanding does not authorize application code, setup, builds, training, repository creation, or deployment. This document is a plan for review.

## Accepted user experience — Q85–Q87

The public homepage starts with the simulation map and an accessible road list. Selecting either of the two represented Marulas sections opens its current estimate, depth history, 15/30/45/60-minute forecasts, method/source and freshness information, and permitted published test observations. Show unavailable and stale states explicitly. Exact road extents remain an evidence gate.

Guests may browse; a protected report action asks them to sign in. My Reports supports the Reporter's own test observations. The Researcher workspace provides saved-run controls, numerical inspection and permitted research exports. The Administrator workspace provides report moderation, account/role management and non-secret audit records. A person may have multiple explicitly assigned roles. Administrator does not implicitly gain Researcher access. The server enforces permissions independently of navigation visibility.

Initial interface copy is English, with plain labels and centimetre units. Keep simulation status visible, distinguish scenario observation/forecast times from actual account/audit times, and identify reported observations as test observations. Training, preparation and batch evaluation remain documented command workflows rather than additional browser controls.

## Accepted structure — Q88

Use one public repository and one application backend with clear internal modules. Reuse a shared Python processing core across online replay/inference and offline research commands. This reduces the chance that the evaluated processing pipeline differs from the displayed pipeline; later verification must demonstrate that agreement.

| Boundary | Planned responsibility |
| --- | --- |
| Web interface | Public map/list/details, My Reports, Researcher and Administrator workspaces |
| API and application services | Sessions/permissions, report lifecycle, run controller, data queries and telemetry ingestion |
| Shared processing core | Conceptual simulation, observation faults, causal filtering, forecast adapters and common timing/quality rules |
| Research commands | Data preparation, grouped splits, training, validation, evaluation and reproducibility manifests using the same declared processing rules |
| Persistence | PostgreSQL-backed application state, run history, role/session/report records and controlled retention |

Preserve the planned `POST /api/telemetry/ingest` boundary. Specify contracts before implementation: units, run/road identity, observation/issue/target timestamps, quality, method/model identity, provenance, authorization and failure responses. Simulator reference depth remains separate from predictor-visible observations. Research exports must not expose account/session secrets or private report content. No extra distributed workers, queues or independently deployed services are proposed for this course scope.

## Accepted local package — Q89

Prefer Docker Compose with an application service and local PostgreSQL service using a persistent volume. The application serves the built React interface and FastAPI routes from the same origin. Keep a documented native/manual fallback and separate research commands. Verify actual machine prerequisites later; a volume preserves data across container replacement but is not a backup.

Initial installers, dependencies, images and approved artifacts require preparation/downloads. Subsequent local operation is distinct from full offline map operation. Standard OpenStreetMap tiles cannot be bulk-prefetched for an offline map; keep attribution and the road-list fallback. The [official-source packaging note](../../research/BANTAYBAHA_LOCAL_PACKAGING.md) records feasibility, prerequisites and limitations. No configuration, dependency pin or installer has been generated.

## Accepted online model policy — Q90

Actual inference using the trained GRU is required locally for the completed research system, while the earlier presentation milestone targets the agreed connected core with persistence/linear baselines. Measure hosted startup, memory and inference on the eventual free service before claiming online GRU support.

If free hosting cannot support inference, allow a clearly labelled online replay of saved model forecasts. Preserve their original model, run, issue and target identity and restrict them to their matching saved scenario/timeline. Do not present those artifacts as forecasts newly computed by the host. Local trained-model inference remains required for the completed system; no paid upgrade is automatic. The user accepted this conditional fallback in Q90; hosted fit has not been measured.

## Accepted artifact handoff — Q91

Keep source, documentation, dependency records, non-secret example configuration, small synthetic fixtures and research manifests in the public repository. Store bulky rainfall archives, generated datasets and model artifacts separately with stable artifact identifiers, checksums, source/version/license records, retrieval instructions and the code/configuration/seed that produced each derived artifact. Publish or redistribute source material only where its terms permit; document a source retrieval route otherwise. An artifact must be retrieved and checked before it is trusted or loaded. No particular artifact host or automatic publication is authorized by this proposal.

Never put credentials, secret configuration, actual account/report data, private database backups or password hashes in the public repository/artifact bundle. Researcher-only in-app exports remain restricted; separately publishing an approved synthetic research bundle is an explicit release action. A fresh installation creates its own accounts, sessions and demonstration reports rather than importing another installation's identities.

## Accepted backups — Q92

During development, prepare a private backup at the end of each working day and before a presentation or state-changing migration. Use a rolling seven-calendar-day backup window. Include the necessary database state and artifact/configuration manifest; keep secrets separately protected and encrypt any backup containing real account/report information. Backups must stay outside the public repository and public artifact bundle. This is an accepted project recovery policy, not a verified provider capability or statutory retention rule.

Before accepting the delivery later, demonstrate restoration into an isolated local installation, check run/report/role continuity, and invalidate restored sessions. Before making restored data accessible, reapply recorded deletions and current retention limits so restoration does not republish withdrawn or erased information. Record provider-managed backup behavior separately; local backup policy does not establish control over provider copies. No backup, restore, cleanup or database operation is being performed now.

## Accepted milestone priority — Q93

Prioritize the agreed connected local presentation core and Chapters 1–3: saved scenarios, telemetry/filter/storage, map/list/history, all four baseline horizons, protected reporting/review, replay recovery and demonstrated persistence. Include permissions, simulation labels and failure states in these flows. Rehearse the running local presentation and preserve a recovery copy before spending remaining time on optional hosting.

The completed-system milestone adds trained local GRU inference, the frozen experimental protocol, baseline/ablation/uncertainty/warning comparisons, and reproducibility evidence. The online release follows resource/behavior checks and may use the Q90 fallback. This is an order of priorities, not a certified percentage, calendar commitment or reduction of final scope. If the instructor requires GRU evidence at the earlier presentation, revisit the milestone plan explicitly rather than silently defer a required deliverable.

## Public repository privacy — user requirement, 12 November 2026

The user explicitly requires safeguards such as `.gitignore` before eventual public GitHub use. The [GitHub safety plan](GITHUB_SAFETY.md) records the intended exclusions, safe configuration examples, private-state separation and checks before publication. These controls are accepted planning requirements, not configured protections. No actual `.gitignore`, repository, hook, scanner or CI workflow is being created during this interview.

## Accepted delivery acceptance — Q94

Use evidence from connected workflows to judge delivery. Later implementation checks must cover startup from documented prerequisites, local persistence/recovery, the public map/list and freshness/unavailable states, each role's permitted and denied actions, report review/revision/withdrawal/ageing, single-controller replay and new-run isolation. The completed-system checks additionally require actual local GRU inference and traceable baseline/research evaluation artifacts. Check any online deployment and saved-forecast fallback separately. Keep a short requirement-to-evidence matrix and record failures/open limits; screenshots alone do not demonstrate a working workflow. These checks are accepted for later execution, not running now or asserted complete.

## Accepted review sequence — Q95

After grilling and final shared-understanding confirmation, conduct the user's separate verification series: (1) requirements/scope and instructor amendment/rubric, (2) road/source evidence and research protocol, (3) architecture/contracts/security/GitHub privacy, (4) actual machine/free-host feasibility and team workload, and (5) manuscript/objective/acceptance consistency. Each review produces findings and required corrections. Finalize a reviewed plan only after material findings are resolved or explicitly accepted with their practical limits. Implementation still requires later user authorization; accepting this sequence neither starts the reviews nor lifts the hold.

## Accepted unresolved-evidence policy — Q96

Keep an explicit verification-gate register for the instructor's exact due date and rubric, whether GRU is required at the first presentation, acceptance of the software-only amendment, teammates' availability, exact road sections and source access. Record what evidence is needed and which planning claim depends on it. Do not invent answers, certify a completion percentage or produce a committed day-by-day workload from unknown capacity. The accepted architecture and priorities can be consolidated while those gates remain visible. Delivery readiness and schedule commitments require their resolution at the relevant review.

## Remaining planning branches

Q94–Q96 accept delivery acceptance, the separate verification sequence and explicit unresolved-evidence gates. The consolidated whole-system plan received Q97 shared-understanding confirmation. Any later revision must identify the affected decisions. The exact instructor rubric/date, team capacity, exact road sections, source acquisition and runtime feasibility remain unverified inputs. No dated workload commitment can be inferred from the selected priorities. Implementation and the later verification series do not start automatically.
