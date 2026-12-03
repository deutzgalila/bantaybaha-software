# BantayBaha: research-protocol planning

**Updated:** 12 November 2026. **Status:** Q79–Q84 accepted as planning requirements. Numerical settings/counts that depend on acquisition and the runtime pilot remain explicit pre-test tasks. This is not a frozen experiment protocol, acquired dataset, trained model, or set of results. The development brief owns current decisions.

**Execution hold (12 November 2026):** The user requires later verification after grilling. Do not execute data generation, training, runtime pilots or final experiments merely because their procedure is accepted in the plan.

## Accepted foundations

- Two proposed Marulas road sections; actual endpoints, coordinates and drainage evidence still require verification.
- Separate conceptual rainfall/storage/drainage responses with shared archived forcing. No baseline direct inter-road flow (Q79).
- Uniform synthetic minute allocation preserving each hourly rainfall total. Predictor access is limited to completed-hour totals under a declared retrospective replay release rule (Q80).
- Underlying simulated depth supplies training/evaluation targets, never observable predictor inputs. Retain separate imperfect observations, raw/filtered values, quality and timing metadata.
- Nonnegative predictions; neural quantiles ordered by construction; negative linear point extrapolations clipped to zero before scoring/display. Missing/invalid forecasts stay unavailable (Q81).
- Causal median then exponential smoothing; persistence, recent linear extrapolation and joint Quantile-GRU; four horizons and three quantiles; single-/multi-location and rainfall-input comparisons.
- One-minute observations, five-minute issues, two-hour recent history. Three missed observation intervals indicate stale input; two missed forecast updates indicate a stale retained forecast. These are configurable development assumptions.
- Event-grouped splits with related/overlapping storms and their variants kept together. Inventory determines storm counts and allocations. Training-only fitted preprocessing, validation selection, protected test groups, honest negative results.
- Four presentation presets are demonstration cases, not four independent storms. Real public reports are not forecast-model training labels or a human-participant study.

## Q82 accepted: bounded missing-input handling

Accepted policy: tolerate only short gaps through causal carry-forward of the last valid processed value, retaining a missingness mask and age. Initial development limits are two missing one-minute slots and at least 90% actual valid observations over the method's required history. These are accepted configurable development defaults, not empirically justified operational limits; validate and freeze them before testing. The initial search may tighten the two-minute gap cap or 90% completeness floor; relaxing them requires a recorded protocol decision consistent with stale-input rules.

For a complete GRU input, require the declared two-hour chronological window at every required location. Do not bridge longer gaps or fill any remaining hole with reference depth, future values or zero. If the required input cannot be formed, record the forecast as unavailable. Filled slots remain marked missing/imputed and never refresh the last genuine observation timestamp. A retained historical forecast keeps its original issue time and freshness state.

Baselines retain their own declared input requirements: persistence needs a usable latest estimate; linear extrapolation needs its selected fit window and sufficient valid points. Do not artificially require persistence to have the GRU's full two-hour input. Declare an evaluation warmup and common issue grid; report each method's availability on all expected opportunities and accuracy on a disclosed common issued subset. A forecast failing its own gate is unavailable, never a dry reading or zero error.

The concrete median-window initialization, gap-state reset, exact interval endpoints, linear minimum points, and fitted normalization belong in the pre-experiment configuration and verification. The agreed procedure, not test performance, must determine them.

## Q83 accepted: point classification plus advance-event matching

Keep target-time threshold classification separate from event-warning evaluation. For each location/horizon and threshold (`depth >= 15 cm`, `depth > 40 cm`), compute issued forecast/reference classifications at matched target times, with opportunity/unavailability counts alongside CSI. A zero CSI denominator is undefined.

Define a reference event as a maximal contiguous minute-level threshold-exceedance episode, separately for each location/threshold. Treat an episode already in progress at analysis eligibility start as left-censored, disclose it, and exclude it from claims of advance detection. Declare context/warmup and target-tail coverage before evaluation; missing future reference data is an exclusion with a reason, not a correct negative.

For each fixed horizon, consolidate consecutive positive forecast issues into a warning episode; a negative or unavailable issue breaks that sequence. A warning episode can match a reference episode only if it contains a forecast issued before onset, whose target lies inside that same reference episode. This avoids crediting an incorrect target-time prediction merely because a shorter flood occurred somewhere inside its horizon.

Match reference events in onset order, with each warning and reference episode matched at most once. Among eligible unmatched warnings choose the earliest qualifying member issue time, using a deterministic tie rule. Lead time is onset minus that qualifying issue time. Count unmatched advance warnings as false alarms and unmatched eligible reference events as misses, including events missed during forecast unavailability. Signals first issued during an ongoing reference event describe ongoing conditions and are reported separately, not credited as advance warning. Preserve missing counts and matched-case denominators; do not silently discard failures.

This is the accepted project matching policy, not a universal warning standard or actual public-alert service. Its exact event/issue grids, tie rules, censor handling and rearming behavior must be frozen and verified with hand-checkable cases before the protected test evaluation.

## Q84 accepted: finite validation and protocol freeze

After inspecting the archived event inventory and a small runtime pilot, predeclare a finite candidate set and compute budget for filters, the linear fit window, missing-input limits and a small GRU. Select filters/linear settings with declared validation MAE and GRU configurations with declared validation quantile loss; retain the separately agreed MAE/RMSE comparisons for final reporting. Define aggregation weights before comparisons, retain event/location/horizon results, and disclose seed variability within the recorded budget.

Fit learned normalization only on training data; specify a target representation compatible with the nonnegative output head. Keep ablation inputs, opportunity grids and training-selection procedures explicit. Simulator parameter/fault families are part of the protocol, not adjustments made in response to test rankings.

Publish/freeze the final manifest and configuration before final test evaluation: distinct event groups and allocations, simulator assumptions/seeds, source timing, filters/gap policy, baselines, features, architecture/head, optimizer/stopping rule, repeated-run budget, metrics/matching and aggregation. Exact empirical settings and counts remain acquisition/pilot-dependent tasks under this process; no unsupported sample minimum, split ratio, architecture size or accuracy target is imposed here. Any subsequent change creates a documented amended protocol and must disclose prior exposure to test results.

## Sources and next gates

The [fresh protocol source audit](../../research/BANTAYBAHA_EXPERIMENT_PROTOCOL_OPTIONS.md) and [methods source pack](../../research/BANTAYBAHA_FORECASTING_AND_METHODS.md) support the underlying time-availability, mass-balance, scoring and grouping principles. Numerical defaults and matching choices above are accepted project settings, not values validated by those sources.

Still needed: verified section metadata; archived rainfall input; inspected event inventory; source/assumption manifests; runtime pilot; final configuration review and meaningful causal/numerical/evaluation checks. No training or final test evaluation starts merely because this planning note exists.


## Q82–Q84 decision record — 12 November 2026

The user accepted all three interactive recommendations. Causal filling is bounded at two missing minutes, with validity masks/age and an initial 90% actual-validity gate over required history. Baselines use their own declared input needs. Report both all-opportunity availability and the disclosed common-case accuracy subset. Missingness never becomes observed zero or zero error.

Target-time CSI and one-to-one advance-event matching remain separate. Credit advance warnings only before onset with a matching target inside the reference episode; consolidate positives and disclose ongoing/censored events, misses, false alarms and unavailability. Events missed during unavailable forecasting still count as missed among eligible reference events.

After inventory and runtime evidence, use a finite declared validation search: MAE for filters/linear settings, quantile loss for GRU selection. Fix splits before fitting, learned transformations within training only, and freeze final settings/metrics/matching before protected-test comparison. No event count, split percentage, model size, achieved score or completed experiment is asserted here.
