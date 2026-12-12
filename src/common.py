import sys
from pathlib import Path


def csv_path():
    """Tələbə ID-si komanda sətrindən götürülür: python src/x.py <ID>"""
    if len(sys.argv) < 2:
        sys.exit("İstifadə: python src/<skript>.py <ID>")
    return Path(f"sales_{int(sys.argv[1])}.csv")


def to_cents(text):
    """'12,5' və '12.5' -> 1250. Tam ədəd (qəpik) float xətasının qarşısını alır."""
    return round(float(text.replace(",", ".")) * 100)


def peak_mb():
    """Prosesin maksimum RAM istifadəsi (C/C++ yaddaşı da daxil)."""
    if sys.platform == "win32":
        import psutil
        return psutil.Process().memory_info().peak_wset / 1024**2
    import resource
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return peak / (1024**2 if sys.platform == "darwin" else 1024)
