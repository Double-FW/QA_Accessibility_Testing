"""Render the rule lookup and WCAG 2.2 A/AA candidate matrices."""

import argparse
from collections import Counter
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
TECHNIQUE_DIR = {
    "ARIA": "aria", "C": "css", "F": "failures", "G": "general",
    "H": "html", "PDF": "pdf", "SCR": "client-side-script",
    "SL": "silverlight", "SMIL": "smil", "SVR": "server-side-script",
    "T": "text", "FLASH": "flash",
}


def criterion_links(ids, standards):
    return ", ".join(
        f"[{number}]({standards[number]['url']})"
        + (" (removed)" if standards[number]["level"] == "removed" else "")
        for number in ids
    ) or "—"


def other_links(rule):
    links = []
    for code in rule["techniques"]:
        family = code.rstrip("0123456789")
        links.append(f"[{code}](https://www.w3.org/WAI/WCAG22/Techniques/{TECHNIQUE_DIR[family]}/{code})")
    for attribute in rule["aria_attributes"]:
        version = "1.3" if attribute in ("aria-braillelabel", "aria-brailleroledescription") else "1.2"
        links.append(f"[`{attribute}`](https://www.w3.org/TR/wai-aria-{version}/#{attribute})")
    return ", ".join(links) or "—"


def rule_lookup(data):
    standards = data["standards"]
    rules = data["rules"]
    counts = Counter(rule["mode"] for rule in rules)
    lines = [
        "# Spectra web accessibility rule catalogue", "",
        f"BrowserStack public documentation snapshot from {data['web_documentation_snapshot']}. "
        f"It includes {counts['automated']} automated and {counts['assisted']} assisted rule pages.", "",
        "Open a rule for BrowserStack’s description, remediation guidance, examples and references where published. "
        "The WCAG column lists criterion references identified in the rule pages. "
        "The final column points to W3C versions of identified Techniques and ARIA attributes. "
        "An empty cell means no entry was collected for that field. Other references remain available on the rule page.", "",
        "An ID can occur under both modes. Assisted classifications follow BrowserStack’s index, "
        "including rules listed under multiple categories. Rule availability and behaviour depend on the product, "
        "version and enabled profile. See the [WCAG candidate matrix](WCAG_2.2_Spectra_Candidates.md) "
        "and [pilot](Spectra_Pilot.md) for evidence limits and follow-up tests.", "",
    ]
    for mode in ("automated", "assisted"):
        lines += [
            f"## {mode.title()} rules", "",
            "| Rule | BrowserStack category | WCAG cited | W3C technique or ARIA attribute |",
            "| --- | --- | --- | --- |",
        ]
        for rule in (record for record in rules if record["mode"] == mode):
            lines.append(
                f"| [`{rule['id']}`]({rule['url']}) | {', '.join(rule['categories'])} | "
                f"{criterion_links(rule['publisher_wcag'], standards)} | {other_links(rule)} |"
            )
        lines.append("")
    lines += ["## Pilot remediation and retests", ""]
    for rule in rules:
        details = rule.get("pilot")
        if details is None:
            continue
        cited = criterion_links(details["wcag"], standards)
        sources = [f"[BrowserStack rule]({rule['url']})"]
        sources.extend(f"[W3C reference {index}]({url})" for index, url in enumerate(details["other_sources"], 1))
        lines += [
            f"### {rule['id']} ({rule['mode']})", "",
            details["description"], "",
            f"Proposed relationship to **{details['canonical_test']}** and WCAG {cited}. "
            f"Execution status is {details['status']}.", "",
            f"- **Remediation.** {details['remediation']}",
            f"- **Retest.** {details['retest']}",
        ]
        if details["fixture"] is not None:
            lines.append(f"- **Fixture.** Use `topic={details['fixture']}` where applicable.")
        lines += [f"- {' · '.join(sources)}", ""]
    return "\n".join(lines)


def candidate_matrix(data):
    lines = [
        "# WCAG 2.2 A and AA Spectra candidate matrix", "",
        "This view lists candidate automated and assisted checks for each active A or AA criterion. "
        "It uses references identified in BrowserStack’s rule pages and additional documented "
        "relationships from the [pilot](Spectra_Pilot.md). Each link is a starting point for "
        "validation against the selected version and configuration.", "",
        "A blank entry means this snapshot has no recorded candidate in that mode. "
        "A documented relationship supplies no product result on its own. Use the "
        "[canonical relationship register](../Canonical_WCAG_AA_Relationship_Register.md) and "
        "[coverage gaps and extended assessments](../WCAG_2.2_Coverage_Gaps_and_Extended_Assessments.md) "
        "to plan the applicable manual and assistive-technology work.", "",
        "| WCAG 2.2 criterion | Level | Automated candidate rules | Assisted candidate rules |",
        "| --- | --- | --- | --- |",
    ]
    for number, criterion in data["standards"].items():
        if criterion["level"] not in ("A", "AA"):
            continue
        cells = []
        for mode in ("automated", "assisted"):
            matches = []
            for rule in data["rules"]:
                ids = set(rule["publisher_wcag"]) | set(rule.get("pilot", {}).get("wcag", []))
                if rule["mode"] == mode and number in ids:
                    matches.append(f"[`{rule['id']}`]({rule['url']})")
            cells.append(", ".join(matches) or "—")
        label = f"[{number} {criterion['title']}]({criterion['url']})"
        lines.append(f"| {label} | {criterion['level']} | {' | '.join(cells)} |")
    return "\n".join(lines) + "\n"



def alternative_matrix(data, standards):
    sources = data["sources"]
    ibm_revision = sources["ibm_source_revision"]
    ibm_source = f"https://github.com/IBMa/equal-access/tree/{ibm_revision}/accessibility-checker-engine/src/v4/rules"
    htmlcs_version = sources["html_codesniffer_version"]
    row_titles = ["Alfa automatic", "Alfa assisted", "IBM Equal Access", "QualWeb ACT", "HTML_CodeSniffer"]
    fields = ["alfa_automated", "alfa_semi_automated", "ibm_equal_access", "qualweb_act", "html_codesniffer"]
    lines = [
        "# WCAG 2.2 A and AA alternative engine candidates", "",
        "Select a criterion and inspect the native check. These are documented relationships for review. "
        "Confirm the rule’s actual assertion, applicability, version and remaining procedure before using it in a test plan. "
        "An empty cell indicates no relationship from these sources. See the "
        "[mapping validation register](Engine_Mapping_Validation.md) and the "
        "[structure and language validation](Engine_Structure_Validation.md) for the fixture-qualified subset, the "
        "[engine comparison pilot](Engine_Comparison_Pilot.md) for the original baseline and the "
        "[Spectra matrix](WCAG_2.2_Spectra_Candidates.md) for BrowserStack.", "",
        f"- **IBM Equal Access.** Rule declarations that explicitly reference the `WCAG_2_2` ruleset "
        f"at [the pinned source revision]({ibm_source}). Check the deployed archive, selected policy "
        "and report levels before relying on a rule.",
        f"- **Alfa.** The [W3C automatic](https://www.w3.org/WAI/standards-guidelines/act/implementations/alfa/) "
        f"and [semi-automated](https://www.w3.org/WAI/standards-guidelines/act/implementations/alfa-assisted/) "
        f"ACT implementation reports for {sources['alfa_w3c_report_version']}, joined to the "
        "[W3C criterion-to-ACT index](https://www.w3.org/WAI/standards-guidelines/act/rules/). "
        "A rule can be listed under both implementation modes. Use the actual evaluator and oracle settings to determine human follow-up.",
        f"- **QualWeb.** Native rule IDs from the ACT module {sources['qualweb_act_version']} "
        f"running in core {sources['qualweb_core_version']}, joined by the ACT rule IDs the module reports. "
        "[QualWeb modules](https://github.com/qualweb/qualweb/tree/main/packages)",
        f"- **HTML_CodeSniffer.** Candidate check identifiers from the WCAG2AA ruleset in "
        f"[{htmlcs_version}](https://www.npmjs.com/package/html_codesniffer/v/{htmlcs_version}). "
        "This is the upstream WCAG 2.1 profile. It emits manual notices as well as automated findings.", "",
        "| Criterion | " + " | ".join(row_titles) + " |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for number, matches in data["criteria"].items():
        item = standards[number]
        label = f"[{number} {item['title']}]({item['url']})"
        cells = []
        for field in fields:
            entries = matches.get(field, [])
            if field.startswith("alfa_"):
                rendered = [f"[`{entry.upper()}`](https://alfa.siteimprove.com/rules/{entry})" for entry in entries]
            elif field == "ibm_equal_access":
                rendered = [f"[`{entry}`]({ibm_source}/{entry}.ts)" for entry in entries]
            else:
                rendered = [f"`{entry}`" for entry in entries]
            cells.append(", ".join(rendered) or "—")
        lines.append(f"| {label} | {' | '.join(cells)} |")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check that the Markdown views are current")
    args = parser.parse_args()
    data = json.loads((ROOT / "spectra-rules.json").read_text(encoding="utf-8"))

    keys = [(rule["mode"], rule["id"]) for rule in data["rules"]]
    if len(set(keys)) != len(keys):
        parser.exit(1, "Duplicate mode and rule ID in spectra-rules.json\n")

    alternatives = json.loads((ROOT / "engine-candidates.json").read_text(encoding="utf-8"))
    views = {
        "Spectra_Rule_Catalogue.md": rule_lookup(data),
        "WCAG_2.2_Spectra_Candidates.md": candidate_matrix(data),
        "WCAG_2.2_Engine_Candidates.md": alternative_matrix(alternatives, data["standards"]),
    }
    for filename, content in views.items():
        path = ROOT / filename
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                parser.exit(1, f"Regenerate {path.name} with {Path(__file__).name}\n")
        else:
            path.write_text(content, encoding="utf-8")


if __name__ == "__main__":
    main()
