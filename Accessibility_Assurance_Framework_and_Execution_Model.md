# Accessibility Assurance Framework and Execution Model

The [Accessibility QA Axe-Core and Keyboard Test Plan](Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md) is a limited first-stage assessment. It gathers selected automated, keyboard and focus evidence; it is not a complete WCAG assessment methodology. Completing the plan, receiving no axe findings or passing its manual tests does not establish WCAG conformance, legal compliance or an accessible experience for every person.

This framework explains how to connect that evidence with extended assessment, assistive-technology validation, informed release decisions and ongoing assurance. It is governance guidance, not evidence that a programme, workflow, integration or assessment has been carried out. It does not change the plan's scope, rule inventories, classifications, procedures, evidence requirements, statuses or governance controls.

## Authority and use

The repository's [authority model](README.md#3-authority-model) and [Accessibility Test-Led Delivery Framework](Accessibility_Test_Led_Delivery_Framework.md) remain the primary repository authorities for governance and decision rights. The [canonical test library](Canonical%20Test%20Library.md) and [canonical WCAG relationship register](Canonical_WCAG_AA_Relationship_Register.md) retain their stated roles. This document is assurance guidance and does not supersede them. The [coverage matrix](WCAG_2.2_Coverage_Matrix.md) describes the first-stage plan's evidence potential; the [gaps and extended assessments register](WCAG_2.2_Coverage_Gaps_and_Extended_Assessments.md) identifies the work still needed. Resolve conflicts through review against the applicable sources and record the decision; do not silently elevate a mapping or derived view into a test result.

The normative [WCAG 2.2 Recommendation](https://www.w3.org/TR/WCAG22/) governs WCAG conformance. EN 301 549, contractual requirements and legal duties must be assessed separately against the edition and obligations applicable to the product and jurisdiction. This repository does not make legal interpretations or grant release, procurement or regulatory approval.

## 1. Accessibility Assurance Architecture

Use the four layers together throughout a product's lifecycle. They are complementary methods, not a sequence that automatically produces a conformance result. Plan coverage across components, full pages and complete journeys, including mobile and touch interactions, content and non-web ICT where applicable. Some activities belong in more than one layer; preserve their distinct results and avoid double-counting a finding as independent evidence.

| Layer | Purpose and strengths | Limitations and required follow-up |
| --- | --- | --- |
| **1. Automated Assessment** | Run the selected engine and ruleset against agreed pages, components and states to identify reproducible, rule-detectable issues and support regression checks. Record the effective configuration, native results and the distinctions between WCAG, best-practice and experimental checks when applicable. | The engine only inspects conditions it can detect within its actual configuration and reach. A clean scan does not validate meaning, usability, every state or an entire criterion. Review incomplete results and inaccessible frames; undertake layers 2–4 and other applicable assessments. |
| **2. Keyboard and Focus Assessment** | Use the plan's manual procedures to investigate keyboard operation, focus, bypass and selected interaction patterns in defined states and tasks. Record observed behaviour and applicable exceptions. | A pass is limited to the procedure and tested scope. Keyboard access alone does not assess pointer, gesture, touch, content meaning, all criteria or assistive-technology output. Record and complete the missing assessments. |
| **3. Extended WCAG Manual Assessment** | Assess applicable success criteria, exceptions and conditions beyond the plan, including semantic meaning, alternatives, responsive presentation, reflow, status messages, media, timing, errors and pointer interactions. Use qualified reviewers and the gaps register to select methods. | Expert review depends on complete scope, suitable methods and recorded evidence; it is not automatically exhaustive or a legal determination. Include full pages, complete processes, accessibility-supported use and non-interference where WCAG conformance is assessed. |
| **4. Assistive Technology Validation** | Observe relevant tasks and states with agreed screen-reader, browser, operating-system and device combinations and other assistive technologies where relevant. Validate exposure and communication of names, roles, values, updates and interactions. | Results apply to the tested versions, settings and journeys; they cannot prove all combinations or every person's experience. AT observations complement criterion assessment and research rather than replacing them. |

The first-stage plan implements selected work in layers 1 and 2. It may record pointers to later work, but it does not itself perform the complete assessments in layers 3 and 4. In particular, semantic accuracy, complete 4.1.2 behaviour, status-message announcements, reflow, pointer gestures, applicable error prevention and time-based media need the additional work described in the gaps register. WCAG 1.3.1 remains partially covered; 4.1.2 substantially covered; and 4.1.3 not covered by the first stage. Related markers are not a substitute for these assessments.

### Select an automation profile

1. For the version-pinned axe-core baseline, follow the [axe-core and keyboard plan](Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md) and its [coverage matrix](WCAG_2.2_Coverage_Matrix.md).
2. For BrowserStack Spectra, use the [rule catalogue](automation/Spectra_Rule_Catalogue.md), [candidate matrix](automation/WCAG_2.2_Spectra_Candidates.md) and [pilot fixtures](automation/Spectra_Pilot.md). Confirm availability, record the scanner version and effective project ruleset, and verify the proposed checks in the configured BrowserStack project. Where assisted testing is used, retain the tool prompt and the tester’s observation for the applicable keyboard, focus or extended manual procedure.
3. For IBM Equal Access, Siteimprove Alfa, QualWeb or HTML_CodeSniffer, start with the [alternative engine candidate matrix](automation/WCAG_2.2_Engine_Candidates.md) and the [mapping validation](automation/Engine_Mapping_Validation.md) and [structure and language validation](automation/Engine_Structure_Validation.md). Use observed fixture results within their recorded rule, version and assertion scope. Test the proposed profile on the product’s actual states and supply the manual or assistive-technology follow-up.

Keep the axe-core plan’s coverage classifications tied to that plan. For any other profile, record the exact rules and conditions that ran and evaluate the remaining gaps against the chosen product scope.

### Execution and handover

1. **Scope and assign:** name the product version, target standard and edition, full pages, complete processes, states, devices, browsers, assistive technologies, exclusions and accountable human owners. Record applicable criteria, sampling rationale and uncertainties. Agree the release gate and evidence requirements before execution.
2. **Collect first-stage evidence:** run the selected and separately classified rule profiles and applicable keyboard and focus procedures. Retain configuration, tool versions, raw findings, state and environment details, manual observations and review decisions as the plan requires. Record unscanned content and errors.
3. **Close assessment gaps:** use the matrix and gaps register to assign criterion-specific manual, assistive-technology, media, pointer, cognitive and platform assessments. Record applicability and valid exceptions; do not infer that omitted or untested work passed. Where relevant, commission research with disabled people under an approved, accessible and safeguarded process.
4. **Review and decide:** link findings to affected user outcomes, observed impact, tests, evidence and relevant criteria. Confirm defects and retest fixes. Escalate unresolved issues and evidence gaps to the authorised decision maker, following the existing governance framework.
5. **Maintain:** reassess affected scope after changes, monitor and review risks and evidence, and update product statements and registers when their basis changes. A release decision is time- and scope-specific, not permanent assurance.

### Roles and decision rights

QA and accessibility specialists prepare and review evidence; engineering and design investigate and remediate; research practitioners plan appropriate research; product or service owners maintain priorities and recommend action. Only the named accountable owner or delegated authority may accept risk or approve an exception within documented authority. Escalate matters beyond that authority or the organisation's thresholds to the designated executive or enterprise-risk authority. An AI agent may organise evidence and recommend action but cannot grant approval, accept risk or assert sign-off without explicit authority. Apply [ATLF-04](Accessibility_Test_Led_Delivery_Framework.md#atlf-04-governance-roles-and-decision-rights) for the full decision and escalation rules.

## 2. Relationship Between Evidence and Conformance

| Concept | Meaning | Governance implication |
| --- | --- | --- |
| **Evidence** | A retained observation or artefact, such as an axe result, manual note, accessibility-tree inspection or AT output, with its scope, method and environment. | Establish provenance and limitations. An artefact by itself is not a finding that a whole criterion passed. |
| **Finding** | A reviewed observation or potential issue interpreted in context, including a tool's review-needed result. | Confirm applicability and impact; a tool finding can be a false positive, inconclusive or a defect. |
| **Defect** | A confirmed failure to meet an applicable requirement or defined expected outcome, supported by evidence. | Record the affected task, impact, criterion or requirement where justified, owner and remediation status. Distinguish WCAG failures from other defects and recommendations. |
| **Assessment result** | The outcome of a specific defined test for its stated scope and conditions. | Keep individual results and their evidence; no test result automatically establishes another test, a whole criterion or product conformance. |
| **Conformance statement or claim** | A scoped assertion about meeting a standard or its requirements, made by an authorised party on the basis of appropriate evidence. | Review the applicable standard, scope, level, exclusions and all required conformance conditions. A legal or procurement declaration may require additional evidence and authority. |

An **axe pass is not conformance**. A **manual pass is not conformance**. Completing **one assessment layer is not conformance**; even completion of all four layers does not automatically establish it. An individual criterion result must not be conflated with conformance for a full page or complete process.

Use the plan's existing statuses: `pass`, `fail`, `blocked`, `cannot_tell`, `not_tested`, `not_applicable` and `tool_error`. Give a reason for `not_applicable`. A pass means the defined check was performed and its expected result observed within scope. Do not convert `blocked`, `cannot_tell`, `not_tested` or `tool_error` into a pass. A release decision with conditions is a separate decision record, not a `conditional_pass` test status. Preserve raw results, reviewer decisions, dates, environment, build, relevant nodes or states, affected tasks, evidence links and known gaps as appropriate.

For a WCAG 2.2 conformance assessment, determine the applicable level and examine the standard's requirements for full pages, complete processes, accessibility-supported ways of using technology and non-interference, including applicable conforming alternate versions and exceptions. A sampled or excluded scope must be described honestly; it is not evidence of exhaustive conformance for untested content. User-outcome research and lived-experience evidence add important insight but do not erase standards failures or independently establish conformance.

## 3. Coverage Model

The matrix classifications describe **what the plan is designed to assess**, not a completed product assessment, percentage, pass rate, severity or conformance verdict. A mapping identifies a possible relationship to a criterion; it does not establish all its conditions, exceptions or implementations. Coverage is conditional on the procedure actually being performed and the configured rule actually running in the relevant state. Record uncertainty and use the lower classification where evidence is insufficient.

| Classification | Interpretation | Governance decision |
| --- | --- | --- |
| **Direct Coverage** | A purpose-built plan procedure directly addresses core criterion conditions within its documented bounds. | Verify execution, applicability, scope and exceptions; commission any missing assessment. Do not convert the label into a criterion pass or conformance claim. |
| **Substantial Coverage** | Several checks address a broad range of relevant conditions, with significant gaps remaining; no percentage is implied. | Identify and assign missing conditions and expert or AT work before a criterion conclusion. Preserve separate results. |
| **Partial Coverage** | Defined checks assess selected conditions only. | Maintain an owned gap for the other applicable conditions; complete expert assessment before making a broader claim. |
| **Incidental Evidence** | An activity can reveal a related risk but does not assess the criterion's core conditions. | Treat it as a lead or context and commission a criterion-specific assessment where applicable. |
| **Not Covered** | The plan supplies no criterion-specific assessment. | Register and assign separate assessment, or document an evidence-based applicability decision. |
| **Outside Scope** | The required assessment is explicitly deferred or outside this first-stage plan. | Track it separately even if related indicators exist; determine applicability and required method. Outside scope does not mean not applicable. |

Not Covered and Outside Scope are separately labelled in the matrix; both require a decision and assessment where applicable. A criterion may be legally or technically applicable even where it has no first-stage test. Refer to the matrix for the current criterion-by-criterion classification and the gaps register for recommended follow-up.

## 4. Release Decision Framework

Set release gates and escalation thresholds in advance under the existing governance framework. Review tested and untested scope, evidence quality, affected user tasks, severity basis, known barriers, remediation and retest status, and decision authority. The accountable owner decides whether to release within their delegated authority; a decision to release does not imply a conformance or legal compliance claim.

| Item | Meaning and treatment |
| --- | --- |
| **WCAG defect** | A confirmed failure of an applicable WCAG requirement. Record the criterion, observed evidence, affected scope and user impact; track remediation and retest. A tool failure is not automatically a confirmed criterion failure. |
| **Best-practice finding** | A departure from a recommended practice that is not automatically a WCAG failure. Review its actual user impact, classify separately and assign action according to risk; map a criterion only when evidence supports it. |
| **Experimental finding** | A result from the separate experimental rule profile. Validate the rule's behaviour and manually investigate the underlying issue; keep it separate from baseline results and do not automatically treat it as a release-gate failure or a WCAG pass. |
| **Accepted risk** | An authorised decision to tolerate a documented residual risk for a defined period, with rationale, affected users and tasks, alternatives, owner, mitigations, monitoring, review and expiry or review date. Escalate beyond delegated authority. **Accepted defects remain defects and their test results remain failures.** Acceptance does not create an exception under WCAG or support an otherwise unsupported claim. |
| **Exception** | Distinguish a valid exception within a specific standard from an organisational exception accepting an unresolved failure or disadvantage. For a standard exception, record the actual criterion condition and supporting evidence. An organisational exception requires authorised approval, ownership, mitigation, monitoring and review; it does not change the test result or override law, contract or the standard. |

A false positive, a valid criterion exception, an accepted defect, an evidence-based departure and untested content are different records. Apply the delivery framework's evidence, claim limits, decision rights and escalation requirements to proposed departures. Retest fixes before closing defects; do not use acceptance to hide unresolved failure.

## 5. Accessibility Statement Readiness

An accessibility statement, a procurement response, an Accessibility Conformance Report (ACR), an EN 301 549 review and a WCAG conformance claim have different purposes and requirements. None is established by the first-stage plan alone. A truthful scoped report may describe incomplete work and known barriers; do not withhold known limitations or turn incomplete assessment into a claim of conformance.

For every reporting purpose, retain product/version and scope, target standards and editions, assessment dates and methods, the assessor and review authority, actual results, relevant evidence, unresolved defects and user impact, exclusions, missing tests, valid exceptions, retest status and an owner and review date. Confirm what the intended audience and applicable obligations require before approving language.

| Output | Additional evidence and review before an appropriately scoped output |
| --- | --- |
| **Internal accessibility statement** | State the assessed product and journeys, methods, actual results, limitations, outstanding assessments, barriers, owners and review date. Use qualified human review. Label an interim statement as incomplete and avoid implying a conformance result. |
| **Procurement declaration** | Establish the contractual and jurisdictional requirements, intended deployment and user journeys. Review current vendor evidence and known issues; independently verify critical journeys where proportionate or required. State dependencies, exclusions, unresolved questions, remediation commitments and the authorised decision. |
| **VPAT preparation** | Select the ITI VPAT® edition and version suitable for the stated requirements. Assess each applicable provision using evidence and the template's instructions; provide accurate explanations, limitations and applicable conformance levels. A completed VPAT is an ACR, not a certification or an automatic pass. Reconcile the template's referenced standards with the edition required for the procurement. |
| **EN 301 549 review** | Identify the applicable edition and clauses for the actual ICT, including relevant requirements beyond web WCAG, such as software, documentation or support where applicable. Use its evaluation methods and document clause applicability, results and exceptions. Establish legal or contractual applicability and any harmonisation status separately; a WCAG-only assessment cannot establish EN 301 549 conformance. |
| **WCAG conformance claim** | Obtain sufficient criterion-by-criterion evidence at the declared level and assess the W3C conformance requirements, including full pages, complete processes, accessibility-supported use and non-interference. If a formal claim is made, include the components required by WCAG and have it reviewed by the authorised owner. Unassessed scope or confirmed failures cannot be silently represented as conforming. |

Where information is missing, state the actual evidence and its limits, keep the remaining work open and obtain an appropriate human decision. Do not imply a full assessment, legal declaration or independent certification from a template or from a positive tool result.

## 6. Recommended Accessibility Maturity Model

This is a descriptive planning model, not a certification, scoring system or claim that higher levels automatically establish WCAG conformance. Organisations can have different capabilities across products and teams. Evidence quality, user outcomes and decision rights matter at every level. Research with disabled people and inclusive design should begin early, not wait until a later maturity level.

| Level | Capabilities and strengths | Limitations and next step |
| --- | --- | --- |
| **Level 1 — Automation Only** | Repeatable automated checks can detect selected technical defects and regressions. | Leaves keyboard, meaning, most manual conditions and AT behaviour unverified. Add scoped keyboard and focus testing and retain gaps. |
| **Level 2 — Automation + Keyboard** | Adds defined keyboard and focus procedures to automated evidence. The first-stage plan supports this level within its documented scope. | Still lacks complete WCAG, AT, pointer, media and other assessments. Assign extended assessments and owners. |
| **Level 3 — Structured WCAG Assessment** | Adds criterion-specific expert assessment, applicability decisions, evidence and review of pages and processes. | Conclusions are only as reliable as actual scope, methods and accessibility-support evidence. Establish representative AT verification and close remaining gaps. |
| **Level 4 — Assistive Technology Verification** | Adds planned, recorded AT testing in representative environments and states to the structured assessment. | Coverage remains limited to tested combinations and does not by itself show equivalent real-world outcomes. Include appropriate user research and ongoing monitoring. |
| **Level 5 — Continuous Accessibility Assurance** | Integrates design, development, evidence-led testing, remediation, research, procurement, release governance and monitoring throughout the lifecycle. | Continuous activity can still leave gaps or new regressions. Review scope, evidence and outcomes after change; maintain human decision rights and do not equate maturity with conformance. |

## 7. Repository Governance

### Classifying future additions

Give each addition a clear primary role and identify any secondary role, source, owner, version and limitations. These labels support interpretation; they do not override the repository's existing authority model or create a new executable schema.

| Classification | Purpose | Required distinction |
| --- | --- | --- |
| **Testing Procedure** | Reproducible method with prerequisites, steps, expected result, applicability and evidence needs. | Describe what the procedure actually assesses, its limits and the applicable result statuses; a procedure is not an executed result. |
| **Coverage Mapping** | Relationship between a test, rule or evidence source and a criterion or requirement. | Identify source, version, scope and relationship strength; a mapping is not criterion coverage, a pass or conformance. |
| **Assurance Guidance** | Advice on combining methods, interpreting evidence and identifying gaps. | Mark recommendations, assumptions and limits; do not present guidance as an authoritative test result or legal conclusion. |
| **Governance Material** | Advice or policy on ownership, decisions, escalation, risk and change control. | Identify its authority and relationship to the delivery framework; do not create unapproved decision rights or imply implementation. |

### Change control

Propose changes through reviewable repository changes with a rationale, affected files, source versions, named reviewer and evidence of validation. Before merging, check the canonical authorities and dependent views, preserve traceability, disclose scope and consumer impact, and resolve inconsistencies. Apply the following controls:

| Change | Review and evidence required |
| --- | --- |
| **WCAG mappings** | Check the exact criterion, level, standard edition, applicability and actual test condition against authoritative text. Record whether the relationship is direct, partial or related guidance; update the canonical relationship source where appropriate and reconcile derived views. Never infer full coverage from a mapping. |
| **axe-core versions** | Record old and proposed engine, integration and lockfile versions; inspect upstream rule changes, defaults, applicability, tags and returned result behaviour. Run representative known failures and compare outcomes in controlled fixtures before adopting a new pin. Record compatibility, migration, rollback and documentation impacts. |
| **Rule inventories** | Review every addition, removal, changed ID or enablement setting against the pinned source and intended scope. Reconcile counts, JSON lists, classifications, configuration and affected documentation. Confirm effective execution and account for unknown, disabled or unrun rules; explicitly record exclusions, owners and review dates. |
| **Experimental rules** | Keep them separate from baseline and best-practice reporting. Verify experimental status and behaviour in the selected engine, validate representative cases, record instability and false positives, and require human review before using findings in a gate. Promotion or removal requires explicit review and updated documentation. |
| **Coverage classifications** | Compare actual procedure, rule scope, limitations and authoritative criterion conditions. Use conservative labels, explain changes, review consequences for outstanding assessments, and reconcile the matrix, gaps register and related guidance. No classification change alone establishes a product result. |

When a change affects source, procedure or rule configuration, review the applicable test plans, reporting guidance and downstream exports. Preserve the existing status vocabulary and decision authority. Record outstanding work where evidence or a dependent update is unavailable; do not claim an update has propagated or a check has run without verifying it.

## Sources

- [WCAG 2.2: conformance requirements and claims](https://www.w3.org/TR/WCAG22/#conformance)
- [W3C: Understanding Conformance](https://www.w3.org/WAI/WCAG22/Understanding/conformance)
- [ITI: Voluntary Product Accessibility Template and ACR guidance](https://www.itic.org/voluntary-product-accessibility-template-vpat/)
- [ETSI: EN 301 549 accessibility requirements for ICT products and services](https://www.etsi.org/deliver/etsi_en/301500_301599/301549/04.01.01_60/en_301549v040101p.pdf) — an available edition; establish the version applicable to the specific assessment rather than assuming this is the legally applicable edition.
