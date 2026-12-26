"""Chia dữ liệu theo thứ tự thời gian 60/20/20. Loại duration trước khi lưu."""
from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data"

def split(df):
    df = df.drop(columns="duration")
    df.insert(0, "row_id", range(len(df)))  # chỉ để truy vết, KHÔNG dùng làm feature
    a, b = int(len(df) * 0.6), int(len(df) * 0.8)
    return df.iloc[:a], df.iloc[a:b], df.iloc[b:]

def check(train, val, test, n):
    assert len(train) + len(val) + len(test) == n, "Thiếu hoặc thừa dòng"
    assert train.row_id.max() < val.row_id.min() and val.row_id.max() < test.row_id.min(), "Sai thứ tự"
    assert all("duration" not in d for d in (train, val, test)), "Còn cột duration"

def main():
    df = pd.read_csv(DATA / "bank-full.csv", sep=";")
    parts = split(df)
    check(*parts, len(df))
    for name, part in zip(("train", "val", "test"), parts):
        part.to_csv(DATA / f"{name}.csv", index=False)
        print(name, len(part), "dòng")

if __name__ == "__main__":
    main()
