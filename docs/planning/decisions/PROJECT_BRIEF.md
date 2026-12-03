# BantayBaha: Development Context and Agreed Research Brief

**Current entry point:** Read the [consolidated system plan](../SYSTEM_PLAN.md) for accepted choices through Q96, confirmed in Q97. This brief preserves original context and the chronological interview; older pending statements are superseded by later accepted decisions. Q97 confirmed the shared understanding; the separate verification series and implementation remain on hold.

**Status:** Original Q1–Q41 brief confirmed; subsequent accepted decisions are recorded below. The expanded whole-system interview is complete following Q97 confirmation; verification and implementation remain deferred.  
**Reviewed:** 12 November 2026; decisions through Q96 and the public-repository privacy requirement supersede conflicting earlier wording. Q97 confirmed the shared understanding; implementation is explicitly held for the later verification series.  
**Workspace:** `/home/kyle/BantayBaha`.  
**Purpose:** Establish a reviewable whole-system plan and consistent research proposal. The user will conduct a separate verification series after the interview.

**Execution hold — explicit user instruction, 12 November 2026:** Continue planning documents and source checks only. Completing the grilling or confirming shared understanding does not authorize implementation. Await the user's later instructions after the planned verification series before application coding, dependency setup/builds, dataset generation/training, GitHub repository creation, or deployment. Planned implementation-stage verification is not being executed now.

## 1. Project direction and current state

BantayBaha is a Software Engineering course research project, described by the team as a baby thesis, for presenting simulated current and forecast flood conditions at selected road sections in Valenzuela City. The agreed completed release is a simulation-based research platform. Development will build a lasting application codebase through demonstrable milestones. Operational actual-road forecasting is a future extension requiring appropriate independent observations and validation.

The upcoming academic milestone is **Chapters 1–3 plus a requested “50% of the system” presentation**, approximately **20 days away as reported on 11 November 2026**. This latest clarification supersedes the earlier interpretation that “50%” referred only to research progress. No rubric or exact defense date has been supplied. The user accepted the connected working core in Q50 as the presentation development target. Instructor acceptance of this interpretation of “50%” remains unrecorded. Do not claim a verified percentage or assume which modules the instructor requires. The final-system deadline remains unprovided. The former “50% in one sitting” instruction is retired.

At initial inspection, the only project file in the supplied workspace was the context document. No application, downloaded datasets, trained model, physical deployment, or experimental results have been demonstrated here. All capabilities below are agreed requirements or plans, not claims of completed implementation. This observation concerns the supplied workspace; it does not establish what the team may hold elsewhere.

## 2. Reported approved specification and approval boundaries

The team reports approval of **Proposal 08: BantayBaha: Hyperlocal Flood Nowcasting and Road-Level Risk Mapping System for Valenzuela City**. The approval sheet itself has not been supplied for independent comparison.

The original extended working subtitle is: “A Hyperlocal Flood Nowcasting and Road-Level Risk Mapping System for Valenzuela City Using Edge-Fused Community IoT Sensors, Open Meteorological Data, and Crowdsourced Motorist Reports.” Its references to deployed sensors and edge processing must remain distinguishable from software simulation until those capabilities exist.

Project attribution, as supplied by the team:

- Group 5, BSCS 3Y1-1: John Kyle Caampued, Emmanuel Echevarria, Deutz Cymar Galila, and Jayvee Marcelo.
- Our Lady of Fatima University, Valenzuela City; Bachelor of Science in Computer Science; Software Engineering 1, SOFE311.
- Adviser/instructor: Mrs. Mary Joyce Del Mundo-Orbon, as identified in the original brief. Current institutional appointments have not been independently checked.
- Domain: Urban IoT / Hydro-Informatics.

The original brief reports this general objective: build a hyperlocal flood nowcasting and road-level risk mapping system for Valenzuela City by fusing IoT edge sensors, weather data, and crowdsourced reports.

Preserve the reported specific objectives:

1. Deploy 2 to 4 solar-powered ultrasonic water-level LoRa nodes at critical flood choke points.
2. Train a spatio-temporal nowcasting model forecasting road water accumulation 15 to 60 minutes in advance.
3. Build a live web mapping portal with passability indicators.
4. Integrate crowdsourced motorist passability confirmations.

The agreed current project is **entirely software, with clearly identified simulation and no tabletop or field hardware deliverables**. Hardware integration and field validation are future work. This user decision supersedes the earlier conditional tabletop fallback. Panel confirmation of the amendment to the reported physical-deployment objective remains unrecorded; the development decision does not establish institutional approval.

| Reported objective | Agreed development interpretation | Approval/evidence boundary |
| --- | --- | --- |
| Physical 2–4-node deployment | Use two simulated monitoring locations and a software telemetry pipeline; hardware is future work | Simulated stations do not fulfil physical deployment. The team's software-only decision does not establish panel acceptance of the replacement. |
| Spatio-temporal nowcasting | Joint multi-location Quantile-GRU using depth histories and rainfall; four forecast horizons | Relationships may initially be simulated assumptions. Real road-forecast skill remains unvalidated. |
| Live passability portal | Scenario-driven map, depth categories, timestamps, forecasts, and reported observations | Replay is labelled. Depth categories do not certify safe vehicle passage. Wording changes need alignment with the panel. |
| Motorist confirmations | Store and display attributed observations with freshness and disagreement handling | Reports initially corroborate or conflict with estimates; they do not directly change numerical forecasts. |

Do not silently rewrite the reported approval into a claim that these changes have already been accepted.

## 3. Users, task, and geographic scope

**Primary users:** motorists and commuters checking conditions and forecasts at selected monitored road sections before deciding where to travel. Delivery riders and OLFU students are included among potential road users.

**Potential institutional beneficiaries:** barangay disaster risk reduction personnel, barangay officials, VCDRRMO, and city traffic management personnel. Institutional adoption remains a potential future outcome rather than a committed partnership; emergency dispatch is outside the agreed project scope. Named officials and contact details are not treated as verified current appointments or partnerships.

The selected study barangay is **Marulas, Valenzuela City** (Q76). Q77 selects **two simulated monitoring locations representing two distinct road sections**; exact road extents and coordinates remain unverified. Screen the Valenzuela-side MacArthur/Tullahan approach and A. Fernando–BBB/Pio Valenzuela corridor, then verify section endpoints, boundaries, distinct coverage, flood evidence, and drainage assumptions. The manuscript now names Marulas instead of `[STUDY_BARANGAY]`; unverified section details remain explicit. Monitoring points, represented sections, and unknown surrounding coverage must be distinct.

The earlier candidate list was **Pulo, Marulas, and Karuhatan**. The latest Q76 direction prioritizes a location **near Tullahan with recent road flooding, obtainable data, and current pumping/drainage context**. The expanded investigation recommends Marulas as the strongest documentary candidate, with Ugong/Gen. T. de Leon as reserve leads and Karuhatan requiring road-specific river-link verification. Q76 now selects Marulas; the other candidates remain research history rather than the current locale. Do not conflate Pulo with Wawang Pulo or assume that Pulo, MacArthur Highway, and the Tullahan corridor are one established study area. The official [city barangay directory](https://valenzuela.gov.ph/3s-centers-barangays/) distinguishes the barangays; [DPWH project records](https://www.dpwh.gov.ph/dpwh/sites/default/files/gaa/15824/mm3deopmr1stsem2019.pdf) directly associate Tullahan river-wall works with Marulas. These sources do not identify the team's final monitoring roads.

Final selection requires:

- Coordinate-defined monitoring points and road-section endpoints, with the barangay boundary checked.
- Documented flooding at the proposed sections, rather than a barangay-wide assumption.
- Evidence and practical feasibility for any separately pursued observations; physical installation access is not a prerequisite for this software-only build.
- An honest account of available rainfall, terrain, drainage, tidal, and road-depth evidence.

[HazardHunterPH](https://hazardhunter.georisk.gov.ph/map) can support screening, but its administrative boundaries are approximate and its hazard overlays do not supply a road-depth time series. [NAMRIA's IfSAR specification](https://www.namria.gov.ph/jdownloads/Info_Mapper/21_im_2014.pdf) describes 5 m grids and 1 m vertical RMSE; such terrain data alone cannot substantiate centimetre-scale road-depth thresholds.

## 4. Research question and permissible claims

**Agreed research framework:** Design Science Research Methodology (DSRM) for the software artifact, with quantitative simulation-based forecasting experiments and functional software verification. The planned activities are problem identification, solution objectives, design/development, demonstration, evaluation, and communication. These activities describe the proposed research; they are not claims of completed work or an institutional mandate. [Peffers et al., original methodology](https://doi.org/10.2753/MIS0742-1222240302).

**Agreed software development process:** iterative and incremental. Build and verify connected workflows before extending them. This development process is distinct from the research framework.

**Central research question:** Does a multi-location Quantile-GRU improve road-depth forecasting over persistence and linear baselines on previously unseen simulated flood events, across 15-, 30-, 45-, and 60-minute horizons?

Improvement is a hypothesis. Negative or mixed results remain valid findings and must be reported. The study initially investigates an integrated application and controlled forecasting experiments; it does not establish a new forecasting algorithm or an exhaustive claim of novelty across Philippine flood research.

Generated depth data can establish performance on the generator's scenarios, software behaviour, and experimental comparisons. Historical rainfall does not convert generated depths into observed road-flood ground truth. Without suitable independent observations, the study cannot claim validated Valenzuela road-depth accuracy, operational warning lead time, calibrated field uncertainty, or safe vehicle passability.

The research proposal must distinguish planned methods, obtained data, completed work, and anticipated results. Chapters 1–3 follow the institution's actual required format when available; this brief does not invent a rubric or write the chapters themselves.

## 5. Historical rainfall and evidence provenance

Use **Open-Meteo's historical API with ERA5 explicitly selected** as the initial rainfall source. Archive downloaded data, coordinates/grid metadata, exact event windows, variables, units, timezone, retrieval settings, and retrieval date. Experiments must reference the saved input and configuration rather than depend on a changing API response.

[Open-Meteo documents](https://open-meteo.com/en/docs/historical-weather-api) hourly reanalysis and ERA5 at approximately 25 km spatial resolution, with coverage from 1940. Its default “Best Match” can combine models; selecting ERA5 avoids silently changing the source across historical periods. This is coarse meteorological forcing, not street-depth measurement or a source of observed one-minute rainfall.

Ondoy, a specifically dated Habagat episode, and the July 2024 Carina/enhanced southwest monsoon episode are candidate historical inputs, not already downloaded datasets. “Habagat” alone is not a uniquely specified event. Define event dates and overlap before splitting data; the [official July 2024 briefing](https://pco.gov.ph/press-briefing/situation-briefing-on-the-effects-of-typhoon-carina-and-the-enhanced-southwest-monsoon/) describes their combined effects.

Q80 uses uniform allocation of each archived hourly rainfall total across its 60 synthetic generator minutes, preserving that total. The predictor sees only completed-hour totals under a declared retrospective replay release rule; this is not actual live ERA5 availability. Allocated current-hour rain is generator-only. The full historical rainfall sequence may drive an offline scenario generator. The forecast model receives only inputs made available by the scenario's declared observation timing. Finalised reanalysis is retrospective; replay experiments do not prove that an equivalent operational weather feed would have been available in real time. Sub-hourly rainfall patterns created from hourly inputs are synthetic and must be identified as such.

Observed local rainfall and road-depth data remain acquisition questions. [PAGASA's climate-data request service](https://www.pagasa.dost.gov.ph/climate/climate-data) is a possible route, not evidence that the team has secured appropriate observations.

## 6. Simulator and telemetry

Implement a **simplified rainfall-to-water-depth simulator with explicit assumptions**. Q79 selects separate location-specific storage/drainage responses driven by shared archived rainfall; direct inter-road water exchange is excluded from the baseline generator. It is not presented as a calibrated hydrodynamic model. Identify each rainfall, drainage, tidal, terrain, and location-response input or parameter as sourced, measured, or assumed. Underlying water depth is nonnegative; an invalid sensor reading is a separate state and must not be converted into a dry-road observation.

Maintain two separate data products:

1. **Underlying simulated depth:** the simulator's reference depth above the road surface, in centimetres, at each location.
2. **Sensor-like observations:** noisy readings generated from that depth, including configurable spikes, missing observations, and invalid readings. Any simulated ultrasonic distance conversion requires a declared mounting/calibration reference.

Underlying depth is available to the evaluator, not the model's input pipeline. Filter evaluation compares observations and filtered estimates against that underlying depth. Forecast evaluation compares predictions against later underlying depths. Neither comparison is a field calibration result.

Each run records its rainfall input, scenario family, parameter values, location relationships, random seeds, timing configuration, source provenance, and software version. Related variants of the same underlying rainfall event remain traceable. Q74 accepts four saved presentation presets: dry/control, gradual rise/recession, rapid/severe rise, and flooding with noisy/missing/invalid observations. They demonstrate workflows and failure states; they are not four independent storms or the final training/evaluation inventory.

## 7. Timing, filtering, and availability

The following are **agreed configurable development defaults**, not validated operational limits:

| Setting | Initial value |
| --- | --- |
| Simulated telemetry interval | 1 minute |
| Forecast update interval | 5 minutes |
| Recent input history | 2 hours |
| Forecast horizons | 15, 30, 45, 60 minutes |
| Telemetry stale limit | 3 missed one-minute intervals |
| Forecast stale limit | 2 missed five-minute updates |
| Report relevance half-life | 15 minutes |
| Report expiry from current evidence display | 30 minutes after observation |

Use a trailing median filter followed by exponential smoothing. Retain raw readings. Filtering and temporal aggregation are causal: no future observations, centred smoothing, or future interpolation may enter forecast inputs. Filter parameters and minimum input requirements must be explicit run configuration. Q82 accepts causal carry-forward for at most two missing minutes, missingness/age indicators and an initial 90% actual-validity gate over required history. Long/unfillable gaps or stale/inadequate input produce unavailable forecasts. Each method retains its own input requirements, with all-opportunity availability and disclosed common-case comparisons.

Initial software processing emulates the intended edge-filtering stage. Do not claim denoising runs on a physical edge node before that implementation exists.

Missing, invalid, insufficient, stale, and fresh data must be distinguishable. Missing or invalid inputs must not become zero water depth. A forecast without adequate usable input is unavailable; retained historical estimates remain labelled with their age and validity.

Q78 creates a new run identity for each start/restart/rewind; pause/resume retains the run identity. Forecasts, reports, and histories stay bound to the original run and never become evidence in a new replay. Replay uses one scenario clock for observations, forecast issue/target times, freshness, and report ageing. Pausing or accelerating playback preserves their relationships. Retain acquisition/recording metadata separately so replay time is not confused with actual wall-clock observation time.

## 8. Forecasting approach

The forecast target is **water depth above the road surface in centimetres at each monitoring location**. Replace the ambiguous “continuous flood crest elevation” description; absolute elevation would require a separate datum.

The first application milestone uses persistence and linear-trend baseline forecasts. Persistence carries forward the latest usable filtered depth. The linear baseline extrapolates the recent filtered-depth trend; select and document its fitting window through validation. The subsequent research milestone trains **one Quantile-GRU** with output quantiles `q0.10`, `q0.50`, and `q0.90` at all four horizons. ConvLSTM is an alternative requiring a documented reason, not a second mandatory implementation.

The GRU jointly uses recent depth observations across selected locations plus rainfall. Station identity and any assumed or measured relationships are documented. A single-location variant is included in comparisons so the value of multiple locations can be tested. Shared rainfall or simulated coupling does not establish measured hydraulic connectivity.

The original expression `h_t = sigmoid(W_x x_t + W_h h_(t-1) + b)` is not a GRU or ConvLSTM definition. GRU requires reset/update gates; use the [official GRU formulation](https://docs.pytorch.org/docs/stable/generated/torch.nn.GRU.html). Quantile outputs also need an explicitly documented prediction head and quantile-loss training objective.

Q81 requires nonnegative forecast outputs and an ordered neural quantile head. Negative linear-baseline point forecasts are clipped to zero under a disclosed rule before scoring/display. Missing or invalid forecasts remain unavailable, not zero; finite/output-order checks remain required. Only implemented forecast methods are labelled as available. Baseline point predictions must not be presented as neural outputs or be given fabricated uncertainty intervals.

## 9. Research evaluation

Separate complete underlying storm events into training, validation, and test groups. Finalize storm counts and allocations after inspecting the historical event inventory; no fixed split percentages or minimum event count have been established. Report underlying storm counts separately from scenario and forecast-window counts. Keep related scenario variants, overlapping event windows, and reused underlying storms in the same group. Do not randomly distribute their sliding windows across sets.

Fit preprocessing on training data and select settings using validation data. Preserve the test set for the declared final comparisons. Training, filtering, and features must respect each forecast's issue time.

Report results by monitoring location and horizon, with aggregation disclosed:

| Aspect | Measures and interpretation |
| --- | --- |
| Depth error | MAE and RMSE for median forecasts, with units in cm |
| Quantile predictions | Quantile/pinball loss and interval coverage; the 10th–90th interval has nominal 80% coverage |
| Simulated warning behaviour | CSI, missed events, false alarms, and warning lead time at predeclared experimental depth thresholds |
| Denoising | Compare raw and filtered observations against underlying simulated depth |
| Input contribution | Depth history only versus depth history plus rainfall; single-location versus multiple-location inputs |
| Reports | Submission/persistence, age/expiry behaviour, and visibility of corroboration or disagreement |

Use cumulative warning thresholds aligned with the map boundaries: reaching or exceeding 15 cm means `depth >= 15 cm` (including depths above 40 cm), and exceeding 40 cm means `depth > 40 cm`. The map's middle category remains specifically `15 <= depth <= 40 cm`; threshold exceedance and exclusive map categories are distinct. Apply these rules to the GRU median (`q0.50`) and baseline point forecasts; they are experimental depth transitions, not safe-crossing claims or subscriber notifications.

Before protected-test comparison, freeze the event manifest, scenario specification, split groups, baseline definitions, feature timing, final model settings, and metric rules. Q84 permits the declared bounded validation search after input inventory/runtime evidence; training-only preprocessing and test protection remain required. Warning rules must define threshold crossing, which forecast output triggers a warning, event matching, missed events, false alarms, and treatment of non-events. Missing inputs and unavailable forecasts must be disclosed rather than silently dropped to improve results.

Choose dataset size and model complexity through an explicit experimental plan; no sample count or achieved accuracy has yet been established. All reported research outcomes initially concern simulated depths. Do not require a favourable GRU result as a condition for honest completion.

## 10. Crowdsourced observations

**Current course mode (Q75):** Accept clearly labelled test observations bound to the active simulated run and selected represented road section. Their observation time and ageing use the scenario clock. Live actual-road reporting is not part of this mode; a later addition requires an explicit scope decision.

Initial reports identify the road section, observation time, observation type, and vehicle class when applicable. Distinguish observed flooding, observed vehicle passage, observed blockage, and uncertainty. A photograph or personal details are not required initially.

Reports are **separate evidence** displayed alongside estimated depths and forecasts. A vehicle's passage does not directly measure depth or guarantee safety for another vehicle. Preserve reported observations and expose disagreements; reports do not silently replace sensor estimates or numerical forecasts.

Report relevance decays with a 15-minute half-life and expires from the current evidence display at age 30 minutes, using scenario observation time. Expiry does not delete stored history. These are configurable assumptions to evaluate. Decay is an evidence-relevance rule, not a calibrated confidence probability.

The original unexplained “3-stream ablation” is replaced by the comparisons in Section 9. Forecast improvement from reports may be claimed only after a defined report-input method is implemented and independently evaluated. Initial platform integration of three sources is not the same as three-source numerical prediction fusion.

## 11. Map, depth categories, and researcher view

The first user-facing workflow includes:

- A map showing selected monitoring locations, their represented road sections, and unknown coverage.
- Current estimated depth with timestamp, source/provenance, and availability state.
- Forecasts at the four target horizons, with forecast issue and target times.
- A depth-history chart and available forecast outputs.
- Report submission and recent observations, including disagreements.

Keep scenario selection, playback, and experimental controls in a separate researcher view. The agreed final project scope excludes route planning/rerouting, native Android/iOS applications, SMS, browser push notifications, emergency dispatch, and an installable PWA. City-wide coverage is not claimed. Depth categories and experimental warning metrics remain in scope; proactive subscriber notification is excluded.

| Experimental depth category | Boundary |
| --- | --- |
| Below 15 cm | `0 <= depth < 15 cm` |
| 15–40 cm | `15 <= depth <= 40 cm` |
| Above 40 cm | `depth > 40 cm` |

These are configurable research categories. A zero-depth estimate remains identifiable within the first band, and unknown/stale data is not assigned a fresh depth category. Do not label the bands “safe for light vehicles” or “trucks only.” [NWS flood guidance](https://www.weather.gov/safety/flood-turn-around-dont-drown) describes vehicle danger from moving floodwater and does not establish these bands as safe-crossing limits.

Simulated inputs, scenario playback, and forecasts derived from them are clearly identifiable in the interface, demonstrations, screenshots, and results. Display relevant provenance, not a misleading claim of live physical monitoring.

## 12. Application foundation and future work

**Delivery platform:** a browser-based web GIS application, accessible from desktop and mobile browsers. The motorist/commuter view and separate researcher view belong to the same application. Native Android/iOS apps and an installable PWA are excluded from the agreed project scope. Reproducible local operation is required. The user also wants online deployment through a suitable free hosting option if viable, retaining local operation regardless. Q54 selects Render + Neon Free PostgreSQL as the initial online deployment target. Q60 refines the topology to one Render web service serving the built React frontend and FastAPI under the same website origin. Account availability, quotas, and the complete hosted workflow still require verification; online deployment is not a replacement for the local setup.

Agreed stack:

- Backend and research: Python, FastAPI, PyTorch, NumPy, and Pandas.
- Frontend: React with Vite, TypeScript, Tailwind CSS, Leaflet, and React-Leaflet; select a charting library during implementation planning.
- Persistence: PostgreSQL for readings, forecasts, reports, and experiment references.
- Weather source: archived Open-Meteo ERA5 data for initial experiments.

The core flow is:

```text
Archived rainfall + declared scenario assumptions
  -> simulator -> underlying reference depth (evaluation only)
               -> noisy telemetry -> ingestion -> causal filtering
                    -> baseline forecasts / later Quantile-GRU -> map and charts

Motorist observations -> stored, aged, separate evidence -> map and report view
```

Keep source adapters, ingestion, filtering, forecasting, report handling, persistence, and presentation as identifiable responsibilities. Exact package versions, schemas, API contracts, and operational design are subsequent technical work; this brief does not claim those choices are implemented or reviewed.

Preserve `POST /api/telemetry/ingest` as the proposed ingestion route. The current software contract must describe source identity, observation/receipt timestamps, units, scenario/run association, quality, and simulated provenance. Physical calibration and hardware-adapter requirements belong to future work. This is a planned interface, not an existing or security-reviewed endpoint.

Hardware integration, physical calibration, solar operation, LoRa transport/gateway integration, outdoor siting, and field validation are future work outside the current project. The paper's Sections 1.6 and 3.11 record the data-collection limitation and future extension. El Niño may affect collection opportunities; it does not establish an absence of floods or available data.

**Resources and collaboration:** No paid services are required initially. Investigate suitable free hosting and use it for online deployment if viable, while retaining reproducible local operation. Q54 selects Render + Neon as the initial target, subject to actual application fit. The team will use a public GitHub upstream repository, member forks, and pull requests. The user is the initial reviewer and merge owner, as accepted in Q53. Repository creation is a later requested task. Q57 selects public visibility so members can fork and submit pull requests without collaborator invitations. The user remains the merge reviewer; public forking does not grant upstream write access or an application role. Weekly capacity and task ownership remain open; the user's Q53 acceptance does not establish hours or member availability.

**Hosting research:** The [free-hosting feasibility note](../../research/BANTAYBAHA_FREE_HOSTING.md) identifies Render Static Site + Render Free FastAPI + Neon Free PostgreSQL as a candidate under currently advertised free tiers. Q54 accepted that initial provider combination; Q60 subsequently selects one website/API origin by serving the built frontend through FastAPI. Actual deployment checks remain required. Free-service suspension, runtime memory, database quotas, account conditions, and inference fit remain explicit constraints; no deployment exists. Local preparation/training/evaluation remain the accepted workflow.

**Study-area evidence:** The [candidate evidence note](../../research/BANTAYBAHA_STUDY_AREA_CANDIDATES.md) preserves official-source leads for Marulas, Karuhatan, and Pulo, with access limitations. It does not provide verified road endpoints. Q76 subsequently selected Marulas using the expanded evidence review; the source note retains its earlier research status.

## 13. Milestones and acceptance evidence

The expected completed development outputs are:

1. The working web application: road-section map, current depth estimates, four-horizon forecasts, history charts, reporting, and a separate researcher/scenario view.
2. The supporting FastAPI backend, persistent PostgreSQL records, telemetry interface, simulator, causal filtering, and archived experiment inputs/configurations.
3. The trained Quantile-GRU and reproducible comparisons against persistence and linear baselines, including the agreed uncertainty measures and input ablations.
4. Research documentation and evidence: the Chapters 1–3 proposal for the upcoming academic milestone, followed by documented experimental findings when the experiments are completed.
5. A documented software-only scope, limitations, and future hardware/field-validation work. No physical hardware deliverable is included; panel acceptance of the amendment remains a separate unresolved record.

These outputs describe the agreed development destination. Actual operational production release remains subject to the separate production-readiness process and appropriate evidence for its intended use.

### Academic milestone: Proposal Defense

The immediate manuscript deliverable is an adviser-review draft of Chapters 1–3 using the agreed problem, qualified literature, scope, and planned methodology. Use Marulas as the selected barangay and an explicit open-issues list for unverified road sections, coordinates, and other evidence. Use APA 7 consistently for working citations and references, subject to actual institutional directions. This is a drafting convention, not a verified OLFU requirement. Submission-ready status requires resolution of material scope/method gaps and the instructor's actual requirements. The team now reports approximately 20 days for Chapters 1–3 and “50% of the system.” Prepare for a working software demonstration; exact date, percentage rubric, required modules, and GRU demonstration expectations remain unprovided. This is not a numerical completion certification.

Use the [Proposal Defense Preparation Checklist](../academic/DEFENSE_CHECKLIST.md) to track academic preparation, evidence-backed module states, and the recommended application demonstration. Its detailed working-software targets are recommendations, not a verified interpretation of the instructor's “50%” rubric. Confirm required software and neural-model evidence; present hardware as future work under the team's selected scope.

The [first Markdown Chapters 1–3 manuscript](../../BANTAYBAHA_PROPOSAL_CHAPTERS_1_TO_3_DRAFT.md) has been drafted under the accepted Q42–Q45 writing choices. It presents proposed software-first operational objectives alongside the reported original objectives, preserving the unresolved approval status. It is an adviser-review draft, not a completed study or an approval record.

### Application milestone 1: Persistent end-to-end workflow

Deliver the agreed workflow in the intended application codebase, initially using baseline forecasts. Completion requires repeatable evidence that:

1. A saved scenario produces sensor-like readings, filtered estimates, four-horizon baseline forecasts, and map/chart updates.
2. Reports persist and appear against the correct road section with observation time and applicable vehicle information.
3. Stored readings, forecasts, reports, and run references survive an application restart.
4. Missing or invalid input produces explicit unavailable/stale states rather than fabricated dry readings or valid-looking forecasts.
5. Conflicting reports remain visible without silently replacing numerical estimates.
6. Results identify the scenario, rainfall source, configuration, software version, and applicable forecasting method/model version.
7. Replay, ageing, expiry, and provenance behave consistently with the declared configuration.

This demonstrates lasting application progress. It does not complete neural-model implementation, field validation, or production-readiness review.

### Researcher workflow and execution boundary

Q52 accepts selecting, replaying, and inspecting saved scenarios through the researcher interface. Q56 selects one active researcher-controlled replay per installation, with all viewers observing the same scenario and simulation time; stored historical runs remain separate. Which staff roles may control it, control conflicts, and recovery semantics remain open. Dataset preparation, scenario configuration, model training, and batch evaluation use documented commands. Browser-based training/configuration editors are not required by the selected workflow. Saved inputs, configuration, model artifacts, and evaluation outputs remain traceable. Training is not an always-running hosted service requirement.

### Application/research milestone 2: Neural forecasting and comparisons

Implement the agreed Quantile-GRU, record its inputs and settings, and produce reproducible event-separated comparisons against both baselines, including the agreed input ablations, uncertainty measures, and warning metrics. Document limitations and negative results. Supply evaluation artifacts rather than unsupported accuracy claims.

### Later production-readiness grilling

The next grilling process will establish actual release requirements, including deployment, access and report trust, operational weather/telemetry sources, failure handling, monitoring, maintenance, and validation appropriate to intended use. Those requirements and an operational release are not approved merely by agreement with this development brief.

## 14. Corrections to the original factual rationale

The following audit corrects the brief; it is not a completed systematic literature review.

| Original claim or implication | Corrected treatment |
| --- | --- |
| El Niño means no natural rainfall/flooding, making development impossible | Flood observations during an unspecified academic window are uncertain. Do not infer absence of floods or impossibility from the climate premise. Simulation is a reproducibility/data-availability strategy with limits. |
| DPWH projects necessarily prevent the proposed installations | Contracts 25OD0128 and 25OD0134 appear in [DPWH's 2025 procurement report](https://www.dpwh.gov.ph/dpwh/sites/default/files/pmr/mm3deoprocurementmonitoringreportasof1stsemesterfy2025.pdf). Their existence does not establish current disruption at unselected sites. |
| Permissions universally take 6–12 months; a ₱2.5B roadmap establishes the constraint | Neither assertion has sufficient primary evidence here. Actual sites, owners, required permissions, and timelines must be investigated. |
| ASTI 2016 flood monitoring was only threshold-reactive | [ASTI's description](https://asti.dost.gov.ph/communications/journals-and-scientific-papers/a-real-time-urban-flood-monitoring-system-for-metro-manila/) explicitly includes ahead-of-time estimation using Random Forest. |
| The Doña Imelda system is an IJRIAS 2024 threshold-only example | The identified [FEWS article](https://rsisinternational.org/journals/ijrias/view/fews-iot-based-flood-early-warning-system-for-barangay-do-a-imelda-quezon-city) was published in February 2026 and includes short-term linear regression. |
| Hidayati et al. uses a single sensor only | The identified [2026 publisher abstract](https://www.ijet.pl/index.php/ijet/article/view/10.24425-ijet.2026.157942) describes distributed road-segment nodes. Local decisions at a node do not make the entire system single-node. The abstract was accessible through the publisher's indexed result; direct retrieval timed out during this review. |
| Devda et al. demonstrates the proposed street-depth task | [Devda et al.'s 2024 preprint](https://arxiv.org/abs/2404.01122) forecasts rainfall 6/12 hours ahead for Mumbai grids; this differs from road-depth forecasting 15–60 minutes ahead. |
| Abrajano et al. establishes the claimed Philippine solar/LoRa hardware precedent | The identified [2024 author manuscript](https://arxiv.org/abs/2410.14619) concerns off-grid water-quality monitoring. It does not establish the claimed LoRa precedent. |

Frame the research gap as a question about this selected setting, integrated workflow, and controlled comparisons. Do not claim existing Philippine systems lack prediction or that no comparable work exists without a broader literature search.

## 15. Explicit outstanding evidence and decision gates

These are known prerequisites and follow-up work, not silently settled facts:

| Gate | Required before |
| --- | --- |
| Obtain/compare the actual approval sheet and seek panel confirmation of proposed deviations | Claiming the software-only replacement and revised indicator wording fulfil the approved objectives |
| Select the barangay and verify the proposed 2–3 monitoring locations and represented road sections with coordinates, boundaries, flood evidence, and access | Making site-specific monitoring or representativeness claims |
| Acquire and inspect historical inputs; define non-overlapping event windows and grouped splits | Claiming a dataset is ready or beginning the declared model evaluation |
| Specify simulator assumptions, parameters, causal input timing, filter settings, and minimum usable inputs | Treating a scenario or forecast run as reproducible |
| Freeze the detailed experimental protocol and warning-event rules | Reporting comparative research outcomes |
| Obtain suitable independent real-world observations | Claiming field forecast skill or calibrated operational uncertainty |
| Confirm the defense date and institutional requirements | Publishing a dated academic delivery commitment |
| Complete the separate production-readiness grilling and resulting checks | Claiming readiness for operational public use |

The team and implementation agents should preserve these boundaries when planning work. A future decision may revise this brief, but the reason, evidence, and approval status must be recorded.

## 16. Grilling decision record

The original **Q1–Q31** agreements remain, with accepted **Q32–Q41** clarifications and changes. Historical wording is retained below where identified; current scope follows the later answers:

- **Q4:** Geography was narrowed to a likely one-barangay study; no barangay was selected.
- **Q6, historical:** Originally retain 2–4 simulated monitoring locations. **Q33 supersedes this development range with 2–3 locations in one barangay**, subject to evidence; the reported approved physical objective is not rewritten.
- **After Q10:** Build lasting progress toward the intended production system, not a disposable prototype. Keep the separate production-readiness grilling.
- **After Q15, historical:** “50%” was interpreted as the Chapters 1–3 research milestone. **Q47 supersedes this interpretation:** the user now reports Chapters 1–3 and “50% of the system” in approximately 20 days; detailed rubric and exact date remain unavailable.
- **Q32:** Exclude all six additional features from the agreed final project scope.
- **Q34:** Use persistence and linear-trend extrapolation as defined baselines.
- **Q35:** Core evaluation is forecasting experiments and functional verification using controlled report submissions; surveys or government respondents are not prerequisites. A human study would be an explicit addition or institutional requirement, not an assumed completed activity.
- **Q36:** Use APA 7 as the working convention, subject to actual institutional instructions.
- **Q37–Q38:** Use proposed DSRM for research and iterative/incremental software development.
- **Q39:** Finalize data-dependent storm counts and allocations after inventory inspection, preserving group separation and test protection.
- **Q40:** Experimental classifications use `depth >= 15 cm` and `depth > 40 cm`, with GRU median and baseline point predictions.
- **Q41:** First manuscript target is an adviser-review draft with `[STUDY_BARANGAY]` and open issues; submission readiness remains a separate state.
- All numerical timing settings and depth bands are accepted configurable development assumptions, not validated operational or safety limits.

This document consolidates those agreements and the source corrections. It authorises no external publication, physical deployment, or claim of results that have not been obtained.


### Whole-system planning: Q46–Q49, 11 November 2026

- **Q46 accepted:** Complete a simulation-based software research platform. No tabletop or field hardware is included. Hardware integration and actual-road validation are future work. Add the data-collection limitation to the paper without claiming that El Niño prevents all flooding or data acquisition.
- **Q47 clarified:** Approximately 20 days until the Chapters 1–3 and requested “50% of the system” presentation. A working connected core is recommended; its exact content and the instructor's interpretation still need resolution. This is not the final-system deadline.
- **Q48 accepted:** Require no paid services initially; scale the project for the Software Engineering course.
- **Q49 clarified:** Use GitHub; later create an upstream repository for team members to fork and contribute. Team capacity, owners, and an integrator have not been confirmed.

The full-system interview remains in progress. These explicit answers and the requested manuscript correction do not settle unanswered architecture, release-access, reporting-trust, or evaluation-protocol decisions.


### Whole-system planning: Q50–Q53, 11 November 2026

- **Q50 accepted:** Adopt the connected presentation core: saved rainfall/scenario, separate reference and observation streams, ingestion/filtering/storage, map/history, four-horizon baseline forecasts, report storage/ageing/disagreement, replay, unavailable states, and restart persistence. Train the GRU and complete final comparisons afterward unless the instructor requires them at this presentation. This is a team milestone, not an established institutional 50% score.
- **Q51 accepted with clarification:** Require local reproducibility and retain the option to host online. Research suitable free hosting; use a viable free option for online deployment. Keep the local setup available regardless. Actual provider choice, account prerequisites, quotas, and full-stack fit require verification.
- **Q52 accepted:** Researchers select/replay/inspect saved scenarios in the website. Dataset preparation, scenario configuration, training, and batch evaluation use documented commands.
- **Q53 accepted:** Fork-based GitHub pull requests, with the user reviewing and merging upstream. No repository has been created; team hours and member task assignments remain unprovided.

### Current design tree and decision frontier

| Branch | Settled parent decisions | Next decisions or evidence prerequisite |
| --- | --- | --- |
| Product scope | Access/admission/recovery/identity/lifecycle decisions through Q73; scenario-bound test reporting (Q75) | Purpose-specific privacy handling, detailed API/UX verification, wider application workflows |
| Presentation | Connected working core; approximately 20 days | Instructor module/GRU rubric, exact date, team capacity, milestone scheduling |
| Delivery | Local required; Render + Neon target (Q54), same website/API origin (Q60) | Actual free-instance fit/account conditions, online sleep/recovery behaviour |
| Researcher operation | Saved scenarios, one shared replay/controller (Q56/Q66), pause-at-saved-position recovery (Q69), documented research commands | Technical control detection/retry configuration and experiment artifact handoff |
| Geography | Marulas selected (Q76); two target sections (Q77) | Verified road endpoints/boundaries and current drainage/source metadata |
| Reports | Review/revisions (Q62/Q65), identity/retention (Q70/Q71), active-run test observations (Q75) | Restart/rewind run association, duplicate/abuse rules and detailed verification |
| Research | Baselines, Quantile-GRU, event-separated experiments | Input inventory, detailed simulator/protocol choices, then model settings and final evaluation |
| Collaboration | Public GitHub repo (Q57), member forks and pull requests without invitations; user merges | Task owners, available time, later repository creation |
| Finalisation | Whole-system planning interview in progress | Close the branches, confirm shared understanding, consolidate the implementation plan |


### Whole-system planning: Q54–Q57, 11 November 2026

- **Q54 accepted:** Render Static Site + Render Free FastAPI + Neon Free PostgreSQL is the initial online deployment target. Cold starts, quotas, and measured inference fit remain deployment constraints; local reproducibility is retained. No service has been deployed.
- **Q55 open:** The user requests deeper RBAC planning and explicit levels of application access. The earlier three-role suggestion was not accepted. Role taxonomy, account admission, permission scope, and administration rules remain proposals until answered.
- **Q56 accepted:** One active researcher-controlled replay per installation; all viewers share its scenario and simulation time. Historical runs remain stored. Permission to control the replay and conflict/recovery handling still require decisions.
- **Q57 accepted with change:** Public GitHub repository. Team members may fork and submit pull requests without invitations; they do not receive upstream write access or deployed application privileges through forking. Repository creation is still a later task.

The [RBAC planning note](../specifications/ACCESS_CONTROL.md) separates the next proposed access decisions from accepted scope. No accounts or roles have been provisioned.


### Historical RBAC/login clarification request: Q58–Q61, 11 November 2026

At this earlier clarification stage, the user had **not accepted Q58–Q61**. Q58 is now superseded by the accepted three-role decision below; Q59–Q61 remain pending. They request a clear recommendation for the four account roles, elaboration of admission, and research into login architecture, public preview, and consent. Q61 research-data access is deferred until these foundations are clarified.

- Proposed four account roles remain Reporter, Moderator, Researcher, and Administrator; Visitor is an anonymous access profile.
- The revised full-system admission recommendation is public Reporter self-registration with administrator-assigned staff roles and seeded local demonstration accounts. The earlier administrator-created-only recommendation was an unaccepted smaller option.
- The [login research](../../research/BANTAYBAHA_LOGIN_ARCHITECTURE.md) proposes username/password with server-side sessions and secure cookies. A same-origin React/FastAPI deployment is a proposed refinement to the accepted Render + Neon target, not an accepted topology change.
- The [privacy/consent research](../../research/BANTAYBAHA_PRIVACY_AND_RESEARCH_CONSENT.md) distinguishes account/report privacy notices, any purpose-specific privacy consent, and research-participant consent. No human study is added; school-specific ethics requirements remain unverified.

All of these proposals remain pending user answers. Public self-registration, authentication, and role provisioning have not been implemented.


### Q58 accepted: course-project roles, 11 November 2026

The user accepted **Reporter, Researcher, and Administrator**, plus guest access to the public simulation map. Reporter submits observations and inspects their own submissions/status. Researcher operates saved scenarios and inspects readings, forecasts, and experiments. Administrator manages accounts/staff assignments and handles report moderation. The earlier separate Moderator role is removed from the current role set.

This records responsibility boundaries, not a complete authorization matrix. Inheritance/multiple-role assignment, role delegation, report edits/review states, replay control conflicts, exports, and recovery remain to be decided. Q59 public self-registration and Q60 the researched username/password/session/same-origin architecture are recommendations awaiting answers. Q61 remains deferred. No accounts or authentication have been implemented.


### Q59–Q60 accepted: registration and login architecture, 11 November 2026

- **Q59:** Public browsing continues. Visitors may self-register as Reporters when they want to contribute; Administrator assigns Researcher/Administrator roles. Prepare seeded local demo accounts for the presentation. Earlier manual creation of every account is superseded.
- **Q60:** Use application username/password login, revocable server-side sessions, and a protected browser cookie. Serve React and FastAPI under one website origin; the initial separate public static-site/API layout is superseded as the default. Hosted operation uses Render + Neon; local reproduction remains required. Recovery is decided separately.

These accepted design choices do not implement authentication, provision accounts, settle identity/retention/consent details, or add human-participant evaluation. The earlier Q58–Q60 pending statements above are historical; current scope follows these answers. Q61 research-data access is now ready for the next interactive round, alongside report publication and explicit role combinations.


### Q61–Q63 accepted: access and report publication, 11 November 2026

- **Q61:** Researcher permission is required for raw readings, simulated reference depths, and experiment exports through the app. Guests and Reporters retain public map/chart/forecast views and permitted published report summaries. Separate publication of a research dataset is a later decision. Numerical research exports do not include credentials or private account/session records.
- **Q62:** New reports are Pending and visible to their author and Administrator. Administrator approves or rejects public display with a reason. Preserve original observation time, report ageing, and submitted content. Approval does not refresh old evidence or modify numerical forecasts. Correction/withdrawal and public identity fields remain open.
- **Q63:** Allow explicitly assigned combinations of Reporter, Researcher, and Administrator. Administrator does not automatically inherit Researcher controls/downloads; public registration grants Reporter only. Initial privileged-account setup and role-delegation limits remain open.

The accepted policies supersede earlier pending descriptions. They are requirements, not implemented authorization. Q64–Q66 will clarify registration fields, ownership-based corrections/withdrawal, and one active controller for the shared replay.


### Q64–Q66 accepted: fields, revisions, and replay control, 11 November 2026

- **Q64:** Require username/password with an optional public display name. Exclude additional registration profile fields initially. Public identity display and trustworthy recovery remain separate decisions; mandatory email was not selected.
- **Q65:** Reporter may correct/withdraw their own reports. Corrections preserve original content as a revision, return the report to Pending, and hide it until reapproved. Withdrawal removes public display while internal history follows the retention policy still to be defined. Original observation age is not refreshed by moderation, and forecasts remain separate.
- **Q66:** One Researcher account actively controls the shared replay. Other users observe its state. Release, transfer, or explicit recorded takeover changes control. Disconnect/restart behavior remains open.

These decisions are requirements, not completed features. Q67–Q69 will address recovery, initial privileged-account setup, and replay reconnect behavior.


### Q67–Q69 accepted: recovery, owner setup, and restart behavior, 11 November 2026

- **Q67:** Saved single-use recovery codes for Reporter-only accounts; no password/code/proof means creating a new Reporter account without old private records. Elevated accounts use verified protected owner recovery; promotion invalidates ordinary recovery codes. Recovery rotates the code, revokes sessions, and requires normal login. This contact-free design is not a claim of complete NIST compliance or MFA.
- **Q68:** Protected setup creates the initial owner account with Administrator + Researcher. Existing Administrators assign/revoke staff roles while preserving at least one active Administrator. Use private per-installation credentials and individual team accounts; no published/shared privileged password.
- **Q69:** On controller disconnect or service restart, restore the last saved simulation position Paused. A Researcher explicitly takes control/resumes; downtime does not advance simulation time. Control detection uses actual time while replay/freshness/forecast semantics remain on the scenario clock. Exact detection/lease/retry settings are technical configuration.

No recovery/setup/control feature is implemented by this record. The remaining access-policy round covers public report identity, privacy/data lifecycle, and sessions, before returning to geography, simulation, and the wider development plan.


### Q70–Q72 accepted: identity, lifecycle, and sessions, 11 November 2026

- **Q70:** Show optional public display name, otherwise a generated alias. Keep login usernames private. Administrators retain report/account association for moderation; displayed names do not imply verified identity.
- **Q71:** Accept configurable application-managed retention: reports/revisions 90 calendar days, audit/security logs 30 days, inactive accounts after 180 days. Provide privacy notice before collection and a self-service account-deletion flow; separately document provider-managed logs/backups and account-linked deletion. Preserve purely synthetic research archives separately. These are project settings, not statutory requirements; retention uses actual time rather than replay time.
- **Q72:** Configurable 30-minute idle/12-hour absolute sessions; revoke on logout/recovery/suspension; fresh password check for sensitive account/role actions; Administrator-only non-secret audit records of role/moderation/replay-control changes. Never log passwords or recovery/session secrets. Invalid controller authorization triggers the accepted pause/recovery policy.

Q73 must reconcile Q71's general inactive-account deletion with Q68's preserved active Administrator. Proposed resolution: automatic cleanup for Reporter-only accounts, manual review of staff accounts. This exception is not accepted yet. Privacy notices do not authorize a human-participant study, and actual purpose-specific processing/retention details still need documentation.


### Q73–Q75 accepted — whole-system decisions

| Question | Accepted decision |
| --- | --- |
| Q73 — Inactive staff cleanup | Apply 180-day automatic inactive-account deletion only to Reporter-only accounts; staff accounts use Administrator review while preserving an active Administrator. Report/log retention limits still apply. |
| Q74 — Presentation scenario library | Four reproducible presets: dry/control, gradual rise/recession, rapid/severe rise, and flood with noisy/missing/invalid observations. These are demonstration scenarios, not four independent storms or a finalized training inventory. |
| Q75 — Report mode | Current course reports are labelled test observations bound to an active simulated run and selected road section; observation time/age follow the scenario clock. A live-road reporting mode would be a separate scope decision. |

The [bounded Marulas verification follow-up](../../research/BANTAYBAHA_MARULAS_VERIFICATION.md) found official map/profile access routes but did not inspect full flood tables or verify endpoints. Marulas can be discussed as a provisional investigation candidate; no locale or 2–3 road sections are selected by that research. Geography remains an explicit decision/evidence gate rather than an invented map configuration.


### Q73–Q75 decision record, 11 November 2026

- **Q73:** Apply 180-day automatic inactive-account deletion to Reporter-only accounts. Staff accounts use manual Administrator review, preserving at least one active Administrator. Report/revision/log retention still applies; purpose-specific staff account retention must be documented.
- **Q74:** Four saved reproducible presentation presets: dry/control; gradual rise/recession; rapid/severe rise; flooding with noisy/missing/invalid observations. These are demonstration scenarios, not four independent storms, a fixed sample size, or the final experimental inventory.
- **Q75:** The course release accepts only labelled test observations attached to the active simulated run and selected road section. Observation time and ageing follow that scenario clock. Actual-road reporting remains outside this mode and needs a separate scope decision if later proposed.

### Next whole-system frontier: Q76–Q78 — proposals awaiting answers

| Question | Recommendation to decide |
| --- | --- |
| Q76 — Working locale | Nominate Marulas as the provisional investigation focus, with full road/boundary/flood-source verification before final locale claims. Keep manuscript placeholders until the evidence gate is met. Pulo/Karuhatan remain alternatives if verification fails. |
| Q77 — Initial monitoring count | Target two distinct represented road sections, with configurable location metadata. Do not force a third site without verified evidence and a separate count/model-protocol update. No coordinates are selected by this planning choice. |
| Q78 — Run restart/rewind | Starting/restarting/rewinding creates a new run identity; pause/resume stays in the same run. Keep forecasts, reports, and histories bound to their original run. Old reports never become evidence in a new replay. |


### Q76 research-first direction — Q76–Q78 not accepted

The user requests an evidence-based location recommendation **inside Valenzuela, near the Tullahan River, with recent documented flooding and the best obtainable data**, explicitly accounting for updated pumping-station/flood-control work. Broaden the candidate comparison beyond earlier barangays where geography/evidence warrants it. Distinguish actual accessible road-depth time series, river/rain gauges, dated road-status snapshots, maps, and request-only records. Check whether project catchments and commissioning dates actually apply to the candidate roads; do not infer citywide protection or no flooding from a pump announcement.

Q76 is an investigation, not acceptance of provisional Marulas. Q77 location count and Q78 restart/rewind policy are explicitly held pending the location findings. Preserve existing one-barangay / 2–3-location scope as the unfinalized range. Do not implement the proposed two-location or new-run rule as agreed requirements yet.


### Q76 expanded research outcome — recommendation, not acceptance

The [Tullahan-side site recommendation](../../research/BANTAYBAHA_TULLAHAN_SITE_RECOMMENDATION.md) prioritizes **Marulas, screening the Valenzuela-side MacArthur/Tullahan approach and A. Fernando–BBB/Pio Valenzuela corridor**, for the agreed simulation-based course study. The recommendation now incorporates a fully inspected 2025 government BBB entry, dated 2026 road reporting, and current Marulas/Wawang Pulo mitigation distinctions. Sources, observation/report dates, original-versus-reproduced evidence and access failures are preserved in:

- [Recent flood evidence](../../research/BANTAYBAHA_TULLAHAN_RECENT_FLOODS.md).
- [Current pumping context](../../research/BANTAYBAHA_TULLAHAN_PUMPING_CONTEXT.md).
- [Actual data-access audit](../../research/BANTAYBAHA_TULLAHAN_DATA_AVAILABILITY.md).

No candidate has a verified public continuous road-depth training archive in this investigation. Marulas is the strongest documentary case found, not a guaranteed field-data supply. New pump announcements do not establish catchment-specific commissioning, operation or measured effectiveness; Wawang Pulo's Polo/Meycauayan context is not automatically Tullahan protection. Later flooding also does not establish pump failure or unchanged historical hydraulics.

Q76 still requires the user's location decision and final section/boundary checks. Q77 location count and Q78 restart/rewind policy remain explicitly on hold. Preserve the manuscript placeholder and simulation-only evidence boundary until selection/verification are recorded. No data request, contact, form submission, or site coordinate was created by the research.


### Q76 accepted: Marulas selected, 11 November 2026

The user accepted **Barangay Marulas, Valenzuela City**, following the expanded Tullahan-side comparison. The study remains software-only with simulated-depth evaluation. Marulas is selected as the barangay; the MacArthur/BBB–A. Fernando/Tullahan approach is the screening corridor, not a finalized station map. No measured road-depth archive, current pump-operation history, exact section endpoints, monitoring coordinates, or hydraulic links have been secured by this decision.

The manuscript now names Marulas and includes the bounded 2025–2026 road-flood and mitigation rationale, with original-government versus reproduced-advisory status kept distinct. Its open issues now concern exact location count and section verification rather than barangay selection. Current pump projects must be documented without treating announcements as commissioning records or using later flooding as proof of failure.

Q77 and Q78 were held for this location decision and are now ready to resume; neither is accepted yet. The current count remains 2–3. The proposed two-location target and new-run-on-restart rule must not be treated as settled until separately answered.


### Q77–Q78 accepted — recorded 12 November 2026

- **Q77:** Target two distinct represented road sections in Marulas, each requiring verified endpoints, barangay membership, and flood evidence. Keep location metadata configurable. A third location would require separate evidence and an explicit model/protocol update. No coordinates or exact road sections are selected by the count decision.
- **Q78:** New run identity on start/restart/rewind; pause/resume stays in the same run. Keep readings, forecasts, reports, and histories associated with the original run. Old reports never become current evidence in a new replay. Retention/deletion policies still apply to stored personal data.

These answers supersede earlier Q77/Q78 holds and the earlier 2–3-location range as current scope; historical approval wording remains unchanged. The usage interruption did not change the agreed requirements or authorize implementation before the final planning confirmation.

### Q79–Q81 accepted — protocol choices

| Question | Accepted decision |
| --- | --- |
| Q79 — Simulator relationships | Use one conceptual rainfall/storage/drainage response per location, with shared rainfall but explicitly different assumed response parameters. Do not invent direct water exchange between actual road sections; more complex hydraulic/pump/tidal links require separate evidence or an explicitly scoped sensitivity experiment. |
| Q80 — Rainfall timing | For baseline generation, divide archived hourly rainfall uniformly into synthetic minute forcing while preserving totals. Predictor receives only completed-hour information under a declared retrospective replay-availability rule. Never expose current-hour allocated rain or future totals as observed inputs. |
| Q81 — Forecast validity | Require nonnegative outputs; build neural quantiles in ordered form. Clip negative linear point forecasts to zero under a recorded rule; baselines remain point forecasts. Missing/invalid forecasts remain unavailable, not zero. |

The [protocol-options source audit](../../research/BANTAYBAHA_EXPERIMENT_PROTOCOL_OPTIONS.md), checked 12 November 2026, supports these as explicit research design choices. It distinguishes actual ERA5 publication delay from the proposed retrospective replay release rule and notes that ordered outputs do not establish calibration. Q79–Q81 are now accepted; missing-input rules, warning-event matching, and the detailed bounded validation plan remain next decisions.


### Q79–Q81 accepted — 12 November 2026

- **Q79:** Shared archived rainfall drives two separate documented location responses. Use conceptual storage/drainage per road; no invented direct inter-road water exchange in the baseline. Pump/tide/network effects are not treated as measured; any later links or sensitivity extension require their own evidence/explicit specification.
- **Q80:** Uniformly allocate each hourly total across its 60 synthetic generator minutes. Predictors receive completed-hour totals only under the stated retrospective replay release rule. Future totals and allocated current-hour rain never become observable features. Retrospective reanalysis publication delay remains separate from the simulated availability rule.
- **Q81:** Nonnegative forecasts, neural quantiles ordered by construction, negative linear point forecasts clipped to zero before display/scoring, and no fabricated baseline intervals. Invalid/missing forecasts remain unavailable; valid shape does not imply accuracy or calibration.

The [research-protocol planning note](../specifications/RESEARCH_PROTOCOL.md) records accepted choices and the next missing-input/evaluation/tuning proposals. Numerical simulator/filter/model settings, event inventory and actual results are not invented by these decisions.


### Q82–Q84 accepted — 12 November 2026

- **Q82:** Bounded causal carry-forward for at most two missing minutes, missingness/age features, and an initial 90% genuine-validity gate over each method's required history. Baselines keep their own history requirements. Disclose forecast availability on all opportunities and accuracy on the common issued subset; unavailable never becomes zero depth/error. Tightening quality limits through declared validation is permitted; loosening requires a recorded protocol decision.
- **Q83:** Separate target-time CSI from advance-event matching. Advance credit requires issue before onset and a predicted target inside that flood episode. Consolidate repeated positives, one-to-one match warnings/events, and report lead time together with misses, false alarms, ongoing/censored episodes and unavailability. Eligible events missed during unavailability remain misses. The research-protocol note records the deterministic matching specification to verify.
- **Q84:** Inventory and runtime pilot precede a finite documented validation search. Select filter/linear settings by validation MAE and GRU settings by validation quantile loss. Freeze full final configuration before protected-test evaluation. Counts/splits, candidate budgets, concrete settings and replication are acquisition/pilot-dependent tasks, not guessed results.

Remaining broad planning branches: interface/screens/language, local packaging and deployment acceptance, verification/backup/artifact handoff, milestone priorities/resources, and final shared-understanding review. Exact road/source acquisition and pilot-derived experimental settings remain explicit implementation-stage evidence gates.

### Q85–Q87 accepted — interface choices

The [application and delivery planning note](../specifications/APPLICATION_AND_DELIVERY.md) consolidates accepted interface/architecture/delivery decisions through Q90 and clearly marks subsequent proposals. No application or packaging configuration is created by that note.

| Question | Accepted decision |
| --- | --- |
| Q85 — Public workflow | Map-first responsive homepage with a road list fallback; selecting a section opens current estimate, history, four horizons, provenance/freshness and published observations. Sign-in is requested when starting a report action. |
| Q86 — Workspaces | One application with My Reports for Reporters, a Researcher workspace for saved-run controls/inspection/exports, and an Administrator workspace for review/accounts/audit. Menus follow assigned roles; backend permissions remain authoritative. Training/evaluation still use documented commands. |
| Q87 — Interface language | English initial UI with plain labels and cm units; clearly distinguish simulation time, forecast issue/target time, and real account/audit time. Filipino translation is a separate addition if requested. |


### Q85–Q87 accepted and execution hold — 12 November 2026

- **Q85:** Responsive map-first homepage with road-list fallback. Selecting a section opens current estimate/history, four horizons, method/provenance/freshness and published test observations. Request sign-in when a report action requires it.
- **Q86:** One application with My Reports, Researcher workspace (saved-run controls/inspection/exports), and Administrator workspace (review/accounts/audit), visible according to explicit assigned roles. Backend authorization remains authoritative. Training and batch evaluation remain documented commands.
- **Q87:** English first, plain labels, centimetres, and explicit simulation/forecast/account-audit time distinctions. Simulation status stays visible. Filipino translation is a separate future scope choice.

The user expressly requires a later verification series before execution. This supersedes any earlier wording that might suggest implementation could start immediately after the interview/shared-understanding check. Continue planning and read-only/source verification only; do not create the application/repository or deploy automatically.

### Q88–Q90 — original proposals, accepted in the following record

| Question | Proposed decision |
| --- | --- |
| Q88 — Structure | One repository and one application backend with clear modules. Reuse a shared Python processing/forecast core in API/replay and offline research commands, with documented API/data contracts. No additional distributed services required for current scope. |
| Q89 — Local setup | Container-based local application + PostgreSQL with persistent local data, a documented startup path and native/manual alternative. Initial dependency/artifact downloads are separate from normal local operation. Basemap availability is not promised offline; retain road-list fallback. |
| Q90 — Online model fit | Require actual GRU inference locally for the final system. Test online inference against free-instance limits later; if it does not fit, the online replay may serve clearly labelled saved forecasts with original issue/model/run identity, while local live inference remains demonstrable. No paid upgrade is automatic. |

### Q88–Q90 accepted — 12 November 2026

- **Q88:** One repository and one backend with clear internal modules; shared Python processing core for replay/API and research commands, with documented contracts before coding.
- **Q89:** Docker Compose local application/PostgreSQL package with persistent volume and documented native/manual alternative. Actual machine prerequisites remain unverified. Initial downloads are separate from ordinary local operation; the standard basemap is not promised offline.
- **Q90:** Actual trained-GRU inference is required locally for the completed system. If measured free-host constraints prevent online inference, permit clearly labelled saved forecasts tied to their original scenario/model/run/issue/target identity. No claim of newly computed online predictions and no automatic paid upgrade. The earlier connected-core milestone remains distinct from the completed research system.

The user's acceptance is of planning decisions only. The separate verification series and subsequent user instructions still precede implementation.

### Q91–Q93 — original proposals, accepted in the following record

| Question | Proposed decision |
| --- | --- |
| Q91 — Research artifact handoff | Public source/docs/small synthetic fixtures/manifests; bulky data/model artifacts separately identified with checksums, provenance and retrieval instructions. Respect source redistribution terms. No actual accounts/reports, credentials or private backups in public bundles. |
| Q92 — Backup and restore | Private backups after each working day and before presentation/migrations; rolling seven calendar days, encrypted when containing account/report information. Later isolated restore verification must preserve run/report/role continuity, revoke sessions and reapply deletions/retention before access. |
| Q93 — Milestone priority | Connected local core and Chapters 1–3 first; rehearse and preserve recovery before optional hosting. Complete trained local GRU and research comparisons for the completed-system milestone unless required earlier by the instructor. No invented dated schedule or certified percentage. |

### Q91–Q93 accepted and GitHub privacy required — 12 November 2026

- **Q91:** Public source/docs/small synthetic fixtures/manifests; separately managed large data/model artifacts with checksums, provenance and retrieval instructions, subject to redistribution terms. Private application state and secrets never enter public bundles.
- **Q92:** Private backups after each working day and before presentation/migrations, retained for a rolling seven calendar days; encrypt account/report backups. Later isolated restoration must preserve intended state, revoke sessions and reapply deletions/retention before access.
- **Q93:** Prioritize Chapters 1–3 and the working local connected core; rehearse and preserve recovery before optional hosting. Local GRU/research comparisons remain completed-system requirements unless the instructor requires them earlier. Exact dates, capacity and percentage rubric remain unverified.
- **Explicit user addition:** Plan `.gitignore` and complementary safeguards for private information before eventual public GitHub use. The [GitHub safety plan](../specifications/GITHUB_SAFETY.md) records private-file exclusions, sanitized configuration/examples, pre-publication checks and safe fork contributions. No repository/configuration is created now; the implementation hold remains.

### Q94–Q96 — original proposals, accepted in the following record

| Question | Proposed decision |
| --- | --- |
| Q94 — Delivery acceptance | Require traceable working workflows, permission denials, failure/recovery checks and reproducible research evidence, with separate local/hosted acceptance. Plan those checks now; execute only later. |
| Q95 — Verification sequence | After grilling, review scope/instructor alignment; sources/protocol; architecture/contracts/privacy; machine/hosting/workload feasibility; and manuscript/acceptance consistency. Resolve findings before later implementation authorization. |
| Q96 — Unresolved evidence | Keep missing due date/rubric, GRU timing, software-only amendment, team capacity, exact road sections and source access as named verification gates. No invented schedule, approval, coordinates or percentage score. |


### Q94–Q96 accepted — consolidation, 12 November 2026

- **Q94:** Delivery is judged through traceable connected workflows, permission denials, persistence/recovery and failure checks. Completed-system acceptance additionally requires actual local GRU inference and reproducible comparisons; hosted acceptance is separate. Plan these checks now and execute them later.
- **Q95:** After the interview, the separate verification sequence covers scope/instructor requirements; road/source evidence and protocol; architecture/contracts/security/GitHub privacy; actual machine/hosting/workload feasibility; and manuscript/acceptance consistency. Each round produces findings/corrections. Neither reviews nor implementation start automatically.
- **Q96:** Preserve missing deadline/rubric, software-only amendment approval, GRU timing, team capacity, road sections and source access as explicit verification gates. No invented approval, dated workload, coordinates or percentage score.

The user also requested clean document organization under BantayBaha, with only necessary plans and decisions in the dedicated directory. This authorizes organizing documentation and repairing its links, not application setup. A consolidated current system plan and index are being prepared for Q97, the final shared-understanding confirmation. The execution hold remains in force after that confirmation.

### Documentation consolidation completed; Q97 awaiting answer

The current plan is consolidated in [SYSTEM_PLAN.md](../SYSTEM_PLAN.md), with the [planning index](../README.md) explaining the specifications, decision history and academic preparation documents. Supporting research, the manuscript, the learning guide and superseded review/pitch files remain outside the active planning directory. No document was deleted and no application/configuration was created.

**Q97 recommendation:** Confirm that the consolidated documents represent the intended software-only system and accepted decisions, with the listed evidence gates unresolved. This ends the current interview only. Wait for the user's direction to begin the separate verification series, and retain the hold on implementation until later authorization. This confirmation has not yet been received.


### Q97 confirmed; plain-language full plan requested — 12 November 2026

The user answered yes to the final shared-understanding question. The whole-system interview is complete, with the explicit evidence gates retained. This confirms the planned system; it does not begin the separate verification series or authorize implementation.

The user then requested one standalone Markdown document called full plan, explaining the problem, solution, features, concepts, development approach and stack in accessible language so they can understand it and propose revisions. [FULL_PLAN.md](../FULL_PLAN.md) provides that explanation without changing accepted scope or claiming completed capabilities.
