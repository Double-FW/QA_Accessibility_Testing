# Spectra web pilot

Use this pilot to compare the evidence produced by BrowserStack Spectra and the existing axe-core baseline. Use the same fixture revision, target, viewport and page state. Record each engine’s native output and the reviewer’s observations.

## Run the fixtures

1. Open [the fixture](fixtures/spectra-pilot.html) from an HTTP server accessible to your test browser. For a local run, serve this directory with `python -m http.server 8000` and use `http://localhost:8000/fixtures/spectra-pilot.html`. For a remote BrowserStack browser, make the test server reachable using [BrowserStack Local](https://www.browserstack.com/local-testing) or an approved test host.
2. Add the query parameters shown below. For each topic, repeat with `case=pass`, `case=fail` and `case=inapplicable`. The inapplicable variant removes the target for the topic. Record a tool’s own inapplicability result only if the tool reports it.
3. Run the axe-core A/AA profile and the configured Spectra scan independently. For the error cases, submit the empty form before capturing post-validation results. If a scan happens before submission, record it as the initial state. For focus checks, record the actual focused state and how it was reached.
4. Run the relevant assisted flow and observe the keyboard or screen-reader behaviour. Record the tool prompt and the tester’s answer separately. Keep the browser, viewport, page state, engine and ruleset versions, settings, raw outcomes and reviewer with the run.
5. Compare each named assertion with the corresponding observation. Missing output may mean the rule was disabled, did not apply, was outside the engine’s reach or made no report. Check the run before assigning any of those explanations.

| Topic | Query topic | Seeded failure | Targeted observation |
| --- | --- | --- | --- |
| Button name | `name` | Icon-only button has an empty computed name. | Inspect the name of `#target`. The passing control is named “Add item”. |
| Keyboard trap | `keyboard` | The middle button suppresses both Tab and Shift+Tab. | From Before, press Tab twice. Then from Inside press Shift+Tab. The passing case moves to After and Before respectively. |
| Focus visibility | `focus` | Keyboard focus reaches Continue without a visible focus indicator. | Tab to Continue. Inspect and observe the focused style against its surrounding colours. |
| Form error | `error` | The message is generic and lacks a field association and live region. | Submit the empty form. Check the message, the email field’s association and the announcement with a supported screen reader. |
| Reflow | `reflow` | A 42 rem card forces horizontal page scrolling. | Inspect at 320 CSS px wide and verify the ordinary content fits, remains readable and can still be used. Repeat at 400% zoom from a suitable desktop viewport as required by the selected procedure. |

## Observed baseline

On 10 December 2026, all 15 fixture cases were opened in Chromium 158.0.8127.0 at 320 × 800 CSS px with axe-core 4.12.1. The scan selected tags `wcag2a`, `wcag2aa`, `wcag21a`, `wcag21aa`, `wcag22a` and `wcag22aa`. The button-name probe returned pass, violation and inapplicable for the three variants respectively. The other seeded failures produced no axe violation or incomplete result in these runs.

Browser checks separately confirmed the Tab and Shift+Tab trap, the removed focus outline, the missing error association and live-region role, and the horizontal overflow (688 px document width at a 320 px viewport). The form probe inspected markup and did not evaluate the announcement with a screen reader. The reflow probe measured a narrow viewport and did not execute browser zoom. Spectra was not run in this project, so all Spectra candidates remain unverified. These fixtures establish a narrow comparison baseline for the tested states.

See the [pilot rule descriptions, remediation and retests](Spectra_Rule_Catalogue.md#pilot-remediation-and-retests) for detailed advice.
