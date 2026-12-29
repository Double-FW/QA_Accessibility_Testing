"""Render the non-authoritative canonical test navigation view; no source mutation."""
import argparse,hashlib,re
from pathlib import Path
from urllib.parse import quote
ROOT=Path(__file__).resolve().parents[1]
REVISION="26ef770bceb2d4058601400051f806972293f000"
PINS={'Canonical Test Library.md': '50c2d1f5e4f615f48184458c4fa17f4e0dab6bc9c20fe8582ed59851a4eba515', 'Canonical_Test_Library_WCAG_AA_Summary.md': 'b6147c017800a39c1cba378cbd079b88a0fbbcbf6b536735139a71f19abb7fbc', 'Canonical_WCAG_AA_Relationship_Register.md': '2b753118d964b23bdedcdc55fcf6afbd177bc98788fe5bad13650b123e2581da'}
OUTPUT="Canonical_Test_Selection_Catalogue.md"

def cell(s):return " ".join(s.split()).replace("|",r"\|")
def anchor(s):return re.sub(r"[^\w -]","",s.lower()).replace(" ","-")
def link(path,start,end):return f"https://github.com/Double-FW/QA_Accessibility_Testing/blob/{REVISION}/{quote(path)}?plain=1#L{start}-L{end}"
def render(root=ROOT):
    for p,digest in PINS.items():
        if hashlib.sha256((root/p).read_bytes()).hexdigest()!=digest:
            raise ValueError(f"Source changed: {p}; review and update source pin and revision before regenerating")
    lib,summary,reg=[(root/p).read_text() for p in PINS]
    markers=list(re.finditer(r"^(?:([A-J])\. (.+)|(\d+)\. (.+))$",lib,re.M))
    groups={}; rows={}
    for i,m in enumerate(markers):
        if m[1]:
            group=m[1]+" "+m[2];groups[group]=[];continue
        end=markers[i+1].start() if i+1<len(markers) else len(lib)
        body=lib[m.end():end].strip()
        if not body.startswith("Requirement\n") or "\nSupported user behaviour\n" not in body:
            raise ValueError(f"Unrecognised source record {m[3]}")
        requirement,behaviour=body.removeprefix("Requirement\n").split("\nSupported user behaviour\n",1)
        id=f"CTL-{int(m[3]):03d}"
        if id in rows:raise ValueError(f"Duplicate source ID {id}")
        rows[id]=(m[4],requirement,behaviour,lib.count("\n",0,m.start())+1,lib.count("\n",0,end-1)+1)
        groups[group].append(id)
    summaries={}
    for l in summary.splitlines():
        if re.match(r"^\| \d+ \|",l):
            number,title,pour,sc,classification,note=[x.strip() for x in l.split("|")[1:-1]]
            id=f"CTL-{int(number):03d}"
            if id in summaries:raise ValueError(f"Duplicate summary ID {id}")
            summaries[id]=(title,pour,sc,classification)
    relationships={}
    for no,l in enumerate(reg.splitlines(),1):
        if re.match(r"^\| CTL-\d+ \|",l):
            id,title,sc,name,level,relation,classification,note=[x.strip() for x in l.split("|")[1:-1]]
            relationships.setdefault(id,[]).append((title,sc,relation,classification,no))
    if not set(rows)==set(summaries)==set(relationships):
        raise ValueError("Canonical, summary and relationship inventories differ")
    for id,(title,*_) in rows.items():
        if summaries[id][0]!=title or any(t!=title or c!=summaries[id][3] for t,sc,rel,c,no in relationships[id]):
            raise ValueError(f"Source title or classification conflict: {id}")
    out=["# Canonical test selection catalogue","",f"**Source snapshot:** `{REVISION}` · **{len(rows)} repository requirements and recommended practices**.","",
        "This generated navigation view helps people select canonical outcomes. It is not a second test library or RAG/export source, not an executable runner or evidence of test results. Retrieve the full [canonical library](Canonical%20Test%20Library.md), [WCAG relationship register](Canonical_WCAG_AA_Relationship_Register.md) and [summary](Canonical_Test_Library_WCAG_AA_Summary.md) for conditions and exceptions. The source statements below are selection excerpts, not new requirements.",
        "", "For every row record scoped observations against the stated condition, configuration, method, expected and actual result, evidence and limitations. Select the appropriate method from [Testing Approach](Testing_Approach.md); no result or method equivalence is established by this view. Partial support cannot prove a full criterion; organisation-policy relationships are not WCAG failures. Do not turn an untested or blocked check into a pass.",
        "", "## Contents",""]
    out += [f"- [{g}](#{anchor(g)}) ({len(ids)})" for g,ids in groups.items()]
    for g,ids in groups.items():
        out += ["",f"## {g}","","| Test ID | Test name | What is evaluated | Intended user outcome | Classification and exact relationship links |","| --- | --- | --- | --- | --- |"]
        for id in ids:
            title,req,why,start,end=rows[id];_,pour,sc,classification=summaries[id]
            rels="; ".join(f"[{cell(sc)} – {cell(rel)}]({link(list(PINS)[2],no,no)})" for _,sc,rel,_,no in relationships[id])
            out.append(f"| [{id}]({link(list(PINS)[0],start,end)}) | {cell(title)} | {cell(req)} | {cell(why)} | {cell(classification)}; {rels} |")
    out += ["","## Maintenance","","Run `python scripts/render_test_selection_catalogue.py --check`. For an authorised source update, review the three sources, update the pinned revision and digests together, then render without `--check`. Keep the existing publication allowlist and frozen source copies unchanged."]
    return "\n".join(out)+"\n"
def main():
    p=argparse.ArgumentParser();p.add_argument("--check",action="store_true");a=p.parse_args()
    target=ROOT/OUTPUT;out=render()
    if a.check:
        if target.read_text()!=out:raise SystemExit("Stale test selection catalogue")
        print("Selection catalogue matches canonical IDs and source pins.")
    else:target.write_text(out)
if __name__=="__main__":main()
