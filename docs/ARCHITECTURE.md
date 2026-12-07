# ARCHITECTURE

## Hedef yapı (taslak)

PROJECT.md'deki mimariye ve veri akışı kararına (DECISIONS 2026-10-14: dosya + kalıcı izleme sistemi) göre.
Kesik çizgili kutular henüz yok; klasör adları ihtiyaç doğduğunda onayla verilecek.

```mermaid
flowchart LR
    subgraph ortam["Demo ortamı (Docker Compose)"]
        otel["OpenTelemetry Demo"]
        own["Kendi Python servisim<br/>quote-gateway (shipping → quote-gateway → quote)"]
        col["OTel collector<br/>(sızıntı süzmesi: filter/sim_world,<br/>transform/scrub)"]
    end

    inj["Hata enjeksiyonu<br/>(flagd API; altyapı: tc netem (aiops-netem),<br/>docker update --cpus, stop, pause)"]
    raw[("OTLP dosyası (süzülmüş)<br/>~/cerebrum2/telemetry/filtered/")]
    rawu[("süzülmemiş kopya<br/>telemetry/raw/ (sadece --raw)")]
    mon[("Kalıcı izleme sistemi<br/>Prometheus, Jaeger, OpenSearch<br/>isimli volume, 7 gün, ≤ 40 GB")]
    cut["Snapshot kesici<br/>scenario_runner.py incidents<br/>(dosyadan, vaka penceresi;<br/>systemd birimi aiops-incidents@liste)"]
    snap[("snapshot'lar<br/>~/cerebrum2/snapshots/inc-…/<br/>— git dışı, ≤ 30 GB")]
    labels[("etiketler<br/>incidents/inc-….json — repoda")]
    ichk["tools/incident_checks.py<br/>(belirti, olay, taban sağlık;<br/>ölçüler src/aiops_rca/signals.py)"]
    fix[("CI alt kümesi<br/>tests/fixtures/snapshots/")]
    view["model_view<br/>(= snapshot klasörü: süzülmüş<br/>pencere + window.json; etiketler hariç)"]
    leak["Sızıntı testi<br/>src/aiops_rca/leakage.py"]
    ci["CI (GitHub Actions)<br/>.github/workflows/ci.yml"]
    img["İmajlar (GitHub Actions)<br/>.github/workflows/images.yml"]
    ghcr[("GHCR<br/>aiops-quote-gateway, aiops-netem<br/>— digest'le sabit")]

    base["baseline<br/>(kural: methods/rule.py;<br/>BARO: methods/baro.py;<br/>daraltma referansı: methods/narrowing.py)"]
    nar["candidate_narrowing<br/>(narrowing.py, ilk 5)"]
    inp["Girdi seviyeleri (inputs.py)<br/>ham / özet / daraltma, ≤ 5000 token;<br/>takma ad: alias.py"]
    llm["LLM (methods/llm.py, llm_client.py)<br/>small_local_model / large_api_model;<br/>onaylı istem, tam mesaj ≤ 6000"]
    agent["Proje 2 ajanı<br/>(methods/agent.py; dosya: evaluate --method agent,<br/>canlı: tools/agent_live.py)"]
    cache[("llm_cache/ — git dışı")]
    evr[("eval_responses/")]
    ev["Değerlendirme (evaluate score, scoring.py)<br/>top-1/3, kanıt, kalibrasyon"]
    tab["Sonuç tablosu<br/>(results.py → results/p1_table.md, .json;<br/>koşu listesi results/p1_runs.json)"]

    inj --> ortam
    otel --> col
    own --> col
    col --> raw
    col -.->|positive_control| rawu
    col --> mon
    raw --> cut --> snap
    snap --> ichk --> labels
    cut --> labels
    snap -.-> fix
    snap --> view
    view -->|"0 bulgu şartı"| leak
    ci -->|"pytest, ekstrasız kurulum"| leak
    fix -.->|baseline regresyonu| ci
    img -->|"main'de gönderim"| ghcr
    ghcr -->|docker pull, digest| ortam
    ghcr -->|netem imajı| inj
    view --> base
    view --> nar --> inp
    view -->|"WARN+ log, hata span'i, özet"| inp
    inp --> llm
    view --> fstore["FileStore (store_file.py)<br/>dosya okuyucusu"]
    fstore --> qry["Sorgu katmanı (query.py)<br/>list_services, metric_series, search_spans,<br/>get_trace, search_logs, service_dependencies;<br/>ortak hesap, METRIC_NAMES"]
    qry -->|"araçlar (P2b)"| agent
    llm -->|"evaluate run --method llm<br/>(duman, denemeler)"| cache
    llm -->|"evaluate run --method llm"| evr
    agent --> evr
    base -->|"evaluate run"| evr
    evr --> ev
    ev --> tab

    smoke["tools/api_smoke_test.py"] -.->|model seçimi| llm
    bench["tools/local_model_bench.sh<br/>+ bench_summary.py"] -.->|hız ölçümü, model boyutu| llm
    demo_sh["tools/otel_demo.sh<br/>fetch / up / down / config"] -->|"repo dışı klon 3.1.0,<br/>minimal mod"| otel
    extras["deploy/otel-demo/compose.extras.yaml<br/>(log 5 MB × 2, 3 port 127.0.0.1)"] -->|son compose katmanı| otel
    runner["tools/scenario_runner.py<br/>(10 dk normal + 10 dk flag, korumalar)"] -->|"flag aç/kapat (flagd-ui API)"| otel
    runner -->|"incidents (V1): kesim"| cut
    runner -->|"pencere kopyası (raw + filtered)"| c2runs[("~/cerebrum2/c2_runs/<br/>repo dışı, cevap içerir")]
    c2runs --> meas["tools/c2_measure.py<br/>(sızıntı, belirti, collector)"]
    meas -->|positive_control| leak
    rtest["tools/test_collector_rules.sh<br/>+ tests/fixtures/collector_rules/"] -.->|"kural testi (geçici collector, Docker)"| col
    c2runs -->|"window/filtered/<br/>(REPLAY_WINDOW)"| replay["tools/storage_check.py replay<br/>+ deploy/replay/ (otel-replay;<br/>collector: yalnız dosya alıcısı)"]
    replay -->|"orijinal zaman damgası,<br/>zaman sırasıyla"| rmon[("Yeniden oynatma hedefi<br/>Jaeger, Prometheus, OpenSearch<br/>otel-replay_* volume'leri, boş başlar")]
    snap --> rcase["tools/storage_check.py replay-case<br/>(vaka başına boş yığın, D3 şartları,<br/>örnek reddi 0, sonda down -v)"]
    rcase -->|"REPLAY_WINDOW = snapshot"| rmon
    rmon --> lstore["LiveStore (store_live.py)<br/>canlı okuyucu; Jaeger dilimleme,<br/>undo_jaeger_error_tag"]
    lstore --> qry
    qcmp["tools/query_compare.py<br/>run / report (LLM'siz)"] -->|"aynı çağrılar iki okuyucuda"| qry
    qcmp --> rcase
    qcmp -->|"fark türü kodla"| p2arep[("results/p2a_compare.md / .json")]
    acmp["tools/agent_compare.py<br/>(P2c; canlı ajan çağrıları dosyada yeniden,<br/>sınıf kodla, 4B ayrışma)"] -->|"kayıtlardan"| evr
    acmp --> p2ccalls[("results/p2c_dev_calls.json")]
    p2ccalls --> arep["tools/agent_report.py --report p2c_dev<br/>(sign_test; results/p2c_dev.md / .json)"]
    acmp --> p2dcalls[("results/p2d_test_calls.json")]
    p2dcalls --> drep["tools/agent_report.py --report p2d<br/>(TEST_RUNS; dev–test Fisher;<br/>results/p2d_test.md / .json, yalnız toplam)"]

    live_layer["deploy/otel-demo/compose.live.yaml<br/>+ otelcol-config-live.yml<br/>(span metrikleri 15 sn; yalnız up --live)"] -->|collector komutu| col
    page["tools/live_demo_page.html<br/>(tek sayfa)"] --> ldemo
    ldemo["tools/live_demo.py run / serve<br/>(korumalar, 23 konteyner: ensure_containers,<br/>10 dk normal, hata, 10 dk, ajan, geri alma)"] -->|"hata uygula / geri al<br/>(scenario_runner: flagd, docker, netem)"| inj
    ldemo -->|"pano yükle (API)"| graf["Grafana panosu<br/>deploy/otel-demo/grafana/aiops-demo.json"]
    graf -->|"PromQL: rate, histogram_quantile"| mon
    mon -->|"MAIN_ENDS"| lstore
    ldemo -->|"ajan (methods/agent.py, LiveStore)"| agent
    ldemo -->|"run.json, rapor, sızıntı taraması<br/>(leakage, araç çıktıları)"| druns[("demo_runs/<UTC>-demo/<br/>— git dışı")]

    classDef yok stroke-dasharray: 5 5
```

- Sızıntıya karşı iki katman var: collector'daki süzme hem dosyaya hem izleme sistemine giden veriyi temizler. Sızıntı testi ise modele verilecek görünümü (`model_view`) tarar; klasör ve dosya adları da buna dahildir.
- OTel Demo çalışıyor (minimal mod, 2026-10-18). Collector süzüyor ve dosyaya yazıyor (C1, 2026-10-20); 15 gerçek senaryoyla doğrulandı (C2, 2026-10-24). İzleme sistemi kalıcı (depolama kartı, 2026-10-25): isimli volume'ler (`down` silmez), Jaeger diske (badger), saklama 7 gün (Prometheus ayrıca 2GB, OpenSearch ISM), volume toplamı ≤ 40 GB koşucu korumasında; canlı = dosya doğrulandı (D2).
- Yeniden oynatma (depolama D3, 2026-10-25) iki C2 penceresinde sınandı: izler, loglar ve metrikler canlı demodan ayrı, boş bir izleme sistemine kayıpsız gitti; Prometheus eski zamanlı örnekleri kabul ediyor ve diske yazdıktan sonra da sorgulanabiliyor. Proje 2'de `mon` vakaları tutmaz (~7 gün); ajanın canlı araçları vakaların snapshot'larından bu yolla doldurulan sisteme bakar (DECISIONS 2026-10-25).
- P2a (2026-11-10/12): ajanın araçlarının üzerine kurulacağı sorgu katmanı depolamadan bağımsız; okuyucu yalnız ham kayıt verir, hesap ortak kodda (DECISIONS 2026-11-09 "aynı tanım"). Canlı taraf vaka başına boş yığına oynatılır. Dosya ↔ canlı karşılaştırması (pilot 25, dev 18): çağrıların hepsi eşit, yalnız Jaeger'in sıfır süreli span'e 1 ns eklemesi kalıyor (DECISIONS 2026-11-11); Jaeger'in `error="true"` → hata çevirisi okuyucuda geri alınıyor (DECISIONS 2026-11-12). Rapor `results/p2a_compare.md`.
- Vaka üretimi V1 (2026-10-25/26): `scenario_runner.py incidents` bir listedeki vakaları uçtan uca üretir (enjekte et → kaydet → temizle → snapshot + etiket → kontroller). Pilot gece 13/13 geçerli, sızıntı 0, ~27,4 dk/vaka. `inj` hâlâ kesik çizgili: flag dışı enjeksiyonlar V2'de.
- Canlı demo (2026-11-27): ana yığında (`mon`, yeniden oynatma değil) bir hata uygulanır, 10 dk sonra donmuş P2 ajanı aynı `LiveStore`'la `MAIN_ENDS` uçlarından okur; sonraki adım ajanın 1. adayının canlı satırından kural tablosuyla (`NEXT_STEPS`), model çağrısı yok. Ajan yalnız önerir. Demo yığını `up --live` ile açılır (span metrikleri 15 sn'de bir); vaka hattının `up`'ı bu katmanı yüklemez, birleşik ayarı değişmez. Konteyner sayısı 23 değilse demo collector'ı bir kez yeniden başlatır ve 10 dk normal dönemi baştan bekler.
- Sızıntı testi gerçek veride sınandı (C2 `positive_control`: her senaryoda raw'da bulgu, filtered temiz). Senaryo koşucusu (`scenario_runner.py`) vaka üretiminin temeli; `inj` kesik çizgili, çünkü flag dışı enjeksiyonlar (tc netem, CPU/bellek, kill) yok.

## Dosyalar

| Dosya | Görev |
|---|---|
| `README.md` | Repo tanıtımı: İngilizce özet, amaç, durum, akış şeması (bu dosyadaki diyagramın kopyası, makineye özel üç yol genel adlarla), P1 test tablosu (`results/p1_table.md` 1. bölümünden 12 satır × 4 sütun), tekrar üretme komutları, repo haritası, belgeler |
| `.gitignore` | Önbellek, gizli bilgi ve büyük veriyi git dışında tutar |
| `.gitattributes` | Satır sonlarını sabitler: metin dosyaları LF, `.bat`/`.cmd` CRLF |
| `.editorconfig` | Editörlerin yeni dosyaları LF, UTF-8 ve sonda boş satırla kaydetmesi |
| `.vscode/settings.json` | VS Code'da yeni dosyalar LF (`files.eol`) |
| `.github/workflows/ci.yml` | CI: PR'da ve main'e push'ta testler; ekstrasız kurulumun sadece `aiops_rca` eklediği ve sızıntı CLI'ının kurulu kopyadan temiz dosyada 0 döndüğü kontrolü |
| `.github/workflows/images.yml` | İmajlar: PR'da `build` (quote-gateway ve netem derlenir; `pip freeze` = `requirements.txt`, `tc -V`), main'de `publish` (aynı adımlar, GHCR'a `sha-<commit>` etiketiyle gönderir, digest'leri yazar); üçüncü taraf eylem yok |
| `pyproject.toml` | Python paket tanımı: `aiops_rca`, `src/` düzeni, Python ≥ 3.12, çalışma zamanı bağımlılığı yok, `[dev]` = `pytest==9.1.1` |
| `src/aiops_rca/__init__.py` | Paket işareti (boş) |
| `src/aiops_rca/leakage.py` | Sızıntı testi: `model_view` klasöründe cevabı ele veren izleri arar; CLI `python -m aiops_rca.leakage <klasör>`, çıkış kodu 0/1/2 |
| `src/aiops_rca/signals.py` | Vaka sinyalleri (`tools/`'tan taşındı, P1a): pencere, dosya okuma, servis satırları, sinyaller ve güç, basit kural (`rule_check`), işlem ve çağıran satırları; `trial_summary`, `c2_measure`, `incident_checks` bu adları buradan içe aktarır |
| `src/aiops_rca/cases.py` | Vaka erişimi: `load_cases()` (yönteme yalnız `incident_id`, `view`, `alarm_ns`), `load_labels()` (puanlama için); `test` yalnız `final_test`, `heldout` hiç |
| `src/aiops_rca/answer.py` | Cevap şeması ve doğrulayıcı (tam 3 aday, güven, kanıt yolu, gerekçe, `unsure`) |
| `src/aiops_rca/call_graph.py` | Snapshot izlerinden servisler arası çağrı kenarları |
| `src/aiops_rca/query.py` | P2a sorgu katmanı: altı sorgu fonksiyonu (`list_services`, `metric_series`, `search_spans`, `get_trace`, `search_logs`, `service_dependencies`), ortak hesap, okuyucu arayüzü (`Store`), ad tablosu `METRIC_NAMES`; depolamadan bağımsız |
| `src/aiops_rca/store_file.py` | Dosya okuyucusu `FileStore`: vakanın `model_view` snapshot'ından ham kayıt (sinyal başına bir kez okur, bellekte tutar) |
| `src/aiops_rca/store_live.py` | Canlı okuyucu `LiveStore`: yeniden oynatma yığınındaki Jaeger v3 (servis × dilim, derinlikte bölme, tekrar ayıklama), OpenSearch (zaman dilimi, 10.000'de bölme) ve Prometheus'tan (ham örnek) ham kayıt; `http`, `rfc3339`, `jaeger_raw_slice`, `REPLAY_ENDS` (`storage_check.py` buradan alır); `MAIN_ENDS` ana yığının uçları (canlı demo) |
| `src/aiops_rca/agent_tools.py` | P2b ajan araçları: altı aracın modele görünen tanımları (`TOOLS`), `run_tool` (parametre çevirisi ve doğrulama, P2a sorgusu, metin biçimi, tek token sınırı + tek işaret; hesap `query.py`'de). P2c-0: zaman uçları isteğe bağlı (verilmeyen uç pencerenin ucu; `metric_series`'te alarma hizalı tam kovalar), servissiz `metric_series` servis başına `query.metric_series` ile tek tablo |
| `src/aiops_rca/scoring.py` | Puanlama: ad eşleme (takma adlı koşuda önce gerçek ada çeviri), top-1/top-3, kanıt geçerliliği, etiket yoluyla örtüşme, Brier, seçici doğruluk, kapsama, sorulmayan girdi (boş, bütçe aşımı), cevapsız satır, set özeti |
| `src/aiops_rca/methods/rule.py` | Kural baseline (`rule_baseline`): `signals.rule_check` ilk 3'ü şemadaki cevaba |
| `src/aiops_rca/methods/baro.py` | BARO baseline: `baro_table` (10 sn ızgara, konteyner ve iz sütunları), `baro_rank` (RCAEval 1.9.0 `main.py` ön adımları + `baro`, saf Python), `baro_baseline` (CLI `--method baro`) |
| `src/aiops_rca/runs.py` | Koşu kaydı: `run.json`, `responses.jsonl` (koşu klasörü `<UTC>-<yöntem>/`) |
| `src/aiops_rca/evaluate.py` | CLI `python -m aiops_rca.evaluate run` / `score`: yöntemi vakalarda koşar ve kaydeder (`--cases` süzgeci; `--method llm --model --level [--alias]`) / kayıtlardan puanlar, `scores.json` ve set tablosu; `--method agent --model` (P2b, dosya modu: satır + `turns.jsonl` + `tool_outputs/`) |
| `src/aiops_rca/methods/llm.py` | LLM yöntemi (P1c): onaylı istem, girdi seviyesi (gerçek ya da takma ad), boş ve bütçeyi aşan girdiyi sormama, tam mesajın yerel sayımı, `llm_client.chat` ile sorma (içerik gelmezse `no_answer`); GGUF SHA256 kontrolü, `run.json` ayarları |
| `src/aiops_rca/methods/agent.py` | P2b ajan döngüsü (`agent_method`, `run_case`): istem (P1'in sistem istemi, kök tanımı ve cevap talimatı birebir; araç tanımları `TOOLS`'tan), katı JSON eylem şeması (`ACTION_FORMAT`), en çok 8 araç + cevap turu (P1 cevap şeması), 6K bütçe ve kırpma (`fit_history`), bitiş nedenleri (`store_error` dahil), tur kaydı |
| `src/aiops_rca/llm_client.py` | LLM çağrı katmanı (P1c): beş model (`MODELS`), cevap şemasının strict biçimi, istek, taşıma hatasında tek yeniden deneme, şema kontrolü (şema dışı ve sınıra takılan yeniden sorulmaz), token ve süre; Groq aralığı (`Pacer`), yerel llama.cpp sunucusu (`LocalServer`) |
| `src/aiops_rca/inputs.py` | Girdi seviyeleri (P1c): özet (`summary_input`; `trial_summary.build`'in taşınmış hali `summary_table`) ham (`raw_input`: pencerenin WARN+ log ve hata span'i satırları, ≤ 5000 token, baştan kesme + işaret; boş girdi işareti) ve daraltma (`narrowed_input`: ilk 5 aday ada göre, özet satırı + işlemler + çağıranlar + en sık 3 log, adaylar arası kenarlar). Token sayımı dışarıdan verilir |
| `src/aiops_rca/methods/narrowing.py` | Daraltma referansı (`narrowing_baseline`, CLI `--method narrowing`, P1e): daraltma sırasının ilk 3'ü kural biçiminde (güven yok, kenarsız yol); modelsiz referans satırı |
| `src/aiops_rca/results.py` | P1 sonuç tablosu (P1e; CLI `python -m aiops_rca.results [--check]`): koşu listesindeki `scores.json` vaka satırlarından gruplu ölçüler (tümü / demo / kendi), dev–test okuması (Fisher), 9B okuması; satır–kayıt denetimi; `results/p1_table.md` ve `.json` |
| `src/aiops_rca/error_analysis.py` | Dev hata analizi (P1e; CLI `python -m aiops_rca.error_analysis select\|dossier\|sample\|summary`): kapsamdaki satırlar (a1 4B / gpt-oss / Gemini, geçerli cevap, top-1 ıskalama) ve otomatik türler, T3 (kodla), çalışma dosyaları (girdi yeniden üretilir, sha kayıtla aynı olmalı; repo dışına), doğrulama örneklemi (tohum 20261104), özet (`summary`: tuzak sayımları, görünürlüğe göre T3, ad eşlenmemesi sayımı dev/test, Eren doğrulamasının okuması → `results/p1_error_summary.md` / `.json`) P2d: `--set test` (P1 test başarısızları; `set_labels`, `FILES`, `QUESTIONS_SHA256`; dev çıktıları aynı); 2. tur (`eren_check_2`: 1. tur yeniden etiketleme okursa örneklem dışı satırların tümü; `sample` onları da listeler). |
| `src/aiops_rca/narrowing.py` | Aday daraltma (`candidate_narrowing`, P1c): kural puanı, derin servislerin öne alınması (DECISIONS 2026-10-31), ilk K = 5 aday ve aralarındaki çağrı kenarları |
| `src/aiops_rca/alias.py` | Takma ad (P1c): eşleme (`ALIASES`) ve mesaj kuralları (`tools/trial_alias.py`'den taşındı, betik içe aktarır); üç seviyenin takma adlı girdisi gerçek girdinin üzerine (yalnız ad ve metindeki tanımlayıcılar değişir, sıra gerçek adların sırası; hamda aynı satırlar, aşarsa sondan eksiltme) ve kontrolü (tutmazsa girdi üretilmez) |
| `eval_responses/` | Resmî koşuların kayıtları (repoda) |
| `results/p1_runs.json`, `results/p1_table.md`, `results/p1_table.json` | Sonuç tablosunun resmî koşu listesi (satır → dev / test koşu klasörü) / komutla üretilen tablo (CI bayt aynı yeniden üretir) |
| `results/p1_error_labels.json`, `results/p1_error_summary.md`, `results/p1_error_summary.json` | Dev hata analizinin donmuş soruları ve 29 satırın etiketleri (örneklemde `eren_check`) / `error_analysis summary` ile üretilen özet (CI bayt aynı yeniden üretir) |
| `results/p1_test_error_labels.json`, `results/p1_test_error_summary.md`, `.json` | P2d: P1 test başarısızlarının etiketleri (54 satır, dev'in donmuş soruları; 1. ve 2. tur `eren_check`) ve özeti (`error_analysis summary --set test`; CI bayt aynı) |
| `results/p1_limitations.md` | P1 sonuçlarının sınırlamaları (elle yazılır; maddeler kayıtlardan, her birinde sayı, okumaya etkisi ve kaynak) |
| `results/p2_limitations.md` | P2 sonuçlarının sınırlamaları (elle yazılır; P1 biçiminde: her maddede sayı, okumaya etkisi ve kaynak; test vakası kimliği yok) |
| `results/p2a_compare.md`, `results/p2a_compare.json` | P2a dosya ↔ canlı karşılaştırmasının raporu (`query_compare.py report`; snapshot'ları okuduğu için CI'da yeniden üretilmez): çağrı sayıları, kodla sınıflanmış fark türleri, ham kayıt farkları, exemplar reddi, süre, Jaeger tepesi, vaka tablosu |
| `results/p2b_pilot.md`, `results/p2b_pilot.json` | P2b pilot dumanı raporu (`tools/agent_report.py`): koşu ve vaka başına bitiş, adım, istek, token, süre, kırpma, tekrar, araç hatası; 4B ve bütçe kuralı; pilot isabeti yalnız bilgi |
| `results/p2c_dev.md`, `results/p2c_dev.json` | P2c dev raporu (`tools/agent_report.py --report p2c_dev`; dev koşularından sonra): koşular, dosya ↔ canlı üç katman, ajan ↔ P1 iki hücre, öteki ölçüler yalnız sayı |
| `results/p2c_dev_calls.json` | P2c çağrı düzeyi karşılaştırmanın çıktısı (`tools/agent_compare.py`; tokenizer ve snapshot ister, CI'da yeniden üretilmez) |
| `results/p2c_error_labels.json`, `results/p2c_error_summary.md`, `.json` | P2 hata analizi etiketleri (soru metni + sha256; 23 satır, örneklemdeki 10'unda `eren_check`) ve özeti (`tools/agent_error_analysis.py summary`; CI bayt aynı yeniden üretir) |
| `results/p2d_test.md`, `results/p2d_test.json` | P2d test raporu (`tools/agent_report.py --report p2d`; resmî sonuç): beş test koşusu, dosya ↔ canlı üç katman, ajan ↔ P1 dört hücre, dev–test Fisher, sonuç tablosu dev ve test yan yana; yalnız toplam, vaka kimliği yok (CI bayt aynı) |
| `results/p2d_test_calls.json` | P2d çağrı düzeyi karşılaştırmanın çıktısı (`tools/agent_compare.py --final-test`; tokenizer ve snapshot ister, CI'da yeniden üretilmez) |
| `results/p2d_error_labels.json`, `results/p2d_error_summary.md`, `.json` | P2d ajan test ıskalarının etiketleri (22 satır, P2 soruları; 1. ve 2. tur `eren_check`, okuma düzeltmesi notları) ve özeti (`agent_error_analysis.py summary --set test`; CI bayt aynı) |
| `results/p2c0_pilot.md`, `results/p2c0_pilot.json` | P2c-0 pilot tasarım turu raporu (`tools/agent_report.py --report p2c0`): eski (P2b) ve yeni pilot yan yana (Gemini dosya, 4B dosya, Gemini canlı), servissiz `metric_series` çağrıları, iki kural yeni koşulara; isabet iyimser, karara girmez |
| `tests/test_error_analysis.py` | Hata analizi seçimi: T3 kuralı, satır türleri, dev'de 29 satır ve otomatik türler, örneklem tohumu, `direct` hesabı, etiket dosyası tutarlılığı, özet (ad anahtarı, ad eşlenmemesi planlamanın sayılarıyla, toplamlar, doğrulama okuması, etiket dosyasındaki `eren_check`, özet dosyalarının bayt aynı yeniden üretimi) P2d: `--set test` sahte test koşularıyla, donmuş soru denetimi, heldout reddi; gerçek test etiketlerinde 1. ve 2. tur `eren_check`, 2. tur okuması, test özetinin bayt aynı yeniden üretimi. |
| `tests/test_results.py` | Sonuç tablosu: Fisher (bilinen değerler, karardaki eşikler), 9B okuması, satır denetimi, dev grupları 11/7, repodaki tablonun kayıtlardan bayt aynı yeniden üretilmesi |
| `tests/test_evaluate.py` | CLI uçtan uca (sahte snapshot): kural koşusu, şema, iki koşu aynı, puanlama, `test`/`heldout` reddi, BARO ve daraltma referansı koşuları |
| `tests/test_baro.py` | BARO tablosu (ve portu) birim testleri, sentetik verilerle |
| `tests/test_llm_client.py` | LLM katmanı birim testleri, sahte sunucuyla (`127.0.0.1`, ağ ve anahtar yok): model ayarları, şema dönüşümü, şema dışı kaydı, yeniden deneme, token ve süre, Groq aralığı, anahtar okuma; imaj digest'i ve GGUF SHA256'larının LOCAL_MODEL_BENCH.md ile aynılığı |
| `tests/test_llm_method.py` | LLM yöntemi uçtan uca, sahte llama-server ile: onaylı istemin sha'sı, mesaj yapısı, kayıt ve ayar alanları, boş ve bütçeyi aşan girdi sorulmaz, `length` şema dışı, takma adlı girdi ve puanlamada çeviri, API'de yerel sayım ve Groq aralığı, GGUF uyuşmazlığı, CLI seçenekleri, `--cases` |
| `tests/test_inputs.py`, `tests/fixtures/summary_expected.json`, `tests/fixtures/narrowed_expected.json` | Girdi seviyeleri birim testleri (sahte tokenizer): ham satır biçimi, pencere, seçim, sıra, kesme, boş girdi; daraltma biçimi / CI örneklerinde eski `trial_summary.build`'in özet metinleri (taşınan kod aynısını üretmeli) / CI örneklerinde daraltma girdisinin beklenen metni |
| `tests/test_narrowing.py`, `tests/fixtures/narrowing_expected.json` | Daraltma birim testleri (puan, öne alma, gruplar, K, dışlamalar, puanı 0 olanlarda güç sırası) / CI örneklerinde beklenen daraltma çıktısı |
| `tests/test_query.py` | Sorgu katmanı: CI örneklerinde P1 ölçüleriyle eşitlik (`signals.service_rows`, `call_graph.service_edges`, ad kümeleri), kurallar sahte veriyle, üst küme dönen okuyucuda aynı sonuç |
| `tests/test_store_live.py` | Canlı okuyucu, sahte arka uçlarla (`FakeBackends`, `127.0.0.1`): ham kayıtlar ve altı sorgu dosyayla aynı, dilim bölmeleri, aralık uçları, ayrıştırma; `storage_check.compare_interval` çıktısı değişiklik öncesi koddan kaydedilen değerle aynı; örnek reddi şartı |
| `tests/test_query_compare.py` | Karşılaştırma: çağrı listesinin bileşimi ve belirlenimliliği, aynı veride hepsi eşit, kasıtlı eksikte yalnız ilgili çağrılar farklı, fark dökümü, türlerin kodla sınıflanması |
| `tests/test_agent_tools.py` | Ajan araçları: tanımlar, biçim, token sınırı (toplamsal olmayan sayaçlarla azaltma ve artırma), doğrulama hataları, varsayılan aralık ve kova hizası, servissiz `metric_series`, dosya = canlı metin, sızıntı taraması |
| `tests/test_agent_live.py` | `agent_live.py` sahte yığınla: tek model kaydı, iki model sırası, OOM'da yalnız bozulan modelin yeniden koşusu, iki kez bozulunca "oynatılamadı", oynatma hatası, volume kalırsa satır yok, model reddi; her oynatmadan önce sunucunun yeniden açılıp sonra kapanması, `server_started_utc` / `llm_mem_mib`, takas < 2 GB'ta hiçbir vakaya başlanmaması P2d: `--final-test` set seçimi, kayıtta set. |
| `tests/test_agent_compare.py` | `agent_compare.py`: sınıflama (bilinen tür yalnız `zero_duration`, `error_tag` açıklanamayan), dönüşüm sırası, 4B ayrışma denetimi, kayıt okuma P2d: `--final-test` set seçimi. |
| `tests/test_agent_report_dev.py` | `p2c_dev` raporu: işaret testi değerleri ve kararın eşikleri, eşleştirme yönü, sağlayıcıya göre bekleme, sahte dev koşularıyla rapor P2d: sahte test koşularıyla `p2d` raporu, JSON / md'de vaka kimliği yok, dev–test gücü, boş `TEST_RUNS`. |
| `tests/test_agent_error_analysis.py` | P2 hata analizi: soru metni DECISIONS'la aynı, telemetri türü, kodla tuzaklar, seçim, özet denetimleri; gerçek kayıtlarla etiket dosyasındaki `eren_check` (tohumlu örneklem, okuma) ve özet dosyalarının bayt aynı yeniden üretimi P2d: `--set test` sahte test kayıtlarıyla, boş `TEST_RUNS`. |
| `tests/test_agent.py` | Ajan döngüsü sahte llama sunucusuyla: araç ve cevap turları, adım sınırı, kırpma, bütçe, şema dışı eylem / cevap, geçersiz parametre, altyapı hatası, cevapsız, istek biçimleri, P1 metni, kayıt dosyaları, `evaluate score` |
| `tests/test_alias.py`, `tests/fixtures/alias_summary_expected.json` | Takma ad birim testleri: betiğin paket kurallarını kullanması, eşlemenin GLOSSARY ile aynılığı, CI örneklerinde üç seviye (yalnız adlar değişir, gerçek ad kalmaz), ham satır sırası ve kesmeden önce çevirme, sondan eksiltme, bozuk kopyaların yakalanması / CI örneklerinde eski `trial_alias`'ın (+ onaylı iki ad) takma adlı özet metinleri |
| `tests/fixtures/snapshots/` | CI örnekleri: 4 pilot vakanın kırpılmış görünümü (≤ 5 MB; üretici repo dışı `p1a_fixtures.py`) |
| `tests/fixtures/rule_expected.json`, `tests/test_rule_fixtures.py` | Örneklerde kural baseline'ın beklenen çıktısı ve sinyal güçleri; CI aynısını üretir |
| `tests/fixtures/baro_expected.json` | Örneklerde BARO'nun beklenen çıktısı; `tests/test_baro.py` CI'da aynısını üretir |
| `tests/test_cases.py`, `tests/test_answer.py`, `tests/test_scoring.py` | Erişim korumaları, şema ve puanlama birim testleri (sahte verilerle) |
| `tests/test_leakage.py` | Sızıntı testinin testleri (kart ölçütleri, kural biçimleri, girdi hataları) |
| `tests/fixtures/leakage/` | Sahte OTLP JSON dosyaları: `leak_*.jsonl` (OTEL_DEMO.md sızıntı tablosu), `clean_*.jsonl` (temiz, yanlış alarm adayları) |
| `docs/PROJECT.md` | Ne, neden, bitti ölçütü, kapsam dışı, şu an |
| `docs/ARCHITECTURE.md` | Bu dosya: yapı diyagramı ve dosya tablosu |
| `docs/GLOSSARY.md` | Onaylı isimler |
| `docs/DECISIONS.md` | Kararlar ve nedenleri |
| `docs/HANDOFF.md` | Oturumlar arası notlar |
| `docs/OTEL_DEMO.md` | OpenTelemetry Demo 3.1.0 keşif notları |
| `docs/INCIDENT_CATALOG.md` | Enjekte edilecek hatalar, doğru cevap kuralı, beklenen belirti ve yayılım yolları |
| `tools/api_smoke_test.py` | Aday API modellerinin teknik uygunluk testi (basit cevap, tool calling, uzun girdi) |
| `tools/otel_demo.sh` | OTel Demo 3.1.0'ı repo dışına (`~/cerebrum2/otel-demo`) klonlar ve doğrular (`fetch`); minimal modda başlatır, durdurur, birleşik compose ayarını basar (`up`, `down`, `config`); `up` sonunda OpenSearch ISM saklama kuralını yükler; `--raw` süzülmemiş kopya, `--live` canlı demo katmanı (ikisi birlikte olmaz) |
| `deploy/otel-demo/compose.extras.yaml` | Demonun boş `compose.extras.yaml`'ının yerine en son yüklenen katmanımız: log sınırı, sadece 3 host portu (`127.0.0.1`), flag dosyası ve telemetri klasörü bağlamaları, collector kullanıcısı, izleme sisteminin isimli volume'leri ve Jaeger katmanı, Prometheus boyut sınırı (2GB), Jaeger bellek sınırı (2000M), product-catalog bellek sınırı (64M; canlı demo 2. madde) |
| `deploy/otel-demo/compose.live.yaml` | Canlı demo katmanı: collector komutuna `otelcol-config-live.yml`'ı ekler; yalnız `otel_demo.sh up --live` / `config --live`, `--raw` ile birlikte kullanılmaz |
| `deploy/otel-demo/otelcol-config-live.yml` | Collector'ın canlı demo ayarı: `span_metrics` gönderim aralığı 15 sn (varsayılan 60 sn) |
| `deploy/otel-demo/grafana/aiops-demo.json` | Canlı demo Grafana panosu (uid `aiops-demo`): istek hızı, hata oranı, p95, konteyner CPU, bellek; servis seçici |
| `tools/live_demo.py` | Canlı demo: `list` (kabul listesi; `DEMO_EXCLUDED` dışarıda), `run` (korumalar, `--live` katmanı, kilit, pano yükleme, `ensure_containers`, taban, hata, 10 dk, ajan, geri alma ve doğrulama, yeniden başlama / OOM, sızıntı taraması, `NEXT_STEPS`, rapor `demo_runs/<UTC>-demo/`), `serve` (FastAPI, `127.0.0.1:8765`, belirteçli başlat / durdur, ilerleme, rapor) |
| `tools/live_demo_page.html` | `serve`'ün tek sayfası: hata ve model seçimi, adım ilerlemesi, rapor; dış kaynak yok |
| `tests/test_live_demo.py` | `live_demo.py run` sahte dünyayla (Docker, Prometheus, flagd, saat, ajan taklitli): akış, korumalar (`--live` katmanı dahil), geri alma, durdurma, kilit, `NEXT_STEPS`, collector yeniden başlatma; vaka hattının `up`'ının katmanı kullanmadığı |
| `tests/test_live_demo_serve.py` | `serve` uçları (FastAPI test istemcisi ve alt süreç): belirteç, Host denetimi, tek demo, durdurma, sayfa |
| `deploy/otel-demo/otelcol-config-extras.yml` | Collector katmanımız: süzme (`filter/sim_world`, `transform/scrub`), OpenSearch uyumu (`transform/backend_compat`) ve dosya çıkışı (`filtered/`), upstream pipeline listeleri korunarak |
| `deploy/otel-demo/otelcol-config-raw.yml` | Süzülmemiş paralel pipeline'lar (`raw/`), sadece `--raw` ile |
| `deploy/otel-demo/compose.raw.yaml` | Collector komutuna `otelcol-config-raw.yml`'ı ekleyen compose katmanı, sadece `--raw` ile |
| `tools/check_collector_pipelines.py` | Upstream ile bizim birleşik collector ayarını (`print-config` JSON) karşılaştırır: eksik receiver/processor/exporter ya da bozuk processor sırası → çıkış 1 |
| `tools/local_model_bench.sh` | Lokal model hız ölçümü: `matrix` (model × iş parçacığı tablosu, turlar halinde), `sustained` (30 dk bütçe döngüsü); llama.cpp sabit imajda, 10 sn izleme, priz kopmasında bekle-tekrarla, `--resume`; ham çıktılar `~/cerebrum2/bench_runs/` |
| `tools/bench_summary.py` | `local_model_bench.sh` koşularından özet: geçerli hücreleri birleştirir, soğuk/ısınmış bütçe, GEÇER/KALIR |
| `docs/LOCAL_MODEL_BENCH.md` | Lokal model hız ölçümünün kurulumu, yöntemi ve sonuç tablosu |
| `tools/scenario_runner.py` | Senaryo koşucusu: korumalar (priz, şarj 80, sıcaklık, disk, izleme volume'leri ≤ 40 GB, snapshot'lar ≤ 30 GB, güç profili, GNOME + systemd uyku engeli; liste başında boş swap ≥ 2 GB ve izleme tahmini < 40 GB); `run` (C2: `up --raw`, 10 dk normal + 10 dk flag, pencere kopyası `~/cerebrum2/c2_runs/`); `incidents` (V1 vaka üretimi: collector yeniden başlatma, ısınma, taban sağlık, enjeksiyon, anonim volume silme, snapshot kesimi `~/cerebrum2/snapshots/`, kontroller, etiket `incidents/`) |
| `tools/c2_measure.py` | C2 ölçümü: koşu klasöründen sızıntı (`positive_control`), belirti gücü (raw/filtered), yeniden yazımlar, basit kural, collector sayaçları; `measure.json`, `samples/` |
| `tools/test_collector_rules.sh` | Collector kural testi: geçici collector'a ayarımız + fixture kayıtları; kapsam, tam ayarda çıktı temiz, kural başına `delete`/`alone` (kasıtlı kırmızı). Docker ister, CI'da koşmaz |
| `tests/fixtures/collector_rules/` | Kural testi girdisi: C2 raw verisinden tek kayıtlık örnekler ve temiz kontroller (`traces/metrics/logs.jsonl`), kural listesi `rules.tsv` |
| `tools/gen_leakage_fixtures.py` | `tests/fixtures/leakage/` sahte dosyalarını üretir; dosyalar elle değil bu betikle değiştirilir |
| `tools/storage_check.py` | Depolama kartı ölçümleri: `watch` (demoyu açar, izleme sistemi ve collector'ın kaybı, büyümesi ve belleği; çıktı `~/cerebrum2/storage_runs/`), `compare` (canlı = dosya: Jaeger, OpenSearch, Prometheus ↔ `telemetry/filtered/`), `replay` (C2 pencerelerini `deploy/replay/` yığınına yeniden oynatır; gönderilen = dosya, karşılaştırma, Prometheus bloğu, ölçütler); `replay-case <snapshot> [--keep-up]` (P2a: tek pilot / dev vakası boş yığına, D3 şartları + örnek reddi 0 + yığının kendi telemetrisi yok + duman, sonda `down -v`) |
| `tools/query_compare.py` | P2a dosya ↔ canlı karşılaştırması (LLM'siz): `call_list` (onaylı çağrı listesi), `run` (vaka başına `replay_case`, aynı çağrılar iki okuyucuda, ham kayıt, sızıntı taraması, OOM kuralı, `down -v`; kayıt `~/cerebrum2/p2a_compare/`), `report` (fark türü kodla: Jaeger dönüşümleri dosyaya uygulanıp yeniden koşulur → `results/p2a_compare.md`, `.json`) |
| `tools/agent_live.py` | P2b ajanın canlı modu: vaka başına `replay_case` → ajan `LiveStore` ile → OOM / yeniden başlama denetimi (P2a kuralı, bir kez baştan) → `down -v`; kayıt dosya moduyla aynı (`evaluate.append_agent_case`) + `live.json`. P2c: `--model a,b` ile bir oynatmada birden çok model (sırayla, tek tokenizer sunucusu, model başına konteyner denetimi; kısmı bozulan model ikinci oynatmada). P2c canlı kararı (DECISIONS 2026-11-15): başta boş takas ≥ 2 GB (`scenario_runner.MIN_SWAP_FREE_START_GB`), yoksa çıkış 2; yerel sunucu her oynatma denemesinden önce yeniden açılır, `down -v`'den sonra kapanır (istem önbelleği boş başlar); `live.json` denemelerine `server_started_utc`, `llm_mem_mib` {start, end} P2d: `--final-test` yalnız test vakaları. |
| `tools/agent_compare.py` | P2c çağrı düzeyi dosya ↔ canlı karşılaştırması (kayıtlardan): canlı her araç çağrısı `FileStore`'da yeniden yapılır, metin bayt bayt; sınıf `same` / `zero_duration` / `unexplained` (`error_tag` yalnız tanı); `--file` ile 4B "çıktı aynı, model ayrıştı" denetimi → `results/p2c_dev_calls.json` P2d: `--final-test` yalnız test vakaları (`results/p2d_test_calls.json`). |
| `tools/agent_error_analysis.py` | P2 hata analizi: `select` (dev resmî dosya koşularında top-1 ıskalayanlar, kodla 8 tuzak), `dossier` (okuma dosyaları), `sample` (tohumlu 10 satır), `summary` (`results/p2c_error_summary.*`); soru metni DECISIONS'tan aynen, sha256 P2d: `--set test` (`TEST_RUNS`; `results/p2d_error_*`). |
| `tools/agent_report.py` | Pilot ve dev raporları (`REPORTS`, `--report p2b|p2c0|p2c_dev`): `eval_responses/`'teki koşulardan `results/p2b_pilot.*`, `results/p2c0_pilot.*`, `results/p2c_dev.*` (`--check`: CI bayt aynı); 4B ve bütçe kuralları; `p2c_dev`'de dosya ↔ canlı üç katman ve ajan ↔ P1 iki hücre (`sign_test`), yeniden deneme beklemesi ayrı sütun P2d: `--report p2d` (`TEST_RUNS`, `TEST_INTERRUPTED`; `results/p2d_test.*`, yalnız toplam, dev–test Fisher; koşular girene kadar hata verir). P3: `--report p3` (`P3_RUNS`; 27B ↔ Kaggle 4B top-1, `results/p3.*`, yalnız toplam; koşulardan önce dondu). P3b: `--report p3b` (`P3B_RUNS` + `P3_RUNS`'tan üç satır; dört top-1 bilgi okuması, `length`; `results/p3b.*`; koşu denetimi `_P3B_LLM` ile). |
| `deploy/otel-demo/jaeger-config-extras.yml` | Jaeger katmanımız: izler diske (badger, `jaeger-data` volume'ü `/tmp`'de), 7 gün saklama |
| `deploy/replay/compose.yaml` | Yeniden oynatma yığını (`otel-replay`): Jaeger, Prometheus, OpenSearch upstream tanımından `extends` ile (portlar 127.0.0.1, ayrı volume'ler), tek alıcısı dosya olan collector (`REPLAY_WINDOW`, sayaçlar 127.0.0.1:18888) |
| `deploy/replay/otelcol-replay.yml` | Yeniden oynatma collector'ı: `otlpjsonfile` alıcıları, `transform/backend_compat` ve upstream exporter kopyaları; izinli farklar `block_on_overflow` ve Jaeger paketi 2048 span |
| `tests/test_replay_config.py` | `otelcol-replay.yml`'daki kopyalar kaynaklarıyla aynı mı (`REPLAY_ONLY` dışında), alıcılar yalnız dosya mı; oynatma Jaeger'inin bellek ayarı demo yığınıyla aynı mı (2500M + `GOMEMLIMIT`); upstream klonu yoksa (CI) exporter testi atlanır |
| `tools/p3_kaggle.sh` | P3 Kaggle betiği (GPU T4 × 2, her oturumda tek model): `setup` (repo commit, llama.cpp b11723 CUDA derlemesi, `snapshots-v1` indirme ve yalnız P3 vakalarının açılıp sha256 doğrulaması), `model` (HF sabit commit + sha256), `serve` (llama-server, katmanların hepsi GPU'da denetimi, `server.json`), `run` (`evaluate run --server`), `pack` (koşu tar'ı + sha256), `stop`. P3b modelleri (`qwen3.6-27b`, `qwen3.8-27b`) de aynı akışla. |
| `tools/incident_checks.py` | Vaka kontrolleri (C2 ölçüsüyle aynı): işlem düzeyi belirti, olay, taban sağlık, izleme sağlığı |
| `tests/test_catalog.py` | Koşucunun doğru cevap alanları INCIDENT_CATALOG tablolarıyla aynı mı: flag senaryoları (`SCENARIOS`) ve altyapı hataları (`INFRA_ANSWERS`, `INFRA_FAULTS`, `PARAM_RE`; her satırın destek vakası geçerli ve belirtili); flag etiketlerinin kategorileri katalogla aynı (`noise_layer`'lı vakada + `noisy`); `heldout` yalnız ayrılan 6 birimde (`HELDOUT_UNITS`) |
| `tests/test_incident_checks.py` | `incident_checks.py` kurallarının sınırları (sahte OTLP girdileriyle) ve V1a eşik değerleri |
| `incident_lists/pilot.json` | Pilot gece listesi: 11 katalog senaryosu (kalibre varyant) + flood'lu 2 vaka |
| `incident_lists/v2_dry.json`, `v2b.json`, `v2c.json` | V2 listeleri: altyapı hatası kuru denemesi (6) / kalibrasyon gecesi (16) / bellek kısa koşusu (1) |
| `deploy/netem/Dockerfile` | Ağ hatası yardımcı imajı (GHCR `ghcr.io/erenbezek/aiops-netem`, digest'le sabit; sabit alpine + iproute2, giriş `tc`); hedefin ağ ad alanında yalnız NET_ADMIN ile koşar |
| `deploy/systemd/aiops-incidents@.service` | Gece koşusu birim şablonu (örnek adı = liste adı): koşucu ana süreç, `KillMode=mixed` (SIGTERM yalnız koşucuya), `TimeoutStopSec=300`, `Restart=no`; kurulum `systemctl --user link` |
| `tests/test_infra_faults.py` | Altyapı hatalarının Docker'sız testleri: dondurmanın kaydı, parametre biçimleri, zaman kalıbı, çağıran kuralı, temizlik doğrulaması, boş swap koruması, liste başı korumaları, `noise_layer`'lı vakada `noisy`, liste denetimi |
| `tests/test_v3_lists.py` | V3 gece listeleri kart tablosuyla birebir aynı mı (bileşim, gece sayıları ve sonları, ortak altyapı çiftleri ayrı gecede, ayrılan birimler yalnız testte, koşucunun liste denetimi) |
| `incident_lists/v3_night1.json`, `v3_night2.json` | V3 resmî set listeleri (20 + 20 vaka, girişte `set: dev\|test`); repo dışı üretici `~/cerebrum2/analysis/v3_lists.py`, tohum HANDOFF'ta |
| `services/quote-gateway/` | Kendi Python servisimiz `quote-gateway` (Flask + requests, OTel otomatik, OpenFeature + flagd): shipping'in fiyat isteğini quote'a iletir; `gateway.py` iş mantığı, `app.py` Flask ve flag'ler, `requirements.txt` sabit, `Dockerfile` (imaj GHCR `ghcr.io/erenbezek/aiops-quote-gateway`, digest'le sabit) |
| `deploy/otel-demo/flagd-extras.json` | quote-gateway flag'leri; `otel_demo.sh up` upstream flag dosyasıyla birleştirir |
| `tests/test_quote_gateway.py` | quote-gateway iş mantığı, flag birleştirme, koşucunun yeni flag'leri açıp kapatması |
| `incident_lists/quote_gateway.json` | quote-gateway kalibrasyon listesi (7 vaka) |
| `incident_lists/quote_gateway_leak.json` | quote-gateway kısa koşu listesi (1024 KB sızıntı, swap kapalı; 1 vaka) |
| `incidents/` | Geçerli vakaların etiketleri ve koşu kayıtları (`<incident_id>.json`) |
