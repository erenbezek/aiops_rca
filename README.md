# aiops_rca

## Özet

Mikroservis ortamına (OpenTelemetry Demo ve kendi Python servisimiz) bilerek hata enjekte edildi, her vaka log, metrik ve iz snapshot'ı olarak kaydedildi ve kök neden yöntemleri aynı vakalarda puanlandı. Sayılar doğru kök nedeni ilk sırada (top-1) ya da ilk 3'te (top-3) bulan vaka sayısı.

- **P1, küçük yerel model + istatistiksel daraltma (test, 18 vaka):** modelsiz daraltma referansı top-1 11/18; qwen3.5-4b daraltma girdisiyle 9/18 (top-3 14 ↔ 13). Küçük model daraltmanın üstüne katkı gösteremedi (betimsel; [`p1_table.md`](results/p1_table.md)).
- **P2, araç kullanan ajan (test, 18 vaka):** Gemini ajanı ham girdili P1'e karşı top-3'te önde (14 ↔ 6, p = 0,02); daraltmalı P1'e karşı top-1 10 ↔ 15, ayırt edilemedi. 4B ajanı 4/18 ([`p2d_test.md`](results/p2d_test.md)).
- **P2e, ajanı daraltma tablosuyla başlatma (yeni 30 vaka):** birincil ölçüt geçmedi (top-1 20 ↔ 17, p = 0,58) ([`p2e.md`](results/p2e.md)).
- **P3, daha büyük açık model (Kaggle GPU, 48 vaka):** qwen3.5-27b, 4B'yi geçti (top-1 39 ↔ 24, p = 0,0003); modelsiz daraltma referansının (31) üstüne kattığı gösterilemedi (p = 0,077) ([`p3.md`](results/p3.md)).
- **P3b, yeni nesil 27B'ler (bilgi):** 3.6-27B 37, 3.8-27B 38; ikisi de 3.5-27B'den (39) ayırt edilemedi ([`p3b.md`](results/p3b.md)).
- Sınırlar: oyuncak ortam, küçük vaka sayısı, her model tek koşu ([Sınırlamalar](#sınırlamalar)).

## Summary (English)

Faults were injected into the OpenTelemetry Demo plus one service of our own; each incident was recorded as a snapshot of logs, metrics and traces, and root cause analysis (RCA) methods were scored on the same incidents. Numbers count incidents where the true root cause is ranked first (top-1) or in the top 3.

- **P1, small local model + statistical narrowing (test, 18 incidents):** the model-free narrowing reference gets top-1 11/18; qwen3.5-4b given the narrowed input gets 9/18 (top-3 14 vs 13). The small model showed no gain over narrowing (descriptive; [`p1_table.md`](results/p1_table.md)).
- **P2, tool-using agent (test, 18 incidents):** the Gemini agent beats P1 on raw input at top-3 (14 vs 6, p = 0.02); against P1 with narrowing, top-1 10 vs 15, not distinguishable. The 4B agent gets 4/18 ([`p2d_test.md`](results/p2d_test.md)).
- **P2e, agent started with the narrowing table (30 new incidents):** the primary criterion was not met (top-1 20 vs 17, p = 0.58) ([`p2e.md`](results/p2e.md)).
- **P3, a larger open model (Kaggle GPU, 48 incidents):** qwen3.5-27b beats 4B (top-1 39 vs 24, p = 0.0003); a gain over the model-free narrowing reference (31) was not shown (p = 0.077) ([`p3.md`](results/p3.md)).
- **P3b, newer 27B generations (information only):** 3.6-27B 37, 3.8-27B 38; neither is distinguishable from 3.5-27B (39) ([`p3b.md`](results/p3b.md)).
- Limits: a toy environment, few incidents, one run per model ([Sınırlamalar](#sınırlamalar)).

## Amaç

Mikroservis ortamına (OpenTelemetry Demo ve kendi Python servisimiz) bilerek hata enjekte edip kök nedeni bulan yöntemleri aynı vakalar üzerinde ölçen bir altyapı. Üzerinde iki proje var: **Proje 1**, CPU'da çalışan küçük yerel model ile istatistiksel daraltmanın birlikte (hibrit) kullanımı, kanıt ve yol doğrulaması ve "emin değilim" diyebilme (kalibrasyon); **Proje 2**, sabit sorgu araçlarıyla çalışan tek bir ajan. Bütün yöntemler aynı vakalarda kural ve BARO baseline'larına karşı ölçülür. Soru: logların dışarı çıkamadığı bir ortamda küçük yerel model, doğru desteklenirse kök neden analizinde ne kadar iş görür?

## Durum

- **Proje 1 bitti:** sonuç tablosu, dev hata analizi ve sınırlamalar `results/` altında.
- **Proje 2 bitti:** sabit sorgu araçlarıyla çalışan tek ajan, dosyadan ve canlı izleme sisteminden koşuldu; test raporu, iki test hata analizi ve sınırlamalar `results/` altında (aşağıda).
- **P2e bitti:** ajana P1 daraltmasının tablosuyla başlatma, 30 yeni vakada denendi; birincil ölçüt geçmedi, donmuş P2 ajanı tek ajan satırı kalır (aşağıda).
- **Canlı demo bitti:** çalışan yığına hata uygulanır, ajan canlı izleme sisteminden kanıtlı bir rapor ve sonraki adım önerisi verir; komut ve web arayüzü (aşağıda).
- **P3 bitti:** daha büyük açık model (qwen3.5-27b, Kaggle GPU) P1 hattında, 48 vakada; birincil ölçüt geçti (aşağıda).
- **P3b bitti:** yeni nesil 27B'ler (Qwen3.6, Qwen3.8) bilgi satırı olarak; 3.5-27B'den ayırt edilemedi (aşağıda).
- **Snapshot seti yayınlandı:** 108 vakanın model görünümü GitHub Releases'te, [`snapshots-v1`](https://github.com/erenbezek/aiops_rca/releases/tag/snapshots-v1) (0,97 GB arşiv, açılmış 28,8 GB; tekrarlanabilirlik seviye 2). İndirme ve doğrulama aşağıda, "Tekrar üretme"de.

## Akış

```mermaid
flowchart LR
    env["Demo ortamı<br/>OTel Demo + quote-gateway"] --> inj["Hata enjeksiyonu<br/>tools/scenario_runner.py"]
    inj --> snap[("Snapshot<br/>log, metrik, iz")]
    snap --> meth["Yöntemler<br/>kural, BARO, daraltma, LLM, ajan"]
    snap -.-> live["Yeniden oynatma<br/>canlı izleme sistemi"]
    live -.-> meth
    meth --> score["Puanlama<br/>src/aiops_rca/evaluate.py"]
    score --> res[("results/*.md")]
```

Ayrıntılı akış ve dosya tablosu: [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md).

## Proje 1 sonuçları (test seti)

Kaynak: [`results/p1_table.md`](results/p1_table.md) (komutla üretilir; ayrıntı bölümleri, Brier, kanıt, süre ve token oradadır). Sayılar doğru kök nedeni ilk 1'de / ilk 3'te bulan vaka sayısı. "Ham", "özet" ve "daraltma" modele verilen girdi seviyeleri; "daraltma referansı" modelsiz daraltma sırası.

| Yöntem | top-1 test | top-3 test | top-3 dev | Dev–test okuması |
|---|---|---|---|---|
| kural | 6/18 | 11/18 | 15/18 | ayırt edilemedi |
| BARO | 6/18 | 8/18 | 10/18 | ayırt edilemedi |
| daraltma referansı | 11/18 | 13/18 | 17/18 | ayırt edilemedi |
| qwen3.5-4b ham | 6/18 | 7/18 | 6/18 | ayırt edilemedi |
| qwen3.5-4b özet | 7/18 | 11/18 | 15/18 | ayırt edilemedi |
| qwen3.5-4b daraltma | 9/18 | 14/18 | 16/18 | ayırt edilemedi |
| gpt-oss-120b ham | 3/18 | 4/18 | 7/18 | ayırt edilemedi |
| gpt-oss-120b özet | 10/18 | 13/18 | 15/18 | ayırt edilemedi |
| gpt-oss-120b daraltma | 12/18 | 15/18 | 17/18 | ayırt edilemedi |
| gemini-3.5-flash-lite ham | 6/18 | 6/18 | 7/18 | ayırt edilemedi |
| gemini-3.5-flash-lite özet | 10/18 | 13/18 | 16/18 | ayırt edilemedi |
| gemini-3.5-flash-lite daraltma | 15/18 | 16/18 | 18/18 | ayırt edilemedi |

Okurken:

- "Ayırt edilemedi" "aynı" demek değil. Setler küçük olduğu için dev ile test arasında yalnız büyük farklar görülebilir (okuma kuralı tablonun altında).
- Modeller ve yöntemler arasındaki karşılaştırma betimseldir; önceden yazılmış bir karşılaştırma kuralı yok.
- Bilgi amaçlı ek model satırları ve ayrıntılar tabloda.
- Sınırlamalar: [`results/p1_limitations.md`](results/p1_limitations.md).

## Proje 2 sonuçları (test seti)

Kaynak: [`results/p2d_test.md`](results/p2d_test.md) (komutla üretilir; koşular, çağrı düzeyi karşılaştırma, Brier, kanıt, süre ve token oradadır). Sayılar doğru kök nedeni ilk 1'de / ilk 3'te bulan vaka sayısı. Ajan her vakada en çok 8 araç çağrısıyla izleri, metrikleri ve logları sorgular; "dosya" kayıtlı snapshot'tan, "canlı" vakanın yeniden oynatıldığı izleme sisteminden (Prometheus, Jaeger, OpenSearch) okur. Resmî satır Gemini dosya 1. koşu; 2. koşu gürültü tabanı için.

| Ajan | top-1 test | top-3 test | top-1 dev | top-3 dev |
|---|---|---|---|---|
| Gemini, dosya, 1. koşu (resmî) | 10/18 | 14/18 | 9/18 | 14/18 |
| Gemini, dosya, 2. koşu | 10/18 | 15/18 | 9/18 | 15/18 |
| Gemini, canlı | 5/18 | 12/18 | 9/18 | 14/18 |
| qwen3.5-4b, dosya | 4/18 | 7/18 | 4/18 | 9/18 |
| qwen3.5-4b, canlı | 4/18 | 7/18 | 4/18 | 9/18 |

Okumalar (koşudan önce yazıldı):

- **Dosya ↔ canlı, top-3:** Gemini 14 ↔ 12, 4B 7 ↔ 7 → ayırt edilemedi. Canlı araç çağrılarının hepsi dosyadakiyle aynı çıktıyı verdi (Gemini 123, 4B 143).
- **Ajan ↔ P1:** Gemini ajan ↔ ham, top-3: 14 ↔ 6, p = 0.0215 → fark, ajan lehine. Gemini ajan ↔ daraltma, top-1: 10 ↔ 15; 4B ajan ↔ ham, top-3: 7 ↔ 7; 4B ajan ↔ daraltma, top-1: 4 ↔ 9 → üçü ayırt edilemedi.
- **Dev–test** (iki resmî dosya satırı, top-3): Gemini 14 → 14, 4B 9 → 7 → ayırt edilemedi.

Okurken:

- "Ayırt edilemedi" "aynı" demek değil; 18 vakada yalnız büyük farklar görülebilir. Dört ajan ↔ P1 hücresinde çoklu karşılaştırma düzeltmesi yok.
- Gemini aynı ayarla iki koşuda 3 / 18 vakada farklı top-3 sonucu verdi; canlı top-1'in düşüklüğü (5/18) test edilmedi.
- 4B testte 18 vakanın 16'sında adım sınırına takıldı.
- Hata analizleri: [`results/p2d_error_summary.md`](results/p2d_error_summary.md) (ajan ıskaları), [`results/p1_test_error_summary.md`](results/p1_test_error_summary.md) (P1 test başarısızları). Sınırlamalar: [`results/p2_limitations.md`](results/p2_limitations.md).

## P2e: daraltma tablosuyla başlayan ajan (yeni 30 vaka)

Kaynak: [`results/p2e.md`](results/p2e.md) (komutla üretilir; yalnız toplamlar). Tek değişiklik: B kolunda ajanın ilk mesajı P1 daraltmasının tam girdisini taşır; A donmuş P2 ajanı. Aday testteki sonuçtan türediği için vakalar yeni (set `p2e`, 30 vaka, iki gecede üretildi; dev / test / heldout / pilot kullanılmadı). Ölçüt ve puanlama kodu koşulardan önce dondu. P2d sonucu değişmez.

| Satır | top-1 | top-3 |
|---|---|---|
| Gemini, A (donmuş P2 ajanı) | 17/30 | 24/30 |
| Gemini, A, 2. koşu (gürültü tabanı) | 15/30 | 23/30 |
| Gemini, B (daraltma tablosuyla başlar) | 20/30 | 28/30 |
| Gemini, P1 daraltma (bilgi) | 25/30 | 26/30 |
| qwen3.5-4b, A | 10/30 | 14/30 |
| qwen3.5-4b, B | 17/30 | 24/30 |

Okumalar (koşudan önce yazıldı):

- **Birincil (Gemini, top-1, B ↔ A): geçmedi.** 20 ↔ 17; yalnız B 8, yalnız A 5; p = 0,58. Donmuş P2 ajanı tek ajan satırı kalır.
- **Gürültü tabanı:** aynı ayarla iki A koşusu top-1'de 8 / 30 vakada ayrışıyor; B ↔ A'da ayrışan 13 vakaya yakın. Bu boyda bir fark tek koşuda gürültüden ayrılamıyor.
- **İkincil satırlar (karar vermez, çoklu karşılaştırma düzeltmesi yok):** Gemini top-3 28 ↔ 24, p = 0,22; 4B top-1 17 ↔ 10, p = 0,09; 4B top-3 24 ↔ 14, p = 0,02 (B lehine; yalnız ikincil satır).
- **P1 daraltma tek başına önde:** top-1 25 / 30; B ile 20 ↔ 25 (yalnız B 0, yalnız P1 5), p = 0,06. Daraltmanın tablosuyla başlayan ajan, daraltmanın tek çağrısını geçmedi.
- "Geçmedi" "etkisiz" demek değil; 30 vakada yalnız büyük farklar görülebilir.
- **Teknik bedel (B):** Gemini'de 9 vaka araç çağrısız cevaplandı, kırpmalı vaka 8; 4B B'de kırpmalı vaka 19, tekrarlanan çağrı 33, vaka başı süre 264 → 396 sn. Bir Gemini B koşusu günlük kota dolunca kesildi, puanlanmadı ve ertesi gün baştan koşuldu.

## P3 / P3b: daha büyük açık model (48 vaka)

Kaynak: [`results/p3.md`](results/p3.md), [`results/p3b.md`](results/p3b.md) (komutla üretilir; yalnız toplamlar). P1 hattı birebir (istem, şema, daraltma girdisi, sıcaklık 0); değişen yalnız model ve sunucunun yeri (Kaggle, iki T4 GPU). Vakalar test 18 + p2e 30 = 48. Ölçüt ve rapor kodu koşulardan önce dondu.

- **Birincil (top-1, 27B ↔ 4B, ikisi de Kaggle): geçti.** 39 ↔ 24; yalnız 27B 16, yalnız 4B 1; p = 0,0003.
- **İkincil (karar vermez):** 27B ↔ daraltma referansı, top-1 39 ↔ 31 (12 / 4), p = 0,077, ayırt edilemedi; 27B ↔ 4B, top-3 41 ↔ 38 (4 / 1), p = 0,375, ayırt edilemedi.
- **P3b (sonradan eklenen bilgi satırları; karar vermez):** top-1 3.6-27B 37, 3.8-27B 38. 3.6 ↔ 3.5 (1 / 3, p = 0,625) ve 3.8 ↔ 3.5 (3 / 4, p = 1,0) ayırt edilemedi; 3.6 ↔ daraltma referansı (9 / 3, p = 0,146) ayırt edilemedi. 3.8 ↔ daraltma referansı 38 ↔ 31 (8 / 1, p = 0,039): dört bilgi okumasından biri, düzeltmesiz, eşikte.
- Vaka başına süre (bilgi, Kaggle T4): 27B ~30 sn, 4B ~5 sn; aynı 4B dizüstü CPU'da ~73 sn.

## Sınırlamalar

- **Oyuncak ortam:** OpenTelemetry Demo ve tek kendi servisimiz, tek makine. Hatalar bilerek enjekte edildi; gerçek bir üretim ortamının çeşitliliğini temsil etmez.
- **Küçük n:** test 18, p2e 30, P3 48 vaka. Yalnız büyük farklar görülebilir; "ayırt edilemedi" "aynı" demek değildir. Her model tek koşu.
- **Hız:** Kaggle T4 süreleri bir şirket sunucusunu temsil etmez; yalnız bilgi.
- **Model nesli:** P3'te 27B, o günkü yeni nesiller kontrol edilmeden seçildi. Qwen3.6 ve Qwen3.8 sonradan P3b'de bilgi satırı olarak eklendi; fark görünmedi.
- Ayrıntılar: [`results/p1_limitations.md`](results/p1_limitations.md), [`results/p2_limitations.md`](results/p2_limitations.md).

## Canlı demo

`tools/live_demo.py` çalışan demo yığınında bir hata seçer ve uygular. 10 dk sonra Proje 2'nin donmuş ajanı (Gemini ya da yerel qwen3.5-4b) Prometheus, Jaeger ve OpenSearch'ten canlı okur. Sonra hata geri alınır ve doğrulanır, ajanın gördüğü çıktılarda sızıntı taranır. Rapor: üç aday ve kanıt yolları, araç çağrıları, sonraki adım önerisi (1. adayın canlı verisinden sabit kural tablosuyla; ajan uygulamaz), Grafana panosunun pencereye ayarlı bağlantısı ve doğru cevap (ajandan sonra). `serve` aynı akışı tek sayfalık bir web arayüzünden başlatır (yalnız `127.0.0.1`, aynı anda tek demo). Demo gösterimdir, ölçüm değil; isabeti sonuç tablolarına girmez.

Kabul koşusu (önceden yazılı ölçütler; 8 koşu): sonuç, geri alma, rapor alanları, sızıntı 0 ve beklenmeyen yeniden başlama 0 sekiz demonun hepsinde tuttu; 4B demosunda bellek yetti, arayüzden başlatılan demo uçtan uca çalıştı. İki deneme enjeksiyondan önce korumada durdu, sayılmadı (22 konteyner; uyku kilidi adı). Panel ölçütü (panoda hatanın görünmesi) hatanın kendi belirtisiyle tuttu:

| Demo | Model | Panelde görülen |
|---|---|---|
| `containerStop:recommendation` (iki koşu) | Gemini | recommendation istek hızı ~0,8 → ~0,15 /sn, frontend hata oranı 0 → ~0,10 |
| `containerPause:cart` | Gemini | cart istek hızı 1,42 → 0,20 /sn, frontend p95 35 → 2556 ms |
| `networkDelay:quote` | Gemini | quote-gateway p95 7,6 → 90,5 ms (gecikme çağıranda görünür) |
| `containerStop:recommendation` | qwen3.5-4b | recommendation istek hızı 0,85 → 0,15 /sn |
| `paymentFailure_10pct` (üç koşu) | Gemini | eşik üstünde görünmedi (aşağıda) |

Sınırlar:

1. Panodaki p95 (span metriklerinin histogramından) raporun p95'inden (izlerden, pencerenin iki yarısı) farklı olabilir. `containerPause:cart`'ta duraklatmada bekleyen istekler izlerde ~301 sn, panoda 2,6 sn.
2. Durdurma, ajan çalışıyorsa en çok ajanın süresi kadar bekler; sonra hata geri alınır.
3. `serve` açık kaldıkça makinenin uyku kilitleri tutulur.
4. `--live` ile bile bir hata panelde ~35 sn'ye kadar gecikir (ölçülen en çok 33,9 sn); yeni bir hata serisi bir gönderim geç sayılır. Ajanın başlamasından önceki son ~35 sn'deki hatalar panel penceresine girmeyebilir.
5. Düşük hacimli hatalar panelde görünmeyebilir. `paymentFailure_10pct` üç denemede panelde eşik üstünde görünmedi: ilkinde gecikme yüzünden hata pencereye girmedi; canlı demo katmanından (15 sn) sonra hata görünür oldu ama oran 0,044 < 0,05; son denemede pencerede hiç hata yoktu ve panel ölçütü bellek gürültüsüyle biçimsel olarak tuttu. Düşük hacimli (~30 istek / 10 dk) %10 hata bu demo süresinde güvenilir bir belirti üretmiyor. Bu yüzden demonun listesinden çıkarıldı; aynı hata `paymentFailure_50pct` ile seçilebilir (vaka hattında değişiklik yok).
6. Konteyner sayısı 23 değilse (collector'ın açılışta bir konteyneri kaçırması) `run` collector'ı bir kez yeniden başlatır; demo ~10 dk geç başlar.
7. Yığını elle ya da demo için `tools/otel_demo.sh up` ile açmak her açılışta adı olmayan ~66 MB'lık bir Docker volume bırakır (demonun veritabanının açılışta açtığı geçici veri; vaka hattı bunları kendisi siler, elle açılışta `docker volume ls -f dangling=true` ile görülür).

## Tekrar üretme

Kurulum CI'daki gibi (`pyproject.toml`'daki Python sürümü):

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

`--check` komutları sonuç tablolarını ve hata analizi özetlerini repodaki kayıtlardan yeniden üretip repodakilerle karşılaştırır; CI hepsini bayt aynı üretir. Snapshot, API anahtarı ve ağ gerekmez.

Snapshot seti (deneyi vakalardan yeniden koşmak ya da puanlamak için; `cases.py` onu `~/cerebrum2/snapshots/` altında arar):

```
gh release download snapshots-v1 -R erenbezek/aiops_rca      # ya da Releases sayfasından üç dosya
sha256sum -c aiops_rca_snapshots_v1.sha256
mkdir -p ~/cerebrum2/snapshots && tar -I zstd -xf aiops_rca_snapshots_v1.tar.zst -C ~/cerebrum2/snapshots
cd ~/cerebrum2/snapshots && sha256sum -c --quiet <indirme yeri>/aiops_rca_snapshots_v1_files.sha256
```

Arşiv tek parça; ileride 2 GB'ı aşarsa `.part-aa`, `.part-ab`, … parçaları `cat aiops_rca_snapshots_v1.tar.zst.part-* | tar -I zstd -xf - -C ~/cerebrum2/snapshots` ile açılır. Snapshot'larda telemetrinin makine adı (`host.name`) ve bir bağlama noktası yolu olduğu gibi durur (DECISIONS 2026-11-30); API anahtarı ve ev dizini yolu yok (yayından önce tarandı).

Sınır: bazı resmî kayıtlarda (`eval_responses/` altındaki canlı koşuların `live.json` ve `responses.jsonl` dosyaları) koşunun yapıldığı makinenin yerel mutlak yolu geçer. Bu yollar yalnız kayıttır; yeniden üretme ve `--check` komutları onları kullanmaz.

Canlı demo, demo yığınını canlı demo katmanıyla ister (span metrikleri 15 sn'de bir; vaka hattının `up`'ı bu katmanı yüklemez, katmansız açılmış yığında demo korumada durur):

```
python -m pip install -e ".[dev,demo]"
tools/otel_demo.sh up --live          # sonra en az 10 dk normal dönem
python tools/live_demo.py serve       # ya da: python tools/live_demo.py run --fault containerStop --target recommendation
tools/otel_demo.sh down
```

## Repo haritası

| Klasör | İçerik |
|---|---|
| `src/aiops_rca/` | Paket: vaka erişimi, sinyaller, yöntemler (kural, BARO, LLM, daraltma), puanlama, sonuç tablosu, hata analizi, sorgu katmanı |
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
