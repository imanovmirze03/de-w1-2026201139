import json
import subprocess
import sys
from collections import defaultdict
from statistics import mean
from time import perf_counter

from common import csv_path, peak_mb


def by_generator(path):
    from task3_generator import aggregate
    return dict(aggregate(path)[0])


def by_pandas(path):
    import pandas as pd
    totals = defaultdict(int)
    for chunk in pd.read_csv(path, chunksize=100_000, dtype={"amount": str}):
        amount = chunk["amount"].str.replace(",", ".", regex=False).astype(float)
        chunk["cents"] = (amount * 100).round().astype("int64")
        for key, cents in chunk.groupby(["category", "store"])["cents"].sum().items():
            totals[key] += int(cents)
    return dict(totals)


def by_duckdb(path):
    import duckdb
    query = f"""
        SELECT category, store,
               CAST(SUM(CAST(REPLACE(amount, ',', '.') AS DECIMAL(18,2))) * 100 AS BIGINT)
        FROM read_csv('{path}', header=true, types={{'amount': 'VARCHAR'}})
        GROUP BY category, store
    """
    return {(c, s): v for c, s, v in duckdb.sql(query).fetchall()}


METHODS = {"generator": by_generator, "pandas": by_pandas, "duckdb": by_duckdb}

if __name__ == "__main__":
    path = csv_path()
    if len(sys.argv) == 3:  # alt proses: bir üsulu ölçür
        start = perf_counter()
        result = METHODS[sys.argv[2]](path)
        seconds = perf_counter() - start
        rows = sorted([c, s, v] for (c, s), v in result.items())
        print(json.dumps({"sec": seconds, "mb": peak_mb(), "rows": rows}))
        sys.exit()

    results = {}
    print("| Üsul | Müddət (s) | Pik RAM (MB) |\n|---|---|---|")
    for name in METHODS:
        runs = []
        for _ in range(3):  # hər ölçmə ayrı prosesdə: yaddaş qarışmır
            out = subprocess.run(
                [sys.executable, __file__, sys.argv[1], name],
                capture_output=True, text=True, check=True).stdout
            runs.append(json.loads(out))
        results[name] = runs[0]["rows"]
        print(f"| {name} | {mean(r['sec'] for r in runs):.3f} "
              f"| {mean(r['mb'] for r in runs):.1f} |")

    same = results["generator"] == results["pandas"] == results["duckdb"]
    print("\nÜç nəticə eynidir" if same else "\nDİQQƏT: nəticələr fərqlidir")
