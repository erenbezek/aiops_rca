# aiops_rca

**English:** a fault-injection testbed that scores root cause analysis methods (rule-based, LLMs, an agent) on the same incidents. [Summary in English](#summary-english); the rest of this README is in Turkish.

Bir mikroservis ortamına bilerek hata enjekte edip kök nedeni bulan yöntemleri aynı vakalar üzerinde ölçen bir deney altyapısı. Soru: logların dışarı çıkamadığı bir ortamda küçük yerel model, doğru desteklenirse kök neden analizinde ne kadar iş görür?

**Teknolojiler:** Python, Docker Compose, OpenTelemetry, Prometheus, Jaeger, OpenSearch, Grafana, GitHub Actions + GHCR, systemd, Kaggle GPU, yerel (llama.cpp) ve API LLM'leri.

## Özet

OpenTelemetry Demo'ya ve kendi Python servisimize hata enjekte edildi. Her vaka log, metrik ve iz kaydı (snapshot) olarak saklandı. Kural tabanlı yöntemler, LLM'ler ve bir ajan aynı vakalarda puanlandı. Puan, doğru kök nedeni ilk tahminde (top-1) ya da ilk üç tahminde (top-3) bulan vaka sayısıdır.

İki ad sık geçer. **Modelsiz sıralama**, şüpheli servisleri log, metrik ve iz istatistiğiyle sıralayan, model kullanmayan yöntemdir (`results/`'ta "daraltma referansı"). **Daraltma girdisi**, bu sıralamanın modele verilen tablosudur (`results/`'ta "daraltma" seviyesi).

**Asıl bulgu:** işin çoğunu modelsiz sıralama yapıyor: 48 vakanın 31'inde ilk tahminde doğru. Aynı daraltma girdisiyle Qwen3.5-4B 24, Qwen3.5-27B 39 vakada ilk tahminde doğru (fark; ilk 3'te 41 ↔ 38, ayırt edilemedi; tek model çifti, tek koşu). Qwen3.5-27B'nin modelsiz sıralamanın üstüne kattığı bu vaka sayısıyla gösterilemedi.

> **Nasıl okunur.** Örnek satır: `P2 ajan ↔ ham, ilk 3: 14 ↔ 6 (9 / 1), p = 0,02 → fark`
> - **14 ↔ 6:** ajan 18 vakanın 14'ünde, ham tek çağrı 6'sında doğru kök nedeni buldu.
> - **(9 / 1):** iki yöntemin ayrıştığı vakalar; 9'unda yalnız ajan, 1'inde yalnız ham buldu. Test yalnız bunlara bakar.
> - **p:** gerçekte fark yoksa, hangi yönde olursa olsun en az bu kadar dengesiz bir ayrışmanın şansla çıkma olasılığı. 0,05'ten küçükse "fark".
> - **ayırt edilemedi:** bu vaka sayısıyla şanstan ayrılamıyor; "aynı" demek değil.
> - **top-1 / top-3:** doğru cevap ilk tahminde / ilk üç tahminde.
> - **Toplam vaka sayısı bölüme göre:** test 18, yeni set 30, P3 48.
> - **Ana soru ve yan sorular:** ana soru koşudan önce seçilen tek karardır (geçti / geçmedi). Yan sorular bilgi içindir; çok sayıda yan soru varken tek bir p < 0,05 şansla da çıkabilir.
> - Not: P1 ve P2'deki dev–test okumaları farklı bir testtir (Fisher; iki ayrı vaka setini karşılaştırır); "test yalnız ayrışan vakalara bakar" cümlesi onlar için geçerli değil.

**Öne çıkanlar**

- **Modelsiz sıralama, test setinde kural tabanlı yöntemden ve BARO'dan (yayımlanmış bir kök neden yöntemi) yüksek:** ilk tahminde 18 vakanın 11'i ↔ 6'sı ↔ 6'sı, ilk 3'te 13 ↔ 11 ↔ 8 (betimsel, test yok). Yöntem projenin kendisi; geliştirilirken pilot ve dev seti görüldü. BARO'nun bu ortamdaki bilinen sınırlamaları [P1 bölümünde](#proje-1-küçük-yerel-model--modelsiz-sıralama-p1-test-seti) ([`p1_table.md`](results/p1_table.md), [`p1_limitations.md`](results/p1_limitations.md)).
- **Qwen3.5-27B, Qwen3.5-4B'den ilk tahminde iyi:** aynı daraltma girdisiyle 48 vakada 39 ↔ 24, fark; ilk 3'te 41 ↔ 38, ayırt edilemedi. Tek model çifti, tek koşu. Bilgi satırları: 9B 32, 35B-A3B 29 (test yok; 35B-A3B'nin 48 cevabının 9'u şema dışı) ([`p3.md`](results/p3.md)).
- **Tabloların yeniden üretilmesi:** her sonuç tablosu bir komutla, repodaki kayıtlı puanlardan yeniden üretilir ve CI her değişiklikte bayt aynı çıktığını denetler. P2, P2e ve P3'ün ölçütleri koşudan önce yazıldı; P1'deki yöntem karşılaştırmaları betimsel. 108 vakalık veri seti yayında ([Tekrar üretme](#tekrar-üretme)).
- **Canlı demo:** çalışan sisteme hata uygulanır; ajan canlı izleme sisteminden kanıtlı üç aday ve bir sonraki adım önerir ([Canlı demo](#canlı-demo)).
- **DevOps altyapısı:** sabitlenmiş CI, kendi imajlarımız, gözetimsiz gece koşucusu, hata enjeksiyonu, telemetri hattı ([Altyapı](#altyapı)).

**Gösterilemeyenler**

- **Qwen3.5-4B, 48 vakada modelsiz sıralamayı geçmedi:** ilk tahminde altında (test 9 ↔ 11, 48 vakada 24 ↔ 31); ilk 3'te 48 vakada 38 ↔ 39, test setinde 14 ↔ 13 (betimsel, test yok) ([`p1_table.md`](results/p1_table.md), [`p3.md`](results/p3.md)).
- **Gemini ajanı (bulut API), daraltma girdisiyle çalışan tek çağrıyı geçemedi:** ilk tahminde 18 vakanın 10'u ↔ 15'i, ayırt edilemedi. Ham veriyle çalışan tek çağrıya göre ilk 3'te önde (14 ↔ 6, fark; dört karşılaştırmadan biri, düzeltmesiz), ama ham girdi 8 vakada boştu ve bu vakalar yanlış sayıldı ([`p2d_test.md`](results/p2d_test.md), [`p1_limitations.md`](results/p1_limitations.md), [`p2_limitations.md`](results/p2_limitations.md)).
- **Ajan iyileştirmesi ana soruda geçmedi:** daraltma girdisiyle başlayan Gemini ajanı, mevcut ajana göre 30 yeni vakada ilk tahminde 20 ↔ 17; ana soru geçmedi (ayırt edilemedi) ([`p2e.md`](results/p2e.md)).
- **Qwen3.5-27B'nin modelsiz sıralamanın üstüne kattığı gösterilemedi:** 39 ↔ 31, ayırt edilemedi (bilgi: Qwen3.8-27B ↔ modelsiz sıralama 38 ↔ 31 (8 / 1), p = 0,039 → fark; dört bilgi okumasından biri, düzeltmesiz, farklı nicemleme, aynı 48 vaka yeniden okundu; Qwen3.6-27B 37 ↔ 31 ayırt edilemedi) ([`p3.md`](results/p3.md), [`p3b.md`](results/p3b.md)).
- **Yeni nesil 27B'ler Qwen3.5-27B'den ayırt edilemedi:** Qwen3.6-27B 37, Qwen3.8-27B 38 ↔ Qwen3.5-27B 39 ([`p3b.md`](results/p3b.md)).

**48 vaka, aynı daraltma girdisi** (test 18 + yeni 30; kaynak [`p3.md`](results/p3.md), [`p3b.md`](results/p3b.md)):

| Yöntem | top-1 | top-3 |
|---|---|---|
| Modelsiz sıralama | 31 / 48 | 39 / 48 |
| qwen3.5-4b | 24 / 48 | 38 / 48 |
| qwen3.5-27b | 39 / 48 | 41 / 48 |
| qwen3.6-27b (bilgi) | 37 / 48 | 42 / 48 |
| qwen3.8-27b (bilgi) | 38 / 48 | 43 / 48 |

9B, 35B-A3B ve dizüstü 4B [tam tabloda](#büyük-açık-model-p3--p3b-48-vaka).

**Sınırlar:** oyuncak ortam, küçük vaka sayısı, her yapılandırmada resmî tek koşu ([Sınırlamalar](#sınırlamalar)). Tabloları kendin üretmek için: [Tekrar üretme](#tekrar-üretme).

## Summary (English)

An experiment platform that injects faults into a microservice environment and scores root cause analysis (RCA) methods on the same incidents. The question: where logs cannot leave the premises, how much can a small local model do for RCA if it is supported well?

Faults were injected into the OpenTelemetry Demo and one Python service of our own. Each incident was stored as a snapshot of logs, metrics and traces. Rule-based methods, LLMs and an agent were scored on the same incidents. The score is the number of incidents where the true root cause is the first guess (top-1) or among the first three (top-3).

Two names recur. The **model-free ranking** ranks suspect services with log, metric and trace statistics and uses no model ("daraltma referansı" in `results/`). The **narrowed input** is that ranking's table given to a model ("daraltma" level in `results/`).

**Main finding:** most of the work is done by the model-free ranking: it is right at top-1 in 31 of 48 incidents. With the same narrowed input, Qwen3.5-4B is right at top-1 in 24 and Qwen3.5-27B in 39 (difference; top-3 41 ↔ 38, not distinguishable; one model pair, one run). A gain of Qwen3.5-27B over the model-free ranking could not be shown with this many incidents.

> **How to read.** Example line: `P2 agent ↔ raw, top-3: 14 ↔ 6 (9 / 1), p = 0.02 → difference`
> - **14 ↔ 6:** the agent found the true root cause in 14 of 18 incidents, the raw single call in 6.
> - **(9 / 1):** incidents where the two methods disagree; only the agent found it in 9, only the raw call in 1. The test looks only at these.
> - **p:** if there were no real difference, the chance of a split at least this uneven, in either direction. Below 0.05 means "difference" ("fark").
> - **not distinguishable ("ayırt edilemedi"):** with this many incidents it cannot be told apart from chance; it does not mean "the same".
> - **top-1 / top-3:** the true answer is the first guess / among the first three.
> - **Total incidents per section:** test 18, new set 30, P3 48.
> - **Main question and side questions:** the main question is the single decision chosen before the run (passed / not passed). Side questions are for information; with many side questions a single p < 0.05 can also come from chance.
> - Note: the dev–test readings in P1 and P2 use a different test (Fisher; it compares two separate incident sets); "the test looks only at disagreeing incidents" does not apply to them.

**Highlights**

- **On the test set the model-free ranking scores above the rule-based method and BARO (a published RCA method):** top-1 11 ↔ 6 ↔ 6 of 18, top-3 13 ↔ 11 ↔ 8 (descriptive, no test). The method is the project's own; pilot and dev incidents were seen while developing it. BARO's known limitations in this environment are listed [in the P1 section](#proje-1-küçük-yerel-model--modelsiz-sıralama-p1-test-seti) ([`p1_table.md`](results/p1_table.md), [`p1_limitations.md`](results/p1_limitations.md)).
- **Qwen3.5-27B beats Qwen3.5-4B at top-1:** with the same narrowed input, 39 ↔ 24 of 48, difference; top-3 41 ↔ 38, not distinguishable. One model pair, one run. Information rows: 9B 32, 35B-A3B 29 (no test; 9 of the 35B-A3B's 48 answers were outside the schema) ([`p3.md`](results/p3.md)).
- **Regenerating the tables:** each results table is regenerated with one command from the scores committed in the repo, and CI checks on every change that it comes out byte-identical. The criteria of P2, P2e and P3 were written before the runs; method comparisons in P1 are descriptive. The 108-incident dataset is published ([Tekrar üretme](#tekrar-üretme)).
- **Live demo:** a fault is applied to the running system; the agent reads the live monitoring stack and proposes three candidates with evidence and a next step ([Canlı demo](#canlı-demo)).
- **DevOps infrastructure:** pinned CI, our own images, an unattended night runner, fault injection, a telemetry pipeline ([Altyapı](#altyapı)).

**Not shown**

- **Qwen3.5-4B did not beat the model-free ranking on 48 incidents:** below it at top-1 (test 9 ↔ 11, 48 incidents 24 ↔ 31); top-3 38 ↔ 39 on 48 incidents, 14 ↔ 13 on the test set (descriptive, no test) ([`p1_table.md`](results/p1_table.md), [`p3.md`](results/p3.md)).
- **The Gemini agent (cloud API) did not beat a single call on the narrowed input:** top-1 10 ↔ 15 of 18, not distinguishable. Against a single call on raw data it leads at top-3 (14 ↔ 6, difference; one of four comparisons, uncorrected), but the raw input was empty in 8 incidents and those counted as misses ([`p2d_test.md`](results/p2d_test.md), [`p1_limitations.md`](results/p1_limitations.md), [`p2_limitations.md`](results/p2_limitations.md)).
- **The agent improvement did not pass the main question:** the Gemini agent that starts with the narrowed input ↔ the current agent, top-1 20 ↔ 17 on 30 new incidents; the main question did not pass (not distinguishable) ([`p2e.md`](results/p2e.md)).
- **A gain of Qwen3.5-27B over the model-free ranking was not shown:** 39 ↔ 31, not distinguishable (information: Qwen3.8-27B ↔ model-free ranking 38 ↔ 31 (8 / 1), p = 0.039 → difference; one of four information readings, uncorrected, different quantization, the same 48 incidents read again; Qwen3.6-27B 37 ↔ 31 not distinguishable) ([`p3.md`](results/p3.md), [`p3b.md`](results/p3b.md)).
- **Newer 27B generations were not distinguishable from Qwen3.5-27B:** Qwen3.6-27B 37, Qwen3.8-27B 38 ↔ Qwen3.5-27B 39 ([`p3b.md`](results/p3b.md)).

**48 incidents, same narrowed input** (test 18 + 30 new; source [`p3.md`](results/p3.md), [`p3b.md`](results/p3b.md)):

| Method | top-1 | top-3 |
|---|---|---|
| Model-free ranking | 31 / 48 | 39 / 48 |
| qwen3.5-4b | 24 / 48 | 38 / 48 |
| qwen3.5-27b | 39 / 48 | 41 / 48 |
| qwen3.6-27b (information) | 37 / 48 | 42 / 48 |
| qwen3.8-27b (information) | 38 / 48 | 43 / 48 |

9B, 35B-A3B and the laptop 4B are in the [full table](#büyük-açık-model-p3--p3b-48-vaka).

**Limits:** a toy environment, few incidents, one official run per configuration ([Sınırlamalar](#sınırlamalar)). To regenerate the tables yourself: [Tekrar üretme](#tekrar-üretme). The rest of this README is in Turkish.

## Akış

```mermaid
flowchart LR
    env["Demo ortamı<br/>OTel Demo + quote-gateway"] --> inj["Hata enjeksiyonu<br/>tools/scenario_runner.py"]
    inj --> snap[("Snapshot<br/>log, metrik, iz")]
    snap --> meth["Yöntemler<br/>kural, BARO, modelsiz sıralama, LLM, ajan"]
    snap -.-> live["Yeniden oynatma<br/>canlı izleme sistemi"]
    live -.-> meth
    meth --> score["Puanlama<br/>src/aiops_rca/evaluate.py"]
    score --> res[("results/*.md")]
```

Ayrıntılı akış ve dosya tablosu: [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md).

## Altyapı

- **CI:** testler her PR'da ve main'de koşar. Eylemler commit SHA'sıyla sabit, varsayılan yetki yalnız okuma, erişim jetonu çalışma klasöründe bırakılmaz (`persist-credentials: false`) ([`.github/workflows/ci.yml`](.github/workflows/ci.yml)).
- **Kendi iki imajımız** (quote-gateway servisi ve `tc netem` yardımcısı): PR'da derlenip denetlenir, main'de GHCR'a `sha-<commit>` etiketiyle gönderilir; `latest` yok, koşular imajı digest'le sabitler ([`.github/workflows/images.yml`](.github/workflows/images.yml), [`deploy/otel-demo/compose.extras.yaml`](deploy/otel-demo/compose.extras.yaml)).
- **Gözetimsiz gece koşucusu:** systemd birimi bir vaka listesini baştan sona koşar; güvenlik denetimleri, enjeksiyon, geri alma, snapshot ve etiket. Durdurulunca yarıdaki vaka temizlenir ([`deploy/systemd/`](deploy/systemd/aiops-incidents@.service), [`tools/scenario_runner.py`](tools/scenario_runner.py)).
- **Hata enjeksiyonu türleri**, her biri uygula → geri al → doğrula sırasıyla: ağ gecikmesi ve kaybı (`tc netem`, [`deploy/netem/`](deploy/netem/Dockerfile)), demonun hata bayrakları (flagd), CPU sınırı (`docker update`), konteyneri durdurma ve dondurma (`docker stop`, `docker pause`).
- **Telemetri hattı:** OpenTelemetry collector katmanı; simülasyonun kendi izlerini süzer (sızıntı süzmesi) ve her sinyali hem izleme sistemine (Prometheus, Jaeger, OpenSearch) hem dosyaya yazar ([`deploy/otel-demo/`](deploy/otel-demo/otelcol-config-extras.yml)). Canlı demo için Grafana panosu ([`deploy/otel-demo/grafana/`](deploy/otel-demo/grafana/aiops-demo.json)).
- Satır satır kanıtıyla DevOps kontrol listesi: [`docs/PROJECT.md`](docs/PROJECT.md#devops-kontrol-listesi) (saklama süresi satırı kısmen doğrulandı).

## Proje 1: küçük yerel model + modelsiz sıralama (P1, test seti)

**Kısaca:** modelsiz sıralama tek başına kural ve BARO'nun üstünde. Küçük yerel model (4B) daraltma girdisiyle ilk tahminde onu geçmedi (9 ↔ 11); ilk 3'te 14 ↔ 13 (betimsel); API modellerinden Gemini daraltma girdisiyle en yüksek satır. Karşılaştırmalar betimsel.

Kaynak: [`results/p1_table.md`](results/p1_table.md) (komutla üretilir; ayrıntı bölümleri, Brier, kanıt, süre ve token oradadır). Modele verilen girdinin üç seviyesi: **ham** (seçilmiş ham loglar, metrikler, izler), **özet** (servis başına özet tablo), **daraltma** (daraltma girdisi; [Özet](#özet)'teki tanım). "modelsiz sıralama" satırı sıranın kendisidir.

| Yöntem | top-1 test | top-3 test | top-3 dev |
|---|---|---|---|
| kural | 6/18 | 11/18 | 15/18 |
| BARO | 6/18 | 8/18 | 10/18 |
| modelsiz sıralama | 11/18 | 13/18 | 17/18 |
| qwen3.5-4b ham | 6/18 | 7/18 | 6/18 |
| qwen3.5-4b özet | 7/18 | 11/18 | 15/18 |
| qwen3.5-4b daraltma | 9/18 | 14/18 | 16/18 |
| gpt-oss-120b (Groq API) ham | 3/18 | 4/18 | 7/18 |
| gpt-oss-120b özet | 10/18 | 13/18 | 15/18 |
| gpt-oss-120b daraltma | 12/18 | 15/18 | 17/18 |
| gemini-3.5-flash-lite ham | 6/18 | 6/18 | 7/18 |
| gemini-3.5-flash-lite özet | 10/18 | 13/18 | 16/18 |
| gemini-3.5-flash-lite daraltma | 15/18 | 16/18 | 18/18 |

Okurken:

- Geliştirme (dev) seti ile test seti arasındaki fark top-3'te her satırda "ayırt edilemedi" (okuma kuralı: [`results/p1_table.md`](results/p1_table.md)). Setler küçük olduğu için yalnız büyük düşüşler görülebilir.
- Modeller ve yöntemler arasındaki karşılaştırma betimseldir; önceden yazılmış bir karşılaştırma kuralı yok.
- Ham seviyede 18 vakanın 8'inde girdi boş kaldı; bu vakalar ıskalama sayılır.
- BARO'nun portu değiştirilmedi (RCAEval ile bit düzeyinde aynı, dev'de ayar yok). Bu ortamda üç bilinen sınırlaması var: demonun yeniden başlamasından gelen bellek / ağ kayması (en üst sütun pilot ve dev setlerinin 43 vakasının 16'sında telemetry-docs), sabit sütunların atılması ve yalnız artışın puanlanması ([`p1_limitations.md`](results/p1_limitations.md)).
- Bilgi amaçlı ek model satırları ve ayrıntılar tabloda. Sınırlamalar: [`results/p1_limitations.md`](results/p1_limitations.md).

## Proje 2: araç kullanan ajan (P2, test seti)

**Kısaca:** Gemini ajanı (bulut API), ham veriyle çalışan tek çağrıya göre ilk 3'te önde (fark; dört karşılaştırmadan biri, düzeltmesiz), ama daraltma girdisiyle çalışan tek çağrıyı geçmedi. Yerel 4B ajanı ikisini de geçmedi. Dosya ↔ canlı ilk 3'te ayırt edilemedi; ilk tahminde canlı 5 ↔ 10, test edilmedi.

Kaynak: [`results/p2d_test.md`](results/p2d_test.md) (komutla üretilir; koşular, çağrı düzeyi karşılaştırma, Brier, kanıt, süre ve token oradadır). Ajan her vakada en çok 8 araç çağrısıyla izleri, metrikleri ve logları sorgular; "dosya" kayıtlı snapshot'tan, "canlı" vakanın yeniden oynatıldığı izleme sisteminden (Prometheus, Jaeger, OpenSearch) okur. Resmî satır Gemini dosya 1. koşu; 2. koşu, aynı ayarla iki koşu arasındaki oynamayı görmek için.

| Ajan | top-1 test | top-3 test | top-1 dev | top-3 dev |
|---|---|---|---|---|
| Gemini, dosya, 1. koşu (resmî) | 10/18 | 14/18 | 9/18 | 14/18 |
| Gemini, dosya, 2. koşu | 10/18 | 15/18 | 9/18 | 15/18 |
| Gemini, canlı | 5/18 | 12/18 | 9/18 | 14/18 |
| qwen3.5-4b, dosya | 4/18 | 7/18 | 4/18 | 9/18 |
| qwen3.5-4b, canlı | 4/18 | 7/18 | 4/18 | 9/18 |

Okumalar (koşudan önce yazıldı):

- **Dosya ↔ canlı, top-3:** Gemini 14 ↔ 12, 4B 7 ↔ 7 → ayırt edilemedi. Canlı araç çağrılarının hepsi dosyadakiyle aynı çıktıyı verdi (Gemini 123: 45'i bağımsız karşılaştırıldı, 78'i bağımsız yeniden kurulamadı (yerel tokenizer sunucusu gerekir); bunlarda koşunun kendi karşılaştırma sayımına dayanıldı; 4B 143).
- **Ajan ↔ P1 tek çağrı:** Gemini ajan ↔ ham, top-3: 14 ↔ 6 (9 / 1), p = 0,02 → fark, ajan lehine. Gemini ajan ↔ daraltma, top-1: 10 ↔ 15; 4B ajan ↔ ham, top-3: 7 ↔ 7; 4B ajan ↔ daraltma, top-1: 4 ↔ 9 → üçü ayırt edilemedi.
- **Dev–test** (iki resmî dosya satırı, top-3): Gemini 14 → 14, 4B 9 → 7 → ayırt edilemedi.

Okurken:

- Dört ajan ↔ P1 karşılaştırmasında çoklu karşılaştırma düzeltmesi yok. Ham tek çağrıda 18 vakanın 8'inde girdi boştu.
- Gemini aynı ayarla iki koşuda 3 / 18 vakada farklı top-3 sonucu verdi; canlı top-1'in düşüklüğü (5/18) test edilmedi.
- 4B testte 18 vakanın 16'sında adım sınırına takıldı.
- Hata analizleri: [`results/p2d_error_summary.md`](results/p2d_error_summary.md) (ajan ıskaları), [`results/p1_test_error_summary.md`](results/p1_test_error_summary.md) (P1 test başarısızları). Sınırlamalar: [`results/p2_limitations.md`](results/p2_limitations.md).

## Ajan iyileştirmesi: daraltma girdisiyle başlayan ajan (P2e, yeni 30 vaka)

**Kısaca:** ana soru geçmedi (ayırt edilemedi): daraltma girdisiyle başlayan ajan mevcut ajanı geçmedi. Gemini'de tek çağrı ↔ B ↔ A: ilk tahminde 25 ↔ 20 ↔ 17 (tek çağrı B ile ayırt edilemedi, p = 0,06), ilk 3'te 26 ↔ 28 ↔ 24.

Kaynak: [`results/p2e.md`](results/p2e.md) (komutla üretilir; yalnız toplamlar). İki kol: **A** mevcut (donmuş P2) ajan; **B** daraltma girdisiyle başlayan ajan, yani ilk mesajı daraltma girdisinin tamamını taşır. Başka değişiklik yok. Fikir P2'nin test sonucundan çıktığı için vakalar yeni (set `p2e`, 30 vaka, iki gecede üretildi; eski setler kullanılmadı). Ölçüt ve puanlama kodu koşulardan önce dondu. P2'nin sonucu değişmez.

| Satır | top-1 | top-3 |
|---|---|---|
| Gemini, A (mevcut ajan) | 17/30 | 24/30 |
| Gemini, A, 2. koşu (iki koşu arası oynama) | 15/30 | 23/30 |
| Gemini, B (daraltma girdisiyle başlayan ajan) | 20/30 | 28/30 |
| Gemini, daraltma girdili tek çağrı (bilgi) | 25/30 | 26/30 |
| qwen3.5-4b, A | 10/30 | 14/30 |
| qwen3.5-4b, B | 17/30 | 24/30 |

Okumalar (koşudan önce yazıldı):

- **Ana soru (Gemini, top-1, B ↔ A): geçmedi.** 20 ↔ 17 (8 / 5), p = 0,58 → ayırt edilemedi. Mevcut ajan tek ajan satırı kalır. "Geçmedi" "etkisiz" demek değil; 30 vakada yalnız büyük farklar görülebilir.
- **Yan sorular (karar vermez, çoklu karşılaştırma düzeltmesi yok):** Gemini top-3 28 ↔ 24 (5 / 1), p = 0,22 → ayırt edilemedi; 4B top-1 17 ↔ 10 (10 / 3), p = 0,09 → ayırt edilemedi; 4B top-3 24 ↔ 14 (13 / 3), p = 0,02 → fark, B lehine (yan soru, düzeltmesiz).

Bilgi (sonradan):

- **İki koşu arası oynama:** aynı ayarla iki A koşusu top-1'de 8 / 30 vakada ayrışıyor; B ↔ A'da ayrışan vaka 13 (2. koşuda 1 vaka HTTP 429 yüzünden cevapsız).
- **Gemini'nin daraltma girdili tek çağrısı (bilgi satırı):** top-1 25 / 30; B ile 20 ↔ 25 (0 / 5), p = 0,06 → ayırt edilemedi.
- **Teknik bedel (B):** Gemini'de 9 vaka araç çağrısız cevaplandı, kırpmalı vaka 8; 4B B'de kırpmalı vaka 19, tekrarlanan çağrı 33 (kırpmalı vaka: mesaj bütçesine sığmak için önceki bir araç sonucu çıkarılan vaka; tekrarlanan çağrı: aynı vakada aynı araç çağrısının yeniden yapılması), vaka başı süre 264 → 396 sn. Bir Gemini B koşusu günlük kota dolunca kesildi, puanlanmadı ve ertesi gün baştan koşuldu.

## Büyük açık model (P3 / P3b, 48 vaka)

**Kısaca:** Qwen3.5-27B, 4B'den ilk tahminde iyi (ana soru geçti; ilk 3'te ayırt edilemedi; tek model çifti, tek koşu). Qwen3.5-27B'nin modelsiz sıralamanın üstüne kattığı ayırt edilemedi. Sonradan eklenen yeni nesil 27B'ler 3.5-27B'den ayırt edilemedi.

Kaynak: [`results/p3.md`](results/p3.md), [`results/p3b.md`](results/p3b.md) (komutla üretilir; yalnız toplamlar). P1'in daraltma girdili hattı birebir (istem, şema, girdi, sıcaklık 0); değişen yalnız model ve sunucunun yeri (Kaggle, iki T4 GPU). Vakalar test 18 + p2e 30 = 48. Ölçüt ve rapor kodu koşulardan önce dondu.

| Model | Donanım | top-1 | top-3 | sn / vaka (ortanca) |
|---|---|---|---|---|
| Modelsiz sıralama | — | 31 / 48 | 39 / 48 | 2,7 |
| qwen3.5-4b | Kaggle T4 × 2 | 24 / 48 | 38 / 48 | 5,0 |
| qwen3.5-4b | dizüstü CPU | 24 / 48 | 37 / 48 | 73,0 |
| qwen3.5-9b (bilgi) | Kaggle T4 × 2 | 32 / 48 | 42 / 48 | 8,5 |
| qwen3.5-27b | Kaggle T4 × 2 | 39 / 48 | 41 / 48 | 29,5 |
| qwen3.5-35b-a3b (bilgi) | Kaggle T4 × 2 | 29 / 48 | 35 / 48 | 7,6 |
| qwen3.6-27b (P3b, bilgi) | Kaggle T4 × 2 | 37 / 48 | 42 / 48 | 26,8 |
| qwen3.8-27b (UD-Q4_K_M; P3b, bilgi) | Kaggle T4 × 2 | 38 / 48 | 43 / 48 | 30,4 |

Hız yalnız bilgi: Kaggle T4 süreleri bir şirket sunucusunu temsil etmez. 35B-A3B'nin 48 cevabından 9'u şemaya uymadı.

Okumalar (koşudan önce yazıldı):

- **Ana soru (top-1, 27B ↔ 4B, ikisi de Kaggle): geçti.** 39 ↔ 24 (16 / 1), p = 0,0003 → fark, 27B lehine.
- **Yan sorular (karar vermez):** 27B ↔ modelsiz sıralama, top-1 39 ↔ 31 (12 / 4), p = 0,077 → ayırt edilemedi; 27B ↔ 4B, top-3 41 ↔ 38 (4 / 1), p = 0,375 → ayırt edilemedi.
- **P3b (sonradan eklenen bilgi satırları; karar vermez):** 3.6-27B ↔ 3.5-27B 37 ↔ 39 (1 / 3), p = 0,625; 3.8-27B ↔ 3.5-27B 38 ↔ 39 (3 / 4), p = 1,0; 3.6-27B ↔ modelsiz sıralama 37 ↔ 31 (9 / 3), p = 0,146 → üçü ayırt edilemedi. 3.8-27B ↔ modelsiz sıralama 38 ↔ 31 (8 / 1), p = 0,039 → fark, 3.8-27B lehine (bilgi; dört bilgi okumasından biri, düzeltmesiz; 3.8 dosyası UD-Q4_K_M, nicemleme tarifi 3.5 / 3.6'dan farklı).
- **Platform:** aynı 4B Kaggle'da ve dizüstünde 48 vakanın 6'sında ilk tahminde farklı sonuç verdi.

## Sınırlamalar

- **Oyuncak ortam:** OpenTelemetry Demo ve tek kendi servisimiz, tek makine. Hatalar bilerek enjekte edildi; gerçek bir üretim ortamının çeşitliliğini temsil etmez.
- **Küçük vaka sayısı:** test 18, p2e 30, P3 48 vaka. Yalnız büyük farklar görülebilir; "ayırt edilemedi" "aynı" demek değildir. Her yapılandırmada resmî tek koşu; Gemini'de oynamayı görmek için ek koşu.
- **Ezber riski:** modeller OpenTelemetry Demo'yu eğitimde görmüş olabilir. Adları takma adla gizleyen ölçümde 15 karşılaştırmanın 14'ünde ezber izi görülmedi, biri belirsiz. Takma ad yalnız adları gizler (gRPC yöntem adları, HTTP yolu ve ayırt edici log ifadeleri kalır); bu yüzden ölçüm ezber etkisinin alt sınırı olarak okunur; takma adlarda ad tutarsızlığı farkı iki yönde de bozabilir. Ölçüm yalnız dev'de ve P1 modelleriyle yapıldı. Test ve ajan koşuları gerçek adlarla yapıldı; ezber olasılığı açık kalır. Test vakalarının 18'inin 12'si kendi senaryolarımız ([`p1_limitations.md`](results/p1_limitations.md), [`p2_limitations.md`](results/p2_limitations.md)).
- **Platform:** aynı 4B iki donanımda (Kaggle GPU, dizüstü CPU) 48 vakanın 6'sında ilk tahminde farklı sonuç verdi.
- **Hız:** Kaggle T4 süreleri bir şirket sunucusunu temsil etmez; yalnız bilgi.
- **Model nesli:** P3'te 27B, o günkü yeni nesiller kontrol edilmeden seçildi. Qwen3.6 ve Qwen3.8 sonradan P3b'de bilgi satırı olarak eklendi; 3.5-27B'den ayırt edilemedi. P3b aynı 48 vakayı yeniden kullandı (P3'te de okundu) ([`p3b.md`](results/p3b.md)).
- **API modelleri:** Gemini ve gpt-oss-120b aynı adla zamanla farklı davranabilir; yerel modeller GGUF SHA256'sıyla sabit ([`p1_limitations.md`](results/p1_limitations.md)).
- **Bulut:** API modelleri (Gemini, gpt-oss-120b) yöntem karşılaştırması için kullanıldı; logların dışarı çıkamadığı koşulu temsil etmez. Veri sentetik demo telemetrisi; ücretsiz katmanda girdiler sağlayıcıya açık. P3 / P3b modelleri de Kaggle'da koştu; isabet "bu boyuttaki açık model" diye okunur, kurum içi sunucu koşulunu doğrulamaz ([`p2_limitations.md`](results/p2_limitations.md), [`p3.md`](results/p3.md)).
- **CI puanlamayı yeniden yapmaz:** snapshot'lar repoda yok; CI tabloları kayıtlı puanlardan yeniden üretir. Puanlamanın kendisi her aşamanın kontrolünde (P1 test, P2, P2e, P3, P3b) ayrıca yeniden yapılıp bayt aynı bulundu; kayıt [`docs/HANDOFF.md`](docs/HANDOFF.md).
- **Ajan:** yalnız gemini-3.5-flash-lite ve Qwen3.5-4B ile, istemdeki katı JSON eylem şemasıyla koştu (sağlayıcının araç çağırma özelliği değil); başka modellere genellenmez ([`p2_limitations.md`](results/p2_limitations.md)).
- **Yerel model ayarı:** yerel modeller sıcaklık 0 ile koştu; Qwen üretici ayarı denenmedi ([`p1_limitations.md`](results/p1_limitations.md)).
- **Hata analizi etiketleri:** ıskalama nedenlerini bir LLM etiketledi; proje sahibi (Eren) bir örneklemi doğruladı. P1 dev doğrulaması kördü (önce cevap, sonra etiket). P2 aşamasındaki doğrulama kör değildi: etiket ve dayanağı görülerek yapıldı, çapa etkisi olabilir. P2 aşamasındaki iki analizde de ilk doğrulama turu düştü (10 satırın 4'üne katılmadı); etiketler yeniden yapıldı ve 2. tur geçti. Bazı okumalar sonuçtan sonra soru metnine göre düzeltildi ([`p1_limitations.md`](results/p1_limitations.md), [`p2_limitations.md`](results/p2_limitations.md)).
- Ayrıntılar: [`results/p1_limitations.md`](results/p1_limitations.md), [`results/p2_limitations.md`](results/p2_limitations.md), [`results/p3.md`](results/p3.md), [`results/p3b.md`](results/p3b.md).

## Canlı demo

Yalnız Linux; Docker Compose ve bir API anahtarı (Gemini) ya da yerel model dosyası (qwen3.5-4b) gerekir.

```
python -m pip install -e ".[dev,demo]"
tools/otel_demo.sh fetch              # bir kez: OpenTelemetry Demo'yu sabit sürümde indirir
tools/otel_demo.sh up --live          # sonra en az 10 dk normal dönem
python tools/live_demo.py serve       # ya da: python tools/live_demo.py run --fault containerStop --target recommendation
tools/otel_demo.sh down
```

Ne görürsün:

1. Seçilen hata çalışan sisteme uygulanır.
2. 10 dk sonra ajan canlı izleme sisteminden (Prometheus, Jaeger, OpenSearch) okur ve kanıt yollarıyla üç aday ve bir sonraki adım önerisi verir (ajan düzeltmeyi uygulamaz). Raporda Grafana panosunun bu pencereye ayarlı bağlantısı ve, ajandan sonra, doğru cevap da yer alır.
3. Hata geri alınır ve doğrulanır; ajanın gördüğü çıktılarda sızıntı taranır.

Süre: yığın açıldıktan sonra 10 dk normal dönem, ardından 10 dk belirti, ajan ve geri alma; toplam yaklaşık yarım saat. Grafana `http://127.0.0.1:8080/grafana` adresinde. `serve` aynı akışı tek sayfalık bir web arayüzünden başlatır (yalnız `127.0.0.1`, aynı anda tek demo). Demo gösterimdir, ölçüm değil; isabeti sonuç tablolarına girmez. Ölçümde Gemini canlı kipte ilk tahminde 18 vakanın 5'inde, dosya kipinde 10'unda doğru (test edilmedi); ilk 3'te 12 ↔ 14, ayırt edilemedi ([`p2d_test.md`](results/p2d_test.md)).

Demo, önceden yazılı ölçütlerle sekiz denemede sınandı. Sekizinde de demo sonuç verdi, hata geri alındı, raporun alanları tamdı, sızıntı 0 ve beklenmeyen yeniden başlama 0 oldu. 4B demosunda bellek yetti; arayüzden başlatılan demo uçtan uca çalıştı. İki deneme, hata uygulanmadan önce güvenlik denetiminde durdu (eksik konteyner, uyku kilidi) ve sayılmadı. Hatanın Grafana panosunda görünmesi beklendi: aşağıdaki hatalarda kendi belirtisiyle göründü, düşük hacimli ödeme hatasında görünmedi:

| Demo | Model | Panelde görülen |
|---|---|---|
| `containerStop:recommendation` (iki koşu) | Gemini | recommendation istek hızı ~0,8 → ~0,15 /sn, frontend hata oranı 0 → ~0,10 |
| `containerPause:cart` | Gemini | cart istek hızı 1,42 → 0,20 /sn, frontend p95 35 → 2556 ms |
| `networkDelay:quote` | Gemini | quote-gateway p95 7,6 → 90,5 ms (gecikme çağıranda görünür) |
| `containerStop:recommendation` | qwen3.5-4b | recommendation istek hızı 0,85 → 0,15 /sn |
| `paymentFailure_10pct` (üç koşu) | Gemini | eşik üstünde görünmedi (aşağıda, 5. madde) |

<details>
<summary>Demonun sınırları (yedi madde)</summary>

1. Panodaki p95 (span metriklerinin histogramından) raporun p95'inden (izlerden, pencerenin iki yarısı) farklı olabilir. `containerPause:cart`'ta duraklatmada bekleyen istekler izlerde ~301 sn, panoda 2,6 sn.
2. Durdurma, ajan çalışıyorsa en çok ajanın süresi kadar bekler; sonra hata geri alınır.
3. `serve` açık kaldıkça makinenin uyku kilitleri tutulur.
4. `--live` ile bile bir hata panelde ~35 sn'ye kadar gecikir (ölçülen en çok 33,9 sn); yeni bir hata serisi bir gönderim geç sayılır. Ajanın başlamasından önceki son ~35 sn'deki hatalar panel penceresine girmeyebilir.
5. Düşük hacimli hatalar panelde görünmeyebilir. `paymentFailure_10pct` üç denemede panelde eşik üstünde görünmedi: ilkinde gecikme yüzünden hata pencereye girmedi; canlı demo katmanından (15 sn) sonra hata görünür oldu ama oran 0,044 < 0,05; son denemede pencerede hiç hata yoktu ve panoda görünme ölçütü bellek gürültüsüyle biçimsel olarak tuttu. Düşük hacimli (~30 istek / 10 dk) %10 hata bu demo süresinde güvenilir bir belirti üretmiyor. Bu yüzden demonun listesinden çıkarıldı; aynı hata `paymentFailure_50pct` ile seçilebilir (vaka hattında değişiklik yok).
6. Konteyner sayısı 23 değilse (collector'ın açılışta bir konteyneri kaçırması) `run` collector'ı bir kez yeniden başlatır; demo ~10 dk geç başlar.
7. Yığını elle ya da demo için `tools/otel_demo.sh up` ile açmak her açılışta adı olmayan ~66 MB'lık bir Docker volume bırakır (demonun veritabanının açılışta açtığı geçici veri; vaka hattı bunları kendisi siler, elle açılışta `docker volume ls -f dangling=true` ile görülür).

</details>

Canlı demo katmanı span metriklerini 15 sn'de bir gönderir; vaka hattının `up`'ı bu katmanı yüklemez, katmansız açılmış yığında demo güvenlik denetiminde durur.

## Tekrar üretme

Gereken, yapmak istediğine göre:

- **Tabloları doğrulamak:** yalnız Python (`pyproject.toml`'daki sürüm). Snapshot, API anahtarı ve ağ gerekmez.
- **Vakalardan yeniden koşmak ya da puanlamak:** snapshot seti; ~1 GB indirme, açılmış 28,8 GB disk, `zstd`.
- **Canlı demo:** Linux, Docker Compose, API anahtarı ya da yerel model dosyası ([Canlı demo](#canlı-demo)).

Kod bazı yolları ev dizinine göre sabit kullanır (`~/cerebrum2/snapshots/`, `~/cerebrum2/models/`, `~/cerebrum2/otel-demo/`); snapshot ve modeller oraya konur.

Kurulum CI'daki gibi:

```
python -m venv .venv && . .venv/bin/activate
python -m pip install -e ".[dev]"
python -m aiops_rca.results --check
python -m aiops_rca.error_analysis summary --check
python -m aiops_rca.error_analysis summary --set test --check
python tools/agent_report.py --report p2d --check
python tools/agent_report.py --report p2e --check
python tools/agent_report.py --report p3 --check
python tools/agent_report.py --report p3b --check
python tools/agent_error_analysis.py summary --set test --check
python -m pytest
```

`--check` komutları sonuç tablolarını ve hata analizi özetlerini repodaki kayıtlardan yeniden üretip repodakilerle karşılaştırır; CI hepsini bayt aynı üretir.

Snapshot seti: 108 vakanın (pilot 25, dev 18, test 18, ayrılmış (heldout) 13, yeni set 34 (P2e ana blok 30)) model görünümü GitHub Releases'te, [`snapshots-v1`](https://github.com/erenbezek/aiops_rca/releases/tag/snapshots-v1) (0,97 GB arşiv, açılmış 28,8 GB). `cases.py` onu `~/cerebrum2/snapshots/` altında arar:

```
gh release download snapshots-v1 -R erenbezek/aiops_rca      # ya da Releases sayfasından üç dosya
sha256sum -c aiops_rca_snapshots_v1.sha256
mkdir -p ~/cerebrum2/snapshots && tar -I zstd -xf aiops_rca_snapshots_v1.tar.zst -C ~/cerebrum2/snapshots
cd ~/cerebrum2/snapshots && sha256sum -c --quiet <indirme yeri>/aiops_rca_snapshots_v1_files.sha256
```

Arşiv tek parça; ileride 2 GB'ı aşarsa `.part-aa`, `.part-ab`, … parçaları `cat aiops_rca_snapshots_v1.tar.zst.part-* | tar -I zstd -xf - -C ~/cerebrum2/snapshots` ile açılır. Snapshot'larda telemetrinin makine adı (`host.name`) ve bir bağlama noktası yolu olduğu gibi durur (DECISIONS 2026-11-30); API anahtarı ve ev dizini yolu yok (yayından önce tarandı).

Sınır: bazı resmî kayıtlarda (`eval_responses/` altındaki canlı koşuların `live.json` ve `responses.jsonl` dosyaları) koşunun yapıldığı makinenin yerel mutlak yolu geçer. Bu yollar yalnız kayıttır; yeniden üretme ve `--check` komutları onları kullanmaz.

## Repo haritası

| Klasör | İçerik |
|---|---|
| `src/aiops_rca/` | Paket: vaka erişimi, sinyaller, yöntemler (kural, BARO, LLM, modelsiz sıralama), puanlama, sonuç tablosu, hata analizi, sorgu katmanı |
| `tools/` | Betikler: vaka üretim hattı, ölçümler, yeniden oynatma, dosya ↔ canlı karşılaştırması, canlı demo ve arayüzü |
| `tests/` | Testler ve CI'daki küçük sabit örnekler |
| `incidents/` | Vaka etiketleri (doğru cevap ve set) |
| `incident_lists/` | Gece koşularının vaka listeleri |
| `eval_responses/` | Resmî koşuların kayıtları |
| `results/` | Sonuç tabloları, hata analizleri, sınırlamalar, P2 ve P3 raporları |
| `deploy/` | Demo katmanları (collector süzmesi, compose, canlı demo katmanı), Grafana panosu, yeniden oynatma yığını, systemd birimi, yardımcı imaj |
| `services/` | Kendi servisimiz (quote-gateway) |
| `docs/` | Proje hafızası (aşağıda) |
| `.github/workflows/` | CI: testler; imajların derlenmesi ve GHCR'a gönderimi |

## Belgeler

- [`docs/PROJECT.md`](docs/PROJECT.md): ne, neden, bitti ölçütleri, şu an
- [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md): akış şeması ve dosya tablosu
- [`docs/DECISIONS.md`](docs/DECISIONS.md): kararlar ve gerekçeleri
- [`docs/GLOSSARY.md`](docs/GLOSSARY.md): adlar
- [`docs/HANDOFF.md`](docs/HANDOFF.md): oturumlar arası kayıtlar
- [`docs/INCIDENT_CATALOG.md`](docs/INCIDENT_CATALOG.md): hata kataloğu
- [`docs/OTEL_DEMO.md`](docs/OTEL_DEMO.md): OpenTelemetry Demo kurulumu ve veri akışı
- [`docs/LOCAL_MODEL_BENCH.md`](docs/LOCAL_MODEL_BENCH.md): yerel model hız ölçümü

## Lisans

MIT ([`LICENSE`](LICENSE)); `snapshots-v1` veri seti de aynı lisansla.
