import csv
import tracemalloc
from collections import defaultdict

from common import csv_path, to_cents


def read_rows(path):
    """Generator: yaddaşda eyni anda yalnız bir sətir saxlanılır."""
    with open(path, encoding="utf-8", newline="") as f:
        yield from csv.DictReader(f)


def aggregate(path):
    totals = defaultdict(int)          # (kateqoriya, mağaza) -> qəpik
    rows = bad = bad_cents = 0
    for row in read_rows(path):
        rows += 1
        try:
            cents = round(float(row["amount"]) * 100)
        except ValueError:             # onluq ayırıcı vergüldür: "12,5"
            cents = to_cents(row["amount"])
            bad += 1
            bad_cents += cents
        totals[row["category"], row["store"]] += cents
    return totals, rows, bad, bad_cents


if __name__ == "__main__":
    path = csv_path()
    tracemalloc.start()
    totals, rows, bad, bad_cents = aggregate(path)
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()

    total = sum(totals.values())
    for (cat, store), cents in sorted(totals.items()):
        print(f"{cat:12} | {store:16} | {cents / 100:>14,.2f}")
    print(f"\nSətir sayı: {rows}")
    print(f"Fayl ölçüsü: {path.stat().st_size / 1024**2:.2f} MB")
    print(f"Ədədə çevrilməyən sətir: {bad} ({bad / rows:.3%})")
    print(f"Ümumi məbləğ: {total / 100:,.2f}")
    print(f"Həmin sətirlərin məbləği: {bad_cents / 100:,.2f} ({bad_cents / total:.3%})")
    print(f"tracemalloc pik yaddaş: {peak / 1024**2:.2f} MB")
