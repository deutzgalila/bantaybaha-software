# BantayBaha: Road-Level Flood Nowcasting and Risk Mapping System for Barangay Marulas, Valenzuela City Using Historical Storm Replay

**Proponents:** John Kyle Caampued, Emmanuel Echevarria, Deutz Cymar Galila, Jayvee Marcelo  
**Program:** Bachelor of Science in Computer Science — College of Computer Studies, Our Lady of Fatima University  
**Date:** December 2026

---

# Chapter 1

## 1.0 Introduction

### 1.1 Background of the Study

Road flooding is a recurring problem in low-lying areas of Metro Manila, especially in cities along major river basins such as Valenzuela City. A study by Mamuyac et al. (2025) showed that floodwater on Metro Manila roads sharply reduces vehicle speed and flow, with depths above 25 centimeters causing lane closures and reducing vehicle flow by 40% to 70% per lane kilometer. This is worsened by multi-scale rainfall drivers across Metro Manila, as examined by Llorin and Dairaku (2026), while Bagtasa (2023) characterized how Enhanced Habagat events bring prolonged, intense monsoon rain over the region. However, general rainfall advisories cannot tell motorists if a road section is passable, since street depth depends on local elevation and drainage. Along the Tullahan River in Quezon City and Valenzuela City, Talavera et al. (2024) documented heavy macroplastic and waste buildup across urban river segments, reflecting waste pressures along the waterway bordering Barangay Marulas.

Various monitoring approaches have been employed to address these gaps and improve flood awareness for motorists and local responders. Esparza et al. (2024) showed that crowdsourced 3-1-1 flood reports, validated against gauge records, can monitor road network inundation and supplement physical sensors. Similarly, Songchon et al. (2021) demonstrated that assessing the quality and spatiotemporal alignment of crowdsourced social media flood data reduces uncertainty in flood management. However, deploying physical water-level sensors on public streets requires permits and upkeep, while El Niño shifts make waiting for live floods unreliable; more broadly, Mercado et al. (2020) identified institutional and upkeep barriers to flood risk management in Metro Manila. Where live observations are unavailable, numerical simulations can generate storm scenarios, though Chen et al. (2024) showed that urban flood simulations are highly sensitive to input rainfall spatial resolution.

One strategy becoming increasingly common is combining storm simulation with deep recurrent neural networks. The study of Chen and Wang (2026) demonstrated that pairing hydrodynamic runoff simulation with deep learning accurately predicts urban flood depths across historical and design storm events. In river water-level flood prediction, Cho et al. (2022) noted that Gated Recurrent Unit (GRU) networks simplify the three-gate LSTM design into two gates to reduce parameters and training time. Furthermore, quantile regression estimates lower, middle, and upper bounds to represent uncertainty, while Pasche and Engelke (2024) demonstrated the effectiveness of recurrent neural networks with extreme quantile regression in flood risk forecasting.

To address the gaps in street-level flood data, the practical limits of physical sensor installation, and the need for short-term depth predictions at the barangay level, this study proposes *BantayBaha: Road-Level Flood Nowcasting and Risk Mapping System for Barangay Marulas, Valenzuela City Using Historical Storm Replay*. Dedicated strictly to Barangay Marulas as the target local beneficiary, BantayBaha will use historical storm replay and deep learning as a cost-effective software alternative to field sensors—enabling Barangay Marulas officials, Barangay Disaster Risk Reduction and Management Committee (BDRRMC) personnel, residents, and local commuters to view estimated road depths, 15-to-60-minute forecasts, and moderated reports. This research will cover the ongoing design, development, and future evaluation of BantayBaha as a barangay-scoped web platform for road-level flood risk mapping in Barangay Marulas.

### 1.2 Statement of the Problem

Road-level flood monitoring and short-term depth forecasting are key challenges in barangay-level flood preparedness; within Barangay Marulas, from estimating street water depth to checking corridor passability, timely local data is vital for barangay monitoring and safe local travel. Furthermore, historical storm replay paired with deep learning is an emerging trend for testing flood models under repeatable conditions without costly roadside hardware. Thus, this study aims to develop and evaluate *BantayBaha: Road-Level Flood Nowcasting and Risk Mapping System for Barangay Marulas, Valenzuela City Using Historical Storm Replay*.

Specifically, this seeks to answer the following questions:

1. How can a historical storm replay module convert recorded storm rainfall into estimated road water-level readings for two flood-prone road sections in Barangay Marulas?;
2. How can a Quantile-GRU model be trained to forecast road water depth 15, 30, 45, and 60 minutes in advance and be compared against baseline forecasting methods?;
3. How can a web mapping portal display current water depth, short-term forecasts, historical trends, and vehicle passability based on MMDA flood gauge levels?;
4. How can a moderated community reporting feature be integrated where registered users can submit road passability observations to be reviewed by an administrator?;
5. How will the system perform in terms of forecasting accuracy (MAE, RMSE, and interval coverage) and software quality based on the ISO/IEC 25010 standard?

### 1.3 Objectives of the Study

#### 1.3.1 General Objectives

To develop a software-based road-level flood nowcasting and risk mapping system specifically for Barangay Marulas, Valenzuela City as the sole local barangay beneficiary, integrating historical weather data, estimated water-level readings, and moderated community reports for selected flood-prone barangay road sections.

#### 1.3.2 Specific Objectives

1. To develop a historical storm replay module that will convert recorded rainfall from past storms into estimated road water-level readings for two flood-prone road sections in Barangay Marulas, using a documented drainage model;
2. To train a Quantile-GRU nowcasting model that will forecast road water depth 15, 30, 45, and 60 minutes in advance, and compare its accuracy against baseline forecasting methods;
3. To build a web mapping portal that will display current water depth, short-term forecasts, historical trends, and vehicle passability indicators based on MMDA flood gauge levels;
4. To integrate a moderated community reporting feature where registered users can submit road passability observations to be reviewed by an administrator before public display; and
5. To evaluate the system’s forecasting accuracy (MAE, RMSE, and forecast interval coverage) and software quality compliance using the ISO/IEC 25010 standard.

### 1.4 Scope and Limitation

The application and its beneficiary scope will be strictly limited to the local barangay—Barangay Marulas, Valenzuela City—focusing only on road-level flood depth estimation, short-term forecasting, and risk mapping for two flood-prone barangay road sections near the Tullahan River. Citywide Valenzuela City local government operations, external municipal disaster offices, and neighboring barangays will not be covered so that local drainage behavior and barangay-specific passability are modeled clearly within a manageable scope. The system will serve as a historical storm replay environment where archived hourly rainfall from past storms, obtained from ERA5 data via Open-Meteo, will be converted into minute-by-minute estimated road depth readings and smoothed using trailing median and exponential filters. In relation, the system will not use physical ultrasonic sensors, solar panels, or LoRa hardware, since field installation requires permits and upkeep while El Niño shifts make waiting for live floods unreliable. Consequently, citywide vehicle routing, SMS alerts, and emergency dispatch will be excluded to focus on repeatable barangay-level model testing rather than live safety certification.

Along with the storm replay simulator, the forecasting module, web mapping portal, and moderated reporting feature will provide a framework for model evaluation and flood visualization. The forecasting module will predict road water depth at 15, 30, 45, and 60 minutes ahead every five scenario minutes using a Quantile-GRU model (10th, 50th, and 90th percentiles) and compare results against Persistence and Linear Trend baselines. Passability indicators will use MMDA gauge levels and depth bands (below 15 cm, 15 to 40 cm, and above 40 cm), with roles for Guests, Reporters submitting test reports, Researchers running replays, and Administrators reviewing them.

BantayBaha will be developed using React, TypeScript, Tailwind CSS, and Leaflet for the frontend, Python, FastAPI, and PyTorch for the backend and forecasting model, PostgreSQL for storage, and Docker Compose for local service packaging. It will only be available on web browsers and will not include native mobile apps. Upon completion of development, the study will assess the system using Mean Absolute Error (MAE), Root Mean Square Error (RMSE), and interval coverage on held-out storm events, alongside ISO/IEC 25010 software quality evaluations conducted with IT experts and local Barangay Marulas stakeholders (residents, local commuters, and motorists). Findings may be influenced by simplified drainage assumptions, historical rainfall resolution, and simulated depth readings.

### 1.5 Significance of the Study

**Barangay Marulas Officials and BDRRMC Personnel.** As the primary local beneficiary of the study, Barangay Marulas officials and Barangay Disaster Risk Reduction and Management Committee (BDRRMC) personnel will gain a cost-effective, software-based storm replay and road-level risk mapping tool without the permit requirements, equipment damage, theft, and upkeep costs associated with placing physical sensors on public streets. The platform will serve as a supplemental barangay-level visualization and preparedness tool dedicated to monitoring flood-prone corridors within Barangay Marulas rather than relying solely on general weather advisories.

**Barangay Marulas Residents, Local Commuters, and Motorists.** The application will provide residents, commuters, and motorists within Barangay Marulas a localized web platform to view estimated road water depths, 15-to-60-minute forecasts, and MMDA-aligned passability levels along flood-prone barangay streets. This will help local community members track flood trends through charts and moderated reports and make safer local travel decisions when general weather reports lack barangay street-level depth data.

**Future Researchers.** Researchers will use this study to examine how Quantile-GRU models perform against simple baseline methods using historical storm replay at the barangay road scale. This will also serve as a localized reference for barangay-level flood forecasting and the future integration of physical sensors.

---

# Chapter 2

## 2.0 Review of Related Literature and Studies

The review of related literature and studies provides an empirical and technical foundation for the objectives of *BantayBaha: Road-Level Flood Nowcasting and Risk Mapping System for Barangay Marulas, Valenzuela City Using Historical Storm Replay*. It examines the recurring causes and traffic impacts of urban road flooding in Metro Manila and Valenzuela City, the institutional and environmental barriers to deploying permanent roadside water-level sensors, and the growing use of historical storm replay paired with deep recurrent neural networks for short-term flood depth forecasting. It further reviews quantile regression for uncertainty estimation, Web GIS portals for communicating vehicle passability, crowdsourced flood reporting with moderation workflows, and software quality evaluation under ISO/IEC 25010. Across the reviewed works, a clear gap emerges: existing local platforms primarily deliver basin-scale rainfall advisories, static hazard maps, or hardware-dependent sensor prototypes, leaving a lack of repeatable, software-based road-level flood nowcasting systems that integrate historical storm replay, probabilistic 15-to-60-minute depth forecasting, MMDA-aligned vehicle passability mapping, and moderated community observations.

Therefore, the collective findings support the development of BantayBaha as a cost-effective, software-based alternative to physical street sensors. By converting archived hourly storm rainfall into minute-by-minute estimated road water levels for two flood-prone road sections in Barangay Marulas, training a Quantile-GRU model benchmarked against Persistence and Linear Trend baselines, visualizing current and forecasted passability on a Leaflet web mapping portal, and moderating user-submitted road observations prior to public display, BantayBaha directly addresses both the data availability gap and the practical deployment constraints documented in prior literature.

---

### 2.1 Related Literatures

The literature review establishes the legal, hydrometeorological, algorithmic, and software engineering principles that guide the design of BantayBaha. Local literature underscores the severity of monsoon-driven urban flooding in Metro Manila, the drainage pressures along the Tullahan River bordering Barangay Marulas, and the institutional and climatic obstacles to maintaining physical street sensors. Foreign literature substantiates the technical architecture of the proposed system—specifically ERA5 historical rainfall reanalysis, conceptual stormwater runoff modeling, Gated Recurrent Unit (GRU) networks, quantile regression, crowdsourced observation provenance, modular Web GIS portals, and the ISO/IEC 25010 product quality standard.

#### 2.1.1 Local Literatures

National disaster policy in the Philippines explicitly mandates proactive, localized early warning and hazard visualization. Under Republic Act No. 10121, also known as the Philippine Disaster Risk Reduction and Management (DRRM) Act of 2010, national agencies and local government units (LGUs) are directed to establish community-based early warning systems, risk assessments, and accessible hazard information to reduce disaster losses (Republic Act No. 10121, 2010). Operational records confirm that Valenzuela City actively maintains an Emergency Operations Center (EOC), monitors dams, floodgates, and pumping stations, and coordinates road and bridge passability monitoring with the Department of Public Works and Highways (DPWH) during severe tropical cyclones (National Disaster Risk Reduction and Management Council [NDRRMC], 2024). These institutional efforts highlight the ongoing local demand for granular, road-level flood visualization tools that can supplement citywide emergency monitoring.

Despite active agency advisories, existing official weather bulletins and static hazard maps serve different purposes from street-level passability forecasting. The Philippine Atmospheric, Geophysical and Astronomical Services Administration (PAGASA, n.d.) explains that flood forecasting requires integrating rainfall measurements with local water-level and hydrological observations rather than treating rainfall alone as a direct measure of inundation depth. Similarly, GeoRisk Philippines (n.d.), through the HazardHunterPH platform, notes that scenario-based flood hazard maps are intended for broad planning and screening and must be supplemented with localized, time-varying observations during actual flood events. To bridge the gap between general advisories and motorist safety, the Metropolitan Manila Development Authority (MMDA) standardizes street flood depths through its Flood Gauge System, classifying water levels from gutter-deep (8 inches or approximately 20 cm, passable to all vehicles) to half-tire deep (13 inches or approximately 33 cm) and knee-deep (19 inches or approximately 48 cm, not passable to light vehicles), up to tire-deep (26 inches or approximately 66 cm, not passable to all types of vehicles). BantayBaha adopts this operational passability logic by mapping estimated and forecasted road depths into clear, motorist-facing depth bands (below 15 cm, 15 to 40 cm, and above 40 cm) aligned with MMDA gauge categories.

Climatic and meteorological literature further explains why Metro Manila roads experience frequent, high-impact inundation. Bagtasa (2023) characterized the 2012 and 2013 "Enhanced Habagat" events, demonstrating how tropical cyclones interact with the southwest monsoon to generate prolonged, intense rainfall episodes over Metro Manila. Expanding on these findings, Llorin and Dairaku (2026) conducted a multi-scale empirical orthogonal function investigation of rainfall drivers across Metro Manila, confirming that overlapping synoptic and mesoscale rainfall systems repeatedly trigger extreme urban precipitation. Because such extreme storms recur across historical records, replaying archived storm rainfall provides a realistic, repeatable basis for testing road-level flood nowcasting models without waiting for an unpredictable live flood event.

Local hydrological vulnerability is compounded by urban drainage degradation along major waterways. Along the Tullahan River spanning Quezon City and Valenzuela City, Talavera et al. (2024) documented substantial macroplastic and solid-waste accumulation across urban river segments. Because the Tullahan River directly borders Barangay Marulas, waste buildup and channel constriction worsen localized drainage bottlenecks, causing street water depths to vary significantly even under uniform regional rainfall. This localized drainage behavior reinforces why general citywide rainfall advisories cannot reliably inform motorists whether specific road sections in Barangay Marulas remain passable.

At the same time, literature on Philippine flood risk governance highlights practical barriers that constrain hardware-based street monitoring. Mercado et al. (2020) analyzed the interrelationships of barriers to integrated flood risk management adaptation in Metro Manila, identifying institutional fragmentation, funding constraints, permitting requirements, and long-term maintenance challenges as major obstacles to sustaining physical infrastructure. In addition, interannual climate variability such as El Niño shifts reduces the frequency and predictability of live flood events during fixed research timelines (PAGASA, 2026). Together, these local literatures justify BantayBaha's decision to implement a software-based historical storm replay environment rather than deploying physical ultrasonic sensors, solar panels, or LoRa hardware on public streets.

#### 2.1.2 Foreign Literatures

International hydrometeorological literature provides the data and modeling foundations required for software-based storm replay. Hersbach et al. (2020) introduced the ERA5 global atmospheric reanalysis produced by the European Centre for Medium-Range Weather Forecasts (ECMWF), offering hourly, spatially consistent historical precipitation and meteorological records spanning decades. Programmatic interfaces such as Open-Meteo (n.d.) make archived ERA5 hourly rainfall accessible for reproducible modeling experiments. To translate rainfall into local surface water depth, stormwater hydrology references such as the U.S. Environmental Protection Agency's Storm Water Management Model (SWMM) manual detail how conceptual water-balance relationships—linking rainfall inflow, surface storage, infiltration losses, and drainage outflow—govern urban runoff accumulation and recession (Rossman & Huber, 2016). These principles substantiate BantayBaha's documented drainage model, which converts archived hourly ERA5 rainfall into minute-by-minute estimated road water-level series and applies trailing median and exponential filters to smooth short-term signal noise.

In flood modeling and sequence forecasting, international reviews highlight the rapid shift toward deep learning architectures. Bentivoglio et al. (2022) reviewed deep learning methods for flood mapping and forecasting, noting that neural surrogate and sequence models achieve substantially faster inference than full hydrodynamic solvers—making them well-suited for real-time nowcasting—while also identifying persistent needs for uncertainty quantification and rigorous out-of-sample validation. Among recurrent neural architectures, K. Cho et al. (2014) introduced the Gated Recurrent Unit (GRU), which streamlines recurrent memory management into two gates (update and reset) rather than the three gates used in Long Short-Term Memory (LSTM) networks. This architectural simplification reduces parameter counts and computational training costs while preserving the ability to model temporal dependencies in sequential data.

Because urban flood depths exhibit high variability during intense storms, forecasting literature emphasizes probabilistic prediction and disciplined baseline comparison. Koenker and Bassett (1978) established regression quantiles using asymmetrically weighted absolute residuals (pinball loss), enabling statistical and neural models to estimate conditional lower, median, and upper bounds rather than single point values. Complementing this, Hyndman and Athanasopoulos (2021) emphasized that any advanced time-series forecasting model must be benchmarked against simple, transparent baselines—such as naive persistence and linear trend extrapolation—and evaluated using both point-error metrics (Mean Absolute Error [MAE] and Root Mean Square Error [RMSE]) and prediction interval coverage. BantayBaha directly operationalizes these principles by training a Quantile-GRU to predict the 10th, 50th, and 90th percentiles at 15-, 30-, 45-, and 60-minute lead times and benchmarking its accuracy against Persistence and Linear Trend baselines on held-out storm events.

Literature on civic informatics and Web GIS further informs BantayBaha's reporting and visualization layers. Holderness and Turpin (2015), examining Jakarta's PetaJakarta platform, demonstrated that crowdsourced citizen reports can enrich urban flood situational awareness when structured with explicit geolocation and verification states, while cautioning that unverified conversational posts introduce noise and ambiguity. In parallel, da Silva et al. (2023) presented the RiverCure Portal, illustrating how modular Web GIS architectures combine backend hydrological modeling with lightweight browser-based map interfaces to deliver timely flood information to both responders and the public. These works support BantayBaha's separation between simulated numerical forecasts and administrator-moderated community passability reports inside a browser-accessible React and Leaflet web portal.

Finally, international software engineering standards provide an objective framework for evaluating web-based decision-support systems. The International Organization for Standardization and International Electrotechnical Commission (ISO/IEC, 2023) published ISO/IEC 25010:2023 under the Systems and software Quality Requirements and Evaluation (SQuaRE) series, defining nine product quality characteristics: functional suitability, performance efficiency, compatibility, interaction capability, reliability, security, maintainability, flexibility, and safety. Evaluating BantayBaha against ISO/IEC 25010:2023 alongside its statistical forecasting metrics ensures that the platform is assessed not only for predictive accuracy but also for usability, reliability, security, and maintainability as a complete software artifact.

---

### 2.2 Related Studies

Related local and foreign empirical studies confirm both the feasibility of data-driven flood monitoring and the remaining gaps that BantayBaha seeks to address. Local studies demonstrate growing adoption of Web GIS hazard portals, street-level IoT prototypes, and machine learning models in Metro Manila and Valenzuela City, yet these systems either target multi-day rainfall and static susceptibility classes or rely on physical roadside sensors and simple linear extrapolation without held-out probabilistic validation. Foreign studies validate the pairing of hydrodynamic simulation with deep learning, the computational efficiency of GRU architectures, the value of extreme quantile RNNs for flood uncertainty, and the reliability gains of validated crowdsourced road-inundation reports. Synthesizing these studies establishes the methodological rationale for BantayBaha's integrated storm-replay, Quantile-GRU, and moderated Web GIS design.

#### 2.2.1 Local Studies

Empirical research in Metro Manila underscores the severe operational consequences of road flooding on urban mobility. Mamuyac et al. (2025) analyzed flood-induced impacts on vehicular traffic across Metro Manila roadways and found that standing floodwater sharply degrades vehicle speeds and roadway capacity. Specifically, water depths exceeding 25 cm trigger lane closures and reduce vehicular flow by 40% to 70% per lane kilometer. These quantitative findings confirm that even moderate street flooding disrupts commuter and logistics networks, reinforcing the practical value of forecasting road-level water depths in centimeters and translating them into clear vehicle passability indicators.

At the national Web GIS level, Lagmay et al. (2017) documented the development and deployment of Project NOAH (Nationwide Operational Assessment of Hazards), a landmark Philippine Web-GIS platform for disseminating near-real-time weather data and high-resolution flood hazard maps. Project NOAH demonstrated that open, browser-based geospatial portals significantly improve public and local government access to flood hazard information across the Philippines. However, its flood maps primarily represent return-period inundation scenarios rather than dynamic 15-to-60-minute street-depth nowcasts or moderated commuter passability logs, leaving an operational gap for hyperlocal road-level decision support.

In the area of street-level predictive monitoring, the Department of Science and Technology–Advanced Science and Technology Institute (DOST-ASTI, 2018) reported on a 2016 Metro Manila urban flood monitoring study (Garcia et al.) that deployed street-based pressure and rainfall sensors along Earnshaw and San Diego Streets, transmitted readings via GPRS/TCP telemetry to web and mobile interfaces, and applied Random Forest models for ahead-of-time flood estimation. While the available agency abstract confirms that Philippine street-monitoring research has already explored machine learning prediction, the system depended on physical roadside sensor installations and did not report probabilistic quantile intervals or a software-based storm replay testing framework.

Closer to BantayBaha's study locale, Dela Cruz (2025) developed a web-based weather and geoinformatics system for Valenzuela City that employed multiple linear regression (MLR) to forecast next-three-day rainfall probabilities while incorporating manual and CCTV-informed updates of local flood and road conditions. Evaluated with local software reviewers, the study serves as a valuable Valenzuela City antecedent demonstrating the utility of combining local weather analytics with web-based flood mapping. Nevertheless, its predictive target is multi-day rainfall rather than short-term (15-to-60-minute) centimeter-level road water depth, and its flood status updates rely on manual or CCTV observation rather than an automated probabilistic depth nowcaster.

More recently, Crucillo et al. (2026) developed an IoT-based Flood Early Warning System (FEWS) for Barangay Doña Imelda, Quezon City, integrating ESP32 microcontrollers, ultrasonic water-level sensors, LoRa communication, solar power, a dashboard/mobile interface, and a one-hour linear regression water-level projection. The researchers verified hardware operation using a controlled movable floater demonstration and gathered Technology Acceptance Model (TAM) and ISO-based user ratings. While the study demonstrates local interest in one-hour flood projection and user-centered interfaces, it highlights two limitations that BantayBaha addresses: dependence on physical field hardware that requires permits and upkeep, and reliance on simple linear regression evaluated through controlled mechanical tests rather than held-out historical storm events with nonlinear probabilistic models.

Deep learning has also begun to appear in local urban flood studies. Panfilova et al. (2024) evaluated multiclass Deep Neural Networks (DNNs) optimized via genetic algorithms for urban flood susceptibility assessment using datasets from Metro Manila and Ibadan. Their results confirmed that deep learning architectures can effectively capture complex urban flood patterns in Metro Manila. However, because their work classified static spatial susceptibility rather than forecasting minute-by-minute road water depths across storm timelines, a clear opportunity remains to apply sequence-based deep learning models such as Quantile-GRU to dynamic road-level nowcasting in Barangay Marulas.

#### 2.2.2 Foreign Studies

Foreign empirical studies directly inform BantayBaha's simulation, deep learning, uncertainty quantification, and crowdsourcing modules. Examining the sensitivity of urban flood simulations to meteorological inputs, Chen et al. (2024) demonstrated that simulated urban inundation extents and depths are highly sensitive to the spatial resolution of input rainfall data. Their findings provide an essential methodological guardrail for BantayBaha: while archived ERA5 reanalysis rainfall enables repeatable historical storm replay, its coarse spatial resolution relative to individual city streets must be explicitly acknowledged as a study limitation affecting simulated depth accuracy.

To overcome the computational cost of physics-based solvers and the scarcity of dense street-level sensors, Chen and Wang (2026) paired hydrodynamic runoff simulation with deep learning models to rapidly predict urban flood depths across both historical and design storm events. Their study demonstrated that deep neural networks trained on simulated runoff scenarios can accurately reproduce and forecast urban flood depths at a fraction of the computational time required by traditional hydrodynamic models. This directly validates BantayBaha's core pipeline of generating repeatable storm-replay water-level series from historical rainfall and training a deep learning nowcaster on those sequences.

In recurrent water-level forecasting, M. Cho et al. (2022) compared standalone LSTM, standalone GRU, and hybrid LSTM–GRU architectures for hourly river water-level prediction in South Korea. Their study highlighted that GRU networks simplify the three-gate LSTM cell into two gates, reducing model parameters and training time while maintaining competitive predictive capability. At the same time, because the hybrid model outperformed standalone GRU in their specific river-basin setting, their findings reinforce the importance of empirically benchmarking BantayBaha's Quantile-GRU against baseline methods rather than assuming superior performance a priori.

Addressing predictive uncertainty in flood forecasting, Pasche and Engelke (2024) developed recurrent neural networks combined with extreme quantile regression to forecast flood risk distributions. Their empirical evaluation showed that quantile-based recurrent architectures effectively capture tail behavior and quantify forecast uncertainty across extreme hydrological events, outperforming point-only forecasting methods in risk-sensitive settings. This directly grounds BantayBaha's Quantile-GRU architecture—which outputs the 10th, 50th, and 90th percentiles at 15, 30, 45, and 60 minutes ahead—and supports evaluating forecast reliability through interval coverage alongside MAE and RMSE.

Finally, two foreign studies establish the value and governance requirements of crowdsourced road-flood observations. Esparza et al. (2024) examined crowdsourced 3-1-1 municipal flood reports validated against physical gauge records and demonstrated that citizen reports effectively monitor road-network inundation and fill spatial gaps left by sparse physical sensors. Complementing this, Songchon et al. (2021) developed a quality assessment framework for crowdsourced social media flood data, proving that verifying content reliability and spatiotemporal alignment substantially reduces uncertainty in urban flood management. Together, these studies justify BantayBaha's integration of a role-based, administrator-moderated community reporting workflow—ensuring that user-submitted road passability observations enrich map awareness without introducing unverified noise into public displays.

---

---

# Chapter 3

## 3.0 Research Design and Methodology

This chapter presents the conceptual framework, core software algorithms, proposed system architecture, data models, software development life cycle, research design, planned testing and evaluation procedures, ethical considerations, and operational and technical definitions of terms that guide the ongoing design, development, and future assessment of *BantayBaha: Road-Level Flood Nowcasting and Risk Mapping System for Barangay Marulas, Valenzuela City Using Historical Storm Replay*. Because the system is currently under active iterative development (partial prototype stage) and has not yet reached full completion, no experimental benchmark scores or survey results are claimed in this manuscript; instead, this chapter establishes the methodology for both the quantitative forecasting experiments to be conducted on held-out historical storm events and the ISO/IEC 25010:2023 software quality evaluation to be administered to information technology (IT) experts and end-users upon system completion.

---

### 3.1 Conceptual Framework

The conceptual framework of BantayBaha follows the Input–Process–Output (IPO) model to illustrate how historical meteorological records, technical resources, software engineering methods, and machine learning algorithms will interact to produce an accessible, web-based road-level flood nowcasting and risk mapping platform.

```mermaid
flowchart LR
    subgraph INPUT["INPUT"]
        I1["Knowledge Requirements\n- Local and foreign flood literature\n- MMDA flood gauge categories\n- Conceptual stormwater drainage logic\n- Quantile-GRU and baseline methods\n- ISO/IEC 25010:2023 quality model"]
        I2["Data Requirements\n- Archived ERA5 hourly rainfall\n  via Open-Meteo Historical API\n- Road Section A and B drainage\n  assumptions in Barangay Marulas\n- Registered user passability reports"]
        I3["Software and Hardware\n- React, TypeScript, Tailwind, Leaflet\n- Python, FastAPI, PyTorch, PostgreSQL\n- Docker Compose, Git\n- Standard development workstation"]
    end

    subgraph PROCESS["PROCESS"]
        P1["Iterative and Incremental SDLC\n1. Planning and Data Collection\n2. System and Database Design\n3. Iterative Development (Ongoing)\n   - Storm Replay and Filtering\n   - Quantile-GRU and Baselines\n   - Web GIS Portal and RBAC\n   - Moderated Community Reports\n4. Offline Model Benchmarking (Planned)\n   (MAE, RMSE, Pinball Loss, Coverage)\n5. Alpha and Beta Testing (Planned)\n   (ISO/IEC 25010:2023 Evaluation)\n6. Deployment and Maintenance (Planned)"]
    end

    subgraph OUTPUT["OUTPUT"]
        O1["Target System: BantayBaha Road-Level\nFlood Nowcasting and Risk Mapping System\nfor Barangay Marulas, Valenzuela City\nUsing Historical Storm Replay\n- Minute-by-minute estimated road depths\n- 15, 30, 45, and 60-min quantile forecasts\n- MMDA-aligned Leaflet risk map\n- Administrator-moderated reports"]
    end

    INPUT --> PROCESS --> OUTPUT
```

*Figure 1.* Conceptual Framework of BantayBaha.

The **Input** stage encompasses prerequisites across knowledge requirements (related literature on Metro Manila urban flooding, MMDA flood gauge depth classifications, conceptual water-balance modeling, Gated Recurrent Unit networks with quantile regression, and ISO/IEC 25010:2023 evaluation standards), data requirements (archived ERA5 hourly rainfall from Open-Meteo, documented drainage parameters for Road Section A and Road Section B in Barangay Marulas near the Tullahan River, and structured community passability submissions), and software and hardware resources (React, TypeScript, Tailwind CSS, Leaflet, Python, FastAPI, PyTorch, PostgreSQL, Docker Compose, and Git running on standard student development hardware).

The **Process** stage follows an Iterative and Incremental Software Development Life Cycle. Through incremental development cycles, the researchers are progressively building and integrating four core software modules: the historical storm replay and filtering engine, the Quantile-GRU and baseline forecasting pipeline, the Leaflet web mapping portal with role-based access control (RBAC), and the administrator-moderated community reporting workflow. Once all modules are completed and integrated, model outputs will be quantitatively benchmarked on held-out storm events, and the web application will undergo Alpha Testing with IT experts and Beta Testing with end-users under ISO/IEC 25010:2023.

The target **Output** is the proposed *BantayBaha* web application—a cost-effective, software-based road-level flood nowcasting and risk mapping platform for Barangay Marulas, Valenzuela City designed to deliver repeatable historical storm replays, 15-to-60-minute probabilistic depth forecasts, MMDA-aligned vehicle passability indicators, and moderated community observations without relying on physical roadside sensors.

---

### 3.2 Software Algorithm

BantayBaha is designed around four core algorithms structured to remain computationally lightweight, transparent, and feasible to train and execute on standard student laptops without specialized server hardware.

#### 1. Historical Storm Replay, Conceptual Drainage, and Signal Filtering Algorithm

To simulate minute-by-minute road water depths without physical street sensors, the storm replay module retrieves archived ERA5 hourly precipitation totals $R_h$ (in millimeters) for Barangay Marulas via the Open-Meteo Historical Weather API (Hersbach et al., 2020; Open-Meteo, n.d.). Each completed hourly rainfall total is uniformly distributed across its 60 scenario minutes ($r_t = R_h / 60$) while strictly preventing future hourly totals from leaking into forecasting features.

For each represented corridor—**Road Section A** and **Road Section B** (two representative low-lying, flood-prone road sections in Barangay Marulas near the Tullahan River, such as the MacArthur Highway–Tullahan corridor)—a documented conceptual storage-and-drainage water-balance step (Rossman & Huber, 2016) updates the simulated reference depth $d_t^{\text{ref}}$ (in centimeters) at each scenario minute $t$:

$$d_t^{\text{ref}} = \max\!\left(0,\; d_{t-1}^{\text{ref}} + c_k \cdot r_t - \lambda_k \cdot d_{t-1}^{\text{ref}} - \delta_k\right)$$

where $c_k$ is the runoff-to-depth conversion factor, $\lambda_k$ is the proportional drainage recession coefficient, and $\delta_k$ is the constant infiltration and drainage loss for road section $k \in \{A, B\}$. To reflect realistic reading fluctuations, the replay module keeps $d_t^{\text{ref}}$ as the ground-truth evaluation target and generates a noisy observed reading $y_t$ by adding light simulated sensor noise.

Before entering the forecasting pipeline, raw readings $y_t$ pass through a causal two-stage filter consisting of a trailing median filter over a short sliding window $W$ followed by single exponential smoothing:

$$\tilde{y}_t = \operatorname{median}\!\left(y_{t-W+1}, \dots, y_t\right)$$

$$\hat{d}_t = \alpha \tilde{y}_t + (1 - \alpha)\hat{d}_{t-1}, \quad 0 < \alpha \le 1$$

During the initial warm-up period of a replay run (before a full 2-hour lookback window is accumulated), forecasts are explicitly marked as *Unavailable* rather than padded with artificial zeros.

#### 2. Quantile-GRU Nowcasting and Baseline Forecasting Algorithm

Every five scenario minutes, the forecasting service takes a 2-hour lookback window (120 one-minute steps) of filtered depth history and completed-hour rainfall features for both road sections and predicts road water depth at four lead horizons $h \in \{15, 30, 45, 60\}$ minutes ahead.

The proposed model is a compact, laptop-friendly PyTorch **Quantile-GRU** (K. Cho et al., 2014; Pasche & Engelke, 2024) configured with 1 to 2 GRU layers and 32 to 64 hidden units, to be trained using the Adam optimizer with early stopping based on validation loss. Because GRU cells streamline recurrent gating into two gates (update and reset) rather than the three gates of an LSTM, the network can be trained within minutes on a standard CPU or consumer GPU. A linear output head maps the final hidden state to three conditional quantiles—$\tau \in \{0.10, 0.50, 0.90\}$ (10th, 50th, and 90th percentiles)—across all four horizons. Nonnegativity and monotonic quantile ordering ($\hat{q}_{0.10} \le \hat{q}_{0.50} \le \hat{q}_{0.90}$) are enforced by predicting a nonnegative lower bound via softplus/ReLU and adding nonnegative increments for the median and upper quantiles.

The network will be trained end-to-end by minimizing the average **Pinball (Quantile) Loss** (Koenker & Bassett, 1978):

$$\mathcal{L}_\tau(y, \hat{y}) = \max\!\Big(\tau(y - \hat{y}),\; (\tau - 1)(y - \hat{y})\Big)$$

averaged across all horizons $h \in \{15, 30, 45, 60\}$ and quantiles $\tau \in \{0.10, 0.50, 0.90\}$.

To verify whether deep learning improves upon simpler methods (Hyndman & Athanasopoulos, 2021), the Quantile-GRU median ($\hat{q}_{0.50}$) will be benchmarked against two transparent baselines:

1. **Persistence Baseline:** Assumes the current filtered water depth remains unchanged over the forecast horizon:
   $$\hat{d}_{t+h}^{\text{pers}} = \hat{d}_t$$
2. **Linear Trend Baseline:** Estimates the recent rate of rise or recession $m_t$ over a trailing window of filtered depths and extrapolates linearly, clipped at zero to prevent negative depths:
   $$\hat{d}_{t+h}^{\text{lin}} = \max\!\left(0,\; \hat{d}_t + m_t \cdot h\right)$$

#### 3. MMDA-Aligned Vehicle Passability Classification Algorithm

Current estimated depths and forecasted median depths are mapped into three clear, motorist-facing passability bands aligned with the MMDA Flood Gauge System, plus a fallback state when data are unavailable during warm-up.

| Depth Band (cm) | Approximate MMDA Gauge Equivalent | Passability Classification | Map Indicator Color |
| :--- | :--- | :--- | :--- |
| $0 \le d < 15$ | Below Gutter-Deep | Passable to All Vehicles | Green |
| $15 \le d \le 40$ | Gutter-Deep to Half-Tire / Approaching Knee-Deep | Caution / Not Advisable for Low-Clearance Light Vehicles | Amber |
| $d > 40$ | Knee-Deep to Tire-Deep and Above | Not Passable to Light Vehicles / High Flood Risk | Red |
| Warm-up / Missing | Unavailable Telemetry | Unavailable | Gray |

*Table 1.* MMDA-Aligned Road Flood Depth Bands and Vehicle Passability Indicators.

#### 4. Moderated Community Reporting Workflow

In the planned reporting module, registered Reporters will submit structured passability observations (road section, vehicle class, passability status, and observation time) tied to the active replay run. Every submission will follow a straightforward moderation workflow: `Pending` (visible only to the author and Administrators) $\rightarrow$ `Approved` (displayed on the public map in a dedicated community feed separate from numerical forecasts) or `Rejected` (hidden from public view with an optional administrator reason). Authors will also be able to set their own submissions to `Withdrawn` to remove them from public display.

---

### 3.3 Software Design

#### 3.3.1 System Architecture

BantayBaha is designed around a modular, containerized client–server architecture packaged with **Docker Compose** for reproducible local development on standard student workstations, with the flexibility to run on-site over a local network or via a lightweight hosted web build during future Beta Testing.

```mermaid
flowchart TB
    subgraph CLIENT["Client Layer (Web Browser)"]
        UI["React + TypeScript + Tailwind CSS\nLeaflet Interactive Risk Map\nForecast Charts and Moderation UI"]
    end

    subgraph DOCKER["Application Stack (Docker Compose)"]
        subgraph API["Backend and ML Service (Python + FastAPI)"]
            AUTH["Auth and RBAC\n(JWT Authentication)"]
            REPLAY["Storm Replay Engine\n(Drainage + Causal Filter)"]
            ML["Forecasting Service\n(PyTorch Quantile-GRU\n+ Persistence & Linear Trend)"]
            MOD["Community Reporting\n& Moderation API"]
        end

        DB[("PostgreSQL Database\nUsers, Road Sections, Scenarios,\nReplay Runs, Readings,\nForecasts, Community Reports")]
    end

    EXT["Open-Meteo Historical API\n(Archived ERA5 Hourly Rainfall)"]

    UI <-->|"HTTP/JSON REST API"| AUTH
    UI <-->|"Map & Forecast Queries"| ML
    UI <-->|"Replay Controls"| REPLAY
    UI <-->|"Report & Review Actions"| MOD

    EXT -->|"Offline / Archived Fetch"| REPLAY
    AUTH <--> DB
    REPLAY <--> DB
    ML <--> DB
    MOD <--> DB
```

*Figure 2.* System Architecture of BantayBaha.

The **Client Layer** is designed as a responsive single-page web application using React, TypeScript, Tailwind CSS, and Leaflet to render the interactive map of Barangay Marulas, road passability badges, 15-to-60-minute uncertainty fan charts, historical depth trends, and role-specific views. The **Backend and ML Service** is structured in Python using FastAPI and PyTorch to handle JSON Web Token (JWT) authentication, role-based access control, storm replay ingestion and causal filtering, Quantile-GRU and baseline inference, and community report moderation. The **Persistence Layer** uses PostgreSQL to store relational records for user accounts, road sections, storm scenarios, replay runs, minute-by-minute readings, five-minute forecasts, and moderated community reports.

---

#### 3.3.2 Data Flow Diagram

The Data Flow Diagrams (DFDs) depict how data move between external actors, internal software processes, and data stores.

```mermaid
flowchart LR
    GUEST["Guest\n(Public Viewer)"]
    REPORTER["Reporter\n(Registered User)"]
    RESEARCHER["Researcher"]
    ADMIN["Administrator"]
    ERA5["Open-Meteo\nERA5 Archive"]

    SYS(("0.0\nBantayBaha\nFlood Nowcasting &\nRisk Mapping System"))

    ERA5 -->|"Archived Hourly Rainfall"| SYS
    GUEST -->|"Map / Road Section Request"| SYS
    SYS -->|"Current Depth, Forecasts,\nPassability & Approved Reports"| GUEST

    REPORTER -->|"Login & Road Passability Report"| SYS
    SYS -->|"Submission Status & Public Map"| REPORTER

    RESEARCHER -->|"Scenario Selection &\nReplay Controls"| SYS
    SYS -->|"Replay State & Model Metrics"| RESEARCHER

    ADMIN -->|"Moderation Decisions &\nRole Management"| SYS
    SYS -->|"Pending Report Queue"| ADMIN
```

*Figure 3.* Level 0 (Context) Data Flow Diagram of BantayBaha.

Figure 3 shows the system boundary and its interactions with five external entities: Open-Meteo ERA5 Archive (source of archived historical rainfall), Guest (public consumer of maps, forecasts, and approved reports), Reporter (authenticated submitter of road passability observations), Researcher (controller of historical storm replays and evaluator of forecasting outputs), and Administrator (moderator of community reports and manager of user roles).

```mermaid
flowchart TB
    ERA5["Open-Meteo\nERA5 Archive"]
    GUEST["Guest"]
    REPORTER["Reporter"]
    RESEARCHER["Researcher"]
    ADMIN["Administrator"]

    P1["1.0 Authenticate &\nAuthorize User"]
    P2["2.0 Execute Storm Replay &\nCausal Filtering"]
    P3["3.0 Generate Quantile-GRU\n& Baseline Forecasts"]
    P4["4.0 Render Risk Map &\nPassability Indicators"]
    P5["5.0 Submit & Moderate\nCommunity Reports"]

    D1[("D1: Users")]
    D2[("D2: Scenarios &\nReplay Runs")]
    D3[("D3: Water-Level\nReadings")]
    D4[("D4: Forecasts")]
    D5[("D5: Community\nReports")]

    REPORTER -->|"Credentials"| P1
    RESEARCHER -->|"Credentials"| P1
    ADMIN -->|"Credentials"| P1
    P1 <--> D1

    ERA5 -->|"Hourly Rainfall"| P2
    RESEARCHER -->|"Start / Pause / Rewind"| P2
    P2 <--> D2
    P2 -->|"Raw, Filtered & Ref Depth"| D3

    D3 -->|"2-Hr History"| P3
    P3 -->|"q10, q50, q90 & Baselines"| D4
    P3 -->|"Benchmark Metrics"| RESEARCHER

    D3 --> P4
    D4 --> P4
    D5 -->|"Approved Reports"| P4
    GUEST -->|"View Map / Trends"| P4
    P4 -->|"Map, Charts & Passability"| GUEST

    REPORTER -->|"Passability Report"| P5
    ADMIN -->|"Approve / Reject"| P5
    P5 <--> D5
```

*Figure 4.* Level 1 Data Flow Diagram of BantayBaha.

Using the Gane-Sarson notation, the Level 1 Data Flow Diagram decomposes BantayBaha into five core processes—Authenticate and Authorize User (1.0), Execute Storm Replay and Causal Filtering (2.0), Generate Quantile-GRU and Baseline Forecasts (3.0), Render Risk Map and Passability Indicators (4.0), and Submit and Moderate Community Reports (5.0)—interacting with five logical PostgreSQL data stores (D1 through D5).

---

#### 3.3.3 Entity Relationship Diagram

The relational database schema in PostgreSQL is structured into seven normalized tables to keep implementation clean while preserving strict separation among user accounts, storm scenarios, replay runs, simulated telemetry, model forecasts, and moderated community observations.

```mermaid
erDiagram
    USERS ||--o{ COMMUNITY_REPORTS : "submits"
    SCENARIOS ||--o{ REPLAY_RUNS : "instantiates"
    REPLAY_RUNS ||--o{ WATER_LEVEL_READINGS : "generates"
    REPLAY_RUNS ||--o{ FORECASTS : "produces"
    REPLAY_RUNS ||--o{ COMMUNITY_REPORTS : "scopes"
    ROAD_SECTIONS ||--o{ WATER_LEVEL_READINGS : "records"
    ROAD_SECTIONS ||--o{ FORECASTS : "targets"
    ROAD_SECTIONS ||--o{ COMMUNITY_REPORTS : "references"

    USERS {
        int user_id PK
        string username UK
        string password_hash
        string display_name
        string role
        boolean is_active
        timestamp created_at
    }

    ROAD_SECTIONS {
        int road_section_id PK
        string code UK
        string name
        string barangay
        float runoff_coeff
        float drainage_rate
        text geometry_json
    }

    SCENARIOS {
        int scenario_id PK
        string name
        string storm_source
        timestamp start_time
        timestamp end_time
        text rainfall_metadata_json
    }

    REPLAY_RUNS {
        int run_id PK
        int scenario_id FK
        string status
        timestamp current_scenario_time
        timestamp started_at
    }

    WATER_LEVEL_READINGS {
        bigint reading_id PK
        int run_id FK
        int road_section_id FK
        timestamp scenario_time
        float rainfall_mm
        float reference_depth_cm
        float raw_depth_cm
        float filtered_depth_cm
    }

    FORECASTS {
        bigint forecast_id PK
        int run_id FK
        int road_section_id FK
        timestamp issue_time
        int horizon_min
        string model_name
        float q10_cm
        float q50_cm
        float q90_cm
    }

    COMMUNITY_REPORTS {
        int report_id PK
        int run_id FK
        int road_section_id FK
        int author_user_id FK
        string vehicle_class
        string passability_status
        string moderation_status
        string moderation_reason
        timestamp observed_at
        timestamp reviewed_at
    }
```

*Figure 5.* Entity Relationship Diagram (ERD) of BantayBaha.

Grouping `WATER_LEVEL_READINGS`, `FORECASTS`, and `COMMUNITY_REPORTS` by `run_id` and `road_section_id` ensures that restarting a storm replay creates a clean run without overwriting previous results, while keeping simulated numerical forecasts strictly independent from user-submitted community reports.

---

#### 3.3.4 Use Case Diagram

The Use Case Diagram outlines the target functional capabilities planned for each of the four user profiles defined in Chapter 1: Guest, Reporter, Researcher, and Administrator.

```mermaid
flowchart LR
    GUEST(["Guest"])
    REPORTER(["Reporter"])
    RESEARCHER(["Researcher"])
    ADMIN(["Administrator"])

    subgraph SYSTEM["BantayBaha Web Application"]
        UC1("View Flood Risk Map &\nPassability Indicators")
        UC2("Inspect Current Depth,\nHistorical Trends &\n15-60 Min Forecasts")
        UC3("View Approved\nCommunity Reports")
        UC4("Register & Sign In / Out")
        UC5("Submit or Withdraw\nRoad Passability Report")
        UC6("Select Storm Scenario &\nControl Replay\n(Play/Pause/Reset)")
        UC7("Inspect Quantile-GRU vs.\nBaseline Metrics")
        UC8("Moderate Pending Reports\n(Approve/Reject)")
        UC9("Manage User Roles")
    end

    GUEST --> UC1
    GUEST --> UC2
    GUEST --> UC3
    GUEST --> UC4

    REPORTER --> UC1
    REPORTER --> UC2
    REPORTER --> UC3
    REPORTER --> UC4
    REPORTER --> UC5

    RESEARCHER --> UC1
    RESEARCHER --> UC2
    RESEARCHER --> UC4
    RESEARCHER --> UC6
    RESEARCHER --> UC7

    ADMIN --> UC1
    ADMIN --> UC4
    ADMIN --> UC8
    ADMIN --> UC9
```

*Figure 6.* Use Case Diagram of BantayBaha.

Guests will browse public maps, charts, forecasts, and approved community reports anonymously without creating an account. Reporters will authenticate to submit or withdraw their own test passability observations. Researchers will control saved historical storm replays and inspect numerical forecasting comparisons once models are trained. Administrators will review pending community reports before public display and manage user role assignments.

---

#### 3.3.5 Programming Design Tool

The system flowchart illustrates the target end-to-end operational logic of BantayBaha from portal loading to user exit. Upon loading the public map and simulation disclaimer banner, users branch according to their authenticated role. During an active Researcher replay, the engine is designed to step scenario time minute by minute, compute conceptual drainage depth, apply trailing median and exponential smoothing, check whether the 2-hour lookback window is satisfied, and issue 15-to-60-minute Quantile-GRU and baseline forecasts at every five-minute scenario interval. Reporter submissions remain in Pending state until an Administrator explicitly approves or rejects them.

```mermaid
flowchart TD
    START(["Start"]) --> LOAD["Load BantayBaha Web Portal\n(Public Map + Simulation Banner)"]
    LOAD --> ROLE{"Authenticated\nUser Role?"}

    ROLE -->|"Guest"| VIEW["Select Road Section A or B\nDisplay Current Depth, Passability,\n15-60 Min Forecasts & Approved Reports"]
    VIEW --> EXIT{"Exit\nPortal?"}

    ROLE -->|"Reporter"| SUB["Fill Road Passability Report\n(Road, Vehicle Class, Status)"]
    SUB --> SAVE_REP["Save Report as Pending"]
    SAVE_REP --> VIEW

    ROLE -->|"Administrator"| QUEUE["Open Pending Reports Queue"]
    QUEUE --> DEC{"Approve\nReport?"}
    DEC -->|"Yes"| APP["Set Status = Approved"]
    DEC -->|"No"| REJ["Set Status = Rejected\n(Optional Reason)"]
    APP --> VIEW
    REJ --> VIEW

    ROLE -->|"Researcher"| SCEN["Select Archived Storm Scenario\nStart or Resume Replay Run"]
    SCEN --> STEP["Advance 1 Scenario Minute\nCompute Drainage Depth & Apply\nTrailing Median + Exponential Filter"]
    STEP --> WARM{"2-Hr History\nAvailable?"}
    WARM -->|"No"| UNAVAIL["Display Forecast as Unavailable\n(Warm-up Period)"]
    WARM -->|"Yes"| FIVE{"5-Minute\nForecast Tick?"}
    FIVE -->|"Yes"| PRED["Run Quantile-GRU (q10, q50, q90)\n+ Persistence & Linear Trend\nSave 15, 30, 45, 60-Min Forecasts"]
    FIVE -->|"No"| LOOP
    UNAVAIL --> LOOP
    PRED --> LOOP{"Scenario\nEnded or Paused?"}
    LOOP -->|"No"| STEP
    LOOP -->|"Yes"| VIEW

    EXIT -->|"No"| ROLE
    EXIT -->|"Yes"| END(["End"])
```

*Figure 7.* System Flowchart of BantayBaha.

---

#### 3.3.6 Product Design

BantayBaha’s user interface is designed around a clean, high-contrast civic-dashboard layout using Tailwind CSS and Leaflet so that motorists, commuters, and evaluators will be able to interpret road passability at a glance on both desktop and mobile browsers. A neutral slate-and-white workspace keeps visual focus on semantic MMDA flood-depth indicators: **Green** ($< 15\text{ cm}$, passable), **Amber** ($15\text{–}40\text{ cm}$, caution / light vehicles restricted), **Red** ($> 40\text{ cm}$, impassable / high risk), and **Gray** (unavailable during warm-up). A persistent **Historical Storm Replay** banner is placed at the top of the interface so that simulated outputs are never mistaken for live official advisories.

Because the system is currently at an ongoing prototype stage and no final forecasting or user evaluations have been executed yet, Figure 8 presents low-fidelity UI wireframes (using unpopulated placeholder fields rather than completed outputs) for the five planned views of the web portal:

1. **Public Flood Risk Map & Road-List Wireframe:** Displays an interactive Leaflet map canvas for Barangay Marulas, Valenzuela City with corridor overlay placeholders for Road Section A and Road Section B alongside a synchronized road-list sidebar.
2. **Forecast & Uncertainty Chart Wireframe:** Shows placeholder depth and MMDA status badges alongside a 15/30/45/60-minute Quantile-GRU 10th–90th percentile chart layout area.
3. **Reporter Submission Wireframe:** Provides input dropdown placeholders where registered Reporters select Road Section A or B, vehicle category, and observed passability status.
4. **Researcher Replay Console Wireframe:** Offers scenario selection, play/pause/reset controls, and an unpopulated benchmark metrics table (`--` placeholders for MAE, RMSE, and 80% coverage).
5. **Administrator Moderation Wireframe:** Lists pending community report placeholders for approval or rejection alongside user role assignment controls.

```text
+------------------------------------------------------------------------------+
| [WIREFRAME] BantayBaha — Barangay Marulas Portal | BANNER: STORM REPLAY MODE |
| Nav: [Map] [Submit Report] [Replay Console*] [Moderation*]       [Sign In]   |
+---------------------------+--------------------------------------------------+
| ROAD SECTIONS (Marulas)   |  [INTERACTIVE LEAFLET MAP CANVAS — MARULAS]      |
|                           |                                                  |
| [Status Badge] Road Sec A |        ~~~ Tullahan River Reference ~~~          |
|   Est. Depth: [ -- cm ]   |      /---------------------------------\         |
|   Passability: [ -- ]     |     |  [=== Road Section A Overlay ===] |        |
|                           |     |  [--- Road Section B Overlay ---] |        |
| [Status Badge] Road Sec B |      \---------------------------------/         |
|   Est. Depth: [ -- cm ]   |  Legend: Green(<15) | Amber(15-40) | Red(>40)    |
|   Passability: [ -- ]     +--------------------------------------------------+
|                           |  15–60 MIN FORECAST CHART PLACEHOLDER            |
| COMMUNITY FEED            |  Depth |  +-----------------------------------+  |
| [Approved Reports List    |  (cm)  |  | [q10 / q50 / q90 Band Placeholder]|  |
|  Placeholder]             |        |  +-----------------------------------+  |
|                           |        +--------------------------------------+  |
| BENCHMARK METRICS (--)    |         Lead Time: Now  +15m  +30m  +45m  +60m   |
+---------------------------+--------------------------------------------------+
```

*Figure 8.* Proposed Product Design Wireframes of BantayBaha.

---

### 3.4 Software Development

BantayBaha is being developed using the **Iterative and Incremental Development Model**. Because the project combines web application engineering with empirical machine learning experimentation, an iterative model allows the researchers to establish core prototype components first (currently in Phase 3: Iterative Development) and progressively complete full module integration, offline storm benchmarking, and user quality evaluations across subsequent iterations without restarting the project.

```mermaid
flowchart LR
    P1["1. Planning &\nData Collection"] --> P2["2. System &\nDatabase Design"]
    P2 --> P3["3. Iterative\nDevelopment\n(Current Ongoing Stage)"]
    P3 --> P4["4. Testing &\nStorm Benchmarking\n(Planned Phase)"]
    P4 -->|"Refine Model / Fix Defects"| P3
    P4 --> P5["5. User Evaluation\n(ISO/IEC 25010)\n(Planned Phase)"]
    P5 -->|"UI & Quality Refinements"| P3
    P5 --> P6["6. Deployment &\nMaintenance\n(Planned Phase)"]
```

*Figure 9.* Iterative and Incremental Development Model of BantayBaha.

The completed, ongoing, and planned activities of each phase are as follows:

1. **Planning and Data Collection:** Reviewing local and foreign flood literature, defining the two representative Barangay Marulas road sections, retrieving archived ERA5 hourly rainfall events via Open-Meteo, and establishing MMDA passability thresholds and software requirements.
2. **System and Database Design:** Designing the Docker Compose client–server architecture, REST API contracts, seven-table PostgreSQL relational schema, role-based access control rules, and Leaflet dashboard wireframes.
3. **Iterative Development:** Implementing the application in incremental cycles: (a) storm replay generator, causal filter, and PostgreSQL ingestion; (b) Persistence, Linear Trend, and PyTorch Quantile-GRU training and inference scripts; (c) React, TypeScript, Tailwind CSS, and Leaflet web portal; and (d) JWT authentication, community reporting, and administrator moderation workflows. Version control is managed using Git.
4. **Testing and Model Benchmarking:** Conducting functional and integration testing across API endpoints, role permissions, and browser responsiveness, alongside offline held-out storm benchmarking of the Quantile-GRU against Persistence and Linear Trend baselines.
5. **User Evaluation:** Conducting Alpha Testing with IT experts and Beta Testing with Barangay Marulas end-users using an ISO/IEC 25010:2023 survey instrument, then applying targeted usability and clarity refinements.
6. **Deployment and Maintenance:** Packaging the finalized application in Docker Compose for reproducible local demonstration (with an optional lightweight hosted build for remote Beta access), documenting setup instructions, and resolving defects identified during testing.

---

### 3.5 Research Design

This study employs a **Developmental and Quantitative Descriptive Research Design**. The developmental component covers the ongoing engineering, training, and integration of the BantayBaha historical storm replay, Quantile-GRU nowcasting, and Web GIS platform. Upon completion of the full software prototype, the quantitative descriptive component will be executed in two complementary tracks: (1) controlled empirical evaluation of forecasting accuracy on held-out historical storm events, and (2) structured software quality evaluation by IT experts and end-users using a 5-point Likert questionnaire grounded in ISO/IEC 25010:2023.

#### 3.5.1 Sampling and Population

The planned software quality evaluation will involve two respondent groups to be selected through **purposive sampling**. The first group will comprise **5 IT/Computer Science experts** (College of Computer Studies faculty or software practitioners) who will conduct Alpha Testing. The second group will comprise **30 end-users**—motorists, commuters, and residents who reside in or regularly traverse Barangay Marulas, Valenzuela City (including Our Lady of Fatima University–Valenzuela students and personnel)—who will conduct Beta Testing. Because the exact population of daily commuters and motorists passing through Barangay Marulas is indefinite, purposive sampling guided by Roscoe’s Rule of Thumb (as cited by Memon et al., 2020) will be employed, establishing a minimum sample size of 30 respondents for descriptive single-system evaluation.

| Respondent Group | Sampling Technique | Target Sample Size | Testing Phase |
| :--- | :--- | :---: | :--- |
| IT / CCS Experts | Purposive Sampling | 5 | Alpha Testing |
| Barangay Marulas Motorists, Commuters, and Residents (incl. OLFU–Valenzuela commuters) | Purposive Sampling (Roscoe’s Rule of Thumb) | 30 | Beta Testing |
| **Total** | | **35** | |

*Table 2.* Respondents of the Study.

#### 3.5.2 Research Locale

The study focuses on **Barangay Marulas, Valenzuela City**, a low-lying urban barangay bordered by the Tullahan River and traversed by major commuter corridors such as MacArthur Highway. **Alpha Testing** will be conducted physically at **Our Lady of Fatima University – Valenzuela Campus (College of Computer Studies)**, which is located directly within Barangay Marulas. **Beta Testing** will be conducted via **guided on-site sessions at OLFU–Valenzuela / Barangay Marulas or online** using desktop or mobile browsers, allowing respondents to interact with the BantayBaha web portal and complete the digital ISO/IEC 25010:2023 evaluation form.

#### 3.5.3 Testing Procedure

1. **Offline Model Benchmarking (Held-Out Storm Testing):** A curated set of **5 to 6 documented Metro Manila heavy-rainfall and typhoon events** (e.g., Enhanced Habagat 2012/2013, Typhoon Ulysses 2020, Typhoon Carina/Habagat 2024, and Typhoon Kristine 2024) will be retrieved from Open-Meteo ERA5 and partitioned strictly by whole storm event into training (3–4 storms), validation (1 storm), and held-out test (1–2 storms) sets so that overlapping windows from the same storm never leak across splits. Preprocessing parameters will be fitted solely on training data. On the held-out test storms, the Quantile-GRU, Persistence, and Linear Trend models will generate 15-, 30-, 45-, and 60-minute forecasts every five scenario minutes and will be scored against the simulated reference depths $d_t^{\text{ref}}$.
2. **Alpha Testing (IT Experts):** Once full module integration is completed, five IT/CCS experts will evaluate the application in a guided session at OLFU–Valenzuela. Evaluators will inspect storm replay execution, forecast chart rendering, role-based access control (Guest, Reporter, Researcher, Administrator), moderation workflow, and system stability, and will then complete the technical ISO/IEC 25010:2023 questionnaire.
3. **Beta Testing (End-Users):** Following Alpha refinements, 30 Barangay Marulas motorists, commuters, and residents will complete guided tasks on the web portal (exploring the Leaflet flood map, checking 15-to-60-minute passability indicators, viewing approved reports, and submitting a test observation) before answering the concise end-user ISO/IEC 25010:2023 survey.

#### 3.5.4 Evaluation Procedure

Upon completion of system development and testing, BantayBaha will be evaluated using two quantitative frameworks corresponding directly to Specific Objective 5 of Chapter 1.

##### A. Forecasting Accuracy Evaluation

Forecasting performance on held-out storm events will be measured at each horizon $h \in \{15, 30, 45, 60\}$ minutes using four standard metrics (Hyndman & Athanasopoulos, 2021; Pasche & Engelke, 2024):

1. **Mean Absolute Error (MAE, in cm):** Measures average absolute magnitude of median forecast errors:
   $$\text{MAE} = \frac{1}{n} \sum_{i=1}^{n} \left| y_i - \hat{y}_i \right|$$
2. **Root Mean Square Error (RMSE, in cm):** Penalizes larger depth errors more heavily during peak flooding:
   $$\text{RMSE} = \sqrt{\frac{1}{n} \sum_{i=1}^{n} \left( y_i - \hat{y}_i \right)^2}$$
3. **Pinball Loss ($\mathcal{L}_\tau$, in cm):** Evaluates probabilistic accuracy across the 10th, 50th, and 90th quantiles using the asymmetric quantile loss defined in Section 3.2.
4. **Prediction Interval Coverage (10th–90th Percentile):** Measures the empirical proportion of true reference depths falling within the predicted 80% interval $[\hat{q}_{0.10}, \hat{q}_{0.90}]$ (target nominal coverage $\approx 80\%$):
   $$\text{Coverage}_{80\%} = \frac{1}{n} \sum_{i=1}^{n} \mathbb{I}\!\left(\hat{q}_{0.10,i} \le y_i \le \hat{q}_{0.90,i}\right) \times 100\%$$

##### B. Software Quality Evaluation (ISO/IEC 25010:2023)

Software product quality will be evaluated using the **ISO/IEC 25010:2023** SQuaRE product quality model (ISO/IEC, 2023). To keep the evaluation instrument focused and appropriate for each respondent group, **all 35 respondents (Alpha and Beta)** will evaluate the three primary user-facing characteristics—**Functional Suitability**, **Performance Efficiency**, and **Interaction Capability**—while the **5 IT/CCS Experts (Alpha)** will additionally evaluate **Reliability** and **Security**.

```mermaid
flowchart TD
    ROOT["ISO/IEC 25010:2023\nTarget Characteristics to be Evaluated"]
    ROOT --> C1["Functional Suitability\n(Planned: Alpha & Beta)\n- Completeness, Correctness,\n  Appropriateness"]
    ROOT --> C2["Performance Efficiency\n(Planned: Alpha & Beta)\n- Time behavior,\n  Resource utilization"]
    ROOT --> C3["Interaction Capability\n(Planned: Alpha & Beta)\n- Recognizability, Learnability,\n  Operability, Error protection"]
    ROOT --> C4["Reliability\n(Planned: Alpha — IT Experts)\n- Availability, Stability,\n  Recoverability"]
    ROOT --> C5["Security\n(Planned: Alpha — IT Experts)\n- Authentication, Integrity,\n  Role-based access control"]
```

*Figure 10.* ISO/IEC 25010:2023 Criteria for Software Product Quality.

* **Functional Suitability** will verify whether storm replay, 15-to-60-minute forecasting, MMDA passability mapping, and moderated community reporting operate completely and accurately.
* **Performance Efficiency** will assess map rendering speed, API response latency, and smooth forecast chart updates during active storm replays.
* **Interaction Capability** will evaluate how clearly motorists and commuters understand depth bands, uncertainty intervals, and navigation without prior technical training.
* **Reliability** (IT Experts) will check system stability, graceful warm-up handling, and consistent replay persistence.
* **Security** (IT Experts) will verify JWT authentication, password hashing, and role-based access enforcement preventing unauthorized replay control or unmoderated public posting.

The remaining four characteristics (*Compatibility, Maintainability, Flexibility,* and *Safety*) are excluded from the planned evaluation scope because BantayBaha is designed as a browser-only academic research prototype without third-party enterprise integrations, field sensor hardware, or operational safety certification.

Respondents will rate each criterion on a **5-point Likert scale**, to be tallied using the weighted arithmetic mean:

| Numerical Value | Numerical Equivalent (Mean Range) | Descriptive Rating |
| :---: | :---: | :--- |
| 5 | 4.50 – 5.00 | Highly Acceptable |
| 4 | 3.50 – 4.49 | Very Acceptable |
| 3 | 2.50 – 3.49 | Acceptable |
| 2 | 1.50 – 2.49 | Moderately Acceptable |
| 1 | 1.00 – 1.49 | Unacceptable |

*Table 3.* Five-Point Likert Scale Evaluation Criteria.

The **Weighted Arithmetic Mean** will be used to tally the results of the evaluation from the 5-point Likert scale:

$$\text{Weighted Mean} = \frac{\sum (f \cdot w)}{N}$$

where $f$ is the frequency of respondents selecting a rating, $w$ is the numerical rating on the 5-point Likert scale, $\sum$ denotes summation across scale ratings, and $N$ is the total number of respondents. After computing the weighted arithmetic mean, the resulting score will be compared against the numerical equivalents in Table 3 per evaluated software quality characteristic and for the overall system evaluation.

---

### 3.6 Ethical Consideration

This study will adhere to ethical research standards and the **Data Privacy Act of 2012 (Republic Act No. 10173)**. Prior to participating in Alpha or Beta Testing, all IT experts and end-users will be informed of the study’s purpose, testing tasks, and how their evaluation responses will be handled. An informed consent notice will be included at the start of the evaluation questionnaire, confirming that participation is strictly voluntary and that respondents may withdraw at any time without penalty or impact on their standing with the researchers or institution.

Only minimal data necessary for system evaluation and test reporting will be collected; login passwords will be stored using secure hashing, usernames will remain hidden from public views, and survey responses will be aggregated anonymously for academic reporting. Furthermore, BantayBaha is designed to display a persistent **Historical Storm Replay** disclaimer stating clearly that displayed depths, forecasts, and passability indicators are simulated research outputs and must not be relied upon as official emergency advisories or real-time vehicle safety certifications.

---

## Definition of Terms

### Operational Terms

* **Alpha Testing** – The planned initial structured evaluation of BantayBaha to be conducted at Our Lady of Fatima University – Valenzuela Campus with five IT/CCS experts to verify functionality, performance, usability, reliability, and security prior to end-user testing.
* **Beta Testing** – The planned end-user evaluation of BantayBaha to be conducted with 30 Barangay Marulas motorists, commuters, and residents (including OLFU–Valenzuela commuters) to assess functionality, responsiveness, and passability clarity.
* **Community Passability Report** – A structured, user-submitted test observation recording road section, vehicle class, and perceived passability, which remains hidden from public display until approved by an Administrator.
* **Historical Storm Replay** – A software-based simulation workflow that feeds archived hourly rainfall from past storm events into a documented conceptual drainage model to generate repeatable, minute-by-minute estimated road water depths without physical street sensors.
* **Nowcasting** – Short-term forecasting of urban road flood depth at 15-, 30-, 45-, and 60-minute lead times, updated every five scenario minutes.
* **Passability Band** – A motorist-facing depth category aligned with MMDA flood gauge standards: Passable ($< 15\text{ cm}$, Green), Caution / Light Vehicles Restricted ($15\text{–}40\text{ cm}$, Amber), Impassable / High Risk ($> 40\text{ cm}$, Red), and Unavailable (Gray).
* **Road Section A and Road Section B** – Two representative low-lying, flood-prone road corridors in Barangay Marulas, Valenzuela City near the Tullahan River modeled independently in BantayBaha.

### Technical Terms

* **Context Diagram (Level 0 DFD)** – A top-level data flow diagram illustrating BantayBaha as a single system boundary interacting with external entities (Open-Meteo ERA5 Archive, Guest, Reporter, Researcher, and Administrator).
* **Data Flow Diagram (Level 1 DFD)** – A decomposed process diagram depicting how data move across authentication, storm replay filtering, forecasting, risk mapping, moderation, and PostgreSQL data stores.
* **Docker Compose** – A container orchestration tool used to package and run BantayBaha’s frontend, FastAPI/PyTorch backend, and PostgreSQL database reproducibly in a local development environment.
* **Entity Relationship Diagram (ERD)** – A relational data model illustrating BantayBaha’s seven PostgreSQL tables (`users`, `road_sections`, `scenarios`, `replay_runs`, `water_level_readings`, `forecasts`, and `community_reports`) and their key relationships.
* **ERA5 Reanalysis** – A global atmospheric reanalysis dataset produced by ECMWF and accessed via Open-Meteo, providing archived hourly historical precipitation records for storm replay.
* **FastAPI** – A modern Python web framework used to build BantayBaha’s REST API, JWT authentication, replay controller, and forecasting endpoints.
* **Gated Recurrent Unit (GRU)** – A recurrent neural network architecture using update and reset gates to model sequential temporal dependencies with fewer parameters and faster training than LSTM networks.
* **ISO/IEC 25010:2023** – An international software product quality standard under the SQuaRE series to be used to evaluate BantayBaha’s software quality characteristics.
* **JSON Web Token (JWT)** – A compact, signed token standard used to authenticate users and enforce role-based access control between the React frontend and FastAPI backend.
* **Leaflet** – An open-source JavaScript mapping library integrated into the React frontend to display Barangay Marulas road overlays, passability colors, and moderated community observations.
* **Mean Absolute Error (MAE)** – A point-forecast accuracy metric measuring the average absolute difference (in centimeters) between predicted and reference water depths.
* **Pinball Loss** – An asymmetric loss function used to train and evaluate quantile regression models across the 10th, 50th, and 90th percentiles.
* **PostgreSQL** – An open-source relational database management system used to persist BantayBaha’s accounts, road sections, storm scenarios, replay runs, water-level readings, forecasts, and community reports.
* **PyTorch** – An open-source Python deep learning framework used to implement, train, and run inference for the Quantile-GRU nowcasting model.
* **Quantile-GRU** – A GRU neural network trained with Pinball Loss to output ordered 10th, 50th, and 90th percentile depth forecasts, providing both a median estimate and an 80% uncertainty interval.
* **Role-Based Access Control (RBAC)** – A security mechanism restricting application actions according to assigned user roles (Guest, Reporter, Researcher, and Administrator).
* **Root Mean Square Error (RMSE)** – A point-forecast accuracy metric measuring the square root of the average squared error (in centimeters), emphasizing larger errors during severe flood peaks.
* **Weighted Arithmetic Mean** – The statistical formula to be used to aggregate 5-point Likert scale responses from Alpha and Beta Testing into descriptive ISO/IEC 25010:2023 ratings.

---

---

# Bibliography

Bagtasa, G. (2023). Characterization of the 2012 and 2013 Metro Manila “Enhanced Habagat” heavy rainfall events. *Philippine Journal of Science*, *152*(S1), 123–135. https://doi.org/10.56899/152.s1.10

Bentivoglio, R., Isufi, E., Jonkman, S. N., & Taormina, R. (2022). Deep learning methods for flood mapping: A review of existing applications and future research directions. *Hydrology and Earth System Sciences*, *26*(16), 4345–4378. https://doi.org/10.5194/hess-26-4345-2022

Chen, G., Hou, J., Liu, Y., Li, X., Qiao, X., & Li, D. (2024). Study on the sensitivity of urban inundation and watershed flood simulation to rainfall data spatial resolution. *Urban Climate*, *57*, Article 102125. https://doi.org/10.1016/j.uclim.2024.102125

Chen, H., & Wang, J. (2026). Rapid urban flood simulation and prediction using integrated hydrodynamic modeling and deep learning approaches. *Water Resources Management*, *40*(2), Article 67. https://doi.org/10.1007/s11269-025-04400-6

Cho, K., van Merriënboer, B., Gulcehre, C., Bahdanau, D., Bougares, F., Schwenk, H., & Bengio, Y. (2014). Learning phrase representations using RNN encoder–decoder for statistical machine translation. In *Proceedings of the 2014 Conference on Empirical Methods in Natural Language Processing (EMNLP)* (pp. 1724–1734). Association for Computational Linguistics. https://doi.org/10.3115/v1/D14-1179

Cho, M., Kim, C., Jung, K., & Jung, H. (2022). Water level prediction model applying a Long Short-Term Memory (LSTM)–Gated Recurrent Unit (GRU) method for flood prediction. *Water*, *14*(14), Article 2221. https://doi.org/10.3390/w14142221

Crucillo, E. E., Lucero, H. R., Gelito, M. A. N., Medina, L. M. C., & Palconit, J. R. O. (2026). FEWS: IoT-based flood early warning system for Barangay Doña Imelda, Quezon City. *International Journal of Research and Innovation in Applied Science*, *11*(1), 1233–1243. https://doi.org/10.51584/IJRIAS.2026.110100105

da Silva, A. R., Estima, J., Marques, J., Gamito, I., Serra, A., Moura, L., Ricardo, A. M., Mendes, L., & Ferreira, R. (2023). A Web GIS platform to model, simulate and analyze flood events: The RiverCure Portal. *ISPRS International Journal of Geo-Information*, *12*(7), Article 268. https://doi.org/10.3390/ijgi12070268

Dela Cruz, E. B. M. (2025). A web based weather & geoinformatics system using multiple linear regression: Data analytics approach. *Horizon Journal of Humanities and Social Sciences Research*, *7*(S), 69–86. https://doi.org/10.37534/bp.jhssr.2025.v7.nS.id1295.p69-86

Department of Science and Technology–Advanced Science and Technology Institute. (2018, December 5). *2016 paper on “A real time urban flood monitoring system for Metro Manila”*. https://asti.dost.gov.ph/communications/journals-and-scientific-papers/a-real-time-urban-flood-monitoring-system-for-metro-manila/

Esparza, M., Farahmand, H., Liu, X., & Mostafavi, A. (2024). Enhancing inundation monitoring of road networks using crowdsourced flood reports. *Urban Informatics*, *3*(1), Article 25. https://doi.org/10.1007/s44212-024-00055-7

GeoRisk Philippines. (n.d.). *HazardHunterPH* [Web application]. Department of Science and Technology–Philippine Institute of Volcanology and Seismology. https://hazardhunter.georisk.gov.ph/map

Hersbach, H., Bell, B., Berrisford, P., Hirahara, S., Horányi, A., Muñoz-Sabater, J., Nicolas, J., Peubey, C., Radu, R., Schepers, D., Simmons, A., Soci, C., Abdalla, S., Abellan, X., Balsamo, G., Bechtold, P., Biavati, G., Bidlot, J., Bonavita, M., ... Thépaut, J.-N. (2020). The ERA5 global reanalysis. *Quarterly Journal of the Royal Meteorological Society*, *146*(730), 1999–2049. https://doi.org/10.1002/qj.3803

Holderness, T., & Turpin, E. (2015). From social media to GeoSocial intelligence: Crowdsourcing civic co-management for flood response in Jakarta, Indonesia. In S. Nepal, C. Paris, & D. Georgakopoulos (Eds.), *Social media for government services* (pp. 115–133). Springer. https://doi.org/10.1007/978-3-319-27237-5_6

Hyndman, R. J., & Athanasopoulos, G. (2021). *Forecasting: Principles and practice* (3rd ed.). OTexts. https://otexts.com/fpp3/

International Organization for Standardization & International Electrotechnical Commission. (2023). *Systems and software engineering — Systems and software Quality Requirements and Evaluation (SQuaRE) — Product quality model* (ISO/IEC Standard No. 25010:2023). https://www.iso.org/standard/78176.html

Koenker, R., & Bassett, G., Jr. (1978). Regression quantiles. *Econometrica*, *46*(1), 33–50. https://doi.org/10.2307/1913643

Lagmay, A. M. F. A., Racoma, B. A., Aracan, K. A., Alconis-Ayco, J., & Saddi, I. L. (2017). Disseminating near-real-time hazards information and flood maps in the Philippines through Web-GIS. *Journal of Environmental Sciences*, *59*, 13–23. https://doi.org/10.1016/j.jes.2017.03.014

Llorin, A. G. A., & Dairaku, K. (2026). A multi-scale investigation of rainfall drivers over Metro Manila, Philippines using empirical orthogonal function analysis. *Urban Climate*, *65*, Article 102756. https://doi.org/10.1016/j.uclim.2025.102756

Mamuyac, L. K., Delos Reyes, J. R., Lumanglas, L. S., Rebotiaco, E. L., Fukuda, A., & Fillone, A. M. (2025). Flood-induced effects on vehicular traffic in Metro Manila, Philippines. *Natural Hazards*, *121*(12), 14907–14933. https://doi.org/10.1007/s11069-025-07382-1

Memon, M. A., Ting, H., Cheah, J.-H., Thurasamy, R., Chuah, F., & Cham, T. H. (2020). Sample size for survey research: Review and recommendations. *Journal of Applied Structural Equation Modeling*, *4*(2), i–xx. https://doi.org/10.47263/JASEM.4(2)01

Mercado, J. M. R., Kawamura, A., & Amaguchi, H. (2020). Interrelationships of the barriers to integrated flood risk management adaptation in Metro Manila, Philippines. *International Journal of Disaster Risk Reduction*, *49*, Article 101683. https://doi.org/10.1016/j.ijdrr.2020.101683

National Disaster Risk Reduction and Management Council. (2024, November 5). *SitRep No. 29 for combined effects of TCs Kristine and Leon (2024)* [Situation report]. https://adinet.ahacentre.org/assets/uploads/supported_doc/20241105-SitRep_No._29_for_Combined_Effects_of_TCs_KRISTINE_and_LEON_2024.pdf

Open-Meteo. (n.d.). *Historical weather API*. https://open-meteo.com/en/docs/historical-weather-api

Panfilova, T., Kukartsev, V., Tynchenko, V., Tynchenko, Y., Kukartseva, O., Kleshko, I., Wu, X., & Malashin, I. (2024). Flood susceptibility assessment in urban areas via deep neural network approach. *Sustainability*, *16*(17), Article 7489. https://doi.org/10.3390/su16177489

Pasche, O. C., & Engelke, S. (2024). Neural networks for extreme quantile regression with an application to forecasting of flood risk. *The Annals of Applied Statistics*, *18*(4), 2818–2839. https://doi.org/10.1214/24-aoas1907

Philippine Atmospheric, Geophysical and Astronomical Services Administration. (2026, November 3). *El Niño advisory no. 6* [ENSO advisory]. https://pubfiles.pagasa.dost.gov.ph/pagasaweb/files/climate/elninolanina/ENSO_Advisory6_OS.pdf

Philippine Atmospheric, Geophysical and Astronomical Services Administration. (n.d.). *Floods*. https://bagong.pagasa.dost.gov.ph/learning-tools/floods

Republic Act No. 10121. (2010). *Philippine Disaster Risk Reduction and Management Act of 2010*. Official Gazette of the Republic of the Philippines. https://www.officialgazette.gov.ph/2010/05/27/republic-act-no-10121/

Republic Act No. 10173. (2012). *Data Privacy Act of 2012*. Official Gazette of the Republic of the Philippines. https://www.officialgazette.gov.ph/2012/08/15/republic-act-no-10173/

Rossman, L. A., & Huber, W. C. (2016). *Storm Water Management Model reference manual: Volume I—Hydrology (revised)* (EPA/600/R-15/162A). U.S. Environmental Protection Agency. https://nepis.epa.gov/Exe/ZyPDF.cgi?Dockey=P100NYRA.PDF

Songchon, C., Wright, G., & Beevers, L. (2021). Quality assessment of crowdsourced social media data for urban flood management. *Computers, Environment and Urban Systems*, *90*, Article 101690. https://doi.org/10.1016/j.compenvurbsys.2021.101690

Talavera, A. L., Dalida, L. F. M., & Diola, M. B. L. D. (2024). Riverine macroplastic survey along the segments of Tullahan River in Metro Manila, Philippines. *Frontiers in Environmental Science*, *12*, Article 1396525. https://doi.org/10.3389/fenvs.2024.1396525
