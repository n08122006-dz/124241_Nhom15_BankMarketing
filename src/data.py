"""Tải bank-full.csv từ UCI, kiểm tra schema và ghi báo cáo chất lượng."""
import datetime, hashlib, io, json, urllib.request, zipfile
from pathlib import Path
import pandas as pd

URL = "https://archive.ics.uci.edu/static/public/222/bank+marketing.zip"
DATA = Path(__file__).resolve().parents[1] / "data"
CSV = DATA / "bank-full.csv"
COLUMNS = ("age job marital education default balance housing loan contact day month "
           "duration campaign pdays previous poutcome y").split()
ROWS = 45211

def download():
    with urllib.request.urlopen(URL, timeout=60) as r:
        outer = zipfile.ZipFile(io.BytesIO(r.read()))
    inner = zipfile.ZipFile(io.BytesIO(outer.read("bank.zip")))
    CSV.write_bytes(inner.read("bank-full.csv"))

def report(df):
    return {
        "rows": len(df),
        "columns": list(df.columns),
        "nulls": int(df.isna().sum().sum()),
        "unknown": {c: int((df[c] == "unknown").sum())
                    for c in df.columns if (df[c] == "unknown").any()},
        "duplicates": int(df.duplicated().sum()),
        "target": {k: int(v) for k, v in df["y"].value_counts().items()},
    }

def main():
    if not CSV.exists():
        download()
    df = pd.read_csv(CSV, sep=";")
    if list(df.columns) != COLUMNS or len(df) != ROWS:
        raise SystemExit(f"Sai schema hoặc số dòng: {df.shape}")
    info = report(df)
    info["sha256"] = hashlib.sha256(CSV.read_bytes()).hexdigest()
    info["downloaded"] = datetime.date.fromtimestamp(CSV.stat().st_mtime).isoformat()
    info["source"] = URL
    out = json.dumps(info, ensure_ascii=False, indent=2)
    (DATA / "quality_report.json").write_text(out, encoding="utf-8")
    print(out)

if __name__ == "__main__":
    main()
