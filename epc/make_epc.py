#!/usr/bin/env python3
"""Read epc/matrix.xlsx (Global EPCM Pharma Project Matrix) and write data/epc.json for build.py.

One record per matrix row. Cell text is kept as written; this script only
  - strips the '(?)' marker from the firm name and records it as `firm_provisional`,
  - groups the free-text Project Status and Evidence Level into a few filter values,
  - flags rows that rely on internal evidence (`internal`: 'only' or 'corroborated'),
  - links a customer to a dashboard account id when the customer is one of the pharma accounts.
Requires openpyxl (only to regenerate the data; the dashboard itself needs nothing).
"""
import json, pathlib, re
import openpyxl

ROOT = pathlib.Path(__file__).resolve().parent.parent

# Customer text in the matrix -> dashboard account id (only where the customer is one of the pharma accounts)
ACCOUNT_LINKS = {
    "AstraZeneca": "astrazeneca", "Avid Bioservices": "avid-bioservices", "Bayer Healthcare": "bayer", "BioNTech": "biontech",
    "Boehringer Ingelheim": "boehringer-ingelheim", "Bristol Myers Squibb": "bristol-myers-squibb", "CSL Behring": "csl-csl-seqirus",
    "CSL Seqirus": "csl-csl-seqirus", "Eli Lilly": "eli-lilly", "Eli Lilly and Company": "eli-lilly",
    "FUJIFILM Biotechnologies (formerly FUJIFILM Diosynth Biotechnologies)": "fujifilm-biotechnologies", "GSK": "gsk",
    "Johnson & Johnson": "johnson-johnson-innovative-medicine", "Johnson & Johnson Innovative Medicine": "johnson-johnson-innovative-medicine",
    "Merck Group / Merck KGaA": "merck-kgaa", "Merz Group Services GmbH": "merz-pharma", "National Resilience, Inc.": "national-resilience",
    "Novartis Pharma AG": "novartis", "Novo Nordisk": "novo-nordisk", "Pfizer": "pfizer", "Roche Diagnostics": "roche", "Sanofi": "sanofi",
    "Takeda": "takeda", "UCB": "ucb", "WuXi Biologics": "wuxi-biologics",
}


def status_group(s):
    s = s.lower()
    if "internal bd lead" in s: return "Internal BD lead"
    if "announced" in s or "future" in s: return "Announced"
    if re.search(r"in delivery|award|under construction|current activity|appointed", s): return "Active"
    if re.search(r"completed|reference|operational", s): return "Completed / reference"
    return "Status to verify"


def evidence_group(e):
    e = e.lower()
    if "internal evidence only" in e: return "Internal only"
    if "provisional" in e: return "Provisional"
    if "not verified" in e: return "Not verified"
    if "internal" in e: return "Public + internal"
    if "acknowledged" in e: return "Acknowledged"
    return "Confirmed"


def s(v):
    if v is None: return ""
    if hasattr(v, "strftime"): return v.strftime("%Y-%m-%d")
    return str(v).strip()


def main():
    ws = openpyxl.load_workbook(ROOT / "epc" / "matrix.xlsx", data_only=True).active
    rows = list(ws.iter_rows(values_only=True))
    head = [str(h) for h in rows[0]]
    projects = []
    for i, r in enumerate(rows[1:]):
        d = dict(zip(head, r))
        if not any(r): continue
        firm_raw = s(d["EPCM Name"])
        ev = s(d["Evidence Level"])
        grp = evidence_group(ev)
        projects.append({
            "id": f"epc-{i+1}",
            "firm": firm_raw.replace("(?)", "").strip(),
            "firm_provisional": "(?)" in firm_raw or "provisional" in ev.lower(),
            "region": s(d["Region"]), "country": s(d["Country"]),
            "customer": s(d["Customer"]), "account_id": ACCOUNT_LINKS.get(s(d["Customer"])),
            "project": s(d["Project Name"]), "size": s(d["Project Size"]),
            "start": s(d["Start Date"]), "go_live": s(d["Go Live Date"]),
            "services": s(d["Services Offered"]), "partners": s(d["Known Delivery Partners"]),
            "comments": s(d["Comments"]), "status": s(d["Project Status"]), "status_group": status_group(s(d["Project Status"])),
            "evidence": ev, "evidence_group": grp,
            "url": s(d["Source URL"]), "source_title": s(d["Source Title"]), "source_quality": s(d["Source Quality"]),
            "verified": s(d["Last Verified"]), "attribution_source": s(d["EPCM Attribution Source"]), "notes": s(d["Verification Notes"]),
            "internal": "only" if grp == "Internal only" else ("corroborated" if grp == "Public + internal" else ""),
        })
    out = {"projects": projects, "as_of": max(p["verified"] for p in projects), "source_file": "Global_EPCM_Pharma_Project_Matrix_SecondDraft_191026.xlsx"}
    (ROOT / "data" / "epc.json").write_text(json.dumps(out, ensure_ascii=False, indent=0))
    firms = sorted({p["firm"] for p in projects})
    print("ok", len(projects), "projects,", len(firms), "firms:", ", ".join(firms))
    print("internal only:", sum(p["internal"] == "only" for p in projects), "| corroborated:", sum(p["internal"] == "corroborated" for p in projects),
          "| linked to dashboard accounts:", sum(bool(p["account_id"]) for p in projects))


main()
