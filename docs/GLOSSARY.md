# GLOSSARY

Sadece Eren'in onayladığı isimler.

| İsim | Anlamı |
|---|---|
| `aiops_rca` | Proje kök klasörü ve repo adı |
| `small_local_model` | Küçük lokal model: CPU'da, makinede çalışan küçük dil modeli (Proje 1) |
| `large_api_model` | Büyük API modeli: ücretsiz API üzerinden kullanılan büyük model (Groq gpt-oss-120b, Gemini 3.5 Flash Lite) |
| `incident` | Vaka: tek bir hata enjeksiyonu ve onun kaydı (kodda `incident_id`, `incidents/`) |
| `snapshot` | Bir incident'ın ham log/metrik/trace kaydı + doğru cevap (ground truth) |
| `candidate_narrowing` | Hibrit daraltma: istatistiğin aday servisleri azaltıp sadece onları LLM'e vermesi (Proje 1) |
| `baseline` | LLM'siz karşılaştırma yöntemleri (kural, BARO) |
| `tools/` | Hattın parçası olmayan yardımcı ve tek seferlik betikler |
| `api_smoke_test` | API duman testi: aday modellerin teknik uygunluk kontrolü (`tools/api_smoke_test.py`) |
| `llm_cache/` | Geliştirme denemelerinin LLM cevapları; git dışı |
| `eval_responses/` | Resmî değerlendirme koşusunun LLM cevapları; repoda tutulur |
| `tests/fixtures/snapshots/` | CI için 3-5 incident'lık sabit snapshot alt kümesi; repoda tutulur. P1a'da 4 pilot vaka, kırpılmış (pencere, seyreltilmiş izler, kuralın ve puanlamanın alanları), toplam ≤ 5 MB |
| `tests/fixtures/rule_expected.json`, `signal_strengths`, `tests/test_rule_fixtures.py` | Örneklerde kural baseline'ın beklenen çıktısı (cevaplar, puanlar, set tablosu; süreler hariç) / içindeki her servisin her sinyalinin gücü (ölçü katmanı regresyonu) / bunu CI'da yeniden üreten test |
| `tests/fixtures/baro_expected.json`, `baro_fixture_result()` | CI örneklerinde BARO'nun beklenen çıktısı (cevaplar ve ham sıra-puanlar, puanlar, set tablosu; süreler hariç) / bunu üreten `tests/test_baro.py` fonksiyonu |
| `docs/OTEL_DEMO.md` | OpenTelemetry Demo keşif notları: modlar, bellek, senaryolar, sızıntı yolları |
| `docs/INCIDENT_CATALOG.md` | Enjekte edilecek hatalar, doğru cevap kuralı, beklenen belirti ve yayılım yolları |
| `noise_layer` | Gürültü katmanı: asıl hatayla aynı anda açılan, yanıltıcı ama kök neden olmayan etki (ör. trafik seli) |
| `src/aiops_rca/` | Projenin Python paketi (src düzeni) |
| `src/aiops_rca/leakage.py` | Sızıntı testi: modele verilecek görünümde cevabı ele veren iz arar |
| `src/aiops_rca/signals.py` | Vaka sinyalleri modülü: pencere, servis satırları, sinyaller ve güç, basit kural, işlem ve çağıran satırları (P1a'da `tools/`'tan taşındı) |
| `src/aiops_rca/cases.py`, `load_cases()`, `load_labels()`, `Case`, `--final-test` | Vaka erişimi (P1a): geçerli `pilot` + `dev` varsayılan, `test` yalnız son koşu bayrağıyla, `heldout` hiç / etiketin cevap alanları yalnız puanlama için / yöntemin gördüğü vaka (`incident_id`, `view`, `alarm_ns`) / test setini açan bayrak |
| `src/aiops_rca/answer.py`, `Answer`, `Candidate`, `validate_answer()`, `N_CANDIDATES` | Cevap şeması (bütün yöntemlerde aynı): tam 3 sıralı aday + `unsure` / doğrulayıcı / aday sayısı (3) |
| `candidates[]`: `service`, `confidence`, `evidence_path`, `rationale`; `unsure` | Cevap alanları: aday servis, güven (0–1 ya da üçünde de null), kökten belirtiye servis listesi (adayla başlar), kısa gerekçe; "emin değilim" bayrağı |
| `src/aiops_rca/call_graph.py`, `service_edges()`, `metric_containers()` | Snapshot izlerinden servisler arası çağrı kenarları (üst span → alt span) ve izlerdeki servis adları / metriklerdeki konteyner adları (izleme araçları hariç; ad eşlemede tanınan adlara eklenir) |
| `src/aiops_rca/scoring.py`, `match_service()`, `evidence()`, `label_overlap()`, `score_case()`, `score_table()` | Puanlama: ad eşlemenin tek yeri / 1. adayın yolunun kanıt geçerliliği / etiket yoluyla örtüşme (yönlü) / vaka puanı / set başına özet |
| `top1`, `top3`, `evidence_valid`, `label_path_overlap`, `brier`, `selective_accuracy`, `coverage` | Puan alanları; `evidence_valid` null = kenarsız yol (ayrı sayılır) |
| `schema_valid`, `matched`, `unmatched`, `evidence_edges` (`seen`: `forward` / `reverse` / `both` / null) | Puan satırının ek alanları: şemaya uygun mu, eşleşen ve eşleşmeyen adlar, yolun kenarları ve izlerde görüldükleri yön (`reverse`: sonraki servis öncekini çağırdı, senkron yayılım; `forward`: önceki sonrakini çağırdı, Kafka) |
| `src/aiops_rca/methods/`, `methods/rule.py`, `rule_baseline` | Kök neden yöntemleri paketi (yöntem `Case` alır, cevap + ham çıktı döner) / kural baseline: C2'nin basit kuralı olduğu gibi, güven null, kenarsız yol |
| `src/aiops_rca/methods/baro.py`, `baro_table()`, `baro_rank()`, `baro_baseline`, `METHODS["baro"]` | BARO yöntemi (P1b): vaka görünümünden 10 sn'lik tablo / RCAEval `baro`'sunun saf Python portu (sütun sırası ve puanlar) / yöntem (`--method baro`) |
| `_cpu`, `_mem`, `_net_rx`, `_net_tx`, `_latency`, `_requests`, `_errors` | BARO tablosunun sütun ekleri (`<servis>_<ek>`): CPU (çekirdek yüzdesi), bellek (bayt; RCAEval MB'a çevirir), ağ alma/gönderme (bayt/sn), gecikme p90 (ms), istek ve hata sayısı |
| `BUCKET_S`, `HALF_S`, `N_BUCKETS`, `METRICS`, `CONTAINER_METRICS`, `NET_RX`, `NET_TX` | `methods/baro.py` sabitleri: kova (10 sn), yarım pencere (600 sn), kova sayısı (120), metrik sırası, metrik adı → ek, ağ sayaçlarının adları |
| `_fill`, `_preprocess`, `_lerp`, `_percentile`, `_median`, `EPS` | BARO portunun yardımcıları: `main.py` ön adımları (sonsuz → NaN, ffill, fillna(0)) / `preprocess` (drop_time, drop_constant, `_mem` / 1e6) / numpy `_lerp` / numpy doğrusal yüzdelik / medyan / float64 eps (`RobustScaler` sıfır ölçek eşiği 10·eps) |
| `_service_of` | BARO: sütun adından servis (bilinen metrik eki sağdan kesilir) |
| `task/p1-baro` | Proje 1 P1b dalı: BARO baseline |
| `src/aiops_rca/runs.py`, `new_run()`, `append_response()`, `read_run()`, `EVAL_RESPONSES` | Koşu kaydı: koşu klasörü `<UTC>-<yöntem>/` açar / vaka cevabını ekler / koşuyu okur / resmî koşu kökü (`eval_responses/`) |
| `run.json`, `responses.jsonl`, `scores.json` | Koşu klasörünün dosyaları: koşu ayarları ve sürüm / vaka başına cevap / puanlar ve set özeti (`evaluate score` yazar) |
| `repo_clean`, `schema_errors`, `raw_output` | Kayıt alanları: koşu başında kod ağacı temiz mi (`eval_responses/` hariç) / şema hataları / yöntemin ham çıktısı |
| `src/aiops_rca/evaluate.py`, `python -m aiops_rca.evaluate run` / `score`, `--root`, `METHODS`, `cmd_run()`, `cmd_score()`, `markdown_table()` | Değerlendirme CLI'ı: koşu / puanlama ve tablo / koşu kökü seçeneği / yöntem tablosu / iki komutun fonksiyonları / set tablosu |
| `tests/fixtures/leakage/` | Sızıntı testinin sahte OTLP JSON dosyaları |
| `gen_leakage_fixtures` | Sızıntı testinin sahte dosyalarını üreten betik (`tools/gen_leakage_fixtures.py`) |
| `leak_<kaynak>.jsonl`, `clean_symptoms.jsonl`, `clean_false_alarms.jsonl` | Sızıntı testi sahte dosyaları: sızıntı tablosunun bir satırı / normal trafik ve gerçekçi belirtiler / yanlış alarm adayları |
| `Finding` | Sızıntı testinin tek bulgusu: `file`, `line`, `signal`, `service`, `json_path`, `rule`, `match` |
| `LeakageInputError` | Sızıntı testinde girdi hatası (çıkış kodu 2); sonuç asla temiz sayılmaz |
| `scan_model_view` | Bir `model_view` klasörünü tarayıp bulgu listesini dönen fonksiyon |
| `flag_name`, `feature_flag_phrase`, `flagd_term`, `feature_path`, `envoy_fault_flag`, `excluded_service`, `known_phrase` | Sızıntı testi kural adları (her biri OTEL_DEMO.md sızıntı tablosundaki satırlara bağlı) |
| `make_view`, `log_line`, `view_with_lines`, `leak_table_rows`, `LEAK_FIXTURES`, `CLEAN_FIXTURES`, `ALL_FLAGS` | `tests/test_leakage.py` yardımcıları ve test tabloları |
| `positive_control` | Pozitif kontrol: dedektörün bilinen bir sızıntıyı gerçek veride gerçekten bulduğunu gösteren kontrol (süzme kapalı) |
| `model_view` | Model görünümü: bir incident için yöntemlere verilen veri; etiketler ve cevabı ele veren adlar içermez |
| `task/<konu>` | Görev kartı dalı; her kart bir dal ve bir PR (ör. `task/line-endings`) |
| `task/p1-eval` | Proje 1 P1a dalı: değerlendirme çatısı (vaka erişimi, cevap şeması, puanlama, koşu kaydı) ve kural baseline |
| `.github/workflows/ci.yml` | CI workflow dosyası (GitHub Actions) |
| `CI` | Workflow adı; GitHub Actions sekmesinde görünür |
| `test` | CI job'u; main dal korumasında zorunlu kontrol bu adla seçilir |
| `tools/otel_demo.sh` | OTel Demo betiği: demoyu repo dışına sabit sürümde getirir ve minimal modda çalıştırır |
| `fetch`, `up`, `down`, `config` | `tools/otel_demo.sh` komutları: klonla ve doğrula / başlat / durdur (volume silmez) / birleşik compose ayarını bas |
| `deploy/otel-demo/compose.extras.yaml` | Bizim compose katmanımız (`deploy/`: demo ortamının bizim yapılandırma dosyaları); upstream dosyalarına dokunmadan en son yüklenir |
| `tools/local_model_bench.sh` | Lokal model hız ölçümü betiği (llama-bench, sabit Docker imajı) |
| `matrix`, `sustained`, `--resume` | `local_model_bench.sh` komutları: model × iş parçacığı tablosu turlar halinde / 30 dk sürekli yük / yarım kalan tablo koşusunu eksik hücrelerden sürdür |
| `tools/bench_summary.py` | Hız ölçümü koşularının özetini (tablo, bütçe kararı) üreten betik |
| `docs/LOCAL_MODEL_BENCH.md` | Lokal model hız ölçümünün kurulumu, yöntemi ve sonuçları |
| `~/cerebrum2/models/` | GGUF model dosyaları; repo dışı |
| `~/cerebrum2/bench_runs/` | Hız ölçümü ham çıktıları (`<tarih-saat>-matrix/`, `<tarih-saat>-sustained/`); repo dışı |
| `battery-charge-limit.service` | Makinedeki systemd birimi: açılışta ve uykudan dönüşte şarj sınırını %80'e yazar (repoda değil) |
| `~/cerebrum2/telemetry/` | Collector dosya çıkışı (`filtered/` süzülmüş, `raw/` süzülmemiş kopya); repo dışı |
| `~/cerebrum2/runtime/flagd/` | flagd ve flagd-ui'nin bağladığı flag dosyası; her `up`'ta klondan sıfırlanır; repo ve klon dışı |
| `deploy/otel-demo/otelcol-config-extras.yml` | Bizim collector katmanımız: süzme ve dosya çıkışı |
| `deploy/otel-demo/otelcol-config-raw.yml`, `deploy/otel-demo/compose.raw.yaml` | Süzülmemiş paralel çıkışın collector ve compose katmanları |
| `--raw` | `tools/otel_demo.sh up`/`config` seçeneği: süzülmemiş kopyayı da yaz (varsayılan kapalı) |
| `OTEL_COLLECTOR_CONFIG_RAW`, `OTEL_COLLECTOR_USER` | `otel_demo.sh`'in compose'a geçirdiği değişkenler: süzülmemiş katman dosyası / collector kullanıcısı (`uid:docker gid`) |
| `tools/check_collector_pipelines.py` | Upstream ve bizim collector pipeline listelerini karşılaştıran betik |
| `filter/sim_world`, `transform/scrub` | Collector processor adları: "simüle edilen dünyada flagd yok" düşürmesi / kalan izleri temizleme ve mesaj yeniden yazma |
| `tools/trial_summary.py` | Kaba kalite denemesi: süzülmüş dosyalardan alarm öncesi/sonrası 10 dk'lık vaka özeti (JSON) |
| `tools/trial_ask_models.py` | Kaba kalite denemesi: aynı istemi ve özeti beş modele sorar, cevapları kaydeder |
| `alarm_time_utc`, `window_minutes`, `requests_before/after`, `error_rate_before/after`, `p95_ms_before/after`, `top_warning_and_error_logs_after_alarm` | `trial_summary.py` özetinin JSON alanları: alarm zamanı / pencere uzunluğu / servise gelen istek sayısı / hatalı istek oranı / istek süresinin 95. yüzdeliği (ms) / alarm sonrası en sık WARN+ log mesajları |
| `cpu_pct_avg_before/after`, `cpu_pct_max_before/after`, `mem_mb_avg_before/after` | `trial_summary.py` özetinin konteyner alanları: CPU (bir çekirdeğin yüzdesi) ortalaması / en yüksek değeri / bellek ortalaması (MB) |
| `tools/trial_symptoms.py`, `symptoms.json` | Zor deneme belirti kontrolü: kök neden servisinde özetteki değerler normal döneme göre sapıyor mu; sonuç vaka klasöründe, `view/` dışında |
| `symptomatic`, `no_symptom` | `trial_symptoms.py` kararı: belirtili / belirtisiz (belirtisiz vakanın model sonucu yoruma girmez) |
| `error_rate`, `p95_ms`, `cpu_pct_avg`, `mem_mb_avg`, `new_warn_log`, `request_drop` | `symptoms.json` sinyal adları: hata oranı / p95 süre / CPU ortalaması / bellek ortalaması / önceki pencerede olmayan WARN+ log / istek düşüşü |
| `qwen3.5-2b`, `qwen3.5-4b`, `qwen3.5-9b`, `gpt-oss-120b`, `gemini-3.5-flash-lite` | `trial_ask_models.py` model etiketleri; `answers/<etiket>.json` dosya adları |
| `--score` | `trial_ask_models.py` seçeneği: model çağırmadan kayıtlı cevaplardan puan tablosu basar |
| `unmatched` | `--score` tablosunun son sütunu: cevaptaki, özetteki hiçbir servise uymayan adlar (harf dışı karakterler atılıp küçük harfle karşılaştırılır) |
| `root_cause_candidates` | `trial_ask_models.py`'nin modellere zorladığı JSON şemasının adı: tam 3 `{service, reason}` adayı |
| `trial-llama` | `trial_ask_models.py`'nin açtığı llama.cpp sunucu konteyneri (`127.0.0.1:8081`) |
| `~/cerebrum2/quality_trial/` | Kaba kalite denemesi çıktıları; `case1/`, `case2/` altında `view/summary.json` (modele giden, sızıntı CLI'ın taradığı), `answers/` (model cevapları), `case.json` (doğru cevap, `view/` dışında); repo dışı |
| `task/ci-red-check` | Kasıtlı kırmızı dalı: CI'ın bozuk testte ve hiç test toplanmadığında kırmızı olduğunu gösterir; birleştirilmez |
| takma ad | Modele giden girdide servis adlarının (ve log mesajlarındaki tanımlayıcı biçimlerinin: tireli, CamelCase, `…Service`; sıradan kelimeler değil) yerine konan, OTel Demo'yu ve Online Boutique'i çağrıştırmayan anlamlı adlar; ezber etkisini kaldırmak ve ölçmek için. Cevap eşleme tablosuyla gerçek ada çevrilip puanlanır. Kod adı uygulamada önerilir |
| takma ad eşlemesi | 2026-10-23: frontend → storefront, frontend-proxy → edge-gateway, ad → promotions, cart → basket, checkout → order-processor, payment → billing, product-catalog → inventory, recommendation → suggestions, shipping → logistics, quote → rate-calculator, currency → fx-rates, email → notifier, image-provider → media-server, telemetry-docs → docs-site, astronomy-db → main-db, valkey-cart → session-cache; 2026-10-31: quote-gateway → rate-gateway, frontend-web → storefront-web |
| `tools/trial_alias.py`, `ALIASES` | Takma ad ön denemesi: `view/summary.json`'dan takma adlı kopya üretir ve kontrol eder / koddaki eşleme tablosu (GLOSSARY eşlemesinin aynısı; 2026-10-31'den beri `aiops_rca.alias`'ta, betik oradan içe aktarır) |
| `view_alias/` | Vaka klasöründe takma adlı özetin klasörü (`view_alias/summary.json`; modele giden, sızıntı CLI'ın taradığı) |
| `answers_a1/`, `answers_a2/`, `answers_alias/` | Takma ad ön denemesinin cevap klasörleri: gerçek adla 1. ve 2. koşu / takma adla koşu (eski `answers/` yerinde) |
| `--view`, `--answers`, `--alias`, `--probe` | `trial_ask_models.py` seçenekleri: özetin okunduğu klasör / cevapların yazıldığı klasör / puanlamada takma adları gerçek ada çevir / bilgi yoklaması kipi (cevaplar verilen klasöre) |
| `feature_flag_scenarios` | Bilgi yoklamasının JSON şemasının adı: `scenarios` listesi, öğeleri `{flag, service}` |
| `~/cerebrum2/quality_trial_probe/` | Bilgi yoklaması cevapları (OTel Demo flag senaryoları; cevap içerir, `quality_trial` dışında); repo dışı |
| `tools/scenario_runner.py` | Senaryo koşucusu (C2, vaka üretiminde de): korumalar → `up --raw` → 10 dk normal + 10 dk flag → kayıt ve telemetri penceresinin kopyası; `list`, `guards`, `run <id>… \| all` |
| `tools/c2_measure.py` | C2 ölçümü: koşu klasöründen sızıntı (`positive_control`), belirti ve güç (raw/filtered), yeniden yazımlar, basit kural, collector sayaçları; model yok |
| `~/cerebrum2/c2_runs/` | Koşucu çıktıları, koşu başına `<senaryo>_<varyant>_<deneme>/` (`%` → `pct`); cevap ve süzülmemiş veri içerir, repo dışı; süzülmemiş kısmı planlama doğrulamasından sonra Eren onayıyla silinir |
| `run.json` | Koşu kaydı: senaryo, flag, varyant, kök neden, zamanlar (UTC), konteyner sayıları, zamanlayıcı, pencerede yeniden başlama/OOM, korumalar, en yüksek sıcaklık, collector en yüksek bellek, pencere kapsaması (sinyal başına en eski kayıt, MB/dk), geçerli/geçersiz ve sebep |
| `measure.json` | `c2_measure.py`'nin koşu başına sonucu (koşu klasöründe) |
| `samples/` | Koşu klasöründe kural testi için aday kayıtlar (raw bulgularından tek kayda indirilmiş OTLP satırları ve `index.tsv`); repoya girmeden önce Eren görür |
| `samples/index.tsv` | `samples/` dizini: satır başına örnek konumu (`<sinyal>.jsonl:<n>`), sinyal, CLI kuralı, servis, eşleşen metin, senaryoya özgü mü (`specific`/`routine`), pencere |
| `window/raw/`, `window/filtered/` | Koşu klasöründe telemetri penceresinin kopyası (normal − 2 dk … flag kapanışı + 1 dk), sinyal başına `traces.jsonl`, `metrics.jsonl`, `logs.jsonl`; `raw/` cevap içerir, planlama doğrulamasından sonra Eren onayıyla silinir |
| `collector_mem.tsv` | Koşu klasöründe collector belleği, dakikada bir (UTC zaman, MiB) |
| `containers_start.txt`, `containers_end.txt` | Koşu klasöründe normal başında ve flag kapanışında konteyner durumu (yeniden başlama sayısı, OOM, çalışıyor mu, başlama zamanı) |
| `tools/test_collector_rules.sh` | Collector kural testi: geçici collector'a (demonun imajı) bizim ayarımız ve fixture kayıtları; kapsam, girdi sızıntılı, tam ayarda çıktı temiz ve temiz kontroller aynı, kural başına `delete`/`alone` testi (kasıtlı kırmızı). Docker ister, CI'da koşmaz |
| `tests/fixtures/collector_rules/` | Kural testi girdisi: `traces.jsonl`, `metrics.jsonl`, `logs.jsonl` (C2 raw verisinden tek kayıtlık, elle gözden geçirilmiş, makine bilgisi temizlenmiş OTLP istekleri; Eren onaylı, 2026-10-24) ve `rules.tsv` |
| `rules.tsv` | Kural testi listesi: `section` (ayardaki bölüm yolu), `rule` (kural metni), `test` (`delete`: tek sorumlu, silinince kırmızı; `alone`: yedekli, kuralsız kırmızı / tek başına yeşil; `none`: örneksiz, `note`'ta gerekçe; `clean`: temiz kontrol), `sample` (`<dosya>:<satır>`), `note` |
| `yeniden oynatma` | Snapshot dosyalarını boş bir izleme sistemine (Jaeger, Prometheus, OpenSearch) orijinal zaman damgalarıyla gönderip canlı tarafı doldurma; Proje 2'de kullanılır |
| `tools/storage_check.py` | Depolama kartı ölçüm betiği: canlı izleme sisteminin (Jaeger, Prometheus, OpenSearch) kaybı, büyümesi, belleği |
| `watch`, `--minutes`, `--keep-up` | `storage_check.py` komutu: demoyu açıp izleme sistemini bir pencere boyunca izler / pencere uzunluğu (dk) / iş bitince demoyu açık bırak |
| `~/cerebrum2/storage_runs/` | `storage_check.py` çıktıları, koşu başına `<UTC zaman>-watch/` ya da `<UTC zaman>-replay/`; repo dışı |
| `watch.json`, `watch.log` | `watch` koşusunun sonuç kaydı / günlüğü |
| `mem.tsv`, `sizes.tsv` | `watch` koşusunda dakikalık bellek (jaeger, prometheus, opensearch, otel-collector) / 5 dakikalık veri klasörü boyutları |
| `opensearch_start.json`, `opensearch_end.json`, `opensearch_mapping.json` | `watch` koşusunda OpenSearch'ün ham istatistikleri (başta, sonda) / sonda `otel-logs-*` indekslerinin eşlemesi |
| `collector_errors.json` | `watch` koşusunda collector logundaki opensearch satırları: OpenSearch'ün `reason` metinleri ve sayıları, mesaj grupları |
| `prometheus-data`, `jaeger-data`, `opensearch-data` | İzleme sisteminin isimli Docker volume'leri (compose adı; Docker'da `otel-demo_` önekiyle); `down` silmez |
| `deploy/otel-demo/jaeger-config-extras.yml`, `JAEGER_CONFIG_EXTRAS` | Jaeger katmanımız (diske yazma, 7 gün) / `otel_demo.sh`'in onun yolunu compose'a geçirdiği değişken |
| `badger_main` | Jaeger ayarında diskteki (badger) izleme deposunun adı |
| `otel-logs-retention` | OpenSearch ISM kuralı: 7 günden eski `otel-logs-*` indeksini siler; `otel_demo.sh up` yükler |
| `transform/backend_compat` | Collector processor'ı (süzmeden sonra, iki çıkıştan önce): izleme sistemi uyumu; sızıntı kuralı değil |
| `http_ports` | cart'ın .NET açılış uyarısındaki düz `http` özniteliğinin `transform/backend_compat` sonrası adı |
| `compare`, `--run`, `--tag` | `storage_check.py` komutu: canlı = dosya karşılaştırması / aralığın alındığı `watch` klasörü / ikinci karşılaştırmanın adı |
| `compare.json`, `compare_<tag>.json` | `compare` sonucu (`watch` klasöründe) |
| `NOT_LEAK` | `test_collector_rules.sh`'te testin hatlarına girmeyen (sızıntı kuralı taşımayan) processor'lar |
| `monitoring_gb`, `MAX_MONITORING_GB` | Koşucu korumasında izleme volume'lerinin toplamı (GB, ondalık; `guards()` çıktısında alan) / üst sınırı (40 GB); aşılırsa koşu başlamaz |
| `AIOPS_MAX_MONITORING_GB` | `MAX_MONITORING_GB`'yi ezen ortam değişkeni; yalnız kasıtlı kırmızı için (düşük sahte sınır) |
| `MONITORING_VOLUMES` | Korumanın topladığı üç Docker volume adı (`otel-demo_prometheus-data`, `otel-demo_jaeger-data`, `otel-demo_opensearch-data`) |
| `deploy/replay/` | Yeniden oynatma denemesinin (depolama D3) ayar klasörü: `compose.yaml`, `otelcol-replay.yml` |
| `deploy/replay/compose.yaml` | Yeniden oynatma yığını: Jaeger, Prometheus, OpenSearch (upstream tanımından `extends`) ve tek alıcısı dosya olan collector; canlı demodan ayrı compose projesi |
| `otelcol-replay.yml` | Yeniden oynatma collector'ının ayarı: `otlpjsonfile` alıcıları, `transform/backend_compat` kopyası, upstream'in üç exporter'ının kopyası (izinli farklarla) |
| `otel-replay` | Yeniden oynatma yığınının compose proje adı; konteynerler `otel-replay-<servis>-1`, volume'ler `otel-replay_*` (canlı demonunkilerden ayrı) |
| `REPLAY_WINDOW` | Yeniden oynatılan pencerenin klasörü (`traces/metrics/logs.jsonl`); collector'a `/replay` olarak salt okunur bağlanır |
| `replay` | `storage_check.py` komutu: C2 pencerelerini boş ve ayrı izleme sistemine zaman sırasıyla yeniden oynatıp dosyayla karşılaştırır |
| `replay.json`, `replay.log` | `replay` koşusunun sonuç kaydı (`<UTC zaman>-replay/` klasöründe): pencereler, sayaçlar, karşılaştırmalar, bloklar, ölçütler / günlüğü |
| `tests/test_replay_config.py` | `otelcol-replay.yml`'daki kopyaların kaynaklarıyla aynı olduğu (upstream exporter'ları `REPLAY_ONLY` dışında) ve alıcıların yalnız dosya olduğu testi |
| `REPLAY_ONLY` | `test_replay_config.py`'de yeniden oynatma ayarının upstream'den bilerek farklı satırları; her biri ayarda olmalı, listede olmayan fark kırmızı |
| `collector_<koşu>.log` | `replay` koşu klasöründe, o pencereyi oynatan collector'ın logu (collector durdurulmadan önce yazılır) |
| `collector_error_lines` | `replay.json`'da pencere başına collector logundaki hata satırı sayısı |
| `metrics_oldest_ms`, `metrics_newest_ms` | `replay.json`'da pencere dosyasındaki en eski / en yeni metrik zamanı (ms); blok kontrolünün ölçüsü |
| `~/cerebrum2/snapshots/` | Snapshot kökü (repo dışı, sıkıştırmasız); vaka başına `<incident_id>/` = o vakanın `model_view`'ı |
| `inc-<8 hex>` | `incident_id` biçimi: rastgele (`secrets`), senaryo, sıra ve tarih içermez |
| `window.json` | `model_view` içinde pencere sınırları (`start`, `end`, UTC); başka bilgi yok |
| `incidents/<incident_id>.json` | Repoda etiket ve koşu kaydı (yalnız geçerli vakalar): `answer`, `window`, `checks`, `valid`, `invalid_reasons`, `marks`, `run` |
| `answer` | Etiketin doğru cevap bölümü: `scenario`, `variant`, `noise_layer`, `injection_start`, `injection_end`, `root_cause_service`, `fault_type`, `propagation_path` (kenar listesi), `categories` |
| `set`, `pilot` | Etiketin set alanı (`dev` / `test` / `pilot` / `heldout`) / resmî sete girmeyen pilot vakaların değeri |
| `heldout`, `HELDOUT_UNITS` | Set değeri: yalnız V3 testinde olan 6 birimin pilot etiketleri, geliştirmede okunmaz (DECISIONS 2026-10-29) / `tests/test_catalog.py`'de bu 6 birim (hata ya da senaryo, kök neden servisi); bu birimlerin etiketi yalnız `heldout` ya da `test` olabilir, `heldout` yalnız bu birimlerde |
| `checks` | Etiketin kontrol sonuçları: `coverage`, `leakage`, `baseline_health`, `symptom`, `event`, `monitoring_health` |
| `marks` | Geçerli ama işaretli vaka: `no_symptom`, `borderline`, `not_measurable` (set kararı V3'te) |
| `run` | Etiketin koşu kaydı: `versions`, `guards`, `times`, `containers`, `duration_s`, `snapshot_bytes`, `list_entry`, `collector_restarted`, `scheduler`, `memory`, `anonymous_volumes_removed`, `overheat`, `baseline_failed`, `coverage_short`, `leakage_found` ve C2'den `restarts_in_window`, `expected_restarts`, `suspended_s`, `max_pkg_temp_c` |
| `incident_lists/`, `pilot.json` | Repoda koşulacak vaka listeleri (öğe: `scenario` = koşucu senaryo kimliği, `noise_layer`) / pilot gece listesi (13 vaka) |
| `incident_lists/v2_dry.json` | V2a kuru deneme listesi (altı hata, her biri bir hedefte, `"dry": true`) |
| `incident_lists/v2b.json` | V2b kalibrasyon gecesi listesi (16 vaka; bellek adayları taban altında kaldığı için yok) |
| `~/cerebrum2/incident_runs/` | Vaka üretimi çalışma dosyaları, gece başına `<UTC>-<liste>/`: `runner.log`, `ism.json`, her denemenin etiketi `<incident_id>.json`, vaka klasöründe bellek ve konteyner dökümleri; geçersiz vakanın snapshot'ı `<incident_id>/model_view/`'a taşınır; repo dışı |
| `ism.json` | Gece klasöründe OpenSearch ISM kontrolü (her `otel-logs` indeksinde `otel-logs-retention` mı) |
| `fault_type`, `propagation_path`, `categories` | `SCENARIOS`'taki doğru cevap alanları (INCIDENT_CATALOG tablosunun aynısı) |
| `MAX_SNAPSHOT_GB`, `AIOPS_MAX_SNAPSHOT_GB` | Snapshot kökünün üst sınırı (30 GB, DECISIONS 2026-10-29; korumada `snapshot_gb`) / yalnız kasıtlı kırmızı için ezen ortam değişkeni |
| `start_guards`, `run.guards.start` | Koşucu: liste başı korumaları, yalnız ilk vakadan önce (boş swap ve izleme tahmini; DECISIONS 2026-10-29) / ilk etiketin `run.guards`'ında sonuçları: `estimate_h`, `monitoring_projected_gb`, eşikler, `problems` (swap ve izleme ölçümleri `run.guards`'ta, tekrar yazılmaz) |
| `MIN_SWAP_FREE_START_GB`, `MONITORING_GB_PER_H`, `INCIDENT_EST_MIN` | Liste başı eşikleri: demo kapalıyken boş swap ≥ 2 GB / izleme büyümesi 0,85 GB/sa (D2) / vaka başına tahmini süre 35 dk |
| `incidents` | `scenario_runner.py` komutu: bir listedeki vakaları sırayla üretir (V1 akışı) |
| `tools/incident_checks.py` | Vaka kontrolleri: `operation_rows`, `symptom_check`, `baseline_check`, `event_check`, `monitoring_health` |
| `operation_rows`, `symptom_check`, `event_check` | Servis + span adı başına istek/hata/süre / servis ve işlem düzeyinde belirti (en güçlü sinyal) / enjeksiyon döneminde olay var mı (en az M istek) |
| `baseline_check`, `monitoring_health` | Normal dönem frontend p95 ≤ 2 × referans / collector exporter sayaçları (kayıt) |
| `MIN_OP_REQUESTS`, `BASELINE_P95_MS`, `BASELINE_FACTOR` | M (10) / taban referansı (25,3 ms) / taban eşiğinin çarpanı (2) |
| `RESOURCE_SIGNALS`, `_op_signals`, `_operation_best`, `_service_best` | `incident_checks.py` iç adları: kaynak sinyalleri (`cpu_pct`, `mem_mb`) / işlem sinyalleri / servisin en güçlü işlem sinyali / servis düzeyi en güçlü sinyal |
| `WARMUP_S`, `SNAPSHOTS`, `INCIDENTS`, `INCIDENT_RUNS`, `OPENSEARCH` | Koşucu sabitleri: ısınma (300 sn, `up`'tan) / snapshot kökü / etiket klasörü / gece klasörlerinin kökü / OpenSearch adresi |
| `snapshot_gb`, `anonymous_volumes`, `remove_volumes`, `ism_explain`, `new_incident_id`, `cut_snapshot` | Koşucu fonksiyonları: snapshot kökünün boyutu / projenin konteynerlerine bağlı anonim volume'ler / onları silme / ISM kontrolü / rastgele kimlik / pencereyi snapshot'a yazma |
| `run_incident`, `cmd_incidents`, `cgroup_memory`, `versions` | Tek vaka / liste koşusu / cgroup bellek tepesi, anon ve `memory.events` / repo ve demo commit'i, imaj sürümleri |
| `tests/test_catalog.py`, `tests/test_incident_checks.py` | `SCENARIOS` ↔ INCIDENT_CATALOG senkron testi / kontrol modülünün testleri |
| `containerStop`, `containerPause`, `cpuThrottle`, `memoryLimit`, `networkDelay`, `packetLoss` | Altyapı hatası senaryoları (V2): `docker stop` / `docker pause` / `docker update --cpus` / `docker update --memory --memory-swap` / `tc netem delay` / `tc netem loss` |
| `deploy/netem/Dockerfile`, `aiops-netem:1`, `aiops-netem` | Ağ hatası yardımcı imajının tarifi (sabit alpine + iproute2, giriş `tc`) / yerel deneme imajının adı (koşular GHCR'daki `ghcr.io/erenbezek/aiops-netem`'i çeker) / hedefin ağ ad alanında koşan, iş bitince silinen yardımcı konteyner |
| `{"fault","target","param","noise_layer"}`, `"dry": true` | Vaka listesinde altyapı hatası öğesi / kuru deneme işareti (snapshot gece klasöründe, `incidents/`'a etiket yazılmaz, taban sağlık engellemez) |
| `INFRA_FAULTS`, `NETEM_IMAGE`, `NETEM_WORD`, `PARAM_RE` | Koşucu: hata → `fault_type` ve yöntem / yardımcı imaj adı / netem hatası → `tc` sözcüğü / parametre biçimleri |
| `apply_fault`, `revert_fault`, `_inspect`, `_tc`, `cleanup_failed` | Hatayı uygulayıp geri okur / geri alıp doğrular / hedefin `docker inspect` durumu / yardımcı imajla `tc` / temizlik doğrulanamadı mı (gece durur) |
| `STABLE_S` | Temizlikte yeniden başlama sayısının sabit kalması gereken süre (30 sn) |
| `schedule`, `NORMAL_RANGE_S`, `TAIL_RANGE_S` | Tohumdan normal dönem ve kuyruk süresi / 600–840 sn / 60–180 sn |
| `DRY_NORMAL_S`, `DRY_FAULT_S`, `DRY_TAIL_S` | Kuru denemenin sabit süreleri (180 / 180 / 60 sn) |
| `prom_max` | Prometheus'ta son N saniyedeki tepe değer (`max_over_time`) |
| `current_mib`, `file_mib`, `swap_mib`, `swap_peak_mib` | `cgroup_memory` çıktısında `memory.current` (bellek sınırının saydığı toplam) / dosya sayfaları / `memory.swap.current` / `memory.swap.peak` |
| `run.schedule`, `run.fault_state`, `run.target_ips` | Etikette tohum ve süreler / hata durum kaydı / hedefin IP'leri (`before` enjeksiyondan önce, `after` geri almadan sonra) |
| `before`, `applied`, `applied_ok`, `reverted`, `after`, `stable`, `verified` | `fault_state` alanları: önceki durum / uygulama sonucu (bellekte `usage_mib`) / uygulandı mı / geri alma sonucu / son okuma / `{restarts_start, restarts_end, seconds}` / temizlik doğrulandı mı |
| `usage_mib` | Bellek hatasında sınırın hesaplandığı toplam kullanım (`memory.current`) |
| `run.times.fault_on_<hata>`, `fault_off_<hata>`, `tail_end` | Hatanın uygulandığı / geri alındığı an, kuyruğun sonu |
| `paused` | `containers()` kaydında dondurulmuş mu; `split_restarts` değişimi görür |
| `run.memory.jaeger_swap_peak_mib`, `jaeger_heap_peak_mib` | Jaeger swap tepesi (dakikalık örnek) / Go yığını tepesi (`otelcol_process_runtime_heap_alloc_bytes`, Prometheus) |
| `infra_term`, `leak_infra_helper.jsonl` | Sızıntı tarayıcısında yardımcı konteyner ve `netem`/`qdisc` deseni / sahte satır dosyası |
| `caller_rows`, `caller_symptom_check`, `SPAN_KIND_CLIENT`, `_span_attrs`, `_rpc_service` | Hedefi çağıranların hedefe giden istemci span'leri / onlarda belirti / istemci span türü (3) / span özniteliklerini okuma / gRPC servis adı |
| `callers_measured`, `matched_ips`, `matched_rpc_services`, `caller` | `checks.symptom`'da ölçülen çağıran işlem sayısı / eşleşen IP'ler / eşleşen gRPC adları; karar düzeyi `caller` (`deciding.caller`) |
| `tests/test_infra_faults.py` | Altyapı hatalarının Docker'sız testleri |
| `V2c` | Vaka üretimi V2'nin üçüncü adımı: ağ belirtisi, bellek kalibrasyonu, Jaeger `GOMEMLIMIT` denemesi |
| `incident_lists/v2c.json` | V2c kısa koşu listesi (bellek hatası) |
| `checks.symptom_target`, `checks.symptom_callers` | Ağ hatalarında hedefin kendi belirti ölçümü / çağıranlardaki ölçüm; `symptom` güçlü olanın kopyası |
| `stronger_symptom` | `incident_checks.py`: iki belirti ölçümünden karar sinyali güçlü olan (eşitlikte ilki) |
| `MIN_SWAP_FREE_GB`, `swap_free_gb` | Boş swap koruma eşiği (1 GB) / `/proc/meminfo` SwapFree okuması (korumalar çıktısında da alan) |
| `run.min_swap_free_gb` | Vaka boyunca en düşük boş swap (dakikalık örnek) |
| `run.memory.jaeger_cpu_avg_cores`, `_cpu_usec` | Jaeger CPU ortalaması (normal başından demo kapanışına, çekirdek) / cgroup `cpu.stat` usage_usec okuması |
| `run.export_failures`, `EXPORT_FAILURE_QUERIES`, `_SIGNALS` | `otlp_grpc_jaeger`, `jaeger_storage_exporter`, `collector_refused` artışı (Prometheus, normal başından vaka sonuna) / onların sorgu listeleri / spans, metric_points, log_records |
| `prom_increase` | Prometheus'ta son N saniyedeki sayaç artışı (seri yoksa 0, okunamazsa None) |
| `INFRA_ANSWERS` | Koşucuda altyapı vakalarının doğru cevap alanları (`SCENARIOS`'un eşi): (hata, hedef) → `propagation_path`, `categories`; kaynağı INCIDENT_CATALOG altyapı tablosu |
| `quote-gateway`, `services/quote-gateway/`, `aiops-quote-gateway:1`, `task/quote-gateway` | Kendi Python servisimiz (shipping → quote-gateway → quote) / klasörü / yerel deneme imajı (koşular GHCR'daki `ghcr.io/erenbezek/aiops-quote-gateway`'i çeker) / dalı |
| `services/quote-gateway/app.py`, `gateway.py`, `requirements.txt`, `Dockerfile` | Flask katmanı ve flag okuma / iş mantığı (`QuoteCache`) / sabit bağımlılıklar / imaj tarifi |
| `QuoteCache` | quote-gateway'in kısa ömürlü (1 sn), sınırlı (64 kayıt) önbelleği; sızıntı kipinde istek başına blok saklar, bırakmaz |
| `quoteGatewayMisroute`, `quoteGatewaySlowdown`, `quoteGatewayMemoryLeak` | quote-gateway flag'leri: yanlış yapılandırma (misconfig) / gecikme (ms, latency) / bellek sızıntısı (KB/istek, resource) |
| `deploy/otel-demo/flagd-extras.json` | Bizim flag'lerimiz; `otel_demo.sh` upstream flag dosyasıyla birleştirir (aynı ad iki dosyada da varsa hata) |
| `GATEWAY_IMAGE`, `QUOTE_GATEWAY_PORT` | Koşucuda quote-gateway imajı, GHCR digest'iyle (yoksa koşu başlamaz, `docker pull` komutu yazılır) / quote-gateway'in dinlediği port (8090) |
| `tests/test_quote_gateway.py` | quote-gateway iş mantığı, flag birleştirme ve koşucunun yeni flag'leri açıp kapatması |
| `incident_lists/quote_gateway.json` | quote-gateway kalibrasyon listesi (7 vaka) |
| `incident_lists/quote_gateway_leak.json` | quote-gateway kısa koşu listesi (1024 KB sızıntı, swap kapalı; 1 vaka) |
| `merge_flag_files`, `FLAGD_EXTRAS` | `otel_demo.sh`: upstream flag dosyasıyla `flagd-extras.json`'ı birleştiren fonksiyon / bizim flag dosyamızın yolu |
| `parse_items`, `CACHE_TTL_S`, `CACHE_MAX_ENTRIES`, `retained_bytes` | `gateway.py`: `numberOfItems` kontrolü / önbellek ömrü (1 sn) / kayıt sınırı (64) / sızıntıda tutulan toplam bayt |
| `UPSTREAM`, `ALT_UPSTREAM`, `TIMEOUT_S`, `PORT` | `app.py`: quote adresi (`QUOTE_ADDR`) / yanlış yapılandırmanın hedefi (`http://quote-svc:8090`) / iletim zaman aşımı (10 sn) / dinlenen port |
| `task/systemd-unit`, `deploy/systemd/aiops-incidents@.service`, `aiops-incidents@<ad>` | systemd kartının dalı / gece koşusu birim şablonu / örnek: `<ad>` = `incident_lists/<ad>.json` |
| `Stopped`, `signals_deferred` | Koşucu: SIGTERM/SIGINT ile durdurulan vakanın hatası / korunan bölüm (içeride gelen sinyal not edilir, çıkışta `Stopped`) |
| `inhibited()`, `INHIBIT_WHO`, `INHIBIT_WHY` | Koşucu: bizim systemd uyku engelimiz listede mi / engelin kimliği / kabul edilen neden metinleri |
| `leftovers()`, `leftovers` (koruma alanı), `DEMO_PROJECT` | Koşucu: önceki koşudan kalan demo (`otel-demo` projesi) ya da `aiops-netem` konteynerleri; varsa koşu başlamaz / demonun compose proje adı |
| `session_pids` | Koşucu: bir oturumdaki yaşayan süreçler (`/proc`); uyku engeli zincirini çıkışta kapatmak için |
| `incident_lists/systemd_stop.json` | systemd kartı canlı kontrol listesi (containerPause cart, 1 vaka) |
| `incident_lists/v3_night1.json`, `v3_night2.json`, `v3_retry.json` | V3 resmî set listeleri: 1. gece (10 dev + 10 test) / 2. gece (9 dev + 11 test) / telafi (V3c); her girişte `set` |
| `v3_night2a` | 2. gece listesinin ilk parçası (`v3_night2`'nin 1–15. girişleri, 15 vaka) |
| `v3_night2b` | 2. gece listesinin kalan parçası (16–20. girişler, 5 vaka) |
| `tests/test_v3_lists.py` | V3 gece listelerinin kart tablosuyla birebir karşılaştırması (bileşim, gece sayıları, gece sonları, ortak çiftler ayrı gecede, ayrılan birimler yalnız testte, koşucunun liste denetimi) |
| `~/cerebrum2/analysis/` | Repo dışı analiz betikleri ve çıktıları (ör. `v3a_categories.py` kategori kanıtı, `v3_lists.py` liste üreticisi; P1a: `p1a_equality.py`, `p1a_path_check.py`, `p1a_fixtures.py` CI örneği üreticisi, `p1a_rawlog_size.py`; P1b: `p1b_equality.py` ve çıktı klasörü `p1b_eq/`); yol ve sha256 HANDOFF'ta |
| `task/p1-llm` | P1c dalı: LLM çağrı katmanı, üç girdi seviyesi, daraltma, istem ve duman koşusu |
| `src/aiops_rca/llm_client.py` | LLM çağrı katmanı: beş model, istek, taşıma hatasında tek yeniden deneme, şema kontrolü, token ve süre; yerel sunucu (`methods/llm.py` ile karışmasın diye bu ad) |
| `src/aiops_rca/inputs.py`, `raw` / `summary` / `narrowed` | Modele giden girdinin üç seviyesi: ham (hesaplanmış sayı yok, WARN+ log satırları ve hata span'leri) / özet (bütün servislerin önce/sonra sinyal tablosu) / daraltma (ilk K aday ve ayrıntıları) |
| `src/aiops_rca/narrowing.py` | `candidate_narrowing`'in kodu: aday servisleri sıralar, ilk K'yı seçer |
| `src/aiops_rca/alias.py` | Takma ad: üç seviyenin takma adlı kopyası ve kontrolü (`trial_alias` mantığı) |
| `alias.summary_input()`, `alias.raw_input()`, `alias.narrowed_input()` | `alias.py`: bir vakanın takma adlı özet / ham / daraltma girdisi; `inputs.py`'deki aynı adlı fonksiyonların dönüş sözlüğü (hamda ek olarak `alias_lines_dropped`) |
| `alias_lines_dropped` | Takma adlı ham girdide, metin bütçeyi aştığı için gerçek girdiye göre sondan eksiltilen satır sayısı |
| `convert_table()`, `check_table()` | Özet ya da daraltma tablosunun takma adlı kopyası / kopyanın yalnız adları ve metindeki tanımlayıcıları değişmiş olduğunun kontrolü (sorun listesi) |
| `check_name()`, `check_text()`, `leftover()` | Kontrol parçaları: ad alanı eşlemedeki karşılığı mı / metinde tanımlayıcı ya da yasak terim kalmamış ve değişmeyen parçalar duruyor mu / yalnız kalan tanımlayıcı ve yasak terim |
| `alias_name()`, `aliased_table()` | Gerçek adın takma adı (eşlemede yoksa aynısı; kontrol yakalar) / tabloyu çevirip kontrol eder, tutmazsa `ValueError` |
| `NAME_KEYS`, `TEXT_KEYS`, `NAME_PAIR_KEYS`, `UNKNOWN_SERVICE` | Takma adın uygulandığı alanlar: ad (`service`, `caller`) / metin (`message`, `operation`) / ad çiftleri (`calls`); çevrilmeyen `<unknown>` servis |
| `tests/fixtures/alias_summary_expected.json` | CI örneklerinde eski `trial_alias`'ın (+ onaylı iki ad) takma adlı özet metinleri (taşınan kurallar aynısını üretmeli) |
| `src/aiops_rca/methods/llm.py` | LLM yöntemi: istem, girdi seviyesi, modele sorma, cevabı şemaya çevirme |
| evaluate `--model`, `--level`, `--alias` | `evaluate run --method llm` seçenekleri: model etiketi / girdi seviyesi / takma adlı girdi ver (cevap gerçek ada çevrilip puanlanır). `trial_ask_models.py`'nin `--alias`'ından farklı (orada yalnız puanlamada çeviri) |
| evaluate `--cases` | `evaluate run` vaka süzgeci: seçilen setlerin içinden virgülle ayrılmış kimlikler (set dışı kimlik hata); bütün yöntemlerde |
| `llm_method()` | `methods/llm.py`: bir model × seviye × gerçek/takma ad için yöntemi kurar (sunucu, GGUF kontrolü, sayım, sorma); vaka → kayıt satırı ve `run.json` ayarlarını verir |
| `SYSTEM_PROMPT`, `LEVEL_TEXT`, `build_messages()` | Onaylı istemin sistem mesajı / seviye tarifleri (ham, özet, daraltma) / sistem + kullanıcı mesajlarını kuran fonksiyon (DECISIONS 2026-11-01 "İstem metni") |
| `USER_TEMPLATE`, `prompt_sha256()` | Onaylı istemin kullanıcı mesajı şablonu (`{alarm_time}`, `{level_text}`, `{data}`) / istem metninin sha256'sı (`json.dumps([SYSTEM_PROMPT, LEVEL_TEXT, USER_TEMPLATE])`; testte sabit) |
| `TOKENIZER`, `tokenizer` | API modellerinde tam mesajı sayan yerel model (`qwen3.5-4b`) / LLM koşusunun `run.json` ayarındaki adı (yalnız API modellerinde) |
| `model`, `level`, `alias`, `max_tokens`, `extra` | LLM koşusunun `run.json` ayarları: model etiketi / girdi seviyesi / takma adlı girdi / çıktı sınırı / istek gövdesine eklenen alanlar |
| `TOTAL_BUDGET` | Tam mesajın (sohbet şablonu + istem + veri) en çok token'ı: 6000; aşan girdi sorulmaz |
| `input_status`, `input_tokens_local`, `input_sha256` | LLM kayıt satırı: girdi durumu (`ok` / `empty` / `over_budget`) / tam mesajın yerel Qwen sayısı (şablon dahil) / veri bloğunun sha256'sı |
| `finish_reason`, `attempts` | LLM kayıt satırı: sağlayıcının bitiş nedeni (`length` = sınıra takıldı, şema dışı) / her deneme (HTTP durumu, süre; taşıma hatasında ikincisi) |
| `prompt_sha256`, `image`, `gguf`, `gguf_sha256`, `data_budget`, `total_budget` | LLM koşusunun `run.json` ayarları: istem metninin sha256'sı / digest'li llama.cpp imajı / sunucunun GGUF dosyası ve SHA256'sı / veri bloğu ve tam mesaj bütçesi (5000, 6000) |
| `ModelSpec.gguf_sha256` | Yerel modelin GGUF SHA256'sı (LOCAL_MODEL_BENCH.md ile aynı, testle korunur); dosya uyuşmazsa koşu başlamaz |
| `alias.real_name()` | Takma ad → gerçek ad; takma ad değilse (gerçek ad dahil) `None`, puanlamada `unmatched` |
| "Boş girdi", `input_empty` | Sonuç tablosu sütunu ve `score_table` sayısı: sorulmayan boş ham girdiler (ıskalama, çekimser, Brier dışı) |
| "Bütçe aşımı", `input_over_budget` | Sonuç tablosu sütunu ve `score_table` sayısı: tam mesajı 6000'i aşan, sorulmayan girdiler (boş girdi gibi puanlanır) |
| `no_answer`, "Cevapsız" | LLM kayıt satırı alanı ve tablo sütunu (`score_table` sayısı): modelden içerik gelmeyen satır (iki denemede taşıma hatası, yeniden denenmeyen HTTP hatası ya da bozuk cevap); ıskalama, çekimser, Brier dışı, şema dışı sayılmaz |
| `MODELS`, `ModelSpec` | `llm_client.py`: beş modelin sabit ayar tablosu (etiket → `ModelSpec`) / bir modelin etiketi, sağlayıcısı, istekteki kimliği, çıktı sınırı, ek istek alanları |
| `ANSWER_SCHEMA`, `RESPONSE_FORMAT` | Cevap şemasının modele giden strict biçimi / `response_format` alanı (`json_schema`, `strict`) |
| `chat()` | Modele bir kez sorar (taşıma hatasında bir yeniden deneme), deneme kayıtlarını, şemaya uyan cevabı, token ve süreyi döndürür |
| `Pacer` | İki istek arasında en az belirli süre bekletir (Groq: 65 sn) |
| `LocalServer` | Yerel llama.cpp sunucusunu açar, sağlık kontrolünü bekler, kapatır (bir model için bir kez) |
| `api_key()`, `parse_content()` | API anahtarını ortamdan ya da `keys.env`'den okur / cevaptaki ilk JSON nesnesini okuyup cevap şemasıyla doğrular |
| `summary_input()`, `raw_input()` | `inputs.py`: bir vakanın özet / ham girdisini üretir (`level`, `text`, `data_tokens`, `empty`; hamda `lines_total`, `lines_kept`, `truncated`) |
| `summary_table()`, `summary_text()` | Özet tablosu (eski `trial_summary.build`) / tablonun modele giden girintisiz JSON metni |
| `raw_records()`, `raw_lines()`, `raw_line()` | Ham: penceredeki (zaman, servis, tür, metin) kayıtları / zaman sonra metin sırasıyla satırlar / tek satırın biçimi |
| `fit_lines()` | Satırları veri bütçesine sığdırır: hepsi ya da baştan en uzun önek + `TRUNCATION_MARK` |
| `clock_ms()` | UTC `HH:MM:SS.mmm` (milisaniye aşağı yuvarlanır) |
| `DATA_BUDGET`, `RAW_LINE_CHARS`, `TRUNCATION_MARK` | Veri bloğu sınırı (5000 token) / ham satır sınırı (500 karakter) / kesme işareti satırı `[truncated: later lines omitted]` |
| `TokenCounter`, `LEVELS` | Token sayan fonksiyonun türü (metin → sayı) / üç seviye adı (`raw`, `summary`, `narrowed`) |
| `count_tokens()`, `LocalServer.tokenize()` | `llm_client.py`: llama-server `/tokenize` ile token sayısı (çıkarım yok) |
| `tests/fixtures/summary_expected.json` | CI örneklerinde eski `trial_summary.build`'in özet metinleri; taşınan kod aynısını üretmeli |
| `service_scores()` | `narrowing.py`: servis başına kural puanı, bütün sinyallerin en büyük gücü (`max_strength`), eşiği aşan sinyaller; kuralın dışlamalarıyla |
| `narrow()` | Bütün servislerin daraltma sırası: grup (`deep` → `anomalous` → `normal`), grup içinde puan, güç, ad |
| `candidate_narrowing()` | Bir vakanın daraltması: `candidates` (ilk K), `ranking` (bütün sıra), `edges` (adaylar arasındaki çağrı kenarları) |
| `K`, `GROUPS` (`deep`, `anomalous`, `normal`) | Daraltmada aday sayısı (5) / grup adları: derin (anormal, çağırdıklarında anormallik yok) / diğer anormal / anormal değil |
| `tests/fixtures/narrowing_expected.json` | CI örneklerinde daraltmanın beklenen çıktısı (regresyon) |
| `narrowed_input()`, `narrowed_table()` | `inputs.py`: bir vakanın daraltma girdisi (`candidates` ada göre) / girdinin metne çevrilmeden önceki tablosu |
| `span_fields()` | Bir işlem satırının istek, hata oranı, p95 alanları (özetteki yazımla), önce/sonra |
| `TOP_CANDIDATE_LOGS` | Daraltma girdisinde aday başına en sık WARN+ mesaj sayısı (3) |
| `tests/fixtures/narrowed_expected.json` | CI örneklerinde daraltma girdisinin beklenen metni (regresyon) |
| `narrowing` (yöntem), `narrowing_baseline()` | Daraltma referansı (`evaluate run --method narrowing`, `methods/narrowing.py`): daraltma sırasının ilk 3'ü kural biçiminde; sonuç tablosunda modelsiz referans satırı (P1e) |
| `aiops_rca.results` | Sonuç tablosu modülü ve komutu (`python -m aiops_rca.results [--check]`): koşu listesindeki `scores.json`'lardan tablo, dev–test ve 9B okumaları (P1e) |
| `results/` | Sonuç tablosu ve koşu listesinin klasörü (repoda; sınırlamalar metni de burada) |
| `p1_runs.json` | `results/`: sonuç tablosunun resmî koşu listesi (satır → dev / test koşu klasörü) |
| `p1_table.md`, `p1_table.json` | `results/`: komutla üretilen P1 sonuç tablosu (CI bayt aynı yeniden üretir) |
| `aiops_rca.error_analysis` | Dev hata analizi modülü ve komutu (`python -m aiops_rca.error_analysis select\|dossier\|sample\|summary`): kapsamdaki satırlar, otomatik türler, T3 ve kök görünürlüğü (direct) kodla, çalışma dosyaları, doğrulama örneklemi, özet (`summary`) (P1e) |
| `p1_error_labels.json` | `results/`: dev hata analizinin donmuş soruları (metin + sha256) ve 29 satırın etiketleri |
| `p1_error_summary.md`, `p1_error_summary.json` | `results/`: hata analizi özeti (tuzak × model × seviye), komutla üretilir |
| `p1e_dossier/` | `~/cerebrum2/analysis/` altında (repo dışı): satır başına çalışma dosyası (yeniden üretilmiş girdi, sha kayıtla aynı; etiket, cevap) |
| `root_visibility` | Hata analizi etiketi: kök girdide `direct` (kendi satırında kuralın sinyali, kodla) / `indirect` (yalnız çağıranların hata satırlarında ya da işlem adlarında hedef) / `absent` |
| `note` | Hata analizi etiket satırında isteğe bağlı tek satır gözlem (sayılmaz) |
| `name_key` | Ad karşılaştırma anahtarı (hata analizi özeti): küçük harf, son nokta parçası, `/` öncesi, sondaki `service` atılır, yalnız harfler; gRPC adıyla geçen kökü saymak için, puanlamayı değiştirmez |
| `eren_check` | Etiket dosyasında örneklem satırına Eren doğrulaması: `{"agree": true/false, "T1", "T5", "T6": yes/no, "note": isteğe bağlı}` (`agree` = Eren'in T1 / T5 / T6'sı etiketle aynı); 10 satırın ≥ 3'ünde katılmıyorum → yeniden etiketleme |
| `eren_check_2` | P2 hata analizi özetinde 2. tur Eren doğrulaması (`n`, `checked`, `disagree`, `reading`): 1. tur yeniden etiketleme okursa, yeniden etiketlemeden sonra örneklem dışındaki satırların tümü; aynı eşik (≥ 3 katılmıyorum) |
| `aiops_rca.query` (`query.py`) | P2a sorgu katmanı: altı sorgu fonksiyonu ve ortak hesap; depolamadan bağımsız, bir okuyucu alır (DECISIONS 2026-11-09 "aynı tanım") |
| okuyucu (store) | Sorgu fonksiyonlarına ham kayıt (span, log, metrik noktası, iz) veren nesne; süzgeci üst küme dönebilir, ortak kod bütün süzgeçleri yeniden uygular |
| `FileStore` (`store_file.py`) | Dosya okuyucusu: vakanın `model_view` snapshot'ından ham kayıt |
| `LiveStore` (`store_live.py`) | Canlı okuyucu: yeniden oynatma yığınındaki Jaeger v3, OpenSearch ve Prometheus'tan ham kayıt |
| `METRIC_NAMES` | Tek ad tablosu (`query.py`): OTel metrik adı → (OTLP türü, Prometheus adı); `storage_check.METRICS` bundan türetilir |
| `list_services` | Sorgu: vakadaki servisler (izlerdeki `service.name` ∪ metriklerdeki `container.name`, araçlar ve rutin servisler hariç) ve her birinde hangi sinyal var |
| `metric_series` | Sorgu: servis × metrik × aralık kovalı seri (`cpu_pct`, `mem_mb`, `net_rx_bytes_per_s`, `net_tx_bytes_per_s`, `requests`, `errors`, `error_rate`, `p95_ms`, `p99_ms`) |
| `search_spans` | Sorgu: süzgeçli span arama (servis, işlem, durum, en kısa süre, aralık, adet sınırı); başlangıç sırasıyla, `total` ve `truncated` ile |
| `get_trace` | Sorgu: bir izin snapshot'taki bütün span'leri, span özeti alanlarıyla |
| `search_logs` | Sorgu: süzgeçli log arama (servis, en düşük önem numarası, tam mesajda metin, aralık, adet sınırı); zaman sırasıyla |
| `service_dependencies` | Sorgu: aralıkta çağıran → çağrılan kenarları, çağrı ve hata sayısıyla |
| `tools/query_compare.py` | P2a karşılaştırma betiği: vaka başına yeniden oynatma ve aynı çağrıların dosya ↔ canlı karşılaştırması (LLM'siz) |
| `Store` | Okuyucu arayüzü (`query.py`): `window`, `names`, `spans`, `trace`, `logs`, `metric_points`; `FileStore` ve `LiveStore` uyar |
| `Span`, `LogRecord`, `MetricPoint` | Depolamadan bağımsız ham kayıt türleri (`query.py`); log ve metrik zamanı ms'ye indirilmiş |
| `otlp_value`, `span_from_otlp`, `log_from_otlp` | OTLP JSON → Python değeri / ham kayıt; dosya ve Jaeger ortak kullanır (enum'lar sayı ya da dizgi) |
| `to_ms_ns`, `read_window` | Zamanı ms'ye indirir (yine ns) / `window.json`'dan snapshot penceresi `[start, end)` ns |
| `span_summary` | Span'in sorgu çıktısındaki sözlüğü (`trace_id`, `span_id`, `parent_span_id`, `service`, `operation`, `kind`, `start_ns`, `duration_ms`, `status`, `status_code`, `peer`, `error_text`) |
| `CONTAINER_SERIES`, `SPAN_SERIES`, `SERIES` | `metric_series`'in metrikleri: konteyner metriklerinden (OTel adı, hesap, ölçek) / gelen span'lerden / ikisi birlikte |
| `EXCLUDED` | `TOOLING_CONTAINERS` ∪ `ROUTINE_SERVICES`; altı sorguda dışlanır, sorulursa hata |
| `STATUS_CODE_KEYS`, `PEER_KEY`, `SPAN_STATUS` | Span özetinde durum kodu anahtarları (sırayla ilk bulunan) / karşı taraf (`server.address`) / durum adı → kod (`unset` 0, `ok` 1, `error` 2) |
| `SupersetStore`, `CPU_REL_TOL` | Yalnız testte (`test_query.py`): süzgeç kullanmayan okuyucu / `cpu_pct` P1 eşitliğinde göreli tolerans 1e-4 |
| `start_ns`, `end_ns`, `duration_ms`, `points`, `caller`, `callee`, `calls`, `errors`, `operation`, `kind` | Sorgu çıktı alanları: kırpılmış aralık / span süresi ms / `[kova başı, değer]` listesi / bağımlılık kenarı ve sayıları / span adı ve türü (OTLP sayısı) |
| `replay_case`, `storage_check.py replay-case <snapshot> [--keep-up]` | P2a: tek pilot / dev snapshot'ını boş yeniden oynatma yığınına oynatır, D3 şartlarını + örnek reddini + yığının kendi telemetrisini denetler, canlı okuyucuyla duman sayımı yapar, sonda `down -v` (`--keep-up` ile yığın açık kalır); kayıt `storage_runs/<UTC>-replay-case-<vaka>/replay_case.json` |
| `jaeger_raw_slice` | `store_live.py`: Jaeger v3'ten bir servis ve zaman diliminin ham span'leri; arama derinliğine takılınca ikiye böler, 1 sn'de hata |
| `parse_time_ns`, `LOG_SOURCE`, `PAGE_SIZE` | `store_live.py`: OpenSearch `@timestamp` → ns / OpenSearch'ten istenen alanlar / tek aramada en çok kayıt (10.000) |
| `SAMPLE_REJECTS`, `EXEMPLAR_REJECTS`, `sample_rejects_ok` | `storage_check.py`: Prometheus'un örnek reddetme sayaçları / exemplar reddi sayacı (yalnız kayıt) / şart: üç sayaç var ve 0 (DECISIONS 2026-11-10) |
| `FakeBackends`, `storage_check_dataset`, `STORAGE_CHECK_EXPECTED` | Yalnız testte (`test_store_live.py`): `127.0.0.1`'de sahte Jaeger / OpenSearch / Prometheus / `storage_check` testinin verisi / değişiklik öncesi koddan kaydedilen çıktı |
| `sample_rejects`, `exemplar_rejects`, `own_telemetry_extra`, `smoke` | `replay_case.json` alanları: örnek reddi sayaçları / exemplar reddi / canlıda olup dosyada olmayan adlar / canlı okuyucunun duman sayımları ve süreleri |
| `call_list`, `run_call`, `ranges`, `FUNCS`, `RANGE_NAMES` | `query_compare.py`: vakanın onaylı çağrı listesi (A / B / C aralıkları) / çağrıyı bir okuyucuda koşup JSON çıktı (hata da çıktı) / aralıklar / ad → sorgu fonksiyonu |
| `STEP_S`, `MIN_DURATION_MS`, `SEVERITIES`, `TEXTS`, `ERROR_TRACES_MAX`, `SAMPLE_TRACES` | Çağrı listesinin sabitleri: kova 60 sn, en kısa süre 100 ms, önem 9 / 13 / 17, metin "error" / "fail", hata izleri en çok 200, örnek iz 50 |
| `first_diff`, `diff_paths`, `digest` | İki JSON çıktının ilk farkı / bütün fark yollarının sayımı (indeksler `[]`) / sha256 |
| `raw_compare`, `only_file`, `only_live`, `changed_ids`, `changed_fields`, `ids_only_file`, `ids_only_live` | Ham kayıt karşılaştırması (C) ve alanları: çoklu küme farkı / aynı kimlikte farklı kayıt sayısı ve değişen alanlar / yalnız bir tarafta olan kimlikler |
| `compare_once`, `compare_case`, `OUT_ROOT` | Tek deneme (oynatma + karşılaştırma + sızıntı + OOM denetimi) / vaka (onaylı yeniden deneme kuralıyla) / kayıt kökü `~/cerebrum2/p2a_compare/` |
| `query_compare.py run`, `query_compare.py report` | Karşılaştırma koşusu (`--set pilot\|dev` ya da `--cases`) / koşu kayıtlarından `results/p2a_compare.md`, `.json` |
| `case.json`, `calls.jsonl`, `run.json`, `git_sha`, `git_dirty` | Karşılaştırma kayıtları: vaka özeti / çağrı başına eşitlik, sha256, süre, fark / koşu özeti, kodun sha'sı ve `src`, `tools`'ta commit'siz değişiklik var mı |
| `JAEGER_TRANSFORMS` (`zero_duration`, `error_tag`), `jaeger_like_store`, `classify_differences`, `unexplained` | Jaeger'in okurken yaptığı dönüşümler (sıfır süre → +1 ns; `error="true"` → hata durumu) / bu dönüşümleri uygulayan dosya okuyucusu / farklı çağrının türünü kodla bulan işlev / hiçbir dönüşümle eşitlenmeyen fark |
| `build_report`, `render_report` | Rapor verisi (`.json`) / rapor metni (`.md`) |
| `undo_jaeger_error_tag` | `store_live.py`: Jaeger'den gelen span'in durumu hata ve `error` özniteliği metin `"true"` duruyorsa durumu belirtilmemiş sayar (DECISIONS 2026-11-12, seçenek C) |
| `jaeger_quirks` | Yalnız testte: sahte Jaeger'in gerçek Jaeger'in dönüşümlerini taklit etmesi |
| `agent_tools.py` (`TOOLS`, `run_tool`, `ToolResult`) | P2b ajan araçları: altı aracın modele görünen tanımları (ad → açıklama, parametreler) / aracı bir okuyucuda koşup metne dökme (hesap `query.py`'de; parametre çevirisi, doğrulama, metin biçimi, token sınırı) / araç sonucu (metin, satır sayısı, kesildi mi, hata mı) |
| `methods/agent.py` (`agent_method`, `ACTION_SCHEMA`, `MAX_TOOL_CALLS`, `TOOL_RESULT_TOKENS`, `fit_history`, `END_REASONS`) | P2b ajan döngüsü: koşu bağlam yöneticisi (`llm_method` gibi) / her turun katı JSON eylem şeması / en çok araç çağrısı (8) / araç sonucu token sınırı / geçmişi 6K'ya kırpma / bitiş nedenleri |
| `END_REASONS` değerleri | `answer`, `step_limit`, `budget`, `schema_action`, `schema_answer`, `no_answer` |
| `evaluate run --method agent`, `tools/agent_live.py` | Ajanın dosya modunda koşusu / canlı modda vaka başına `replay_case` + ajan (`LiveStore`) + `down -v` |
| `turns.jsonl`, `tool_outputs/`, `end_reason`, `n_tool_calls`, `n_requests` | Ajan koşu kaydı: vaka × tur kaydı / modele giden araç çıktılarının metni (sızıntı taraması, yeniden kurma) / satırda bitiş nedeni, araç çağrısı ve istek sayısı |
| `reason`, `action`, `tool`, `args`, `from_min`, `to_min`, `min_level`, `step_s` | Modele görünen alanlar: eylemin kısa gerekçesi / `call_tool` ya da `answer` / araç adı / parametreler (düz, kullanılmayan `null`) / alarma göre dakika / en düşük önem (`info`, `warn`, `error`) / seri kovası (sn) |
| `LOG_LEVELS` | `agent_tools.py`: modele görünen log önemi adları → önem numarası (`info` 9, `warn` 13, `error` 17); girdi seviyeleriyle (`LEVELS`) karışmasın diye ayrı ad |
| `results/p2c0_pilot` (`.json`, `.md`) | P2c-0 pilot tasarım turunun raporu: eski (P2b) ve yeni pilot yan yana; `tools/agent_report.py --report p2c0` (Eren onaylı) |
| `REPORTS`, `--report` | `tools/agent_report.py`: rapor adı → çıktı ve 4B kuralının koşusu / hangi raporun üretileceği (`p2b` ya da `p2c0`; verilmezse `p2b`) (Eren onaylı) |
| `ALL_SERVICES_STEP_S` | `agent_tools.py`: servissiz `metric_series`'in (bütün servisler, servis başına bir satır) varsayılan kova adımı, 300 sn; pilotta 225 çağrıda hiçbir servis satırı 700 token yüzünden düşmeyen en küçük ölçülen adım (P2c-0, Eren onaylı) |
| `FETCH_LIMIT`, `ARG_FIELDS`, `KIND_TEXT`, `STATUS_TEXT`, `UNITS`, `SERIES_DIGITS`, `ERROR_CHARS`, `rel_time` | `agent_tools.py`: araç başına sorgudan istenen en çok kayıt (500) / eylem şemasının 11 düz alanı / span türü ve durum metni / seri birimleri / yuvarlama basamakları / span hata metni uzunluğu (120) / zamanı alarma göre `T±mm:ss.mmm` yazan işlev |
| `response_format`, `validate` | `llm_client.chat` / `request_body` / `parse_content` parametreleri: yanıt biçimi ve cevap doğrulayıcısı; verilmezse P1'in cevap şeması ve `validate_answer` |
| `P1_BODY_SHA256` | Yalnız testte (`test_llm_client.py`): P1 istek gövdesinin beş modelde değişiklik öncesi koddan kaydedilmiş sha256'ları |
| `run_case`, `validate_action`, `build_messages` (ajan), `call_text` | `methods/agent.py`: bir vakanın ajan döngüsü / eylemin kod denetimi / mesaj listesini kurma (sistem, görev, adımlar, isteğe bağlı son mesaj) / araç çağrısının metni (`tool(arg=değer, ...)`) |
| `ACTION_FORMAT`, `TASK_TEMPLATE`, `RESULT_TEMPLATE`, `ANSWER_TURN`, `DROPPED`, `ROOT_DEFINITION`, `ANSWER_INSTRUCTIONS` | Eylem şemasının istek biçimi / istem parçaları: görev mesajı, araç sonucu, cevap turu, düşen sonucun izi, P1'den birebir kök tanımı ve cevap talimatı (Eren onaylı, sha256 testte) |
| `tool_definitions`, `task_message`, `answer_message` | İstem metnini üreten işlevler (araç tanımları `TOOLS`'tan) |
| `model_s`, `wait_s` | Ajan satırı: model istek süreleri toplamı / istek aralığı beklemesi (`duration_s`'ye girmez) |
| `kind`, `dropped`, `call`, `tool_output_sha256`, `tool_output_tokens`, `tool_lines_shown`, `tool_lines_total`, `tool_truncated`, `tool_error`, `store_error` | `turns.jsonl` alanları: tur türü (`action` / `answer`) / ize inen adımlar / araç çağrısının metni / modele giden çıktının sha256'sı ve token'ı / gösterilen ve toplam satır / kesildi mi / araç hatası mı / okuyucunun altyapı hatası |
| `append_agent_case` | `evaluate.py`: ajan vakasının kaydı (satır + `turns.jsonl` + `tool_outputs/<vaka>.jsonl`); dosya modu (`_run_agent`) ve canlı mod (`tools/agent_live.py`) aynı işlevi kullanır |
| `replay_dir`, `attempts_live`, `jaeger_peak_mib`, `live.json` | Canlı mod ajan satırının alanları (vakanın `replay_case` kaydı, kaçıncı denemede geçtiği, Jaeger bellek tepesi oynatma / ajan) / vaka başına deneme kayıtları |
| `GEMINI_RETRY_WAITS` | `llm_client.py`: Gemini'de taşıma hatasında yeniden deneme beklemeleri (30, 60, 120 sn; en çok 3 yeniden deneme); yerel ve Groq `RETRY_WAIT` ile bir kez (P2c, Eren onaylı) |
| `tools/agent_compare.py` | P2c çağrı düzeyi dosya ↔ canlı karşılaştırması ve 4B "çıktı aynı, model ayrıştı" denetimi (Eren onaylı) |
| `results/p2c_dev_calls.json` | `agent_compare.py`'nin dev çıktısı; rapor oradan okur (Eren onaylı) |
| `p2c_dev` (`results/p2c_dev.json`, `.md`) | P2c dev raporunun adı: `tools/agent_report.py --report p2c_dev` (Eren onaylı) |
| `sign_test` | `agent_report.py`: eşleştirilmiş kesin işaret testi, iki yönlü (p = 2 · P[Bin(b + c; 0,5) ≤ min(b, c)], en çok 1) (Eren onaylı) |
| `tools/agent_error_analysis.py` | P2 hata analizi: seçim, okuma dosyası, tohumlu 10 satır, özet (Eren onaylı) |
| `results/p2c_error_labels.json`, `results/p2c_error_summary` (`.md`, `.json`) | P2 hata analizinin etiket dosyası ve özeti (Eren onaylı) |
| `build_p2c0`, `render_p2c0`, `all_services_calls` | `agent_report.py`: P2c-0 raporunu kuran / yazan işlevler; yeni koşulardaki servissiz `metric_series` çağrılarının sayımı (Eren onaylı) |
| `DEV_RUNS`, `DEV_MODELS` | `agent_report.py`: P2c dev koşuları (anahtar → klasör, etiket; koşulardan sonra doldurulur) / model → (dosya, canlı) koşu anahtarı (Eren onaylı) |
| `DEV_INTERRUPTED` | `agent_report.py`: canlı dev koşusunun teknik kesintileri (Gemini klasörü, 4B klasörü, oynatılan vaka, neden); puanlanmaz, raporun "Teknik kesinti" satırı buradan (Eren onaylı, 2026-11-15) |
| `ALPHA`, `paired` | `agent_report.py`: işaret testinin eşiği (0,05, iki yönlü p < 0,05) / aynı vakalarda iki tarafın eşleştirilmiş okuması (yalnız sol, yalnız sağ, p, okuma) (Eren onaylı) |
| `retry_wait_s`, `retries` | `agent_report.py`: bir isteğin yeniden deneme beklemesi deneme sayısından, sağlayıcıya göre / koşunun yeniden deneme sayımı (Eren onaylı) |
| `p1_dev_rows`, `build_p2c_dev`, `render_p2c_dev` | `agent_report.py`: bir modelin P1 dev satırları (`results/p1_runs.json`, yalnız dev) / P2c dev raporunu kuran ve yazan işlevler (Eren onaylı) |
| `KNOWN`, `read_run`, `classify_call`, `compare_calls`, `model_divergence` | `agent_compare.py`: bilinen tek fark türü (`zero_duration`) / koşu kaydını okuma / bir canlı çağrının sınıfı / koşunun bütün çağrıları / 4B "çıktı aynı, model ayrıştı" denetimi (Eren onaylı) |
| `QUESTIONS`, `questions_sha256` | `agent_error_analysis.py`: 12 tuzağın uyarlanmış soruları, DECISIONS 2026-11-14 satırından aynen / metnin sha256'sı (Eren onaylı) |
| `RUN_KEYS`, `CODED`, `READ`, `TRAPS` | `agent_error_analysis.py`: resmî dosya koşularının `DEV_RUNS` anahtarları / kodla sayılan tuzaklar / okuyarak etiketlenen tuzaklar / bütün uygulanan tuzaklar (T10 hariç) (Eren onaylı) |
| `kind_of`, `coded`, `load_run`, `T2_root_in_outputs` | `agent_error_analysis.py`: çağrının telemetri türü / kodla tuzaklar / koşunun dev vakaları / T2'nin yan sayısı: kök adı bir araç çıktısında geçti mi (Eren onaylı) |
| `containers`, `mem_available_min_mib` | `live.json` deneme alanları (P2c `agent_live.py`): modelden sonra konteyner durumları (yığın + `aiops-llm`) / ajan evresinde makinenin en düşük `MemAvailable`'ı (Eren onaylı) |
| `server_started_utc`, `llm_mem_mib` | `live.json` deneme alanları (P2c canlı kararı, DECISIONS 2026-11-15): o denemede yerel sunucunun yeniden açıldığı an (UTC) / `aiops-llm` konteynerinin belleği {start: ilk modelden önce, end: son modelden sonra}, MiB; yalnız oynatma geçtiyse (Eren onaylı, 2026-11-15) |
| `--final-test` (`agent_live.py`, `agent_compare.py`) | P2d: yalnız test vakalarını açan bayrak (`evaluate`'teki adla aynı); varsayılan pilot / dev, heldout hiç (Eren onaylı) |
| `--set test` (`agent_error_analysis.py`, `error_analysis`) | P2d: hata analizinin test setine uygulanması; varsayılan dev (Eren onaylı) |
| `--report p2d`, `build_p2d`, `render_p2d` | `agent_report.py`: P2d test raporu (yalnız toplam) ve onu kuran / yazan işlevler (Eren onaylı) |
| `TEST_RUNS`, `TEST_INTERRUPTED` | `agent_report.py`: P2d test koşuları (anahtarlar `DEV_RUNS`'taki gibi; koşulardan sonra dolar) / test koşularının teknik kesintileri (Eren onaylı) |
| `results/p2d_test` (`.md`, `.json`), `results/p2d_test_calls.json` | P2d test raporu / test canlı koşusunun çağrı düzeyi karşılaştırması (Eren onaylı) |
| `results/p2d_error_labels.json`, `results/p2d_error_summary` (`.md`, `.json`) | P2d ajan test hata analizinin etiketleri ve özeti (Eren onaylı) |
| `results/p1_test_error_labels.json`, `results/p1_test_error_summary` (`.md`, `.json`) | P2d P1 test hata analizinin etiketleri ve özeti (Eren onaylı) |
| `set_labels`, `QUESTIONS_SHA256`, `FILES` | `error_analysis`: bir setin etiketleri (test yalnız açıkça) / P1e sorularının donmuş sha256'sı / set → etiket ve özet dosyaları (ajan aracında da `FILES`) (Eren onaylı) |
| `dev_test_reading`, `p1_info` | `p2d` rapor JSON alanları: iki dosya satırının dev–test Fisher okuması (`results.dev_test_reading`) / P1 gpt-oss ve 9B bilgi satırları (Eren onaylı) |
| `tools/live_demo.py` (`run`, `list`) | Canlı demo komutu: kabul listesindeki hata ya da senaryoyu ana yığına enjekte eder, 10 dk sonra ajanı canlı uçlarla çalıştırır, hatayı geri alır, sızıntıyı tarar / kabul listesi (Eren onaylı 2026-11-19; `serve` 4. maddede) |
| `MAIN_ENDS` | `store_live.py`: ana (canlı demo) izleme yığınının uçları (Jaeger frontend-proxy üzerinden, OpenSearch, Prometheus); `REPLAY_ENDS`'in eşi (Eren onaylı) |
| `demo_runs/<UTC>-demo/` (`DEMO_RUNS`) | Canlı demo kayıtlarının klasörü, git dışı (`~/cerebrum2/demo_runs`): `run.json`, ajan kaydı, `window.json` (Eren onaylı) |
| `NEXT_STEPS` | `tools/live_demo.py`: sonraki adım kural tablosu (veritabanı, kaynak, hata, gecikme, cevap yok, insan incelemesi; ilk eşleşen); girdi 1. adayın canlı veriden kurulan satırında yanan sinyaller (`signals.signals`, güç ≥ 1) (Eren onaylı 2026-11-19) |
| `deploy/otel-demo/grafana/` (`aiops-demo.json`) | Canlı demo Grafana panosu (uid `aiops-demo`; istek hızı, hata oranı, p95, konteyner CPU, bellek; servis seçici); `live_demo.py` her koşuda API ile yükler (Eren onaylı 2026-11-19, seçenek A) |
| `serve` (`tools/live_demo.py`), `tools/live_demo_page.html` | Canlı demo web arayüzü (FastAPI, yalnız `127.0.0.1`, varsayılan port `8765`) / arayüzün tek sayfası (dış kaynak yok) (Eren onaylı 2026-11-19) |
| `X-Demo-Token` | `serve`'ün başlatma ve durdurma uçlarının istediği belirteç başlığı (açılışta rastgele, adreste `?t=`) (Eren onaylı) |
| `demo` (pyproject grubu) | Web arayüzünün isteğe bağlı paketleri: `fastapi==0.162.0`, `uvicorn==0.54.0`, `httpx==0.28.1`; CI `.[dev,demo]` ile kurar (Eren onaylı) |
| `demo_runs/.lock` (`LOCK_NAME`) | Canlı demonun süreçler arası kilidi (`fcntl.flock`): aynı anda tek `run`; alınamazsa çıkış 2, enjeksiyon yok (Eren onaylı 2026-11-19) |
| `ensure_containers()` | `tools/live_demo.py`: taban ölçüsünden önce konteyner sayısı 23 değilse collector'ı bir kez yeniden başlatır, 23'ü en çok 240 sn bekler, sonra 10 dk normal dönemi baştan bekler; gelmezse enjeksiyon yok, çıkış 2 (Eren onaylı 2026-11-20) |
| `collector_restart` (`count_before`, `count_after`), `times_utc.collector_restart`, `times_utc.containers_ready` | Canlı demo `run.json`: yeniden başlatmanın kaydı (önceki ve sonraki sayı; yeniden başlatma olmadıysa yok) / yeniden başlatma anı / sayının 23'e ulaştığı an (Eren onaylı 2026-11-20) |
| `deploy/otel-demo/otelcol-config-live.yml`, `deploy/otel-demo/compose.live.yaml` | Canlı demo katmanı: collector'ın span metriklerini 15 sn'de bir gönderen ayarı / onu collector komutuna ekleyen compose katmanı (Eren onaylı 2026-11-25) |
| `--narrowed-start` (`narrowed_start`) | `evaluate run --method agent` seçeneği, P2e B kolu: ajan görev mesajında P1'in daraltma tablosuyla başlar; `run.json` ayarında `narrowed_start: true` ve ayrı istem sha'sı (Eren onaylı 2026-11-28) |
| `NARROWED_START` | `methods/agent.py`: B kolunda görev mesajının sonuna eklenen blok kalıbı (P1'in daraltma açıklaması + "Data:" + P1'in daraltma girdisinin metni, birebir) (Eren onaylı 2026-11-28) |
| `DEMO_EXCLUDED` | `tools/live_demo.py`: kabul listesinden bilerek çıkarılan flag senaryoları → gerekçe (şimdi yalnız `paymentFailure_10pct`); vaka hattı değişmez (Eren onaylı 2026-11-27) |
| `--live`, `OTEL_COLLECTOR_CONFIG_LIVE` | `tools/otel_demo.sh up`/`config` seçeneği: canlı demo katmanını yükle (varsayılan kapalı, `--raw` ile birlikte olmaz; `live_demo` korumaları katmansız yığında durur) / `otel_demo.sh`'in katman dosyasının yolunu compose'a geçirdiği değişken (Eren onaylı 2026-11-25) |
| `P2E_MAIN_N` | `cases.py`: P2e'de değerlendirilen ana blok vaka sayısı (30); geçerli `p2e` bundan azsa `run` ve `score` hata verir (Eren onaylı 2026-11-29) |
| `_p2e_main_block` | `cases.py` iç işlevi: geçerli `p2e` etiketlerinden üretim sırasıyla (`run.times.start`) ilk `P2E_MAIN_N`'in kimlikleri; `_labels` üzerinden `run`, `score`, rapor aynı seçimi görür (Eren onaylı 2026-11-29) |
| `P2E_RUNS`, `P2E_INTERRUPTED` | `tools/agent_report.py`: P2e'nin altı koşusu (anahtar → klasör, etiket; `gemini_a`, `gemini_a2`, `gemini_b`, `gemini_p1_narrowed`, `qwen_a`, `qwen_b`) / P2e koşularının teknik kesintileri (puanlanmaz) (Eren onaylı 2026-11-29) |
| `build_p2e`, `render_p2e` | `tools/agent_report.py`: `--report p2e` hesabı (kayıt denetimi, birincil / ikincil / bilgi satırları, yalnız toplamlar) ve metni (Eren onaylı 2026-11-29) |
| `snapshots-v1` | GitHub Releases sürüm etiketi: 108 vakanın snapshot seti (tekrarlanabilirlik seviye 2), etiket main `6bff971` (Eren onaylı 2026-11-30) |
| `aiops_rca_snapshots_v1.tar.zst` | `snapshots-v1` arşivi: `~/cerebrum2/snapshots` ağacı, `tar` (sahip 0/0, ada göre sıralı) + `zstd -19`; 2 GB'ı aşarsa `.part-aa`, … (Eren onaylı 2026-11-30) |
| `aiops_rca_snapshots_v1.sha256` | arşivin (ya da parçalarının) sha256 listesi (Eren onaylı 2026-11-30) |
| `aiops_rca_snapshots_v1_files.sha256` | açılan ağaçtaki her dosyanın sha256 listesi (`./inc-…/…`, 432 satır) (Eren onaylı 2026-11-30) |
| `qwen3.5-27b` | `llm_client.MODELS` etiketi: Qwen3.5 27B `Q4_K_M` (unsloth), P3 birincil model; yalnız `--server` ile (Kaggle GPU) (Eren onaylı 2026-12-02) |
| `qwen3.5-35b-a3b` | `llm_client.MODELS` etiketi: Qwen3.5 35B-A3B `Q4_K_M` (unsloth, MoE), P3 bilgi satırı; yalnız `--server` ile (Eren onaylı 2026-12-02) |
| `--server`, `server.json` | `evaluate run` bayrağı (yalnız `--method llm`, yerel model): dışarıda açılmış llama-server'a sorar, Docker açılmaz; `server.json` (adres, llama.cpp commit'i ve derleme bayrakları, sunucu argümanları, katman satırı, GPU'lar) `run.json` `settings.server`'a, `image` boş (Eren onaylı 2026-12-02) |
| `tools/p3_kaggle.sh` | P3 Kaggle betiği: `setup` / `model` / `serve` / `run` / `pack` / `stop` (Eren onaylı 2026-12-02) |
| `server_props` | `llm_client.py`: llama-server `GET /props`; `--server` koşusunda yüklü modelin dosya adı denetimi (Eren onaylı 2026-12-02) |
| `P3_RUNS`, `P3_INTERRUPTED` | `tools/agent_report.py`: P3 satırları (anahtar → klasörler, etiket; `kaggle_27b`, `kaggle_4b`, `kaggle_9b`, `kaggle_35b_a3b`, `laptop_4b`, `narrowing`) / P3 teknik kesintileri (puanlanmaz) (Eren onaylı 2026-12-02) |
| `build_p3`, `render_p3`, `_p3_check_run` | `tools/agent_report.py`: `--report p3` hesabı (birincil / ikincil / bilgi, yalnız toplamlar), metni ve koşu kaydının kart denetimi (Eren onaylı 2026-12-02) |
| `P3_PROMPT`, `P3_SETS`, `_P3_LLM`, `_P3_ADD`, `_p3_load` | `tools/agent_report.py`: P1 istem sha256'sı / okunan setler (test, p2e) / LLM satırının modeli ve Kaggle mı / klasörler birleşirken toplanan ölçüler / bir satırın klasörlerini okuyup birleştiren iç işlev (Eren onaylı 2026-12-02) |
| `results/p3.json`, `results/p3.md` | P3 raporunun çıktıları (`--report p3`; `--check` ile bayt aynı) (Eren onaylı 2026-12-02) |
| `tests/test_agent_report_p3.py` | P3 rapor kodunun testleri (sahte koşu klasörleri) (Eren onaylı 2026-12-02) |
| `qwen3.6-27b` | `llm_client.MODELS` etiketi: Qwen3.6 27B `Q4_K_M` (unsloth), P3b bilgi satırı; yalnız `--server` ile (Kaggle GPU) (Eren onaylı 2026-12-06) |
| `qwen3.8-27b` | `llm_client.MODELS` etiketi: Qwen3.8 27B `UD-Q4_K_M` (unsloth), P3b bilgi satırı; yalnız `--server` ile (Kaggle GPU) (Eren onaylı 2026-12-06) |
| `P3B_RUNS`, `P3B_INTERRUPTED` | `tools/agent_report.py`: P3b'nin yeni koşuları (`kaggle_36_27b`, `kaggle_38_27b` → klasörler, etiket; 3.5-27B, Kaggle 4B ve daraltma referansı `P3_RUNS`'tan okunur) / P3b teknik kesintileri (puanlanmaz) (Eren onaylı 2026-12-06) |
| `build_p3b`, `render_p3b` | `tools/agent_report.py`: `--report p3b` hesabı (dört top-1 bilgi okuması, yalnız toplamlar) ve metni (Eren onaylı 2026-12-06) |
| `results/p3b.json`, `results/p3b.md` | P3b raporunun çıktıları (`--report p3b`; `--check` ile bayt aynı) (Eren onaylı 2026-12-06) |
| `tests/test_agent_report_p3b.py` | P3b rapor kodunun testleri (sahte koşu klasörleri) (Eren onaylı 2026-12-06) |
| `_P3B_LLM` | `tools/agent_report.py`: P3b satırının beklenen modeli ve Kaggle mı (`kaggle_36_27b`, `kaggle_38_27b`); P3'ün `_P3_LLM`'iyle birleşip koşu denetimine verilir (Eren onaylı 2026-12-07) |
| `llm` (argüman) | `_p3_check_run` / `_p3_load`: anahtar → (model, Kaggle mı) eşlemesi; varsayılan `_P3_LLM`, eşlemede olmayan anahtar daraltma referansı (Eren onaylı 2026-12-07) |
| `length` | `--report p3b` satır alanı: çıktı sınırında kesilen cevap sayısı (`finish_reason` `length`; daraltma satırında yok) (Eren onaylı 2026-12-07) |
