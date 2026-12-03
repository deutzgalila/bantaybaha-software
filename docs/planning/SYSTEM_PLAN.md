# BantayBaha: consolidated system plan

**Updated:** 12 November 2026. **Decision coverage:** accepted choices through Q96, including the public GitHub privacy requirement; shared understanding confirmed in Q97. **Status:** whole-system interview completed on 12 November 2026. The later verification series has not begun.

**Execution hold:** This is a plan, not an implemented system or a verified release specification. Neither interview completion nor shared-understanding confirmation authorizes coding, setup/builds, data generation, training, GitHub creation, publication or deployment. The user will direct the separate verification series and provide later implementation authorization.

## 1. Purpose and scope

BantayBaha is a Software Engineering course research project: a browser application for simulated road-depth estimates, forecasts, history and separate reported observations. The current project is entirely software. Tabletop devices, physical sensors, solar/LoRa integration and field validation are future work.

The selected study barangay is Marulas, Valenzuela City, near the Tullahan River. Represent two distinct road sections; exact endpoints, coordinates, barangay membership and supporting flood/drainage evidence remain verification gates. A third section needs evidence and an explicit model/protocol change. Current pumping projects must be accounted for without treating announcements as proof of site-specific protection or failure.

Simulation-based results concern the declared generator and scenarios. No continuous measured road-depth archive has been verified by the source investigation. Historical rainfall does not make generated depths observed road truth. Do not claim validated real-road forecasting, operational uncertainty, safe passage or official adoption. El Niño can affect collection opportunities; it does not prove that floods or available observations are absent. Record hardware/data limitations and future validation in the paper.

The reported original proposal includes physical deployment objectives. The team's software-only decision does not establish instructor/panel acceptance of that amendment. Preserve the distinction between the reported approved objectives and the proposed software objectives.

## 2. User workflows and permissions

Use one responsive English-language application with plain labels, centimetre units and a persistent simulation indicator. The public view starts with a map and road-list fallback; a section opens current depth, history, four forecast horizons, method/source, freshness and permitted published observations. Show unknown coverage and unavailable/stale states. A protected reporting action prompts sign-in and returns to the intended action.

| Profile | Allowed responsibility |
| --- | --- |
| Guest | Anonymous public map/list, charts, forecasts and approved report summaries |
| Reporter | Public views; submit and inspect/correct/withdraw own test observations |
| Researcher | Saved-scenario replay control, numerical research inspection and permitted raw research exports |
| Administrator | Accounts, staff role assignment, report moderation and non-secret audit views |

There are three stored roles; Guest is anonymous access. Roles can be combined explicitly. Administrator does not inherit Researcher permission. Public registration grants Reporter only; backend authorization and ownership checks apply independently of visible menus. Public GitHub access grants no application role.

Preparation, scenario configuration, training and batch evaluation use documented commands. Browser controls select/replay/inspect saved scenarios; no browser training editor or configurable role builder is required.

## 3. Simulation and processing

Archive Open-Meteo historical ERA5 rainfall inputs and source metadata. Record event windows, variables/units, grid/coordinates, retrieval settings/date and timezone. Historical event names remain candidates until acquired and inspected; a generic Habagat label is not a uniquely specified storm.

Shared archived rainfall drives two separate conceptual storage/drainage responses with documented location assumptions. No baseline direct inter-road water transfer is invented. Pump/tide/network extensions require their own evidence or explicitly scoped sensitivity design. Parameters must be identified as sourced, measured or assumed; the simulator is not a calibrated hydraulic model.

Keep simulator reference depths separate from noisy observations. Reference depth is a training/evaluation target, never predictor input. Generate declared observation spikes, missingness and invalid readings. Preserve raw readings, filtered estimates, quality and provenance.

Uniformly distribute each hourly total across its 60 synthetic generator minutes, preserving totals. Predictors receive only completed-hour rainfall under a declared retrospective replay rule. Current-hour allocated forcing and future rainfall totals stay hidden from features. This simulated release rule does not claim live ERA5 availability.

| Configurable development default | Value |
| --- | --- |
| Observation cadence | 1 scenario minute |
| Forecast issue cadence | 5 scenario minutes |
| GRU recent history | 2 hours |
| Forecast horizons | 15, 30, 45, 60 minutes |
| Telemetry stale limit | 3 missed one-minute intervals |
| Forecast stale limit | 2 missed five-minute updates |
| Short-gap causal fill | At most 2 minutes, with missingness/age indicators |
| Genuine-validity gate | Initially at least 90% over each method's required history |
| Report relevance | 15-minute half-life; expires from current evidence at age 30 minutes |

Use trailing median filtering followed by exponential smoothing. Processing is causal; missing/invalid values never become dry readings. Insufficient, stale or unfillable inputs produce unavailable forecasts. Baselines retain their own history requirements. Tightening the declared quality limits through validation is permitted; loosening requires a recorded protocol change. These defaults are not validated operational limits.

Four reproducible presentation presets cover dry/control, gradual rise/recession, rapid/severe rise and flooding with observation faults. They are demonstrations, not four independent storms or the final experimental inventory.

## 4. Forecasting and research evaluation

The target is water depth above the represented road surface in centimetres. Begin the presentation core with persistence and recent linear extrapolation. The completed system requires one joint multi-location Quantile-GRU with rainfall and depth history, four horizons and quantiles 0.10/0.50/0.90. ConvLSTM is an alternative requiring a documented reason, not an additional required model.

Forecasts must be nonnegative; construct neural quantiles in order. Clip negative linear point forecasts to zero before scoring/display under the recorded rule. Invalid/missing outputs remain unavailable. Point baselines do not receive invented intervals; ordered outputs alone do not establish calibration.

Use Design Science Research Methodology, iterative incremental development, controlled functional checks and quantitative simulated-event experiments. No mandatory survey, government respondent recruitment or human-participant study is included. A later human study needs its own applicable institutional process and consent arrangements.

Keep whole underlying storms, overlapping windows and related scenario variants together in training/validation/test partitions. Fit preprocessing on training data. After an event inventory and runtime pilot, declare a finite validation budget: MAE for filter/linear settings and quantile loss for GRU selection. Freeze the final manifest, settings, seeds, timing and scoring rules before protected-test evaluation. Event counts, split allocations, concrete parameters and compute budgets are not invented in advance of that evidence.

Report MAE/RMSE in cm; pinball loss; 10th–90th interval coverage and width plus invalid/crossing counts; raw versus filtered errors; and depth-only/rainfall and single-/multi-location comparisons. Disclose forecast availability on all opportunities and accuracy on a common issued subset. Missing forecasts never count as zero error.

Map bands are `0 <= depth < 15`, `15 <= depth <= 40`, and `depth > 40` cm. Unknown/stale states remain distinct. Research warning thresholds are `depth >= 15` and `depth > 40`; these are not safe-crossing guarantees. Keep target-time CSI separate from advance-event matching. Use contiguous reference events, consolidated warning episodes and deterministic one-to-one matches requiring pre-onset issue and a target inside the event. Report lead time together with misses, false alarms, unavailable opportunities and censored/ongoing episodes. Hand-checkable matching cases and final grids/tie rules remain later protocol verification tasks.

Mixed or negative GRU results are valid findings. Final comparisons concern simulated depth unless independent observations support a separately validated extension. Detailed policy is in [RESEARCH_PROTOCOL.md](specifications/RESEARCH_PROTOCOL.md).

## 5. Reporting, replay and accounts

Course reports are clearly labelled test observations bound to the active run and selected road section. Record observation type/time and vehicle class where applicable; no photograph or additional personal profile fields are required initially. Reports remain separate from numerical forecasts. Passage reports do not directly measure depth or guarantee another vehicle's safety.

New reports are Pending, visible to their author and Administrator. Public display needs Administrator approval/rejection with a reason. Own corrections preserve revisions, hide corrected content and return it to Pending. Withdrawal hides public display. Review does not refresh observation age or rewrite forecasts; expiry from current evidence does not itself delete history.

One shared replay runs per installation, controlled by one Researcher with explicit release/transfer/logged takeover. Start/restart/rewind creates a new run identity; pause/resume retains it. Old readings, forecasts and reports stay in their original run. After controller loss/service restart, restore the last saved position Paused; a Researcher explicitly resumes. Downtime does not advance scenario time. Account/session/audit/control-lease timing uses actual time, separately from simulation observation/forecast/report time.

Login uses username/password, revocable PostgreSQL-backed server sessions and a protected cookie under one frontend/API origin. Initial registration adds only optional public display name. Keep login usernames private; display name or generated alias does not imply identity verification. Provide a privacy notice before collection and an account-deletion flow; notice acknowledgment is not blanket research consent.

Reporter-only accounts use a saved single-use recovery code. Loss of password and code means a new account without access to the old private reports. Staff use a protected verified owner process; promotion invalidates ordinary recovery codes. Protected initial setup creates an owner with Administrator + Researcher, private per-installation credentials and an active-Administrator safeguard.

| Actual-time policy | Accepted setting |
| --- | --- |
| Session idle / absolute lifetime | 30 minutes / 12 hours |
| Session revocation | Logout, recovery/reset and suspension; fresh password for sensitive account/role changes |
| Reports and revisions | 90 calendar days |
| Application audit/security logs | 30 calendar days; Administrator-only non-secret access |
| Inactive Reporter-only accounts | Automatic cleanup after 180 days |
| Inactive staff | Manual review, preserving an active Administrator |

Retention values are configurable project assumptions, not statutory periods. Pure synthetic archives stay separate; provider logs/backups and purpose-specific handling need later verification. See [ACCESS_CONTROL.md](specifications/ACCESS_CONTROL.md).

## 6. Architecture and delivery

Use one repository/backend with clear modules and a shared Python processing core for app replay/inference and offline research commands. Document contracts before implementation: run/road identity, units, timestamps, quality, method/model/source identity, authorization and errors. Preserve planned `POST /api/telemetry/ingest`. No additional distributed workers or queues are required for current scope.

| Layer | Accepted direction |
| --- | --- |
| Frontend | React, Vite, TypeScript, Tailwind CSS, Leaflet/React-Leaflet; chart library remains a technical choice |
| Backend/research | Python, FastAPI, PyTorch, NumPy and Pandas |
| Persistence | PostgreSQL |
| Local package | Docker Compose app + PostgreSQL with persistent volume; documented native/manual alternative |
| Initial free online target | One Render web service serves built React and API; Neon PostgreSQL |

Local reproducibility is required regardless of hosting. Initial downloads/setup differ from normal local operation. Standard online map tiles are not an offline basemap; retain attribution and road-list fallback. Verify actual machine prerequisites and hosted quotas/resources later. No paid service or automatic upgrade is authorized initially.

The completed system requires actual trained-GRU inference locally. Measure online resource fit; if free hosting cannot run it, permit clearly labelled saved-forecast replay matched to the original scenario/model/run/issue/target. Never label those artifacts as newly computed online forecasts.

Public GitHub collaboration uses forks and pull requests without collaborator invitations; the user reviews/merges upstream. Plan `.gitignore`, placeholder-only `.env.example`, separate `.dockerignore`, local checks before pushing and available GitHub protections. No credentials, private records, dumps or runtime logs enter source, frontend bundles, screenshots or published artifacts. Ignore rules do not erase tracked files/history. See [GITHUB_SAFETY.md](specifications/GITHUB_SAFETY.md); no protection is configured yet.

Keep source/docs/dependency records/small synthetic fixtures/manifests public. Store large research data/models separately with checksums, provenance, version/license and retrieval/reproduction instructions. Do not redistribute restricted inputs. Application research exports remain Researcher-only; separate synthetic artifact publication is a later release action. Each installation creates its own accounts.

Private backups are planned after each working day and before presentation/migrations, retained for seven calendar days and encrypted when containing account/report information. A later isolated restore check must preserve intended run/report/role state, revoke sessions and reapply deletions/retention before access. A persistent volume is not a backup. See [APPLICATION_AND_DELIVERY.md](specifications/APPLICATION_AND_DELIVERY.md).

## 7. Milestones and acceptance

The team reported roughly 20 days on 11 November 2026 for Chapters 1–3 and “50% of the system.” Exact date/rubric and final-system deadline remain unknown. The accepted target is a working connected core; it is not a certified percentage.

| Milestone | Required destination |
| --- | --- |
| Presentation core | Chapters 1–3; saved scenarios; separate reference/observations; ingestion/filter/storage; map/list/history; all four baseline horizons; protected reporting/review/age/disagreement; replay, unavailable states and restart persistence |
| Completed research system | Trained local GRU, frozen protocol and reproducible baseline/ablation/uncertainty/warning comparisons, documentation and recovery evidence |
| Optional online release | Verified hosted behavior/resource fit; actual inference or the labelled saved-forecast fallback |

Prioritize and rehearse the local presentation with a recovery copy before optional hosting. If the instructor requires GRU evidence at the first presentation, revisit priorities explicitly. No dated team workload is committed without availability and rubric evidence.

Judge delivery through a requirement-to-evidence matrix of demonstrated workflows, permitted/denied actions, failure handling, persistence/recovery and reproducible research artifacts. Screenshots alone are insufficient. Local and hosted acceptance are separate. These checks are planned; no application tests, trained model or experimental results exist here.

## 8. Separate verification series and unresolved gates

The accepted sequence for later user-directed reviews is:

1. Requirements/scope, original approval, software-only amendment and instructor rubric.
2. Exact road/source evidence, data access and scientific protocol.
3. Architecture/contracts, permissions/privacy and GitHub safety.
4. Actual machine/free-host feasibility and team workload.
5. Manuscript/objective/acceptance consistency.

Each review records findings and corrections. Resolve material findings or explicitly accept their practical limits before dependent readiness claims. The Q97 confirmation does not start these reviews or implementation automatically.

| Open gate | Evidence needed before dependent claims |
| --- | --- |
| Institutional alignment | Actual approval/rubric, software-only amendment acceptance, exact presentation date and GRU expectation |
| Team schedule | Individual availability and final deadline before a committed daily workload |
| Road representation | Two distinct section extents, coordinates/boundaries and current flood/drainage/pump evidence |
| Source readiness | Acquired inputs, terms, event inventory, archived metadata and grouped splits |
| Experiment specification | Pilot-informed finite budget/settings; causal timing, matching cases and final protocol freeze |
| Runtime/delivery | Machine prerequisites, reproducible startup, measured inference/hosting fit and restore/permission evidence |
| Field validity | Independent suitable road observations before any real-road skill or operational-use claim |

Exact versions, schemas, full API contracts and fine-grained algorithm settings are later reviewed technical work, not completed choices or results. The [decision records](decisions/PROJECT_BRIEF.md) preserve source-backed rationale and interview provenance. The [manuscript](../BANTAYBAHA_PROPOSAL_CHAPTERS_1_TO_3_DRAFT.md) remains an adviser-review draft until its own checks are resolved.

Excluded current features remain routing/rerouting, native apps, SMS, browser push, emergency dispatch and an installable PWA. Actual-road reporting, hardware and operational deployment require separate future scope/validation decisions.
