#!/usr/bin/env python3
"""Merge the US, DACH and China datasets into one normalised dataset and inline it
into src/template.html -> Orise-Global-Pharma-Investment-Dashboard.html

Usage: python3 build.py
"""
import json, re, pathlib

ROOT = pathlib.Path(__file__).parent
FX_EUR_PER_USD = 0.86   # same indicative rate the DACH dashboard used (1 USD = 0.86 EUR)
FX_NOTE = "EUR/CHF amounts converted at 1 CHF = 1.07 EUR and 1 USD = 0.86 EUR (indicative, as in the DACH dashboard; Italy uses the same EUR rate); CNY amounts use the USD equivalents from the China dashboard."

MARKETS = [
    {"id": "US", "name": "United States", "short": "US", "file": "us.json"},
    {"id": "DACH", "name": "DACH (Germany · Austria · Switzerland)", "short": "DACH", "file": "dach.json"},
    {"id": "CN", "name": "China", "short": "China", "file": "cn.json"},
    {"id": "IT", "name": "Italy", "short": "Italy", "file": "it.json"},
    {"id": "IE", "name": "Ireland", "short": "Ireland", "file": "ie.json"},
    {"id": "BX", "name": "Benelux (Belgium · Netherlands · Luxembourg)", "short": "Benelux", "file": "bx.json"},
]

# Optional alias map: account name (lower-case, parenthetical stripped) -> canonical name
ALIASES = {"roche": "Roche", "wuxi apptec": "WuXi AppTec", "johnson & johnson": "Johnson & Johnson Innovative Medicine",
           "msd": "Merck & Co.", "alexion": "AstraZeneca", "msd animal health": "Merck & Co."}


def canon(name):
    base = re.sub(r"\s*\(.*?\)", "", name).strip()
    base = ALIASES.get(base.lower(), base)
    return base, re.sub(r"[^a-z0-9]+", "-", base.lower()).strip("-")


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def apply_updates(market_id, d, items):
    """Merge data/updates/*.json (new sites, accounts, patches) into one market's native data."""
    for f in sorted((ROOT / "data" / "updates").glob("*.json")):
        u = json.load(open(f))
        m = u["markets"].get(market_id)
        if not m:
            continue
        have = {a["id"] for a in d["accounts"]}
        d["accounts"] += [a for a in m.get("accounts", []) if a["id"] not in have]
        for s in m.get("sites", []):
            s = dict(s)
            s.setdefault("id", slug(s["account"] + " " + s["site_name"])[:70])
            s["added"] = u["date"]
            d["sites"].append(s)
            items.append({"date": u["date"], "market": market_id, "kind": "new", "site": s["id"], "account": s["account"], "name": s["site_name"]})
        by_id = {s["id"]: s for s in d["sites"]}
        for sid, patch in m.get("patch", {}).items():
            s = by_id.get(sid)
            if not s:
                print("WARNING: patch target not found:", market_id, sid)
                continue
            patch = dict(patch)
            note = patch.pop("updated_note", "")
            more = patch.pop("add_sources", [])
            s.update(patch)
            s["notes"] = ((s.get("notes") or "") + f" | Update {u['date']}: {note}").strip(" |") if note else s.get("notes")
            s["sources"] = (s.get("sources") or []) + more
            s["updated"] = u["date"]
            items.append({"date": u["date"], "market": market_id, "kind": "updated", "site": sid, "account": s["account"], "name": s["site_name"], "text": note})
        if m.get("as_of"):
            d["as_of"] = m["as_of"]


def epc_payload(account_ids, shared):
    """EPC research data for the EPC view. In the shared (artifact) build, rows that rest on internal evidence only
    are withheld and the internal wording on 'public + internal' rows is replaced, because the matrix says they are
    not suitable for public attribution."""
    d = json.load(open(ROOT / "data" / "epc.json"))
    projects, withheld = [], 0
    for p in d["projects"]:
        p = dict(p)
        if p["account_id"] not in account_ids:
            p["account_id"] = None
        if shared and p["internal"] == "only":
            withheld += 1
            continue
        if shared and p["internal"] == "corroborated":
            p.update(comments="Public involvement acknowledged; internal corroboration is not shown in the shared version.",
                     notes="Public involvement acknowledged. Internal notes are not shown in the shared version.",
                     services="Detailed scope to verify", status="Status to verify", status_group="Status to verify",
                     evidence="Project involvement publicly acknowledged", evidence_group="Acknowledged", internal="")
        if shared:  # drop any remaining sentence that cites internal correspondence
            for k in ("comments", "notes"):
                p[k] = " ".join(s for s in re.split(r"(?<=[.!?])\s+", p[k]) if not re.search(r"internal (correspondence|email|source)", s, re.I))
        projects.append(p)
    counts = {}
    for p in projects:
        counts[p["evidence_group"]] = counts.get(p["evidence_group"], 0) + 1
    method = (
        "<p>Built from the Global EPCM Pharma Project Matrix (second draft, 19 October 2026): one row per project with the EPCM firm, customer, size, dates, services, status, evidence level and source. "
        "Cell text is shown as written; the filters group the free-text status and evidence into a few values.</p>"
        "<ul><li><b>Confirmed</b>: the firm's role or award is publicly stated on a first-party page or in trade press (%d rows).</li>"
        "<li><b>Acknowledged</b>: the firm is named on a project but the scope is not described (%d).</li>"
        "<li><b>Provisional</b>: the customer and project are public but the EPCM attribution is a working assumption, marked '(?)' in the matrix (%d).</li>"
        "<li><b>Not verified</b>: sector activity is public but no named project is verified (%d).</li>"
        "<li><b>Public + internal</b> and <b>Internal only</b>: rows that rely on internal correspondence. The matrix says not to present them externally as confirmed awards (%d and %d).</li></ul>"
        "<p>Status groups: <b>Active</b> (in delivery, awarded, under construction), <b>Announced</b>, <b>Completed / reference</b> (portfolio and case-study projects) and <b>Status to verify</b>. Many rows are reference projects, so the list shows who has worked on what, not live opportunities. "
        "Customers that are also pharma accounts in the dashboard link to the account view. Project sizes are as stated by the source and are not converted.</p>"
        % (counts.get("Confirmed", 0), counts.get("Acknowledged", 0), counts.get("Provisional", 0), counts.get("Not verified", 0),
           counts.get("Public + internal", 0), counts.get("Internal only", 0))
    )
    if shared and withheld:
        method += "<p><b>Shared version:</b> %d internal-only BD leads are not shown, and the internal wording on 2 public + internal rows is replaced. They are in the full version of the file in the repository.</p>" % withheld
    elif not shared:
        method += "<p><b>Internal leads</b> are flagged in orange. Keep this version internal.</p>"
    return {"projects": projects, "as_of": d["as_of"], "source_file": d["source_file"], "method_html": method}


def main():
    accounts = {}      # canonical id -> {id,name,markets:{M:{...}}}
    sites = []
    regions = {}       # global region code -> {name, market, country}
    gaps = {}
    as_of = {}
    update_items = []
    acct_names = {}
    for m in MARKETS:
        d = json.load(open(ROOT / "data" / m["file"]))
        apply_updates(m["id"], d, update_items)
        as_of[m["id"]] = d["as_of"]
        gaps[m["id"]] = d["gaps_html"]
        id_map = {}
        for a in d["accounts"]:
            cname, cid = canon(a["name"])
            id_map[a["id"]] = cid
            acct_names[(m["id"], a["id"])] = cname
            acc = accounts.setdefault(cid, {"id": cid, "name": cname, "markets": {}})
            entry = {
                "tier": a.get("priority_tier"),
                "tier_reason": a.get("priority_reason"),
                "footprint": a.get("us_footprint_summary") or a.get("footprint_summary") or "",
                "strategy": a.get("investment_strategy_summary") or "",
                "ownership": a.get("ownership_note") or "",
                "incumbents": a.get("incumbent_vendors_general") or "",
                "roles": a.get("roles") or "",
                "source_name": a["name"],
            }
            prev = acc["markets"].get(m["id"])
            if prev:  # two source accounts fold into one customer in this market (e.g. MSD + MSD Animal Health)
                for k in ("tier_reason", "footprint", "strategy", "ownership", "incumbents", "roles"):
                    if entry[k] and entry[k] not in prev[k]:
                        prev[k] = (prev[k] + " | " + entry[k]) if prev[k] else entry[k]
                prev["source_name"] += " + " + a["name"]
            else:
                acc["markets"][m["id"]] = entry
        for s in d["sites"]:
            if m["id"] == "US":
                usd, cur, local, country, rcode = s.get("investment_usd"), "USD", s.get("investment_display"), "United States", "US-" + s["state"]
            elif m["id"] == "CN":
                usd, cur, local, country, rcode = s.get("investment_usd"), "CNY/USD", s.get("investment_display"), "China", "CN-" + s["state"]
            else:
                cur = s.get("currency")
                usd = round(s["eur"] / FX_EUR_PER_USD) if s.get("eur") is not None else None
                local, country, rcode = s.get("investment_display"), s.get("country"), s["state"]  # already DE-BY etc.
            regions[rcode] = {"name": d["region_names"].get(s["state"], s["state"]), "market": m["id"], "country": country}
            sites.append({
                "id": m["id"].lower() + "-" + s["id"],
                "market": m["id"],
                "account": id_map[s["account"]],
                "site_name": s["site_name"],
                "site_name_zh": s.get("site_name_zh"),
                "city": s["city"], "country": country, "region": rcode,
                "lat": s["lat"], "lon": s["lon"],
                "project_type": s["project_type"], "modality": s.get("modality") or [],
                "investment_usd": usd, "investment_display": local, "currency": cur,
                "jobs": s.get("jobs"), "status": s.get("status"), "expected_start": s.get("expected_start"),
                "in_window": s.get("in_window"), "added": s.get("added"), "updated": s.get("updated"),
                "opportunity_status": s["opportunity_status"],
                "technical_scope": s.get("technical_scope"), "orise_fit": s.get("orise_fit") or [],
                "incumbent_vendors": s.get("incumbent_vendors") or "",
                "sources": s.get("sources") or [], "notes": s.get("notes") or "",
            })
    for r in regions.values():
        pass
    updates = []
    for f in sorted((ROOT / "data" / "updates").glob("*.json")):
        u = json.load(open(f))
        its = [dict(i, site=i["market"].lower() + "-" + i["site"], account_name=acct_names.get((i["market"], i["account"]), i["account"]))
               for i in update_items if i["date"] == u["date"]]
        updates.append({"date": u["date"], "label": u["label"], "searched": u["searched"], "no_change": u.get("no_change", {}), "items": its})
    data = {
        "updates": updates, "markets": MARKETS, "accounts": sorted(accounts.values(), key=lambda a: a["name"].lower()),
        "sites": sites, "regions": regions, "gaps": gaps, "as_of": as_of, "fx_note": FX_NOTE,
        "offering_areas": [
            "SCADA / process control and automation", "MES implementation and integration",
            "Digitalization / Industry 4.0", "Validation / CSV / data integrity",
            "Legacy system modernization and migration", "Lifecycle support and managed services"],
    }
    logo = (ROOT / "src" / "logo.txt").read_text().strip()
    base = (ROOT / "src" / "template.html").read_text()
    base = base.replace("/*__DATA__*/null", json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))
    base = base.replace("__LOGO__", logo)
    base = base.replace("/*__BASEMAP__*/null", (ROOT / "data" / "basemap.json").read_text().strip())
    base = base.replace("/*__LEAFLET_CSS__*/", (ROOT / "src" / "leaflet.css").read_text())
    account_ids = {a["id"] for a in data["accounts"]}
    out = ROOT / "Orise-Global-Pharma-Investment-Dashboard.html"
    # Full version (repo / standalone file): every EPC row, internal leads flagged
    html = base.replace("/*__EPC__*/null", json.dumps(epc_payload(account_ids, shared=False), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))
    out.write_text(html)
    # Claude Artifact variant (shared by link): body-only page, internal-only EPC leads withheld
    shared = base.replace("/*__EPC__*/null", json.dumps(epc_payload(account_ids, shared=True), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))
    title = re.search(r"<title>.*?</title>", shared, re.S).group(0)
    style = re.search(r"<style>.*?</style>", shared, re.S).group(0)
    body = re.search(r"<body>(.*)</body>", shared, re.S).group(1)
    (ROOT / "dist").mkdir(exist_ok=True)
    (ROOT / "dist" / "artifact.html").write_text(title + "\n" + style + "\n" + body)
    multi = [a["name"] for a in data["accounts"] if len(a["markets"]) > 1]
    print(f"wrote {out.name}: {len(sites)} sites, {len(accounts)} accounts ({len(multi)} in 2+ markets: {', '.join(multi)})")


if __name__ == "__main__":
    main()
