# BantayBaha forecasting, simulation, evaluation, and methodology source pack

**Inspected:** 10 November 2026. **Purpose:** Bounded evidence for the actual Chapters 1–3 manuscript, following the accepted Q1–Q41 brief. This is a research note, not manuscript prose, a completed experimental protocol, or a literature-exhaustiveness claim.

Read together with [the development brief](../planning/decisions/PROJECT_BRIEF.md), [the chapter-writing plan](../planning/academic/CHAPTER_WRITING_PLAN.md), and [its methodological review](../BANTAYBAHA_CHAPTERS_1_TO_3_REVIEW.md). Project scope remains one unspecified barangay, `[STUDY_BARANGAY]`, with 2–3 proposed simulated monitoring locations. No rainfall dataset was acquired, no forecast model was trained, and no result was established in this investigation. Accessing papers and documentation does not constitute acquisition of the study dataset.

## Source register

The twelve numbered entries below are the bounded source set. Alternate full-text and metadata links identify the same work, not additional empirical studies. References are APA 7-ready working records; dynamic documentation uses retrieval dates. “Application/inference” explicitly denotes a recommendation for BantayBaha rather than a finding of the cited authors.

### F01 — Original gated recurrent unit

**Reference:** Cho, K., van Merriënboer, B., Gulcehre, C., Bahdanau, D., Bougares, F., Schwenk, H., & Bengio, Y. (2014). Learning phrase representations using RNN encoder–decoder for statistical machine translation. In *Proceedings of the 2014 Conference on Empirical Methods in Natural Language Processing (EMNLP)* (pp. 1724–1734). Association for Computational Linguistics. https://doi.org/10.3115/v1/D14-1179

**Verified support/locator:** Section 2.3, printed pp. 1726–1727, equations (5)–(8), introduces reset and update gates and a gated candidate-state update. A single sigmoid recurrence is not this unit. Its empirical task is English–French phrase-based machine translation, evaluated using BLEU, not flood forecasting. [Publisher metadata and full text](https://aclanthology.org/D14-1179/).

**Application/inference:** Cite for the recurrent mechanism; independently define the proposed joint location inputs, four horizons, quantile head, and training objective. This source establishes neither hydraulic relationships nor BantayBaha forecast skill.

**Access:** Open publisher PDF inspected; no paywall. PDF page index 2 corresponds to printed p. 1726.

### F02 — PyTorch GRU implementation convention

**Reference:** PyTorch. (n.d.). *GRU*. In *PyTorch documentation*. Retrieved November 10, 2026, from https://docs.pytorch.org/docs/2.15/generated/torch.nn.GRU.html

**Verified support/locator:** “GRU” equations and the note beginning “The calculation of new gate” document reset/update/candidate states and an intentional implementation difference. PyTorch applies the reset gate **after** the recurrent affine transformation; the original formulation gates the previous hidden state **before** its recurrent matrix multiplication. [Official versioned documentation](https://docs.pytorch.org/docs/2.15/generated/torch.nn.GRU.html).

For PyTorch's convention:

\[
n_t=\tanh(W_{in}x_t+b_{in}+r_t\odot(W_{hn}h_{t-1}+b_{hn})),\qquad
h_t=(1-z_t)\odot n_t+z_t\odot h_{t-1}.
\]

**Application/inference:** If manuscript equations describe eventual `torch.nn.GRU` code, use its documented convention, alongside F01 for origin. Do not suggest the equation above defines a quantile prediction head.

**Access:** Stable URL redirected to version 2.15 during inspection; versioned page successfully read. This is the documentation retrieved, not evidence that PyTorch 2.15 is installed in this project. Recheck against the actual pinned implementation version.

### F03 — Original regression quantiles / asymmetric absolute loss

**Reference:** Koenker, R., & Bassett, G., Jr. (1978). Regression quantiles. *Econometrica, 46*(1), 33–50. https://doi.org/10.2307/1913643

**Verified support/locator:** Section 3, printed p. 38, defines sample and regression quantiles through minimization of asymmetrically weighted absolute residuals; the regression median is the half-quantile special case. This is foundational statistical theory for linear regression quantiles, not a GRU architecture or a flood experiment. [Original article PDF hosted by the University of Sydney](https://www.maths.usyd.edu.au/u/jchan/GLM/Koenker%26Bassett1978QuantileReg.pdf).

**Application/inference:** The proposed neural quantile head can minimize the corresponding loss with residual \(u=y-\hat q_\tau\):

\[
\rho_\tau(u)=u\bigl(\tau-\mathbf 1\{u<0\}\bigr).
\]

Average over declared quantiles, horizons, locations, and valid targets, with weights recorded. This extension to the proposed neural head is the study's design choice, not Koenker and Bassett's model.

**Access:** Sydney PDF text, including the p. 38 objective, inspected. An initially retrieved Berkeley scan exposed bibliographic pages but not useful article-body text; it was not used to verify the equation. No literal quotation from the paper is needed.

### F04 — Benchmarks, point errors, and probabilistic forecast evaluation

**Reference:** Hyndman, R. J., & Athanasopoulos, G. (2021). *Forecasting: Principles and practice* (3rd ed.). OTexts. https://otexts.com/fpp3/

**Verified support/locators:** Chapter 5, §5.2 (naïve/drift benchmarks); §5.8 “Scale-dependent errors” (MAE/RMSE, median/mean); §5.9 (quantile and Winkler scores). [Inspected chapter](https://otexts.com/fpp3/toolbox.html).

**Application/inference:** Persistence corresponds to naïve forecasting. Define the proposed fitted recent-window trend separately from textbook drift. Assess interval width alongside coverage; specify the optional factor-of-two quantile-score convention.

**Access:** Free author-maintained textbook, not a flood experiment. [Preface](https://otexts.com/fpp3/preface.html) recommends the 2021 citation. Online version inspected November 10, 2026.

### F05 — Empirical water-level comparison involving GRU

**Reference:** Cho, M., Kim, C., Jung, K., & Jung, H. (2022). Water level prediction model applying a long short-term memory (LSTM)–gated recurrent unit (GRU) method for flood prediction. *Water, 14*(14), Article 2221. https://doi.org/10.3390/w14142221

**Verified task/data/locators:** §§2.1–2.2, 3.3–4: observed Yeojubo upstream/downstream levels, Korea, with AWS/ASOS weather; hourly data, October 2013–June 2022; 20-hour input predicts the next hour. Compares LSTM, GRU, and hybrid using MSE, NSE, MAE, and peak error. Reports 75% training/validation and 25% test. [Full article](https://www.mdpi.com/2073-4441/14/14/2221).

**Finding/limits:** §§4.2, 6: hybrid/ASOS performs best among nine cases (NSE 0.942); standalone GRU is weaker. River levels differ from road-relative depth and quantile forecasts. Its scores cannot substantiate BantayBaha performance.

**Access:** Publisher full HTML inspected; data-availability statement says “Not applicable.” Dataset not acquired. Resolve reported error-scale conventions before quoting numerical MAE/MSE as centimetre errors.

### F06 — Conceptual rainfall–storage–runoff modeling

**Reference:** Rossman, L. A., & Huber, W. C. (2016). *Storm Water Management Model reference manual: Volume I—Hydrology (revised)* (EPA/600/R-15/162A). U.S. Environmental Protection Agency. https://nepis.epa.gov/Exe/ZyPDF.cgi?Dockey=P100NYRA.PDF

**Verified support/locator:** Chapter 3, §§3.1–3.2, printed pp. 51–53, represents surface runoff using a nonlinear reservoir, precipitation inputs, infiltration/evaporation losses, depression storage, and outflow. Equation (3-1) expresses conservation of mass. §§3.5 and 3.8 discuss time steps and parameter estimation. [Official searchable full text](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P100NYRA.TXT).

**Application/inference:** Use conservation and explicit storage/drainage assumptions to motivate a simplified generator. Cite this as conceptual background, not as evidence that BantayBaha implements SWMM or is a calibrated hydrodynamic model. A generator with assumed drainage or coupling parameters does not establish their values for `[STUDY_BARANGAY]`. Real rainfall driving generated depth does not make that depth field ground truth.

**Access:** EPA full text inspected; OCR damages some equations, so verify the PDF visually before transcribing detailed SWMM equations. The source is a technical modeling reference, not empirical validation of the proposed simulator. No SWMM implementation is required by this note.

### F07 — Leakage and fitted preprocessing

**Reference:** The scikit-learn developers. (n.d.-a). *Common pitfalls and recommended practices*. In *scikit-learn documentation*. Retrieved November 10, 2026, from https://scikit-learn.org/stable/common_pitfalls.html

**Verified support/locator:** §12.2 “Data leakage,” including §12.2.1, defines leakage through prediction-time information availability and instructs fitting transformations on training data, applying those fitted transforms to test data, and avoiding test-set model choices. [Official guidance](https://scikit-learn.org/stable/common_pitfalls.html#data-leakage).

**Application/inference:** Underlying simulated depth may supply training labels/evaluation references, while observable noisy histories supply input features. Exclude future rain, future observations, centered filters, future-informed interpolation, latent generator state, and complete-event normalization from features. A causal trailing median and forward exponential smoother are compatible with that boundary only when their state initialization and missing-data treatment also respect issue time. This is an application of the leakage principle, not a hydrology procedure prescribed by scikit-learn.

**Access:** Official full HTML inspected; current page reported documentation version 1.9.1. No claim that this dependency is installed or required. The source does not validate the chosen filter settings.

### F08 — Grouped and temporal evaluation

**Reference:** The scikit-learn developers. (n.d.-b). *Cross-validation: Evaluating estimator performance*. In *scikit-learn documentation*. Retrieved November 10, 2026, from https://scikit-learn.org/stable/modules/cross_validation.html

**Verified support/locators:** §3.1.2.4 discusses dependent grouped samples and separation of groups; §3.1.2.6 explains temporal autocorrelation and why ordinary shuffled cross-validation is unsuitable for time-series generalization. [Official guidance](https://scikit-learn.org/stable/modules/cross_validation.html).

**Application/inference:** Group all variants/windows derived from the same storm, including overlapping/reused rainfall episodes, into one partition. Report distinct underlying storms separately from generated scenarios and forecast instances. A storm holdout addresses unseen storm groups; it is not automatically a chronological future-storm test. Seeds and sliding windows do not create independent storm evidence. Choose allocations after inventorying events; no minimum storm count or percentage is supplied by this source. Any interval or significance procedure must account for within-event dependence.

**Access:** Official full HTML inspected; no dataset obtained. Domain-specific grouping recommendations are methodological inferences. Group-aware splitting does not itself establish that simulator families represent real hydrology.

### F09 — ERA5 through Open-Meteo: variable meaning and availability

**Reference:** Open-Meteo. (n.d.). *Historical weather API*. Retrieved November 10, 2026, from https://open-meteo.com/en/docs/historical-weather-api

**Verified support/locators:** “Reanalysis models” states default Best Match combines products. “Data Sources” table lists ERA5 as global, 0.25° (approximately 25 km), hourly, 1940–present, updated daily with five days' delay. “Hourly Parameter Definition” labels `precipitation` and `rain` as preceding-hour sums in millimetres; the former includes snow, the latter liquid precipitation. API parameter/response sections document timezone and returned location metadata. [Provider documentation](https://open-meteo.com/en/docs/historical-weather-api).

**Application/inference:** Explicitly select ERA5; record variable, accumulation boundaries, units, timezone, returned grid/location, retrieval date, and saved response. An accumulation labelled 10:00 covers the preceding hour; it cannot be exposed to a 09:30 predictor as observed rainfall. The complete rainfall series can drive the offline generator while predictor inputs obey a separately declared release rule. Generated minute-level variation is synthetic. Retrospective ERA5 forcing is not an equivalent live rainfall feed.

**Access:** Documentation inspected; no API event request/download performed. Availability figures describe this provider's product and may change; do not conflate them with all ECMWF dissemination schedules.

### F10 — Original six-activity DSRM

**Reference:** Peffers, K., Tuunanen, T., Rothenberger, M. A., & Chatterjee, S. (2007). A design science research methodology for information systems research. *Journal of Management Information Systems, 24*(3), 45–77. https://doi.org/10.2753/MIS0742-1222240302

**Verified support/locators:** Printed pp. 52–56 and Figure 1 define problem identification/motivation, solution objectives, design/development, demonstration, evaluation, and communication. Demonstration may use simulation; evaluation measures performance against objectives; iteration and alternative entry points are allowed. [Original full text hosted by coauthor](https://scholar.cgu.edu/samir-chatterjee/wp-content/uploads/sites/6/2013/07/jmis-article.pdf).

**Application/inference:** Map the software artifact and proposed controlled forecasting experiments to those activities. A working replay demonstrates use; it does not replace comparative evaluation. DSRM is distinct from iterative software development and is not an OLFU chapter template or evidence that activities have already occurred.

**Access/metadata:** Full text inspected. [Journal's own record](https://www.jmis-web.org/articles/765) confirms **2007**, volume 24(3), pp. **45–77**. The issue spans winter 2007–2008; the PDF carries ©2008 and some repositories say 45–78. Use the journal's bibliographic record, not a repository's conflicting pagination or later online-upload date.

### F11 — Design-science evaluation foundation

**Reference:** Hevner, A. R., March, S. T., Park, J., & Ram, S. (2004). Design science in information systems research. *MIS Quarterly, 28*(1), 75–105. https://doi.org/10.2307/25148625

**Verified support/locators:** Figure 2, printed p. 80, connects environment, research, and knowledge base; Table 1, p. 83, presents seven guidelines; Guideline 3 and Table 2, pp. 85–86, cover evaluation, including simulation with artificial data and functional testing. Evaluation methods should match artifact and metrics. [Author-uploaded original full text](https://www.researchgate.net/publication/201168946_Design_Science_in_Information_Systems_Research).

**Application/inference:** Supports choosing measured simulation experiments plus functional software verification. It does not automatically require a survey or grant field validity. Explain what the artifact and experiment contribute without asserting a novel forecasting algorithm.

**Access:** JSTOR landing page did not expose article text to this tool. The original article's text was inspected in Alan Hevner's author-uploaded copy; the web platform adds unrelated recommendation/citation material after it. Metadata was also checked against the [journal issue record](https://www.jstor.org/stable/i25148619). Cite the article, not ResearchGate as its publisher.

### F12 — Original ConvLSTM: related work and contingency-table metrics

**Reference:** Shi, X., Chen, Z., Wang, H., Yeung, D.-Y., Wong, W.-K., & Woo, W.-C. (2015). Convolutional LSTM network: A machine learning approach for precipitation nowcasting. In C. Cortes, N. D. Lawrence, D. D. Lee, M. Sugiyama, & R. Garnett (Eds.), *Advances in neural information processing systems* (Vol. 28, pp. 802–810). Curran Associates. https://proceedings.neurips.cc/paper/2015/hash/07563a3fe3bbe7e3ba84431ad9d055af-Abstract.html

**Verified task/locator:** §4.2: Hong Kong radar, 2011–2013, 97 rainy days; six-minute frames; five inputs/fifteen predictions (90 minutes). ConvLSTM beats FC-LSTM/ROVER using rainfall-MSE, CSI, FAR, POD, and correlation. [Full text](https://arxiv.org/pdf/1506.04214).

**Limits/application:** Rainfall differs from road depth. Same-day dependence is acknowledged; do not copy its split. Related work only.

**Access:** Proceedings timed out; original arXiv text inspected (§4.2, PDF p. 7). Metadata confirmed by [authors' institution](https://cse.hkust.edu.hk/pg/research/projects/dyyeung/ml-hko/).

## Metric and protocol notes for the manuscript writer

These are definitions, derivations, or **project-specific methodological recommendations**, not new experimental results or externally mandated parameter choices.

| Risk | Defensible manuscript treatment |
| --- | --- |
| Nominal versus achieved coverage | For each location/horizon, nominal coverage is \(0.90-0.10=0.80\). Empirical coverage is the fraction of eligible issued intervals containing their reference targets. Report its denominator, width, and quantile-order failures. There is no automatic simultaneous 80% guarantee over all locations/horizons, parameter-confidence interpretation, or field calibration claim. Basis: F03–F04 plus the interval definition. |
| Point-forecast target | Compute MAE and RMSE using the same declared median predictions and reference depths; both have centimetre units. RMSE of a median remains a valid descriptive error, but the median is not inherently mean-squared-error optimal. Basis: F04. |
| Quantile-loss convention | For F03's \(\rho_\tau\), at \(\tau=.5\), loss equals half the absolute error. Some scoring texts multiply by two. Record the convention and averaging/weights; do not compare losses across conventions without conversion. |
| CSI | F12 §4.2 defines \(CSI=H/(H+M+F)\), where \(H\) is hits, \(M\) misses, and \(F\) false alarms. Correct negatives are excluded. Its \(F/(H+F)\) is a false-alarm **ratio**, despite its “rate” label; \(F/(F+CN)\) is a different quantity. Name and define the chosen statistic. |
| Zero denominators | If \(H+M+F=0\), CSI is undefined; record a declared NA/undefined handling rule and counts rather than automatically reporting perfect skill. This follows directly from the denominator. |
| Threshold versus category | The accepted thresholds are \(d\ge15\) cm and \(d>40\) cm, applied to median/point outputs. The 15–40 cm exclusive display category is not the same as cumulative ≥15 cm exceedance. These are project decisions, not thresholds established by these sources. |
| Forecast opportunities | Predeclare the issue-time/location/horizon opportunities, minimum history, valid-reference requirements, and abstention rules. Report eligible, issued, unavailable, and excluded counts/reasons by method. Compare common issued cases and disclose how that subset differs from all opportunities. This is a fairness/denominator recommendation derived from the agreed missing-state policy, not a universal scikit-learn rule. |
| Unavailable warnings | Specify separately whether unavailable forecasts count as warning misses, abstentions, or another reported state. Report affected opportunities/events. Never silently convert missing forecasts or reference depths to dry roads, zero errors, or correct negatives. No cited source chooses the policy for this study. |
| Event warning metrics | Distinguish per-issue contingency scores from matched-event scores. Define actual threshold crossing, forecast trigger, matching tolerance, multiple warnings, already ongoing exceedances, misses, false alarms, and lead-time origin. Report missed events alongside lead time; a lead-time average only among successful detections hides misses. These are protocol recommendations. |
| Fair baseline attribution | Shared targets, issue/target times, causal preprocessing, and eligible cases are needed for a clear comparison. Persistence uses the latest usable filtered depth. Specify recent-window linear fitting and whether negative extrapolations are clipped. Tune its window on validation. Disclose that extra rain/locations can explain a difference; the agreed ablations help test their contribution. |
| Dependent examples | Keep storm families together before making windows. Any resampling uncertainty should preserve event dependence. Millions of windows from a few storms remain a small storm inventory. Basis: F08 applied to this domain. |
| Rainfall availability | Separate event time, accumulation time, acquisition/publication time, and replay clock. An assumed scenario-time release of completed hourly totals is an experimental convention; it does not assert actual live ERA5 access. Basis: F09 applied to the forecast boundary in F07. |
| Simulator truth | Reference depth is allowed as supervised label/evaluation truth; latent state and true depth are not observed input features. Full future rainfall may drive offline generation without appearing in model inputs. Maintain independent sensor-like noise/missingness products. This applies the accepted brief and F07; it is not a field-observation claim. |

## What this pack can and cannot justify

The sources justify a recurrent forecasting mechanism, quantile-loss objective, simple benchmarks, dependence-aware evaluation, weather-product interpretation, conceptual rainfall–storage modeling, and an artifact-centered research method. They do not establish the parameter values, sensor noise distributions, drainage rates, tidal relationships, or hydraulic links for `[STUDY_BARANGAY]`. Those remain measured/sourced quantities or explicitly assumed scenario settings.

For the eventual simulation specification, record units and nonnegative depth, rainfall disaggregation, storage/drainage/coupling equations and parameter ranges, numerical time step, seeds, boundary conditions, and all provenance. Test sensitivity to plausible scenario families without describing those assumed families as calibrated local hydrology. Filter experiments can measure improvement against underlying simulated depth; the same number is not a physical sensor-calibration result.

The empirical studies establish that relevant predictive work already exists. They do not demonstrate that BantayBaha will improve upon baselines. The defensible initial claim is a proposed, controlled comparison of forecasts on unseen simulated events, with negative or mixed findings permitted. There is no basis here for real-road forecast accuracy, safe vehicle passage, operational public-warning effectiveness, or a universal novelty claim.

Before freezing Chapter 3, settle the event manifest, independent storm count and allocation, simulator assumptions, observable feature timing, filter initialization/minimum history, linear-window choice procedure, quantile order handling, aggregation weights, forecast availability denominators, and warning-event matching. This note identifies the evidence and choices; it does not silently make them for the team.

## Manuscript technical/source check — 10 November 2026

**Artifact checked:** [Actual adviser-review manuscript](../BANTAYBAHA_PROPOSAL_CHAPTERS_1_TO_3_DRAFT.md), especially §§2.5–2.8 and Chapter 3, against F01–F12 above. This is a bounded technical review, not verification of the other local/community sources, institutional approval, implementation, or results. Q42–Q45 and the pure-software-first/conditional-tabletop direction were treated as accepted context; this review does not reopen them.

**Disposition:** No material factual or equation error found in this scope. The manuscript distinguishes proposed work, simulator labels, observed inputs, and field claims. The twelve corresponding reference records match the verified pack, including Peffers (2007), pp. 45–77, and the implementation-specific PyTorch citation. Statements about the empirical water-level comparison, original GRU, ConvLSTM, and DSRM remain within the inspected evidence.

The GRU equations in §3.6.2 match the inspected PyTorch convention. The pinball expression has the correct residual sign and omits the optional factor of two consistently. In §3.4, multiplying rainfall in mm/hour by contributing area and dividing by 1000 × 3600 gives m³/s; multiplying net flow by seconds gives volume, and 100V/A gives centimetres. The model is explicitly the researchers' proposed conceptual representation, not a purported SWMM transcription or calibrated local model. MAE/RMSE, nominal 80% versus achieved coverage, cumulative warning thresholds, and CSI are correctly distinguished. ERA5 interval/publication timing, storm grouping, missing forecasts, and test protection are addressed without claims of completed acquisition or evaluation.

Three small precision improvements would make the draft easier to implement and assess; none requires an instantiated experiment before adviser review:

| Location | Issue and actionable clarification | Status |
| --- | --- | --- |
| §3.4, storage update and following paragraph (draft lines 268–275) | State that each nonnegative transfer \(Q_{ij}\) is the **same** transfer leaving location i and entering j, and bound **combined** withdrawals by available volume. Otherwise individually clipped transfers can violate balance between locations. Also state \(A_{s,i}>0\) and that flux terms have m³/s units. The existing residual-recording and storage-bound sentences already point toward this safeguard. | Optional mathematical precision; project-specific inference, not a new SWMM claim. |
| §3.8.1, coverage/width (lines 363–371) | Define which ordered, finite intervals enter \(N\). Report crossing/invalid counts and exclusions separately; apply the declared correction policy if one is selected. An unhandled crossed interval has negative signed width, so its presence could misleadingly reduce the reported mean. The draft already leaves quantile-order handling to the protocol. | Clarify denominator notation; do not silently choose rearrangement or an output architecture. |
| §3.6.2, loss (lines 329–337) | The displayed \(1/(3\|\mathcal A\|)\) objective specifies equal weighting of available target triples and quantiles. Identify it as the proposed default, or describe any later weights explicitly. “Weighting will be recorded” should not imply an unspecified weighted objective is already represented by that equation. | Minor consistency edit; no need to add another model or metric. |

Remaining event counts, parameter ranges, filter initialization, minimum history, negative-linear-output handling, warning-event matching, and unavailable-warning policy are openly listed pre-experiment decisions. Their incompleteness is appropriately disclosed for this adviser-review draft; it is not evidence of fabricated results or a reason to require model training before proposal writing. No manuscript file was edited by this check, and no new source expansion was needed.

**Manuscript correction disposition:** The writer clarified paired inter-location flow conservation and combined outflow limits; defined the finite, ordered interval set and its denominator while separately reporting invalid outputs; and labelled the displayed loss as the proposed equal-weight objective. The two Cho first-author citations were disambiguated with initials. Static checks verified mathematical delimiters, citation/reference destinations, chapter/table structure, and the declared threshold boundaries; these checks are not executable-model or empirical validation.
