"""Mô tả dữ liệu, CHỈ trên tập train."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

def main():
    df = pd.read_csv(ROOT / "data" / "train.csv")
    fig_dir = ROOT / "reports" / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    target = df.y.eq("yes")
    out = [f"# EDA trên train ({len(df)} dòng)", f"Tỷ lệ đăng ký: {target.mean():.2%}",
           "## Biến số", "```", df.drop(columns="row_id").describe().T.round(2).to_string(), "```",
           "## Giá trị unknown (%)", "```"]
    unknown = df.eq("unknown").mean().mul(100)
    out += [unknown[unknown > 0].round(2).to_string(), "```"]
    for col in ("job", "month", "contact", "poutcome"):
        t = target.groupby(df[col]).agg(["size", "mean"]).sort_values("mean")
        out += [f"## Tỷ lệ đăng ký theo {col}", "```", t.round(3).to_string(), "```"]
        ax = t["mean"].plot.barh(title=f"Tỷ lệ đăng ký theo {col} (train)")
        ax.set_xlabel("Tỷ lệ đăng ký")
        plt.tight_layout()
        plt.savefig(fig_dir / f"rate_by_{col}.png", dpi=150)
        plt.close()
    (ROOT / "reports" / "eda_train.md").write_text("\n\n".join(out), encoding="utf-8")
    print("Đã ghi reports/eda_train.md và reports/figures/")

if __name__ == "__main__":
    main()
