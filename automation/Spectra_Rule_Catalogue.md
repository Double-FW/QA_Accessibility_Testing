# Spectra web accessibility rule catalogue

BrowserStack public documentation snapshot from 2026-12-10. It includes 157 automated and 62 assisted rule pages.

Open a rule for BrowserStack’s description, remediation guidance, examples and references where published. The WCAG column lists criterion references identified in the rule pages. The final column points to W3C versions of identified Techniques and ARIA attributes. An empty cell means no entry was collected for that field. Other references remain available on the rule page.

An ID can occur under both modes. Assisted classifications follow BrowserStack’s index, including rules listed under multiple categories. Rule availability and behaviour depend on the product, version and enabled profile. See the [WCAG candidate matrix](WCAG_2.2_Spectra_Candidates.md) and [pilot](Spectra_Pilot.md) for evidence limits and follow-up tests.

## Automated rules

| Rule | BrowserStack category | WCAG cited | W3C technique or ARIA attribute |
| --- | --- | --- | --- |
| [`accessible-name`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/accessible-name) | WCAG 2.0 Level A and AA rules | — | [G108](https://www.w3.org/WAI/WCAG22/Techniques/general/G108), [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) |
| [`accessible-name-carousel`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/accessible-name-carousel) | WCAG 2.0 Level A and AA rules | — | [G108](https://www.w3.org/WAI/WCAG22/Techniques/general/G108), [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) |
| [`area-alt`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/area-alt) | WCAG 2.0 Level A and AA rules | [2.4.4](https://www.w3.org/TR/WCAG22/#link-purpose-in-context), [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`aria-allowed-attr`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/aria-allowed-attr) | WCAG 2.0 Level A and AA rules | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`aria-braille-equivalent`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/aria-braille-equivalent) | WCAG 2.0 Level A and AA rules | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel), [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) |
| [`aria-command-name`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/aria-command-name) | WCAG 2.0 Level A and AA rules | [2.4.6](https://www.w3.org/TR/WCAG22/#headings-and-labels), [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`aria-conditional-attr`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/aria-conditional-attr) | WCAG 2.0 Level A and AA rules | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | [`aria-checked`](https://www.w3.org/TR/wai-aria-1.2/#aria-checked) |
| [`aria-deprecated-role`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/aria-deprecated-role) | WCAG 2.0 Level A and AA rules | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`aria-disabled`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/aria-disabled) | WCAG 2.0 Level A and AA rules | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | [ARIA5](https://www.w3.org/WAI/WCAG22/Techniques/aria/ARIA5) |
| [`aria-expandable-region`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/aria-expandable-region) | WCAG 2.0 Level A and AA rules | — | — |
| [`aria-hidden-body`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/aria-hidden-body) | WCAG 2.0 Level A and AA rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships), [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`aria-hidden-focus`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/aria-hidden-focus) | WCAG 2.0 Level A and AA rules | [2.4.3](https://www.w3.org/TR/WCAG22/#focus-order), [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`aria-input-field-name`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/aria-input-field-name) | WCAG 2.0 Level A and AA rules | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`aria-meter-name`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/aria-meter-name) | WCAG 2.0 Level A and AA rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships), [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`aria-progressbar-name`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/aria-progressbar-name) | WCAG 2.0 Level A and AA rules | [1.1.1](https://www.w3.org/TR/WCAG22/#non-text-content) | — |
| [`aria-prohibited-attr`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/aria-prohibited-attr) | WCAG 2.0 Level A and AA rules | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`aria-required`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/aria-required) | WCAG 2.0 Level A and AA rules | [3.3.1](https://www.w3.org/TR/WCAG22/#error-identification) | — |
| [`aria-required-attr`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/aria-required-attr) | WCAG 2.0 Level A and AA rules | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`aria-required-children`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/aria-required-children) | WCAG 2.0 Level A and AA rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships) | — |
| [`aria-required-parent`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/aria-required-parent) | WCAG 2.0 Level A and AA rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships) | — |
| [`aria-roles`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/aria-roles) | WCAG 2.0 Level A and AA rules | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`aria-tab-name`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/aria-tab-name) | WCAG 2.0 Level A and AA rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships), [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`aria-toggle-field-name`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/aria-toggle-field-name) | WCAG 2.0 Level A and AA rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships), [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`aria-tooltip-name`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/aria-tooltip-name) | WCAG 2.0 Level A and AA rules | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`aria-valid-attr-value`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/aria-valid-attr-value) | WCAG 2.0 Level A and AA rules | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`aria-valid-attr`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/aria-valid-attr) | WCAG 2.0 Level A and AA rules | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`blink`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/blink) | WCAG 2.0 Level A and AA rules | [2.2.2](https://www.w3.org/TR/WCAG22/#pause-stop-hide) | [F47](https://www.w3.org/WAI/WCAG22/Techniques/failures/F47) |
| [`breadcrumb-aria-current`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/breadcrumb-aria-current) | WCAG 2.0 Level A and AA rules | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`breadcrumb-label`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/breadcrumb-label) | WCAG 2.0 Level A and AA rules | [1.1.1](https://www.w3.org/TR/WCAG22/#non-text-content), [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`breadcrumb-landmark`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/breadcrumb-landmark) | WCAG 2.0 Level A and AA rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships), [2.4.1](https://www.w3.org/TR/WCAG22/#bypass-blocks) | — |
| [`button-name`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/button-name) | WCAG 2.0 Level A and AA rules | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`bypass`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/bypass) | WCAG 2.0 Level A and AA rules | [2.4.1](https://www.w3.org/TR/WCAG22/#bypass-blocks) | [G1](https://www.w3.org/WAI/WCAG22/Techniques/general/G1) |
| [`bypass-blocks-skip-links`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/bypass-blocks-skip-links) | WCAG 2.0 Level A and AA rules | — | [G1](https://www.w3.org/WAI/WCAG22/Techniques/general/G1) |
| [`carousel-region`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/carousel-region) | WCAG 2.0 Level A and AA rules | [2.4.1](https://www.w3.org/TR/WCAG22/#bypass-blocks) | — |
| [`color-contrast`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/color-contrast) | WCAG 2.0 Level A and AA rules | [1.4.3](https://www.w3.org/TR/WCAG22/#contrast-minimum) | — |
| [`consistent-identification-links`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/consistent-identification-links) | WCAG 2.0 Level A and AA rules | [3.2.4](https://www.w3.org/TR/WCAG22/#consistent-identification) | [G197](https://www.w3.org/WAI/WCAG22/Techniques/general/G197) |
| [`consistent-navigation-layout`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/consistent-navigation-layout) | WCAG 2.0 Level A and AA rules | [3.2.3](https://www.w3.org/TR/WCAG22/#consistent-navigation) | — |
| [`consistent-navigation-relative-order`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/consistent-navigation-relative-order) | WCAG 2.0 Level A and AA rules | [3.2.3](https://www.w3.org/TR/WCAG22/#consistent-navigation) | [G61](https://www.w3.org/WAI/WCAG22/Techniques/general/G61) |
| [`contentinfo-landmark`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/contentinfo-landmark) | WCAG 2.0 Level A and AA rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships), [2.4.1](https://www.w3.org/TR/WCAG22/#bypass-blocks) | — |
| [`css-orientation-lock`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/css-orientation-lock) | WCAG 2.0 Level A and AA rules | [1.3.4](https://www.w3.org/TR/WCAG22/#orientation) | — |
| [`decorative-image`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/decorative-image) | WCAG 2.0 Level A and AA rules | [1.1.1](https://www.w3.org/TR/WCAG22/#non-text-content), [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`definition-list`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/definition-list) | WCAG 2.0 Level A and AA rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships) | — |
| [`distinguishable-link`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/distinguishable-link) | WCAG 2.0 Level A and AA rules | — | [F73](https://www.w3.org/WAI/WCAG22/Techniques/failures/F73), [G182](https://www.w3.org/WAI/WCAG22/Techniques/general/G182), [G183](https://www.w3.org/WAI/WCAG22/Techniques/general/G183) |
| [`dlitem`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/dlitem) | WCAG 2.0 Level A and AA rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships) | — |
| [`document-title`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/document-title) | WCAG 2.0 Level A and AA rules | [2.4.2](https://www.w3.org/TR/WCAG22/#page-titled) | [G88](https://www.w3.org/WAI/WCAG22/Techniques/general/G88) |
| [`dragging-movements-slider`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/dragging-movements-slider) | WCAG 2.0 Level A and AA rules | [2.5.7](https://www.w3.org/TR/WCAG22/#dragging-movements) | — |
| [`duplicate-id-aria`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/duplicate-id-aria) | WCAG 2.0 Level A and AA rules | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`fieldset-missing-legend`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/fieldset-missing-legend) | WCAG 2.0 Level A and AA rules | — | [H71](https://www.w3.org/WAI/WCAG22/Techniques/html/H71) |
| [`form-field-multiple-labels`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/form-field-multiple-labels) | WCAG 2.0 Level A and AA rules | [3.3.2](https://www.w3.org/TR/WCAG22/#labels-or-instructions) | — |
| [`frame-focusable-content`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/frame-focusable-content) | WCAG 2.0 Level A and AA rules | [2.1.1](https://www.w3.org/TR/WCAG22/#keyboard), [2.1.3](https://www.w3.org/TR/WCAG22/#keyboard-no-exception) | — |
| [`frame-title`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/frame-title) | WCAG 2.0 Level A and AA rules | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | [H64](https://www.w3.org/WAI/WCAG22/Techniques/html/H64) |
| [`frame-title-unique`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/frame-title-unique) | WCAG 2.0 Level A and AA rules | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | [H64](https://www.w3.org/WAI/WCAG22/Techniques/html/H64) |
| [`html-has-lang`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/html-has-lang) | WCAG 2.0 Level A and AA rules | [3.1.1](https://www.w3.org/TR/WCAG22/#language-of-page) | — |
| [`html-lang-valid`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/html-lang-valid) | WCAG 2.0 Level A and AA rules | [3.1.1](https://www.w3.org/TR/WCAG22/#language-of-page) | — |
| [`html-xml-lang-mismatch`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/html-xml-lang-mismatch) | WCAG 2.0 Level A and AA rules | [3.1.1](https://www.w3.org/TR/WCAG22/#language-of-page) | [H57](https://www.w3.org/WAI/WCAG22/Techniques/html/H57) |
| [`image-alt`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/image-alt) | WCAG 2.0 Level A and AA rules | [1.1.1](https://www.w3.org/TR/WCAG22/#non-text-content) | — |
| [`image-alt-ai`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/image-alt-ai) | WCAG 2.0 Level A and AA rules | [1.1.1](https://www.w3.org/TR/WCAG22/#non-text-content) | — |
| [`incorrect-heading-ai`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/incorrect-heading-ai) | WCAG 2.0 Level A and AA rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships) | — |
| [`input-button-name`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/input-button-name) | WCAG 2.0 Level A and AA rules | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`input-image-alt`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/input-image-alt) | WCAG 2.0 Level A and AA rules | [1.1.1](https://www.w3.org/TR/WCAG22/#non-text-content), [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`keyboard-accessible-role`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/keyboard-accessible-role) | WCAG 2.0 Level A and AA rules | [2.1.1](https://www.w3.org/TR/WCAG22/#keyboard) | [G202](https://www.w3.org/WAI/WCAG22/Techniques/general/G202) |
| [`keyboard-interactive`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/keyboard-interactive) | WCAG 2.0 Level A and AA rules | [2.1.1](https://www.w3.org/TR/WCAG22/#keyboard) | [G202](https://www.w3.org/WAI/WCAG22/Techniques/general/G202) |
| [`keyboard-menu`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/keyboard-menu) | WCAG 2.0 Level A and AA rules | [2.1.1](https://www.w3.org/TR/WCAG22/#keyboard) | [G202](https://www.w3.org/WAI/WCAG22/Techniques/general/G202) |
| [`label`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/label) | WCAG 2.0 Level A and AA rules | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`label-orphaned`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/label-orphaned) | WCAG 2.0 Level A and AA rules | — | [G131](https://www.w3.org/WAI/WCAG22/Techniques/general/G131) |
| [`label-empty`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/label-empty) | WCAG 2.0 Level A and AA rules | — | [G131](https://www.w3.org/WAI/WCAG22/Techniques/general/G131) |
| [`link-in-text-block`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/link-in-text-block) | WCAG 2.0 Level A and AA rules | [1.4.1](https://www.w3.org/TR/WCAG22/#use-of-color) | [F73](https://www.w3.org/WAI/WCAG22/Techniques/failures/F73), [G182](https://www.w3.org/WAI/WCAG22/Techniques/general/G182), [G183](https://www.w3.org/WAI/WCAG22/Techniques/general/G183) |
| [`link-name`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/link-name) | WCAG 2.0 Level A and AA rules | — | [G91](https://www.w3.org/WAI/WCAG22/Techniques/general/G91), [H30](https://www.w3.org/WAI/WCAG22/Techniques/html/H30) |
| [`link-purpose`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/link-purpose) | WCAG 2.0 Level A and AA rules | [2.4.4](https://www.w3.org/TR/WCAG22/#link-purpose-in-context), [2.4.9](https://www.w3.org/TR/WCAG22/#link-purpose-link-only) | [ARIA8](https://www.w3.org/WAI/WCAG22/Techniques/aria/ARIA8), [G53](https://www.w3.org/WAI/WCAG22/Techniques/general/G53), [H78](https://www.w3.org/WAI/WCAG22/Techniques/html/H78) |
| [`list`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/list) | WCAG 2.0 Level A and AA rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships) | — |
| [`listitem`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/listitem) | WCAG 2.0 Level A and AA rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships) | — |
| [`marquee`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/marquee) | WCAG 2.0 Level A and AA rules | [2.2.2](https://www.w3.org/TR/WCAG22/#pause-stop-hide), [2.3.3](https://www.w3.org/TR/WCAG22/#animation-from-interactions) | — |
| [`meaningful-alt-text`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/meaningful-alt-text) | WCAG 2.0 Level A and AA rules | [1.1.1](https://www.w3.org/TR/WCAG22/#non-text-content) | — |
| [`meaningful-alt-text-ai`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/meaningful-alt-text-ai) | WCAG 2.0 Level A and AA rules | [1.1.1](https://www.w3.org/TR/WCAG22/#non-text-content) | — |
| [`menu-expand`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/menu-expand) | WCAG 2.0 Level A and AA rules | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | [ARIA5](https://www.w3.org/WAI/WCAG22/Techniques/aria/ARIA5) |
| [`menu-landmark`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/menu-landmark) | WCAG 2.0 Level A and AA rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships), [2.4.1](https://www.w3.org/TR/WCAG22/#bypass-blocks) | [H101](https://www.w3.org/WAI/WCAG22/Techniques/html/H101) |
| [`menu-popup`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/menu-popup) | WCAG 2.0 Level A and AA rules | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) |
| [`meta-refresh`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/meta-refresh) | WCAG 2.0 Level A and AA rules | [2.2.1](https://www.w3.org/TR/WCAG22/#timing-adjustable) | — |
| [`meta-viewport`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/meta-viewport) | WCAG 2.0 Level A and AA rules | [1.4.4](https://www.w3.org/TR/WCAG22/#resize-text) | — |
| [`meaningful-sequence-focus-order`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/meaningful-sequence-focus-order) | WCAG 2.0 Level A and AA rules | [1.3.2](https://www.w3.org/TR/WCAG22/#meaningful-sequence) | [C27](https://www.w3.org/WAI/WCAG22/Techniques/css/C27) |
| [`missing-audio-transcript`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/missing-audio-transcript) | WCAG 2.0 Level A and AA rules | [1.2.1](https://www.w3.org/TR/WCAG22/#audio-only-and-video-only-prerecorded) | — |
| [`missing-fieldset`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/missing-fieldset) | WCAG 2.0 Level A and AA rules | — | [H71](https://www.w3.org/WAI/WCAG22/Techniques/html/H71) |
| [`missing-heading`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/missing-heading) | WCAG 2.0 Level A and AA rules | — | [G141](https://www.w3.org/WAI/WCAG22/Techniques/general/G141) |
| [`missing-heading-ai`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/missing-heading-ai) | WCAG 2.0 Level A and AA rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships) | — |
| [`missing-lang-attribute`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/missing-lang-attribute) | WCAG 2.0 Level A and AA rules | [3.1.2](https://www.w3.org/TR/WCAG22/#language-of-parts) | — |
| [`missing-long-alt`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/missing-long-alt) | WCAG 2.0 Level A and AA rules | [1.1.1](https://www.w3.org/TR/WCAG22/#non-text-content) | — |
| [`missing-text-description`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/missing-text-description) | WCAG 2.0 Level A and AA rules | [1.2.3](https://www.w3.org/TR/WCAG22/#audio-description-or-media-alternative-prerecorded) | — |
| [`nested-interactive`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/nested-interactive) | WCAG 2.0 Level A and AA rules | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`non-text-control-contrast`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/non-text-control-contrast) | WCAG 2.0 Level A and AA rules | [1.4.11](https://www.w3.org/TR/WCAG22/#non-text-contrast) | — |
| [`no-autoplay-audio`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/no-autoplay-audio) | WCAG 2.0 Level A and AA rules | [1.4.2](https://www.w3.org/TR/WCAG22/#audio-control) | — |
| [`no-visible-label`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/no-visible-label) | WCAG 2.0 Level A and AA rules | [3.3.2](https://www.w3.org/TR/WCAG22/#labels-or-instructions) | — |
| [`object-alt`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/object-alt) | WCAG 2.0 Level A and AA rules | [1.1.1](https://www.w3.org/TR/WCAG22/#non-text-content) | — |
| [`pause-moving-content`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/pause-moving-content) | WCAG 2.0 Level A and AA rules | [2.2.2](https://www.w3.org/TR/WCAG22/#pause-stop-hide) | [G4](https://www.w3.org/WAI/WCAG22/Techniques/general/G4) |
| [`p-as-heading`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/p-as-heading) | WCAG 2.0 Level A and AA rules | — | [G141](https://www.w3.org/WAI/WCAG22/Techniques/general/G141) |
| [`placeholder-as-label`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/placeholder-as-label) | WCAG 2.0 Level A and AA rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships), [3.3.2](https://www.w3.org/TR/WCAG22/#labels-or-instructions) | — |
| [`pointer-gestures-carousel`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/pointer-gestures-carousel) | WCAG 2.0 Level A and AA rules | [2.5.1](https://www.w3.org/TR/WCAG22/#pointer-gestures), [2.5.7](https://www.w3.org/TR/WCAG22/#dragging-movements) | — |
| [`resize-2x-zoom`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/resize-2x-zoom) | WCAG 2.0 Level A and AA rules | — | — |
| [`role-img-alt`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/role-img-alt) | WCAG 2.0 Level A and AA rules | [1.1.1](https://www.w3.org/TR/WCAG22/#non-text-content), [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`role-required`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/role-required) | WCAG 2.0 Level A and AA rules | — | [G108](https://www.w3.org/WAI/WCAG22/Techniques/general/G108), [H91](https://www.w3.org/WAI/WCAG22/Techniques/html/H91) |
| [`role-required-carousel`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/role-required-carousel) | WCAG 2.0 Level A and AA rules | — | — |
| [`role-required-menu`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/role-required-menu) | WCAG 2.0 Level A and AA rules | — | — |
| [`scrollable-region-focusable`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/scrollable-region-focusable) | WCAG 2.0 Level A and AA rules | [2.1.1](https://www.w3.org/TR/WCAG22/#keyboard), [2.1.2](https://www.w3.org/TR/WCAG22/#no-keyboard-trap) | — |
| [`search-landmark`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/search-landmark) | WCAG 2.0 Level A and AA rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships), [2.4.1](https://www.w3.org/TR/WCAG22/#bypass-blocks) | — |
| [`select-name`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/select-name) | WCAG 2.0 Level A and AA rules | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`server-side-image-map`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/server-side-image-map) | WCAG 2.0 Level A and AA rules | [1.1.1](https://www.w3.org/TR/WCAG22/#non-text-content), [2.1.1](https://www.w3.org/TR/WCAG22/#keyboard) | — |
| [`summary-name`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/summary-name) | WCAG 2.0 Level A and AA rules | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`svg-img-alt`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/svg-img-alt) | WCAG 2.0 Level A and AA rules | [1.1.1](https://www.w3.org/TR/WCAG22/#non-text-content), [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`table-fake-caption`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/table-fake-caption) | WCAG 2.0 Level A and AA rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships) | — |
| [`td-has-header`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/td-has-header) | WCAG 2.0 Level A and AA rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships) | — |
| [`td-headers-attr`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/td-headers-attr) | WCAG 2.0 Level A and AA rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships) | — |
| [`text-in-images`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/text-in-images) | WCAG 2.0 Level A and AA rules | [1.4.5](https://www.w3.org/TR/WCAG22/#images-of-text) | [C30](https://www.w3.org/WAI/WCAG22/Techniques/css/C30) |
| [`th-has-data-cells`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/th-has-data-cells) | WCAG 2.0 Level A and AA rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships) | — |
| [`unnecessary-list`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/unnecessary-list) | WCAG 2.0 Level A and AA rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships) | — |
| [`valid-lang`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/valid-lang) | WCAG 2.0 Level A and AA rules | [3.1.1](https://www.w3.org/TR/WCAG22/#language-of-page), [3.1.2](https://www.w3.org/TR/WCAG22/#language-of-parts) | — |
| [`video-caption`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/video-caption) | WCAG 2.0 Level A and AA rules | [1.2.2](https://www.w3.org/TR/WCAG22/#captions-prerecorded) | — |
| [`autocomplete-valid`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/autocomplete-valid) | WCAG 2.1 Level A and AA rules | — | — |
| [`avoid-inline-spacing`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/avoid-inline-spacing) | WCAG 2.1 Level A and AA rules | [1.4.12](https://www.w3.org/TR/WCAG22/#text-spacing) | — |
| [`label-content-name-mismatch`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/label-content-name-mismatch) | WCAG 2.1 Level A and AA rules | [2.5.3](https://www.w3.org/TR/WCAG22/#label-in-name) | — |
| [`reflow-4x-zoom-scroll`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/reflow-4x-zoom-scroll) | WCAG 2.1 Level A and AA rules | [1.4.10](https://www.w3.org/TR/WCAG22/#reflow) | [C32](https://www.w3.org/WAI/WCAG22/Techniques/css/C32) |
| [`cognitive-captcha`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/cognitive-captcha) | WCAG 2.2 Level A and AA rules | [3.3.8](https://www.w3.org/TR/WCAG22/#accessible-authentication-minimum) | — |
| [`show-password`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/show-password) | WCAG 2.2 Level A and AA rules | [3.3.8](https://www.w3.org/TR/WCAG22/#accessible-authentication-minimum) | — |
| [`target-size`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/target-size) | WCAG 2.2 Level A and AA rules | [2.5.8](https://www.w3.org/TR/WCAG22/#target-size-minimum) | — |
| [`color-contrast-enhanced`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/color-contrast-enhanced) | WCAG 2.0 Level AAA rules | [1.4.6](https://www.w3.org/TR/WCAG22/#contrast-enhanced) | — |
| [`identical-links-same-purpose`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/identical-links-same-purpose) | WCAG 2.0 Level AAA rules | [2.4.9](https://www.w3.org/TR/WCAG22/#link-purpose-link-only) | [F84](https://www.w3.org/WAI/WCAG22/Techniques/failures/F84) |
| [`meta-refresh-no-exceptions`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/meta-refresh-no-exceptions) | WCAG 2.0 Level AAA rules | [2.2.4](https://www.w3.org/TR/WCAG22/#interruptions), [3.2.5](https://www.w3.org/TR/WCAG22/#change-on-request) | — |
| [`cognitive-captcha-enhanced`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/cognitive-captcha-enhanced) | WCAG 2.2 Level AAA rules | [3.3.9](https://www.w3.org/TR/WCAG22/#accessible-authentication-enhanced) | — |
| [`accesskeys`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/accesskeys) | Best Practices rules | [2.1.1](https://www.w3.org/TR/WCAG22/#keyboard), [4.1.1](https://www.w3.org/TR/WCAG22/#parsing) (removed) | — |
| [`aria-allowed-role`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/aria-allowed-role) | Best Practices rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships), [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`aria-dialog-name`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/aria-dialog-name) | Best Practices rules | [2.4.6](https://www.w3.org/TR/WCAG22/#headings-and-labels), [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`aria-text`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/aria-text) | Best Practices rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships), [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`aria-treeitem-name`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/aria-treeitem-name) | Best Practices rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships), [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`empty-heading`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/empty-heading) | Best Practices rules | — | [ARIA12](https://www.w3.org/WAI/WCAG22/Techniques/aria/ARIA12), [G130](https://www.w3.org/WAI/WCAG22/Techniques/general/G130) |
| [`focus-order-semantics`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/focus-order-semantics) | Best Practices rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships), [2.4.3](https://www.w3.org/TR/WCAG22/#focus-order) | — |
| [`frame-tested`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/frame-tested) | Best Practices rules | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`heading-order-bp`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/heading-order-bp) | Best Practices rules | — | — |
| [`hidden-content`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/hidden-content) | Best Practices rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships), [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`input-label-name-mismatch`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/input-label-name-mismatch) | Best Practices rules | [2.5.3](https://www.w3.org/TR/WCAG22/#label-in-name) | — |
| [`image-redundant-alt`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/image-redundant-alt) | Best Practices rules | [1.1.1](https://www.w3.org/TR/WCAG22/#non-text-content), [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships) | — |
| [`label-title-only`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/label-title-only) | Best Practices rules | — | — |
| [`landmark-banner-is-top-level`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/landmark-banner-is-top-level) | Best Practices rules | — | — |
| [`landmark-contentinfo-is-top-level`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/landmark-contentinfo-is-top-level) | Best Practices rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships), [2.4.1](https://www.w3.org/TR/WCAG22/#bypass-blocks) | — |
| [`landmark-main-is-top-level`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/landmark-main-is-top-level) | Best Practices rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships), [2.4.1](https://www.w3.org/TR/WCAG22/#bypass-blocks) | — |
| [`landmark-no-duplicate-banner`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/landmark-no-duplicate-banner) | Best Practices rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships), [2.4.1](https://www.w3.org/TR/WCAG22/#bypass-blocks) | — |
| [`landmark-no-duplicate-contentinfo`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/landmark-no-duplicate-contentinfo) | Best Practices rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships), [2.4.1](https://www.w3.org/TR/WCAG22/#bypass-blocks) | — |
| [`landmark-no-duplicate-main`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/landmark-no-duplicate-main) | Best Practices rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships), [2.4.1](https://www.w3.org/TR/WCAG22/#bypass-blocks) | — |
| [`landmark-one-main`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/landmark-one-main) | Best Practices rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships), [2.4.1](https://www.w3.org/TR/WCAG22/#bypass-blocks) | — |
| [`landmark-unique`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/landmark-unique) | Best Practices rules | — | — |
| [`meaningful-sequence`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/meaningful-sequence) | Best Practices rules | — | [F49](https://www.w3.org/WAI/WCAG22/Techniques/failures/F49) |
| [`meta-viewport-large`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/meta-viewport-large) | Best Practices rules | [1.4.10](https://www.w3.org/TR/WCAG22/#reflow), [1.4.4](https://www.w3.org/TR/WCAG22/#resize-text) | — |
| [`page-has-heading-one`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/page-has-heading-one) | Best Practices rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships), [2.4.6](https://www.w3.org/TR/WCAG22/#headings-and-labels) | — |
| [`presentation-role-conflict`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/presentation-role-conflict) | Best Practices rules | — | — |
| [`region`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/region) | Best Practices rules | — | [ARIA11](https://www.w3.org/WAI/WCAG22/Techniques/aria/ARIA11) |
| [`required-fields-asterisk`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/required-fields-asterisk) | Best Practices rules | [2.4.6](https://www.w3.org/TR/WCAG22/#headings-and-labels), [3.3.2](https://www.w3.org/TR/WCAG22/#labels-or-instructions) | — |
| [`scope-attr-valid`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/scope-attr-valid) | Best Practices rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships) | — |
| [`skip-link`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/skip-link) | Best Practices rules | — | [G1](https://www.w3.org/WAI/WCAG22/Techniques/general/G1) |
| [`tabindex`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/tabindex) | Best Practices rules | — | — |
| [`table-duplicate-name`](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/table-duplicate-name) | Best Practices rules | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships) | — |

## Assisted rules

| Rule | BrowserStack category | WCAG cited | W3C technique or ARIA attribute |
| --- | --- | --- | --- |
| [`dropdown-unreachable`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/dropdown-unreachable) | Keyboard | [2.1.1](https://www.w3.org/TR/WCAG22/#keyboard) | — |
| [`focus-entirely-obscured`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/focus-entirely-obscured) | Keyboard, Modals | [2.4.11](https://www.w3.org/TR/WCAG22/#focus-not-obscured-minimum) | — |
| [`focus-obscured-enhanced`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/focus-obscured-enhanced) | Keyboard, Modals | [2.4.12](https://www.w3.org/TR/WCAG22/#focus-not-obscured-enhanced) | — |
| [`hidden-element-getting-focus`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/hidden-element-getting-focus) | Keyboard | [2.4.3](https://www.w3.org/TR/WCAG22/#focus-order) | — |
| [`keyboard-focus-visible`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/keyboard-focus-visible) | Keyboard | [2.4.7](https://www.w3.org/TR/WCAG22/#focus-visible) | [G195](https://www.w3.org/WAI/WCAG22/Techniques/general/G195) |
| [`keyboard-trap`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/keyboard-trap) | Keyboard | [2.1.2](https://www.w3.org/TR/WCAG22/#no-keyboard-trap) | — |
| [`new-window-launches-on-focus`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/new-window-launches-on-focus) | Keyboard | [3.2.1](https://www.w3.org/TR/WCAG22/#on-focus) | — |
| [`unreachable-via-keyboard`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/unreachable-via-keyboard) | Keyboard | [2.1.1](https://www.w3.org/TR/WCAG22/#keyboard) | — |
| [`error-association-incorrect`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/error-association-incorrect) | Forms | [3.3.3](https://www.w3.org/TR/WCAG22/#error-suggestion) | — |
| [`error-identification-missing`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/error-identification-missing) | Forms | [3.3.1](https://www.w3.org/TR/WCAG22/#error-identification) | — |
| [`error-not-announced`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/error-not-announced) | Forms | [3.3.1](https://www.w3.org/TR/WCAG22/#error-identification), [4.1.3](https://www.w3.org/TR/WCAG22/#status-messages) | [ARIA19](https://www.w3.org/WAI/WCAG22/Techniques/aria/ARIA19) |
| [`error-prevention`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/error-prevention) | Forms | [3.3.4](https://www.w3.org/TR/WCAG22/#error-prevention-legal-financial-data) | — |
| [`error-suggestion`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/error-suggestion) | Forms | [3.3.3](https://www.w3.org/TR/WCAG22/#error-suggestion) | — |
| [`field-not-required`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/field-not-required) | Forms | [3.3.2](https://www.w3.org/TR/WCAG22/#labels-or-instructions) | — |
| [`field-optional`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/field-optional) | Forms | [3.3.2](https://www.w3.org/TR/WCAG22/#labels-or-instructions) | — |
| [`form-landmark`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/form-landmark) | Forms | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships) | — |
| [`inappropriate-group-label`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/inappropriate-group-label) | Forms | [2.4.6](https://www.w3.org/TR/WCAG22/#headings-and-labels) | — |
| [`incorrect-group`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/incorrect-group) | Forms | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships) | — |
| [`label-not-descriptive`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/label-not-descriptive) | Forms | [2.4.6](https://www.w3.org/TR/WCAG22/#headings-and-labels) | — |
| [`label-not-persistent`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/label-not-persistent) | Forms | [3.3.2](https://www.w3.org/TR/WCAG22/#labels-or-instructions) | — |
| [`missing-group`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/missing-group) | Forms | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships) | — |
| [`missing-group-label`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/missing-group-label) | Forms | [3.3.2](https://www.w3.org/TR/WCAG22/#labels-or-instructions) | — |
| [`name-inappropriate-multipart`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/name-inappropriate-multipart) | Forms | [2.4.6](https://www.w3.org/TR/WCAG22/#headings-and-labels) | — |
| [`name-missing-multipart`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/name-missing-multipart) | Forms | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | [F86](https://www.w3.org/WAI/WCAG22/Techniques/failures/F86) |
| [`no-visible-label`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/no-visible-label) | Forms | [3.3.2](https://www.w3.org/TR/WCAG22/#labels-or-instructions) | — |
| [`undeclared-input`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/undeclared-input) | Forms | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`visual-required-missing`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/visual-required-missing) | Forms | [3.3.2](https://www.w3.org/TR/WCAG22/#labels-or-instructions) | — |
| [`decorative-image`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/decorative-image) | Images | [1.1.1](https://www.w3.org/TR/WCAG22/#non-text-content), [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`images-of-text`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/images-of-text) | Images | [1.4.5](https://www.w3.org/TR/WCAG22/#images-of-text) | [C30](https://www.w3.org/WAI/WCAG22/Techniques/css/C30) |
| [`inappropriate-alt`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/inappropriate-alt) | Images | [1.1.1](https://www.w3.org/TR/WCAG22/#non-text-content) | — |
| [`inappropriate-alt-complex`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/inappropriate-alt-complex) | Images | [1.1.1](https://www.w3.org/TR/WCAG22/#non-text-content) | — |
| [`inappropriate-long-alt`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/inappropriate-long-alt) | Images | [1.1.1](https://www.w3.org/TR/WCAG22/#non-text-content) | — |
| [`no-alt`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/no-alt) | Images | [1.1.1](https://www.w3.org/TR/WCAG22/#non-text-content) | — |
| [`role-required-image`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/role-required-image) | Images | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`accessible-name-invalid`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/accessible-name-invalid) | Interactive elements | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`accessible-role-invalid`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/accessible-role-invalid) | Interactive elements | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`accessible-state-invalid`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/accessible-state-invalid) | Interactive elements | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`heading-purpose`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/heading-purpose) | Layout | [2.4.6](https://www.w3.org/TR/WCAG22/#headings-and-labels) | — |
| [`incorrect-heading`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/incorrect-heading) | Layout | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships) | [ARIA12](https://www.w3.org/WAI/WCAG22/Techniques/aria/ARIA12) |
| [`incorrect-heading-level`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/incorrect-heading-level) | Layout | — | [ARIA12](https://www.w3.org/WAI/WCAG22/Techniques/aria/ARIA12) |
| [`incorrect-landmark-usage`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/incorrect-landmark-usage) | Layout | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships) | [ARIA11](https://www.w3.org/WAI/WCAG22/Techniques/aria/ARIA11) |
| [`incorrect-list`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/incorrect-list) | Layout | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships) | — |
| [`missing-heading`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/missing-heading) | Layout | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships) | [ARIA12](https://www.w3.org/WAI/WCAG22/Techniques/aria/ARIA12) |
| [`missing-landmark-region`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/missing-landmark-region) | Layout | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships) | [ARIA11](https://www.w3.org/WAI/WCAG22/Techniques/aria/ARIA11) |
| [`missing-lang-attribute`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/missing-lang-attribute) | Layout | [3.1.2](https://www.w3.org/TR/WCAG22/#language-of-parts) | — |
| [`missing-list`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/missing-list) | Layout | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships) | — |
| [`unclear-page-title`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/unclear-page-title) | Layout | [2.4.1](https://www.w3.org/TR/WCAG22/#bypass-blocks) | — |
| [`meaningful-sequence-focus-order`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/meaningful-sequence-focus-order) | Modals | [1.3.2](https://www.w3.org/TR/WCAG22/#meaningful-sequence) | [C27](https://www.w3.org/WAI/WCAG22/Techniques/css/C27) |
| [`modal-accessible-name`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/modal-accessible-name) | Modals | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | [ARIA14](https://www.w3.org/WAI/WCAG22/Techniques/aria/ARIA14), [ARIA16](https://www.w3.org/WAI/WCAG22/Techniques/aria/ARIA16) |
| [`modal-closure-with-esc`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/modal-closure-with-esc) | Modals | [2.4.3](https://www.w3.org/TR/WCAG22/#focus-order) | [G59](https://www.w3.org/WAI/WCAG22/Techniques/general/G59) |
| [`modal-exit-trap`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/modal-exit-trap) | Modals | [2.1.2](https://www.w3.org/TR/WCAG22/#no-keyboard-trap) | [G21](https://www.w3.org/WAI/WCAG22/Techniques/general/G21) |
| [`modal-focus-on-closure`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/modal-focus-on-closure) | Modals | [2.4.3](https://www.w3.org/TR/WCAG22/#focus-order) | [F85](https://www.w3.org/WAI/WCAG22/Techniques/failures/F85), [G59](https://www.w3.org/WAI/WCAG22/Techniques/general/G59) |
| [`modal-focus-trap`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/modal-focus-trap) | Modals | [2.4.3](https://www.w3.org/TR/WCAG22/#focus-order) | [G59](https://www.w3.org/WAI/WCAG22/Techniques/general/G59) |
| [`modal-initial-focus`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/modal-initial-focus) | Modals | [2.4.3](https://www.w3.org/TR/WCAG22/#focus-order) | [G59](https://www.w3.org/WAI/WCAG22/Techniques/general/G59) |
| [`modal-readability-outside`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/modal-readability-outside) | Modals | [1.3.2](https://www.w3.org/TR/WCAG22/#meaningful-sequence) | [G57](https://www.w3.org/WAI/WCAG22/Techniques/general/G57) |
| [`modal-role`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/modal-role) | Modals | [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) | — |
| [`missing-element-orientation`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/missing-element-orientation) | Responsiveness | [1.3.4](https://www.w3.org/TR/WCAG22/#orientation) | — |
| [`resize-2x-zoom`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/resize-2x-zoom) | Responsiveness | [1.4.4](https://www.w3.org/TR/WCAG22/#resize-text) | [G142](https://www.w3.org/WAI/WCAG22/Techniques/general/G142) |
| [`incorrect-data-headers-cell`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/incorrect-data-headers-cell) | Tables | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships) | [F90](https://www.w3.org/WAI/WCAG22/Techniques/failures/F90), [H43](https://www.w3.org/WAI/WCAG22/Techniques/html/H43) |
| [`incorrect-data-table`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/incorrect-data-table) | Tables | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships) | [H51](https://www.w3.org/WAI/WCAG22/Techniques/html/H51) |
| [`incorrect-header-data-association`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/incorrect-header-data-association) | Tables | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships) | [H43](https://www.w3.org/WAI/WCAG22/Techniques/html/H43), [H63](https://www.w3.org/WAI/WCAG22/Techniques/html/H63) |
| [`missing-semantic-data-table`](https://www.browserstack.com/docs/accessibility/rules/assisted-test/missing-semantic-data-table) | Tables | [1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships) | [H51](https://www.w3.org/WAI/WCAG22/Techniques/html/H51) |

## Pilot remediation and retests

### aria-allowed-attr (automated)

Checks whether ARIA attributes are permitted for the element and its role. It can identify an invalid expanded-state attribute on a disclosure. The check supplies no observation of the state changing.

Proposed relationship to **CTL-161** and WCAG [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value). Execution status is unverified.

- **Remediation.** Use a native element where it meets the need. Check the retained role and ARIA attributes against ARIA in HTML, and remove unsupported attributes.
- **Retest.** Inspect the exposed role, name, states and values. Exercise the component in each state and check the output with assistive technology.
- [BrowserStack rule](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/aria-allowed-attr) · [W3C reference 1](https://www.w3.org/TR/html-aria/)

### button-name (automated)

Checks for a computed name on applicable buttons.

Proposed relationship to **CTL-071** and WCAG [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value). Execution status is unverified.

- **Remediation.** Prefer a native button with descriptive text. For an icon-only button, give the button a name that communicates the action and hide the decorative icon from assistive technologies.
- **Retest.** Inspect the computed name in the browser and operate the control by keyboard. Check that similar buttons remain distinguishable in context.
- **Fixture.** Use `topic=name` where applicable.
- [BrowserStack rule](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/button-name)

### reflow-4x-zoom-scroll (automated)

Looks for scrolling in two dimensions after zoom in the conditions described by BrowserStack.

Proposed relationship to **CTL-016** and WCAG [1.4.10](https://www.w3.org/TR/WCAG22/#reflow). Execution status is unverified.

- **Remediation.** Allow content and controls to wrap. Replace fixed widths on ordinary content with responsive constraints and keep genuinely two-dimensional content in an appropriate local scrolling region.
- **Retest.** Retest at the criterion’s equivalent dimensions. Use the page and complete the task, checking for clipped or missing content and use of any exception.
- **Fixture.** Use `topic=reflow` where applicable.
- [BrowserStack rule](https://www.browserstack.com/docs/accessibility/rules/a11y-engine/reflow-4x-zoom-scroll)

### keyboard-focus-visible (assisted)

Prompts a reviewer to judge whether keyboard focus is visually identifiable.

Proposed relationship to **CTL-095** and WCAG [2.4.7](https://www.w3.org/TR/WCAG22/#focus-visible). Execution status is unverified.

- **Remediation.** Keep the browser’s focus indicator or supply a clearly visible replacement. Check component styles that remove outlines or allow the indicator to blend into the background.
- **Retest.** Tab through the actual workflow in relevant themes and states and observe focus at every stop.
- **Fixture.** Use `topic=focus` where applicable.
- [BrowserStack rule](https://www.browserstack.com/docs/accessibility/rules/assisted-test/keyboard-focus-visible)

### keyboard-trap (assisted)

Supports checking whether keyboard focus can leave a component.

Proposed relationship to **CTL-094** and WCAG [2.1.2](https://www.w3.org/TR/WCAG22/#no-keyboard-trap). Execution status is unverified.

- **Remediation.** Restore standard keyboard exit paths. For a modal, provide a reachable close action and return focus to a sensible location. If an exit needs a non-standard method, provide accessible instructions.
- **Retest.** Enter and leave the component in both directions where appropriate. Exercise any modal, editor or popup in the states that could contain focus.
- **Fixture.** Use `topic=keyboard` where applicable.
- [BrowserStack rule](https://www.browserstack.com/docs/accessibility/rules/assisted-test/keyboard-trap)

### error-identification-missing (assisted)

Supports checking whether detected input errors are identified and described in text.

Proposed relationship to **CTL-124** and WCAG [3.3.1](https://www.w3.org/TR/WCAG22/#error-identification). Execution status is unverified.

- **Remediation.** After validation, identify the affected field and explain the error in plain language. Use an inline message near the field and link to it from a summary when the form benefits from one.
- **Retest.** Submit with representative errors and check that the message identifies the affected input and helps the person find it.
- **Fixture.** Use `topic=error` where applicable.
- [BrowserStack rule](https://www.browserstack.com/docs/accessibility/rules/assisted-test/error-identification-missing)

### error-not-announced (assisted)

Supports review of how assistive technologies receive form errors after validation.

Proposed relationship to **CTL-123** and WCAG [3.3.1](https://www.w3.org/TR/WCAG22/#error-identification), [4.1.3](https://www.w3.org/TR/WCAG22/#status-messages). Execution status is unverified.

- **Remediation.** Associate each message with its field. Choose a suitable announcement or deliberate focus move for the validation pattern and avoid duplicate announcements.
- **Retest.** Submit and correct the form using a supported screen reader. Record what it announces, when, and where focus moves.
- **Fixture.** Use `topic=error` where applicable.
- [BrowserStack rule](https://www.browserstack.com/docs/accessibility/rules/assisted-test/error-not-announced)

### modal-accessible-name (assisted)

Supports reviewing the accessible name exposed for a dialog.

Proposed relationship to **CTL-172** and WCAG [4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value). Execution status is unverified.

- **Remediation.** Give the dialog an accessible name that identifies its purpose. Reference a visible title with aria-labelledby when available. Otherwise supply an appropriate explicit name.
- **Retest.** Open each dialog and inspect its computed name. Verify the announcement, including when the same component is reused for different purposes.
- [BrowserStack rule](https://www.browserstack.com/docs/accessibility/rules/assisted-test/modal-accessible-name) · [W3C reference 1](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/)
