# WCAG 2.2 Coverage Matrix for the Accessibility QA Axe-Core and Keyboard Test Plan

## Purpose and source

This matrix describes the potential evidence supplied by the [Accessibility QA axe-core and keyboard test plan](Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md). It assesses the plan's defined activities, not a product, test execution or conformance outcome. It uses the [W3C WCAG 2.2 Recommendation](https://www.w3.org/TR/WCAG22/) for criterion numbering, exact titles and levels. Criterion 4.1.1 Parsing is obsolete and removed from WCAG 2.2 and is therefore not included as an active A/AA criterion.

For a different web testing engine, use the [Spectra candidate matrix](automation/WCAG_2.2_Spectra_Candidates.md) or [alternative engine candidate matrix](automation/WCAG_2.2_Engine_Candidates.md). Check the selected rules and retained evidence against the [assurance framework](Accessibility_Assurance_Framework_and_Execution_Model.md#select-an-automation-profile). The classifications below apply to the axe-core and keyboard plan.

## Methodology and coverage classifications

Each row is a conservative judgement of how much the plan's stated procedures and rule profiles address the criterion, assuming they are properly configured and carried out in relevant states. Coverage describes the design of this plan, not a measured percentage or a result. If the relevant activity is not performed, cannot run, is not applicable, is blocked or lacks evidence, report its actual result under the plan's status model; the matrix classification does not change that result. Where uncertain, use the lower category.

| Classification | Meaning in this matrix |
| --- | --- |
| Direct Coverage | A purpose-built plan procedure directly assesses the criterion's core conditions, subject to scope, applicability, exceptions and expert judgement. It is not a conformance determination. |
| Substantial Coverage | Multiple defined checks address a broad range of relevant conditions, but significant aspects remain unassessed. It does not imply a quantified percentage or a criterion pass. |
| Partial Coverage | Defined checks address some criterion-specific conditions, with material conditions or judgements remaining. |
| Incidental Evidence | An activity may reveal a related risk or provide contextual evidence, but is not designed to assess the criterion's core conditions. |
| Not Covered | The plan provides no criterion-specific assessment. A related activity may exist but is insufficient even for an assessment. |
| Outside Scope | The necessary criterion assessment is outside the plan's first-stage scope. Any incidental marker or related activity is identified but does not change that classification. |

Not Covered and Outside Scope both require separate assessment where applicable. The former highlights the absence of a criterion-specific test; the latter highlights an assessment explicitly deferred or outside the methods of this plan. These labels are not claims that the criterion does not apply to a product.

## Interpreting mappings and results

Criterion references, classifications and rule mappings identify possible evidence, not proof that a criterion was assessed or passed. Automated axe-core findings are evidence about selected rule-detectable conditions; they are not conformance findings. Manual procedures assess only their documented conditions and expected results. A passing test, even one labelled Direct Coverage, does not independently establish criterion conformance, accessibility compliance or legal compliance.

Manual expert evaluation remains necessary for applicability, exceptions, semantic meaning, user experience, complete page and process coverage, accessibility-supported use and assistive-technology behaviour. Actual findings require recorded scope, execution, evidence, review and outstanding work under the plan. This matrix is not a substitute for the additional assessments needed for an accessibility statement, audit conclusion, procurement assurance, regulatory claim or legal declaration. Completing the plan or this matrix does not establish WCAG conformance.

WCAG **1.3.1 is partially covered**, **4.1.2 is substantially covered** and **4.1.3 is not covered**. Reflow, Pointer Gestures, Error Prevention (Legal, Financial, Data), Status Messages and time-based media requirements remain outside the plan's assessment scope. Selected media markers and related keyboard or focus evidence do not amount to those assessments. In particular, 4.1.3 is listed as Not Covered and is also explicitly outside scope.

## Summary of classifications

The lists below classify the plan, not any product. Titles and further details are in the criterion tables. Direct and substantial categories still require manual expert evaluation and cannot be used as conformance conclusions.

| Classification | Number of active A/AA criteria | Criteria |
| --- | ---: | --- |
| Direct Coverage | 7 | 2.1.1, 2.1.2, 2.1.4, 2.4.7, 2.4.11, 3.2.1, 3.2.2 |
| Substantial Coverage | 1 | 4.1.2 |
| Partial Coverage | 21 | 1.1.1, 1.3.1, 1.3.5, 1.4.1, 1.4.2, 1.4.3, 1.4.4, 1.4.11, 1.4.12, 1.4.13, 2.2.2, 2.4.1, 2.4.2, 2.4.3, 2.4.4, 2.4.6, 2.5.3, 2.5.8, 3.1.1, 3.1.2, 3.3.2 |
| Incidental Evidence | 4 | 1.3.2, 1.3.4, 2.2.1, 3.3.1 |
| Not Covered | 10 | 1.3.3, 1.4.5, 2.4.5, 3.2.3, 3.2.4, 3.2.6, 3.3.3, 3.3.7, 3.3.8, 4.1.3 |
| Outside Scope | 12 | 1.2.1, 1.2.2, 1.2.3, 1.2.4, 1.2.5, 1.4.10, 2.3.1, 2.5.1, 2.5.2, 2.5.4, 2.5.7, 3.3.4 |

Total: **55 active criteria**. The Not Covered and Outside Scope rows are disjoint for counting purposes; both require separate assessment where applicable.

## Principle 1: Perceivable

### Guideline 1.1: Text Alternatives

| Success criterion | Level | Classification | Supporting plan components | Coverage explanation | Remaining limitations and expert evaluation |
| --- | --- | --- | --- | --- | --- |
| 1.1.1 Non-text Content | A | Partial Coverage | AUTO-11; AUTO-05; AUTO-08 | Checks selected alternative and accessible-name mechanisms. | Assess equivalent purpose, decorative treatment, complex content, exceptions and all non-text content. |

### Guideline 1.2: Time-based Media

| Success criterion | Level | Classification | Supporting plan components | Coverage explanation | Remaining limitations and expert evaluation |
| --- | --- | --- | --- | --- | --- |
| 1.2.1 Audio-only and Video-only (Prerecorded) | A | Outside Scope | None | No test of equivalent alternatives for prerecorded audio-only or video-only content. | Assess applicable alternatives and their equivalence. |
| 1.2.2 Captions (Prerecorded) | A | Outside Scope | AUTO-15 caption-track marker | A track marker is incidental evidence only; media assessment is outside this plan. | Evaluate caption completeness, accuracy, synchronisation and exceptions. |
| 1.2.3 Audio Description or Media Alternative (Prerecorded) | A | Outside Scope | None | No assessment of visual information or equivalent media alternatives. | Assess applicable alternatives and their equivalence. |
| 1.2.4 Captions (Live) | AA | Outside Scope | AUTO-15 related guidance only | Live captions are explicitly outside the automated result. | Assess live caption provision, accuracy, synchronisation and exceptions. |
| 1.2.5 Audio Description (Prerecorded) | AA | Outside Scope | None | No assessment of prerecorded audio description. | Assess need, provision, equivalence and exceptions. |

### Guideline 1.3: Adaptable

| Success criterion | Level | Classification | Supporting plan components | Coverage explanation | Remaining limitations and expert evaluation |
| --- | --- | --- | --- | --- | --- |
| 1.3.1 Info and Relationships | A | Partial Coverage | AUTO-01, AUTO-02, AUTO-03; experimental table and heading checks | Selected structural, table and heading relationships are checked. | Expert review must assess accurate meaning, grouping, instructions, purpose and visual relationships across all content. |
| 1.3.2 Meaningful Sequence | A | Incidental Evidence | Focus-T01; AUTO-01 | Focus traversal and selected structures may reveal sequence problems, but are not a reading-order assessment. | Assess meaningful reading and presentation sequence, including assistive-technology output. |
| 1.3.3 Sensory Characteristics | A | Not Covered | None | No test of instructions relying solely on sensory characteristics. | Review all instructions and necessary alternatives in context. |
| 1.3.4 Orientation | AA | Incidental Evidence | AUTO-13 experimental orientation assistance | Selected signals do not establish orientation support. | Test both orientations, restrictions, functionality and essential exceptions on relevant devices. |
| 1.3.5 Identify Input Purpose | AA | Partial Coverage | AUTO-10 autocomplete-valid | Checks selected autocomplete syntax and field patterns. | Review scope, accurate purpose, applicable fields and accessibility-supported implementation. |

### Guideline 1.4: Distinguishable

| Success criterion | Level | Classification | Supporting plan components | Coverage explanation | Remaining limitations and expert evaluation |
| --- | --- | --- | --- | --- | --- |
| 1.4.1 Use of Color | A | Partial Coverage | AUTO-12 link-in-text distinction | Detects selected colour-dependent link patterns. | Review all uses of colour, states, instructions, information and alternatives. |
| 1.4.2 Audio Control | A | Partial Coverage | AUTO-15 autoplay rule; Keyboard-T01 | Detects selected autoplay risks and tests operation of available controls. | Assess sound duration, independently available control, volume and applicable exceptions. |
| 1.4.3 Contrast (Minimum) | AA | Partial Coverage | AUTO-12 colour-contrast | Measures computable text contrast in inspected states. | Assess uncomputed text, backgrounds, images, states and applicable exceptions. |
| 1.4.4 Resize Text | AA | Partial Coverage | AUTO-13 viewport rules; Focus-T02 and Focus-T03 in agreed zoom states | Finds some restrictions and assesses focus in selected states. | Test text resizing to the required extent for loss of content or functionality and exceptions. |
| 1.4.5 Images of Text | AA | Not Covered | AUTO-11 alternatives only | Alternative text checks do not assess use of images of text. | Identify applicable images of text and assess customisation and essential exceptions. |
| 1.4.10 Reflow | AA | Outside Scope | AUTO-13 related guidance; selected focus checks at agreed responsive states | Related zoom and focus evidence is not a reflow assessment. | Test reflow, scrolling, content, functionality and exceptions at the prescribed dimensions. |
| 1.4.11 Non-text Contrast | AA | Partial Coverage | Focus-T08 | Assesses the contrast of applicable focus indicators. | Assess other control boundaries, states and graphical objects, adjacent colours and exceptions. |
| 1.4.12 Text Spacing | AA | Partial Coverage | AUTO-13 | Detects selected inline text-spacing restrictions only. | Apply the specified spacing overrides and assess loss of content or functionality. |
| 1.4.13 Content on Hover or Focus | AA | Partial Coverage | Focus-T09 | Assesses selected dismissal and persistence conditions for focus-triggered content. | Independently assess hoverability, pointer-triggered content, all conditions and exceptions. |

## Principle 2: Operable

### Guideline 2.1: Keyboard Accessible

| Success criterion | Level | Classification | Supporting plan components | Coverage explanation | Remaining limitations and expert evaluation |
| --- | --- | --- | --- | --- | --- |
| 2.1.1 Keyboard | A | Direct Coverage | Keyboard-T01, Keyboard-T02; AUTO-17 | Direct procedures assess keyboard operation and keystroke timing for defined functions. | Confirm full applicable functions, states, environments and path-dependent exceptions; do not infer a product-wide pass. |
| 2.1.2 No Keyboard Trap | A | Direct Coverage | Keyboard-T03, Keyboard-T04 | Direct procedures assess keyboard exit and instructions for non-standard exits. | Check all applicable components, modal states, embedded content and exit instructions. |
| 2.1.4 Character Key Shortcuts | A | Direct Coverage | Keyboard-T05 | Direct procedure assesses the listed safeguards for applicable character-only shortcuts. | Identify all shortcuts and verify safeguards, scope and relevant exceptions. |

### Guideline 2.2: Enough Time

| Success criterion | Level | Classification | Supporting plan components | Coverage explanation | Remaining limitations and expert evaluation |
| --- | --- | --- | --- | --- | --- |
| 2.2.1 Timing Adjustable | A | Incidental Evidence | AUTO-16; Keyboard-T01 | Selected refresh risks and operation of existing controls do not assess timing requirements. | Assess all applicable time limits, extension or adjustment mechanisms and exceptions. |
| 2.2.2 Pause, Stop, Hide | A | Partial Coverage | AUTO-16; Keyboard-T01 | Identifies selected legacy movement and tests operation of available controls. | Review moving, blinking, scrolling and auto-updating content, controls, timing and exceptions. |

### Guideline 2.3: Seizures and Physical Reactions

| Success criterion | Level | Classification | Supporting plan components | Coverage explanation | Remaining limitations and expert evaluation |
| --- | --- | --- | --- | --- | --- |
| 2.3.1 Three Flashes or Below Threshold | A | Outside Scope | AUTO-16 related guidance only | The plan does not assess flash thresholds. | Assess flashing content and thresholds using suitable methods and expert judgement. |

### Guideline 2.4: Navigable

| Success criterion | Level | Classification | Supporting plan components | Coverage explanation | Remaining limitations and expert evaluation |
| --- | --- | --- | --- | --- | --- |
| 2.4.1 Bypass Blocks | A | Partial Coverage | Keyboard-T06; AUTO-04; Focus-T07 | Tests the identified bypass mechanism and selected indicators under stated conditions. | Assess applicable repeated blocks and accessibility-supported mechanisms across the full scope, including assistive-technology operation. |
| 2.4.2 Page Titled | A | Partial Coverage | AUTO-06; AUTO-09 | Checks title presence and selected frame naming. | Judge whether each applicable page title describes topic or purpose; frame names are separate. |
| 2.4.3 Focus Order | A | Partial Coverage | Focus-T01, Focus-T06, Focus-T10, Focus-T11 | Checks logical order and supporting focus-management patterns in tested tasks. | Assess meaningful operation across all pages, states, sequences and relevant accessibility-supported interactions. |
| 2.4.4 Link Purpose (In Context) | A | Partial Coverage | AUTO-05 | Checks selected link name presence. | Judge each purpose in programmatically determined context and applicable exceptions. |
| 2.4.5 Multiple Ways | AA | Not Covered | None | No comparison of ways to locate pages. | Assess multiple ways and process exceptions across the set of pages. |
| 2.4.6 Headings and Labels | AA | Partial Coverage | AUTO-03; AUTO-08; AUTO-10 | Detects selected heading and naming patterns. | Human review must assess descriptive headings and labels in their full context. |
| 2.4.7 Focus Visible | AA | Direct Coverage | Focus-T02; Focus-T07 | Direct keyboard procedure assesses visible focus in a mode of operation. | Assess all applicable components, states and environments; visibility is distinct from focus contrast. |
| 2.4.11 Focus Not Obscured (Minimum) | AA | Direct Coverage | Focus-T03 | Direct procedure assesses complete obscuration by author-created content, including the criterion notes. | Evaluate applicable components, overlays, scroll positions, responsive states and exceptions. |

### Guideline 2.5: Input Modalities

| Success criterion | Level | Classification | Supporting plan components | Coverage explanation | Remaining limitations and expert evaluation |
| --- | --- | --- | --- | --- | --- |
| 2.5.1 Pointer Gestures | A | Outside Scope | Keyboard-T01 alternative keyboard operation | A keyboard alternative does not test pointer-specific gesture requirements. | Assess multipoint and path-based gestures, single-pointer alternatives and essential exceptions. |
| 2.5.2 Pointer Cancellation | A | Outside Scope | Keyboard-T01 keyboard operation | Keyboard operation is not a pointer cancellation test. | Assess pointer events, abort, undo, reversal and essential exceptions. |
| 2.5.3 Label in Name | A | Partial Coverage | AUTO-08; experimental label-content-name-mismatch | The experimental rule provides limited assistance only; baseline rules do not test visible-label inclusion. | Compare visible labels and accessible names for all applicable controls, naming mechanisms and exceptions. |
| 2.5.4 Motion Actuation | A | Outside Scope | Keyboard-T01 alternative keyboard operation | Keyboard operation does not assess device or user motion alternatives. | Assess motion-triggered functions, disabling, alternatives and exceptions. |
| 2.5.7 Dragging Movements | AA | Outside Scope | Keyboard-T01 keyboard alternative | Keyboard alternatives alone do not establish a single-pointer alternative. | Test dragging alternatives using a single pointer without dragging and assess exceptions. |
| 2.5.8 Target Size (Minimum) | AA | Partial Coverage | AUTO-14 target-size | Selected size and spacing conditions are detectable if the rule is enabled. | Check applicable targets, geometry, spacing, exceptions and any untested cases. |

## Principle 3: Understandable

### Guideline 3.1: Readable

| Success criterion | Level | Classification | Supporting plan components | Coverage explanation | Remaining limitations and expert evaluation |
| --- | --- | --- | --- | --- | --- |
| 3.1.1 Language of Page | A | Partial Coverage | AUTO-07 | Checks for selected language metadata and valid values. | Fluent review must verify the actual default language and correct declaration. |
| 3.1.2 Language of Parts | AA | Partial Coverage | AUTO-07 | Checks selected language values, not every change in language. | A fluent reviewer must identify and verify changes and exceptions. |

### Guideline 3.2: Predictable

| Success criterion | Level | Classification | Supporting plan components | Coverage explanation | Remaining limitations and expert evaluation |
| --- | --- | --- | --- | --- | --- |
| 3.2.1 On Focus | A | Direct Coverage | Focus-T04 | Direct procedure checks whether receiving focus causes a change of context. | Assess all applicable components and accurately distinguish context changes from content updates. |
| 3.2.2 On Input | A | Direct Coverage | Focus-T05 | Direct procedure checks changes of setting and advance advice. | Assess all applicable inputs, context changes and the adequacy of prior advice. |
| 3.2.3 Consistent Navigation | AA | Not Covered | None | No assessment of repeated navigation across a set of pages. | Compare relative order and user-initiated changes across the applicable page set. |
| 3.2.4 Consistent Identification | AA | Not Covered | None | No assessment of consistent identification across a set of pages. | Compare components with the same functionality across the applicable page set. |
| 3.2.6 Consistent Help | A | Not Covered | None | No assessment of relative ordering of repeated help mechanisms. | Review applicable help mechanisms and order across the page set and exceptions. |

### Guideline 3.3: Input Assistance

| Success criterion | Level | Classification | Supporting plan components | Coverage explanation | Remaining limitations and expert evaluation |
| --- | --- | --- | --- | --- | --- |
| 3.3.1 Error Identification | A | Incidental Evidence | Focus-T11; AUTO-08 | Focus and semantic checks can expose related risks but do not assess error identification. | Assess identification of errors and their text descriptions across inputs and states. |
| 3.3.2 Labels or Instructions | A | Partial Coverage | AUTO-10; AUTO-08 | Checks selected form labelling patterns and name presence. | Review visible labels, required instructions, completeness and appropriateness for user input. |
| 3.3.3 Error Suggestion | AA | Not Covered | Focus-T11 error-path focus only | Focus continuity does not assess whether correction suggestions are provided. | Assess useful suggestions, known corrections and security or purpose exceptions. |
| 3.3.4 Error Prevention (Legal, Financial, Data) | AA | Outside Scope | Keyboard-T01 submission and correction operation | Operational keyboard access is not an assessment of reversibility, checking or confirmation. | Assess applicable transactions, safeguards and criterion conditions. |
| 3.3.7 Redundant Entry | A | Not Covered | Keyboard-T01 data entry | Keyboard data entry does not assess repeated-entry safeguards. | Assess repeated information in the same process, available population or selection, and exceptions. |
| 3.3.8 Accessible Authentication (Minimum) | AA | Not Covered | Keyboard-T01 keyboard operation | Keyboard operation alone does not assess cognitive-function tests or alternatives. | Assess each authentication step, alternatives, mechanisms, object recognition and personal-content exceptions. |

## Principle 4: Robust

### Guideline 4.1: Compatible

| Success criterion | Level | Classification | Supporting plan components | Coverage explanation | Remaining limitations and expert evaluation |
| --- | --- | --- | --- | --- | --- |
| 4.1.2 Name, Role, Value | A | Substantial Coverage | AUTO-08; AUTO-05; AUTO-09; AUTO-10; Keyboard-T01 and focus tests | The plan checks a broad range of selected name, role and ARIA patterns and related operability; this breadth remains incomplete. | Experts must assess correctness of semantics, values, state changes, notifications, behaviour, accessibility API exposure and assistive-technology interpretation. |
| 4.1.3 Status Messages | AA | Not Covered | Focus-T11 records announcements as a separate assessment | Status-message assessment is explicitly outside this plan; focus continuity is not an announcement test. | Assess applicable status messages, programmatic identification and assistive-technology delivery without receiving focus. |
