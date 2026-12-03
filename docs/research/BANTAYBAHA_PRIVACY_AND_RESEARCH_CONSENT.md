# BantayBaha: privacy notice and research consent

Research checked: **11 November 2026**. Scope: a pure-software Software Engineering baby thesis at OLFU Valenzuela, Philippines. Evaluation currently means forecasting simulation and functional verification using controlled report submissions; recruitment, surveys, and human-participant evaluation are not agreed requirements. This is a project planning interpretation, not a legal opinion or an OLFU ethics determination.

## Practical answer

**Do not add a research consent form merely because this is a thesis. Prepare an in-app privacy notice if the application processes personal data. Obtain specific privacy consent where consent is the selected lawful basis; prepare separate research informed consent if the evaluation later involves people as research participants.** These are different decisions. Ordinary application users do not automatically become thesis respondents.

For the current scope, use synthetic accounts and researcher-created test reports. Record software results, such as forecast error, expected versus actual outputs, and report-validation outcomes. This avoids introducing identifiable user contributions into the study. Calling submissions “controlled” is insufficient if real people are recruited and their behavior, opinions, or identifiable contributions become research evidence; reassess the protocol then.

## Privacy notice is different from permission

The NPC's **Circular 2023-04, dated 7 November 2023**, distinguishes disclosure through a privacy notice from obtaining consent. Its section 3(D)(5) generally requires a notice regardless of the lawful basis, including special research cases; a consent document containing the necessary information can also supply the notice. Section 8 requires granular consent for unrelated purposes. An “I have read the privacy notice” acknowledgment therefore should not be presented as blanket permission for any future use. [NPC Guidelines on Consent, sections 3 and 8](https://privacy.gov.ph/wp-content/uploads/2023/11/NPC-Circular-No.-2023-04_Guidelines-on-Consent_07Nov2023.pdf).

Make the notice available before registration data are submitted, beside login, and at report submission, with a persistent link from the preview. Describe the actual account, reporting, and technical-data processing. Final wording must follow the implemented features; usernames/passwords and application roles remain proposals.

The NPC's right-to-be-informed guidance identifies information to disclose: data collected, purposes and processing methods, recipients, controller identity/contact details, retention, rights, and the basis where processing does not depend on consent. Specify whether a report or reporter identifier is visible to administrators, other users, or the public. Do not substitute an unspecified promise of “confidentiality” for that explanation. [NPC, The right to be informed](https://privacy.gov.ph/the-right-to-be-informed/).

## Consent is one lawful basis

**Republic Act 10173, approved 15 August 2012**, section 12 permits processing of ordinary personal information on several grounds, including consent, necessity for a contract, and legitimate interest subject to the individual's fundamental rights. A service account does not automatically prove contractual necessity, and a thesis label does not itself establish a lawful basis. Choose and document the basis for each purpose. Sensitive personal information is governed by the separate conditions in section 13. Section 11 requires relevant, proportionate data and limited retention. [RA 10173, sections 11–13](https://privacy.gov.ph/data-privacy-act/).

If considering legitimate interest for security or abuse prevention, evaluate it rather than simply naming it. **NPC Circular 2023-07, dated 13 December 2023**, requires purpose, necessity, and balancing assessments; it concerns ordinary personal information. [NPC, Guidelines on Legitimate Interest, sections 3–7, in the official 2023 compendium](https://privacy.gov.ph/wp-content/uploads/2024/05/2023-compendium-2.pdf).

For this prototype, collect only what its selected workflow needs. Avoid requiring full names, student numbers, home addresses, photographs, GPS traces, or demographic details when synthetic test inputs suffice. Establish deletion dates for test accounts, reports, and logs. The **2016 IRR**, sections 18–20, reinforces transparency, declared purpose, proportionality, and retention limits; its research provision is qualified by applicable laws, regulations, and ethical standards. Research is not blanket permission to reuse account data. [NPC, Implementing Rules and Regulations, sections 5 and 18–20](https://privacy.gov.ph/implementing-rules-regulations-data-privacy-act-2012/).

## Preview access and cookies

A guest preview may still generate hosting logs containing IP addresses or use session cookies. Verify the host and application configuration before promising that visitors supply no personal data. NPC **Advisory Opinion 2017-063** explains that usernames, passwords, IP addresses, location, and cookies can constitute personal information when combined with identifying information. [NPC Advisory Opinion 2017-063](https://privacy.gov.ph/wp-content/uploads/2022/01/NPC_AdvisoryOpinionNo._2017-063.pdf).

Inventory essential session/security cookies separately from optional analytics. Keep optional analytics out of the initial prototype unless needed. If introduced, select its lawful basis and provide any corresponding consent mechanism; do not invent a universal Philippine requirement for an EU-style banner merely because cookies exist.

## If human evaluation is introduced

Recruiting residents for usability observation, collecting survey responses, or analyzing identifiable contributions as study evidence changes the evaluation. Prepare a protocol and participant information/consent materials explaining purpose, tasks, duration, voluntary participation, withdrawal, confidentiality, and contacts. Route them through the adviser and applicable institutional ethics process before recruitment. Privacy consent for account operation does not establish informed agreement to participate in that study.

PHREB's **2022 National Ethical Guidelines** distinguish protocols involving neither human participants nor identifiable human data (initial-review provision 47) and place exemption decisions with the REC (45–46). Their participant guidance addresses voluntary informed consent. This supports distinguishing computational testing from human research; it does **not** establish OLFU's course-specific procedure or authorize researchers to declare their own institutional exemption. Obtain that procedure from the adviser/appropriate office if needed. [PHREB 2022 Guidelines, printed pages 48 and 69–71, official DOST-PCHRD copy](https://www.pchrd.dost.gov.ph/wp-content/uploads/2023/05/2022-NEGRIHP_Official-Gazatte_Ver-5-1.pdf).

Suggested project wording: **“The present evaluation uses simulated forecasting cases and researcher-controlled functional tests. Human-participant evaluation is outside the current protocol. The application will provide privacy notices for its actual personal-data processing and obtain purpose-specific consent where consent is its lawful basis. Any later human-participant study will follow the applicable institutional ethics and informed-consent process.”**
