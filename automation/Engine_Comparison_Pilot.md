# Web accessibility engine comparison pilot

Use the [rule fixtures and protocol](Spectra_Pilot.md) for reproducible comparisons. Start from the user outcome in the [canonical test library](../Canonical%20Test%20Library.md) and the exact WCAG relationship in the [canonical register](../Canonical_WCAG_AA_Relationship_Register.md). The [automated-to-manual cross-reference](../Automated-to-Manual%20Cross-Reference%20for%20the%20Canonical%20Accessibility%20Tests.md#qualifying-a-mapping) defines what is needed to qualify additional relationships.

## Observed comparison

The button-name fixture was evaluated on 10 December 2026 in Chromium 158.0.8127.0. Its three variants include a named native button, an unnamed native button containing an aria-hidden icon, and a page without the target. The relevant outcome is **CTL-071** and the relevant part of [WCAG 2.2 4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) is the programmatically determinable name. [W3C ACT rule 97a4e1](https://www.w3.org/WAI/standards-guidelines/act/rules/97a4e1/) provides a useful comparison for this assertion.

| Engine and profile | Rule or observation | Named button | Unnamed button | No button |
| --- | --- | --- | --- | --- |
| axe-core 4.12.1, A/AA tags through WCAG 2.2 | [`button-name`](https://dequeuniversity.com/rules/axe/4.12/button-name) | Pass | Violation | Inapplicable |
| Alfa rules and ACT 0.121.0, Playwright adapter 0.84.5, selected rule | [`SIA-R12`](https://alfa.siteimprove.com/rules/sia-r12) | Passed | Failed | Inapplicable |
| QualWeb core 0.10.0, ACT module 0.8.6 | [`QW-ACT-R11`](https://www.w3.org/WAI/standards-guidelines/act/rules/97a4e1/) | Passed (`P1`) | Failed (`F1`) | Inapplicable |
| HTML_CodeSniffer 2.5.1, `WCAG2AA` | No corresponding button-name finding observed in these runs | No result for this assertion | No result for this assertion | No result for this assertion |
| IBM accessibility-checker 4.0.35, `IBM_Accessibility`, reported archive `latest` | No button-name violation or potential violation reported in this configuration | No result for this assertion | No result for this assertion | No result for this assertion |
| Spectra for Web | [`button-name`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/button-name) | Not run | Not run | Not run |

Alfa and QualWeb produced evidence for the named assertion on these fixtures. For a project, review the actual name and purpose of each control, including visible-label alignment and the user’s task. Record the complete environment when repeating a run. The IBM archive’s fixed revision was not identified, so comparisons to later runs using `latest` need review. The results above preserve the distinction between a named rule outcome and an absence of reported evidence.

## WCAG 2.2 comparison starters

| WCAG criterion | Candidate evidence | Human follow-up |
| --- | --- | --- |
| [1.4.10 Reflow](https://www.w3.org/TR/WCAG22/#reflow) | Spectra [`reflow-4x-zoom-scroll`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/reflow-4x-zoom-scroll) is a documented candidate. HTML_CodeSniffer 2.5.1 emitted the manual notice `WCAG2AA.Principle1.Guideline1_4.1_4_10.C32,C31,C33,C38,SCR34,G206` on all three button pages. | Check both relevant directions and preservation of content and function. Use **CTL-016** and evaluate any exception. |
| [2.1.2 No Keyboard Trap](https://www.w3.org/TR/WCAG22/#no-keyboard-trap) | Spectra [`keyboard-trap`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/keyboard-trap) is an assisted candidate. | Use **CTL-094** to exercise entry and exit in each applicable state, including any non-standard exit. |
| [2.4.7 Focus Visible](https://www.w3.org/TR/WCAG22/#focus-visible) | Spectra [`keyboard-focus-visible`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/keyboard-focus-visible) is an assisted candidate. HTML_CodeSniffer emitted the manual notice `WCAG2AA.Principle2.Guideline2_4.2_4_7.G149,G165,G195,C15,SCR31` on the two button pages. | Use **CTL-095** and observe keyboard focus across all relevant controls, states and themes. |
| [3.3.1 Error Identification](https://www.w3.org/TR/WCAG22/#error-identification) | Spectra [`error-identification-missing`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/error-identification-missing) is an assisted candidate. | Use **CTL-124** to check whether the text identifies the affected input and describes the error. |
| [4.1.2 Name, Role, Value](https://www.w3.org/TR/WCAG22/#name-role-value) | See the observed button-name comparison above. | Check the rest of the component’s name, role, states, values and change notifications as applicable. |
| [4.1.3 Status Messages](https://www.w3.org/TR/WCAG22/#status-messages) | Spectra [`error-not-announced`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/error-not-announced) is an assisted candidate for applicable messages. | Use **CTL-123** or **CTL-151** as applicable and record the assistive-technology announcement, timing and focus behaviour. |

See the [fixture-qualified mappings](Engine_Mapping_Validation.md) for the expanded 25-state run and its precise results.

## Extending the comparison

Use [Open Scans’ ACT laboratory](https://github.com/mgifford/open-scans/tree/main/act-lab) and its [rule mappings](https://github.com/mgifford/open-scans/blob/main/scanner/data/act-mapping.json) as leads. Check the supplied rule ID, version and scope in the upstream engine. The map includes evidence at different versions, so retain its provenance and run the target profile on comparable fixtures before qualifying an outcome. Use the [W3C ACT implementation reports](https://www.w3.org/WAI/standards-guidelines/act/implementations/) for published implementation evidence.

- **IBM Equal Access.** Choose a named ruleset archive and policy where available, capture the effective report levels, and retain any manual-review result independently from violations. [Checker rulesets](https://www.ibm.com/able/requirements/checker-rule-sets/) · [Checker source](https://github.com/ibma/equal-access)
- **Siteimprove Alfa.** Preserve native rule IDs and distinguish automatic outcomes from questions that still need an answer. [Rule catalogue](https://alfa.siteimprove.com/rules) · [Alfa source](https://github.com/siteimprove/alfa)
- **QualWeb.** Capture the module and its version. Treat ACT rules, WCAG Techniques and best-practice modules as distinct sources. [Maintained packages](https://github.com/qualweb/qualweb/tree/main/packages)
- **HTML_CodeSniffer.** Preserve the full message code and severity. The built-in profile targets parts of WCAG 2.1. Check applicability against WCAG 2.2 and retain the human procedure when the message is a manual notice. [HTML_CodeSniffer source](https://github.com/squizlabs/HTML_CodeSniffer)

Expand the matrix by qualifying each native rule against a specific canonical outcome. Record the expected and observed behaviour, the required state and configuration, and the judgement or complementary procedure that remains. Compare matched assertions and outcomes, rather than treating issue counts as an engine ranking.
