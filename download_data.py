"""Download the public factor data for Case Study 2 into data/.

Usage (from the repository root):
    python download_data.py            # all sources
    python download_data.py fred       # FRED only        -> data/fred_monthly.csv, data/fred_daily.csv
    python download_data.py french     # Ken French only  -> data/ff_factors.csv
    python download_data.py boc        # Bank of Canada   -> data/boc_bcpi.csv

The exchange rates (data/fx_daily.csv) come from WRDS and are downloaded manually (see README).
The files are saved raw (as published). Every transformation is done in case_study_2.ipynb,
so the notebook runs without network access.
"""
import io
import sys
import zipfile
import urllib.request
from pathlib import Path
import pandas as pd

DATA_DIR = Path("data")
START = "1997-12-01"          # > 12 months before the sample (Feb 1999), so 12-month changes (inflation) start on time

# ----------------------------------------------------------------------------------------------
# FRED (public, no API key): https://fred.stlouisfed.org
# ----------------------------------------------------------------------------------------------
FRED_MONTHLY = {
    # Overnight (call money / interbank) rates, % per year (OECD MEI): complete for all 6 from 1999
    "IRSTCI01CAM156N": "rate_on_CA",
    "IRSTCI01USM156N": "rate_on_US",
    "IRSTCI01EZM156N": "rate_on_EZ",
    "IRSTCI01JPM156N": "rate_on_JP",
    "IRSTCI01GBM156N": "rate_on_GB",
    "IRSTCI01CHM156N": "rate_on_CH",
    # 3-month interbank rates, % per year (OECD MEI): JP starts 2002-04, CH 1999-07
    "IR3TIB01CAM156N": "rate3m_CA",
    "IR3TIB01USM156N": "rate3m_US",
    "IR3TIB01EZM156N": "rate3m_EZ",
    "IR3TIB01JPM156N": "rate3m_JP",
    "IR3TIB01GBM156N": "rate3m_GB",
    "IR3TIB01CHM156N": "rate3m_CH",
    # Consumer price indices, all items, not seasonally adjusted
    "CANCPIALLMINMEI": "cpi_CA",      # OECD MEI
    "CPIAUCNS": "cpi_US",             # BLS CPI-U
    "CP0000EZ19M086NEST": "cpi_EZ",   # Eurostat HICP
    "JPNCPIALLMINMEI": "cpi_JP",      # OECD MEI (ends 2021-06)
    "GBRCPIALLMINMEI": "cpi_GB",      # OECD MEI
    "CHECPIALLMINMEI": "cpi_CH",      # OECD MEI
}
FRED_DAILY = {
    "DCOILWTICO": "oil_wti",          # WTI crude oil, USD per barrel
    "VIXCLS": "vix",                  # CBOE VIX, index level
}


def fetch_fred(series_id):
    url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series_id}&cosd={START}"
    df = pd.read_csv(url, na_values=".")
    df.columns = ["date", series_id]
    df["date"] = pd.to_datetime(df["date"])
    return df.set_index("date")[series_id]


def download_fred(series_map, file_name):
    series = {}
    for sid, name in series_map.items():
        try:
            series[name] = fetch_fred(sid)
        except Exception as exc:                       # keep going: the coverage report shows what failed
            print(f"  FRED {sid} ({name}) failed: {exc}")
    out = pd.concat(series, axis=1, sort=True)
    out.index.name = "date"
    out.to_csv(DATA_DIR / file_name)
    print(f"Saved data/{file_name}  {out.shape}")
    return out


# ----------------------------------------------------------------------------------------------
# Ken French Data Library (public): Fama/French 3 factors, monthly, % per month
# ----------------------------------------------------------------------------------------------
FRENCH_URL = ("https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/"
              "F-F_Research_Data_Factors_CSV.zip")


def download_french():
    req = urllib.request.Request(FRENCH_URL, headers={"User-Agent": "python-urllib"})
    raw = urllib.request.urlopen(req, timeout=60).read()
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        text = z.read(z.namelist()[0]).decode("latin-1")
    lines = text.splitlines()
    # The monthly table starts at the first header line and ends at the first blank line after it
    start = next(i for i, l in enumerate(lines) if l.strip().startswith(",Mkt-RF"))
    end = next(i for i in range(start + 1, len(lines)) if not lines[i].strip())
    df = pd.read_csv(io.StringIO("\n".join(lines[start:end])))
    df = df.rename(columns={df.columns[0]: "month"})
    df["month"] = pd.to_datetime(df["month"].astype(str).str.strip(), format="%Y%m").dt.to_period("M")
    df = df[df["month"] >= pd.Period(START[:7], "M")].set_index("month")
    df.to_csv(DATA_DIR / "ff_factors.csv")
    print(f"Saved data/ff_factors.csv  {df.shape}")
    return df


# ----------------------------------------------------------------------------------------------
# Bank of Canada Valet API (public, no key): BCPI, monthly averages of daily prices, in USD
# https://www.bankofcanada.ca/rates/price-indexes/bcpi/
# ----------------------------------------------------------------------------------------------
BOC_SERIES = {
    "M.BCPI": "bcpi_total",          # all 26 commodities
    "M.BCNE": "bcpi_ex_energy",      # excluding energy (metals, agriculture, forestry, fish)
    "M.ENER": "bcpi_energy",         # energy only
}
VALET_URL = "https://www.bankofcanada.ca/valet/observations/{series}/csv?start_date={start}"


def download_boc():
    url = VALET_URL.format(series=",".join(BOC_SERIES), start=START)
    req = urllib.request.Request(url, headers={"User-Agent": "python-urllib"})
    text = urllib.request.urlopen(req, timeout=60).read().decode("utf-8-sig")
    # The CSV starts with terms of use and series metadata; the data follow the "OBSERVATIONS" line
    data = text.split('"OBSERVATIONS"', 1)[1].strip()
    df = pd.read_csv(io.StringIO(data), parse_dates=["date"], index_col="date").rename(columns=BOC_SERIES)
    df = df[list(BOC_SERIES.values())]
    df.to_csv(DATA_DIR / "boc_bcpi.csv")
    print(f"Saved data/boc_bcpi.csv  {df.shape}")
    return df


# ----------------------------------------------------------------------------------------------
def coverage(df, title):
    """First / last date with data and number of missing values in that range, per column."""
    rows = {}
    for c in df.columns:
        s = df[c].dropna()
        if s.empty:
            rows[c] = {"first": None, "last": None, "n": 0, "missing inside": None}
            continue
        inside = df.loc[s.index.min():s.index.max(), c]
        rows[c] = {"first": s.index.min(), "last": s.index.max(), "n": len(s),
                   "missing inside": int(inside.isna().sum())}
    print(f"\n{title}\n{pd.DataFrame(rows).T.to_string()}\n")


if __name__ == "__main__":
    DATA_DIR.mkdir(exist_ok=True)
    targets = sys.argv[1:] or ["fred", "french", "boc"]
    if "fred" in targets:
        coverage(download_fred(FRED_MONTHLY, "fred_monthly.csv"), "FRED monthly coverage")
        coverage(download_fred(FRED_DAILY, "fred_daily.csv"), "FRED daily coverage (missing = market holidays)")
    if "french" in targets:
        coverage(download_french(), "Ken French coverage")
    if "boc" in targets:
        coverage(download_boc(), "Bank of Canada BCPI coverage")
