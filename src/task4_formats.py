from pathlib import Path
from statistics import mean
from time import perf_counter

import pandas as pd

from common import csv_path


def timed(func, repeat=3):
    times = []
    for _ in range(repeat):
        start = perf_counter()
        func()
        times.append(perf_counter() - start)
    return mean(times)


src = csv_path()
df = pd.read_csv(src, dtype={"amount": str})
df["amount"] = df["amount"].str.replace(",", ".", regex=False).astype("float64")

out = Path("data")
out.mkdir(exist_ok=True)
jsonl = out / "sales.jsonl"
snappy = out / "sales_snappy.parquet"
zstd = out / "sales_zstd.parquet"

# ad: (fayl, yazma, tam oxuma, yalnız amount)
formats = {
    "CSV (müqayisə üçün)": (
        src,
        lambda: df.to_csv(out / "copy.csv", index=False),
        lambda: pd.read_csv(src, dtype={"amount": str}),
        lambda: pd.read_csv(src, usecols=["amount"], dtype=str),
    ),
    "JSON Lines": (
        jsonl,
        lambda: df.to_json(jsonl, orient="records", lines=True, force_ascii=False),
        lambda: pd.read_json(jsonl, lines=True),
        # JSONL sütun seçməyi dəstəkləmir: hamısı oxunur, sonra seçilir
        lambda: pd.read_json(jsonl, lines=True)["amount"],
    ),
    "Parquet snappy": (
        snappy,
        lambda: df.to_parquet(snappy, compression="snappy", index=False),
        lambda: pd.read_parquet(snappy),
        lambda: pd.read_parquet(snappy, columns=["amount"]),
    ),
    "Parquet zstd": (
        zstd,
        lambda: df.to_parquet(zstd, compression="zstd", index=False),
        lambda: pd.read_parquet(zstd),
        lambda: pd.read_parquet(zstd, columns=["amount"]),
    ),
}

print("| Format | Ölçü (MB) | Yazma (s) | Tam oxuma (s) | amount (s) |")
print("|---|---|---|---|---|")
for name, (path, write, read, column) in formats.items():
    w, r, c = timed(write), timed(read), timed(column)
    print(f"| {name} | {path.stat().st_size / 1024**2:.2f} | {w:.3f} | {r:.3f} | {c:.3f} |")
