"""Chạy toàn bộ tuần 1 và 2: python run.py"""
import subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for name in ("data", "split", "eda", "baseline"):
    print(f"\n=== {name}.py ===", flush=True)
    subprocess.run([sys.executable, str(ROOT / "src" / f"{name}.py")], check=True)
print("\nXONG. Xem kết quả trong data/quality_report.json và reports/")
