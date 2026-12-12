# Həftə 1 hesabatı — ID: 2026201139

## Data
819741 sətir, 34.26 MB. Ümumi məbləğ: 27,189,928.10. tracemalloc pik: 0.08 MB.

## Formatlar
| Format | Ölçü (MB) | Yazma (s) | Tam oxuma (s) | amount (s) |
|---|---|---|---|---|
| CSV | 34.26 | 0.935 | 0.321 | 0.210 |
| JSON Lines | 72.96 | 0.872 | 2.009 | 1.906 |
| Parquet snappy | 6.36 | 0.421 | 0.497 | 0.005 |
| Parquet zstd | 3.93 | 0.150 | 0.051 | 0.006 |

## Üç üsul
| Üsul | Müddət (s) | Pik RAM (MB) |
|---|---|---|
| generator | 1.579 | 12.7 |
| pandas | 0.821 | 166.1 |
| duckdb | 0.305 | 81.0 |
Nəticələr eynidir. Pik RAM bütün prosesin yaddaşıdır, tracemalloc yalnız Python obyektlərini ölçür.

## (a) Ən səmərəli format
Parquet zstd: CSV-dən 8.7 dəfə kiçik, amount oxunması 35 dəfə sürətlidir.
Snappy-nin yazma və tam oxuma müddəti gözləniləndən yüksək çıxdı, ehtimal ki, ilk işə salınma xərci ortalamaya təsir edib.

## (b) Vergüllü store
"Bakı, Nərimanov" CSV-də dırnaq içində saxlanılıb, ona görə vergül sütun ayırıcısı sayılmır.

## (c) Çevrilməyən sətirlər
2499 sətirdə (0.305%) onluq ayırıcı vergüldür. Nöqtə ilə əvəz edildi.
Bu sətirlərin cəmi 79,283.23-dür (0.292%). Atılsaydı, nəticə bu qədər az çıxardı.

## Sınadığım alətlər
wc -l faylı açmadan sətir sayını göstərdi (başlıqla birlikdə).
head -5 vergüllü store dəyərinin dırnaqda olduğunu göstərdi.
