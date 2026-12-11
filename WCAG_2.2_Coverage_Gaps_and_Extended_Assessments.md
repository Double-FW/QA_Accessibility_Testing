# WCAG 2.2 Coverage Gaps and Extended Accessibility Assessments

The [Accessibility QA Axe-Core and Keyboard Test Plan](Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md) is intentionally limited to a first stage of accessibility assessment. Completing it does not establish WCAG conformance. Additional accessibility assessment remains necessary before reaching a conformance conclusion or making an accessibility statement, procurement assurance, regulatory or legal claim.

## Purpose and authority

Use this document as the authoritative register **for the outstanding assessment work identified against this particular first-stage plan**, alongside the [WCAG 2.2 Coverage Matrix](WCAG_2.2_Coverage_Matrix.md). The matrix records the plan's coverage classifications; this document records what remains to be assessed and recommends methods. Neither document changes the plan's rule inventories, mappings, procedures, evidence requirements, statuses or governance. The [WCAG 2.2 Recommendation](https://www.w3.org/TR/WCAG22/) remains the authority for success criteria, exceptions and conformance requirements. Resolve discrepancies against the applicable WCAG text and update this register and matrix together through review.

This is a starting register, not a completed product-specific audit, a guaranteed exhaustive catalogue of every implementation or a replacement for a full audit methodology. All 55 active Level A and AA criteria appear below because even a Direct or Substantial Coverage classification does not establish a complete criterion assessment. WCAG 4.1.1 Parsing was removed from WCAG 2.2 and is not an active criterion. Applicability, technology, scope, and valid exceptions must be assessed for each product; a criterion is not inapplicable merely because the first-stage plan does not cover it.

For a different web testing engine, start with the [automation profiles](Accessibility_Assurance_Framework_and_Execution_Model.md#select-an-automation-profile) and determine which gaps remain for the selected rules, environment and product scope. Rule mappings and fixture observations inform that assessment.

## How to use the register

1. Define the product, pages, complete processes, components and states, platform, environments, accessibility-supported technologies and audit purpose. Identify applicable criteria and legitimate exceptions; record exclusions and their rationale.
2. Read each applicable row with the matrix. Retain the plan's original result and evidence; create separate, owned assessments for missing conditions. Include failure, recovery and dynamically loaded states.
3. Assign an appropriately skilled assessor, method, test environment, evidence and review date. Prioritise using the model below. Adapt methods to the product and normative criterion, not only the examples in this register.
4. Record observations, expected and actual results, affected user task, relevant criterion, evidence, applicable exception and outstanding uncertainty. Retest changes and related states. Keep `pass`, `fail`, `blocked`, `cannot_tell`, `not_tested`, `not_applicable` and `tool_error` distinct, as defined in the plan; never turn an unperformed or inconclusive check into a pass.
5. For an audit or claim, reconcile all applicable criterion results against full pages, complete processes, accessibility-supported ways of using technology and non-interference. Escalate incomplete evidence to the responsible human decision maker. This register does not grant sign-off or accept risk.

Coverage levels below reproduce the matrix: Direct Coverage, Substantial Coverage, Partial Coverage, Incidental Evidence, Not Covered and Outside Scope. They describe the plan's potential evidence, not a finding about a product. For this register, Not Covered and Outside Scope are grouped together because both require separate assessment where applicable; Incidental Evidence is grouped with Partial Coverage without changing either classification.

## Not Covered Criteria

These criteria are classified as Not Covered or Outside Scope in the matrix. Related first-stage observations are not criterion assessments. All recommended approaches require expert judgement and product-specific applicability and exception review.

| WCAG 2.2 criterion | Current coverage | Missing coverage | Recommended assessment approach |
| --- | --- | --- | --- |
| 1.2.1 Audio-only and Video-only (Prerecorded) (Level A) | Outside Scope | No test of equivalent alternatives for prerecorded audio-only or video-only content. | Assess applicable alternatives and their equivalence. |
| 1.2.2 Captions (Prerecorded) (Level A) | Outside Scope | A track marker is incidental evidence only; media assessment is outside this plan. | Evaluate caption completeness, accuracy, synchronisation and exceptions. |
| 1.2.3 Audio Description or Media Alternative (Prerecorded) (Level A) | Outside Scope | No assessment of visual information or equivalent media alternatives. | Assess applicable alternatives and their equivalence. |
| 1.2.4 Captions (Live) (Level AA) | Outside Scope | Live captions are explicitly outside the automated result. | Assess live caption provision, accuracy, synchronisation and exceptions. |
| 1.2.5 Audio Description (Prerecorded) (Level AA) | Outside Scope | No assessment of prerecorded audio description. | Assess need, provision, equivalence and exceptions. |
| 1.3.3 Sensory Characteristics (Level A) | Not Covered | No test of instructions relying solely on sensory characteristics. | Review all instructions and necessary alternatives in context. |
| 1.4.5 Images of Text (Level AA) | Not Covered | Alternative text checks do not assess use of images of text. | Identify applicable images of text and assess customisation and essential exceptions. |
| 1.4.10 Reflow (Level AA) | Outside Scope | Related zoom and focus evidence is not a reflow assessment. | Test reflow, scrolling, content, functionality and exceptions at the prescribed dimensions. |
| 2.3.1 Three Flashes or Below Threshold (Level A) | Outside Scope | The plan does not assess flash thresholds. | Assess flashing content and thresholds using suitable methods and expert judgement. |
| 2.4.5 Multiple Ways (Level AA) | Not Covered | No comparison of ways to locate pages. | Assess multiple ways and process exceptions across the set of pages. |
| 2.5.1 Pointer Gestures (Level A) | Outside Scope | A keyboard alternative does not test pointer-specific gesture requirements. | Assess multipoint and path-based gestures, single-pointer alternatives and essential exceptions. |
| 2.5.2 Pointer Cancellation (Level A) | Outside Scope | Keyboard operation is not a pointer cancellation test. | Assess pointer events, abort, undo, reversal and essential exceptions. |
| 2.5.4 Motion Actuation (Level A) | Outside Scope | Keyboard operation does not assess device or user motion alternatives. | Assess motion-triggered functions, disabling, alternatives and exceptions. |
| 2.5.7 Dragging Movements (Level AA) | Outside Scope | Keyboard alternatives alone do not establish a single-pointer alternative. | Test dragging alternatives using a single pointer without dragging and assess exceptions. |
| 3.2.3 Consistent Navigation (Level AA) | Not Covered | No assessment of repeated navigation across a set of pages. | Compare relative order and user-initiated changes across the applicable page set. |
| 3.2.4 Consistent Identification (Level AA) | Not Covered | No assessment of consistent identification across a set of pages. | Compare components with the same functionality across the applicable page set. |
| 3.2.6 Consistent Help (Level A) | Not Covered | No assessment of relative ordering of repeated help mechanisms. | Review applicable help mechanisms and order across the page set and exceptions. |
| 3.3.3 Error Suggestion (Level AA) | Not Covered | Focus continuity does not assess whether correction suggestions are provided. | Assess useful suggestions, known corrections and security or purpose exceptions. |
| 3.3.4 Error Prevention (Legal, Financial, Data) (Level AA) | Outside Scope | Operational keyboard access is not an assessment of reversibility, checking or confirmation. | Assess applicable transactions, safeguards and criterion conditions. |
| 3.3.7 Redundant Entry (Level A) | Not Covered | Keyboard data entry does not assess repeated-entry safeguards. | Assess repeated information in the same process, available population or selection, and exceptions. |
| 3.3.8 Accessible Authentication (Minimum) (Level AA) | Not Covered | Keyboard operation alone does not assess cognitive-function tests or alternatives. | Assess each authentication step, alternatives, mechanisms, object recognition and personal-content exceptions. |
| 4.1.3 Status Messages (Level AA) | Not Covered | Status-message assessment is explicitly outside this plan; focus continuity is not an announcement test. | Assess applicable status messages, programmatic identification and assistive-technology delivery without receiving focus. |

## Partially Covered Criteria

These rows include Incidental Evidence as well as Partial Coverage. A selected test or automated indicator cannot establish that all conditions, exceptions or implementations have been evaluated.

| WCAG 2.2 criterion | Current coverage | Missing coverage | Recommended assessment approach |
| --- | --- | --- | --- |
| 1.1.1 Non-text Content (Level A) | Partial Coverage | Checks selected alternative and accessible-name mechanisms. | Assess equivalent purpose, decorative treatment, complex content, exceptions and all non-text content. |
| 1.3.1 Info and Relationships (Level A) | Partial Coverage | Selected structural, table and heading relationships are checked. | Expert review must assess accurate meaning, grouping, instructions, purpose and visual relationships across all content. |
| 1.3.2 Meaningful Sequence (Level A) | Incidental Evidence | Focus traversal and selected structures may reveal sequence problems, but are not a reading-order assessment. | Assess meaningful reading and presentation sequence, including assistive-technology output. |
| 1.3.4 Orientation (Level AA) | Incidental Evidence | Selected signals do not establish orientation support. | Test both orientations, restrictions, functionality and essential exceptions on relevant devices. |
| 1.3.5 Identify Input Purpose (Level AA) | Partial Coverage | Checks selected autocomplete syntax and field patterns. | Review scope, accurate purpose, applicable fields and accessibility-supported implementation. |
| 1.4.1 Use of Color (Level A) | Partial Coverage | Detects selected colour-dependent link patterns. | Review all uses of colour, states, instructions, information and alternatives. |
| 1.4.2 Audio Control (Level A) | Partial Coverage | Detects selected autoplay risks and tests operation of available controls. | Assess sound duration, independently available control, volume and applicable exceptions. |
| 1.4.3 Contrast (Minimum) (Level AA) | Partial Coverage | Measures computable text contrast in inspected states. | Assess uncomputed text, backgrounds, images, states and applicable exceptions. |
| 1.4.4 Resize Text (Level AA) | Partial Coverage | Finds some restrictions and assesses focus in selected states. | Test text resizing to the required extent for loss of content or functionality and exceptions. |
| 1.4.11 Non-text Contrast (Level AA) | Partial Coverage | Assesses the contrast of applicable focus indicators. | Assess other control boundaries, states and graphical objects, adjacent colours and exceptions. |
| 1.4.12 Text Spacing (Level AA) | Partial Coverage | Detects selected inline text-spacing restrictions only. | Apply the specified spacing overrides and assess loss of content or functionality. |
| 1.4.13 Content on Hover or Focus (Level AA) | Partial Coverage | Assesses selected dismissal and persistence conditions for focus-triggered content. | Independently assess hoverability, pointer-triggered content, all conditions and exceptions. |
| 2.2.1 Timing Adjustable (Level A) | Incidental Evidence | Selected refresh risks and operation of existing controls do not assess timing requirements. | Assess all applicable time limits, extension or adjustment mechanisms and exceptions. |
| 2.2.2 Pause, Stop, Hide (Level A) | Partial Coverage | Identifies selected legacy movement and tests operation of available controls. | Review moving, blinking, scrolling and auto-updating content, controls, timing and exceptions. |
| 2.4.1 Bypass Blocks (Level A) | Partial Coverage | Tests the identified bypass mechanism and selected indicators under stated conditions. | Assess applicable repeated blocks and accessibility-supported mechanisms across the full scope, including assistive-technology operation. |
| 2.4.2 Page Titled (Level A) | Partial Coverage | Checks title presence and selected frame naming. | Judge whether each applicable page title describes topic or purpose; frame names are separate. |
| 2.4.3 Focus Order (Level A) | Partial Coverage | Checks logical order and supporting focus-management patterns in tested tasks. | Assess meaningful operation across all pages, states, sequences and relevant accessibility-supported interactions. |
| 2.4.4 Link Purpose (In Context) (Level A) | Partial Coverage | Checks selected link name presence. | Judge each purpose in programmatically determined context and applicable exceptions. |
| 2.4.6 Headings and Labels (Level AA) | Partial Coverage | Detects selected heading and naming patterns. | Human review must assess descriptive headings and labels in their full context. |
| 2.5.3 Label in Name (Level A) | Partial Coverage | The experimental rule provides limited assistance only; baseline rules do not test visible-label inclusion. | Compare visible labels and accessible names for all applicable controls, naming mechanisms and exceptions. |
| 2.5.8 Target Size (Minimum) (Level AA) | Partial Coverage | Selected size and spacing conditions are detectable if the rule is enabled. | Check applicable targets, geometry, spacing, exceptions and any untested cases. |
| 3.1.1 Language of Page (Level A) | Partial Coverage | Checks for selected language metadata and valid values. | Fluent review must verify the actual default language and correct declaration. |
| 3.1.2 Language of Parts (Level AA) | Partial Coverage | Checks selected language values, not every change in language. | A fluent reviewer must identify and verify changes and exceptions. |
| 3.3.1 Error Identification (Level A) | Incidental Evidence | Focus and semantic checks can expose related risks but do not assess error identification. | Assess identification of errors and their text descriptions across inputs and states. |
| 3.3.2 Labels or Instructions (Level A) | Partial Coverage | Checks selected form labelling patterns and name presence. | Review visible labels, required instructions, completeness and appropriateness for user input. |

## Remaining work for Direct and Substantial Coverage

These criteria have direct procedures or broad selected checks in the plan. They still need independent review of applicability, complete scope, exceptions, supporting evidence and any conditions the plan does not establish. Do not interpret these rows as a criterion pass.

| WCAG 2.2 criterion | Current coverage | Missing coverage | Recommended assessment approach |
| --- | --- | --- | --- |
| 2.1.1 Keyboard (Level A) | Direct Coverage | Direct procedures assess keyboard operation and keystroke timing for defined functions. | Confirm full applicable functions, states, environments and path-dependent exceptions; do not infer a product-wide pass. |
| 2.1.2 No Keyboard Trap (Level A) | Direct Coverage | Direct procedures assess keyboard exit and instructions for non-standard exits. | Check all applicable components, modal states, embedded content and exit instructions. |
| 2.1.4 Character Key Shortcuts (Level A) | Direct Coverage | Direct procedure assesses the listed safeguards for applicable character-only shortcuts. | Identify all shortcuts and verify safeguards, scope and relevant exceptions. |
| 2.4.7 Focus Visible (Level AA) | Direct Coverage | Direct keyboard procedure assesses visible focus in a mode of operation. | Assess all applicable components, states and environments; visibility is distinct from focus contrast. |
| 2.4.11 Focus Not Obscured (Minimum) (Level AA) | Direct Coverage | Direct procedure assesses complete obscuration by author-created content, including the criterion notes. | Evaluate applicable components, overlays, scroll positions, responsive states and exceptions. |
| 3.2.1 On Focus (Level A) | Direct Coverage | Direct procedure checks whether receiving focus causes a change of context. | Assess all applicable components and accurately distinguish context changes from content updates. |
| 3.2.2 On Input (Level A) | Direct Coverage | Direct procedure checks changes of setting and advance advice. | Assess all applicable inputs, context changes and the adequacy of prior advice. |
| 4.1.2 Name, Role, Value (Level A) | Substantial Coverage | The plan checks a broad range of selected name, role and ARIA patterns and related operability; this breadth remains incomplete. | Experts must assess correctness of semantics, values, state changes, notifications, behaviour, accessibility API exposure and assistive-technology interpretation. |

## WCAG 1.3.1 Semantic Accuracy

**Current coverage: Partial Coverage.** AUTO-01 and AUTO-02 check selected structural and table relationships; AUTO-03 and selected experimental checks flag heading or table patterns. A structure can exist and be syntactically valid while conveying the wrong meaning: for example, a visually grouped set of controls may have a technically valid but misleading group name, or a table header may be associated with the wrong cells. Existence, validity and meaning are separate questions.

For each relevant state, compare the visual presentation, instructions, order and intended relationships with the programmatic structure. Inspect headings, lists, groups, labels, tables, descriptions, errors and other visual cues. Examine the accessibility tree and check representative assistive-technology output. Document missing or misleading relationships, affected tasks and exceptions; a clean automated scan is not semantic approval.

## WCAG 4.1.2 Assistive Technology Verification

**Current coverage: Substantial Coverage.** AUTO-08 and related checks provide broad but incomplete evidence of selected names, roles, states and properties. Valid ARIA syntax or a present accessible name does not establish that the role represents the control correctly, that state values stay synchronised, that changes reach accessibility APIs or that assistive technology exposes the result in a usable way.

Inspect each relevant control's name, role, value and state in the accessibility tree, then operate it with supported browser and assistive-technology combinations. Compare initial, focused, expanded, selected, checked, disabled, invalid and changed states as applicable. Verify that relevant changes are programmatically available and can be communicated; record observed output and versions rather than assuming identical announcements across products. Review keyboard operability separately. Investigate conflicting results and untested combinations before any broader conclusion.

## WCAG 4.1.3 Status Messages

**Current coverage: Not Covered; outside the first-stage scope.** Focus-T11 checks continuity and records status-message announcements as a separate assessment. Focus remaining in place does not show that a status message has been programmatically identified or made available to assistive technology without receiving focus.

Identify applicable success, waiting, progress, result and error messages that do not themselves take focus. Trigger each from a realistic task while focus remains where the task requires it. Inspect the accessibility tree and applicable status or live-region semantics, then observe whether supported screen readers can present the message without focus. Test insertion and updates, repeated messages, asynchronous timing and error recovery where relevant. Capture the trigger, message, focus, DOM or accessibility evidence, actual announcement, environment and any uncertainty. Distinguish a status message from a dialog or another focus-moving context change. Investigate missing, duplicated, stale or disruptive output and assess the actual criterion and applicable context.

## WCAG 1.4.10 Reflow

**Current coverage: Outside Scope.** AUTO-13 can detect some viewport restrictions, and focus may be observed in agreed responsive states. Neither demonstrates reflow or freedom from lost information, functionality or unnecessary two-dimensional scrolling.

Test the applicable content at the criterion's equivalent dimensions: 320 CSS pixels wide for vertically scrolling content and 256 CSS pixels high for horizontally scrolling content. A 1280 CSS pixel starting viewport at 400% browser zoom is one way to reach 320 CSS pixels; confirm the effective viewport rather than assuming a zoom setting alone establishes it. Complete tasks, including menus, overlays, forms, errors and recovery, using keyboard and relevant input methods. Check content, controls, reading and scrolling; assess the exception for parts requiring two-dimensional layout without exempting the entire page. Record dimensions, zoom, browser, states, evidence and exceptions.

## Extended Manual Assessments

In addition to the criterion rows, build a scoped manual schedule covering semantic accuracy and reading order; alternatives for meaningful content; colour and contrast; labels, instructions and errors; timing and motion; focus and keyboard recovery; navigation consistency; and all applicable complete processes. Exercise ordinary, empty, error, interrupted and recovery states. Combine objective inspection with expert judgement; record unresolved questions rather than filling gaps by inference.

## Assistive Technology Assessments

Agree and record a representative support matrix of actual browser, operating system, assistive technology and version combinations. Select combinations relevant to the product and users; do not imply an untested combination is supported. Assess screen-reader navigation by headings, landmarks and reading order; name, role, value and state; forms and errors; dialogs and dynamic updates; and completion of important journeys. Where applicable also assess magnification, speech input and other supported technologies. Record steps, expected behaviour, observed output, version, user task and affected state. These observations complement, but do not replace, criterion-specific analysis or research with disabled people.

## Mobile and Touch Assessments

Test relevant responsive web and, if separately in scope, native app experiences on representative devices and orientations. Record device, OS, browser or app version, viewport, input and assistive technology. Exercise touch targets, spacing, pointer cancellation, single-pointer alternatives to gestures and dragging, motion actuation, orientation and keyboard or switch access as applicable. Use the applicable WCAG criterion and documented exceptions; the plan's keyboard alternative does not itself satisfy pointer-specific criteria. Assess mobile screen readers and platform accessibility settings separately. Native app assessment may require additional platform standards and is not automatically covered by web WCAG testing.

## Multimedia Assessments

Inventory prerecorded and live audio, video and synchronised media, including controls and embedded players. Determine applicable criteria and exceptions. Evaluate captions for completeness, accuracy and synchronisation; assess live captions; audio description and alternatives for visual information; and transcripts or alternatives for audio-only and video-only content as appropriate. Test audio control and keyboard operation of player controls. Inspect representative content and maintain an owned process for the remaining media: a caption-track marker alone says nothing about content quality, and passing a player check does not assess every media asset.

## Cognitive and Instructional Assessments

Review task instructions, sensory references, labels, help consistency, error identification and suggestions, confirmation and recovery, repeated entry, timing, and authentication. Evaluate the applicable criteria and exceptions, then consider comprehension, memory load, predictable language and task complexity as broader accessibility assurance. WCAG conformance alone does not establish that an experience works for every neurodivergent person. Plan research with people with relevant lived experience using an appropriately approved, accessible and safeguarded research process; simulated personas or expert opinion are not substitutes for participant evidence.

## Recommended Extended Assessment Inventory

Use this inventory to create owned, product-specific tests; it is not a claim that any test has been run. An assessment may contribute to several criteria and must retain separate criterion conclusions.

| Assessment | Minimum activity | Typical evidence and scope |
| --- | --- | --- |
| Screen readers | Navigate and complete representative tasks; inspect semantics, state changes, errors and recovery. | Browser/OS/AT versions, steps, observed output, accessibility-tree evidence and untested combinations. |
| Responsive layouts | Exercise key journeys and states across agreed viewport sizes and orientations. | Dimensions, devices, screenshots where authorised, clipping or lost controls, and exclusions. |
| Reflow | Apply the criterion dimensions and assess loss and two-dimensional scrolling. | Effective CSS viewport, zoom, content and functionality, relevant exceptions. |
| Zoom and text resize | Test applicable browser zoom and text resizing separately; complete tasks and inspect loss. | Setting, viewport, browser, actual result and outstanding exceptions. |
| Text spacing | Apply all specified spacing overrides together and check loss of content or functionality. | Override values, content states, screenshots or observations, and exceptions. |
| Status messages | Trigger applicable updates without moving focus and verify programmatic identification and delivery. | Trigger, focus, message, output, environment and results per state. |
| Live regions | Inspect markup and observe insertion, updates and repeats with supported AT. | Region semantics, timing, expected and observed output; assess whether 4.1.3 applies to each message. |
| Multimedia | Assess captions, descriptions and alternatives for applicable prerecorded and live media. | Media inventory, representative samples, quality findings, timing, exceptions and unreviewed assets. |
| Pointer interaction | Test target size and spacing, cancellation, and equivalent single-pointer operations. | Device, pointer type, measured geometry, actions and exceptions. |
| Gesture interaction | Test alternatives for multipoint and path-based gestures and dragging. | Gesture, alternative, input method, results and essential-function exceptions. |
| Mobile interaction | Test responsive and mobile interactions, orientation, touch and mobile assistive technology. | Device, OS, browser/app, input method, settings and states. |
| Cognitive and instructional review | Assess instructions, errors, help, timing, repeated entry and authentication, then plan appropriate user research. | Criteria, tasks, observations, participants and methods where authorised, and unresolved questions. |

## Prioritisation Model

Priority describes the assessment purpose, not a severity score, automatic legal determination or permission to omit applicable criteria. Assign named owners and dates, document rationale, and retain unresolved risks and evidence gaps. Triage by user impact, affected journeys, likelihood, prevalence of exposure and dependencies within each priority; an item may move earlier when evidence or risk warrants it.

| Priority | When to use | Decision and evidence |
| --- | --- | --- |
| Essential for Conformance | Every applicable WCAG 2.2 A/AA condition needed for the stated conformance target, including work already partly assessed by the plan. | Complete appropriate assessment of all applicable criteria, full pages and complete processes; assess exceptions, accessibility support and non-interference. Unassessed conditions remain outstanding. |
| Recommended for Accessibility Assurance | Work that improves confidence in real-world use beyond the minimum or addresses important user needs, including representative AT combinations and ethically conducted research where relevant. | Agree scope with a human owner, record methods and participants or environments, and distinguish research findings from formal conformance results. AT testing can also be essential where needed to establish accessibility-supported use; it is not automatically optional. |
| Optional Additional Assurance | Extra checks beyond the agreed target and evidence needs, such as additional non-required environment combinations or exploratory evaluations. | Record the reason, owner, limits and any deferred work. Do not put applicable requirements or necessary evidence here merely to reduce effort. |

## Moving Towards a Full Audit

1. Establish an audit scope and criteria, platform and technology baseline, support assumptions, complete journeys, responsible reviewers and evidence model.
2. Reuse valid first-stage evidence within its actual limits. Identify which criterion conditions and states still require examination using this register and the matrix.
3. Design and execute the extended assessments with qualified reviewers, appropriate tooling and representative assistive technology. Log untested scope and exceptions with reasons; do not assume a method guarantees coverage.
4. Review findings and applicable exceptions against WCAG, retest fixes, and reconcile all evidence across pages, processes, accessibility-supported use and non-interference. Escalate gaps and decisions to the accountable human owner.
5. Prepare any statement or claim only from the complete, appropriately scoped assessment and governance process. Legal compliance and user outcomes require their own consideration; this document is not legal advice, a conformance declaration or an audit result.
