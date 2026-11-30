# P2e: ajan daraltma tablosuyla başlar (yeni vakalar)

Komutla üretilir: `python tools/agent_report.py --report p2e` (kaynak `eval_responses/`'teki P2e koşuları; set `p2e`, ana blok 30 vaka, HANDOFF 2026-11-28 P2e kartı). Ölçüt koşudan önce yazıldı ve puanlama kodu koşulardan önce dondu. Tek değişiklik: B kolunda ajanın ilk mesajı P1 daraltmasının tam girdisini taşır. Aday testteki sonuçtan türedi; sonuç "testteki farkın yeni vakalarda tekrarı" olarak okunur. Yalnız toplamlar: vaka başına sonuç yok. P2d sonucu değişmez.

## Birincil ölçüt (Gemini, top-1, B ↔ A; eşli kesin iki yönlü test, p < 0,05 ve B lehine)

- B 20 / 30, A 17 / 30; yalnız B 8, yalnız A 5; p = 0.5811 → **ayırt edilemedi**.
- **Sonuç: geçmedi.** Donmuş P2 ajanı tek ajan satırı kalır; "geçmedi" etkisiz demek değildir.

## İkincil satırlar (önceden yazılı; karar vermez, çoklu karşılaştırma iddiası yok)

- **Gemini, top-3:** B 28 / 30, A 24 / 30; yalnız B 5, yalnız A 1; p = 0.2188 → **ayırt edilemedi**.
- **qwen3.5-4b, top-1:** B 17 / 30, A 10 / 30; yalnız B 10, yalnız A 3; p = 0.0923 → **ayırt edilemedi**.
- **qwen3.5-4b, top-3:** B 24 / 30, A 14 / 30; yalnız B 13, yalnız A 3; p = 0.0213 → **fark: B lehine**.

## Bilgi satırları (ölçüt değil)

- **Gürültü tabanı (Gemini A ↔ A 2. koşu):** sonucu ayrışan vaka top-1 8 / 30, top-3 7 / 30.
- **B ↔ P1 daraltma (Gemini, top-1):** B 20 / 30, P1 daraltma 25 / 30; yalnız B 0, yalnız P1 daraltma 5; p = 0.0625 → **ayırt edilemedi**.

## Teknik

- **Teknik kesinti:** 1 (puanlanmadı; koşu baştan koşuldu): `20261129T210117Z-agent`, 11 vaka, Gemini B: günlük kota doldu (HTTP 429), 10 cevapsız; durduruldu, ertesi gün baştan koşuldu (`llm_cache/`'te kalır).
- **Bütçe bitişi:** Gemini, A (donmuş P2 ajanı) 0/30; Gemini, A, 2. koşu (gürültü tabanı) 0/30; Gemini, B (daraltma tablosuyla başlar) 0/30; qwen3.5-4b, A (donmuş P2 ajanı) 0/30; qwen3.5-4b, B (daraltma tablosuyla başlar) 0/30.
- **Kod:** Gemini, A (donmuş P2 ajanı) `7241524`; Gemini, A, 2. koşu (gürültü tabanı) `7241524`; Gemini, B (daraltma tablosuyla başlar) `cb4c3e0`; qwen3.5-4b, A (donmuş P2 ajanı) `7241524`; qwen3.5-4b, B (daraltma tablosuyla başlar) `7241524`; istem `5e259201`, `d237c17e`.

## Ajan koşuları

| Koşu | Klasör | Bitişler | Geçerli son cevap | Araç sayısı (vaka) | İstek | Token giriş / çıkış | Süre ort / en çok (sn) | En uzun mesaj | Kırpmalı vaka | Bütçe bitişi | Tekrar | Araç hatası | Kesilen sonuç | HTTP | top-1 (p2e) | top-3 (p2e) | Yeniden deneme (istek / bekleme sn) | Taşıma hatasıyla cevapsız |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gemini, A (donmuş P2 ajanı) | `20261129T200952Z-agent` | answer 19, step_limit 11 | 30/30 | 4: 2, 5: 3, 6: 3, 7: 11, 8: 11 | 255 | 764362 / 38077 | 15.8 / 46.4 | 5903 | 0 | 0 | 2 | 0 | 60 | 200: 255, 503: 1 | 17/30 | 24/30 | 1 / 30 | 0 |
| Gemini, A, 2. koşu (gürültü tabanı) | `20261129T203314Z-agent` | answer 19, no_answer 1, step_limit 10 | 29/30 | 4: 5, 5: 3, 6: 3, 7: 9, 8: 10 | 245 | 744498 / 36087 | 26.5 / 343.0 | 5889 | 1 | 0 | 0 | 0 | 57 | 200: 244, 429: 8 | 15/30 | 23/30 | 4 / 360 | 1 |
| Gemini, B (daraltma tablosuyla başlar) | `20261130T103748Z-agent` | answer 29, step_limit 1 | 30/30 | 0: 9, 1: 1, 2: 3, 3: 2, 4: 2, 5: 5, 6: 2, 7: 5, 8: 1 | 160 | 742244 / 24657 | 29.6 / 79.8 | 5999 | 8 | 0 | 1 | 0 | 33 | 200: 160, 503: 3 | 20/30 | 28/30 | 3 / 90 | 0 |
| qwen3.5-4b, A (donmuş P2 ajanı) | `20261129T214201Z-agent` | answer 1, schema_answer 3, step_limit 26 | 27/30 | 7: 1, 8: 29 | 270 | 806309 / 36855 | 264.4 / 404.5 | 5935 | 1 | 0 | 16 | 1 | 22 | 200: 270 | 10/30 | 14/30 | 0 / 0 | 0 |
| qwen3.5-4b, B (daraltma tablosuyla başlar) | `20261129T235423Z-agent` | answer 12, schema_action 1, schema_answer 2, step_limit 15 | 27/30 | 0: 2, 1: 2, 2: 1, 3: 1, 4: 3, 5: 2, 7: 2, 8: 17 | 221 | 1038086 / 36184 | 396.4 / 588.7 | 5996 | 19 | 0 | 33 | 1 | 35 | 200: 221 | 17/30 | 24/30 | 0 / 0 | 0 |

## Sonuç tablosu

| Satır | Koşu | top-1 | top-3 | Şema dışı | Cevapsız | Kanıt geçerli | Brier | Süre toplam (sn) | Token giriş / çıkış |
|---|---|---|---|---|---|---|---|---|---|
| Gemini, A (donmuş P2 ajanı) | `20261129T200952Z-agent` | 17 / 30 | 24 / 30 | 0 | 0 | 20 | 0.2609 | 472.706 | 764362 / 38077 |
| Gemini, A, 2. koşu (gürültü tabanı) | `20261129T203314Z-agent` | 15 / 30 | 23 / 30 | 0 | 1 | 17 | 0.3141 | 794.129 | 744498 / 36087 |
| Gemini, B (daraltma tablosuyla başlar) | `20261130T103748Z-agent` | 20 / 30 | 28 / 30 | 0 | 0 | 21 | 0.1998 | 888.584 | 742244 / 24657 |
| Gemini, P1 daraltma (bilgi) | `20261130T110029Z-llm` | 25 / 30 | 26 / 30 | 1 | 0 | 25 | 0.0874 | 57.057 | 78444 / 6420 |
| qwen3.5-4b, A (donmuş P2 ajanı) | `20261129T214201Z-agent` | 10 / 30 | 14 / 30 | 3 | 0 | 12 | 0.5181 | 7930.666 | 806309 / 36855 |
| qwen3.5-4b, B (daraltma tablosuyla başlar) | `20261129T235423Z-agent` | 17 / 30 | 24 / 30 | 3 | 0 | 12 | 0.3299 | 11891.635 | 1038086 / 36184 |
