#!/usr/bin/env python3
"""December 2026 research update (searched 17 Dec 2026): new projects and status changes since each market's last data date.

Writes data/updates/2026-12-17.json. build.py merges it into each market's native data after loading, so it survives
re-running the per-market generators (italy/make_it.py etc.). Records use each market's native schema.

Sources are search-result summaries of the cited pages (the pages themselves were not opened), so each figure should be
spot-checked against its link before being quoted to a customer. Where reports disagree, the difference is in the notes.
"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
DATE = "2026-12-17"
EA = "Assessed from project scope; no public statement about automation or digital scope was found."

def S(url, pub, date, conf): return {"url": url, "publisher": pub, "date": date, "confidence": conf}
def F(area, strength, reason): return {"area": area, "strength": strength, "reason": reason}
SC, MES, DIG, CSV, LEG, LIF = ("SCADA / process control and automation", "MES implementation and integration", "Digitalization / Industry 4.0",
    "Validation / CSV / data integrity", "Legacy system modernization and migration", "Lifecycle support and managed services")
OPEN, MON, LATE = "OPEN OPPORTUNITY", "Monitor", "Closed/late"

def us_acc(id, name, tier, foot, strat, reason):
    return {"id": id, "name": name, "ownership_note": "", "us_footprint_summary": foot, "investment_strategy_summary": strat,
            "priority_tier": tier, "priority_reason": reason, "incumbent_vendors_general": ""}

US_ACCOUNTS = [
 us_acc("bayer", "Bayer", "Tier 2", "Bayer's first major greenfield pharma production project in North America is planned at New Albany, Ohio (announced 2 Oct 2026). Bayer says it has spent more than $7B on US pharma R&D and manufacturing over five years.",
        "$2.2B flexible, modular drug substance and drug product campus; first module 2031, second 2034.", "Large greenfield, but first operations are about five years out (2031), so entry is early design and technology selection."),
 us_acc("bracco", "Bracco", "Tier 3", "Bracco Imaging's first US manufacturing site for injectable contrast media is planned at Sanford, North Carolina (announced late Oct 2026).",
        "$230M processing and warehouse facility; about 200 jobs; fully staffed by 2031.", "New sterile injectable site, but no construction or start-up timeline is public."),
 us_acc("cambrex", "Cambrex", "Tier 3", "Cambrex's Charles City, Iowa API campus (100 years old in 2026). A new 'Pharma 5' plant is under way.",
        "$120M expansion adding about 25% capacity for small-molecule APIs, HPAPIs and synthetic peptides; groundbreaking 29 Oct 2026; completion Q4 2028.", "Clear dated build with commissioning in 2028; API chemistry means SCADA and batch-record scope."),
 us_acc("simtra", "Simtra BioPharma Solutions", "Tier 3", "Sterile injectable CDMO campus in Bloomington, Indiana; Building H opened 9 Nov 2026.",
        "$250M+ Building H with two syringe lines and a vial line with lyophilisers; Simtra plans to grow from 11 to 18 filling lines by 2027.", "Building H is open; start-up, validation support and lifecycle work remain, plus further lines planned by 2027."),
 us_acc("acg-capsules", "ACG Capsules", "Tier 3", "US unit of ACG (capsule manufacturer), planning a facility in Guilford County, North Carolina (announced 24 Nov 2026).",
        "$125M, 125,000 sq ft; state grant up to $2.16M over 12 years; about 240 jobs.", "Capsule shells are a supplier product rather than drug manufacturing; low fit."),
 us_acc("transpirebio", "TranspireBio", "Tier 3", "Inhalation medicines company; broke ground on a 139,000 sq ft site in Pembroke Pines, Florida in early Dec 2026.",
        "cGMP sterile commercial manufacturing, labs and offices; up to 200 jobs; no amount or timeline disclosed.", "New cGMP site, but only one secondary source and no investment figure."),
]

US_SITES = [
 {"id": "pfizer-groton-manufacturing-technology-center", "account": "pfizer", "site_name": "Pfizer Groton Manufacturing Technology Center (clinical API and drug product)",
  "city": "Groton", "state": "CT", "lat": 41.35, "lon": -72.08, "project_type": "BROWNFIELD", "modality": ["clinical-stage API / drug product"],
  "investment_usd": 650000000, "investment_display": "$650 million over five years", "jobs": None, "status": "announced",
  "expected_start": "Construction expected from Q2 2027; operations mid-2031", "opportunity_status": OPEN,
  "technical_scope": "New 220,000 sq ft Manufacturing Technology Center on Pfizer's Groton R&D campus to make clinical-trial APIs and drug products, consolidating staff from several buildings. No state incentives; permanent job numbers not stated.",
  "orise_fit": [F(SC, "Moderate", "New clinical GMP plant to be built out from 2027. " + EA), F(MES, "Moderate", "Clinical batch execution and records for a new facility. " + EA), F(CSV, "Strong", "New GMP facility needs qualification and computerised-system validation. " + EA)],
  "incumbent_vendors": "",
  "sources": [S("https://www.manufacturingdive.com/news/pfizer-650m-manufacturing-technology-center-connecticut/873918/", "Manufacturing Dive", "2026-12", "High"),
              S("https://hartfordbusiness.com/article/pfizer-plans-650m-manufacturing-center-at-groton-campus-to-expand-clinical-research/", "Hartford Business Journal", "2026-12", "High"),
              S("https://www.pharmamanufacturing.com/facilities/article/55417173/pfizer-to-build-650m-manufacturing-technology-center-at-connecticut-campus", "Pharma Manufacturing", "2026-12", "High")],
  "notes": "Announcement date not pinned down: the PharmTech December roundup lists it as the largest tracked project of the month, but it may have been announced in late November. Groton headcount reports differ (about 2,700 vs 4,000)."},
 {"id": "bayer-new-albany-ohio-pharma-campus", "account": "bayer", "site_name": "Bayer New Albany pharmaceutical manufacturing campus",
  "city": "New Albany", "state": "OH", "lat": 40.08, "lon": -82.81, "project_type": "GREENFIELD", "modality": ["drug substance and drug product (oncology, cardiovascular, renal)"],
  "investment_usd": 2200000000, "investment_display": "$2.2 billion", "jobs": 600, "status": "announced",
  "expected_start": "Announced 2 Oct 2026; drug substance module operational 2031; drug product module 2034", "opportunity_status": OPEN,
  "technical_scope": "Flexible, modular greenfield campus combining drug substance and drug product manufacturing, initially for oncology, cardiovascular and renal care. About 600 permanent roles and 1,500 construction roles. Bayer plans to apply for an Ohio Job Creation Tax Credit.",
  "orise_fit": [F(SC, "Strong", "Greenfield modular campus, design phase 2026-27. " + EA), F(MES, "Strong", "New batch production and release flow across two modules. " + EA), F(CSV, "Strong", "Two GMP modules to qualify, 2031 and 2034. " + EA), F(DIG, "Moderate", "Modular design allows a connected plant from the start. " + EA)],
  "incumbent_vendors": "",
  "sources": [S("https://www.bayer.com/media/en-us/bayer-to-invest-2-billion-us-dollars-in-a-new-manufacturing-site-in-the-united-states/", "Bayer", "2026-10-02", "High"),
              S("https://www.fiercepharma.com/pharma/best-yet-come-bayer-doubles-down-us-plans-22b-ohio-manufacturing-site", "Fierce Pharma", "2026-10", "High"),
              S("https://www.pharmamanufacturing.com/facilities/article/55409462/bayer-to-build-22b-pharma-manufacturing-site-in-ohio", "Pharma Manufacturing", "2026-10", "High"),
              S("https://pharmaphorum.com/news/bayer-pledges-22bn-us-manufacturing-facility", "pharmaphorum", "2026-10", "High")],
  "notes": "Reports differ on groundbreaking (next year per NJBiz; mid-2027 per Pharma Manufacturing; one summary says October 2026). Another summary calls it a biologics campus; Bayer's own wording is drug substance and drug product, so the modality is not confirmed."},
 {"id": "bracco-sanford-nc-contrast-media-plant", "account": "bracco", "site_name": "Bracco Imaging Sanford injectable contrast media plant",
  "city": "Sanford", "state": "NC", "lat": 35.48, "lon": -79.18, "project_type": "GREENFIELD", "modality": ["sterile injectables (contrast media)"],
  "investment_usd": 230000000, "investment_display": "$230 million", "jobs": 200, "status": "announced",
  "expected_start": "Announced late Oct 2026; no construction or start-up date given; fully staffed by 2031", "opportunity_status": OPEN,
  "technical_scope": "Bracco's first US manufacturing facility for injectable contrast media: a processing and warehouse facility. North Carolina approved a 12-year job grant of $2.9M for about 200 jobs.",
  "orise_fit": [F(SC, "Moderate", "New sterile processing plant. " + EA), F(MES, "Moderate", "Batch execution for a new injectable site. " + EA), F(CSV, "Strong", "Sterile GMP start-up needs validation. " + EA)],
  "incumbent_vendors": "",
  "sources": [S("https://www.fiercebiotech.com/medtech/bracco-invests-230m-first-us-diagnostic-imaging-manufacturing-facility", "Fierce Biotech", "2026-10", "High"),
              S("https://www.medtechdive.com/news/bracco-invests-230m-to-build-us-plant-for-injectable-contrast-media/873539/", "MedTech Dive", "2026-10", "High"),
              S("https://www.mddionline.com/manufacturing/north-carolina-lands-another-medtech-giant-as-bracco-invests-230m", "MD+DI", "2026-10", "Medium")],
  "notes": "Same group as Bracco in the Italy market (Torviscosa API). No timeline published."},
 {"id": "cambrex-charles-city-pharma-5", "account": "cambrex", "site_name": "Cambrex Charles City 'Pharma 5' API expansion",
  "city": "Charles City", "state": "IA", "lat": 43.07, "lon": -92.67, "project_type": "BROWNFIELD", "modality": ["small molecule API", "HPAPI", "synthetic peptides"],
  "investment_usd": 120000000, "investment_display": "$120 million", "jobs": None, "status": "under construction",
  "expected_start": "Groundbreaking 29 Oct 2026; completion Q4 2028", "opportunity_status": OPEN,
  "technical_scope": "New API plant adding about 25% capacity (160,000 L per the groundbreaking coverage; 140,000 L per the March 2026 announcement) for complex chemistry, controlled substances, HPAPIs and commercial-scale liquid-phase peptide manufacturing.",
  "orise_fit": [F(SC, "Strong", "New reactors, filter dryers and utilities to automate and commission through 2028. " + EA), F(MES, "Moderate", "Batch records for a new commercial plant. " + EA), F(CSV, "Strong", "Commercial API plant start-up. " + EA)],
  "incumbent_vendors": "",
  "sources": [S("https://chemanager-online.com/en/news/cambrex-breaks-ground-on-120-million-expansion-in-iowa", "CHEManager", "2026-11-06", "High"),
              S("https://www.pharmamanufacturing.com/industry-news/news/55415642/cambrex-breaks-ground-on-120m-expansion-at-iowa-site", "Pharma Manufacturing", "2026-10", "High"),
              S("https://www.cambrex.com/news/cambrex-advances-us-and-european-expansions/", "Cambrex", "2026-03-23", "High")],
  "notes": "Jobs and incentives not disclosed. The 140,000 L vs 160,000 L difference is unexplained in the sources."},
 {"id": "simtra-bloomington-building-h", "account": "simtra", "site_name": "Simtra Bloomington Building H sterile injectable expansion",
  "city": "Bloomington", "state": "IN", "lat": 39.17, "lon": -86.53, "project_type": "BROWNFIELD", "modality": ["sterile fill-finish (syringes, vials, lyophilisation)"],
  "investment_usd": 250000000, "investment_display": "$250 million+", "jobs": None, "status": "operational",
  "expected_start": "Opened 9 Nov 2026; Simtra plans 18 filling lines by 2027 (from 11)", "opportunity_status": MON,
  "technical_scope": "153,000 sq ft addition with two prefilled-syringe lines and a vial line with lyophilisers, for GLP-1 and antibody-drug-conjugate demand.",
  "orise_fit": [F(LIF, "Moderate", "Start-up, ramp and further filling lines planned by 2027. " + EA), F(CSV, "Moderate", "New lines still being qualified and added. " + EA)],
  "incumbent_vendors": "",
  "sources": [S("https://www.pharmamanufacturing.com/industry-news/news/55418209/simtra-opens-250m-sterile-injectable-manufacturing-addition-in-indiana", "Pharma Manufacturing", "2026-11", "High"),
              S("https://www.supplychain247.com/article/simtra-opens-250-million-building-h-bloomington-sterile-injectables", "SupplyChain247", "2026-11", "Medium")],
  "notes": "Size (150,000 vs 153,000 sq ft) and job figures differ slightly by source. Separate from the Novo Nordisk (ex-Catalent) Bloomington site."},
 {"id": "acg-capsules-guilford-county-nc", "account": "acg-capsules", "site_name": "ACG Capsules Guilford County capsule plant",
  "city": "Greensboro area (Guilford County)", "state": "NC", "lat": 36.07, "lon": -79.79, "project_type": "GREENFIELD", "modality": ["capsule shells (supplier)"],
  "investment_usd": 125000000, "investment_display": "$125 million", "jobs": 240, "status": "announced",
  "expected_start": "Announced 24 Nov 2026; timeline not found", "opportunity_status": MON,
  "technical_scope": "125,000 sq ft facility in Guilford County; the state could reimburse up to $2.16M over 12 years if job and investment targets are met.",
  "orise_fit": [F(MES, "Weak", "Capsule production is a supplier process, not drug manufacturing. " + EA)],
  "incumbent_vendors": "",
  "sources": [S("https://www.pharmtech.com/view/manufacturing-investments-roundup-december-2026", "PharmTech", "2026-12-03", "Low")],
  "notes": "Only a roundup summary was seen; exact location within the county and timeline not found."},
 {"id": "transpirebio-pembroke-pines-fl", "account": "transpirebio", "site_name": "TranspireBio Pembroke Pines manufacturing and R&D facility",
  "city": "Pembroke Pines", "state": "FL", "lat": 26.01, "lon": -80.30, "project_type": "GREENFIELD", "modality": ["inhalation medicines (sterile cGMP)"],
  "investment_usd": None, "investment_display": "Not disclosed", "jobs": 200, "status": "under construction",
  "expected_start": "Groundbreaking early Dec 2026; completion not found", "opportunity_status": MON,
  "technical_scope": "139,000 sq ft site with cGMP sterile commercial manufacturing, warehousing, labs, quality control and offices; up to 200 jobs.",
  "orise_fit": [F(CSV, "Moderate", "New cGMP sterile site. " + EA), F(MES, "Weak", "Small-company start-up; scope unknown. " + EA)],
  "incumbent_vendors": "",
  "sources": [S("https://www.blackridgeresearch.com/news-releases/transpirebio-breaks-ground-on-139-000-square-foot-inhalation-medicine-facility-in-florida-us", "Black Ridge Research", "2026-12-04", "Low")],
  "notes": "Single secondary source; no company release, amount or timeline found."},
]

US_PATCH = {
 "eli-lilly-lilly-goochland-county-richmond-area-biologics-api-facility-west-creek": {
   "status": "under construction", "updated_note": "Groundbreaking held 22 Oct 2026 (Lilly): integrated API and finished-medicine site making antibody-drug conjugates; investment $5B.",
   "add_sources": [S("https://investor.lilly.com/news-releases/news-release-details/lilly-breaks-ground-richmond-expand-american-manufacturing-next", "Eli Lilly", "2026-10-22", "High")]},
 "eli-lilly-lilly-lehigh-valley-injectable-medicine-device-manufacturing-facility": {
   "status": "under construction", "expected_start": "Groundbreaking 12 Nov 2026 at Fogelsville; operational by 2031",
   "updated_note": "Groundbreaking held 12 Nov 2026 at Fogelsville, Lehigh Valley; will make injectables including retatrutide (investigational obesity treatment); operational by 2031.",
   "add_sources": [S("https://kenya-today.com/report-eli-lilly-breaks-ground-on-35-billion-injectable-drug-plant-in-pennsylvania-26744/", "Kenya Today (report)", "2026-11-12", "Low")]},
 "johnson-johnson-innovative-medicine-j-j-innovative-medicine-puerto-rico-manufact": {
   "expected_start": "Part of J&J's Dec 2026 Puerto Rico programme (about $750M across three sites; 675+ jobs)",
   "updated_note": "On 1 Dec 2026 J&J announced about $750M for Puerto Rico over three sites: San Lorenzo (medical devices), Gurabo (prescription drugs) and Añasco (eye health). A Spanish-language report says Gurabo gets new infrastructure, equipment replacement and digital technology; the per-site split and products are not public. Irvine, California ($100M+ R&D) is not manufacturing.",
   "opportunity_status": OPEN,
   "add_sources": [S("https://www.fiercepharma.com/pharma/jj-details-55b-us-investment-plan-850m-spend-rd-and-manufacturing-upgrades", "Fierce Pharma", "2026-12-01", "Medium"),
                   S("https://www.elnuevodia.com/negocios/empresas-comercios/notas/puerto-rico-acapara-la-mayor-parte-de-la-nueva-inversion-de-johnson-johnson/", "El Nuevo Día", "2026-12", "Medium")]},
}

CN_SITES = [
 {"id": "bayer-beijing-pharmaceuticals-product-supply-center-expansion", "account": "bayer", "site_name": "Bayer Beijing Pharmaceuticals Product Supply Center expansion", "site_name_zh": None,
  "city": "Beijing (BDA)", "state": "BJ", "lat": 39.79, "lon": 116.51, "project_type": "BROWNFIELD", "modality": ["oral solid dose (cardiovascular)", "high-potency oncology"],
  "investment_usd": 550000000, "investment_display": "Up to EUR 500 million (about US$542-550M by source)", "jobs": 300, "status": "announced",
  "expected_start": "Announced 26 Nov 2026; manufacturing expected from 2032", "opportunity_status": OPEN,
  "technical_scope": "New 18,000 m2 plant at Bayer's existing Beijing site with three independently operated production modules: cardiovascular medicines first for the Chinese market, high-potency oncology later. Bayer's largest single pharma investment in China; part of about EUR 1bn across medical capabilities, digitalisation, manufacturing and supply chain through 2030.",
  "orise_fit": [F(SC, "Strong", "Three modular production lines to design and commission. " + EA), F(MES, "Strong", "New batch production and release flow. " + EA), F(DIG, "Moderate", "Bayer's China plan names digitalisation. " + EA), F(CSV, "Strong", "New GMP plant incl. high-potency containment. " + EA)],
  "incumbent_vendors": "",
  "sources": [S("https://pharmaphorum.com/news/bayer-deepens-china-commitment-eu500m-beijing-manufacturing-expansion", "pharmaphorum", "2026-11", "High"),
              S("https://chemanager-online.com/en/news/bayer-invests-up-to-500-million-in-beijing-production-site", "CHEManager", "2026-11-26", "High"),
              S("https://www.pharmamanufacturing.com/facilities/article/55422102/bayer-commits-550m-to-add-flexible-manufacturing-capacity-at-beijing-site", "Pharma Manufacturing", "2026-12", "High")],
  "notes": "USD conversions differ by outlet (US$542M, US$550M). Output is mainly for the Chinese market. Separate from Bayer's Qidong consumer health supply center."},
 {"id": "wuxi-biologics-hangzhou-xiaoshan-site-acquisition", "account": "wuxi-biologics", "site_name": "WuXi Biologics Hangzhou (Xiaoshan) site acquisition", "site_name_zh": None,
  "city": "Hangzhou (Xiaoshan)", "state": "ZJ", "lat": 30.17, "lon": 120.27, "project_type": "BROWNFIELD", "modality": ["biologics drug substance", "high-potency biologics", "sterile drug product (cartridge filling)"],
  "investment_usd": None, "investment_display": "Not disclosed (acquisition terms not published)", "jobs": None, "status": "announced",
  "expected_start": "Announced 2 Dec 2026; closing expected by end Dec 2026; first clinical DS facility and two sterile DP lines operating in 2027", "opportunity_status": OPEN,
  "technical_scope": "Integrated drug substance and drug product site of nearly 70,000 m2 in Hangzhou Biotech Valley: three DS facilities with about 90,000 L combined, about 300 clinical DS batches a year, the group's first commercial facility for high-potency biologics and its first cartridge filling line. Raises planned global DS capacity by about 20% to more than 600,000 L and DP facilities to 21.",
  "orise_fit": [F(SC, "Strong", "Bringing acquired and new lines into WuXi's standard, 2027 start-ups. " + EA), F(MES, "Strong", "CDMO batch records across DS and DP. " + EA), F(CSV, "Strong", "Site integration and new GMP lines. " + EA)],
  "incumbent_vendors": "",
  "sources": [S("https://www.biopharminternational.com/view/wuxi-biologics-to-acquire-hangzhou-site-adding-high-potency-biologics-and-cartridge-filling-capacity", "BioPharm International", "2026-12-02", "High"),
              S("https://www.fiercepharma.com/manufacturing/wuxi-biologics-add-first-commercial-high-potency-plant-hangzhou-site-buyout", "Fierce Pharma", "2026-12", "High"),
              S("https://www.pharmamanufacturing.com/sector/contract-manufacturing/article/55422426/wuxi-biologics-to-boost-drug-substance-capacity-by-20-with-china-site-acquisition", "Pharma Manufacturing", "2026-12", "High")],
  "notes": "Seller undisclosed; no closing reported yet. Existing automation and MES on site not stated."},
]

def it_fit(*a): return list(a)
IT_ACCOUNTS = [{"id": "Boehringer Ingelheim", "name": "Boehringer Ingelheim", "priority_tier": "Tier 1",
  "footprint_summary": "Bidachem API plant at Fornovo San Giovanni (Bergamo), active since 1981, one of the group's two global chemical hubs for active ingredients; 200-300 staff.",
  "investment_strategy_summary": "EUR 160M over five years presented at MIMIT on 24-25 Nov 2026: at least three new APIs and plant modernisation; about EUR 170-190M invested since 2010.",
  "priority_reason": "Dated, MIMIT-backed modernisation plus new APIs at an existing site. Digital scope not stated; sources are press reports of the presentation.",
  "incumbent_vendors_general": "", "ownership_note": "", "roles": ""}]
IT_SITES = [{"id": "boehringer-ingelheim-bidachem-fornovo-api-investment", "account": "Boehringer Ingelheim", "site_name": "Bidachem Fornovo San Giovanni API investment (3 new APIs and modernisation)",
  "city": "Fornovo San Giovanni (Bergamo)", "state": "IT-LOM", "lat": 45.50, "lon": 9.62, "project_type": "BROWNFIELD", "modality": ["small molecule API"],
  "eur": 160000000, "investment_display": "EUR 160 million over five years", "jobs": None, "status": "announced",
  "expected_start": "Plan presented at MIMIT 24-25 Nov 2026; five-year programme", "opportunity_status": OPEN, "in_window": True,
  "technical_scope": "Production of at least three new active ingredients and modernisation of the plants at Bidachem, Boehringer's chemical API site, linked in the press to resilience of Italian medicine supply chains.",
  "orise_fit": [F(SC, "Moderate", "New API lines and plant modernisation. " + EA), F(LEG, "Moderate", "Modernisation of existing plants. " + EA), F(CSV, "Moderate", "New products in a regulated API plant. " + EA)],
  "incumbent_vendors": "",
  "sources": [S("https://www.adnkronos.com/economia/boehringer-ingelheim-investe-160-milioni-in-5-anni-per-produrre-piu-principi-attivi-in-italia_6hnsnrBC0j5QPDrXqIjYMz", "Adnkronos", "2026-11-25", "Medium"),
              S("https://www.finanza.com/finanza/principi-attivi-farmaceutici-boehringer-investimento", "Finanza.com", "2026-11", "Medium"),
              S("https://en.ilsole24ore.com/art/boehringer-aims-for-160-million-active-ingredients-made-in-italy-AJFqCdRC", "Il Sole 24 Ore", "2026-11", "Medium")],
  "notes": "Prior investment is quoted as about EUR 190M over 15 years (one source) or more than EUR 170M since 2010 (another). The ministry's own announcement and the detailed timeline were not found. Boehringer also cut about EUR 900M of planned German spend for 2027-30 (June 2026), which makes this Italian plan notable.",
  "country": "Italy", "currency": "EUR"}]

DE_SITES = [
 {"account": "roche", "site_name": "Roche Basel Synthetic Molecules Facility (Building 51 new, Building 50 upgrade)", "city": "Basel", "state": "CH-BS", "lat": 47.56, "lon": 7.61,
  "project_type": "BROWNFIELD", "modality": ["small molecule / synthetic API"], "currency": "CHF", "investment": 790000000, "eur": round(790000000 * 1.07),
  "investment_display": "CHF 790 million", "jobs": 200, "status": "under construction", "expected_start": "Foundation stone Sept 2026; operational by 2030", "in_window": True,
  "opportunity_status": OPEN, "country": "Switzerland",
  "technical_scope": "New Building 51 plus modernisation of Building 50 on the Basel campus to make synthetic active ingredients (about half of Roche's pharma portfolio), replacing existing production plants; about 200 skilled staff.",
  "orise_fit": [F(SC, "Strong", "New synthetic-API plant with commissioning to 2030. " + EA), F(MES, "Strong", "New batch production replacing older plants. " + EA), F(LEG, "Moderate", "Replaces existing plants and migrates their systems. " + EA), F(CSV, "Strong", "New GMP plant. " + EA)],
  "incumbent_vendors": "",
  "sources": [S("https://www.roche.ch/en/media-switzerland/informationen/med-ch-2026-09-21", "Roche Switzerland", "2026-09", "High"),
              S("https://www.s-ge.com/invest/en/articles/news/roche-investing-790-million-swiss-francs-basel", "Switzerland Global Enterprise", "2026-09-21", "High"),
              S("https://www.bionity.com/en/news/1189958/roche-is-investing-chf-790-million-in-a-new-production-facility-for-synthetic-active-ingredients.html", "Bionity", "2026-09", "Medium")],
  "notes": "Sources give slightly different dates for the foundation-stone ceremony (21 or 30 Sept 2026). Up from CHF 570M quoted in Nov 2023 for Buildings 50 and 51. Roche is also spending about CHF 1.4B on other Basel/Kaiseraugst construction."},
 {"account": "lonza", "site_name": "Lonza Visp large-scale small-molecule expansion (extra cGMP line and drying and dispensing centre)", "city": "Visp", "state": "CH-VS", "lat": 46.29, "lon": 7.88,
  "project_type": "BROWNFIELD", "modality": ["small molecule API (large scale)"], "currency": "CHF", "investment": None, "eur": None,
  "investment_display": "Not disclosed", "jobs": None, "status": "announced", "expected_start": "Announced mid-Dec 2026; both operational by mid-2028", "in_window": True,
  "opportunity_status": OPEN, "country": "Switzerland",
  "technical_scope": "Additional cGMP production line for new product introductions, late-stage development, launch and commercial manufacturing, plus a centralised drying and dispensing centre serving several lines with updated drying technology and material handling.",
  "orise_fit": [F(SC, "Strong", "New line and shared drying centre to integrate by 2028. " + EA), F(MES, "Moderate", "Material handling and batch flow across lines. " + EA), F(CSV, "Strong", "New GMP line. " + EA)],
  "incumbent_vendors": "",
  "sources": [S("https://www.pharmamanufacturing.com/industry-news/news/55424661/lonza-adds-large-scale-small-molecule-manufacturing-capacity-at-swiss-site", "Pharma Manufacturing", "2026-12", "High"),
              S("https://drug-dev.com/lonza-to-expand-small-molecule-manufacturing-capacity-at-swiss-site/", "Drug Development & Delivery", "2026-12", "Medium")],
  "notes": "No investment amount in the coverage seen. Separate from the 2021 CHF 200M small-molecule complex at Visp."},
]
DE_PATCH = {"sanofi-sanofi-frankfurt-hoechst-insulin-plant": {
   "eur": 2000000000, "investment": 2000000000, "investment_display": "Just under EUR 2 billion (Sanofi, Oct 2026); EUR 400M of public aid (federal, Hesse, Frankfurt), EU approval Sept 2026",
   "expected_start": "Groundbreaking 19 Oct 2026; one report says the plant must be finished by end-2032 (earlier plan 2029)",
   "updated_note": "Groundbreaking (Spatenstich) at the Sanofi BioCampus on 19 Oct 2026. Company figure is just under EUR 2B in total, up from the EUR ~1.3B used before. One report gives completion by end-2032 instead of the earlier 2029.",
   "add_sources": [S("https://www.sanofi.de/de/media-center/pressemitteilungen/2026/2026-10-19-spatenstich-fuer-hochmoderne-insulinproduktionsanlage-am-sanofi-biocampus-frankfurt", "Sanofi Deutschland", "2026-10-19", "High"),
                   S("https://hessen.de/presse/sanofi-baut-insulinfabrik-in-frankfurt-hoechst", "Hessen.de", "2026-10", "Medium")]}}

BX_PATCH = {"gsk-belgium-restructuring-watch-not-a-capex-project": {
   "updated_note": "Detail from VRT (14 Oct 2026): 482 office and 735 managerial posts, all permanent, over two years; manual workers spared; part of GSK's three-year plan to save GBP 1.9bn; consultation only beginning and a strike notice filed. No news on NewLyo or any December outcome was found.",
   "add_sources": [S("https://www.vrt.be/vrtnws/en/2026/10/14/over-1-200-jobs-at-risk-at-vaccine-manufacturer-gsk/", "VRT NWS", "2026-10-14", "Medium")]}}

UPDATE = {
 "date": DATE, "label": "December 2026 update", "searched": "17 December 2026",
 "no_change": {"IE": "No new Irish projects dated November-December 2026 found (latest remains Astellas Tralee, 14 Sept 2026).",
               "BX": "No new Belgian or Dutch project announcements found for Q4 2026; GSK Belgium restructuring detail added."},
 "markets": {
  "US": {"accounts": US_ACCOUNTS, "sites": US_SITES, "patch": US_PATCH, "as_of": "December 17, 2026"},
  "CN": {"accounts": [], "sites": CN_SITES, "patch": {}, "as_of": "December 17, 2026"},
  "IT": {"accounts": IT_ACCOUNTS, "sites": IT_SITES, "patch": {}, "as_of": "December 17, 2026"},
  "DACH": {"accounts": [], "sites": DE_SITES, "patch": DE_PATCH, "as_of": "December 17, 2026"},
  "BX": {"accounts": [], "sites": [], "patch": BX_PATCH, "as_of": "December 17, 2026"},
 }}
(ROOT / "data" / "updates" / f"{DATE}.json").write_text(json.dumps(UPDATE, ensure_ascii=False, indent=0))
print("ok", {k: (len(v["sites"]), len(v["patch"])) for k, v in UPDATE["markets"].items()})
