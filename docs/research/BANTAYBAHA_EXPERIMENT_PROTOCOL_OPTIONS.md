# BantayBaha experiment protocol options

**Audited:** 12 November 2026. **Status:** Q79–Q81 recommendations are now accepted; this note is source evidence, not a frozen complete protocol or an implementation. Later missing-input, event-matching and search details remain pending. Read with the [current brief](../planning/decisions/PROJECT_BRIEF.md) and [methods source pack](BANTAYBAHA_FORECASTING_AND_METHODS.md). Official sources below were freshly inspected; no rainfall dataset was downloaded or model trained.

Accepted scope includes software-only simulated-depth evaluation in Marulas, two target road sections with endpoints unverified, one-minute simulation, five-minute forecast issues, two-hour history, and 15/30/45/60-minute horizons. Quantile-GRU outputs q0.10/q0.50/q0.90; persistence and recent-window linear extrapolation are baselines. Four demonstration presets are not four independent storms. Start/restart/rewind creates a new run; pause/resume retains it. No verified field-depth training archive exists in the project evidence.

## Q79: Separate conceptual reservoirs

**Recommend:** Give each location its own rain-to-storage response, sharing archived rainfall but using separately declared drainage/storage assumptions. Do not add inter-road flow or claim hydraulic connectivity without evidence. Common forcing can create correlated series without physical transfer.

EPA SWMM's hydrology reference describes subcatchment nonlinear reservoirs and conservation of mass, with precipitation, losses, storage and outflow (Chapter 3, §§3.1–3.2). This supports conceptual background; it does not validate this project's road representation or establish its parameters. [EPA reference manual](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P100NYRA.TXT).

The implementation specification must subsequently define units, initial conditions, effective rainfall-to-road conversion, outflow, nonnegative storage and numerical update ordering. Limit drainage by available water rather than silently destroying mass through clipping. Pump/drainage regime variants are assumed sensitivity cases, not actual station capacities, catchments or commissioning states. This simplified generator omits potentially important river, backwater and drainage-network processes; distinguish assumption sensitivity from real-world validation.

## Q80: Hourly rain, minute generator, causal replay

**Verified:** Open-Meteo defines `rain` as liquid precipitation and `precipitation` as total precipitation; both are preceding-hour sums in millimetres. Its source table currently lists ERA5 as hourly, approximately 25 km, updated daily with five days' delay. Explicitly select ERA5 and archive variable, returned grid metadata, timezone, timestamps and response. [Historical API, source table and hourly definitions](https://open-meteo.com/en/docs/historical-weather-api).

**Recommend:** For an hourly amount R ending at T, distribute R/60 mm to each of the sixty generator minute intervals ending in that hour. Verify that their sum is R. This is synthetic uniform allocation, not observed minute rainfall. Preserve a single interval convention across timezone conversion and forecasts.

At issue time t, expose only amounts whose hour has completed, under an explicitly artificial retrospective release rule. For example, at 09:30 the hour ending 10:00 is unavailable; release it only after completion/processing at 10:00. State the processing order at equal timestamps. Holding the latest completed-hour amount is a lagged feature, not current-minute rain. Full future totals may drive the offline generator, but neither those totals nor their allocated current-hour minute series enter predictor features. This replay convention does not reproduce ERA5's actual publication delay or establish live-feed feasibility.

## Q81: Nonnegative, ordered forecasts

**Recommend:** Enforce the physical output domain for every method. Clip negative baseline point extrapolations to zero before scoring and display; log this rule. Preserve missing/invalid states separately.

For each location/horizon, a proposed neural head is q10=g(a), q50=q10+g(b), q90=q50+g(c), where g is nonnegative. PyTorch documents Softplus as a positive-output transform. Cumulative increments then enforce ordering algebraically; this is our construction, not a library-provided quantile guarantee. [PyTorch Softplus](https://docs.pytorch.org/docs/2.15/generated/torch.nn.Softplus.html).

Softplus cannot express exact zero mathematically; a zero-capable alternative has different optimization behaviour. Choose and document that tradeoff before implementation. Check finite outputs and ordering numerically. Ordering does not establish calibration. Score quantiles and the nominal 80% interval, including coverage and width; baseline points receive no invented intervals. FPP explains quantile scoring and its optional factor of two. [FPP3, §5.9](https://otexts.com/fpp3/toolbox.html#evaluating-distributional-forecast-accuracy).

## Later missing-input and warning decisions

**Missing inputs:** Compare strict abstention against bounded causal forward-fill with validity masks and age-since-observation. Reject invalid readings before filtering; never backfill from future observations or substitute simulated reference depth. Set maximum gap, initialization, history completeness and stale rules through declared validation choices, consistent with accepted stale limits. A mask does not make an arbitrarily old value usable. Publish issued/unavailable counts and common-case comparisons alongside availability on all opportunities. This operational recommendation applies the prediction-time information principle; scikit-learn requires training-only fitting of learned preprocessing. [Leakage guidance](https://scikit-learn.org/stable/common_pitfalls.html#data-leakage).

**Warnings:** Use separate cumulative thresholds d≥15 cm and d>40 cm, GRU median/baseline point outputs, and simulated reference depths. A defensible candidate defines reference events as maximal contiguous exceedance episodes, separately per location/threshold. Episodes already underway at replay/history eligibility start are left-censored and cannot demonstrate advance warning.

Freeze a horizon-specific matching rule before testing: only issues before onset can earn positive lead; specify the permitted onset window and whether target-time exceedance must also hold. Consolidate repeated positives into warning episodes, match each warning/event at most once, and count unmatched warnings and events. Predictions first issued during flooding describe ongoing conditions. Specify recovery/rearming and unavailable-forecast treatment; do not choose them after viewing test performance. Report event lead only for matched advance warnings together with misses, false alarms and denominators. Keep target-time CSI distinct from event matching; undefined denominators remain undefined.

## Later bounded validation plan

Inventory underlying rain episodes before selecting counts or allocations. Group overlapping/reused episodes and all their location, noise, seed and drainage variants together; windows are not independent storms. Preserve a final untouched group holdout. Group separation and time-respecting evaluation address different generalization questions. [scikit-learn, grouped and time-series validation](https://scikit-learn.org/stable/modules/cross_validation.html).

Declare a finite search budget for filter settings, linear window, missing-input policy and a small GRU candidate set; select a primary validation objective and aggregation rule beforehand. Fit preprocessing within training partitions. Retain depth-only/rainfall and single-/multi-location comparisons. Freeze choices before final evaluation. Storm counts, split ratios, model size, parameter ranges, replication and significance procedures remain decisions requiring inventory and compute evidence; these sources supply no justified project-specific numbers.
