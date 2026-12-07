# P3b: yeni nesil 27B (Qwen3.6, Qwen3.8; bilgi satırları)

Komutla üretilir: `python tools/agent_report.py --report p3b` (kaynak `eval_responses/`'teki P3b koşuları ve P3'ün 3.5-27B, Kaggle 4B, daraltma referansı koşuları; test + p2e ana blok, 48 vaka; HANDOFF 2026-12-06 P3b kartı, DECISIONS 2026-12-06). Satırlar P3'ten sonra, yalnız bilgi için eklendi; P3'ün tasarımı ve sonucu (`results/p3.md`) değişmez. Hat P3 ile birebir; değişen yalnız model dosyası. Okumalar koşudan önce yazıldı ve rapor kodu koşulardan önce dondu. Yalnız toplamlar: vaka başına sonuç yok.

## Okumalar (top-1; eşli kesin iki yönlü test; bilgi, karar vermez, çoklu karşılaştırma iddiası yok)

- **3.6-27B ↔ 3.5-27B:** 3.6-27B 37 / 48, 3.5-27B 39 / 48; yalnız 3.6-27B 1, yalnız 3.5-27B 3; p = 0.625 → **ayırt edilemedi**.
- **3.8-27B ↔ 3.5-27B:** 3.8-27B 38 / 48, 3.5-27B 39 / 48; yalnız 3.8-27B 3, yalnız 3.5-27B 4; p = 1.0 → **ayırt edilemedi**.
- **3.6-27B ↔ daraltma referansı:** 3.6-27B 37 / 48, daraltma referansı 31 / 48; yalnız 3.6-27B 9, yalnız daraltma referansı 3; p = 0.146 → **ayırt edilemedi**.
- **3.8-27B ↔ daraltma referansı:** 3.8-27B 38 / 48, daraltma referansı 31 / 48; yalnız 3.8-27B 8, yalnız daraltma referansı 1; p = 0.0391 → **fark: 3.8-27B lehine**.

Tavan (önceden yazılı): 3.5-27B 48 vakanın 9 tanesinde kök nedeni ilk sırada bulamadı. Yeni bir modelin ayırt edilebilir biçimde iyi çıkması için en az 6–0 ya da 8–1 gerekir. "Ayırt edilemedi" "aynı" demek değildir.

## Sınırlamalar (önceden yazılı)

- 3.8 dosyası UD-Q4_K_M; nicemleme tarifi 3.5 / 3.6'dan farklı.
- Aynı 48 vaka yeniden kullanılıyor (P3'te de okundu).
- Her model tek koşu.
- P3'ten farklı günde koşuldu; Kaggle ortamı her koşunun `server.json`'unda kayıtlı.

## Teknik

- **Teknik kesinti:** 0.
- **Kod:** qwen3.6-27b, Kaggle T4 × 2 (bilgi) `804e254`; qwen3.8-27b (UD-Q4_K_M), Kaggle T4 × 2 (bilgi) `804e254`; qwen3.5-27b, Kaggle T4 × 2 `d501eb0`; qwen3.5-4b, Kaggle T4 × 2 `d501eb0`; Daraltma referansı (modelsiz) `d501eb0`; istem `6d05378e`.
- **Kesilen (`length`):** çıktı sınırında (800 token) kesilen cevap; biçim etkisini isabetten ayırmak için (bilgi).

## Sonuç tablosu

| Satır | Koşu | Donanım | top-1 | top-3 | Şema dışı | Cevapsız | Kesilen (`length`) | Bütçe aşımı | Boş girdi | sn / vaka (ortanca / ortalama) | Süre toplam (sn) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-27b, Kaggle T4 × 2 (bilgi) | `20261207T085827Z-llm` | Tesla T4 | 37 / 48 | 42 / 48 | 0 | 0 | 0 | 0 | 0 | 26.8 / 26.8 | 1284.076 |
| qwen3.8-27b (UD-Q4_K_M), Kaggle T4 × 2 (bilgi) | `20261207T110712Z-llm` | Tesla T4 | 38 / 48 | 43 / 48 | 0 | 0 | 0 | 0 | 0 | 30.4 / 30.2 | 1450.383 |
| qwen3.5-27b, Kaggle T4 × 2 | `20261202T124203Z-llm` | Tesla T4 | 39 / 48 | 41 / 48 | 1 | 0 | 0 | 0 | 0 | 29.5 / 29.1 | 1399.101 |
| qwen3.5-4b, Kaggle T4 × 2 | `20261204T222501Z-llm` | Tesla T4 | 24 / 48 | 38 / 48 | 2 | 0 | 0 | 0 | 0 | 5.0 / 5.1 | 243.093 |
| Daraltma referansı (modelsiz) | `20261202T121156Z-narrowing` | — | 31 / 48 | 39 / 48 | 0 | 0 | — | 0 | 0 | 2.7 / 2.6 | 126.03 |
