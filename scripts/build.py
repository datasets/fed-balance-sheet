"""Build the Federal Reserve's weekly balance sheet from its H.4.1 release ("Factors Affecting Reserve Balances").

Source: the Federal Reserve Board's Data Download Program, the full H.4.1 package as SDMX XML in a zip:
https://www.federalreserve.gov/datadownload/Output.aspx?rel=H41&filetype=zip
The XML (about 130 MB) is parsed as a stream straight from the zip, keeping eleven headline series, each a
Wednesday level in millions of US dollars.

Writes data/balance-sheet.csv. Standard library only. Run: python3 scripts/build.py
"""
import csv
import io
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL = "https://www.federalreserve.gov/datadownload/Output.aspx?rel=H41&filetype=zip"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
SERIES = {  # column: (H.4.1 series, description as published)
    "total_assets": ("RESPPMA_N.WW", "Total assets (Less eliminations from consolidation)"),
    "securities_held_outright": ("RESPPALG_N.WW", "Securities held outright"),
    "treasury_securities": ("RESPPALGUO_N.WW", "U.S. Treasury securities"),
    "mortgage_backed_securities": ("RESPPALGASMO_N.WW", "Mortgage-backed securities"),
    "agency_debt": ("RESPPALGAO_N.WW", "Federal agency debt securities"),
    "repurchase_agreements": ("RESPPALGTR_N.WW", "Repurchase agreements"),
    "loans": ("RESPPALD_N.WW", "Loans"),
    "federal_reserve_notes": ("RESPPLLN_N.WW", "Federal Reserve notes, net of F.R. Bank holdings"),
    "reserve_balances": ("RESH4R_N.WW", "Reserve balances with Federal Reserve Banks"),
    "reverse_repurchase_agreements": ("RESPPLLR_N.WW", "Reverse repurchase agreements"),
    "treasury_general_account": ("RESPPLLDT_N.WW", "U.S. Treasury, General Account"),
}


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": UA})
    raw = urllib.request.urlopen(req, timeout=300).read()
    by_id = {sid: col for col, (sid, _) in SERIES.items()}
    values, cur = {}, None
    with zipfile.ZipFile(io.BytesIO(raw)) as z, z.open("H41_data.xml") as f:
        for ev, el in ET.iterparse(f, events=("start", "end")):
            tag = el.tag.rsplit("}", 1)[-1]
            if ev == "start" and tag == "Series":
                cur = by_id.get(el.attrib.get("SERIES_NAME"))
                if cur:
                    a = el.attrib
                    assert (a.get("UNIT_MULT"), a.get("CURRENCY")) == ("1000000", "USD"), (cur, a)
            elif ev == "end" and tag == "Obs" and cur:
                v = el.attrib.get("OBS_VALUE")
                values.setdefault(el.attrib["TIME_PERIOD"], {})[cur] = "" if v in (None, "ND") else str(int(float(v)))
            elif ev == "end" and tag == "Series":
                cur = None
                el.clear()
    missing = [c for c in SERIES if not any(c in v for v in values.values())]
    assert not missing, f"series not found: {missing}"
    dates = sorted(values)
    assert dates[0] == "2002-12-18" and len(dates) > 1200, (dates[0], len(dates))
    with open(ROOT / "data" / "balance-sheet.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["date", *SERIES])
        for d in dates:
            w.writerow([d, *(values[d].get(c, "") for c in SERIES)])
    print(f"{len(dates)} weeks, {dates[0]} to {dates[-1]}")


if __name__ == "__main__":
    main()
