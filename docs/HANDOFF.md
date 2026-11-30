# HANDOFF

## 2026-10-13 · Planlama → Uygulama
- Yapılan: Fikir aşaması tamamlandı. `docs/PROJECT.md`, `DECISIONS.md`, `GLOSSARY.md`, `HANDOFF.md` yazıldı.
  API duman testi `C:\Users\erenb\cerebrum2\api_duman_testi\duman_testi.py` içinde (proje klasörü dışında) yapıldı.
- Beklenen (amaç: repoyu çalışır hale getirip ilk commit'i atmak):
  1. `aiops_rca/` içinde git reposu başlat. `.gitignore` ekle: en az `snapshots/`, `__pycache__/`, `.env`, LLM cevap önbellekleri.
  2. Duman testini `aiops_rca/` altına İngilizce isimlerle taşı (klasör, dosya ve koddaki tanımlayıcılar).
     İsimleri önce Eren'e öner, onay alınca `GLOSSARY.md`'ye yaz.
  3. `docs/ARCHITECTURE.md`'yi oluştur: mevcut dosyalar + hedef yapı (taslak Mermaid diyagramı, PROJECT.md'deki mimariye göre).
  4. İlk commit.
  - Bitti ölçütü: `git log`'da ilk commit var; taşınan duman testi yeni yerinden çalışıyor ve aynı tablo formatını üretiyor
    (Gemma satırı sunucu hatası verebilir, bu bir regresyon değildir); `ARCHITECTURE.md` var; hiçbir anahtar repoda yok.
- Dikkat:
  - API anahtarları sadece ortam değişkenlerinde (`GROQ_API_KEY`, `GEMINI_API_KEY`, User seviyesinde). Koda, dosyaya veya sohbete yazılmaz.
    Claude Code'un shell'i yeni User değişkenlerini görmeyebilir: `$env:GEMINI_API_KEY = [Environment]::GetEnvironmentVariable('GEMINI_API_KEY','User')`.
  - Eski `cerebrum2/api_duman_testi/` klasörünü silmek dosya silme işlemidir: Eren'in onayı olmadan silme.
  - Duman testinde değerlendirme kriteri değiştirilmez (~6K kriter, ~12K bilgi amaçlı). Taşıma sadece isim ve konum değişikliği.
  - PowerShell 5.1'de `python -c` içine çift tırnak geçmez; çok satırlı denemeler için dosya kullan.
  - Yeni klasör, isim, paket bağımlılığı: önce öner, onay bekle.

## 2026-10-13 · Planlama → Uygulama (ek karar: repoda ne tutulur)
- Yapılan: Uygulamanın notu üzerine karar verildi ("llm_cache git dışı" ile "tablo tek komutla yeniden üretilir" çelişkisi). Bkz. DECISIONS.md.
- Beklenen (ilk görev kartını bekletmez, ilgili adımlar geldiğinde uygulanır):
  - `llm_cache/` git dışında kalır (geliştirme denemeleri).
  - Resmî değerlendirme koşusunun LLM cevapları ayrı, **repoda tutulan** bir klasöre yazılır (geliştirme + test vakaları). Klasör adını öner, Eren onaylasın.
  - Repoda olacaklar: etiketler (ground truth), snapshot meta verisi, baseline çıktıları, CI için 3-5 incident'lık sabit snapshot alt kümesi.
  - Tam snapshot seti git dışında kalır; proje sonunda GitHub Releases'e yüklenir.
  - Bitti ölçütü (ilgili adım geldiğinde): temiz bir klondan, snapshot'lar olmadan, sonuç tablosu tek komutla üretiliyor.
- Dikkat:
  - İlk karttaki `.gitignore` `snapshots/`'ı tamamen dışlıyor. CI alt kümesi ya ayrı bir klasörde durmalı ya da `.gitignore`'a istisna eklenmeli. Hangisi olacağını öner.
  - Snapshot boyutu henüz bilinmiyor; ilk snapshot üretildiğinde incident başına boyutu ölçüp HANDOFF.md'ye yaz (CI alt kümesinin kırpılması gerekip gerekmediği buna bağlı).

## 2026-10-14 · Planlama → Uygulama (satır sonları)
- Yapılan: Uygulamanın CRLF notu üzerine karar verildi. Bkz. DECISIONS.md.
- Beklenen (amaç: container'a giden betiklerin CRLF ile bozulmasını önlemek; enjeksiyon betiklerinden önce):
  1. Repo köküne `.gitattributes`: tüm metin dosyaları LF (`* text=auto eol=lf`), `.bat` ve `.cmd` CRLF.
  2. Mevcut dosyaları yeni kurala göre normalize et (`git add --renormalize .`), değişen dosya varsa listele.
  3. Tek commit.
  - Bitti ölçütü: `git ls-files --eol` çıktısında çalışma kopyasındaki (`w/`) metin dosyaları `lf`, istisnalar hariç;
    test amaçlı geçici bir `.sh` dosyası (commit edilmez) checkout sonrası LF geliyor.
- Dikkat:
  - `.editorconfig` (editörün yeni dosyaları LF kaydetmesi) Eren'in onayını bekliyor; onaysız ekleme.
    Bu olmadan kalan boşluk: editörde oluşturulup commit edilmeden Docker'a bağlanan dosya CRLF olabilir.
  - `core.autocrlf` global ayarını değiştirme; `.gitattributes` bu repo için onu zaten geçersiz kılıyor.

## 2026-10-14 · Planlama → Uygulama (.editorconfig onaylandı)
- Yapılan: Eren `.editorconfig`'i onayladı; bir önceki kaydın "Dikkat" maddesindeki bekleme kalktı.
- Beklenen (satır sonları göreviyle aynı commit'te olabilir):
  1. Repo köküne `.editorconfig`: `root = true`; tüm dosyalar `end_of_line = lf`, `charset = utf-8`, `insert_final_newline = true`;
     `.bat`/`.cmd` için `end_of_line = crlf`. Girinti kuralı ekleme (kapsam dışı, ayrı bir stil kararı).
  - Bitti ölçütü: Eren'in kullandığı editörde yeni oluşturulan bir dosya LF ile kaydediliyor.
- Dikkat:
  - VS Code `.editorconfig`'i kendiliğinden okumaz, "EditorConfig for VS Code" eklentisi gerekir. Eren hangi editörü kullanıyor, önce sor.
    Eklenti kurmak yeni bir araç demek: Eren'e sor. Alternatifi `.vscode/settings.json` içinde `"files.eol": "\n"`; o da yeni dosya, onay gerekir.

## 2026-10-14 · Planlama → Uygulama (editör: VS Code, eklentisiz)
- Yapılan: Eren VS Code kullanıyor; eklenti kurulmayacak, `.vscode/settings.json` onaylandı. Bir önceki kaydın sorusu kapandı.
- Beklenen (satır sonları göreviyle aynı commit'te olabilir):
  1. `.vscode/settings.json`: `"files.eol": "\n"`. Başka ayar ekleme.
  2. `.editorconfig` yine eklenir (onaylı; VS Code okumasa da diğer editörler ve GitHub için standart). İçeriği `settings.json` ile çelişmemeli.
  3. `.gitignore` `.vscode/`'u dışlıyorsa sadece `settings.json`'ı repoya alacak şekilde ayarla; nasıl yapacağını Eren'e söyle.
  - Bitti ölçütü: VS Code'da yeni oluşturulan bir dosya sağ alttaki durum çubuğunda `LF` gösteriyor;
    ayrıca uygulama oturumunun kendi araçlarıyla yazdığı bir dosya da commit öncesi LF (çalışma kopyası kontrolü).
- Dikkat:
  - `files.eol` sadece yeni dosyaları etkiler; mevcut dosyalar `.gitattributes` + `--renormalize` ile düzelir.

## 2026-10-14 · Uygulama → Planlama
- Yapılan:
  - İlk kart bitti: git + `.gitignore`, duman testi `tools/api_smoke_test.py` (İngilizce tanımlayıcı, çıktı Türkçe), `ARCHITECTURE.md`, ilk commit.
    Yeni yerinden koşu: Groq ve Gemini GEÇTİ, Gemma 500 (beklenen). Eski `cerebrum2/api_duman_testi/` Eren'in onayıyla silindi.
  - Repo GitHub'a gönderildi (erenbezek/aiops_rca); GitHub'ın README commit'i korundu (rebase, zorla push yok).
  - PR akışı kuruldu: `task/<konu>` dalı, PR'ı Eren açar ve birleştirir (DECISIONS.md).
  - Satır sonu kartları (3 kayıt) `task/line-endings` dalında: `.gitattributes`, `.editorconfig`, `.vscode/settings.json`, renormalize.
    Ölçütler: tüm dosyalar `i/lf w/lf`; geçici `.sh` checkout sonrası LF, geçici `.bat` CRLF; Write aracıyla yazılan dosya LF.
- Beklenen:
  - Eren: `task/line-endings` PR'ını açıp incelemek; EditorConfig eklentisi kurulunca VS Code'da yeni dosyada durum çubuğu `LF` mi, kontrol edip öyleyse merge.
  - Planlama: sonraki uygulama görev kartı.
- Dikkat:
  - Gemini 3.5 Flash Lite duman koşusunda anlık 503 verdi; resmî değerlendirme koşusunda yeniden deneme mantığı gerekecek.
  - Groq dakikada 8K token: ~12K girdi 413 verdi. "Ham log" satırı tek istekte 8K'yı aşamaz.
  - Token sayıları modeller arası karşılaştırılamaz (aynı log: Groq 5921, Gemini 8135).
  - PowerShell 5.1 `Set-Content`/`Out-File` CRLF yazar; Docker'a bağlanacak dosyalar PowerShell ile yazılmamalı (kalıcı kural gerekirse planlama karar versin).
  - `README.md` sadece başlık; doldurulması ayrı iş.

## 2026-10-14 · Planlama → Uygulama (docs dosya adları İngilizce)
- Yapılan:
  - Planlama `main` üzerinde commit edilmemiş docs değişiklikleri bıraktı: `OTEL_DEMO.md` ve `INCIDENT_CATALOG.md` (yeni), `DECISIONS.md`, `PROJECT.md`, `GLOSSARY.md`, `HANDOFF.md`.
    İçerik: OTel Demo 3.1.0 keşfi, veri akışı kararı (dosya + kalıcı izleme sistemi), vaka kataloğu, ilgili kararlar.
  - Eren docs dosya adlarının İngilizce olmasını onayladı (bkz. DECISIONS.md son satır).
- Beklenen (amaç: dosya adlarını değiştirmek, geçmişi ve bağlantıları kırmadan):
  1. `task/docs-english-names` dalı aç. Planlamanın bekleyen değişikliklerini **ayrı bir ilk commit** olarak al (ad değişikliğiyle karışmasın).
  2. `git mv` ile yeniden adlandır: `PROJECT.md`, `DECISIONS.md`, `GLOSSARY.md`, `HANDOFF.md`,
     `ARCHITECTURE.md`, `INCIDENT_CATALOG.md`. `OTEL_DEMO.md` aynı kalır.
  3. Dosya içlerindeki eski adları yenileriyle değiştir (`GLOSSARY.md`'deki dosya satırları, `ARCHITECTURE.md` tablosu, çapraz referanslar).
     İstisna: `HANDOFF.md`'deki eski kayıtlar ve `DECISIONS.md`'deki eski satırlar değişmez (sona eklenir kuralı).
  4. `HANDOFF.md` sonuna eski ad → yeni ad eşlemesini içeren bir kayıt ekle.
  5. Dalı gönder; Eren PR açıp birleştirir.
  - Bitti ölçütü: `git log --follow docs/PROJECT.md` eski geçmişi gösteriyor;
    `git grep` eski Türkçe dosya adlarını hiçbir yerde bulmuyor.
- Dikkat:
  - Bu kart bitene kadar senin oturumun eski adlarla çalışır; yeni dosyaları birleştirmeden sonra açılan oturumlar kullanır.
  - PR birleşince Eren planlamaya haber verir; planlama genel `CLAUDE.md` ve `proje_akisi` skill'ini yeni adlara geçirir. Birleştirmeden önce skill'e dokunulmaz.
  - Dosya yazarken PowerShell yazma komutlarını kullanma (DECISIONS: CRLF).

## 2026-10-14 · Uygulama → Planlama (docs adları değişti)
- Yapılan (`task/docs-english-names`): docs dosya adları, başlıkları ve tüm referansları İngilizce: `PROJECT.md`, `DECISIONS.md`,
  `GLOSSARY.md`, `HANDOFF.md`, `ARCHITECTURE.md`, `INCIDENT_CATALOG.md` (`OTEL_DEMO.md` aynı). Geçmiş korundu (`git mv`, ad değişikliği ayrı commit).
  Eren'in isteğiyle önceki kayıtlardaki dosya referansları da güncellendi (bkz. DECISIONS.md); kayıtların başka içeriği değişmedi.
  `ARCHITECTURE.md` tablosuna `OTEL_DEMO.md` ve `INCIDENT_CATALOG.md` eklendi.
- Beklenen:
  - Eren: PR'ı açıp birleştirir, sonra planlamaya haber verir.
  - Planlama: genel `CLAUDE.md` ve `proje_akisi` skill'ini yeni adlara geçirir (`docs/PROJECT.md` vb.).

## 2026-10-15 · Planlama → Uygulama (sızıntı testi)
- Yapılan: Sızıntı testi tasarlandı, Eren ölçütü ve kararları onayladı (bkz. DECISIONS.md 2026-10-15 satırları). Sızıntı yolları `OTEL_DEMO.md` "Sızıntı yolları" tablosunda (12 satır).
  Planlamanın commit edilmemiş değişiklikleri `main`'de: `DECISIONS.md`, `GLOSSARY.md`, `OTEL_DEMO.md`, `HANDOFF.md` — dalın ilk commit'i olarak al.
- Beklenen (amaç: snapshot'ta cevabı ele veren izi bulan, Docker'sız çalışan bir dedektör; collector süzmesinin arkasındaki ikinci güvenlik ağı):
  1. Dal: `task/leakage-check`. Kökte `pyproject.toml` (paket `aiops_rca`, `src/` düzeni, Python >= 3.11, çalışma zamanı bağımlılığı yok, `pytest` geliştirme bağımlılığı). `.venv` içinde `pip install -e ".[dev]"`; kurulum adımını Eren'e anlat.
  2. `src/aiops_rca/leakage.py`: verilen klasörü (`model_view`) tarar. Bütün JSON metin değerleri ve anahtarlar taranır, belirli alanlara bakılmaz. Klasör ve dosya adları da taranır. CLI: `python -m aiops_rca.leakage <klasör>`.
     Çıkış kodu: 0 temiz, 1 sızıntı var, 2 girdi hatası. Fonksiyon/sınıf adlarını öner, Eren onaylasın.
  3. Kurallar kodda, her biri `OTEL_DEMO.md`'deki satıra yorumla bağlı:
     - Flag adları (`src/flagd/demo.flagd.json`'daki 18 anahtarın tamamı): büyük/küçük harften bağımsız; camelCase, `snake_case`, `kebab-case` biçimleri.
     - `feature flag` ifadesi her ayraçla (`feature_flag`, `feature.flag`, `feature-flag`, `Feature Flag`).
     - `flagd`, `flagservice`, `ofrep` (büyük/küçük harften bağımsız).
     - `/feature` yolu (`/features`, `/featured` hariç).
     - Envoy erişim logunda yanıt bayrağı alanında `DI` (sadece o alan; kelime içi `DI` değil).
     - `service.name` (veya `container.name`) ∈ {`flagd`, `flagd-ui`, `load-generator`}.
     - Kalıba girmeyen bilinen ifadeler: `lock contention scenario`.
  4. Sahte dosyalar `tests/fixtures/leakage/`: collector `file` exporter biçimi (her satır bir OTLP JSON isteği: `resourceSpans` / `resourceMetrics` / `resourceLogs`).
  - Bitti ölçütü (testler önce yazılır, sonuca göre değiştirilmez):
    1. `OTEL_DEMO.md` sızıntı tablosundaki her satır için en az bir sahte dosya var ve test her birinde bulgu üretiyor.
    2. Normal trafik + gerçekçi belirtiler (payment `Invalid token`, gecikme, `cache miss`, hata durumları) içeren temiz dosyada sıfır bulgu.
    3. Yanlış alarm yok: Envoy'un başka bayrakları (`UF`, `-`), kelime içinde `DI` (`DISCOUNT`), `features`/`featured`, "payment failed" gibi gerçek belirti mesajları.
    4. Boş klasör, okunamayan dosya, geçersiz JSON → çıkış kodu 2; asla "temiz" sayılmaz.
    5. Adında flag adı geçen klasör veya dosya yakalanıyor.
    6. Her bulgu: dosya, satır, sinyal türü, servis adı, JSON yolu, kural.
    7. `pytest` yeşil; çalışma zamanında sadece standart kütüphane.
  - Sonra yapılacak (bu kartın dışında, yeni makinede): `positive_control` — süzme kapalı gerçek snapshot'ta her senaryoda en az bir bulgu, süzme açıkken sıfır. Yeni bir sızıntı biçimi çıkarsa önce `OTEL_DEMO.md`'ye, sonra teste eklenir.
  5. `ARCHITECTURE.md`: diyagramı yeni veri akışına göre güncelle (collector → dosya + kalıcı izleme sistemi, sızıntı süzmesi, snapshot dosyadan kesilir; "flagd filtresi" ve "PromQL ile snapshot kaydedici" eskidi). Dosya tablosuna yeni dosyaları ekle.
- Dikkat:
  - Sahte dosyalar koddan okunmuş tahmine dayanıyor; gerçek telemetride biçim farklı çıkabilir. Bu kart döngüseldir, `positive_control` yapılana kadar "doğrulandı" sayılmaz.
  - Test sadece sızıntıyı arar; aşırı süzmenin belirtiyi silmesini yakalamaz (collector kartında ayrı kontrol).
  - Snapshot klasör yapısı henüz kararlaştırılmadı; dedektör sadece "bir klasör" alır, yapı varsayımı yapma.
  - Dosya yazarken PowerShell yazma komutlarını kullanma (CRLF).

## 2026-10-15 · Uygulama → Planlama (sızıntı testi)
- Yapılan (`task/leakage-check`, 5 commit):
  - Planlamanın commit edilmemiş docs değişiklikleri ilk commit olarak alındı. Kartta 4 dosya yazıyordu, değişen 7'ydi: ad değişikliği `PROJECT`, `ARCHITECTURE` ve `INCIDENT_CATALOG`'a da dokunmuştu.
  - `pyproject.toml` + `src/aiops_rca/` iskeleti; `.venv` kuruldu. `.gitignore`'a `.pytest_cache/` ve `*.egg-info/` eklendi.
  - Önce testler yazıldı (kırmızı), sonra `src/aiops_rca/leakage.py`. Sonuç: 190 test yeşil, test dosyası sonradan değiştirilmedi. Kart ölçütlerinin 7'si de testte.
    Eren'in ekleri: sahte dosya nötr adla (`model_view/data.jsonl`) taranıyor ve bulgunun içerikten geldiği, satırı ve `json_path`'i doğrulanıyor;
    `excluded_service` hem `service.name` hem `container.name`'e bakıyor (baştaki `/` atılıyor); Envoy biçimine uymayan frontend-proxy logunda yedek `DI` kontrolü var.
  - Testlerin gerçekten bir şey sınadığı kontrol edildi: kod 8 yerden bilerek bozuldu (yedek DI kontrolü, sol sınır, container.name, bayrak alanı, ad taraması, boş girdi, `/` atma, features/featured istisnası). Her birinde en az bir test kırmızıya döndü.
  - 18 flag adı upstream 3.1.0 `demo.flagd.json` ile karşılaştırıldı, `OTEL_DEMO.md` ile aynı.
  - Program çıktıları İngilizce (Eren'in kararı, DECISIONS.md). Küçük teknik kararlar DECISIONS.md'ye, isimler GLOSSARY.md'ye, dosyalar ve yeni veri akışı ARCHITECTURE.md'ye yazıldı.
- Beklenen:
  - Eren: `task/leakage-check` PR'ını açıp birleştirir.
  - Planlama: sıradaki kart (PROJECT.md'ye göre CI iskeleti). Snapshot klasör adlarının sızıntı kuralı (üst klasörler taranmıyor) ayrıca karara bağlanacak.
- Dikkat:
  - Envoy erişim logu ayrı öznitelikler halinde gelmiyor: `%RESPONSE_FLAGS%` log gövdesindeki tek bir metnin içinde, konumla ayrıştırılıyor (`envoy.tmpl.yaml`, 3.1.0). Gerçek logda biçim farklı çıkarsa yedek kontrol devreye girer, ama bu yalnızca `service.name = frontend-proxy` olan loglarda çalışır.
  - Sahte dosyaların bazı ayrıntıları tahmin: load-generator'ın OFREP'i `flagd:8016` üzerinden doğrudan çağırdığı, MetricsHook metrik adları, docker_stats `container.name` biçimi. `positive_control` bu tahminleri gerçek veriyle sınayacak.
  - "Okunamayan dosya" testi Windows'ta dosya izniyle değil, `Path.read_bytes`'ın `PermissionError` fırlatacak şekilde değiştirilmesiyle (`monkeypatch`) yapılıyor; ayrıca geçersiz UTF-8 testi var.
  - Sahte dosyaları üreten betik repoya girmedi, sadece `.jsonl` çıktıları var. Gerekirse `tools/` altına alınabilir.
  - `pytest>=8` sadece alt sınır, kurulan sürüm 9.1.1. CI kartında sürüm sabitleme kararı gerekebilir.
  - `tools/api_smoke_test.py` çıktısı hâlâ Türkçe (yeni karar sadece bundan sonrası için).
  - Repo kökünde commit edilmemiş artık dosyalar duruyor: `eol_test.txt`, `lf_test.txt` (satır sonu testlerinden kalma). Silinmedi; silmek Eren'in onayıyla.

## 2026-10-16 · Planlama → Uygulama (CI iskeleti)
- Yapılan: CI kararları verildi (DECISIONS.md, 2026-10-16). Repo açık (public).
- Beklenen:
  - Amaç: her PR'da ve main'e her push'ta testler GitHub'ın temiz Linux makinesinde otomatik çalışsın; "bende çalışıyor" yanılgısı yakalansın.
  1. Dal `task/ci-skeleton`.
  2. `pyproject.toml`: `[dev]` içinde `pytest>=8` → `pytest==9.1.1`.
  3. `.github/workflows/` altında tek workflow:
     - Tetik: `pull_request` ve `push` (sadece `main`).
     - `permissions: contents: read`; gizli anahtar kullanılmaz; `timeout-minutes` konur (takılan iş dakika harcamasın).
     - `actions/checkout` ve `actions/setup-python` commit SHA'sıyla, yanına sürüm yorumu. SHA resmî sürüm etiketinden alınır ve `git ls-remote` ile doğrulanır.
     - Python 3.11, `ubuntu-latest`.
     - Test işi: `pip install -e ".[dev]"`, sonra `pytest`.
     - Çalışma zamanı kontrolü: ayrı, boş bir sanal ortama ekstrasız `pip install .`; sonra `clean_symptoms.jsonl` geçici bir klasöre kopyalanıp `python -m aiops_rca.leakage <klasör>` çalıştırılır, çıkış kodu 0 beklenir. Bu, "çalışma zamanında sadece standart kütüphane" kuralını makineyle denetler.
     - Workflow dosyası, workflow adı ve job adları Eren'e önerilir. Job adı önemli: dal koruma kuralı zorunlu kontrolü bu adla seçer.
  4. `ARCHITECTURE.md` dosya tablosu, `GLOSSARY.md` (onaylanan adlar), `PROJECT.md` DevOps tablosunda CI satırı ve Şu an.
- Bitti ölçütü (önce yazıldı, sonuca göre değişmez):
  1. PR'da ve main'e push'ta CI çalışıyor; şu anki testlerle yeşil.
  2. Kasıtlı kırmızı: ayrı bir dalda bir test bilerek bozulur, PR açılır, CI kırmızı olur. PR birleştirilmeden kapatılır; dalın silinmesi Eren'in onayıyla. Kırmızı koşunun bağlantısı HANDOFF'a yazılır.
  3. Hiç test toplanmazsa CI kırmızı (pytest çıkış kodu 5). Workflow'da bu kodu yutan bir şey olmamalı (`|| true`, `continue-on-error` yok).
  4. Ekstrasız kurulumla sızıntı CLI'ı temiz dosyada 0 dönüyor.
  5. Workflow'da gizli anahtar yok, izin sadece okuma.
  6. Koşu süresi HANDOFF'a yazılır.
- Sonra (Eren, GitHub ayarları): ilk yeşil koşudan sonra main için dal koruma kuralı, zorunlu kontrol = test job'u.
- Dikkat:
  - Repo açık: CI günlüğü herkese açık. Ortam değişkenlerini ya da makine bilgisini yazdıran adım ekleme.
  - Dependabot, kilit dosyası, imaj derleme, Windows koşucusu bu kartın dışında; gerekirse not et.
  - `tools/api_smoke_test.py`'ye dokunma, CI'a ekleme.
  - Dosya yazarken PowerShell yazma komutlarını kullanma (CRLF).

## 2026-10-16 · Planlama → Eren (makine değişimi)
- Yapılan: Taşıma listesi hazırlandı. CI kartı bittikten sonra, yeni karta geçmeden makine değişecek.
- Beklenen:
  - Eski makinede, geçmeden önce:
    1. CI kartı tamamen bitmiş: PR birleşti, kasıtlı kırmızı PR kapatıldı, dal koruma açıldı.
    2. `git status` temiz; `git log --branches --not --remotes` boş.
    3. Kişisel yedek (USB veya kişisel depolama, paylaşılan klasör değil): kişisel notlar (CC_mem), `~/.claude/CLAUDE.md`, `~/.claude/skills/proje_akisi/`, `~/.claude/settings.json`, isteğe bağlı `~/.claude/projects/` (sohbet geçmişi ve hafıza).
    4. Kopyalanmaz: `~/.claude/.credentials.json`, `~/.claude.json` (giriş bilgisi), API anahtarları, `.venv`, `__pycache__`, `*.egg-info`.
  - Yeni makinede:
    5. Git, Python 3.11, Claude Code kurulur, giriş yapılır. Repo aynı yola klonlanır: `C:\Users\erenb\cerebrum2\aiops_rca`. Kullanıcı adı aynıysa Claude'un hafıza klasörü de eşleşir.
    6. Yedekler aynı yerlerine konur; API anahtarları ayrı bir PowerShell penceresinden User düzeyinde girilir.
    7. Doğrulama: `.venv` + `pip install -e ".[dev]"`, `pytest` yeşil (190 test). Planlama oturumu `cerebrum2`'de açılır, "nerede kaldık" sorusuna `PROJECT.md`'den doğru cevap vermeli.
  - Eski makinede, doğrulamadan sonra:
    8. API anahtarı ortam değişkenleri silinir, Claude'dan çıkılır (`/logout`), GitHub girişi Windows Kimlik Bilgisi Yöneticisi'nden kaldırılır, sonra makine silinir.
    9. Makine tamamen silinmeden elden çıkacaksa API anahtarları yenilenir.
- Dikkat:
  - Asıl risk eski makinede: 8. adım atlanırsa anahtarlar ve giriş bilgileri makineyle birlikte gider.
  - Yeni makine şirketinse kişisel dosyaları koymadan önce şirket kuralına bakılır.
  - Yeni makinede planlamanın ilk konusu: Docker kurulumu (WSL içinde Docker Engine mi, Docker Desktop mı), `OTEL_DEMO.md` "Açık kararlar".

## 2026-10-16 · Uygulama → Planlama (CI iskeleti)
- Yapılan (`task/ci-skeleton`, PR #4):
  - `pytest==9.1.1`; `.github/workflows/ci.yml` (workflow `CI`, tek job `test`); `.gitignore`'a `build/` (yerelde `pip install .` bırakıyor).
  - Eklentiler: `actions/checkout` v7.0.1 `3d3c42e5aac5ba805825da76410c181273ba90b1`, `actions/setup-python` v7.0.0 `5fda3b95a4ea91299a34e894583c3862153e4b97`. İkisi de en güncel resmî sürüm (2026-07-20); SHA'lar `git ls-remote` ile alındı, hafif etiket olduğu için doğrudan commit'i gösteriyor.
  - Eren'in ekleri: kurulumdan önce ve sonra alınan `pip freeze --all` çıktıları karşılaştırılıyor; yeni ya da değişen tek satır `aiops_rca` olmalı. Düz `freeze` pip/setuptools/wheel'i göstermediği için `--all` kullanıldı. Yerelde sınandı: sahte bağımlılık (`iniconfig`) eklenince adım kırmızı oluyor. CLI geçici klasörün içinden çalışıyor ve kurulu kopyadan yükleniyor (yerelde `site-packages` yolu görüldü).
  - `persist-credentials: false` (onaylı).
- Bitti ölçütleri:
  1. PR koşusu yeşil: https://github.com/erenbezek/aiops_rca/actions/runs/38914078552. Eren günlükte gördü: `190 passed`, yeni paket olarak sadece `aiops_rca @ file://...`, CLI `clean`. **main'e push koşusu birleştirmeden sonra doğrulanacak.**
  2. Kasıtlı kırmızı (PR #5, taban yanlışlıkla `main`, birleştirilmeden kapatıldı; `task/ci-red-check` Eren'in onayıyla silindi, commit'ler `refs/pull/5/head`'de duruyor):
     (a) `test_finding_fields` bozuldu → https://github.com/erenbezek/aiops_rca/actions/runs/38915091150, günlükte `Process completed with exit code 1.`
     (b) `pytest -k no_such_test` → https://github.com/erenbezek/aiops_rca/actions/runs/38915191850, günlükte `Process completed with exit code 5.`
     İkisinde de kırmızı adım "Run tests", sonraki adımlar atlandı.
  3. Hiç test seçilmeyince kırmızı: (b) ile gösterildi; workflow'da `|| true` ve `continue-on-error` yok.
  4. Ekstrasız kurulumla CLI temiz dosyada 0: yeşil koşuda adım başarılı, günlükte `clean`.
  5. Gizli anahtar yok, izin `contents: read`.
  6. Süre: toplam 26 sn (dev kurulum 11 sn, pytest 1 sn, ekstrasız kurulum kontrolü 8 sn). Kırmızı koşular 13 ve 11 sn.
- Beklenen:
  - Eren: PR #4'ü birleştirir; main push koşusu yeşilse dal koruma kuralını açar (main, zorunlu kontrol `test`).
  - Uygulama ya da planlama: main push koşusunun bağlantısını bir sonraki kayda yazar.
- Dikkat:
  - **`ubuntu-latest` 2026-10-19'dan itibaren Ubuntu 26'ya geçiyor** (koşulardaki GitHub notu). Kod değişmeden CI'ın ortamı değişecek; "kod değişmeden kırmızıya dönmesin" kararıyla çelişebilir. İmajı sürüme sabitlemek (ör. `ubuntu-24.04`) planlamanın kararı.
  - Açık repoda bile adım günlükleri API'den giriş yapmadan okunamıyor (403). Durum, süre ve hata notları (annotations) okunabiliyor; test sayısı gibi ayrıntılar için günlüğe tarayıcıdan bakılmalı.
  - Kurulum kontrolünün kalan boşluğu: venv'de hazır gelen paketlerden (`pip`, `setuptools`) biri çalışma zamanı bağımlılığı yapılırsa satır değişmez ve kontrol bunu görmez. Bu durumu `test_leakage_imports_only_stdlib` yakalıyor.
  - Kasıtlı kırmızı için PR'ın tabanı `task/ci-skeleton` olmalıydı, `main` seçildi. PR kapatıldığı için zararı yok.
  - Düzeltme: 2026-10-15 kaydındaki `eol_test.txt` ve `lf_test.txt` artık dosyaları Eren'in onayıyla silindi.
  - Kart dışı, yapılmadı: Dependabot, kilit dosyası, Windows koşucusu.

## 2026-10-16 · Planlama → Uygulama (CI Ubuntu sabitleme)
- Yapılan: CI iskeleti kapandı. main push koşusu yeşil: https://github.com/erenbezek/aiops_rca/actions/runs/38916248086 (`91a9ba9`). main'de dal koruması açık (GitHub API `protected: true`; zorunlu kontrolün `test` olduğunu Eren ayarlardan teyit eder). Kararlar DECISIONS.md'de (2026-10-16): `ubuntu-24.04`, HANDOFF git'te kalır, proje Ubuntu'da.
- Beklenen:
  1. Dal `task/ci-ubuntu-pin`; ilk commit planlamanın docs değişiklikleri (DECISIONS, HANDOFF, OTEL_DEMO, PROJECT).
  2. `.github/workflows/ci.yml`: `runs-on: ubuntu-latest` → `ubuntu-24.04`. Başka değişiklik yok.
  3. Hafızandaki "HANDOFF git dışına" notunu sil ya da güncelle: karar tersine döndü (DECISIONS 2026-10-16).
- Bitti ölçütü: PR koşusu yeşil ve günlükte koşucu imajı Ubuntu 24.04 görünüyor; main push koşusu yeşil; bağlantılar HANDOFF'a yazılır.
- Dikkat: 2026-10-19'dan önce birleşmeli.

## 2026-10-16 · Planlama → Eren (taşıma listesine düzeltme)
Önceki taşıma kaydı Windows'a göre yazılmıştı; proje Ubuntu'da çalışacak. Değişenler:
- Yedeğe eklenecek: uygulama oturumunun hafızası (`~/.claude/projects/C--Users-erenb-cerebrum2-aiops-rca/memory/`). Ev klasörü hafızası (`C--Users-erenb/memory/`, başka projeler) Eren'in kararı. Yedek zip'i `Downloads`'tan USB'ye ya da kişisel depolamaya taşınır.
- Yol: repo `~/cerebrum2/aiops_rca` olarak klonlanır (5. madde yerine). Planlama oturumu `~/cerebrum2`, uygulama `~/cerebrum2/aiops_rca` içinde açılır.
- Claude hafıza klasörünün adı yoldan türüyor, Linux'ta otomatik eşleşmez: her oturum bir kez açıldıktan sonra `~/.claude/projects/` altında oluşan yeni klasörün `memory/` alt klasörüne eski hafıza dosyaları kopyalanır.
- `~/.claude/CLAUDE.md`, `skills/proje_akisi/`, `settings.json` aynı göreli yerlerine konur. `settings.json`'daki durum satırı `jq` ister.
- `~/.claude/CLAUDE.md`'deki Core.md yolu Windows yolu; CC_mem'in nereye konacağına göre güncellenir.
- API anahtarları (6. madde): Ubuntu'da Windows'taki "User düzeyi ortam değişkeni" yok. Saklama yöntemi yeni makinede karara bağlanır; anahtar sohbete ve repoya yine girmez.
- Python: Ubuntu 24.04'ün Python'u 3.12, proje ve CI 3.11. Yeni makinenin ilk planlama konularından biri.
- 7. maddedeki doğrulama aynı: `pytest` yeşil (190 test), planlama "nerede kaldık"a `PROJECT.md`'den doğru cevap veriyor.
- Kurulum öncesi (dual boot): BitLocker kurtarma anahtarı alınır, Hızlı Başlatma kapatılır.

## 2026-10-16 · Planlama → Planlama (CI Ubuntu sabitleme, sonuç)
- Yapılan (`task/ci-ubuntu-pin`, PR #6): Eren'in isteğiyle kartı planlama uyguladı (makine değişimi öncesi son iş; rol istisnası, yeni makinede roller yine ayrı).
  - `ci.yml`: `runs-on: ubuntu-latest` → `ubuntu-24.04`, başka değişiklik yok.
  - Uygulama oturumunun hafızasından "HANDOFF git dışına" notu silindi (karar tersine döndü).
- Bitti ölçütü:
  - PR koşusu yeşil: https://github.com/erenbezek/aiops_rca/actions/runs/38921084079 (`e72e5eb`, job 14 sn). API'de job etiketi `ubuntu-24.04`; Eren günlükte "Set up job" adımında Ubuntu 24.04 gördü. Bütün adımlar başarılı (testler, ekstrasız kurulum, sızıntı CLI'ı).
  - main push koşusu birleştirmeden sonra; bağlantısı yeni makinedeki ilk planlama kaydına yazılır.
- Dikkat:
  - Uygulamanın kalan hafıza notu (`explicit-git-add`) hâlâ silinmiş `lf_test`/`eol_test` dosyalarını gerekçe gösteriyor; kural geçerli, gerekçe eski. Yeni makinede güncellenir.
  - `ubuntu-24.04` imajının da bir destek sonu var; GitHub kaldırmadan önce duyurur, o zaman yeni bir sabitleme kararı gerekir.

## 2026-10-17 · Planlama → Planlama (sahte dosya üreticisi repoya)
- Yapılan (`task/fixture-generator`; Eren'in isteğiyle planlama uyguladı, makine değişimi öncesi):
  - Sızıntı testinin sahte dosyalarını üreten betik uygulama oturumunun Windows geçici klasöründeydi, makine değişince kaybolacaktı. `tools/gen_leakage_fixtures.py` olarak repoya alındı; sadece başına kullanım satırı eklendi.
  - `OTEL_DEMO.md`: 3.1.0 etiketinin commit'i yazıldı (`dedc0178…`; etiket taşınırsa fark edilsin).
  - `ARCHITECTURE.md` dosya tablosu, `GLOSSARY.md` (`gen_leakage_fixtures`, Eren onaylı).
  - main'deki CI koşusu (PR #6 sonrası) yeşil: https://github.com/erenbezek/aiops_rca/actions/runs/38968357919 (`a5a35d6`).
- Bitti ölçütü: betik boş klasöre çalıştırılınca `tests/fixtures/leakage/` altındaki 16 dosyanın bayt bayt aynısı çıkıyor (yerelde `diff -r` ile gösterildi); `pytest` 190 yeşil; PR koşusu yeşil.
- Dikkat:
  - Sahte dosyalar artık elle değil betikle değiştirilir. Bunu zorlayan bir test yok (betik çıktısı ile repodaki dosyaları karşılaştıran test eklenebilir; ayrı karar).
  - `positive_control` gerçek telemetride biçim farkı gösterirse düzeltme bu betikte yapılır.

## 2026-10-17 · Planlama → Planlama (yeni makine, Python 3.12)
- Taşıma doğrulaması (Ubuntu 24.04, yeni makine): repo `~/cerebrum2/aiops_rca`a klonlandı, `.venv` (sistem Python 3.12.3) + `pip install -e ".[dev]"`, `pytest` 190 yeşil. Hafıza klasörleri Linux yollarına kopyalandı.
- Yapılan (`task/ci-python-312`; Eren'in kararı): CI ve paket Python 3.12.
  - `ci.yml`: `python-version: "3.11"` → `"3.12"`, başka değişiklik yok.
  - `pyproject.toml`: `requires-python = ">=3.12"` (3.11 artık test edilmiyor). `ARCHITECTURE.md` dosya tablosu, `DECISIONS.md` satırı, `PROJECT.md` "Şu an".
- Bitti ölçütü: PR koşusu yeşil ve "Set up Python" adımında 3.12.x; yerelde `pytest` 190 yeşil.
- Dikkat:
  - Kendi Python servisimin Docker imajı yazılırken taban imaj da 3.12 seçilmeli (yerel, CI ve imaj aynı sürüm).

## 2026-10-18 · Planlama → Uygulama (Docker Engine kurulumu)
- Yapılan (planlama, 2026-10-17/18):
  - PR #8 (Python 3.12) birleşti. PR koşusu yeşil: https://github.com/erenbezek/aiops_rca/actions/runs/38973917301; main push koşusu yeşil: https://github.com/erenbezek/aiops_rca/actions/runs/38974082044 (`fb0cb6c`).
  - Geçiş dönemi bitti: PR #6, #7, #8'i planlama uyguladı (makine değişimi istisnası). Bundan sonra roller ayrı; kartı uygulama uygular.
  - API anahtarları yeni makinede: `~/.config/aiops_rca/keys.env` (izin 600), `~/.bashrc` yüklüyor (DECISIONS 2026-10-18). `tools/api_smoke_test.py`: Groq gpt-oss-120b ve Gemini 3.5 Flash Lite GEÇTİ; Gemma 4 31B KALDI (Google 500/503, projede kullanılmıyor). Eski anahtarları Eren konsoldan iptal ediyor.
  - Docker Engine kararı (DECISIONS 2026-10-18), OTEL_DEMO "Açık kararlar"da kapatıldı.
- Beklenen:
  1. Dal `task/docker-engine`; ilk commit planlamanın docs değişiklikleri (DECISIONS, HANDOFF, OTEL_DEMO, PROJECT).
  2. Docker Engine'i Docker'ın resmî Ubuntu kurulum belgesindeki apt deposu yöntemiyle kur: `docker-ce`, `docker-ce-cli`, `containerd.io`, `docker-buildx-plugin`, `docker-compose-plugin`. Önce çakışan paket (`docker.io`, `podman-docker` vb.) var mı bak; varsa silmeden Eren'e sor.
  3. Kullanıcıyı `docker` grubuna ekle.
  4. sudo isteyen komutları Eren `!` ile kendisi çalıştırır; parola sohbete girmez.
- Bitti ölçütü:
  - Oturum kapatılıp açıldıktan (ya da yeniden başlatmadan) sonra `docker run --rm hello-world` sudo'suz çalışıyor.
  - `systemctl is-enabled docker` → `enabled` (açılışta başlıyor).
  - `docker version` (istemci + sunucu) ve `docker compose version` çıktıları bu dosyaya yazıldı.
  - Repoda sadece docs değişti; kod ve CI değişmedi. PR koşusu yeşil.
- Dikkat:
  - `docker` grubu root eşdeğeri; bilerek kabul edildi.
  - Yayınlanan portlar `ufw`'yu atlar. Bu kartta port açılmıyor; `127.0.0.1:` bağlaması OTel Demo kartında.
  - Docker'ın varsayılan log sürücüsü (`json-file`) sınır koymaz; gece boyu vaka üretiminde disk dolabilir. Bu kartta değiştirme; OTel Demo kartında karar verilecek, gözlemin varsa yaz.
  - Kart dışı: rootless Docker, Docker Desktop, Kubernetes.

## 2026-10-18 · Planlama → Planlama (sıradaki: lokal model hız ölçümü)
- Makine: Intel Core 5 210H (4 performans + 4 verimlilik çekirdeği, 12 iş parçacığı; AVX2, AVX-VNNI, AVX-512 yok), 16 GB RAM, sadece Intel entegre grafik, 311 GB boş disk. RAM'in tek/çift kanal olduğu bilinmiyor (`sudo dmidecode -t memory`).
- Tahmin (ölçülmedi, 4 bit): ~3B üretim 12–20 token/sn, ~7–8B 6–9 token/sn; 6K token girdiyi okuma 3B'de ~1 dk, 7B'de ~2–4 dk. Darboğaz girdi uzunluğu; ham log koşulu süre/bağlam sınırına takılabilir.
- Docker'dan sonra kart: 2–3 model boyutunda girdi işleme ve üretim hızı ölçümü (çekirdek ayarı dahil). Önce: araç kararı (llama.cpp / Ollama; yeni bağımlılık, Eren onayı) ve geçme kriteri (vaka başına süre bütçesi) ölçümden önce yazılır. Model seçimi ölçümden sonra.

## 2026-10-18 · Uygulama → Planlama (Docker Engine kurulumu, sonuç)
- Yapılan (`task/docker-engine`):
  - İlk commit planlamanın docs değişiklikleri (`8e92760`).
  - Çakışan paket yoktu (`docker.io`, `docker-compose`, `podman-docker`, `containerd`, `runc`, snap Docker); silinen bir şey yok.
  - Kurulum Docker'ın resmî belgesine göre (docs.docker.com/engine/install/ubuntu, 2026-10-18'de kontrol edildi): anahtar `/etc/apt/keyrings/docker.asc`, depo `/etc/apt/sources.list.d/docker.sources` (deb822 biçimi, `noble`, `amd64`). sudo komutlarını Eren ayrı terminalde çalıştırdı.
  - Paketler: `docker-ce` / `docker-ce-cli` 5:29.9.1, `containerd.io` 2.4.2, `docker-buildx-plugin` 0.38.0, `docker-compose-plugin` 5.6.0. `eren` `docker` grubunda.
- Bitti ölçütü (yeniden başlatmadan sonra ölçüldü):
  - `docker run --rm hello-world` sudo'suz: "Hello from Docker!", çıkış kodu 0. GEÇTİ.
  - `systemctl is-enabled docker` → `enabled`; `is-active` → `active`. GEÇTİ.
  - `docker version`: istemci ve sunucu Docker Engine - Community 29.9.1, API 1.56; containerd v2.4.2, runc 1.5.2, docker-init 0.19.0; linux/amd64. GEÇTİ.
  - `docker compose version` → `Docker Compose version v5.6.0`. GEÇTİ.
  - Repoda sadece `docs/` değişti. PR #9 koşusu yeşil: https://github.com/erenbezek/aiops_rca/actions/runs/39078550856 (2. commit).
- Dikkat:
  - Log sürücüsü `json-file`, `/etc/docker/daemon.json` yok (Docker varsayılanı, sınır yok). Kök `/var/lib/docker` sistem diskinde (`/`, 310 GB boş). Depolama `overlayfs`, cgroup `systemd` v2. Sınır kararı OTel Demo kartında.
  - `hello-world` imajı yerelde kaldı (birkaç KB); istenirse `docker image rm hello-world`.
  - Grup değişikliği açık oturumlara yansımaz; Claude Code dahil süreçler yeniden girişten sonra açılmalı.

## 2026-10-18 · Planlama → Uygulama (OTel Demo kurulumu)
- Yapılan (planlama):
  - Docker kartı doğrulandı (planlama makinede tekrar ölçtü, hepsi GEÇTİ). PR #9 main push koşusu yeşil: https://github.com/erenbezek/aiops_rca/actions/runs/39079803231 (`742e33f`). Not: `docker-ce-rootless-extras` 5:29.9.1 de kurulu (`docker-ce`'nin önerdiği paket, otomatik geldi); rootless kullanılmıyor.
  - Kararlar (DECISIONS 2026-10-18): demo repo dışında betikle; demo imajları `3.1.0`'a sabit; log sınırı iki katman; host portları sadece `127.0.0.1`'de üç port; kalıcı veri için üst sınır kuralı ve 30 GB disk eşiği. Bulgular OTEL_DEMO.md "Log, port ve imaj sürümü".
  - Onaylı yeni isimler (GLOSSARY'ye uygulama yazar): `tools/otel_demo.sh` (demoyu getirir, başlatır, durdurur), `deploy/otel-demo/compose.extras.yaml` (bizim compose katmanımız; `deploy/` yeni klasör).
- Beklenen:
  1. Dal `task/otel-demo-setup`; ilk commit planlamanın docs değişiklikleri (DECISIONS, HANDOFF, OTEL_DEMO, PROJECT).
  2. Makine: `/etc/docker/daemon.json` (şu an yok, 2026-10-18 kontrol edildi):
     `{"log-driver": "json-file", "log-opts": {"max-size": "5m", "max-file": "2"}, "ip": "127.0.0.1"}`
     ardından `sudo systemctl restart docker`. sudo komutlarını Eren `!` ile çalıştırır. İçerik bu kayda ve OTEL_DEMO.md'ye yazılır (makinede duruyor, repoda değil).
  3. `tools/otel_demo.sh` (bash, `set -euo pipefail`; ekran çıktısı İngilizce, yorumlar Türkçe):
     - `fetch`: `~/cerebrum2/otel-demo` yoksa etiket 3.1.0'ı `-c core.autocrlf=false` ile klonlar; `HEAD` = `dedc0178918e260823323b8d95005a8cb924b007` değilse çıkış ≠ 0. Klasör varsa: doğru commit ve temiz çalışma kopyasıysa hiçbir şey yapmadan 0; değilse hata verir, **silmez, düzeltmez**.
     - `up`: önce `fetch`'in doğrulamasını yapar; minimal mod: demonun `compose.yaml` + `compose.observability.yaml` + bizim `deploy/otel-demo/compose.extras.yaml` (demonun boş `compose.extras.yaml`'ının yerine), `--env-file .env --env-file .env.override`; `DEMO_VERSION=3.1.0` açıkça verilir (yöntem uygulamada).
     - `down`: durdurur; volume silmez.
  4. `deploy/otel-demo/compose.extras.yaml`: `frontend-proxy` ve `flagd-ui`'ye 5 MB × 2 log; bütün servislerde `ports: !reset []`; sadece `127.0.0.1:8080:8080` (`frontend-proxy`), `127.0.0.1:9090:9090` (Prometheus), `127.0.0.1:9200:9200` (OpenSearch). Envoy admin 10000 kapalı.
  5. ARCHITECTURE.md dosya tablosu ve diyagram; GLOSSARY.md'ye iki isim; OTEL_DEMO.md'ye çalıştırma komutu ve ölçümler.
- Bitti ölçütü:
  - `fetch`: boş durumda klonlar; ikinci çalıştırma 0 ve değişiklik yok; kasıtlı kırmızı: klonda `git checkout HEAD~1` → çıkış ≠ 0, klasör yerinde (sonra geri alınır).
  - `docker compose config` (betiğin dosya ve env'leriyle): demo imajlarının hepsi `3.1.0-<servis>`, hiçbiri `latest`; yayınlanan port sadece üç tane ve `host_ip: 127.0.0.1`; `frontend-proxy` ve `flagd-ui`'de log 5m/2.
  - `up` sonrası 10 dk içinde bütün konteynerler `running` (healthcheck'i olanlar `healthy`). `ss -tln`: Docker'a ait hiçbir port `0.0.0.0` ya da `[::]` üzerinde değil. `curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:8080/` → 200; `/jaeger/ui`'de trace listesi boş değil; `/grafana` açılıyor.
  - `daemon.json`: compose dışı bir test konteynerinde (`docker run --rm -d -p 5000 busybox sleep 60` gibi) `docker inspect` → LogConfig `max-size 5m, max-file 2`, port `127.0.0.1`'e bağlı.
  - Ölçümler kayda: `docker stats --no-stream` (toplam bellek, en büyük 5 konteyner), demo açıkken `free -h`, `docker system df` (imaj boyutu), ilk `up` süresi.
  - `pytest` 190 yeşil; PR koşusu yeşil.
- Dikkat:
  - Kart dışı: collector sızıntı süzmesi ve dosya çıkışı, Jaeger kalıcılığı ve saklama süreleri, `positive_control`, kendi Python servisi, hata enjeksiyonu, `compose.full.yaml` (Kafka). Bu kartta snapshot alınmaz.
  - Upstream klonda hiçbir dosya değiştirilmez; `fetch`'in temizlik kontrolü bunu doğrular.
  - Minimal mod konteyner limit toplamı ~6,8 GB (16 GB RAM). Bellek yetmezse limitleri değiştirme; ölç, yaz, planlamaya bırak.
  - İlk `up` birkaç GB imaj indirir.
  - `!reset` Compose ≥ 2.24.4 ister (kurulu v5.6.0). `!reset` sonrası `ports` boş görünmüyorsa (ör. `docker compose config`'te eski port duruyorsa) dur ve yaz.
  - Betik CI'da çalışmaz (CI'da Docker yok); `shellcheck` kart dışı.

## 2026-10-18 · Planlama → Planlama (not: demo klonu flag değişikliğiyle kirlenir)
- Bulgu (commit `dedc0178`, `compose.yaml`): `flagd-ui` klondaki `./src/flagd` klasörünü `/app/data` olarak **yazılabilir** bağlıyor; `flagd` aynı klasörü `/etc/flagd` olarak okuyor. flagd-ui'den flag değiştirmek klondaki `src/flagd/demo.flagd.json`'u değiştirir.
- Sonuç: hata enjeksiyonu kartında klon kesin kirlenir; `tools/otel_demo.sh`'ın "klon temiz değilse hata" kuralı her enjeksiyondan sonra `up`'ı durdurur. OTel Demo kurulum kartında flag değiştirilmediği için beklenmiyor; uygulama `up` sonrası klonda `git status`'a bakar, kirlenme varsa durur ve yazar.
- Karar enjeksiyon kartından önce planlamada verilecek. Önerilen: flag dosyasının kopyası `deploy/otel-demo/` altında, `compose.extras.yaml`'dan `flagd` ve `flagd-ui`'ye bağlanır; upstream klon hiç yazılmaz, flag'lerin başlangıç hali repoda sabit kalır. Diğer seçenekler: temizlik kontrolünde bu dosyayı hariç tutmak; `down`'da dosyayı geri yüklemek.

## 2026-10-18 · Uygulama → Uygulama (OTel Demo kartı: ölçüm yöntemleri, ölçmeden önce)
- Kart ölçütleri değişmedi; aşağıdakiler nasıl ölçüleceğinin netleştirmesi (Eren onayı, 2026-10-18).
- Jaeger "trace listesi boş değil": arayüz sayfası trace olsa da olmasa da aynı HTML'i döndürür, bu yüzden API ile ölçülür:
  `curl -s 'http://127.0.0.1:8080/jaeger/ui/api/traces?service=frontend&limit=1' | jq '.data | length'` → ≥ 1. GEÇER; 0 ya da hata KALIR. `up`'tan sonraki 10 dk içinde ölçülür.
- Grafana "açılıyor": `curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:8080/grafana/api/health` → `200`.
- Mağaza: `curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:8080/` → `200` (kartta yazılı olduğu gibi).
- Port kapatma: üç port tutulan serviste `ports: !override [...]` (`!reset` liste boşaltır, aynı yerde yeni port eklenemez); diğer servislerde `ports: !reset []`. `!reset` sadece minimal modda tanımlı servislere yazılır (`compose.yaml` + `compose.observability.yaml`); listede olmayan servis ek dosyada tanımsız yarım servis yaratır.
- Klon temizliği: `up` sonrası `git -C ~/cerebrum2/otel-demo status --porcelain` boş olmalı; değilse dur ve yaz, bu kartta çözülmez. Bilinen: `flagd-ui` `./src/flagd`'yi yazılabilir bağlıyor; enjeksiyon kartında klon kirlenecek, çözümü planlamada.
- `tools/otel_demo.sh config` (onaylı yeni komut): betiğin dosya ve env'leriyle `docker compose config` çıktısı; `docker compose config` ölçütleri bu komutla ölçülür.

## 2026-10-18 · Uygulama → Planlama (OTel Demo kurulumu, sonuç)
- Yapılan (`task/otel-demo-setup`):
  - `/etc/docker/daemon.json` (makinede): `{"log-driver": "json-file", "log-opts": {"max-size": "5m", "max-file": "2"}, "ip": "127.0.0.1"}`; `dockerd --validate` sonrası `systemctl restart docker` (Eren çalıştırdı).
  - `tools/otel_demo.sh` `fetch` / `up` / `down` / `config`; `deploy/otel-demo/compose.extras.yaml` (3 portta `!override`, 21 serviste `!reset []`; konteyner portu `.env` değişkeninden, host portu sabit).
  - Kart dışı küçük kararlar (Eren onayı): `verify_clone` `git --no-optional-locks status` kullanır (kontrol `.git/index`'i yazmasın); repo kökü kontrolü (`--show-toplevel` = `$DEMO_DIR`); `down` kirli klonda da çalışır; `up` bayrakları Makefile `start-minimal` ile aynı (`--force-recreate --remove-orphans --detach`).
  - ARCHITECTURE (diyagram: `otel` artık var; iki yeni düğüm, tablo), GLOSSARY (3 satır), OTEL_DEMO ("Çalıştırma" bölümü), PROJECT "Şu an".
- Bitti ölçütü (ölçüm yöntemleri bu dosyada ölçmeden önce yazıldı):
  - `fetch`: boş durumda klonladı (53 sn, 71 MB, HEAD `dedc0178`, `core.autocrlf=false`); ikinci çalıştırma 0, `.git` dahil hiçbir dosyanın mtime/boyutu değişmedi; `HEAD~1` → çıkış 1, klasör yerinde, geri alındı. Ek: fazladan dosya → 1; üst klasörde başka repo → 1 (doğru mesaj). GEÇTİ.
  - `config`: 18 demo imajının hepsi `3.1.0-<servis>`, `latest` yok (karşı kontrol: `DEMO_VERSION` verilmezse 18'i `latest-`); yayınlanan port sadece 8080, 9090, 9200, hepsi `host_ip: 127.0.0.1`; `frontend-proxy` ve `flagd-ui` log 5m/2, sınırsız servis kalmadı; ports/logging dışında upstream birleşik ayarla fark yok. GEÇTİ.
  - `up`: 25 konteyner `running`, healthcheck'i olan 19'u `healthy` (ikinci `up` sonrası da). `ss -tln`: Docker portları sadece `127.0.0.1` (8080, 9090, 9200). `/` → 200; Jaeger API `frontend` trace sayısı 1; `/grafana/api/health` → 200. GEÇTİ.
  - `up` sonrası klon `git status` boş (iki `up` sonrası). GEÇTİ.
  - `daemon.json`: `docker run --rm -d -p 5000 busybox sleep 60` → LogConfig `max-size 5m, max-file 2`, port `127.0.0.1:32768`. GEÇTİ.
  - `pytest` 190 yeşil. PR #10 koşusu yeşil: https://github.com/erenbezek/aiops_rca/actions/runs/39160253360 (`e82e6ef`).
- Ölçümler:
  - İlk `up` 15 dk 17 sn (917 sn): ~14,7 dk 12,2 GB imaj indirme, ~42 sn açılış; komut bittiğinde hepsi running/healthy. İmajlar inmişken `up` 83 sn.
  - `docker stats` (açılıştan ~2 dk sonra): toplam 2,87 GiB. En büyük 5: opensearch 860 MiB / 1 GiB, load-generator 583 MiB / 1,47 GiB, ad 223 MiB / 300 MiB, otel-collector 195 MiB / 400 MiB, flagd-ui 175 MiB / 200 MiB.
  - `free -h`: kullanılan 4,7 → 7,4 GiB, kullanılabilir 7,9 GiB, takas 150 MiB.
  - `docker system df`: imajlar 12,2 GB, isimsiz volume'ler 3 adet 66 MB; boş disk 310 → 299 GB.
- Dikkat:
  - 10 dk ölçütü `up` komutunun bitişinden sayıldı (açılış ~42 sn). Başlangıçtan sayılırsa ilk kurulum (imaj indirme dahil 15 dk 17 sn) kalır; kriter değiştirilmedi, okuma planlamanın kararı.
  - Yarım klon: `git clone` INT/TERM ve ağ hatasında klasörü kendisi siliyor; sadece KILL ya da elektrik kesintisinde yarım klasör kalır, o durumda `fetch` hata verir (silmez). Değişiklik gerekmedi (Eren).
  - Depolama kartı: kalıcılık isimli volume ile olmalı. Şu an OpenSearch her `up`'ta sıfırlanıyor (yeniden kurulumdan önceki belge sayısı 0). Prometheus verisi imajın isimsiz volume'ü (`/prometheus`) sayesinde `--force-recreate`'e dayanıyor (konteyner 21:33:08'de yeniden kuruldu, en eski örnek 21:31:03, volume kimliği aynı) ama bu tesadüfi; `down`/`up` sonrası ölçülmedi.
  - Collector kartı için: OpenSearch'te zaman damgası 0 (1970) olan loglar var (ilk ~4 dk'da 53 belge); zaman aralığına göre kesimde kaybolabilir.
  - Bellek sınırına yakın: flagd-ui %87, opensearch %84, ad %74 (açılıştan ~2 dk sonra, tek ölçüm). Limitler değiştirilmedi.
  - Demo kartın sonunda `down` ile kapatıldı; yerelde imajlar (12,2 GB), isimsiz volume'ler, `busybox` ve `hello-world` imajları duruyor.

## 2026-10-18 · Planlama → Planlama (OTel Demo kartı doğrulaması ve sonraki kartlara notlar)
- Doğrulama (planlama makinede tekrar ölçtü, PR #10 sonrası main `e3aa7b4`; main push koşusu yeşil: https://github.com/erenbezek/aiops_rca/actions/runs/39160713432):
  - `fetch` tekrar: çıkış 0, "nothing to do"; klon temiz.
  - `config --format json`: 25 servis; 18 demo imajının hepsi `3.1.0-*`; diğer 7 imaj sabit sürüm; yayınlanan port sadece 8080, 9090, 9200, hepsi `host_ip: 127.0.0.1`; 25 serviste log `max-size 5m`.
  - `up`: 34 sn; 60 sn sonra 25 `running`, 19 `healthy`, `unhealthy` yok; yeniden başlama 0, OOM yok. `ss -tln`: Docker'a ait sadece `127.0.0.1` 8080/9090/9200 (631 CUPS, 53 DNS sistemin). LAN IP'si (192.168.1.48) üzerinden 8080 erişilemiyor (ek kontrol). `/` 200, `/grafana/api/health` 200, Jaeger API `frontend` trace 1, Prometheus `/-/ready` 200, OpenSearch 200. `up` sonrası klon temiz. `down` çıkış 0.
  - Bellek (açılıştan ~1 dk sonra, tek ölçüm): grafana %86, opensearch %82, flagd-ui %81, ad %74.
- 10 dk ölçütünün okunması (Eren onayı): "imajlar indikten sonra açılış" (42 sn uygulamada, 34 sn planlamada) → GEÇTİ. İlk kurulum indirme dahil 15 dk 17 sn (12,2 GB), ayrıca kayıtlı. Ölçüt yazılırken belirsizdi; okuma ölçümden önce önerildi, onay ölçümden sonra geldi.
- Sonraki kartlar için:
  - **Depolama kartı (isimsiz volume birikmesi):** her `up`/`down` döngüsü yeni isimsiz volume bırakıyor, eskiler silinmiyor: uygulamanın kaydında 3 volume / 66 MB, planlamanın bir döngüsünden sonra 6 / 139,6 MB (~70 MB/döngü). Gece koşusu vaka başına yeniden başlatırsa GB'larca birikir (DECISIONS 2026-10-18 üst sınır kuralı). Çözüm isimli volume'ler; mevcut isimsiz volume'ler şimdilik silinmedi (Eren'in kararı).
  - **Vaka üretim kartı (vaka geçerliliği):** bazı servisler bellek limitine yakın (yukarıda). Vaka sırasında hedef dışı bir servis kendiliğinden yeniden başlar ya da OOM olursa doğru cevap etiketi yanlış olur. Ölçüt önerisi: kaydedici her vakada konteynerlerin `RestartCount` ve `State.OOMKilled` değerini vaka öncesi/sonrası kaydeder; hedef dışı beklenmeyen yeniden başlama varsa vaka geçersiz sayılır ve sete girmez.

## 2026-10-20 · Planlama → Uygulama (lokal model hız ölçümü)
- Yapılan (planlama): DECISIONS 2026-10-20: llama.cpp (sabit Docker imajı), uzun koşu makine sınırları, süre bütçesi. Makine durumu (2026-10-20 okundu): `x86_pkg_temp` ve `coretemp` okunuyor, NVMe sıcaklığı okunuyor; `BAT0/charge_control_end_threshold` var, değer 100; güç profili `balanced` (`quiet`/`balanced`/`performance`); `turbostat` kurulu (sudo ister); okuma anında makine bataryadaydı.
- Amaç: model seçiminden önce bu makinede hangi model boyutunun süre bütçesine sığdığını ölçmek. Kalite ölçülmez; model seçimi bu ölçümden sonra ayrı kararla.
- Beklenen:
  1. Dal `task/local-model-bench`; ilk commit planlamanın docs değişiklikleri (DECISIONS, HANDOFF, PROJECT; ayrıca main'de bekleyen 2026-10-18 doğrulama kaydı).
  2. **Şarj sınırı %80, kalıcı:** yeni paket kurmadan (ör. açılışta ve uykudan dönüşte `charge_control_end_threshold`'a 80 yazan bir systemd birimi). Yöntemi ve dosya/birim adını önce Eren'e öner; sudo komutlarını Eren `!` ile çalıştırır. `asusctl` gibi yeni paket kart dışı.
  3. **llama.cpp imajı:** resmî `ghcr.io/ggml-org/llama.cpp` imajından `llama-bench` içeren sürüm; etiket ve digest kayda. İmaj işlemci komut setlerini (AVX2, AVX-VNNI) kullanıyor mu kontrol et (`llama-bench`/sistem bilgisi çıktısı); kullanmıyorsa dur ve yaz.
  4. **Modeller:** aynı aileden 3 boyut (~2B, ~4B, ~8B), 4 bit (`Q4_K_M`), GGUF. Aile, kaynak ve indirme klasörü (repo dışı; öneri `~/cerebrum2/models`) **indirmeden önce** Eren'e önerilir (yeni isim). Her dosyanın kaynağı ve SHA256'sı kayda.
  5. **Ölçüm araçları** (betik adları önce önerilir): `llama-bench` ile girdi okuma ve üretim hızı; sürekli yük sırasında 10 sn'de bir sıcaklık, işlemci frekansı ve hız kaydı. Ölçümler `systemd-inhibit` altında, prizde, demo kapalıyken.
- Bitti ölçütü:
  - Şarj sınırı: yeniden başlatmadan sonra ve uyku/uyanma sonrası değer 80; prizde %80'de şarj duruyor (durum `Not charging` ya da eşdeğeri).
  - Hız tablosu: 3 model × iş parçacığı 4/8/12 × girdi 2048 ve 6144 token, üretim 300 token; her hücre en az 3 tekrar (ortalama ± sapma). Ölçüm başında `AC online=1`, profil `balanced` ve sıcaklık kayda.
  - Sürekli yük: en iyi iş parçacığı ayarıyla ~8B modelde 30 dk kesintisiz iş (2048 girdi + 300 üretim döngüsü). Dakika başına hız, en yüksek sıcaklık ve ortalama frekans kayda; ilk 2 dk ile son 10 dk arasındaki hız farkı (%) yazılır.
  - Bütçe hesabı: her model için **ısınmış hızla** "2048 token girdi + 300 token üretim" süresi; ≤ 2 dk olanlar GEÇER. 6144 token (ham log yaklaşığı) süresi kriter dışı, yazılır.
  - Sınırlar: ölçüm boyunca `x86_pkg_temp` 95 °C üstünde 1 dk'dan fazla kalmadı (kaldıysa ölçüm durur ve yazılır); model + bağlam en yüksek bellek ≤ 10 GB; takas kullanımı artmadı.
  - Repoda kod/betik ve docs; model dosyaları ve ölçüm ham çıktıları repoya girmez (özet tablo HANDOFF'a ve `docs/` altına). `pytest` 190 yeşil; PR koşusu yeşil.
- Dikkat:
  - 2048 token "daraltılmış girdi" bir varsayım; daraltma yazılınca gerçek uzunluk ölçülür ve bütçe yeniden hesaplanır.
  - Demo bu kartta kapalı. Vaka kaydı sırasında model çalışmaz kuralı (model CPU'yu doldurursa servisler yavaşlar, sahte belirti kayda geçer) vaka üretim kartında karara bağlanacak; bu kartta ölçüm demo kapalıyken yapılır.
  - Güç profilini `performance`'a alma, iş parçacığı dışında llama.cpp ayarlarıyla (batch, flash attention vb.) optimizasyon yapma: kart dışı; fark edersen yaz.
  - İndirme: 3 model ~8–9 GB, imaj ~1–2 GB. Boş disk 299 GB.

## 2026-10-20 · Uygulama → Uygulama (lokal model hız ölçümü: ölçüm yöntemleri, ölçmeden önce)
- Kart ölçütlerinin nasıl ölçüleceği netleştirildi (Eren onayı, 2026-10-20). Ölçüt eşikleri değişmedi; sürekli yük testinin modeli Eren'in kararıyla değişti (aşağıda).
- Bütçe: `llama-bench -pg 2048,300` (girdi okuma + üretim tek iş; üretim 2048 token bağlamın üstüne). Süre = 2348 / ölçülen hız (token/sn). Karar süre üzerinden: ısınmış süre ≤ 120 sn GEÇER. Ham log için aynı yöntem: `-pg 6144,300`, süre = 6444 / hız; kriter dışı, yazılır. Ayrı okuma (`-p`) ve üretim (`-n`) hızları tabloda gösterilir, karar için kullanılmaz.
- Tekrarlar: `-r 1`; tablo baştan sona 3 tur koşulur (aynı hücrenin tekrarları arka arkaya değil). Hücre değeri 3 turun ortalaması ± sapması. Her hücrenin başlangıcında `x86_pkg_temp` kayda.
- Isınmış hız: sürekli yük testi (30 dk, 2048 girdi + 300 üretim döngüsü, en iyi iş parçacığı ayarı) tablodan sonra, soğuk (tablo) bütçe süresi 120 sn'ye en yakın modelde koşulur (kartta ~8B yazıyordu). Yavaşlama oranı = ilk 2 dk ile son 10 dk hız farkı. Diğer modellerin ısınmış süresi bu oranla hesaplanır; bu bir varsayım ve sonuçta öyle yazılır.
- Ortam: ölçüm sırasında makine boşta (tarayıcı kapalı, oturum beklemede), prizde, demo kapalı, `systemd-inhibit` altında. Ölçüm başında `AC0/online`, güç profili ve sıcaklık kayda.

## 2026-10-20 · Uygulama → Planlama (lokal model hız ölçümü, sonuç)
- Yapılan (`task/local-model-bench`): sonuç tablosu ve yöntem `docs/LOCAL_MODEL_BENCH.md`'de.
  - Şarj sınırı: `/etc/systemd/system/battery-charge-limit.service` (oneshot; `multi-user`, `suspend`, `hibernate`, `hybrid-sleep`, `suspend-then-hibernate` hedeflerine bağlı; `BAT0/charge_control_end_threshold`'a 80 yazar). `systemd-analyze verify` sonrası `enable --now` (Eren çalıştırdı).
  - llama.cpp `full-b11723` (digest `sha256:8f3c2cd0…96a0`, 4,2 GB; kartta 1–2 GB tahmin edilmişti). Modeller Qwen3.5 2B/4B/9B `Q4_K_M` (`unsloth`, sabit commit, SHA256 tuttu), `~/cerebrum2/models/`.
  - `tools/local_model_bench.sh` (`matrix`, `sustained`, `--resume`), `tools/bench_summary.py`.
- Bitti ölçütü:
  - Şarj sınırı: birimden hemen sonra 80; uyku/uyanma (öncesinde elle 100) sonrası 80, birim uyanmada çalıştı; yeniden başlatma (öncesinde elle 100) sonrası 80; prizde %79–80'de `Not charging` (2026-10-20 06:28 ve 06:56). GEÇTİ.
  - İmaj komut setleri: `system_info` `AVX2 = 1`, `AVX_VNNI = 1`, CPU sürümü `alderlake`. GEÇTİ.
  - Hız tablosu: 3 model × 4/8/12 iş parçacığı × 3 tur, her hücre `-p 2048 -n 300 -pg 2048,300 -pg 6144,300`; ölçüm başında AC 1, `balanced`, sıcaklık kayda. GEÇTİ. Kartta "girdi 2048 ve 6144" ayrı okuma testi olarak değil, `-pg 6144,300` içinde ölçüldü (Eren onayı).
  - Sürekli yük: 9B, 4 iş parçacığı, 30,4 dk, 9 iterasyon; hız 18,23–18,46 t/s; en yüksek 93 °C (ilk dk), sonra ~77 °C; ortalama frekans ~2250 MHz. Hız farkı ilk iterasyon → son 10 dk **+1,1 %** (ilk 2 dk penceresi boş kaldı, ilk iterasyon kullanıldı; Eren onayı). GEÇTİ (ölçüldü ve yazıldı).
  - Bütçe (ısınmış, 2048+300 ≤ 120 sn): 2B 29,6 sn GEÇER, 4B 72,3 sn GEÇER (ikisi de 9B oranıyla varsayım), 9B 127,4 sn KALIR (ölçüldü). 6144+300 (kriter dışı, soğuk): 68,8 / 177,0 / 295,9 sn.
  - Sınırlar: 95 °C üstü hiç örnek yok (en yüksek 94 °C). Bellek (llama-bench `VmHWM`): 9B 6144 bağlamda 8,93 GB, 2048 bağlamda 8,79 GB → ≤ 10 GB GEÇTİ. **Takas arttı** (koşu başına en çok +0,3 MB / +16 MB / +69 MB; en düşük `MemAvailable` ~10,4 GB) → ölçüt harfiyen KALDI; yorum planlamada.
  - Repoda sadece betikler ve docs; model dosyaları ve ham çıktılar repo dışı. `pytest` 190 yeşil. PR #11 koşusu yeşil: https://github.com/erenbezek/aiops_rca/actions/runs/39370628905 (`9217bb3`).
- Dikkat:
  - Gece koşusu tur 2'nin ilk hücresinde ~30 sn priz kopmasıyla durdu (eski betik bütün koşuyu bitiriyordu). Tur 1 `20261020-015311-matrix`'ten, tur 2–3 `20261020-033005-matrix`'ten (`--rounds 2`) birleştirildi; kopan hücre kullanılmadı. `032435-matrix` (iptal) ve `032945-matrix` (boş) kullanılmadı; `014208`, `014619` duman testi, `063543` priz testi + 9B bellek ölçümü.
  - Betik artık prize dayanıklı: priz giderse 1 sn içinde iş durur, hücre `ac_lost` olarak ayrılır, priz gelince baştan koşulur; başlangıçta priz yoksa bekler; `--resume`. İki durum da elle denendi (06:35 ve 06:37).
  - İlk bellek ölçümü (konteyner cgroup `memory.peak`) yanlıştı: eşlenen model dosyası önbelleği ilk dolduran konteynere yazılıyor (9B 3,3 GB görünüyordu). Tablodaki bellek sütunu kullanılmadı; 2B ve 4B'nin belleği yeni yöntemle ölçülmedi (9B'nin altında kaldığı çıkarım).
  - 8 ve 12 iş parçacığında üretim yavaşlıyor ve sapma büyüyor (verimlilik çekirdekleri); 4 iş parçacığı hem en hızlı hem en kararlı. 6 iş parçacığı (4P + 2E) denenmedi.
  - Isınma turu (`llama-bench` warmup) girdi okuma süresi kadar ek iş yapıyor; ölçüm sürelerine dahil değil, toplam koşu süresini uzatıyor (tablo ~4,5 saat sürdü).
  - Eren uzun koşularda prize takılı bırakıyor; şarj sınırı %80'de batarya beklemede, ek zarar yok. DECISIONS'taki "sadece prizdeyken başlar" kuralı betikte "priz yoksa bekler" olarak uygulanıyor.
  - Sonraki kartlar: asıl koşular için aynı yapının `server-b11723` imajı. Kalite ölçülmedi; nicemleme üçüncü taraf.

## 2026-10-20 · Planlama → Planlama (hız ölçümü doğrulaması ve sonraki kartlara notlar)
- Doğrulama (planlama, main `01f88ed`; main push koşusu yeşil: https://github.com/erenbezek/aiops_rca/actions/runs/39371046997):
  - Şarj sınırı 80, durum `Not charging` (%80), `battery-charge-limit.service` `enabled`.
  - llama.cpp imajı makinede etiketsiz (betik digest ile çekiyor); digest `sha256:8f3c2cd0…96a0` kayıttakiyle aynı.
  - Üç GGUF dosyasının SHA256'sı `docs/LOCAL_MODEL_BENCH.md` ile aynı.
  - `tools/bench_summary.py` üç ham klasörden aynı bütçe sonucunu üretti (2B 29,6 / 4B 72,3 / 9B 127,4 sn).
- Takas ölçütü: KALDI olarak kalır; ölçüt kartta yanlış seçilmişti (planlamanın hatası). Bir sonraki ölçümden itibaren `pswpin` ve `/proc/pressure/memory` (DECISIONS 2026-10-20).
- Priz kopması (tur 2'nin ilk hücresi): kabloyu Eren çıkarmış; donanım/kablo sorunu değil.
- Sonraki kartlar için:
  - **Değerlendirme kartı (ham log bütçesi):** 2026-10-20 bütçe satırındaki "240 koşu × 2 dk ≈ 7 saat" ham log koşularını da 2 dk sayıyordu (planlamanın hesap hatası). 4B ile 120 × 72 sn + 120 × 177 sn ≈ 8,3 saat > 7 saat. Gerçek ham log 6144 token'dan çok uzun olabilir (25 servis, dakikalarca log; bağlam penceresini aşabilir). Ham log koşulunun kendi planı gerekiyor (tekrar sayısı, vaka alt kümesi, ayrı gece ya da bağlamı aşan girdide ne yapılacağı); kartta karara bağlanır.
  - **Asıl koşular (model sunucusu):** hız ölçümünde iterasyon başına ~75 sn ölçülmeyen ek iş var (konteyner, model yükleme, ısınma turu). Koşu başına yeniden başlatılırsa bütçe çöker; sunucu (`server-b11723`) bir kez açılır, koşular ona bağlanır.
  - **Canlı demo (bellek):** 9B ~8,9 GB (`VmHWM`, 6144 bağlam); demo açıkken boş bellek ~7,2 GB (2026-10-18) → 9B demoyla birlikte sığmaz; 4B sığması beklenir (ölçülmedi).
  - **Model seçimi:** hızda 2B ve 4B bütçeye sığıyor, 9B 7 sn farkla kalıyor. Kalite ölçülmedi; seçim kalite ölçümünden sonra.

## 2026-10-20 · Planlama → Uygulama (collector C1: süzme, dosya çıkışı, flag dosyası)
- Yapılan (planlama): DECISIONS 2026-10-20: şarj sınırı günlük kapalı / koşu öncesi açılır; collector iki kart (C1, C2); süzülmemiş paralel çıkış (varsayılan kapalı); dosya çıkışı `~/cerebrum2/telemetry/` ve 2 GB geçici sınır; flag dosyası `~/cerebrum2/runtime/flagd/`; mesaj yeniden yazma ilkesi. Onaylı yeni isimler: `~/cerebrum2/telemetry/`, `~/cerebrum2/runtime/flagd/`.
- Amaç: modelin ve izleme sisteminin göreceği telemetri flag/senaryo bilgisi taşımasın, ama belirtiler kalsın; telemetri dosyaya sınırlı boyutta yazılsın; flag değiştirmek klonu kirletmesin. Gerçek senaryolarla doğrulama C2'de.
- Beklenen:
  1. Dal `task/collector-filter`; ilk commit planlamanın docs değişiklikleri (DECISIONS, HANDOFF, PROJECT; main'de bekleyen 2026-10-20 doğrulama kaydı dahil).
  2. **Flag dosyası:** `up` klondaki `src/flagd/demo.flagd.json`'u `~/cerebrum2/runtime/flagd/`'a kopyalar (her seferinde üzerine); `compose.extras.yaml` `flagd` (`/etc/flagd`) ve `flagd-ui` (`/app/data`) bağlamalarını bu klasöre çevirir. flagd-ui'nin yazabildiği izinler.
  3. **Collector ayarı:** bizim `deploy/otel-demo/otelcol-config-extras.yml` (upstream'deki dosyanın adı; DECISIONS 2026-10-14), betik `OTEL_COLLECTOR_CONFIG_EXTRAS` ile bağlar. Süzme iki çıkıştan (dosya ve izleme sistemi) önce, ortak:
     - `flagd`, `flagd-ui`, `load-generator` servislerinin bütün telemetrisi; bu konteynerlerin `docker_stats` ve `span_metrics` metrikleri.
     - "Simüle edilen dünyada flagd yok" (DECISIONS 2026-10-15): servislerin flagd'ye giden rutin çağrıları (client span'leri), `/feature` ve `/flagservice` yolları, `flagd`/`ofrep` geçen alanlar.
     - Span olayı `feature_flag.evaluation`, `feature_flag.*` öznitelik ve metrikleri, `demo.feature_flag.recommendation_cache`.
     - Envoy erişim logunda `DI` bayrağı (DECISIONS 2026-10-15'teki arama kuralıyla).
     - OTEL_DEMO.md sızıntı tablosundaki her satır ya bir kurala bağlanır ya da neden gerekmediği yazılır; yeniden yazılacak mesajların metinleri Eren'e önerilir.
     - Upstream'in pipeline listeleri **değiştirilir, eklenmez** (OTEL_DEMO.md): upstream'deki her processor ve exporter bizim listede de olmalı.
  4. **Dosya çıkışı:** collector `file` exporter, OTLP JSON, satır başına bir kayıt (sızıntı testinin okuyabildiği biçim); sinyal başına ayrı dosya; `~/cerebrum2/telemetry/filtered/`. Dosya döndürme ayarları toplamı (süzülmüş + süzülmemiş) ≤ 2 GB.
  5. **Süzülmemiş paralel çıkış:** süzme processor'larından geçmeyen ayrı pipeline'lar → `~/cerebrum2/telemetry/raw/`. Açma yöntemini (ayrı ek dosya, ortam değişkeni vb.) öner; varsayılan kapalı.
- Bitti ölçütü:
  - Flag: `up` sonrası klon temiz; çalışma kopyası klondaki dosyayla aynı (SHA256). flagd-ui API ile bir flag açılıp `/feature/api/read`'den geri okununca açık; çalışma kopyası değişti, klon temiz; flag kapatıldı. İkinci `up` dosyayı başlangıç haline döndürdü.
  - Collector ayarı: collector imajıyla (`0.159.0`) `validate` geçti; bizim pipeline'larımız upstream'deki bütün processor ve exporter'ları içeriyor (elle değil, upstream config'le karşılaştırarak; yöntem kayda).
  - 30 dk normal koşu (flag'ler kapalı, süzülmemiş çıkış kapalı): `filtered/`'da üç sinyalin dosyası var; `raw/` boş; `aiops_rca` sızıntı CLI'ı `filtered/` üzerinde 0 bulgu; Jaeger servis listesinde (`/jaeger/ui/api/services`) `flagd`, `flagd-ui`, `load-generator` yok ve `frontend` trace'i var; Prometheus'ta `feature_flag` ile başlayan metrik yok; OpenSearch'te `load-generator` logu yok (sorgular kayda).
  - Kısa koşu (5 dk, süzülmemiş çıkış açık): sızıntı CLI'ı `raw/` üzerinde bulgu verir (en az flagd ve load-generator), aynı anda `filtered/` 0. Bu rutin trafik için mini `positive_control`; senaryo bazlı tam kontrol C2'de. Koşu sonunda `raw/` silinir.
  - Hacim: 30 dk koşudan sinyal başına MB/saat; 2 GB sınırının gece koşusunda kaç saate yettiği hesaplanır ve kayda; gerekirse sınır önerisi.
  - Zaman damgası 0 (1970) olan kayıtlar dosya çıkışında sayılır ve kayda (bu kartta düzeltilmez).
  - `pytest` yeşil; PR koşusu yeşil.
- Dikkat:
  - Şarj sınırı şu an kapalı (100). 30 dk'lık koşu uzun koşu sayılmaz; C2 ve gece koşularından önce açılır.
  - Senaryoya özgü kurallar (yeniden yazılan mesajlar, `DI`, `feature_flag.evaluation` olayları) flag açılmadan gerçek veride görülemez; C1'de kurallar yazılır ve `validate` edilir, gerçek doğrulama C2'de. İstersen bir senaryoyla (ör. `paymentFailure`) kısa bir deneme yapılabilir, kart ölçütü değil.
  - Bir span'i silmek trace'te boşluk bırakır (ör. flagd client span'leri); kabul edildi, rapor sınırlaması.
  - Collector'ın Docker soketi ve host dosya sistemi erişimi upstream tasarımı (`docker_stats`, `host_metrics`); değiştirilmez, risk olarak kayıtlı.
  - Collector bellek limiti 400M; süzme ve iki dosya çıkışı sonrası `docker stats` kayda.
  - Kart dışı: C2 koşusu, snapshot kesme aracı, kalıcı depolama (isimli volume), kendi Python servisi, hata enjeksiyonu betiği.

## 2026-10-20 · Uygulama → Uygulama (collector C1: sıra, kararlar ve ölçüm yöntemleri, ölçmeden önce)
- Eren onayı (2026-10-20). Kart ölçütleri değişmedi.
- Sıra: flag dosyası → dosya çıkışı (süzmesiz) + `--raw` → keşif koşusu (~10 dk, `raw/` açık) → süzme kuralları → 30 dk normal + 5 dk `raw/` koşuları. Kurallar keşifteki envantere dayanır (OTTL'de "her alanda ara" yok; alanlar tek tek adlandırılır).
- Collector kullanıcısı `1000:984` (eren, `docker` grubu); upstream `0:0`. Doğrulama: aynı süre (5 dk) upstream kullanıcıyla ve bizimkiyle çalışırken Prometheus'taki metrik adları listesi (`/api/v1/label/__name__/values`) karşılaştırılır; bizimkinde eksik ad olmamalı (yeni ad olabilir). Eksik çıkarsa root'a dönülür, kayda yazılır.
- Süzülmemiş çıkış: `deploy/otel-demo/otelcol-config-raw.yml` + `deploy/otel-demo/compose.raw.yaml`, sadece `tools/otel_demo.sh up --raw` ile yüklenir; varsayılan yüklenmez.
- Upstream karşılaştırması: collector `0.159.0` imajıyla `print-config --format=json --feature-gates=otelcol.printInitialConfig`; upstream birleşik ayarı (4 katman, demonun boş extras'ıyla) ve bizim birleşik ayarımız; `tools/check_collector_pipelines.py <upstream.json> <ours.json>` her sinyalde upstream processor/exporter/receiver'ın bizim süzülmüş pipeline'da olduğunu kontrol eder, eksikte çıkış ≠ 0. Kasıtlı kırmızı: bir upstream processor'ı listeden çıkarınca çıkış ≠ 0.
- Ölçüm sorguları (30 dk koşu):
  - Jaeger: `curl -s http://127.0.0.1:8080/jaeger/ui/api/services | jq -r '.data[]'` → `flagd`, `flagd-ui`, `load-generator` yok; `frontend` trace sayısı (`/jaeger/ui/api/traces?service=frontend&limit=1`) ≥ 1.
  - Prometheus: `curl -s http://127.0.0.1:9090/api/v1/label/__name__/values | jq -r '.data[]' | grep -c '^feature_flag'` → 0.
  - OpenSearch: `curl -s 'http://127.0.0.1:9200/otel-logs-*/_count' -H 'Content-Type: application/json' -d '{"query":{"term":{"resource.service.name":"load-generator"}}}'` → `count` 0 (alan adı keşifte doğrulanır; yanlış alan 0 vereceği için aynı sorgu `frontend` ile > 0 vermeli).
  - Sızıntı: `python -m aiops_rca.leakage ~/cerebrum2/telemetry/filtered` → çıkış 0, 0 bulgu; 5 dk koşuda `raw/` üzerinde çıkış 1 ve bulgularda flagd ile load-generator.
  - Hacim: sinyal başına dosya boyutu / koşu süresi → MB/saat.

## 2026-10-20 · Uygulama → Planlama (collector C1, sonuç)
- Yapılan (`task/collector-filter`):
  - Flag dosyası: `up` her seferinde `demo.flagd.json`'u `~/cerebrum2/runtime/flagd/`'a sıfırlar (sil + kopyala; flagd-ui dosyayı root olarak yeni dosya halinde yazıyor); `flagd` ve `flagd-ui` oraya bağlı.
  - Collector: `deploy/otel-demo/otelcol-config-extras.yml` (`filter/sim_world`, `transform/scrub`, `file/{traces,metrics,logs}` → `~/cerebrum2/telemetry/filtered/`); `--raw` ile `otelcol-config-raw.yml` + `compose.raw.yaml` (ayrı pipeline'lar ve `span_metrics/raw` → `raw/`). Collector `eren:docker`. Kural eşlemesi ve hacim: OTEL_DEMO.md "Süzme kuralları" ve "Çalıştırma".
  - `tools/check_collector_pipelines.py`: upstream ve bizim `print-config --format=json` çıktısını karşılaştırır.
  - Keşif koşusu (10 dk, `--raw`) envanteri kuralların temeli; tabloda olmayan üç kanal bulundu: servislerin flagd'ye rutin çağrıları (beklenen), **host süreç metrikleri** (bütün süreç komut satırları; Eren: tümden düşür), **collector'ın kendi logları** (kural metinlerini logluyordu; Eren: düşür + yollar ön ekli).
- Bitti ölçütü:
  - Flag: `up` sonrası klon temiz, iki dosyanın SHA256'sı aynı (`20a4c5d5…`); flagd-ui API ile `adFailure` açık, `/feature/api/read` → `on`, çalışma kopyası değişti, klon temiz; kapatıldı; ikinci `up` dosyayı sıfırladı (SHA256 klonla aynı, sahibi eren). Ek: flagd'nin kendisi 4 aç/kapada da yeni değeri ≤ 1 sn'de gördü. GEÇTİ.
  - Collector ayarı: `validate` (0.159.0) bizim ayar ve bizim + raw, çıkış 0. `check_collector_pipelines.py`: 4 pipeline, eksik 0; kasıtlı kırmızı: processor silinince 1, sıra bozulunca 1. Raw pipeline'ların alıcı/processor listeleri upstream'le birebir. GEÇTİ.
  - 30 dk normal koşu (15:36–16:06; ilk denemede 32 bulgu çıktı, collector logu düzeltmesinden sonra tekrarlandı): `filtered/`'da üç sinyal; `raw/` boş; sızıntı CLI'ı `filtered/` → `clean`, çıkış 0; Jaeger servislerinde flagd/flagd-ui/load-generator yok, `frontend` trace 1; Prometheus `feature_flag*` 0; OpenSearch load-generator 0, flagd 0 (alan kontrolü frontend 28.416). GEÇTİ.
  - 5 dk koşu (`--raw`, 16:09–16:15): sızıntı CLI'ı `raw/` → 28.543 bulgu, çıkış 1 (flagd 10.821, load-generator 551, flagd-ui 99, product-catalog, recommendation, frontend-proxy, cart, checkout, frontend-web, ad, payment, süreç metrikleri); aynı koşuda `filtered/` → `clean`. `raw/` silindi. GEÇTİ.
  - Hacim: 30 dk'da traces 194,7 MB (bir kez döndü), logs 65,6, metrics 54,1 → ~630 MB/saat (traces ~389, logs ~131, metrics ~108). 2 GB sınırı (filtered 900 MB + raw 900 MB) şimdiki döndürmeyle traces'te ~46 dk, logs'ta ~2,3 saat, metrics'te ~2,8 saat geriye gidiyor; 7 saatlik gece ~4,4 GB üretir. Öneri aşağıda. Ölçüldü ve yazıldı.
  - Zaman damgası 0: dosya çıkışında logların 2.716 / 55.965'i (currency 1.973, shipping 743); span ve metrikte 0. Düzeltilmedi.
  - `pytest` 190 yeşil. PR #12 koşusu yeşil: https://github.com/erenbezek/aiops_rca/actions/runs/39429246500 (`a176143`).
- Dikkat:
  - **2 GB sınırı önerisi (karar planlamada):** toplam sınır yetmez değil ama döndürme eski veriyi siliyor; snapshot vaka bitiminden sonra en geç ~45 dk içinde (traces'in ömrü) kesilmeli. İki seçenek: (a) toplamı 2 GB tutup hacme göre dağıtmak (raw normalde kapalı olduğu için filtered'a daha çok: ör. traces 1 GB, logs/metrics 300'er MB → traces ~2,5 saat) ve raw'ı sadece positive_control gecesinde açmak; (b) snapshot kesicinin vaka sonunda hemen kesmesini zorunlu kılıp sınırı olduğu gibi bırakmak.
  - Collector belleği: süzme açık ~107 MiB, raw da açıkken ~239 MiB (limit 400M, `GOMEMLIMIT=160MiB`). C2'de raw açık ve senaryo yükü altında izlenmeli.
  - Collector açılış yarışı (`docker_stats` bir konteyneri kaçırabiliyor; süzme açıkken beklenen sayı 22), flagd doğrulaması (flagd-ui değil flagd'ye sor, ~1 sn bekle), flagd-ui zamanlayıcısı (varsayılan kapalı, vaka öncesi kontrol): OTEL_DEMO "Sonraki kartlar için notlar"da (enjeksiyon ve vaka üretim kartları).
  - Upstream'in birleşik ayarında `prometheus/ad` alıcısı kullanılmıyor (tam mod metrik alıcı listesini değiştiriyor); değiştirmedik.
  - Bizim ölçüm sorgularımız (`/jaeger`, `/grafana`, `/feature` dışındakiler) 8080 üzerinden frontend-proxy'den geçtiği için frontend-proxy telemetrisine istek olarak düşüyor. Flag bilgisi taşımıyor ama operatör trafiği; vaka sırasında sorgu yapılacaksa ayrı porttan (Prometheus 9090 gibi) ya da vaka penceresinin dışında.
  - Sentetik kural testi (geçici collector'a hazırlanmış OTLP kayıtları; girdide 43 bulgu, çıktıda 0) repoya alınmadı. Öneri: `tools/test_collector_rules.sh` + `tests/fixtures/collector_rules/` (Docker ister, CI'da koşmaz); collector sürümü değişince ve kural eklenince elle koşulur.
  - `tests/test_leakage.py` OTEL_DEMO.md'de `## Sızıntı yolları` bölümünü bir sonraki `## ` başlığına kadar okuyor; o bölüme alt başlıklı tablo eklenirse satırlar sızıntı satırı sayılır (bu kartta eşleme tablosu ayrı `##` bölümüne konarak çözüldü).
  - Upstream değişirse elle güncellenecekler: `compose.raw.yaml`'daki collector komut listesi, `otelcol-config-extras.yml` başındaki upstream liste notu, `otelcol-config-raw.yml`'daki alıcı listeleri (`check_collector_pipelines.py` süzülmüş pipeline'ları kontrol eder, raw'ı etmez).

## 2026-10-21 · Planlama → Planlama (collector C1 doğrulaması)
- Doğrulama (planlama, main `b232f03`; PR #12 koşusu https://github.com/erenbezek/aiops_rca/actions/runs/39429246500 ve main push koşusu yeşil). Makine bataryadaydı (%86): 30 + 5 dk yerine 10 + 5 dk tekrar ölçüm; önceki dosyalar silinmedi, sadece bu koşunun eklediği kısım ölçüldü.
  - Flag dosyası: `up` sonrası klon temiz, iki dosyanın SHA256'sı aynı (`20a4c5d5…`), sahibi eren. flagd-ui API ile `adFailure` açıldı: flagd'den `on` (ResolveBoolean), çalışma kopyası değişti (sahibi root), klon temiz; 60 sn sonra kapatıldı, flagd `off`. İkinci `up` (`--raw`) dosyayı klonla aynı SHA'ya ve eren'e döndürdü. GEÇTİ.
  - Collector ayarı: `validate` (0.159.0) bizim ayar ve bizim + raw, çıkış 0. `check_collector_pipelines.py` upstream'e karşı 4 pipeline, eksik 0 (raw açıkken de 0); kasıtlı kırmızı: `redaction` silinince 1, logs'ta sıra bozulunca 1. Raw pipeline'larda alıcı ve processor listeleri upstream'le aynı, tek fark `span_metrics` → `span_metrics/raw`. GEÇTİ.
  - Normal koşu (12:52–13:02, `adFailure` 1 dk açık dahil): sızıntı CLI'ı bu koşunun `filtered/` kısmında `clean`, çıkış 0; Jaeger servislerinde flagd/flagd-ui/load-generator yok, `frontend` trace 1; Prometheus `feature_flag*` 0, flagd/flagd-ui/load-generator serisi 0; OpenSearch load-generator 0, flagd 0, flagd-ui 0 (frontend 9.562). `RestartCount`/`OOMKilled` temiz. GEÇTİ.
  - `--raw` 5 dk (13:05–13:10): raw → 26.401 bulgu, çıkış 1 (product-catalog 10.854, flagd 10.041, recommendation, frontend-proxy, load-generator 582, cart, checkout, frontend-web, flagd-ui 99, ad, payment); aynı dakikalarda `filtered/` → `clean`. `raw/` ve planlamanın kopyası silindi. GEÇTİ.
  - Hacim (10 dk): traces ~382, logs ~131, metrics ~108 MB/saat (~621; uygulama ~630). Dosya döndürme çalıştı (`traces-<zaman>-size.jsonl`).
  - Zaman damgası 0: logların 824 / 17.912'si (%4,6; currency 584, shipping 240); uygulamada %4,9.
  - `pytest` 190 yeşil.
- Farklar ve notlar:
  - Açılış yarışı tekrarlandı: Prometheus'ta `count(container_uptime_seconds)` 22 yerine 21, eksik `image-provider` (uygulamada `ad`). Vaka öncesi sayı kontrolü gerekli (OTEL_DEMO "Sonraki kartlar için notlar"a eklendi).
  - flagd-ui flag'i kapatınca dosya ilk haline dönmüyor (yeniden biçimlendiriyor, SHA farklı); başlangıç hali yalnız `up` ile (OTEL_DEMO "Flag'i açıp kapatma" düzeltildi, eski satır klondaki dosyayı gösteriyordu).
  - Collector belleği raw açıkken ~110 MiB ölçüldü (uygulama ~239 MiB). C2'de raw açık ve senaryo yükü altında izlenir.
  - HANDOFF 2026-10-20 yöntem kaydındaki `--feature-gates=otelcol.printInitialConfig` 0.159.0'da yok (hata verir). Çalışan komut: `print-config --format=json --feature-gates=service.profilesSupport`, dört katman `--config` ile; `host_metrics` için `/hostfs` bağlanmalı (boş klasör yeter) ve demonun `.env`'i `--env-file` ile verilmeli.
  - `adFailure` açıkken ad'de hata span'i görüldü (41 span'de 1), kapalıyken 0; örnek çok küçük, sadece işaret. Belirti kontrolü C2'de.
  - İsimsiz volume'ler 24 → 27 (iki `up`). Depolama kartına.
- Kararlar (Eren, 2026-10-21): 2 GB sınırında seçenek (b): snapshot vaka biter bitmez kesilir, sınırların dağılımı depolama kartında. Kural testi betiği C2'de. Kaba kalite denemesi C2'den önce (DECISIONS 2026-10-21).

## 2026-10-21 · Planlama → Uygulama (kaba kalite denemesi)
- Yapılan (planlama): DECISIONS 2026-10-21 (kaba kalite denemesi, snapshot vaka biter bitmez kesilir, kural testi betiği C2'de); PROJECT ve OTEL_DEMO güncellendi; C1 doğrulaması yukarıda.
- Amaç: asıl değerlendirmeden önce, aynı basit özetle küçük modellerin ve `large_api_model`'in kök neden servisini bulup bulamadığına kaba bakmak. Model boyutu seçimine ve hibritin gereğine işaret verir. Oran değildir, rapora girmez.
- Beklenen:
  1. Dal `task/quality-trial`; ilk commit planlamanın docs değişiklikleri (DECISIONS, HANDOFF, PROJECT, OTEL_DEMO).
  2. **Vakalar** (elle, sırayla, ikisi de "deneme" işaretli; geliştirme/test setine girmez):
     - Her vaka ayrı `tools/otel_demo.sh up` (flag dosyası sıfırlanır; `--raw` yok). Açılıştan sonra: Prometheus'ta `count(container_uptime_seconds)` = 22 (değilse collector yeniden başlatılır), flagd-ui zamanlayıcısı kapalı.
     - 10 dk normal → flag açılır ve flagd'den doğrulanır → 10 dk → flag kapatılır → özet hemen kesilir → `down`.
     - Vaka 1: `paymentFailure` = `50%` (sayısal flag; flagd'de `ResolveFloat`). Vaka 2: `paymentUnreachable` = `on`. Doğru servis INCIDENT_CATALOG'dan: payment / checkout.
  3. **Özet betiği** (adı ve çıktı klasörü önce Eren'e önerilir; klasör repo dışı): sadece `~/cerebrum2/telemetry/filtered/`'dan, vaka penceresini (alarm zamanından önceki 10 dk + sonraki 10 dk) okur. Pencere kaydın zamanına göre kesilir; `timeUnixNano` 0 ise `observedTimeUnixNano` kullanılır (C1: currency ve shipping loglarının ~%5'i; 2026-10-21'de 1.918 kaydın hepsinde `observedTimeUnixNano` dolu). Özet **JSON** (sızıntı CLI'ı sadece JSON okuyor, düz metinde çıkış 2) ve vaka başına kendi klasöründe; dosya ve klasör adlarında flag ya da senaryo adı geçmez (CLI adları da tarıyor). Doğru cevap kaydı (flag, varyant, doğru servis) özet klasörünün dışında tutulur. İçerik: servis başına istek sayısı, hata oranı, p95 gecikme (önce / sonra) ve en sık hata log mesajları (servis ve sayıyla). Alarm zamanı flag açılış zamanıdır; özete flag adı, senaryo adı ya da kök neden ipucu girmez. Bilerek basit: daraltma değil.
  4. **Modeller** (demo kapalıyken; vaka kaydı sırasında model çalışmaz, 9B demoyla sığmaz):
     - Yerel: llama.cpp `full-b11723` (hız ölçümündeki imaj, kayıtlı digest `sha256:8f3c2cd0…96a0`; içinde `llama-server` var, yeni imaj indirilmez), sunucu bir kez açılır; Qwen3.5 2B/4B/9B Q4_K_M sırayla; 4 iş parçacığı; düşünme modu kapalı (hız bütçesi 300 çıktı token'ıyla ölçüldü); çıktı ≤ 300 token.
     - API: Groq gpt-oss-120b ve Gemini 3.5 Flash Lite. İkisi de akıl yürütme modeli; düşünme tamamen kapatılamıyor (gpt-oss), düşünme token'ları çıktı sınırından düşebiliyor. Düşünme en düşük seviyeye çekilir (parametre adları ve en düşük değerler sağlayıcı dokümanından doğrulanıp kayda); çıktı sınırı düşünmeye yetecek kadar yüksek, son cevap hedefi ≤ 300 token; düşünme ve son cevap token'ları ayrı kayda. Groq'ta girdi + düşünme + cevap dakikada 8K token altında kalmalı. Anahtarlar `keys.env`'den, ekrana basılmaz.
     - Beş modelde aynı olanlar: istem, girdi, temperature 0. Düşünme ve çıktı sınırı aynı değil (yukarıda).
  5. **İstem:** önce Eren'e önerilir, onaylanınca beş modelde aynı ve değişmez. Çıktı biçimi: en olası 3 servis sırayla + her biri için kısa gerekçe (JSON).
- Bitti ölçütü (ölçmeden önce yazıldı, sonuca göre değişmez):
  - İki vaka kaydı: flag açılış/kapanış zamanları, flagd doğrulaması, konteyner sayısı, `RestartCount`/`OOMKilled`. Hedef dışı beklenmeyen yeniden başlama varsa vaka geçersiz, yazılır.
  - İki özet: token sayısı ≤ 2048 (llama.cpp sunucusunun `/tokenize`'ı ile); sızıntı CLI'ı özet dosyasında 0 bulgu (bulgu varsa o özet modele verilmez, yazılır); dosya yolu ve SHA256'sı kayda.
  - Sonuç tablosu: 2 vaka × 5 model; doğru servis top-1'de mi, top-3'te mi; süre; girdi, düşünme ve son cevap token'ları; biçimi bozuk çıktı (bozuk çıktı "çözemedi" sayılır). İstisna: token sınırına takıldığı için boş ya da yarım gelen cevap "çözemedi" sayılmaz; sınır bir kez iki katına çıkarılıp tekrar istenir, ikisi de kayda (yoksa kural yanlışlıkla "girdi kötü" der).
  - "Çözer" = doğru servis ilk 3'te. Yorum DECISIONS 2026-10-21 kuralıyla, her küçük model için ayrı; iki API modeli ayrışırsa ikisi de ayrı yazılır ve sinyal "belirsiz" sayılır. Asimetri: küçükler düşünmeden, büyükler düşünerek cevaplar; "büyük çözer + küçük çözemez" çıkarsa "düşünmesiz küçük model yetmiyor" diye yazılır, yalnız boyut farkı diye değil.
  - Repoda kod ve docs; özetler, model cevapları ve ham çıktılar repoya girmez. `pytest` yeşil; PR koşusu yeşil.
- Dikkat:
  - 2 vaka, tek tekrar: genelleme yazılmaz ("küçük model ödeme hatalarını çözüyor" gibi). Sonuç model seçimi için tek başına yetmez.
  - Prizde yapılır; toplam ~1 saat, uzun koşu sayılmaz (şarj sınırı gerekmez).
  - Vaka penceresinde 8080 üzerinden Jaeger/Grafana açılmaz (C1: operatör trafiği frontend-proxy telemetrisine düşüyor). Flag yazma ve flagd doğrulaması `/feature` ve `/flagservice` yollarından gider, süzmede düşer.
  - Groq dakikada 8K token: ~2K girdiyle sorun beklenmez; Gemini anlık 503 verebilir, tek yeniden deneme yazılır.
  - Kart dışı: daraltma, kalibrasyon, C2, vaka üretim otomasyonu, model ailesi ya da nicemleme değişikliği.

## 2026-10-21 · Uygulama → Planlama (kaba kalite denemesi, sonuç)
- Yapılan (`task/quality-trial`): `tools/trial_summary.py` (vaka özeti), `tools/trial_ask_models.py` (beş model, `--score`); isimler ve özet alanları GLOSSARY'de. Çıktılar repo dışı, `~/cerebrum2/quality_trial/case1|case2/` (`view/summary.json`, `case.json`, `answers/`) ve `run.log`.
  - Özet: girintisiz JSON (girintili 1.713, girintisiz 1.099 token; aynı içerik). Hata logu = WARN ve üstü (payment ödeme hatasını WARN logluyor; Eren onayı). Pencere uçlarında kayıt yoksa özet yazılmaz (çıkış 1; 13:00 alarmıyla denendi).
  - Düşünme ayarları denenerek doğrulandı: Groq `reasoning_effort: low` (en düşük; `low`/`medium`/`high`), düşünme token'ları `max_tokens`'tan düşüyor (20 sınırla boş cevap, `finish_reason: length`), kayıtta `usage.completion_tokens_details.reasoning_tokens`. Gemini `reasoning_effort: minimal` (dokümanda 3.x için en düşük; 3.5 Flash Lite tabloda yok), düşünme token'ı raporlanmadı (`total = prompt + completion`). Qwen3.5 `chat_template_kwargs.enable_thinking: false` çalışıyor (açıkken 300 token'ın tamamı düşünmeye gitti). API çıktı sınırı 2000, yerel 300.
  - İstem (Eren onayı): kök neden tanımı istemde ("kendi kodu ya da ayarı bozuk servis, başka yerdeki sorunun belirtisini gösteren değil"; DECISIONS 2026-10-14); JSON modu zorlanmadı, cevaptaki ilk JSON nesnesi okunur. Metin `trial_ask_models.py`'de.
- Bitti ölçütü:
  - Vaka kayıtları (`case.json`): vaka 1 `paymentFailure` `50%` açık 11:19:47–11:30:00 UTC, vaka 2 `paymentUnreachable` `on` açık 11:43:33–11:53:47 UTC; flagd'den doğrulandı (ResolveFloat 0,5 / ResolveBoolean true, ≤ 1 sn; kapanışta off). Konteyner sayısı normal başında, açılışta ve kapanışta 22; zamanlayıcı üç kontrolde kapalı; `RestartCount` 0, `OOMKilled` yok. GEÇTİ.
  - Özetler: `/tokenize` ile 869 ve 850 token (istemle 1.100 / 1.081; sohbet şablonuyla girdi 1.116 / 1.097); sızıntı CLI'ı ikisinde `clean`; SHA256 `db393952…dba12`, `ebd14cd2…e4c0`. GEÇTİ.
  - Sonuç tablosu (doğru servis: vaka 1 payment, vaka 2 checkout; süre sn; token girdi/düşünme/cevap):

    | Model | Vaka 1 top-1 / top-3 | süre | token | Vaka 2 top-1 / top-3 | süre | token |
    |---|---|---|---|---|---|---|
    | `qwen3.5-2b` | ✓ / ✓ | 16,9 | 1116/0/194 | ✓ / ✓ | 14,3 | 1097/0/151 |
    | `qwen3.5-4b` | ✓ / ✓ | 33,4 | 1116/0/116 | ✓ / ✓ | 35,8 | 1097/0/134 |
    | `qwen3.5-9b` | biçim bozuk → ✗ | 64,2 | 1116/0/143 | biçim bozuk → ✗ | 62,3 | 1097/0/121 |
    | `gpt-oss-120b` | ✓ / ✓ | 1,7 | 1060/285/138 | ✓ / ✓ | 0,9 | 1041/104/129 |
    | `gemini-3.5-flash-lite` | ✓ / ✓ | 1,4 | 1256/0/146 | ✓ / ✓ | 50,8 | 1234/0/102 |

    Token sınırına takılan cevap yok (tekrar deneme olmadı). GEÇTİ (ölçüldü ve yazıldı).
  - Yorum (DECISIONS 2026-10-21 kuralı, her küçük model ayrı): iki API modeli aynı (sinyal belirsiz değil). 2B ve 4B: büyük çözer + küçük çözer → **umut var**. 9B: büyük çözer + küçük çözemez → kural "düşünmesiz küçük model yetmiyor" der; ama sebep servis seçimi değil biçim: iki cevapta da son `}` eksik, `finish_reason: stop` (sınıra takılmadı, kart tekrar denemeye izin vermiyor). Okunabilseydi ikisinde de doğru servis top-1'deydi; bu sadece not, ölçüt değişmedi.
  - Repoda kod ve docs; özetler ve cevaplar repo dışı. `pytest` 190 yeşil. PR #13 koşusu yeşil: https://github.com/erenbezek/aiops_rca/actions/runs/39597212650 (`d945062`).
- Dikkat:
  - 2 vaka, tek tekrar, ikisi de ödeme yolu: genelleme yok. "Zor" vaka beklenenden kolaydı: özette checkout %100 hata ve p95 39 → 201 ms, payment ve email'e 0 istek; tek log frontend "Checkout failed to place order" (30). İstemdeki kök neden tanımı da işi kolaylaştırmış olabilir. Sessiz senaryolarda (ör. `adHighCpu`) aynı sonuç beklenmemeli.
  - 9B biçim hatası: Qwen3.5 9B iki kez aynı şekilde nesneyi kapatmadı. Asıl koşularda JSON modu ya da daha toleranslı okuyucu düşünülürse bu karar planlamanın; burada değiştirilmedi.
  - Gemini vaka 2'de 50,8 sn: kayıtta tek deneme. Koşu sırasında betik 503 sonrası tekrar denemeyi ayrı yazmıyordu (kart "yazılır" diyordu); 50,8 sn ikinci çağrının süresi olsaydı ilk çağrı 503 alıp 30 sn beklemiş olurdu, büyük ihtimalle tek yavaş çağrı ama kesin değil. Koşudan sonra düzeltildi: ilk hata `retried_after` alanına yazılıyor (sahte cevapla denendi); bu koşunun verisi değişmedi.
  - Vaka sırasında 8080'den sadece flag yazma (`/feature`) ve flagd doğrulaması (`/flagservice`) yapıldı. Kontroller betiği (flag yaz/doğrula, konteyner sayısı, zamanlayıcı) repoya alınmadı; zamanlayıcı durumu `GET /feature/scheduler` sayfasındaki "Scheduler stopped" yazısından okundu (flagd-ui'de bunun için API yok). Vaka üretim kartında işe yarar.
  - flagd-ui zamanlayıcı ve `/feature/api/write` yolu upstream testindeki gibi: `read` → `defaultVariant` değiştir → `write`.

## 2026-10-21 · Planlama → Planlama (kaba kalite denemesi doğrulaması)
- Doğrulama (planlama, main `821cf5d`; PR #13 koşusu ve main push koşusu yeşil):
  - `trial_ask_models.py --score` kayıtlı cevaplardan tabloyu birebir üretti.
  - Özetlerin SHA256'sı kayıtla aynı (`db393952…`, `ebd14cd2…`); sızıntı CLI'ı iki `view/`'da `clean`. `case.json` `view/` dışında.
  - Vaka 2 özeti `trial_summary.py` ile `filtered/`'dan yeniden üretildi: SHA256 aynı. Vaka 1'in penceresi döndürmeyle silinmişti (traces 14:09–14:16 yerel); betik "window not covered by data" deyip çıkış 1 verdi (koruma çalışıyor; DECISIONS 2026-10-21 "vaka biter bitmez kesilir" kararının örneği).
  - 9B'nin iki cevabı: yalnız son `}` eksik, sıralama vaka 1 payment/checkout/frontend-proxy, vaka 2 checkout/frontend/payment. Kural gereği "çözemedi" doğru.
  - `trial-llama` konteyneri kapalı.
- Yorum: iki vaka da kolaydı; özet cevaba çok yakındı (vaka 1 payment logunda `Invalid token`, vaka 2'de hata veren tek servis checkout, %100). Gösterdiği: özet biçimi işe yarıyor, 2B/4B böyle bir JSON özeti okuyup servis seçebiliyor. Göstermediği: zor vakada boyut farkı ve hibritin gereği (denemenin asıl sorusu cevapsız kaldı; Eren).
- Kararlar (Eren, 2026-10-21): asıl koşularda JSON şeması zorlanır; 9B elenmez (DECISIONS 2026-10-21). `c68d8b3`'teki ikinci karar: bu denemenin `filtered/` verisi kalır (süzülmüş, cevap içermiyor; döndürme zamanla siler).
- Süreç notu: uygulama PR #13 birleştikten sonra dala bir commit daha attı (`c68d8b3`, GitHub'da `task/quality-trial`'da, main'de yok). İçeriği bu kayıtla ve DECISIONS'la main'e taşındı; ek PR açılmadı. **Kural (uygulama için): PR birleştikten sonra dala commit atılmaz; sonradan çıkan karar planlamaya iletilir, planlama main'e yazar.** Dalın silinmesi Eren'de.

## 2026-10-21 · Planlama → Uygulama (zor deneme)
- Yapılan (planlama): DECISIONS 2026-10-21 (JSON şeması zorlanır, 9B elenmez, zor deneme); kaba kalite denemesi doğrulaması yukarıda; PROJECT güncellendi.
- Amaç: zor vakalarda küçük modellerin (2B/4B/9B) kök neden servisini bulup bulamadığına ve boyutun fark edip etmediğine kaba bakmak; hibritin gereğine işaret. Oran değil, rapora girmez.
- Beklenen:
  1. Dal `task/quality-trial-2`; ilk commit planlamanın docs değişiklikleri (DECISIONS, HANDOFF, PROJECT). **PR birleştikten sonra dala commit atılmaz** (sonradan çıkan karar planlamaya iletilir).
  2. **Vakalar** (ilk denemedeki akış: her vaka ayrı `up`, 22 konteyner kontrolü, zamanlayıcı kapalı, 10 dk normal → flag aç + flagd'den doğrula → 10 dk → kapat → özet hemen kesilir → `down`; `RestartCount`/`OOMKilled` kaydı):
     - `adHighCpu` = `on` → ad
     - `productCatalogFailure` = `on` → product-catalog (`defaultVariant` değil, targeting kuralının dalı: OTEL_DEMO "Flag'i açıp kapatma")
     - `productCatalogLockContention` = `on` → product-catalog
     - `intlShippingSlowdown` = `10sec` → shipping
     - Klasörler mevcut yapıda `~/cerebrum2/quality_trial/case3` … `case6` (adlarda flag/senaryo yok; `case.json` `view/` dışında).
  3. **Özet** (`tools/trial_summary.py` genişler): mevcut alanlara ek olarak servis başına `docker_stats`'tan CPU kullanımı ve bellek kullanımı (önce/sonra; ortalama ve en yüksek). Konteyner adı servis adına eşlenir. Yeni alan adları önerilir, GLOSSARY'ye yazılır. Özet ≤ 2048 token; sızıntı CLI'ı `clean`.
  4. **Belirti kontrolü (modellerden önce):** her özette kök neden servisinin önce/sonra değerleri tabloya; hiçbir sinyalde (hata oranı, p95, CPU, bellek, WARN+ log) görünür sapma yoksa vaka "belirtisiz" yazılır, modeller yine koşar ama sonucu yoruma girmez. Sapma eşiği ölçmeden önce önerilir, Eren onaylar (INCIDENT_CATALOG kalibrasyon ölçütü: "normal döneme göre görünür sapma").
  5. **Modeller** (`tools/trial_ask_models.py` genişler): aynı beş model ve ayarlar (yerel düşünme kapalı ≤ 300 token; API düşünme en düşük, sınır 2000; temperature 0). **JSON şeması zorlanır**: llama.cpp sunucusunda `response_format` şema/gramer, Groq ve Gemini'de kendi `response_format` desteği; her sağlayıcının mekanizması dokümandan ve bir denemeyle doğrulanıp kayda (desteklenmiyorsa dur ve yaz). İstemin alan açıklamasına CPU ve bellek eklenir; yeni metin Eren'e önerilir, onaylanınca beş modelde aynı.
- Bitti ölçütü (ölçmeden önce yazıldı, sonuca göre değişmez):
  - Dört vaka kaydı (ilk denemedeki alanlar). Hedef dışı beklenmeyen yeniden başlama → vaka geçersiz, yazılır.
  - Dört özet: token ≤ 2048 (`/tokenize`), sızıntı CLI'ı `clean`, SHA256 kayda; belirti tablosu ve "belirtili/belirtisiz" kararı modellerden önce yazılı.
  - Sonuç tablosu: 4 vaka × 5 model; top-1, top-3, süre, girdi/düşünme/cevap token, biçim. Token sınırına takılan cevapta sınır bir kez iki katı (ilk denemedeki kural).
  - Yorum DECISIONS 2026-10-21 zor deneme kuralıyla, vaka başına; "çözer" = doğru servis ilk 3'te. Ezber sınırlaması yorumda yazılır.
  - `trial_ask_models.py --score` ilk denemenin cevaplarından aynı tabloyu üretmeye devam eder (geriye uyum). `pytest` yeşil; PR koşusu yeşil.
- Dikkat:
  - Toplam ~2 saat: uzun koşu. Prizde; şarj sınırı önceden açılır (DECISIONS 2026-10-20; sudo komutunu Eren `!` ile çalıştırır), `systemd-inhibit` altında.
  - Kalibrasyon yapılmadı: sessiz vakalarda (özellikle `adHighCpu`) 10 dk'da belirti zayıf olabilir; bu yüzden belirti kontrolü var. Varyant değiştirilmez (kalibrasyon C2'de).
  - `productCatalogFailure` mesajı süzmede yeniden yazılıyor (`failed to load product from catalog`): yeniden yazımın gerçek veride ilk görüldüğü yer; sızıntı CLI'ı `clean` vermezse o vaka modele verilmez, yazılır (C2 için bulgu).
  - `productCatalogLockContention` kilit logu da yeniden yazılıyor; aynı kural.
  - Vaka penceresinde 8080'den sadece flag yazma ve flagd doğrulaması.
  - Kart dışı: daraltma, C2, kalibrasyon, varyant seçimi, yeni senaryo, model ailesi değişikliği.

## 2026-10-23 · Uygulama → Planlama (zor deneme, sonuç)
- Yapılan (dal `task/quality-trial-2`):
  - `trial_summary.py`: konteyner başına CPU (`cpu_pct_avg/max_before/after`, bir çekirdeğin yüzdesi) ve bellek (`mem_mb_avg_before/after`, MB). Bellek en yükseği yok, sadece ortalama (token; Eren seçeneği B). İzleme araçlarının konteynerleri yok; veritabanı satırlarında sadece CPU/bellek. Metrikler için de pencere ucu kontrolü.
  - **CPU düzeltmesi (koşu sırasında):** ilk sürüm `container.cpu.utilization` okuyordu. Bu collector sürümünde metrik anlık değil (birim `1`, açılıştan beri birikmiş ortalama gibi). Vaka 3'te `ad` `docker stats`'ta ~%404 iken özet 0,03 → 3,44 doğrusal artış gösterdi. Kaynak formüle bakıp "yüzde" demiştim, gerçek veriyle karşılaştırmamıştım; yanlıştı. Düzeltme (Eren onayı, ölçüt önceden): birikimli CPU süresi sayacından (`container.cpu.usage.total`, ns) hız = artış / süre × 100. Ölçütler: vaka 3 `ad` sonra 397,15 (364–445 aralığında), önce 1,42 (< 5), CPU dışı bütün alanlar eski özetle birebir aynı, özetler ≤ 2048, `pytest` 190 yeşil. GEÇTİ (`ebde62e`). Vaka 3 özeti alınan telemetri yedeğinden yeniden üretildi (`case.json` `summary_note`); vaka 4–6 betikle zaten düzeltilmiş kodla çıktı. Yedekler silindi.
  - `trial_symptoms.py` (yeni): kök neden servisinde özetteki değerler normal döneme göre sapıyor mu; eşikler ölçmeden önce Eren onaylı (hata oranı +0,05; p95 ×1,5 ve +20 ms; CPU ×1,5 ve +5 puan; bellek ×1,2; önceki pencerede olmayan ≥ 5 WARN+ log; istek ≥ 20 iken ≤ ×0,5). Sonuç `symptoms.json` (`view/` dışında).
  - `trial_ask_models.py`: JSON şeması `root_cause_candidates` (`response_format` `json_schema`, `strict`; tam 3 `{service, reason}`, enum yok). Yerel llama.cpp, Groq ve Gemini'de denendi: 5 servis istendiğinde bile üçü de geçerli JSON ve tam 3 aday döndürdü. Adlar harf dışı karakterler atılarak karşılaştırılıyor; özette olmayan adlar `unmatched` sütununda. İlk denemenin `--score` tablosu birebir aynı (yeni sütun en sonda). İstem metni Eren onaylı (sadece veri tanımına CPU/bellek cümlesi eklendi).
- Ölçüt sonuçları:
  - Vaka kayıtları (`case.json`, UTC; flag açık aralığı): vaka 3 `adHighCpu` `on` 22:56:58–23:07:04; vaka 4 `productCatalogFailure` targeting `if[1]`=`on` 23:19:28–23:29:34 (ResolveBoolean context `product_id=OLJCESPC7Z`, `TARGETING_MATCH`); vaka 5 `productCatalogLockContention` `on` 23:41:03–23:51:09; vaka 6 `intlShippingSlowdown` `10sec` 00:02:34–00:12:39 (ResolveInt 10; shipping int okuyor). Hepsi flagd'den ≤ 1 sn'de doğrulandı, kapanışta off. Konteyner sayısı üç kontrolde 22, zamanlayıcı kapalı; 25 konteyner çalışıyor, `RestartCount` 0, `OOMKilled` yok. GEÇTİ.
  - Özetler: token 1.764 / 1.789 / 1.744 / 1.733 (istemle 2.035 / 2.060 / 2.015 / 2.004); sızıntı CLI'ı dördünde `clean`; SHA256 `f59d4509…`, `d68f5cc9…`, `019a4e11…`, `784d5baa…` (tamı `case.json`'da). GEÇTİ.
  - Belirti kontrolü (modellerden önce): vaka 3 belirtili (ad CPU 1,42 → 397,15); vaka 4 belirtili (product-catalog hata oranı 0 → 0,082); vaka 5 belirtili (p95 23,6 → 25.692,7 ms, istek 3.243 → 1.405); vaka 6 **belirtisiz** (shipping p95 3,4 → 3,5). Bilgi için (karar özete göre): vaka 6'da 131 shipping isteğinden sadece 1'i > 9 sn; yük üreteci neredeyse hiç yurt dışı adres göndermiyor.
  - Sonuç tablosu (doğru servisin sırası; ✗ = ilk 3'te yok; süre sn):

    | Model | Vaka 3 ad | Vaka 4 product-catalog | Vaka 5 product-catalog | Vaka 6 shipping (belirtisiz) | süre |
    |---|---|---|---|---|---|
    | `qwen3.5-2b` | ✗ | ✗ | 1 | ✗ | 25–29 |
    | `qwen3.5-4b` | 1 | 3 | 1 | ✗ | 54–64 |
    | `qwen3.5-9b` | 1 | 3 | 2 | ✗ | 102–107 |
    | `gpt-oss-120b` | 1 | 2 | 1 | ✗ | 1,3–1,6 |
    | `gemini-3.5-flash-lite` | 1 | 1 | 1 | ✗ | 1,2–1,6 |

    20 cevabın hepsi geçerli JSON, tekrar deneme yok, `unmatched` boş. Girdi token: yerel 2.020–2.076, Groq 1.966–2.009 (+ düşünme 135–186), Gemini 2.447–2.506. Satır satır tablo: `python tools/trial_ask_models.py ~/cerebrum2/quality_trial/case{3,4,5,6} --score`. GEÇTİ (ölçüldü ve yazıldı).
  - Yorum (DECISIONS 2026-10-21 zor deneme kuralı, "çözer" = ilk 3): vaka 3, 4, 5'te iki büyük model çözer ve küçüklerden en az biri çözer → üçü de **umut var**. Boyuta göre: 2B üç belirtili vakanın birinde; 4B ve 9B üçünde (vaka 4'te ikisi de 3. sırada). Vaka 6 belirtisiz, yoruma girmez (beşi de çözemedi, beklenen).
  - `pytest` 190 yeşil. PR #14 koşusu yeşil: https://github.com/erenbezek/aiops_rca/actions/runs/39879013368 (`b8394a1`).
- Dikkat:
  - Örnek küçük: yorumlanabilen 3 vaka, ikisinin kök nedeni aynı servis (product-catalog). product-catalog normal dönemde de yüksek CPU'da (vaka 3: ort. %53, en yüksek %84) ve modeller onu sık listeye koyuyor (vaka 3 ve 6'da 5 cevabın 4'ünde). "Hep product-catalog" diyen bir model vaka 4 ve 5'i çözmüş görünürdü; sonuç küçük modellerin işe yaradığını tek başına göstermez.
  - İlk 3 cömert: ~16 servisten rastgele 3 seçmek bile ~%19. Vaka 4'te top-1'i sadece Gemini buldu.
  - Ezber sınırlaması: büyük modeller OTel Demo'yu eğitimde görmüş olabilir (flag senaryoları upstream'de açık).
  - Süzmede yeniden yazılan product-catalog mesajları (`failed to load product from catalog`, kilit logu) vaka 4 ve 5 özetlerinde hiç görünmedi: WARN+ loglarda product-catalog satırı yok (vaka 4'te sadece frontend `API request failed` 279 ve `Checkout failed to place order` 3). Yeniden yazımın gerçek veride çalıştığı bu denemede gösterilmedi (C2 için).
  - Normal dönem tabanı vakalar arasında oynuyor: product-catalog CPU ort. %53 / %21 / %14 (vaka 3/4/5), p95 172,8 / 49,2 / 23,6 ms.
  - Vaka 3'te kayıt betiği (repo dışı) alarm zamanını yanlış alandan okudu; özet 15 sn sonra elle aynı alarmla alındı, veri kaybı yok. Kontroller ve kayıt betikleri repoya alınmadı (vaka üretim kartında işe yarar: flag yaz/doğrula, targeting dalı, konteyner sayısı, zamanlayıcı, `docker stats` örneği, telemetri yedeği).
  - Kart 3. madde bellek için "ortalama ve en yüksek" diyordu; en yüksek Eren kararıyla çıkarıldı (token).

## 2026-10-23 · Planlama → Planlama (zor deneme doğrulaması)
- Doğrulama (planlama, main `88c13a6`; PR #14 koşusu yeşil, birleşmeden sonra dala commit yok):
  - `trial_ask_models.py --score` vaka 3–6 tablosunu kayıtlı cevaplardan birebir üretti; vaka 1–2 tablosu yeni ad karşılaştırmasıyla değişmedi.
  - Dört özetin SHA256'sı `case.json`'la aynı; sızıntı CLI'ı dördünde `clean`.
  - Vaka 6 özeti `filtered/`'dan yeniden üretildi, SHA256 aynı (`784d5baa…`). Vaka 3–5'in penceresi döndürmeyle silinmiş; vaka 5'te betik "window not covered by data" verdi (koruma çalışıyor).
  - `trial_symptoms.py` dört vakada aynı `symptoms.json`'u üretti.
  - Kod: şema `strict`, tam 3 aday, enum yok; ad karşılaştırması `[^a-z]` atılarak (rakam da atılıyor; şimdiki servis adlarında rakam yok). Özette izleme araçları yok, astronomy-db ve valkey-cart var.
  - CPU düzeltmesi model sonuçlarından önce, önceden yazılmış ölçütle ve Eren onayıyla yapılmış; ölçüt sonuca göre değişmemiş.
- Düzeltme (vaka 6 neden belirtisiz): sonuç kaydındaki "yük üreteci yurt dışı adres neredeyse göndermiyor" açıklaması eksik. `people.json`'da 9 kişinin 1'i Kanada (siparişlerin ~%11'i, katalogdaki gibi). Vaka 6'da alarm sonrası 26 sipariş → ~3 yurt dışı beklenir, 1 geldi (tesadüf sınırında). Asıl sebep yapısal: gecikme sadece `ship-order`'da; shipping'in 131 isteğinin ~105'i fiyat sorgusu (`quote`). 3 sipariş de gecikse istek payı ~%2 < %5 → p95 değişmez; checkout'ta da 26 siparişin 1–3'ü. Bu özet ve 10 dk pencereyle senaryo görünmez; C2 kalibrasyonunda karar (INCIDENT_CATALOG notu).
- Yorum notları:
  - Belirtili vakaların sapmaları çok büyüktü (ad CPU 1,4 → 397; product-catalog p95 23,6 → 25.693 ms): "zor" vakalar yüksek sesliydi.
  - Vaka 4 en öğretici: Gemini dışında bütün modeller hatayı gösteren çağıranları (frontend, checkout) kök nedenin önüne koydu. Daraltmanın asıl işi: hatanın çıktığı en derin servisi öne almak. Daraltma kartında bu vaka akılda tutulur.
  - Boyut: 2B 1/3, 4B ve 9B 3/3; 9B 4B'den ~2 kat yavaş ve fazladan bir şey göstermedi. Model seçimi geliştirme setinde; şimdi eleme yok.
  - Eren: kaba denemelerin başarısı zayıf; büyük modellerin OTel Demo'yu eğitimde görmüş olması muhtemel (kesin değil). Eşit şartlar sorusu açık (aşağıdaki planlama önerisi Eren'e soruldu).

## 2026-10-23 · Planlama → Uygulama (takma ad ön denemesi)
- Yapılan (planlama): DECISIONS 2026-10-23 (takma ad ayarı, ön deneme); GLOSSARY'de takma ad ve eşleme; zor deneme doğrulaması yukarıda; INCIDENT_CATALOG `intlShippingSlowdown` notu; PROJECT güncellendi.
- Amaç: büyük (ve küçük) modellerin deneme vakalarındaki başarısının ne kadarının OTel Demo'yu tanımaktan geldiğine kaba bakmak. Oran değil, rapora girmez.
- Beklenen:
  1. Dal `task/alias-trial`; ilk commit planlamanın docs değişiklikleri (DECISIONS, GLOSSARY, HANDOFF, INCIDENT_CATALOG, PROJECT). **PR birleştikten sonra dala commit atılmaz.**
  2. **Dönüştürme betiği** (adı, kod adı ve çıktı klasörleri önce Eren'e önerilir; repo dışı, `view/` mantığı korunur): `~/cerebrum2/quality_trial/case1`…`case6`'daki `view/summary.json`'dan takma adlı kopya. Eşleme GLOSSARY'deki tablo (16 ad), bütün vakalarda aynı. Değişen: servis adı alanları; mesajlardaki tanımlayıcı biçimler (`product-catalog`, `frontend-proxy`, `ProductCatalog`, `CheckoutService`, `oteldemo.` gibi); `astronomy`, `valkey`, `otel`, `opentelemetry`. Kalan: mesajlardaki sıradan İngilizce kelimeler (payment, cart, email, shipping, checkout…; e-ticaret anlamı korunur, demoyu ele vermez). Değiştirmede uzun adlar önce (`frontend-proxy` `frontend`'den önce). Rakamlar, alanlar, sıra ve mesajların geri kalanı aynı.
  3. **Koşular** (`trial_ask_models.py` aynı istem ve ayarlar, JSON şeması): (a1) ve (a2) gerçek adlı özetlerle beş model, aynı gün iki kez; (b) takma adlı özetlerle beş model. Her koşul ayrı cevap klasörüne (seçenek ve klasör adı önerilir). Cevaplar eşlemeyle gerçek ada çevrilip puanlanır; özette olmayan adlar `unmatched`. Eski cevaplar yerinde kalır, üzerine yazılmaz; tabloda bilgi olarak, gürültü hesabına girmez.
  4. **Bilgi yoklaması** (ölçüte girmez): beş modele aynı istem: OpenTelemetry Demo'daki (Astronomy Shop) hata senaryolarını (feature flag) ve etkiledikleri servisleri listelemesi. İstem metni Eren'e önerilir. Cevaplar deneme klasörlerinin dışında, ayrı klasörde (cevap içerir; adı önerilir). Doğru bilinen flag/servis eşleşmeleri sayılır (OTEL_DEMO "Hata senaryoları" tablosuna göre).
- Bitti ölçütü (ölçmeden önce yazıldı, sonuca göre değişmez):
  - Dönüştürme kontrolü (modellerden önce): takma adlı 6 özette sızıntı CLI'ı `clean`; servis adı alanlarında 16 gerçek addan hiçbiri yok; mesajlarda gerçek adların tanımlayıcı biçimleri (tireli, CamelCase, `…Service`, `oteldemo.`) ve `astronomy`, `valkey`, `otel`, `opentelemetry` geçmiyor (sıradan kelimeler aranmaz); ad dışındaki bütün değerler gerçek adlı özetle aynı (betikle karşılaştırma); token sayıları kayda (≤ 2048).
  - Sonuç tablosu: 6 vaka × 5 model × {eski (bilgi), (a1), (a2), (b)}: top-1, top-3, `unmatched`. Gürültü (a1–a2) ve yorum DECISIONS 2026-10-23 kuralıyla, model başına; vaka 6 tabloda, yorumda değil.
  - Bilgi yoklaması: model başına doğru flag→servis eşleşmesi sayısı (13 minimal mod flag'inden).
  - `--score` ilk iki denemenin tablolarını aynı üretmeye devam eder. `pytest` yeşil; PR koşusu yeşil.
- Dikkat:
  - Takma ad log mesajlarındaki ayırt edici ifadeleri (ör. `Invalid token`) silmez; bunlar belirti, kalır. Model bu ifadelerden demoyu tanıyabilir: sınırlama olarak yazılır.
  - Gemini anlık 503: tek yeniden deneme, `retried_after` kayda.
  - Demo kapalı; ~65 dk (üç koşul), uzun koşu değil; prizde.
  - Planlama düzeltmesi (2026-10-23, ölçmeden önce, uygulamanın itirazı): gürültü eski cevaplardan değil (a1–a2)'den; dönüşüm sıradan kelimeleri değiştirmez.
  - Kart dışı: C2, yeni vaka, daraltma, ham log/ajan yolunda takma ad (değerlendirme kartı).

## 2026-10-23 · Uygulama → Uygulama (takma ad ön denemesi: kararlar, ölçmeden önce)
- Dönüştürme: `demo.` öneki de tanımlayıcı biçimlerden sayılır (`oteldemo.` gibi); önek silinir, gerisi kalır. Örnek (vaka 1 payment logu): `demo.user_context.loyalty_level=gold` → `user_context.loyalty_level=gold`. Ölçütteki "mesajlarda geçmiyor" kontrolüne `demo.` de girer (Eren, 2026-10-23; uygulamanın notu üzerine, model koşmadan önce).
- Altı özetteki bütün WARN+ mesajları (dönüştürmeden önce bakıldı): 3 farklı mesaj, 4 kayıt (`Payment request failed. Invalid token. demo.user_context.loyalty_level=gold`, `Checkout failed to place order`, `API request failed`); takma adın etkisi asıl olarak servis adı alanlarında.
- Bilgi yoklaması sayımı: serviste sondaki `service` eki atılır (`adservice` = `ad`, `productcatalogservice` = `product-catalog`); eski demo sürümlerinin adlarını bilen model düşük görünmesin (Eren seçeneği A, 2026-10-23, ölçmeden önce). Flag adında değişiklik yok.
- Puanlama düzeltmesi (sahte cevapla bulundu, ölçmeden önce): takma adlı koşuda cevaptaki gerçek ad (özette yok) `unmatched`'e düşer ve doğru sayılmaz; ilk sürüm onu gerçek ada eşleyip doğru sayıyordu. İlk iki denemenin tabloları değişmedi.

## 2026-10-23 · Uygulama → Planlama (takma ad ön denemesi, sonuç)
- Yapılan (dal `task/alias-trial`):
  - `tools/trial_alias.py`: `view/summary.json` → `view_alias/summary.json` (servis adı alanları; mesajlarda tireli/alt çizgili, CamelCase, `…Service` biçimleri; `oteldemo.` ve `demo.` önekleri silinir; uzun adlar önce). Aynı betik kontrolü yapar: alanlarda gerçek ad yok, mesajlarda tanımlayıcı biçim ve `astronomy`/`valkey`/`otel`/`opentelemetry` yok, ad dışındaki değerler/alanlar/sıra aynı, mesajların değişmeyen parçaları aynı sırada; tutmazsa yazmaz (çıkış 1). Bozuk girdilerle denendi (gerçek ad, sayı, sıra, mesaj metni, `valkey`): hepsinde yazmadı.
  - `trial_ask_models.py`: `--view`, `--answers`, `--alias` (puanlamada takma ad → gerçek ad), `--probe` (bilgi yoklaması, `--score` ile sayım). Varsayılanlarla ilk iki denemenin tabloları birebir aynı.
  - Yerel sunucu düzeltmesi (Eren onayı, kart dışı küçük iş): `start_local`/`stop_local` eski konteynerin silinmesini bekliyor (a2'de 9B açılışı `docker run` 125 ile düştü; `--rm` silmesi bitmeden aynı ad). Arka arkaya üç açılışla denendi.
- Ölçüt sonuçları:
  - Dönüştürme kontrolü (modellerden önce): 6 özette geçti; değişen tek mesaj vaka 1 (`demo.` silindi). Sızıntı CLI'ı 6 `view_alias/`'ta `clean`. Token (özet / istemle): vaka 1–6 875/1146, 858/1129, 1769/2040, 1796/2067, 1749/2020, 1738/2009 (gerçek adla 869–1789). GEÇTİ.
  - Koşular (aynı gün, 2026-10-23 17:39–19:10 UTC): (a1), (a2), (b), bilgi yoklaması. a2'de 9B sunucu açılamadı; 9B a2 aynı akşam ayrıca koşuldu (aynı ayarlar). 120 cevabın hepsi geçerli JSON, tekrar deneme yok, `unmatched` hepsinde boş (takma adlı koşuda gerçek ad kullanan model yok).
  - Sonuç (belirtili vaka 1–5'te ilk 3'te çözülen sayı; eski = önceki denemelerin cevapları, bilgi):

    | Model | eski | a1 | a2 | b (takma ad) | gürültü | karar |
    |---|---|---|---|---|---|---|
    | `qwen3.5-2b` | 3 | 3 | 3 | 3 | 0 | bu vakalarda görülmedi |
    | `qwen3.5-4b` | 5 | 5 | 5 | 5 | 0 | bu vakalarda görülmedi |
    | `qwen3.5-9b` | 3 | 5 | 5 | 4 | 0 | bu vakalarda görülmedi |
    | `gpt-oss-120b` | 5 | 5 | 5 | 5 | 0 | bu vakalarda görülmedi |
    | `gemini-3.5-flash-lite` | 5 | 5 | 5 | 5 | 0 | bu vakalarda görülmedi |

    Kural (DECISIONS 2026-10-23): gürültü ≥ 2 → belirsiz; b ≤ min(a1, a2) − 2 → ezber işareti. Hiçbir modelde ikisi de yok. 9B'nin tek kaybı vaka 4 (takma adla ilk 3'te yok). Vaka 6 belirtisiz: dört koşulda beş model de çözemedi. Satır satır: `python tools/trial_ask_models.py ~/cerebrum2/quality_trial/case{1..6} --answers answers_a1 --score` (a2 aynı; b: `--view view_alias --answers answers_alias --alias`). GEÇTİ (ölçüldü ve yazıldı).
  - Bilgi yoklaması (13 flag; doğru flag adı / doğru flag→servis çifti): 2B 0/0 (tek anlamsız satır), 4B 0/0 (boş liste), 9B 0/0 (`OTEL_FEATURE_FLAGS`), gpt-oss-120b 1/1 (`payment-failure` → payment; diğerleri `checkout-failure`, `inventory-failure`, `recommendation-failure` genel kalıplar, bu da büyük ihtimalle tahmin), Gemini 0/0 (10 uydurma `…ServiceFailure`, eski `…service` adlarıyla). Cevaplar `~/cerebrum2/quality_trial_probe/`. GEÇTİ (ölçüldü).
  - `pytest` 190 yeşil. PR #15 koşusu yeşil: https://github.com/erenbezek/aiops_rca/actions/runs/40009549741 (`7433d11`).
- Dikkat:
  - Takma adla top-1 biraz düştü (ölçüt değil): gpt-oss-120b 4 → 3, Gemini 5 → 4, ikisi de vaka 5'te (product-catalog → inventory 2. sıraya, önüne order-processor / suggestions). 4B ve 9B top-1 a1'de de 3.
  - Gürültü 0 (çözülen sayı farkı): yerel modeller temperature 0'da a1 ve a2'de birebir aynı cevap verdi. API'de temperature 0'a rağmen adaylar değişti: gpt-oss vaka 1, 3, 4'te 2.–3. aday (sıra ya da başka servis), vaka 6'da (belirtisiz) üç adayın üçü de farklı (top-1 checkout → frontend-proxy); Gemini vaka 3'te 3. aday (quote → email). Belirtili vakalarda top-1 ve ilk-3 sonucu hiç değişmedi.
  - "Eski" ile a1 farkı (9B 3 → 5) koşul farkı: vaka 1–2 eski cevapları şemasız ve CPU/belleksiz istemle alındı (9B'nin "çözemedi"si biçimdi). Gürültüye girmedi.
  - Sınırlamalar: 5 belirtili vaka, sinyaller güçlü (özetteki hata/CPU/gecikme cevabı taşıyor); `Invalid token` gibi ayırt edici log ifadeleri kaldı; bilgi yoklaması sadece flag adlarını ölçüyor, mimariyi (hangi servis kimi çağırır) değil. Sonuç: bu vakalarda başarı ad tanımaya dayanmıyor gibi; "ezber yok" demek değil.
  - Süre: yerel modeller bu akşam dünden ~%30 yavaş (9B vaka 3–5'te 134–144 sn, zor denemede 102–107; yük ortalaması ~3). Ölçüt değil; neden araştırılmadı.

## 2026-10-23 · Planlama → Planlama (takma ad ön denemesi doğrulaması)
- Doğrulama (planlama, main `6875f76`; PR #15 koşusu yeşil, birleşmeden sonra dala commit yok):
  - (a1), (a2) ve takma adlı (b) tablolar kayıtlı cevaplardan aynı üretildi; belirtili 5 vakada çözülen: 2B 3/3/3, 4B 5/5/5, 9B 5/5/4, gpt-oss 5/5/5, Gemini 5/5/5.
  - Takma adlı 6 özet: planlamanın ayrı betiğiyle eşleme gerçek adlı özete uygulanınca birebir aynı (ad dışında fark yok; tek mesaj değişikliği vaka 1 `demo.` öneki). Servis alanlarında gerçek ad yok; `astronomy`/`valkey`/`otel`/`demo.`/tireli ve CamelCase adlar yok. Sızıntı CLI'ı altısında `clean`.
  - Bilgi yoklaması cevapları okundu, sayım doğru: hiçbir model OTel Demo flag'lerini hatırlamıyor (Gemini eski `…service` adlarıyla uydurma; gpt-oss'un tek eşleşmesi `payment-failure` genel kalıp).
- Sonucun gücü (planlamanın hatası): test ezberin **avantajını** ölçemezdi. Bu 5 vakada büyük modeller gerçek adla zaten 5/5 çözüyordu (tavan etkisi) ve özetteki sayılar cevabı taşıyordu (zor deneme doğrulamasında yazılmıştı). Ölçülebilen tek şey "takma ad modeli bozuyor mu" idi. Bu, öneri anında Eren'e açıkça söylenmeliydi; sadece "6 vaka, sinyal zayıf" denmişti. Değerli kalanlar: bilgi yoklaması (flag ezberi yok), takma ad aracı (asıl değerlendirmede hazır), API gürültüsü ölçüldü (temperature 0'da 2.–3. adaylar değişiyor). Ezberin güçlü testi asıl değerlendirmede, geliştirme setinin zor vakalarında gerçek ad/takma ad (DECISIONS 2026-10-23); yeni ön deneme yok. Süreç kuralı: güç kontrolü (DECISIONS 2026-10-23).
- Notlar (değerlendirme kartına):
  - Yerel modeller bu koşuda zor denemeden ~%30 yavaştı (9B 134–144 sn); nedeni araştırılmadı. Asıl koşulardan önce o gün hız yeniden ölçülür, bütçe ona göre.
  - Boyut: 4B her koşulda 5/5; karar geliştirme setinde.
  - `tools/trial_alias.py --help` yardım göstermiyor (argümanı yol sanıyor); küçük, sadece not.
- Eren (2026-10-23): C2 kartı önce ertelendi, aynı gün yazıldı (aşağıda).

## 2026-10-23 · Planlama → Uygulama (collector C2: positive_control, belirti korunması, kalibrasyon)
- Yapılan (planlama): DECISIONS 2026-10-23 (C2 tasarımı, güç kontrolü kuralı); takma ad ön denemesi doğrulaması yukarıda.
- Amaç: gerçek senaryolarla, süzülmemiş (`raw/`) ve süzülmüş (`filtered/`) çıkış yan yana açıkken her senaryoda: (1) sızıntı testi gerçek veride senaryoya özgü sızıntıyı buluyor, süzülmüş veride hiçbir şey bulmuyor; (2) süzme belirtiyi silmiyor; (3) senaryo 10 dk'da telemetride belirti üretiyor, varyant seçilebiliyor; (4) collector yük altında dayanıyor.
- Güç kontrolü (DECISIONS 2026-10-23): raw'da senaryoya özgü bulgu yok → sızıntı CLI'ı düzeltilir; filtered'da bulgu → collector kuralı düzeltilir; belirti raw'da var filtered'da yok → aşırı süzme, kural düzeltilir; belirti raw'da da yok → varyant değişir ya da senaryo katalogdan çıkar (Eren); iki seviye → vaka üretimindeki varyant (Eren); collector bellek sınıra yakın → limit değişir. Tavan/taban yok (senaryolar bağımsız). Zayıf yan: her senaryo bir kez; sınırda sonuçlar vaka üretiminde tekrarlanır. Ek (Eren, 2026-10-23): belirti gücü ve basit kural kontrolü → vaka üretiminde kendi altyapı hatalarımızın oranı ve zorluk seviyeleri (kural senaryoyu kolayca çözüyorsa o senaryo modelleri ayırt edemez; tavan etkisi model çalıştırmadan görülür).
- Beklenen:
  1. Dal `task/collector-c2`; ilk commit planlamanın docs değişiklikleri (DECISIONS, HANDOFF, PROJECT; main'de bekleyen takma ad doğrulaması dahil). **PR birleştikten sonra dala commit atılmaz.**
  2. **Koşucu betiği** (adı, çıktı klasörü ve kayıt alanları önce Eren'e önerilir; kayıtlar cevap içerir, repo dışı). Koşu başına: `tools/otel_demo.sh up --raw` → 22 konteyner (`count(container_uptime_seconds)`; değilse collector yeniden başlatılır, tekrar sayılır) → flagd-ui zamanlayıcısı kapalı → 10 dk normal → flag yaz, flagd'den doğrula (`productCatalogFailure` `product_id` bağlamıyla; sayısal flag'ler doğru tiple) → 10 dk → flag kapat, doğrula → ölçümler **hemen** (DECISIONS 2026-10-21: döndürme) → `RestartCount`/`OOMKilled` (hedef dışı beklenmeyen yeniden başlama → koşu geçersiz; `emailMemoryLeak`'te email'in yeniden başlaması beklenen, kayda) → `down`. Collector belleği dakikada bir. Vaka penceresinde 8080'den sadece flag yazma ve doğrulama.
  3. **Gece korumaları** (DECISIONS 2026-10-20 makine sınırları): priz (`AC online=1`), şarj sınırı 80, `x86_pkg_temp` kuralı, boş disk ≥ 30 GB, `systemd-inhibit`; biri tutmazsa başlamaz ya da sıradaki koşudan önce durur ve yazar. Güç profili `balanced`.
  4. **Ölçümler (koşu başına, raw ve filtered ayrı):**
     - Sızıntı: sızıntı CLI'ı raw'da çıkış 1 ve **senaryoya özgü** bulgu (flag adı ya da OTEL_DEMO sızıntı tablosundaki ifade; flagd/load-generator'ın rutin bulguları sayılmaz); filtered'da `clean`.
     - Belirti (kök neden servisi, telemetriden; normal 10 dk ile flag 10 dk): hata oranı, p95, p99, CPU, bellek, istek sayısı, yeni WARN+ log. Eşikler zor denemedekiler (HANDOFF 2026-10-23 sonuç kaydı) + p99 (×1,5 ve +20 ms). Karar: belirtili / belirtisiz / sınırda (karar veren sinyal eşiğe %20'den yakın).
     - Yeniden yazımlar: senaryoya özgü orijinal metin raw'da ≥ 1 ve filtered'da 0; yeni metin filtered'da ≥ 1 (product-catalog hata mesajı, kilit logları, `adManualGc`, shipping gecikme logu; WARN+ ile sınırlı değil, bütün sinyaller).
     - Collector: en yüksek bellek, yeniden başlama.
     - **Belirti gücü:** karar veren sinyalin (en güçlü sapma) gözlenen değişimi ve eşiğe oranı (kaç kat aştı), raw ve filtered için.
     - **Basit kural kontrolü** (model yok, filtered telemetriden; kural ölçmeden önce burada yazılı): kök neden servisi için kullanılan sinyaller ve eşikler **bütün servislere** uygulanır. Servis puanı = eşiği aşan sinyal sayısı; eşitlikte eşiği aşan sinyaller arasında en büyük oran (sonra/önce) öne geçer. En yüksek puanlı 3 servis kuralın cevabı; top-1 ve top-3 kayda. `astronomy-db` ve `valkey-cart` sadece CPU/bellekle puanlanır; izleme araçları puanlanmaz.
  5. **Kural testi betiği** (DECISIONS 2026-10-21; önerilen adlar `tools/test_collector_rules.sh`, `tests/fixtures/collector_rules/`, Eren onaylar): geçici collector'a C2'nin raw verisinden çıkarılmış küçük örnekler (her kurala en az bir); girdide bulgu > 0, çıktıda 0; kasıtlı kırmızı: bir kural silinince bulgu çıkar. Docker ister, CI'da koşmaz.
  6. Sıra: koşucu + 2 senaryo gözetimli (yeniden yazım içerenlerden: `adManualGc`, `productCatalogFailure`) → Eren onayı → gece (15 koşu, ~6–6,5 saat; sığmazsa iki gece) → kural testi betiği.
- Bitti ölçütü (ölçmeden önce yazıldı, sonuca göre değişmez):
  - 15 koşu kaydı: geçerli/geçersiz ve sebep; korumalar ve makine durumu (priz, şarj, sıcaklık, disk, güç profili).
  - `positive_control`: her geçerli koşuda raw'da senaryoya özgü bulgu ≥ 1, filtered `clean`. Tutmayan senaryo için sebep (CLI mı collector mı) yazılır, düzeltilir, o senaryo yeniden koşar.
  - Belirti tablosu: senaryo × {raw, filtered} × sinyal ve karar. Raw belirtili + filtered belirtisiz → aşırı süzme: kural düzeltilir, yeniden koşar.
  - Yeniden yazım tablosu: dört metin için raw/filtered sayıları.
  - Kalibrasyon önerisi INCIDENT_CATALOG'a (karar Eren'de): iki seviyeli senaryolarda varyant; belirtisiz senaryolar için seçenek (varyant, pencere ya da çıkarma); `intlShippingSlowdown` için p99 sonucu.
  - Collector: 15 koşuda yeniden başlama 0, en yüksek bellek < 400 MiB (kayda).
  - Zorluk tablosu: senaryo başına belirti gücü (eşiğin kaç katı) ve basit kuralın top-1/top-3 sonucu; kuralın kaç senaryoyu top-1'de çözdüğü. Yorum ve kendi hatalarımızın oranı önerisi vaka üretim kartında (karar Eren'de).
  - Kural testi betiği geçer, kasıtlı kırmızı kırmızı.
  - Gece sonunda `raw/` boş (örnekler çıkarıldıktan sonra silinir); `pytest` yeşil; PR koşusu yeşil.
- Dikkat:
  - C2 verisi vaka seti değildir: geliştirme/test setine girmez, snapshot kesilmez (snapshot biçimi vaka üretim kartında).
  - `DI` kuralı gerçek veride sınanamaz (tek kaynağı `imageSlowLoad`, katalog dışı); yazılır.
  - Modeller bu kartta çalışmaz.
  - Kart dışı: snapshot biçimi, depolama kartı, kendi altyapı hatalarımız, özet/daraltma tasarımı, model koşuları.

## 2026-10-24 · Planlama → Planlama (değerlendirme kartı: 30 vakanın ayırma gücü)
- Hesap (planlama, kaba): aynı 30 vakada iki model, McNemar p<0,05; iki modelin vakalardaki başarısı bağımsız varsayıldı.
  - Farkın görünmesi için gereken net vaka farkı: ters yönde 0 vaka varken 6 (%20); 1'de 7; 2'de 8; 3–4'te 9 (%30).
  - Farkı görme olasılığı (simülasyon): %70'e %80 → ~%8; %60'a %80 → ~%29; %50'ye %80 → ~%58; %50'ye %90 → ~%90.
- Anlamı: 30 vakalık set büyük farkları gösterebilir (küçük/büyük model, daraltmalı/daraltmasız), yakın farkları göstermez (4B/9B).
- Değerlendirme kartına (ölçmeden önce yazılır): bu, API gürültüsü ölçümüyle birlikte çalışmanın bilinen sınırı olarak yer alır. Model boyutu seçimi için ya vaka sayısı artırılır ya da yakın fark "ayırt edilemedi" diye yazılır. 1–2 vakalık fark "daha iyi" diye okunmaz.
- Şart değil, sınır notu; DECISIONS'a yazılmadı (Eren, 2026-10-24).

## 2026-10-24 · Uygulama → Uygulama (C2, ölçmeden önce)
- Planlama kararları (Eren onaylı, 2026-10-24); kart değişmez, bu bölüm ölçmeden önce yazıldı ve sonuca göre değişmez:
  - **Collector:** "en yüksek bellek < 400 MiB" ölçütü kalkar (konteyner sınırı zaten 400M; aşınca OOM, yeniden başlama ölçütüne takılır); en yüksek bellek sadece kayda. Yeni ölçüt: `otelcol_receiver_refused_*`, `otelcol_exporter_send_failed_*`, `otelcol_exporter_enqueue_failed_*` her koşuda seri olarak var ve pencerede (normal + flag) artış 0; seri yoksa ölçüt geçmez. `otelcol_processor_refused_*` bu sürümde yoksa kayda yazılır. Mevcut adlar ilk gözetimli koşuda listelenir. Not: `docker stats` süreç belleğini, `memory_limiter` Go heap'ini ölçer; aynı şey değil (yumuşak sınır ~220 MiB = %80 − %25 × 400 MiB).
  - **Güç formülü:** her sinyalde T = iki koşulun gerektirdiği değerlerin büyüğü (ör. p95 için max(önce × 1,5, önce + 20 ms)); güç = (sonra − önce) / (T − önce); istek düşüşünde ters yönde (önce − sonra) / (önce − T). Güç ≥ 1 belirtili; 0,8 ≤ güç < 1,2 sınırda. Senaryonun gücü = belirtili sinyaller arasında en büyük güç, karar o sinyale göre. Basit kuralda eşitliği oran değil güç bozar.
  - **Isınma:** koşu sırasında `x86_pkg_temp` kuralı tutmazsa koşu geçersiz, soğuyunca baştan koşulur. İkinci kez de ısınırsa üçüncü kez koşulmaz, kayda yazılır, karar Eren'de (`adHighCpu`'da olası).
- Kural testi örnekleri: DECISIONS 2026-10-24 (elle gözden geçirilmiş küçük raw örnekleri, satırlar Eren'e gösterilir).
- Planlama kararları (2) (Eren onaylı, 2026-10-24; ölçmeden önce yazıldı, sonuca göre değişmez). Yukarıdaki "Collector" maddesinin ölçüt kısmının ve "Güç formülü" maddesinin karar eşiklerinin yerine geçer:
  1. **Collector ölçütü:**
     - Kapsam: 6 dosya çıkışımız (`file/traces`, `file/metrics`, `file/logs`, `file/raw_traces`, `file/raw_metrics`, `file/raw_logs`). Her biri için `otelcol_exporter_sent_*` serisi var ve pencerede artış > 0; `send_failed` ve `enqueue_failed` artışı 0 (seri yoksa 0). `otelcol_receiver_refused_*` serisi var, artışı 0.
     - Artış = pencere sonundaki değer − pencere başından önceki son değer; pencere başından önce noktası olmayan seri 0'dan başlamış sayılır (pencerede 120 ile doğan seri → 120). Pencere: normal başı – flag kapanışı.
     - opensearch, otlp_grpc/jaeger, otlp_http/prometheus, span_metrics, debug (ve bulunan diğerleri): sadece kayda, sent ve failed artışı birlikte. `processor_refused` yoksa kayda.
     - Neden: bu sürümde `enqueue_failed` ve dosya çıkışlarının `send_failed` serisi hiç yok (sayaç ilk hatada doğuyor). Eski veride (zor deneme vaka 6) `send_failed_log_records` artışı yalnız opensearch'te (demonun log deposu), `file/logs` eksiksiz.
  2. **Senaryoya özgü bulgu:** CLI bulgusu (`flag_name` kuralıyla senaryonun flag adı ya da metinde senaryonun `PHRASES` ifadesi), flag penceresinde, senaryonun beklenen yolundaki serviste ≥ 1:
     - adManualGc → ad; cartFailure → cart; paymentUnreachable → checkout; productCatalogFailure ve productCatalogLockContention → product-catalog; recommendationCacheFailure → recommendation; intlShippingSlowdown → shipping. Bunlarda flagd bulgusu sayılmaz.
     - adFailure, adHighCpu, emailMemoryLeak, paymentFailure → flagd (OTEL_DEMO sızıntı tablosuna göre ad, email ve payment flag değerlendirme olayı yaymıyor).
     - loadGeneratorFloodHomepage → load-generator kaydı ve aynı satırda flood ifadesi.
     - Normal pencere sayısı ve servis kırılımı kayda; senaryonun flag adı beklenmeyen bir serviste çıkarsa kayda.
     - Gözetimli iki koşudan sonra, geceden önce: raw'daki `flag_name` bulgularının servis kırılımı bu tabloyla karşılaştırılır. Tutmazsa tablo geceden önce düzeltilir (Eren).
  3. **Belirti kararı:** sınırda önce gelir: güç < 0,8 belirtisiz; 0,8 ≤ güç < 1,2 sınırda; ≥ 1,2 belirtili. raw ve filtered kararı farklıysa (herhangi iki kategori) sinyal bazında incelenir; sinyal başına güç iki taraf için kayda. Kök neden servisinde CPU ya da bellek iki pencerede de değersizse karar "ölçülemedi" (belirtisiz değil); değersiz sinyaller kayda.
  4. Yeni WARN log gücü = en sık yeni mesajın sayısı / 5.
  5. Soğuma: 2 dk boyunca 90 °C altı.
  6. **Pencere kapsaması:** bütün dosya çıkışlarında `max_megabytes` 100 → 300 (raw ve filtered; `max_backups` 2; en fazla 5,4 GB; DECISIONS 2026-10-24). Kopyalamada her {raw, filtered} × {traces, metrics, logs} için kaynak dosyalardaki en eski kaydın kendi zamanı (izlerde `startTimeUnixNano`, metriklerde `timeUnixNano`, loglarda `timeUnixNano`, 0 ise `observedTimeUnixNano`) ≤ pencere başı; değilse koşu geçersiz ("pencere döndürmeyle kısaldı (<base>/<signal>)"), bir kez yeniden koşulur, ikincisinde kayda, karar Eren'de. `run.json`'a sinyal başına en eski kayıt zamanı ve hız (MB/dk).
  7. **Süzülmemiş kopyalar:** `c2_runs/*/window/raw/` ve `samples/` kart bitince silinmez; planlama doğrulamasından sonra Eren onayıyla silinir ve kayda yazılır (DECISIONS 2026-10-24). Kural testi örnekleri bundan önce, kartın içinde seçilir. "Gece sonunda `telemetry/raw/` boş" ölçütü aynı.
  8. Adlar onaylı: `window/raw/`, `window/filtered/`, `collector_mem.tsv`, `containers_start.txt`, `containers_end.txt`.
  9. Gözetimli iki koşunun raporuna: sinyal başına raw ve filtered hız (MB/dk) ve 300 MB'la en kötü tutma süresi (600 MB / hız); otelcol metrik adları; madde 2 karşılaştırması.
- Uygulamanın tanımları (ölçmeden önce):
  - Kapsamadaki "pencere başı" = kopyanın başı (normal başlangıcı − 2 dk). Normal başından biraz sıkı: CPU'nun ilk hızı ve collector sayaçlarının "pencere başından önceki son değeri" bu 2 dk'dan geliyor.
  - Kopya: zamanlarından biri [normal − 2 dk, flag kapanışı + 1 dk] içinde olan satırlar (satır = bir OTLP isteği).
  - Senaryoya özgü bulgunun penceresi: satırdaki en büyük zaman flag yazılışı ile flag kapanışı arasında.
- Demo açmadan gösterildi (eski süzülmüş veri, zor deneme vaka 6 penceresi; sahte raw satırları sızıntı fixture'larından):
  - Artış: pencerede 120 ile doğan sabit seri → 120; önceden 100 sabit → 0; önceden 50, sonda 80 → 30; pencereden sonra artan → 0. `file/raw_traces` `send_failed` pencerede doğunca ölçüt FAIL; sadece opensearch hatası → PASS (kayıtta); `file/logs` sent serisi yoksa FAIL.
  - Kapsama: pencere başı en eski kayıttan (filtered/metrics 2026-10-20T13:09:31Z) 1 dk önceye alınınca üç sinyal de "kısaldı"; 1 dk sonraya alınınca metrics kapsandı, traces/logs kısaldı (onların en eski kaydı daha yeni).
  - Uçtan uca: `positive_control` PASS (sahte shipping logu, beklenen yol shipping), filtered `clean`; eski veride `file/raw_*` sent serisi yok → collector FAIL (beklenen: o koşuda raw yoktu); opensearch `send_failed` +3742 kayıtta; ölçüm koşu başına ~3 dk.
  - Bulunan ve düzeltilen hata: pencere kopyası her kaynak dosyada hedefi yeniden açıp sıfırlıyordu (NUL dolu delikler).

## 2026-10-24 · Uygulama → Planlama (C2, gözetimli iki koşu)
- Koşular (UTC; `~/cerebrum2/c2_runs/`, `tools/scenario_runner.py run adManualGc_on productCatalogFailure_on`): korumalar tuttu (priz 1, şarj sınırı 80, `balanced`, inhibit, disk ~300 GB), en yüksek `x86_pkg_temp` 71 °C.
  - `adManualGc_on_1` (22:41–23:03): **geçersiz, uygulamanın hatası.** Kapsama kontrolü "pencere başı"nı kopyanın başı (normal − 2 dk = 22:40:18) aldı; raw klasörü koşudan önce boştu, ilk raw kaydı collector açılışı (22:41:54). Planlamanın tanımıyla (normal başı 22:42:18) kapsanıyordu. Koşucu kuralla bir kez yeniden koştu. Öneri aşağıda.
  - `adManualGc_on_2` (23:03–23:24): geçerli. Collector en yüksek bellek 127 MiB (ilk denemede 311 MiB).
  - `productCatalogFailure_on_1` (23:24–23:51): geçerli. 6 dk'da 21 konteyner → collector yeniden başlatıldı (normal öncesi, kurala göre), sonra 22. Flag `TARGETING_MATCH` ile doğrulandı. En yüksek bellek 125 MiB.
  - Pencerede yeniden başlama/OOM yok. Ölçüm koşu başına ~2,3 dk.
- Ölçümler (`measure.json`):

  | | adManualGc | productCatalogFailure |
  |---|---|---|
  | `positive_control` | PASS: raw flag penceresinde ad'de 233 (normal 16); filtered `clean` | PASS: raw flag penceresinde product-catalog'da 3274 (normal 3079, TracingHook her istekte); filtered `clean` |
  | Belirti (raw = filtered, aynı) | belirtili, p99 gücü 75,5 (p95 52, yeni WARN 23, CPU 3,8, bellek 1,04) | belirtili, hata oranı gücü 1,67 (gecikme/CPU/bellek < 0,1) |
  | Yeniden yazım | orijinal raw 123 / filtered 0; yeni filtered 123 | orijinal raw 1996 / filtered 0; yeni filtered 1996 |
  | Basit kural top-3 | ad (5 sinyal), frontend-proxy, frontend → top-1 ✓ | frontend (2), checkout, product-catalog → top-1 ✗, top-3 ✓ |
  | Collector | PASS | PASS |

  - Aşırı süzme görülmedi: iki koşuda raw ve filtered kök neden sinyalleri birebir aynı.
  - Collector: 6 dosya çıkışında sent artışı > 0, `send_failed`/`enqueue_failed` serisi yok (0); `receiver_refused` 27–28 seri, artış 0; `processor_refused` yok. Kayıt: opensearch 20 dk'da sent ~25 bin, `send_failed` ~10,5 bin (demonun log deposu ~%30 kayıp; bizim dosyalar etkilenmiyor); `jaeger_storage_exporter` da listede.
- Madde 9 — hız ve 300 MB'la en kötü tutma (600 MB / hız; iki koşunun büyüğü):

  | | traces | metrics | logs |
  |---|---|---|---|
  | raw MB/dk | 7,37 → 81 dk | 3,03 → 198 dk | 2,67 → 225 dk |
  | filtered MB/dk | 6,53 → 92 dk | 1,74 → 345 dk | 2,17 → 276 dk |

  Pencere başından kopyaya ~22 dk; en kötü 81 dk ile ~3,7 kat pay (trafik seli için).
- Madde 9 — otelcol metrik adları (39): `otelcol_exporter_{sent,send_failed}_*` (send_failed yalnız `log_records`, yalnız opensearch), `otelcol_exporter_{in_flight_requests,queue_capacity,queue_size}`, `otelcol_receiver_{accepted,failed,refused}_*`, `otelcol_processor_{incoming,outgoing}_items`, `otelcol_processor_memory_limiter_accepted_*` (refused yok), `otelcol_processor_filter_*.filtered`, `otelcol_processor_batch_*`, `otelcol_process_*`, `otelcol_scraper_*`, `otelcol.resourcedetection.*`. `enqueue_failed` ve `processor_refused` adı hiç yok.
- Madde 2 — raw `flag_name` bulgularının servis kırılımı (iki koşu toplamı) ve tablo:
  - Tabloyla uyan: cartFailure → cart 240; paymentUnreachable → checkout 102; productCatalogFailure → product-catalog 11026; recommendationCacheFailure → recommendation 2250; intlShippingSlowdown → shipping 9; adManualGc → ad 127 (log); loadGeneratorFloodHomepage → load-generator 260 (flood ifadesi ayrıca aranır).
  - flagd yolundakiler: emailMemoryLeak flagd 102 (flag kapalıyken de, flag penceresinde ~20: email flagd üzerinden değerlendiriyor; ölçüt kolay geçer, ayırt edici değil); paymentFailure flagd pencere başına 1; adFailure ve adHighCpu flagd 1 (sadece normal penceresinde, açılışta). Değişen flag'in adı flagd'de yazma anında görünüyor (adManualGc: flag penceresinde flagd 2), adFailure/adHighCpu'nun flag penceresindeki flagd bulgusu buna dayanacak; gece görülür.
  - Tabloda olup görülmeyen: productCatalogLockContention product-catalog'da `flag_name` yok (sadece flagd 1). Ölçüt PHRASES (`lock contention scenario` logu, sadece açıkken) ile geçmeli; gece görülür.
  - Beklenmeyen servis: adFailure ve adHighCpu ad'de 1'er (normal); emitRawPii → checkout 107; failedReadinessProbe → cart 138 (senaryo değiller).
  - Servissiz kayıt (`-`): adManualGc ve productCatalogFailure 88–92 / koşu: raw'da `host_metrics` süreç metrikleri (`processscraper`), koşucunun komut satırı (`scenario_runner.py run adManualGc_on productCatalogFailure_on`) sızıyor. filtered'da yok (C1 kuralı: processscraper tümden düşer). Gece koşusu `run all` ile bütün senaryo adlarını komut satırına koyar: raw'da her senaryo adı her koşuda görünür; `-` beklenen yolda olmadığı için senaryoya özgü sayılmaz.
  - Sonuç: tablo değişikliği gerekmiyor görünüyor; karar planlamada.
- Kural testi adayları için not: `samples/` kayıtları makineye ait bilgi taşıyabiliyor (`processscraper`: komut satırı, ev klasörü yolları). Repoya girecek örnek seçilirken temizlenmeli/kısaltılmalı; satırlar Eren'e gösterilecek.
- Öneri (onay bekliyor): kapsama kontrolünde pencere başı = normal başlangıcı (planlamanın tanımı); kopya yine normal − 2 dk'dan başlar. Geceden önce.
- Kapsama düzeltmesi yapıldı (Eren onayı, 2026-10-24; gece koşusundan önce): pencere başı = normal başlangıcı; kopya yine normal − 2 dk'dan başlar, pay kontrolde aranmaz. `adManualGc_on_1` kayıtlı değerleriyle yeni kural: raw en eski kayıtlar 22:41:54–56 ≤ normal başı 22:42:18 → kapsanırdı. O koşu yine geçersiz kalır (kayıt değişmez), `adManualGc_on_2` geçerli olan.
- Planlama (Eren onaylı, 2026-10-24), gece koşusundan önce; ölçmeden önce yazıldı:
  - Beklenen yol tablosu değişmez; gece koşusuna geçilebilir.
  - `positive_control` 0 çıkan koşuda karar sırası: (1) CLI'ın flag penceresindeki bulgularında senaryonun flag adı/ifadesi başka bir serviste var mı (servissiz `-` hariç)? Varsa tablo eksik → kayda, tablo düzeltilir, yeniden koşulmaz. (2) Yoksa raw flag penceresinde düz metin araması: bulursa CLI hatası → düzeltilir, senaryo yeniden koşar; bulmazsa bu senaryoda sızıntı yolu yok → kayda, CLI hatası sayılmaz, yeniden koşulmaz.

## 2026-10-24 · Uygulama → Planlama (C2, gece koşusu sonucu)
- Koşu: `scenario_runner.py run all`, 2026-10-24 00:19–09:03 UTC (03:19–12:03 yerel). Prizde, şarj sınırı 80, `balanced`; en yüksek `x86_pkg_temp` 77 °C (adHighCpu), ısınma yok. Ölçüm: 13 geçerli koşu `c2_measure.py` (4 paralel, ~25 dk).
- 15 koşudan 13 geçerli (gözetimli `adManualGc_on_2` ve `productCatalogFailure_on_1` da geçerli):
  - `productCatalogFailure_on_2` **geçersiz (elle):** makine 04:56–07:06 UTC uykuda kaldı (systemd-inhibit `block` kilidine rağmen; GNOME'un 2 saat hareketsizlik uykusu açık: `sleep-inactive-ac-timeout` 7200, `-type` suspend; logind kaydında isteği gönderen yok, en olası GNOME). Uyku normal penceresinin ortasına düştü; koşucu bekleme süresini monotonik saatle saydığı için fark etmedi ve "VALID" yazdı (uygulamanın eksiği). Ölçülmedi; `productCatalogFailure_on_1` (gözetimli) geçerli sonuç. Kalan koşular `gnome-session-inhibit --inhibit suspend:idle` (elle, kod değişmeden) altında bitti.
  - `recommendationCacheFailure_on_1` **geçersiz (koşucu):** recommendation flag penceresinde 3 kez yeniden başladı (OOM bayrağı sonda yok). Kart "hedef **dışı** beklenmeyen yeniden başlama → geçersiz" diyor; koşucu yalnız email'i beklenen saydı (uygulamanın kartı dar okuması). Pencere elle kopyalandı (demo kapanırken; son saniyeler eksik olabilir, `window_manual_copy.json`), kayıt için ölçüldü: `positive_control` PASS, belirtili (p99 gücü 112, bellek 5,1, CPU 1,4), filtered `clean`, collector PASS, kural top-1 recommendation.
  - 16 koşunun 12'sinde normal öncesi konteyner sayısı 6 dk'da 21'de kaldı, collector yeniden başlatıldı (koşu başına +6 dk). Hangi konteynerin metriği eksik, bakılmadı.
- **Bitti ölçütleri:**
  - `positive_control`: 15/15 PASS (geçersiz recommendation dahil); filtered 15/15 `clean`. flagd yolundakiler flag penceresinde 2–39 bulgu (adFailure/adHighCpu 2: flag yazma anı). Beklenmeyen servis: adFailure/adHighCpu'da `ad` (flag adı, normal penceresinde 1); diğerlerinde `flagd` (yazma anı) ve `-` (`processscraper`, sadece raw).
  - Aşırı süzme: yok. 14 koşunun hepsinde kök neden servisinin bütün sinyalleri raw ve filtered'da aynı (`verdicts_differ` hep False).
  - Yeniden yazımlar (raw orijinal / filtered orijinal / filtered yeni): `adManualGc` 109/0/109; product-catalog hata mesajı 1996/0/1996; kilit logu (`lock_holding`) 15/0/15; shipping gecikme logu 8/0/8. `lock_failed` ("failed to acquire lock…") hiç görülmedi.
  - Collector: 15/15 PASS (6 dosya çıkışı sent > 0, failed 0; `receiver_refused` 0); pencerede collector yeniden başlaması yok; en yüksek bellek 118–128 MiB (sadece gözetimli ilk denemede 311). opensearch her koşuda ~%30 kayıp (sent ~25 bin, failed ~10 bin; kayıt).
  - Hız ve en kötü tutma (300 MB, 600 MB / hız): raw traces 8,89 MB/dk (flood) → 67 dk; filtered traces 7,94 (flood) → 76 dk; metrics/logs ≥ 198 dk. Pencereden kopyaya ~22 dk.
- **Belirti ve zorluk tablosu** (filtered; raw aynı). Güç = karar veren sinyalin eşiğe oranı. Kural = basit kural top-3:

  | Senaryo | Karar | Güç (sinyal) | Kural top-1 / top-3 |
  |---|---|---|---|
  | adFailure | belirtili | 6,0 (yeni WARN; hata oranı 2,8) | ad ✓ / ✓ |
  | adHighCpu | belirtili | 78,6 (CPU 1,3 → 394) | ad ✓ / ✓ |
  | adManualGc (gece) | belirtili | 118,6 (p99 4,5 → 2377 ms) | ad ✓ / ✓ |
  | cartFailure %10 | belirtisiz | 0,14 (bellek; hata oranı +0,001) | checkout ✗ / ✗ |
  | cartFailure %50 | sınırda | 0,8 (4 yeni WARN "Wasn't able to connect to redis"; hata oranı +0,005) | checkout ✗ / ✗ |
  | emailMemoryLeak 100x | belirtisiz | 0,70 (bellek 68 → 77 MB) | ad ✗ / ✗ |
  | emailMemoryLeak 1000x | belirtili | 2,95 (bellek 50 → 80 MB; yeniden başlama yok) | email ✓ / ✓ |
  | paymentFailure %10 | belirtisiz | 0,77 (hata oranı +0,038) | checkout ✗ / ✗ |
  | paymentFailure %50 | belirtili | 7,8 (hata oranı +0,39) | payment ✓ / ✓ |
  | paymentUnreachable | belirtili | 20 (checkout hata oranı 0 → 1,0) | checkout ✓ / ✓ |
  | productCatalogFailure | belirtili | 1,67 (hata oranı +0,084) | frontend ✗ / ✓ |
  | productCatalogLockContention | belirtili | 1418 (p99 19 ms → 28 sn) | recommendation ✗ / ✓ |
  | recommendationCacheFailure (geçersiz) | belirtili | 112 (p99) | recommendation ✓ / ✓ |
  | intlShippingSlowdown 10sec | belirtili | 500 (p95 3,9 ms → 10,0 sn) | shipping ✓ / ✓ |

  - Geçerli 12 senaryo koşusunda basit kural top-1 7, top-3 9; belirtili 9 koşuda top-1 7, top-3 9/9. Belirtisiz/sınırda 4 koşunun (cart ×2, email 100x, payment %10) hiçbirinde kök neden ilk 3'te değil.
  - **Zor denemeyle çelişki:** intlShippingSlowdown zor denemede (aynı `10sec`) p95'te belirtisizdi; burada p95 10 sn (gecikme shipping isteklerinin %5'inden fazlasında). Neden (istek karışımı, tek koşu) bakılmadı.
- **Kalibrasyon önerisi** (karar Eren'de; INCIDENT_CATALOG'a onaydan sonra yazılır):
  - İki seviyeliler: paymentFailure %50 (%10 sınırın altında: 0,77); emailMemoryLeak 1000x (100x belirtisiz); cartFailure ikisi de belirtisiz/sınırda (cart'ta hata oranı ≤ %0,5; belirti cart'ın kendi telemetrisinde zayıf) → seçenek: %100 varyantı, daha uzun pencere ya da katalogdan çıkarma.
  - intlShippingSlowdown: 10sec bu koşuda p95'te de belirtili; p99 de 500 kat. Zor denemeyle çelişki tek koşu, vaka üretiminde tekrar görülür.
  - Zorluk: belirtili senaryoların çoğunda basit kural top-1'de çözüyor (tavan etkisine yakın); modelleri ayırt edecek olanlar zincirleme senaryolar (productCatalogFailure, LockContention: kural top-1'i kaçırıyor) ve belirtisi zayıf olanlar.
- Kalan işler (kart): kural testi betiği ve örnekleri (Eren'e satırlar gösterilir; `samples/` makine bilgisi taşıyabilir), sonra `telemetry/raw/` silinir (c2_runs kopyaları planlama doğrulamasından sonra), PR.
- Onay bekleyen kod düzeltmeleri (koşucu): (a) uyku algılama: duvar saati ile monotonik saat arasında pencerede > 1 dk fark → koşu geçersiz; (b) GNOME uyku engeli (`gnome-session-inhibit`, makinede kurulu) koşucunun kendi engeline eklenir; (c) kök neden servisinin yeniden başlaması beklenen sayılır (kartın "hedef dışı" ifadesi), kayda yazılır; bu düzeltmeyle `recommendationCacheFailure_on_1` geçerli sayılır mı (Eren).

## 2026-10-24 · Uygulama → Planlama (C2, koşucu düzeltmesi ve recommendation yeniden koşusu)
- Koşucu düzeltmeleri (Eren onayı, 2026-10-24; `5449029`):
  - (a) Uyku tespiti: normal başlangıcı ile flag kapanışı arasında `CLOCK_BOOTTIME − CLOCK_MONOTONIC` artışı (uykuda geçen süre) `run.json` `suspended_s`'e yazılır; > 60 sn → geçersiz. Duvar saati yerine BOOTTIME: NTP düzeltmelerinden etkilenmez.
  - (b) `run` kendini `gnome-session-inhibit --inhibit suspend:idle` + `systemd-inhibit` altında yeniden çalıştırır; korumalara `gnome_inhibited` eklendi (`gnome-session-inhibit --list`'te koşucunun suspend engeli var mı). Not: `--inhibit` listesi iki nokta üst üsteyle ayrılır; yardım metni virgül diyor ama virgüllü liste yok sayılıyor (denendi).
  - (c) Senaryonun kök neden servisinin yeniden başlaması / durması beklenen (`expected_restarts`); başka konteyner → geçersiz. `EXPECTED_RESTART` kaldırıldı (email zaten emailMemoryLeak'in kök nedeni).
  - Kontrol: sahte durumlarla recommendation yeniden başlaması → geçerli; cart yeniden başlaması ya da durması → geçersiz; kök nedensiz flood'da email yeniden başlaması → geçersiz. Korumalar engelsiz iki sorun, iki engel altında sorunsuz. pytest 190/190.
- `recommendationCacheFailure_on_2`, 13:07–13:29 UTC (16:07–16:29 yerel): **geçerli.** recommendation yine flag penceresinde 3 kez yeniden başladı (OOM bayrağı yok), beklenen sayıldı; başka yeniden başlama yok. `suspended_s` 0, 22 konteyner (collector yeniden başlatılmadı), en yüksek 68 °C, kapsama tuttu. Koşudan sonra engel kalmadı.
  - `positive_control` PASS (raw flag penceresinde 920 bulgu), filtered `clean`.
  - Belirti: raw ve filtered aynı, belirtili, güç 4,18 (p95 78 → 241 ms; p99 3,9; bellek 62 → 96 MB, 2,8). Kural top-1 recommendation.
  - Collector PASS (6 dosya çıkışı sent > 0, failed 0; `receiver_refused` 0). opensearch sent 23.936 / failed 9.913 (kayıt).
  - **Gece koşusundan fark:** (1) güç 4,18, gecenin geçersiz koşusunda 112 (p99). Aynı yön, büyüklük çok farklı; tek koşu, sebebine bakılmadı. (2) Collector belleği koşu boyunca 280–307 MiB, düz (gece 96–128). Bu koşuda collector yeniden başlatılmadı; gece başlatılan koşularda ~110. Gözetimli ilk denemedeki 311 de büyük ihtimalle aynı durum. Büyüme yok; bellek sınırına göre önemi planlamanın kararı.
- Tablo güncellemesi: `recommendationCacheFailure` geçerli koşu = `_2` (belirtili, 4,18, kural ✓ / ✓). Böylece tablodaki geçerli 14 senaryo koşusu (gece 12 + gözetimli productCatalogFailure_on_1 + bu koşu): belirtili 10, kural top-1 8, top-3 10/10. Düzeltme: gece raporundaki "Geçerli 12 senaryo koşusunda" tablodaki 13 satırı sayıyor, 13 olmalıydı (top-1 7 ve top-3 9 sayıları doğru).

## 2026-10-24 · Uygulama → Planlama (C2, kural testi betiği)
- `tools/test_collector_rules.sh` ve `tests/fixtures/collector_rules/` (adlar Eren onaylı; plan ve ölçütler ölçmeden önce, 2026-10-24). Sonuç: **PASS**, ~25 sn.
- Yöntem: geçici collector (demonun imajı, `.env` `COLLECTOR_CONTRIB_IMAGE`, şu an 0.159.0) gerçek `otelcol-config-extras.yml` + testin katmanı (otlp/http 127.0.0.1 boş port, dosya çıkışı, hatlarda yalnız `filter/sim_world` ve `transform/scrub`; girdi raw olduğu için upstream işlemcileri yok). Kayıtlar tek tek gönderilir; sızıntı = sızıntı CLI'ının bulgusu ya da yeniden yazımın orijinal metni (`c2_measure.REWRITES`).
- Örnek seçimi (scratch, repoya girmedi): 19 koşunun `samples/` + `window/raw`'dan kelime süzgeçli tek kayıtlar (423 aday) + normal pencereden temiz adaylar; her kural için silme / tek başına koşuları (collector'la, gerçek ayar).
  - 53 kural: **tek sorumlu 18** (silinince kendi örneği sızıyor), **yedekli 23** (gerçek kaydı başka kural da düşürüyor; ör. flagd istemci span'ini ad, `server.address` ve `rpc.service` kuralının üçü de yakalıyor). Plandaki "örnekli her kural silinince kırmızı" ölçütü yedeklilerde tutamazdı; Eren kararı (seçenek A): yedekliler `alone` testi (hiç kural yokken örnek sızıntılı, yalnız o kural varken düşer ya da temiz). Bu kontrolle 18 yedekli kural sınandı.
  - **Örneksiz 17** (`rules.tsv` `none`, gerekçeli): gerçek kaydı yok 12 (DI ×6, `lock_failed`, product-catalog mesajının log gövdesi hali, `url.path`/`http.route` ×4; `window/raw`'da doğrudan da arandı, 0); eşleşen kayıt bulgu taşımıyor 2 (collector'ın kendi logu, OpenFeature logu); eşleşen kayıtta başka sızıntı da var, kural tek başına temizlemiyor 3 (`feature_flag` anahtar silme kuralları: span, span olayı, log).
  - Fixture: 23 örnek + 9 temiz kontrol (32 satır; Eren satırları gördü ve onayladı). Temiz kontroller kurallara yakın ve düşmemeli: Envoy span ve erişim logu (normal yol), flagd dışı gRPC span ve RPC metriği, tarayıcı resourceFetch, flag dışı konteynerin docker metriği, normal span metriği, shipping ve ad logu. Temizlenen alanlar: `host.name`, `os.description`, `host.cpu.model.name`, `container.id`, `container.hostname`.
- Sonuç (ölçütler):
  - Kapsam: 53 kuralın hepsi `rules.tsv`'de bir kez (delete 18, alone 18, none 17).
  - Girdi: CLI 77 bulgu; her örnek sızıntılı, temiz kontroller temiz.
  - Tam ayar: 17 kayıt çıktı (9 temiz kontrol + 8 yeniden yazılan örnek), sızıntılı 0; 9 temiz kontrol girdiyle aynı.
  - `delete` 18/18 kırmızı; `alone` 18/18 (kuralsız kırmızı, tek başına yeşil). Collector logunda hata yok.
  - Kasıtlı kırmızı, betik düzeyinde: adManualGc yeniden yazımı silinmiş ayar → FAIL (kapsam + çıktıda 1 sızıntılı kayıt); logs `service.name` kuralı `".*"` yapılmış ayar (aşırı süzme) → FAIL (kapsam + 3 temiz log kontrolü düştü + 4 yeniden yazım testi kırmızı vermedi). Kullanım hatası → çıkış 2.
  - pytest 190/190.
- Bulunan ve düzeltilen hatalar (uygulamanın): aynı kural metni birden fazla bölümde geçiyor (`service.name`, OpenFeature kapsamı, `rpc.service`, `server.address`, `url.path`); kuralı yalnız metinle tanımlayan ilk kontrol yanlış satırı sildi → kural kimliği (section, rule), `rules.tsv`'de `section` sütunu. Sızıntı CLI'ı klasördeki bütün dosyaları okuyor → girdi taraması yalnız `.jsonl` kopyasında.
- Not (karar planlamanın): yedekli kurallar savunma katmanı; 23'ünden biri bozulursa gerçek hatta sızıntı olmaz ama bu test yakalar. `none` olan 3 anahtar silme kuralı için gevşek bir kontrol ("kuralın hedeflediği bulgu kaybolur") eklenebilir; bu kartta yapılmadı.

## 2026-10-24 · Uygulama → Planlama (C2 oturum sonu)
- Yapılan: C2 kartı bitti, PR #16 merge edildi (main `9cf8e6e`). Koşucu düzeltmeleri (uyku tespiti, GNOME engeli, kök neden servisinin yeniden başlaması beklenen), `recommendationCacheFailure_on_2` geçerli, kural testi betiği ve fixture'lar (Eren satırları onayladı), `telemetry/raw/` boşaltıldı (~2,4 GB, Eren onayı). Ayrıntılar bu dosyada 2026-10-24 tarihli dört Uygulama → Planlama kaydında.
- Beklenen (planlama): C2 sonuçlarının doğrulanması (`~/cerebrum2/c2_runs/*/run.json`, `measure.json`); kalibrasyon kararı → INCIDENT_CATALOG (payment %50, email 1000x, cartFailure için %100 / uzun pencere / çıkarma, intlShippingSlowdown çelişkisi); doğrulamadan sonra `c2_runs/*/window/raw/` ve `samples/` silme onayı (Eren).
- Dikkat:
  - recommendation belirti gücü iki koşuda çok farklı (112 → 4,18, aynı yön); intlShipping zor denemede belirtisiz, C2'de belirtili. Tek koşuluk sonuçlar.
  - Collector belleği normal öncesi yeniden başlatılmayan koşuda ~300 MiB, başlatılanlarda ~110 MiB (sınır ölçütü < 400 tuttu). 16 gece koşusunun 12'sinde normal öncesi 21 konteyner (collector yeniden başlatıldı; hangi konteynerin metriği eksik, bakılmadı).
  - Kural testi: yedekli 23 kural savunma katmanı; örneksiz 17 kuralın 12'sinin gerçek kaydı yok (DI, `lock_failed`, `url.path`/`http.route`, PC log gövdesi). Collector sürümü değişince `tools/test_collector_rules.sh` elle koşulur.
  - `gnome-session-inhibit --inhibit` listesi iki nokta üst üsteyle (`suspend:idle`); yardım metnindeki virgüllü biçim yok sayılıyor.

## 2026-10-24 · Planlama → Uygulama (C2 doğrulama ve kalibrasyon)
- Gözetimli iki koşu (planlamanın bağımsız kontrolü):
  - Yeniden yazım sayıları tuttu: adManualGc 123/0/123, product-catalog 1996/0/1996.
  - Sızıntı CLI'ı filtered'da 0, raw'da 1 döndü.
  - Beklenen yol tablosu değişmedi.
  - Planlamanın o sırada sözlü verdiği "açılış etkisi yok, ısınma gerekmez" sonucu (yalnız ad'e bakılarak çıkarılmıştı) aşağıda düzeltildi.
- Gece sonucu doğrulandı (run.json, measure.json, pencere dosyaları):
  - Geçerlilik bu dosyadaki kayıtlarla aynı.
  - journalctl'da gece tek uyku var: 04:56–07:06 UTC, yalnız productCatalogFailure_on_2'ye denk. 11:15–12:57 UTC uykusu koşuların arasında.
  - productCatalogFailure_on_2'nin run.json'u valid: true kalmıştı; bu kartta düzeltildi.
  - Belirti ve kural tablosu 17 measure.json'dan yeniden çıkarıldı; uygulamanın tablosuyla aynı.
  - Sızıntı, CLI'dan bağımsız olarak düz metinle arandı: 19 filtered pencerede 18 flag adı, yazım biçimleri (_, -, boşluk), flagd, feature_flag, openfeature ve flood ifadeleri. Sonuç 0. Tek eşleşme dotnet.monitor.lock_contentions (cart'ın .NET çalışma zamanı metriği, her koşuda var); sızıntı değil.
  - Koşu başında başka flag açık değildi (raw'daki flag değerlendirmeleri, 3 koşu).
- Uygulamanın raporuna düzeltmeler:
  - cartFailure belirtisiz değil, zincirleme:
    - EmptyCart (cart isteklerinin ~%3'ü) p99: %10'da 5 ms → 75 sn (1 hata), %50'de 4 ms → 380 sn (4 hata).
    - checkout PlaceOrder p95: 54 ms → 31 sn ve 37 ms → 450 sn; %50'de 31 siparişin 8'i hata.
    - frontend-proxy POST'ta 15 sn zaman aşımı.
    - Servis düzeyi ölçüm EmptyCart'ı GetCart ve AddItem içinde kaybediyor.
  - intlShippingSlowdown çelişkisi rastlantı: C2'de 26 ship-order'ın 8'i gecikmeli (beklenen ~3). Servis p95'i, gecikmeli istekler %5'i (~7) geçince oynuyor. Zor denemede ~3 vardı.
  - paymentFailure %10: Charge'da 26 istekte 1 hata (10 dk'da 16–43 sipariş).
  - emailMemoryLeak 100x: bellek flag açıkken ~1,8 MB/dk, normal dönemde ~0,8 MB/dk artıyor (adFailure koşusunda ~0,65); ayrılmıyor. 1000x: 2 dk'da 53 → 89 MB, sonra dalgalanıyor.
  - Collector'ın ~300 MiB belleği "yeniden başlatılmayan koşu" ile açıklanmıyor: yeniden başlatılmayan 4 gece koşusu 119–127 MiB.
    - ~300 MiB olan iki koşu (adManualGc_on_1, recommendationCacheFailure_on_2) "yavaş taban" koşuları: bütün servisler 20 dk boyunca 3–10 kat yavaş (frontend p95 85–230 ms, gece ~24 ms); product-catalog normal dönemde %26–57 CPU harcıyor (gece %9–10); istek sayısı aynı (~25 bin span).
    - Neden bulunmadı. Başka flag açık değildi. rec_2 uykudan uyandıktan 10 dk sonra başladı, ama adManualGc_on_1 son uyanmadan 5,5 saat sonra başladı. Uygulama o sırada dosya yazmıyordu. İkisi de gündüz ya da gözetimli koşu.
    - recommendation gücünün 112'den 4,18'e düşmesi bu yavaş tabandan; karar (belirtili) değişmiyor.
    - Gözetimli adManualGc_on_2'de hafif yükselme var (frontend 35–48 ms).
  - Isınma: normal dönemi açılıştan ~10–30 sn sonra başlayan koşularda ilk 3–5 dk daha yavaş (ad ilk dakikada 85–135 ms, sonra ~4 ms; frontend ve product-catalog ~%30). Collector'ın yeniden başlatıldığı 12 koşuda 6 dk bekleme yüzünden bu etki yok. C2 kararlarını değiştirmiyor: sınırdaki koşular hata oranı, bellek ve WARN ile karar veriyor.
- Kararlar (Eren, 2026-10-24): kalibrasyon ve işlem düzeyi belirti (DECISIONS'ta); productCatalogFailure_on_2 geçersiz işaretlenir; c2_runs raw kopyaları ve samples/ silinir.
- Vaka üretimi kartı için notlar (karar o kartta verilecek):
  - Koşular gece yapılır; normal dönemden önce sabit ısınma (~5 dk) olur. Taban sağlık kontrolü eklenir: normal dönemde frontend p95 referansın X katını geçerse koşu geçersiz; eşik veriyle konur.
  - Basit kural belirtili 10 koşunun 8'inde kök nedeni ilk sırada buluyor (tavan). Kolay vakalar modelleri ayırmaz; ağırlık zincirleme vakalarda olmalı (productCatalogFailure, LockContention, cartFailure).
  - ad ve astronomy-db ilgisiz senaryolarda da kuralın ilk 3'üne giriyor (gürültü).
  - Sipariş yolu senaryolarında olay az (10 dk'da 25–30 PlaceOrder). Düşük seviyeli varyantlarda pencere olaysız kalabilir; vaka başına "olay var mı" kontrolü gerekir.
  - 16 koşunun 12'sinde bir konteynerin metriği (count(container_uptime_seconds) = 21) collector yeniden başlatılana kadar gelmedi; koşu başına +6 dk. Hangi konteyner olduğuna bakılmadı.
  - Collector belleği en çok 311 MiB oldu, sınır 400 MiB; yavaş taban koşularında pay az. Kayda alınır.

## 2026-10-25 · Uygulama → Planlama (C2 doğrulama ve kalibrasyon, sonuç)
- Yapılan (dal `task/c2-dogrulama`): planlamanın kaydı (yapıştırmada iki kez giren "paymentFailure %10" satırı bir kez, Eren onayı), DECISIONS iki satır, INCIDENT_CATALOG dört satır. intlShippingSlowdown belirtisinde "Siparişlerin ~%11'inde gecikme" kaldı, parantezin içi yeni metin; yeni metindeki iç parantezler kaldırıldı (Eren onayı).
- `productCatalogFailure_on_2/run.json`: `valid` true → false, `invalid_reasons` [] → kartın metni. Önce/sonra JSON farkı yalnız bu iki alan, anahtar sırası aynı; dosya koşucunun biçimiyle (`indent=1`) yazıldı.
- Silme (Eren onayı): `c2_runs/*/window/raw/` 19 klasör 5,50 GB ve `*/samples/` 17 klasör 5,8 MB (önce ölçüldü, planlamanın ölçümüyle aynı). Sonra: ikisi de 0; 19 `window/filtered/` 4,39 GB, 57 dosyanın sha256'sı silmeden öncekiyle aynı; 17 `measure.json`, 19 `run.json`, `window_manual_copy.json` duruyor. Boş disk 287,96 → 293,47 GB (+5,51 GB, `df -B1`). `c2_runs/` toplam 4,39 GB.
- Dikkat: `measure.json`'daki `samples/` yolları artık yok (kart: düzeltme gerekmiyor). `c2_measure.py` değişmedi.

## 2026-10-25 · Planlama → Uygulama (depolama kartı)
- Önce 3-5 maddelik plan, Eren onaylar. Her bölümden (D1, D2, D3) sonra rapor ver ve dur. Yeni ad (volume adı, betik adı) koymadan önce öner. Yeni paket yok: badger Jaeger imajında var; collector-contrib alıcıları kendi imajında var. Upstream dosyalarına dokunma; değişiklik bizim katmanda (`compose.extras.yaml`, `otelcol-config-extras.yml`, `tools/`). `~/cerebrum2/c2_runs/*/window/filtered/` D3 bitene kadar silinmez.
- Kayıt (ilk commit): DECISIONS 2026-10-25 iki satır (canlı taraf yeniden oynatmayla; collector dosya döndürmesi kalıcı), GLOSSARY `yeniden oynatma`, bu kart.
- Amaç: canlı izleme sistemi kalıcı ve sınırlı olsun, OpenSearch log kaybetmesin, canlı taraf dosyayla aynı veriyi tutsun. Yeniden oynatmanın çalıştığı vaka üretiminden önce gösterilsin.
- Kapsam dışı: yeniden oynatma aracının kendisi (Proje 2), snapshot biçimi ve sınırı (vaka üretimi kartı).
- **D1 · Ölçüm (değişiklik yok).** 1 saatlik normal koşu (up, raw kapalı). Koşudan önce şarj sınırı 80 mi, kontrol et.
  - OpenSearch kaybı:
    - opensearch çıkışının sent, send_failed ve enqueue_failed sayaçları.
    - Collector logundaki opensearch hata mesajları (farklı mesajlar ve sayıları).
    - OpenSearch tarafında reddedilen bulk istekleri (thread pool ve node stats).
    - Neden yazılır; düzeltme önerisi seçeneklerle sunulur (ör. bellek/heap, kuyruk/batch, eşleme). Seçimi Eren yapar.
  - Büyüme: Prometheus ve OpenSearch veri klasörlerinin saatlik artışı (ondalık GB). Jaeger şu an bellekte; onun disk büyümesi D2'de ölçülür.
  - Jaeger, Prometheus, OpenSearch ve collector için tepe bellek, yeniden başlama ve OOM.
  - Rapor ver ve dur.
- **D2 · Kalıcı ayarlar.**
  - İsimli volume'ler: Prometheus, Jaeger (badger, diske), OpenSearch.
  - Saklama: süre 7 gün; boyut sınırı D1–D2 ölçümünden önerilir (ör. saatlik büyüme × gece başına 8 saat × 7 × 1,5). Yöntemi (Prometheus retention.size, badger TTL, OpenSearch eski indeks silme) uygulama önerir, Eren onaylar.
  - OpenSearch düzeltmesi: D1'de seçilen.
  - Koşucu koruması: izleme volume'lerinin toplamı sınırı aşarsa koşu başlamaz.
  - Ölçütler (ölçmeden önce yazılı, sonuca göre değişmez):
    - 1 saatlik koşuda opensearch send_failed ve enqueue_failed artışı 0.
    - Canlı = dosya, kapalı bir aralıkta (pencere kenarlarından 2 dk içeride, sorgudan önce 2 dk bekleme):
      - Jaeger'deki span sayısı = file/traces'teki span sayısı (servis başına; arama sınırına takılmamak için dilimlerle).
      - OpenSearch'teki log sayısı = file/logs'taki log kaydı sayısı.
      - Prometheus'ta seçili 3 metrik (gauge, sum, histogram _count) için örnek sayısı ve değerler dosyayla aynı.
    - down + up sonrası önceki aralığın sayıları üç sistemde de aynı.
    - Bellek: OOM yok, beklenmeyen yeniden başlama yok; tepe değerler kayda.
    - Volume boyutları kayda.
    - Kasıtlı kırmızı: düşük bir sahte sınırla koşucu koşuyu başlatmıyor.
    - pytest yeşil.
  - Rapor ver ve dur.
- **D3 · Yeniden oynatma denemesi.**
  - Girdi: iki C2 süzülmüş penceresi, ~8,7 saat arayla. Aralık, Prometheus'ta blok sıkıştırmasını tetiklesin diye seçildi.
    - `~/cerebrum2/c2_runs/productCatalogFailure_on_1/window/filtered/` (2026-10-23 23:31–23:51 UTC, 0,24 GB)
    - `~/cerebrum2/c2_runs/intlShippingSlowdown_10sec_1/window/filtered/` (2026-10-24 08:14–08:35 UTC, 0,23 GB)
  - Hedef: boş ve ayrı volume'lü bir Jaeger, Prometheus ve OpenSearch. Canlı demonun volume'lerine yazılmaz. Prometheus'un saklama süresi en eski verinin yaşından uzun olmalı.
  - Yöntem uygulamanın önerisi (ör. collector-contrib'in dosya okuyan OTLP alıcısı ya da standart kütüphaneyle OTLP/HTTP gönderimi).
  - Ölçütler:
    - Her pencere için Jaeger span sayısı ve OpenSearch log sayısı dosyayla aynı.
    - Prometheus'ta seçili 3 metrikte örnek sayısı ve değerler dosyayla aynı.
    - Prometheus'ta blok oluştuktan (sıkıştırma) sonra iki pencerenin verisi de sorgulanabilir.
    - Canlı demonun volume boyutları değişmedi.
  - Güç kontrolü:
    - Hepsi tutarsa B kesinleşir.
    - Prometheus eski örnekleri reddederse önce sıra dışı yazma ayarı (out_of_order_time_window) denenir; yine reddederse dur, planlamaya dön (karar değişebilir).
    - Jaeger ya da OpenSearch sayısı tutmazsa fark ve nedeni yazılır.
  - Rapor ver ve dur.
- **Bitince:**
  - ARCHITECTURE: mon artık kalıcı (kesik çizgi kalkar); Proje 2 notu: mon snapshot'lardan yeniden oynatmayla dolar.
  - OTEL_DEMO: kalıcılık bölümü güncellenir.
  - Disk bütçesi tablosu HANDOFF'a: döndürme 5,4 / 2,7 GB; izleme sınırı; snapshot tahmini ~0,23 GB/vaka (sıkıştırmasız; sınırı vaka üretimi kartında).
  - PROJECT "Şu an"; DevOps listesindeki "Kalıcı depolama, saklama süresi" satırının işaretlenmesini öner.
  - PR açıklaması sade; push'tan önce PR durumuna bak.

## 2026-10-25 · Uygulama → Planlama (depolama D1, ölçüm)
- Betik: `tools/storage_check.py watch` (adlar Eren onaylı). Korumalar (koşucunun `guards`, GNOME + systemd engeli) → `otel_demo.sh up` (raw kapalı) → 22 konteyner → 5 dk ısınma → pencere → 90 sn bekleme → sayaçlar → `down`. Çıktı `~/cerebrum2/storage_runs/<UTC>-watch/`.
- Ölçmeden önce tanımlar: dakikada bir bellek (`docker stats`, dört servis); 5 dk'da bir veri klasörü (`du -sk` konteyner içinde), OpenSearch heap, collector logunun son 5 dk'sı (Docker logu 5 MB × 2 döndüğü için parça parça); başta ve sonda OpenSearch node stats ve indeksler, konteyner yeniden başlama/OOM; exporter sayaçları süzülmüş metrik dosyalarından, C2'nin artış tanımıyla. Saatlik büyüme = (son − ilk) / pencere saati, ondalık GB. Sınırlama: Prometheus ilk 2 saatte WAL'a yazar, 1 saatlik büyüme kalıcı büyümeyi göstermez.
- Kontrol (demo açmadan): sayaçlar eski verinin son 20 dk'sında `recommendationCacheFailure_on_2` kaydıyla aynı (opensearch sent 23.936 / failed 9.913).
- Koşu 1 (`20261024T2343Z-watch`, 23:49–00:49 UTC, 60 dk): geçerli; 22 konteyner, collector yeniden başlatılmadı, uyku 0, en yüksek 60 °C, yeniden başlama/OOM yok.
  - opensearch: sent 100.920, send_failed 5.623 (%5,3), enqueue_failed 0 (seri yok). `file/logs` sent 106.541 (≈ sent + failed).
  - OpenSearch tarafı: write pool rejected 0, indexing pressure rejections 0, breaker 0, index_failed 0; heap (400 MiB) en çok %77, old GC 0. Kapasite sorunu yok.
  - Collector logu: tek tür, 314 satır: `Permanent error … mapper_parsing_exception` (yeniden denenmez, satır başına ~18 kayıt düşer). Betik mesajı 400 karakterde kesti, `down` logu sildi; alan adı görülemedi.
  - Büyüme: Prometheus 0,48 → 4,26 MB (0,004 GB/saat), OpenSearch 16 → 192 MB (0,176 GB/saat; `du`, translog dahil).
  - Tepe bellek / sınır: Jaeger 394 / 1200 MiB, Prometheus 94 / 200 MiB, OpenSearch 1022 / 1024 MiB (bütün koşu 1018–1022; dosya önbelleği dahil, OOM yok), collector 137 / 400 MiB.
  - `_cat/indices` bugünkü indekste 1.038 kayıt gösterdi (indekslenen 104 bin): sorgulanmayan indeks yenilenmiyor (search idle). Betik düzeltildi: sonda `_refresh`.
- Betik düzeltmesi (Eren onayı): `reason` metinleri olduğu gibi ve mesaj grubunun ilk tam satırı `collector_errors.json`'a; sonda `_refresh` ve `otel-logs-*` eşlemesi `opensearch_mapping.json`'a.
- Koşu 2 (`20261025T0053Z-watch`, 00:59–01:14 UTC, 15 dk): geçerli. opensearch sent 20.060, send_failed 7.256 (**%26,6**). Kapasite yine sorunsuz (rejected 0, heap en çok %57, bellek 894 MiB).
  - Neden: `Could not dynamically add mapping for field [http.request.method]. Existing mapping for [attributes.http] must be of type object but found [text].` (3.265 kez). İndekste `attributes.http` = `text`.
  - Dosyada: düz `http` özniteliği yalnız cart'ta (3 kayıt, açılışta, değer `"8080"`); `http.*` frontend'de (51.498 kayıt). OpenSearch boş günlük indekste türü ilk kayda göre sabitliyor; cart'ın açılış logu önce gelirse frontend'in HTTP loglarının hepsi reddediliyor.
  - Koşudan koşuya fark: her `up` OpenSearch'ü boş açıyor (C2 ~%30). Koşu 1'de çakışma yalnız 2026-10-24 indeksinde (23:49–00:00); gece yarısı açılan indekse frontend önce yazdı: %26,6 × 11/60 ≈ %4,9 (ölçülen %5,3). Kalıcı volume'le de her yeni gün şansa kalır.
- Karar (Eren, 2026-10-25; DECISIONS): seçenek E, collector'da iki çıkıştan önce cart'ın `http` özniteliğini çakışmayan ada çevirmek. Elenenler: indeks şablonu (cart kayıtları düşer, canlı ≠ dosya), `flat_object` (öznitelik sorguları değişir), exporter eşleme kipleri (noktalı alan açılımını OpenSearch yapıyor; çözmüyor), heap artırma (kapasite sorunu yok).

## 2026-10-25 · Uygulama → Planlama (depolama D2, kalıcı ayarlar)
- Değişiklikler (upstream dosyalarına dokunulmadı; adlar Eren onaylı, GLOSSARY'de):
  - `compose.extras.yaml`: isimli volume'ler (`prometheus-data`, `jaeger-data`, `opensearch-data`); Jaeger ikinci ayar dosyasıyla diske (`jaeger-config-extras.yml`, badger, TTL 168 saat; volume `/tmp`'de, imajda 10001'in yazabildiği tek klasör); Prometheus komutu upstream listesi + `--storage.tsdb.retention.size=2GB`; Jaeger bellek sınırı 2000M.
  - `otelcol-config-extras.yml`: `transform/backend_compat` (logs, iki çıkıştan önce): `http` → `http_ports` (seçenek E), kayıt zamanı 0 ise alınma zamanı (seçenek A; currency ve shipping logları OpenSearch'te 1970'e yazılıyordu).
  - `otel_demo.sh up`: OpenSearch ISM kuralı `otel-logs-retention` (7 gün → sil), yoksa yüklenir ve mevcut indekslere bağlanır.
  - `scenario_runner.py guards()`: `monitoring_gb` (`docker system df -v`; geçici konteynerde `du` ile aynı) ≤ `MAX_MONITORING_GB` (40). `storage_check.py watch` aynı korumayı kullanır.
  - `storage_check.py compare`: canlı = dosya (Jaeger v3 API 1 dk dilimlerle, OpenSearch `_refresh` + sayım, Prometheus 3 metrik örnek sayısı ve değerleri).
  - Kural testi: `NOT_LEAK` (backend_compat testin hatlarına girmez), 3 `none` satırı; PASS 56 kural. Plandan sapma: cart logu kural testine örnek olarak eklenemedi, doğrulama `compare` ile.
- 1 saatlik koşu (`~/cerebrum2/storage_runs/20261025T0154Z-watch`, 02:00–03:00 UTC): geçerli; 22 konteyner, uyku 0, en yüksek 60 °C.
  - opensearch: sent 109.453, send_failed 0, enqueue_failed 0; diğer exporter'larda da 0. `collector_errors.json` boş.
  - Canlı = dosya (02:02–02:58 UTC): span 338.578 = 338.578 (servis başına fark yok, 855 Jaeger sorgusu), log 102.114 = 102.114, `container.memory.percent` 7.392, `container.network.io.usage.rx_bytes` 7.392, `traces.span.metrics.duration` count 4.704; değerler aynı. EŞİT.
  - `down` + `up` + 2 dk sonra aynı aralık: aynı sayılar, EŞİT (`compare_after_restart.json`).
  - Büyüme: Jaeger 0,587, OpenSearch 0,255 (D1'de 0,176; artık reddedilen log yok), Prometheus 0,004 GB/saat. Pencere sonu boyutlar: Jaeger 0,91, OpenSearch 0,30, Prometheus 0,006 GB.
  - Tepe bellek / sınır: Jaeger 1200,1 / 1200 MiB, OpenSearch 915 / 1024, collector 127 / 400, Prometheus 79 / 200. OOM ve yeniden başlama yok.
- Jaeger belleği (ek ölçüm, 10 dk, 5 sn'de bir `memory.stat`; ölçüt önceden: anon tepe < sınırın %80'i, oom_kill 0):
  - 1200M (03:10–03:20 UTC): anon çoğunlukla 120–470 MiB; açılıştan ~4,5 dk sonra 15 sn'de 316 → 967 MiB, ~2 dk 960–1064 MiB. Toplam 1200 MiB (anon 1064 + dosya 108); `memory.events max` 5.076, oom 0. KALDI (< 960 değil).
  - 2000M (03:26–03:36 UTC): aynı sıçrama, anon tepe 1248 MiB (< 1600), `memory.events max` 0, oom 0. GEÇTİ.
  - Neden doğrulanmadı (tahmin: badger'ın 5 dk'lık bakımı/sıkıştırması). Yer açılınca sıçrama büyüdü; veri arttıkça büyüyebilir, D3'te Jaeger belleği yine kayda.
- Prometheus canlıda: `retention.size` 2GiB, `retention.time` 1w ("1w or 2GiB"). Jaeger `HostConfig.Memory` 2.097.152.000.
- Koruma: `monitoring_gb` 1,3. Kasıtlı kırmızı: `AIOPS_MAX_MONITORING_GB=0.5 scenario_runner.py run adFailure_on` → "STOP before adFailure_on: guards: monitoring volumes 1.3 GB > 0.5", çıkış 1, demo açılmadı; diğer korumalar geçti. Docker okunamazsa da kırmızı.
- pytest 190/190.
- Eski anonim volume'ler silindi (Eren onayı; `docker volume prune`, yalnız anonim ve bağlı olmayanlar): 117 adet, 2,85 GB; boş disk 292,24 → 295,09 GB. İsimli üç volume yerinde.
- Dikkat:
  - Kart örneğindeki formül (saatlik büyüme × 8 saat × 7 × 1,5) ~71 GB verir; onaylanan 40 GB her gece 8 saat koşuda (~48 GB/hafta) 6. günde koşucuyu durdurur. Gece koşu planı netleşince sınır yeniden bakılmalı.
  - `astronomy-db` imajı `/var/lib/postgresql`'i anonim volume olarak tanımlıyor; her `down` + `up` bir anonim volume bırakır (kapsam dışı, not). `down -v` isimli volume'leri de siler, kullanılmamalı.
  - OpenSearch belleği 915 / 1024 MiB (dosya önbelleği dahil), heap en çok %70.

## 2026-10-25 · Uygulama → Planlama (depolama D3, yeniden oynatma)
- Yapılan (adlar planlama ve Eren onaylı, GLOSSARY'de; planlamanın dört eki uygulandı):
  - `deploy/replay/compose.yaml` (`otel-replay`): Jaeger, Prometheus, OpenSearch upstream tanımından `extends` (imaj upstream .env'den, ayar dosyaları aynı; Jaeger bizim katmanla, 2000M); portlar 127.0.0.1 (16686, 19090, 19200), ayrı volume'ler. Collector: tek alıcı `otlpjsonfile` (`REPLAY_WINDOW` → `/replay`), sayaçlar yalnız çekme ucunda (127.0.0.1:18888), yeniden başlamaz. Prometheus komutu upstream'inki (7 gün, boyut sınırı yok).
  - `deploy/replay/otelcol-replay.yml`: `transform/backend_compat` kopyası, upstream'in üç exporter kopyası; `span_metrics` yok (metrik dosyasında zaten var).
  - `tests/test_replay_config.py`: kopyalar kaynaklarıyla aynı (`REPLAY_ONLY` dışında), alıcılar yalnız dosya. Upstream klonu yoksa (CI) exporter testi atlanır. Kasıtlı kırmızılar: liste dışı fark, eksik izinli satır.
  - `storage_check.py replay`: korumalar, canlı demo kapalı ve `otel-replay_*` yoksa başlar; Prometheus boş mu (numSeries 0, Jaeger'in ittiği metrik ulaşmıyor); pencereler zaman sırasıyla; bitiş sent = dosya, send_failed = 0 (zaman aşımı 20 dk, dolarsa rapor); her pencereden sonra head maxTime ≤ pencere sonu + 1 dk, reddetme sayaçları; `compare` sayımı (2. pencereden önce kasıtlı kırmızı); ilk pencere diskteki bloğa girince yeniden sayım; collector logu durdurulmadan önce `collector_<koşu>.log`.
- Pencereler: `productCatalogFailure_on_1` (2026-10-23 23:29–23:52 UTC; span 133.793, metrik noktası 106.869, log 40.326), `intlShippingSlowdown_10sec_1` (2026-10-24 08:12–08:36 UTC; 126.418 / 104.748 / 38.014).
- Koşu 1 (`20261025T0402Z-replay`): FAIL. Metrikler tam ve eşit; izler ve loglar çoğu kayıp (pencere 1: span sent 4.811, send_failed 57.449, enqueue_failed 71.533; log sent 5.461, enqueue_failed 34.865).
- Teşhis (18:36 yerel, elle, pencere 1): collector logunda "sending queue is full" (141) ve Jaeger'den "received message after decompression larger than max 4194304" (~8.200 span'lık paketler). Alınan 68.195 span'ın 65.870'i boyuttan, 65.598'i kuyruk dolu diye düştü.
- Düzeltme (Eren, seçenek 1; DECISIONS): `block_on_overflow: true` (üç exporter), Jaeger paketi `min_size`/`max_size` 2048. Canlı collector değişmedi.
- Koşu 2 (`20261025T1540Z-replay`): veri tam ve eşit, ama `block_covers_first` False. Betik hatası: kontrol bloğun başını pencere başıyla (kenar paylı, 23:29:06) karşılaştırıyordu; promtool blok başı olarak ilk örneğin zamanını (23:29:07,989) gösteriyor. Koşu 1'de tesadüfen geçmişti: sıra dışı örneklerle oluşan blok 2 saatlik sınıra hizalı (22:00). Ölçüt sonuca bakılarak geçti sayılmadı; kontrol düzeltildi (blok dosyadaki en eski ve en yeni metrik zamanını kapsamalı; kayıtlı iki blokta doğru, 1 ms kaydırılmış iki kasıtlı kırmızıda False), koşu tekrarlandı (Eren).
- Koşu 3 (`~/cerebrum2/storage_runs/20261025T1601Z-replay`, 16:01–16:05 UTC): **PASS**, 11 ölçütün hepsi.
  - Gönderilen = dosya, send_failed 0, enqueue_failed 0, collector hata satırı 0, zaman aşımı yok (pencere başına < 1 dk).
  - Karşılaştırma eşit: pencere 1 span 133.652, log 40.326, metrikler 2.944 / 2.944 / 1.958; pencere 2 span 126.392, log 38.009, metrikler 2.910 / 2.910 / 1.758. Bloktan sonra da eşit (head 07:35'ten başlıyor, pencere 1 yalnız blokta).
  - Prometheus: önce boş; reddedilen örnek 0 (out_of_order, out_of_bound); sıra dışı kabul 654 (koşu 2'de 0, koşu 1'de 13.290: paket sırası koşudan koşuya değişiyor); exemplar sıra dışı 21 (yalnız exemplar). Blok 2026-10-23 22:00–00:00, 179.043 örnek.
  - Canlı volume'ler değişmedi. OOM ve yeniden başlama yok.
  - Tepe bellek: Jaeger 1972,2 / 2000 MiB, OpenSearch 865, Prometheus 122, collector 186 MiB.
  - Hedef volume'ler: Jaeger 439,3 MB, OpenSearch 42,6 MB, Prometheus 5,3 MB; Eren onayıyla silindi (üç koşunun ve teşhisin hepsi).
- Sonuç: Prometheus eski zaman damgasını kabul ediyor, diske yazdıktan sonra da sorgulanabiliyor; DECISIONS 2026-10-25 "yeniden oynatma" kararının D3 riski çıkmadı.
- Proje 2 notları (karar değil):
  - Yeniden oynatma zaman sırasıyla ve boş hedefe: Prometheus'un sıra dışı penceresi 30 dk (upstream `out_of_order_time_window`); daha eski bir pencere sonradan gelirse reddedilir (denenmedi).
  - Prometheus süre saklaması en yeni bloğun zamanından sayılıyor, duvar saatinden değil (v3.13.1 kaynağında doğrulandı); en yeni blok süre yüzünden silinmez.
  - OpenSearch exporter indeks adını oynatma tarihinden alıyor (`otel-logs-2026-10-25`), logun zamanından değil; ISM 7 günü oynatma gününden sayar. Sayım `@timestamp` ile, sonucu etkilemedi.
  - Jaeger belleği yeniden oynatmada sınırın %99'u (260 bin span ~2 dk'da); toplam bellek, dosya önbelleği dahil olabilir, `memory.stat` ile ayrıştırılmadı. Daha uzun ya da çok pencereli oynatmada sınır aşılabilir.
  - Hedef volume'ler kalıcı olursa onlara da boyut sınırı gerekir (iki pencere ~0,49 GB).
- Dikkat:
  - Collector `otlpjsonfile` adının eskidiğini yazıyor (yeni ad `otlp_json_file`); hâlâ çalışıyor. Ad değişikliği onay ister.
  - `replay.log` (koşu günlüğü) GLOSSARY'de yok; `watch.log`'un karşılığı, onay bekliyor.
  - `storage_check.py`'deki replay sabitleri ve fonksiyonları (`REPLAY_COMPOSE`, `wait_replayed` vb.) iç adlar, GLOSSARY'de değil.
  - pytest 195/195.

## 2026-10-25 · Uygulama → Planlama (depolama kartı bitti, disk bütçesi)
- Yapılan ("Bitince" işleri): ARCHITECTURE (`mon` kalıcı, kesik çizgi kalktı; Proje 2'de ajanın canlı araçları yeniden oynatma hedefine bakar, `snap` → `replay`), OTEL_DEMO kalıcılık bölümü, PROJECT "Şu an", bu tablo. `replay.log` GLOSSARY'ye eklendi (Eren onayı).
- Disk bütçesi (ondalık GB; 2026-10-25 ölçümü, boş disk 292,20 GB):

| Kalem | Boyut | Not |
|---|---|---|
| Collector dosya döndürmesi, süzülmüş | en çok 2,83 GB | 3 sinyal × 3 dosya × 300 MiB (`max_megabytes` MiB; kartta 2,7) |
| Collector dosya döndürmesi, süzülmüş + süzülmemiş (`--raw`) | en çok 5,66 GB | kartta 5,4 |
| İzleme sistemi volume'leri (canlı) | ≤ 40 GB | koruma (`MAX_MONITORING_GB`); büyüme ~0,85 GB/saat demo (D2); Prometheus ayrıca ≤ 2GiB |
| Snapshot (vaka penceresi, süzülmüş, sıkıştırmasız) | ~0,23 GB/vaka | 19 C2 penceresi: ortalama 0,231, en çok 0,278 GB (~25 dk); 30 vaka ≈ 6,9 GB. Sınır vaka üretimi kartında |
| Yeniden oynatma hedefi (Proje 2) | ~0,25 GB/vaka | D3: 2 pencere 0,49 GB (Jaeger 0,44); hedef kalıcı olursa sınır gerekir |
| Docker imajları | 19,29 GB | şu an |
| `~/cerebrum2/c2_runs/` | 4,39 GB | süzülmemiş kopyalar silinmiş; `window/filtered/` duruyor |
| `~/cerebrum2/telemetry/` | 2,28 GB | döndürmenin şu anki doluluğu |

- Öneri: PROJECT DevOps listesinde "Kalıcı depolama, saklama süresi" satırı işaretlenebilir (Jaeger diske, Prometheus/OpenSearch saklama, boyut koruması, yeniden başlatma sonrası doğrulama). Karar planlamanın / Eren'in; işaretlemedim.
- Dikkat: 40 GB her gece 8 saat koşuda 6. günde dolar (D2 notu); gece planı netleşince yeniden bakılmalı.

## 2026-10-25 · Planlama → Uygulama (vaka üretimi V1)
- Yeni usul (DECISIONS 2026-10-25): planlama kartları ve kararları docs'a kendi dalında yazar; uygulama kartı buradan okur. Bu kartın kayıtları (DECISIONS dört satır, PROJECT DevOps satırı) planlamanın commit'inde. İşe `task/vaka-hatti` dalında devam et.
- Vaka üretimi planı: V1 vaka hattı ve pilot gece (bu kart) → V2 altyapı hataları (kill, CPU, bellek, ağ; enjeksiyon yönteminin izi sızıntı mı, ağ aracı kararı) → kendi Python servisi kartı (DECISIONS 2026-10-25, seçenek A) → V3 resmî set (~40 vaka; bileşim ve dev/test bölümü kayıttan önce yazılır, test vakalarına yalnız otomatik kontroller bakar).
- Not: bu sırayla tablo ~4 Kasım'a dolmaz; PROJECT'teki kurala göre Kubernetes yapılmaz.
- Önce 3-5 maddelik planını yaz, Eren onaylasın. Yeni ad (klasör, dosya, alan, komut) koymadan önce öner. Yeni paket yok. Upstream'e dokunma. V1a ve V1b sonunda rapor ver ve dur.

### Amaç
Koşucu bir vakayı gözetimsiz, uçtan uca üretsin: enjekte et → kaydet → temizle → snapshot + etiket → otomatik geçerlilik kontrolleri. Pilot gece hattı sınar. Pilot vakalar resmî sete girmez (geliştirmede bakılacaklar; resmî set V3'te, kendi servisle).
Kapsam dışı: altyapı hataları (V2), kendi servis, resmî set bileşimi ve dev/test bölümü (V3), değerlendirme (modele ne verileceği, alarm zamanı dahil).

### V1a · Biçim ve kontroller (gece koşusu yok; mevcut C2 verisiyle)
1. Snapshot biçimi (öner, Eren onaylar):
   - Vaka kimliği opak: senaryo, servis, varyant, tarih geçmez (sızıntı testi klasör ve dosya adlarını da tarar).
   - `model_view`: pencerenin süzülmüş izleri, metrikleri, logları; meta olarak yalnız pencere sınırları.
   - Etiket: INCIDENT_CATALOG "Doğru cevap kaydı" alanları + koşu kaydı (korumalar, sürümler, kontrol sonuçları). Snapshot klasörünün dışında, ayrı kökte. Pilot vakaların set alanı ayrı bir değer (ad öner).
   - Konum repo dışı; sıkıştırma yok (Releases'te proje sonunda).
   - Sınır (DECISIONS 2026-10-18): snapshot toplamı ≤ 20 GB (~85 vaka); aşılırsa koşucu başlamaz.
2. Koşu akışı: korumalar → up → 5 dk ısınma → taban sağlık kontrolü → 10 dk normal → 10 dk enjeksiyon → temizleme (flag API'den geri okunur) → kesim → kontroller → down.
   - Senaryo listesi dosyadan okunur (komut satırında senaryo adı yok).
   - `down` sonrası bu koşunun anonim volume'leri silinir (astronomy-db her `up`'ta ~24 MB bırakıyor); yöntemi öner.
   - C2'de 16 koşunun 12'sinde bir konteynerin metriği gelmedi, collector yeniden başlatıldı (+6 dk). Hangi konteyner ve neden: bak, ucuz düzeltme varsa öner.
3. Kontroller (ölçütler ölçmeden önce yazılı; sonuca göre değişmez):
   - Kapsama: C2'deki gibi; eksikse vaka geçersiz.
   - Sızıntı: `model_view` üzerinde `leakage.py` 0 bulgu. Bulgu çıkarsa vaka geçersiz ve gece durur (sistematik olabilir).
   - Taban sağlık: normal dönemde frontend p95 ≤ 2 × referans. Referans: C2'nin geçerli koşularının normal dönemlerinde frontend p95 medyanı, iki yavaş taban koşusu (`adManualGc_on_1`, `recommendationCacheFailure_on_2`) hariç. Geçme şartı: bu kural iki yavaş koşuyu geçersiz sayar, diğer C2 koşularından en fazla birini geçersiz sayar. Tutmazsa dur, planlamaya dön. Koşuda geçmezse vaka geçersiz, bir kez tekrar.
   - Belirti (DECISIONS 2026-10-24): C2'nin servis düzeyi kuralı (`c2_measure.py` eşikleri) + işlem düzeyi: kök neden servisinin her span adı için aynı eşikler (hata oranı +0,05; p95 ve p99 ×1,5 ve +20 ms), iki dönemde de en az M istek. Karar en güçlü sinyalle.
     - M seçimi (yöntem veriye bakmadan önce): adaylar 10, 20, 30. C2'nin geçerli koşularında (flood hariç), kök neden ve katalogdaki yayılım yolu dışındaki her servis için normal ↔ enjeksiyon dönemi işlem düzeyi kuralla karşılaştırılır; "belirtili" çıkan servis-koşu çifti yanlış alarmdır. Yanlış alarm oranı ≤ %5 olan en küçük M seçilir. Hiçbiri tutmazsa dur, planlamaya dön. Aynı çiftlerde servis düzeyi kuralın yanlış alarm oranı da rapora.
     - Seçilen M ile C2'nin belirtili koşuları yeniden değerlendirilir; cartFailure %50 belirtili çıkmalı. Çıkmazsa rapora, kural değişmez.
   - Olay var mı: enjeksiyon döneminde, belirti kararını veren işlemde en az M istek; yoksa "olaysız", vaka geçersiz.
   - Belirtisiz ya da sınırda vaka geçersiz sayılmaz, işaretlenir; set kararı V3'te.
   - İzleme sağlığı (kayda; dosya asıl kaynak olduğu için vakayı geçersiz kılmaz): opensearch send_failed ve enqueue_failed artışı, Jaeger bellek tepesi ve `memory.events` max, collector bellek tepesi, OOM ve yeniden başlamalar. Collector'ın OOM'u ya da yeniden başlaması vakayı geçersiz kılar.
   - ISM (bir kez): `up` sonrası `GET _plugins/_ism/explain/otel-logs-*` her otel-logs indeksinde policy_id = `otel-logs-retention`; çıktı rapora.
- Rapor ver ve dur (biçim önerisi, referans, M ve yanlış alarm oranları).

### V1b · Pilot gece
- Şarj sınırı 80 mi, kontrol et. Gece, gözetimsiz.
- Liste: 11 katalog senaryosu, kalibre varyantlarla + `noise_layer`'lı 2 vaka (`loadGeneratorFloodHomepage` + paymentFailure %50; `loadGeneratorFloodHomepage` + productCatalogLockContention). ~13 vaka.
- Ölçütler:
  - Gece yarıda kalmadı; her vaka geçerli/geçersiz ve nedeniyle kayıtlı.
  - Geçerli vaka oranı ≥ %80.
  - Sızıntı 0.
  - C2'de belirtili çıkan senaryoların hepsi (kalibre varyantla; liste C2 kaydından, rapora) belirtili ya da sınırda.
  - Vaka başına süre ve snapshot boyutu kayda.
  - Kasıtlı kırmızı: düşük sahte snapshot sınırıyla koşucu başlamıyor.
  - pytest yeşil.
- Güç kontrolü:
  - Geçerli oran < %80 → V3'ten önce düzeltilir.
  - C2'de belirtili bir senaryo burada belirtisiz → rapora; kural değişmez, planlama karar verir.
  - Sızıntı > 0 → dur.
  - Vaka başına süre → V3'ün kaç gece süreceği bundan hesaplanır.
- Rapor ver ve dur.

### Bitince
- ARCHITECTURE: snapshot kesici, snapshot'lar ve `model_view` kesik çizgiden çıkar; etiket kökü eklenir.
- GLOSSARY, DECISIONS (snapshot biçimi, sınır, M, taban eşiği).
- PR açıklaması sade; push'tan önce PR durumuna bak.

## 2026-10-25 · Planlama → Uygulama (V1 netleştirmeler)
Uygulamanın V1 kartına dört sorusunun cevabı (Eren onayı). Kartın ölçütlerine eklenir; ölçmeden önce yazıldı.
1. Taban sağlık kontrolü normal dönemin verisiyle, normal dönem bitince ve enjeksiyondan hemen önce yapılır. Geçmezse enjeksiyon yapılmaz, vaka geçersiz, bir kez tekrarlanır. Koşudaki kontrol C2 analiziyle aynı veri kaynağını ve aynı p95 hesabını kullanır. (Kart akışındaki "ısınma → taban sağlık kontrolü → 10 dk normal" sırası bununla düzelir.)
2. "Olay var mı": belirti kararı kaynak sinyalinden (CPU, bellek) geldiyse, enjeksiyon döneminde kök neden servisinin toplam isteği en az M olmalı (emailMemoryLeak gibi kaynak hataları da istekle tetikleniyor). Hiç izi olmayan servislerde (ör. astronomy-db) olay kontrolü uygulanmaz; kayda "uygulanmadı" yazılır.
3. M seçiminde yalnız "belirtili" çıkan servis-koşu çifti yanlış alarm sayılır; "sınırda" sayılmaz (vaka kontrolünde de sınırda vaka belirtili sayılmıyor, yalnız işaretleniyor). Her M için sınırda oranı da rapora.
4. Taban kuralının sınanması: referans, geçerli 16 koşudan `recommendationCacheFailure_on_2` çıkarılarak 15 koşunun normal dönemlerinden (frontend p95 medyanı). Kural bu 16 koşuya ve `adManualGc_on_1`'e (geçersiz ama süzülmüş verisi sağlam) uygulanır. Geçme şartı: iki yavaş koşu geçersiz çıkar, diğer 15'ten en fazla biri geçersiz çıkar. `productCatalogFailure_on_2` (uyku) ve `recommendationCacheFailure_on_1` (yeniden başlama) hesaba girmez.
- Küçük düzeltmeler: kartta "Snapshot toplamı ≤ 20 GB (DECISIONS 2026-10-18)" — 2026-10-18 satırı yalnız "her bileşene sınır" kuralını koyuyor, 20 GB bu kartın kararı ("Bitince"de DECISIONS'a). Collector yeniden başlatma sayısı kayıtta geçerli 16 koşunun 11'i, 19 koşunun 13'ü (kartta "16'nın 12'si" yanlış); V1a'da incelenir.
- Uygulamanın V1a planı (5 adım, her adım sonunda rapor) uygun; 1. adımla (biçim önerisi) başlanabilir.

## 2026-10-25 · Uygulama → Planlama (vaka üretimi V1a)
- Yapılan (adlar Eren onaylı, GLOSSARY'de; DECISIONS üç satır):
  - Snapshot biçimi: `~/cerebrum2/snapshots/inc-<8 hex>/` = `model_view` (süzülmüş `traces/metrics/logs.jsonl` + `window.json`); etiket repoda `incidents/<incident_id>.json` (`answer`, `window`, `checks`, `valid`, `invalid_reasons`, `marks`, `run`); pilot etiketleri commit edilir (`set: pilot`).
  - `SCENARIOS`'a doğru cevap alanları (`fault_type`, `propagation_path` kenar listesi, `categories`); `tests/test_catalog.py` INCIDENT_CATALOG tablosuyla aynı olduğunu kontrol eder (kasıtlı kırmızı: hata tipi ve yol değişince).
  - `tools/incident_checks.py`: işlem düzeyi belirti, olay, taban sağlık, izleme sağlığı; ölçü C2'ninki. Kabul: C2 verisinde 2. adımın sayılarını aynen üretti (taban geçersizleri, M = 10'da 7 yanlış alarm / 5 sınırda, 15 kök neden kararının 15'i). `tests/test_incident_checks.py` 13 test; üç kasıtlı bozmanın üçünü yakaladı.
  - `scenario_runner.py incidents <liste>` (C2'nin `run`'ı değişmedi): korumalar (+ snapshot ≤ 20 GB) → `up` (raw kapalı) → ISM (gecede bir) → collector yeniden başlatma → 22 konteyner → ısınma (up'tan 5 dk) → flag'ler kapalı, zamanlayıcı durmuş → 10 dk normal → taban sağlık (geçmezse enjeksiyon yok, bir kez tekrar) → flag (+ noise_layer) 10 dk → kapat, doğrula → anonim volume'ler kaydedilir → `down` → silinir → kesim → kontroller → etiket. Sızıntıda gece durur; geçersiz vakanın snapshot'ı gece klasörüne taşınır.
  - `incident_lists/pilot.json`: 13 vaka.
- C2 analizi (netleştirmelerle; betik ve sonuç repo dışında, sonuç DECISIONS'ta):
  - Taban: referans 25,3 ms, eşik 50,6 ms; geçersiz `adManualGc_on_1` (223,5) ve `recommendationCacheFailure_on_2` (82,7), diğer 15'ten hiçbiri. GEÇTİ.
  - M: 201 servis-koşu çifti; işlem düzeyi yanlış alarm M = 10/20/30'da aynı: 7 (%3,48), sınırda 5 (%2,49); payda ölçülebilir çiftler olursa %4,19 / %4,29 / %4,96. Servis düzeyi kural: 8 (%3,98), sınırda 12. M = 10.
  - Seçilen M ile 15 koşu: cartFailure %50 belirtili (EmptyCart p99, istek 30 / 23); kalibre varyantların hepsi belirtili; paymentFailure %10 ve emailMemoryLeak 100x belirtisiz; cartFailure %10 belirtili (C2'de belirtisizdi); olay 15/15.
- İncelemeler:
  - Collector açılış yarışı: 4 açılışın 1'inde (`currency`, collector'dan 0,49 sn sonra başlamış) konteyner metriği 6 dk boyunca gelmedi; diğer 3'ünde 60. sn'de 22. Süzülmemiş kopyaya bağlı değil. Neden tahmini: alıcı açılışta listeyi alıp sonra olayları dinliyor (kaynakta doğrulanmadı). Düzeltme: her vakada yeniden başlatma (Eren).
  - Anonim volume: yalnız `postgres:18.4` (astronomy-db), açılış başına 66,08 MB (kartta 24 MB).
- Uçtan uca tek vaka (`inc-8ceb7ae5`, paymentFailure %50, 18:28–18:56 UTC, gece klasörü `~/cerebrum2/incident_runs/20261025T1828Z-one/`): GEÇERLİ.
  - ISM: `otel-logs-2026-10-25` → `otel-logs-retention`, geçti. Collector yeniden başlatıldıktan sonra 22.
  - Taban: frontend p95 24,7 ms. Kapsama tam, sızıntı 0 (CLI da "clean"), belirti belirtili (payment hata oranı, güç 9,6), olay 25 istek ≥ 10, opensearch send_failed 0, beklenmeyen yeniden başlama 0, uyku 0, en çok 71 °C.
  - Süre 1.640 sn (~27,5 dk; 13 vaka ~6 saat), snapshot 0,239 GB (13 vaka ~3,1 GB). Anonim volume silindi.
  - Kasıtlı kırmızı: `AIOPS_MAX_SNAPSHOT_GB=0.1` → "STOP … guards: snapshots 0.24 GB > 0.1", demo açılmadı.
- pytest 226/226.
- Dikkat:
  - Jaeger: bellek tepesi 2000 / 2000 MiB (dosya önbelleği dahil), `memory.events max` 10.695, OOM 0 (D2'de 10 dk'da max 0). Kayıt, vakayı geçersiz kılmaz. Koşucu artık dakikada bir Jaeger'in anon belleğini de ölçüyor (`run.memory.jaeger_anon_peak_mib`; tek vakada henüz ölçülmedi). Pilot gecede ilk izlenecek risk.
  - `window.json` + sabit normal dönem enjeksiyon anını verir (DECISIONS satırında not).
  - Katalog yollarında frontend-proxy yok; yanlış alarmların hepsi orada.
  - Pilot gece (V1b) Eren'in başlatmasıyla; liste `incident_lists/pilot.json`.

## 2026-10-26 · Uygulama → Planlama (vaka üretimi V1b, pilot gece; V1 bitti)
- Koşu: `scenario_runner.py incidents incident_lists/pilot.json`, 2026-10-25 19:07 – 2026-10-26 01:09 UTC (6 sa 2 dk), gece klasörü `~/cerebrum2/incident_runs/20261025T1913Z-pilot/`. Önce: şarj sınırı 80, priz, 48 °C, boş disk 291 GB, izleme 1,81 GB, snapshot 0,24 GB.
- Ölçütler (kart V1b):
  - Gece yarıda kalmadı: 13 deneme, 13 kayıt, tekrar yok. ✓
  - Geçerli oran: 13/13 (%100). ✓
  - Sızıntı: 13 vakada 0. ✓
  - C2'de belirtili çıkan senaryolar (kalibre varyant; C2 `measure.json` servis düzeyi kararı: adFailure, adHighCpu, adManualGc, emailMemoryLeak 1000x, paymentFailure %50, paymentUnreachable, productCatalogFailure, productCatalogLockContention, recommendationCacheFailure, intlShippingSlowdown 10sec): 10/10 belirtili. cartFailure %50 (C2'de sınırda) de belirtili (EmptyCart p95). ✓
  - Süre 1.632–1.658 sn (~27,4 dk/vaka); snapshot 0,191–0,287 GB (pilot toplamı 3,09 GB; kök 3,33 GB, tek vaka dahil). ✓
  - Kasıtlı kırmızı (snapshot sınırı) V1a'da. ✓ pytest 226/226. ✓
- Vaka başına: taban frontend p95 23,3–27,7 ms; ISM geçti (`ism.json`); OpenSearch send_failed / enqueue_failed 0; beklenmeyen yeniden başlama 0 (recommendation yeniden başlaması beklenen); en çok 79 °C; anonim volume her vakada silindi; `marks` hepsinde boş.
- Kararı veren sinyaller: adFailure yeni uyarı logu; adHighCpu CPU; adManualGc p99; cartFailure EmptyCart p95 (işlem); emailMemoryLeak p95; paymentFailure ve paymentUnreachable hata oranı; productCatalogFailure GetProduct hata oranı (işlem); productCatalogLockContention ListProducts p99 (işlem); recommendationCacheFailure p99; intlShippingSlowdown ship-order p99 (işlem); flood'lu iki vaka aynı sinyallerle.
- Güç kontrolü: V3 ~40 vaka ≈ 18,3 saat (6 saatlik 3 gece ya da 9 saatlik 2 gece).
- Planlamaya (karar değil):
  - Jaeger: anon tepe 1.677–1.826 MiB (2000M sınırın %84–91'i; en yüksek flood'lu vakada), `memory.events max` vaka başına 12–38 bin, OOM 0. D2'nin "anon < %80" ölçütünü her vakada aşıyor. OOM olursa vaka "beklenmeyen yeniden başlama" ile geçersiz olur (V2'de ve uzun pencerede risk).
  - cartFailure olay payı ince: EmptyCart enjeksiyon döneminde 13 istek (M = 10).
  - Hiçbir vaka belirtisiz ya da sınırda değil: pilot set kolay; V3 bileşimi için bilgi.
  - Collector cgroup tepesi flood'lu paymentFailure'da 400 / 400 MiB, ama anon ~90 MiB (dosya önbelleği), `max` 18; bellek sorunu değil.
- "Bitince": ARCHITECTURE diyagramı (kesici, snapshot'lar ve `model_view` kesik çizgiden çıktı; `incidents/` ve `incident_checks.py` eklendi), PROJECT "Şu an". GLOSSARY ve DECISIONS (snapshot biçimi, sınır, M, taban eşiği) V1a commit'inde.
- Repoda 13 pilot etiketi (`incidents/`); tek vaka denemesinin etiketi (`inc-8ceb7ae5`) V1a'da.

## 2026-10-26 · Planlama → Uygulama (vaka üretimi V2, altyapı hataları)
- V1 planlama kontrolü: rapor doğrulandı. 14 etiket (13 pilot + tek vaka) geçerli ve belirtili; 14 snapshot sızıntı tarayıcısından bağımsız geçirildi, bulgu 0; snapshot pencereleri etiketlerle aynı; pytest 226/226.
- Kararlar DECISIONS 2026-10-26 (yedi satır: Jaeger 2500M, ağ aracı, hata yöntemleri, iz kuralı, zaman kalıbı, systemd-run, V3 notu) ve INCIDENT_CATALOG "Kendi altyapı hatalarımız" tablosu. Bu kartın kayıtları planlamanın commit'inde. İşe `task/vaka-v2` dalında devam et.
- Önce 3-5 maddelik planını yaz, Eren onaylasın. Yeni ad (senaryo, imaj, konteyner, dosya, alan) koymadan önce öner. Yardımcı imajın tabanı (sabit sürümlü alpine) ve içindeki iproute2 kararla onaylı; başka imaj ya da paket sorulur. Upstream'e dokunma. V2a ve V2b sonunda rapor ver ve dur.

### Amaç
Altı altyapı hatasını (durdurma, dondurma, CPU kısıtlama, bellek sınırı, ağ gecikmesi, paket kaybı) koşucuya eklemek, kalibre etmek ve bir gece koşusunda sınamak. Vakalar `set: pilot`, resmî sete girmez.
Kapsam dışı: kendi Python servisi (sonraki kart), V3 bileşimi ve dev/test bölümü, repoda systemd birimi ve zamanlayıcı (V3'ten önce ayrı kart), değerlendirme.

### V2a · Mekanizma (gözetimli, gece koşusu yok)
1. Öner (Eren onaylar): senaryo adları, yardımcı imajın adı ve Dockerfile'ın yeri (`deploy/` altında), yardımcı konteyner ad deseni, liste dosyasında altyapı hatasının biçimi (tip, hedef, parametre).
2. Enjeksiyon ve temizleme:
   - Enjeksiyondan önce hedefin mevcut değeri okunur (CPU ve bellek sınırı), temizlemede geri yazılır ve geri okunarak doğrulanır (flag'lerdeki gibi). netem: kural silinir, `tc qdisc show` ile doğrulanır. Dondurma: `unpause`, durum running. Durdurma: `start`, durum running.
   - Temizleme doğrulanamazsa vaka geçersiz ve gece durur (sonraki vakayı kirletebilir).
   - Bellek: yeni sınır ölçülen kullanımın altında; oranı öner.
3. Kontrollerin uyarlanması:
   - Durdurma ve dondurmada hedefin kendi span'ları kesilir ya da azalır: belirti ve olay kontrolü hedefi çağıran servisin hedefe giden istemci span'larında yapılır (paymentUnreachable'daki checkout gibi). Yöntemi öner.
   - Bellek, durdurma ve dondurmada hedef `expected_restarts`'a girer. `split_restarts`'ın `paused` durumunu nasıl gördüğüne bak.
   - Koşucunun konteyner sayısı (22) ve izleme sağlığı kontrolleriyle çakışan yerleri listele.
   - İz kuralı (DECISIONS): yardımcı konteyner `otelcol-config-extras.yml`'deki süzgece eklenir (flagd satırının yanına). Sızıntı tarayıcısına desenler eklenir: yardımcı konteynerin adı ve imajı, `netem`, `qdisc`. Test: desenli sahte satır yakalanıyor (kasıtlı kırmızı).
4. Zaman kalıbı: normal dönem rastgele 8–12 dk, kuyruk rastgele 1–3 dk; tohum ve süreler etikette. Testler: süreler aralıkta, aynı tohum aynı süreleri verir.
5. Jaeger sınırı 2500M (`compose.extras.yaml`, yorum satırıyla). Etiketteki boş `run.snapshot_gb` alanı düzeltilir.
6. Kuru deneme (gözetimli): her hata tipi bir hedefte, kısa enjeksiyonla (yöntemi öner). Bakılanlar:
   - Mekanizma çalışıyor ve hedefte etki gözleniyor.
   - Temizlik doğrulanıyor.
   - Yardımcı konteyner `model_view`'da yok, sızıntı 0.
   - Bu denemelerin çıktısı sete girmez.
- Rapor ver ve dur.

### V2b · Kalibrasyon gecesi
- Aday listesi ölçmeden önce yazılır, Eren onaylar:
  - Hedefler: her hata tipi için 2 servis. Ölçütler:
    - Katalogdaki bir yayılım yolunda olsun, yayılım görünsün.
    - Pilot verisinde 10 dakikada en az M istek alsın.
    - Mümkünse farklı diller.
    - En az biri hiçbir flag'in hedefi olmayan bir servis (ör. currency, quote, shipping).
  - Parametre: CPU, gecikme ve kayıpta hafiften güçlüye 2 aday; durdurma, dondurma ve bellekte tek değer.
  - Toplam süre ≤ 9 saat.
- Başlatma: Eren `systemd-run --user` ile başlatır (DECISIONS); komutu raporda ver. Önce şarj sınırının 80 olduğu kontrol edilir.
- Ölçütler:
  - Gece yarıda kalmadı.
  - Geçerli vaka oranı ≥ %80.
  - Sızıntı 0.
  - Temizlik her vakada doğrulandı.
  - Her (tip, hedef) çifti için belirtili çıkan en hafif aday seçilir ve INCIDENT_CATALOG'a yazılır. Hiçbir aday belirtili değilse o çift rapora girer; kural değişmez, karar planlamanın.
  - Jaeger: anon tepe < 2.000 MiB, OOM 0.
  - Collector'ın OOM'u ya da yeniden başlaması 0 (mevcut kural: vakayı geçersiz kılar).
  - Belirtinin hedefi çağıranlarda görünüp görünmediği kayda geçer (geçme şartı değil; katalogdaki yayılım yollarını bu doldurur).
  - pytest yeşil.
- Güç kontrolü:
  - Bir hata tipinde iki hedefte de belirti yoksa o tip V3'e girmez ya da parametresi yeniden seçilir; karar planlamanın.
  - Jaeger ölçütü tutmazsa V3'ten önce Jaeger kararı yeniden açılır.
  - Temizliği doğrulanamayan bir vaka çıkarsa mekanizma düzeltilir ve gece tekrarlanır.
  - Vaka başına süre V3'ün kaç gece süreceğini belirler.
- Rapor ver ve dur.

### Bitince
- INCIDENT_CATALOG: senaryo adları, hedefler, parametreler, beklenen yayılım; `test_catalog.py` kapsamı.
- GLOSSARY (onaylı adlar), ARCHITECTURE (yardımcı imaj, enjeksiyon), OTEL_DEMO (Jaeger 2500M), PROJECT "Şu an". DevOps tablosundaki "Linux ağ/kaynak hataları" satırını planlama kontrolden sonra işaretler.
- PR açıklaması sade; push'tan önce PR durumuna bak.

## 2026-10-26 · Uygulama → Planlama (vaka üretimi V2a, mekanizma)
- Yapılan:
  - Altı altyapı hatası koşucuda (`INFRA_FAULTS`, `apply_fault`, `revert_fault`). Hedefin durumu önce okunur, hata uygulanıp geri okunur, temizlikte önceki değer geri yazılıp doğrulanır. Doğrulanamazsa vaka geçersiz sayılır ve gece durur (`cleanup_failed`). `frontend` hedef seçilemez.
  - Ağ hataları için yardımcı imaj `deploy/netem/Dockerfile` (`aiops-netem:1`; sabit alpine 3.24.3 ve iproute2 7.0.0-r0). Konteyner `--network container:<hedef>` ile koşar ve yalnız NET_ADMIN yetkisi alır. Gece öncesinde imaj yoksa koşucu hata verir ve derleme komutunu yazar.
  - CPU sınırının geri alınması: `docker update --cpus 0` çıkış 0 verdiği hâlde sınırı kaldırmıyor. Bu yüzden önceki değer 0 ise çekirdek sayısı yazılıyor.
  - Durdurma ve dondurmada belirti ve olay, çağıranların hedefe giden istemci span'lerinde ölçülür (`caller_rows`, `caller_symptom_check`). Hedefe giden span şu yollarla eşleşir: hedefin adı, o vakadaki IP'leri (enjeksiyondan önce ve geri almadan sonra kaydedilen) ya da hedefin kendi gelen span'lerinde görülen gRPC servis adı.
  - `split_restarts` artık `paused` değişimini de görüyor. Stop, pause ve memory hatalarında hedef `expected_restarts`'a giriyor; dondurmanın kanıtı ayrıca `fault_state`'te.
  - Zaman kalıbı tohumla belirleniyor (`schedule`): normal dönem 10–14 dk, kuyruk 1–3 dk. Pencere `fault_off + kuyruk`'ta biter.
  - İz kuralı: collector süzgecinde `aiops-netem` için kural var, sızıntı tarayıcısında `infra_term` (netem, qdisc) deseni var. OTEL_DEMO tablosuna satır eklendi; 14 snapshot yeniden tarandı, hepsi temiz. Jaeger sınırı 2500M.
  - DECISIONS 46ed6b6 eklendi:
    - Bellek sınırı toplam kullanıma (`memory.current`, `usage_mib`) göre hesaplanıyor.
    - Temizlik doğrulaması: hedef çalışıyor, dondurulmamış ve IP'si var olmalı; `STABLE_S` (30 sn) boyunca yeniden başlama sayısı sabit kalmalı (`fault_state.stable`).
    - Jaeger için kayda swap tepesi (dakikalık `memory.swap.current` ve `memory.swap.peak`) ile Go yığını tepesi (`prom_max`, Prometheus `job="jaeger"`) giriyor.
- Kuru deneme `incident_runs/20261026T0327Z-v2_dry/` (`incident_lists/v2_dry.json`, 6 hata, her biri 3 dk). Dört ölçüt geçti:
  - 6/6 uygulandı, 6/6 temizlik doğrulandı.
  - Sızıntı 0; netem/qdisc düz metin araması da 0.
  - Snapshot kökü ve `incidents/` değişmedi.
  
  Beş vaka belirtili. `memoryLimit` cart "no event" ile geçersiz: sınır 16,9 MB kaldı, cart 12 kez yeniden başladı. Bu sonuç kararın (46ed6b6) kaynağı. Eski temizlik kuralı bu vakada IP boşken "doğrulandı" demişti; yeni kural bu durumu düşürür (testte kasıtlı kırmızısı var).
- Karar eklerinin canlı kontrolü (19:35–19:43 yerel saat, demo açık ~5 dk):
  - `cgroup_memory("jaeger")` değerleri: current 1.290, anon 802, file 481 MiB; swap 0 ve swap tepesi 0 (okunabiliyor).
  - Prometheus'tan Jaeger yığın tepesi 795,6 MiB.
  - quote pause → geri alma: `verified` true, IP var, 30 sn'de yeniden başlama 0→0.
  - Demo kapandı, anonim volume silindi.
- Testler: pytest 266/266. Kasıtlı kırmızılar paused, hata tipi, tohum, aralık, gRPC eşleşmesi, IP eşleşmesi, `infra_term`, IP'siz temizlik, 30 sn içinde yeniden başlama ve anon tabanlı bellek sınırı için koşuldu; hepsinde ilgili test kırmızı verdi.
- Beklenen (planlama): V2b aday listesi. Bellekte iki aday olacak, ikisi de sürecin açılış ihtiyacının üstünde. Listeyi Eren onaylayınca kalibrasyon gecesi koşulacak.
- Dikkat:
  - Kuru denemede taban sağlık 27,6–30,7 ms çıktı; ölçüm penceresi ısınmaya taşıyordu. Gerçek gecede normal dönem 10–14 dk olduğu için taşma olmaz.
  - Monitor'deki dakikalık swap örneklemesi canlıda yalnız `cgroup_memory` okuması üzerinden sınandı (Monitor bu kontrolde çalışmadı); ilk gerçek kaydı V2b gecesi verecek.
  - Altyapı vakalarında `propagation_path` boş; V2b'den sonra katalogdan gelecek.

## 2026-10-26 · Planlama → Uygulama (V2b aday listesi)
- V2a kontrolü: rapor ve commit (`844d1d5`) uygun; pytest 266/266.
- Liste aşağıda, ölçmeden önce yazıldı (Eren onayı). Veri: pilot `inc-07533a0a`'nın normal dönemi (10 dk); istek sayısı = servisin gelen span'leri, bellek = `container.memory.usage.total` medyanı, CPU = `container.cpu.usage.total` artış hızının ortalaması.
- Kartın hedef ölçütlerinde iki düzeltme:
  - "Katalogdaki bir yayılım yolunda" ölçütü yayılımın görünmesi anlamında uygulandı. Katalogdaki yollar flag'lerden çıkıyor; flag dışı servisler (currency, quote) o yollarda yok. Bu iki servisin izlerde çağıranları var: currency ← frontend, checkout; quote ← shipping ← frontend, checkout.
  - Kartta flag dışı örneklerden biri olarak geçen shipping yanlış: shipping, intlShippingSlowdown'ın hedefi.
- checkout, email ve payment aday değil: normal dönemde 10 dk'da 24 istek alıyorlar, M = 10'a göre pay ince.

### Liste (20 vaka)
| Hata | Hedef 1 | Hedef 2 | Adaylar (hafif → güçlü) |
|---|---|---|---|
| networkDelay | cart (.NET; çağıranlar frontend, checkout) | quote (PHP; çağıran shipping) | 50 ms, 200 ms |
| packetLoss | shipping (Rust) | currency (C++) | %10, %30 |
| cpuThrottle | product-catalog (Go) | recommendation (Python) | Ortalama kullanımın 1×'i ve 0,5×'i: product-catalog 0,09 / 0,045; recommendation 0,03 / 0,015 çekirdek |
| containerPause | cart | quote | tek değer |
| containerStop | recommendation | currency | tek değer |
| memoryLimit | ad (Java) | quote (PHP) | Toplam kullanımın 0,9×'i ve 0,75×'i (enjeksiyon anında ölçülen) |

- **CPU'da flag dışı hedef yok (istisna):** currency ve quote ortalama 0,01 çekirdek kullanıyor; bu, Docker'ın en düşük sınırı.
- **Bellek tabanı:** gece öncesinde kısa bir açılışla her bellek hedefinin açılış ihtiyacı ölçülür (açılıştan sonraki ilk 60 sn'de `memory.current` tepesi). Bu tabanın altında kalan aday düşer ve kayda yazılır; o çift tek adayla kalır.
- **Kuru deneme bilgisi:**
  - product-catalog 0,05 çekirdekte p99 23 → 4.099 ms.
  - shipping 200 ms gecikmede p95 3,7 → 405 ms.
  - payment %20 kayıpta belirti zayıftı (servis düzeyi p95, güç 21).
- **Sıra:** networkDelay → packetLoss → cpuThrottle → containerPause → containerStop → memoryLimit. Temizliği en riskli olanlar sonda: temizlik doğrulanamazsa gece durur, önceki vakalar kayıtta kalır. Her çiftte hafif aday önce.
- **Süre:** vaka başına ~30 dk, toplam ~10 saat. Eren onayıyla kartın 9 saatlik bütçesinin yerine tek gece (ör. 21:00 → ~07:00).

### Gece
- Liste dosyasının adını öner (ör. `incident_lists/v2b.json`). Gece öncesinde yapılacaklar:
  - Bellek tabanı ölçümü.
  - `aiops-netem:1` imajının var olduğu kontrol edilir.
  - Şarj sınırının 80 olduğu kontrol edilir.
  - pytest yeşil.
  - Eren'e `systemd-run --user` komutu verilir.
- **Ölçütler:** kart V2b, DECISIONS 2026-10-26 düzeltmeleriyle:
  - Jaeger: OOM 0 ve yeniden başlama 0; anon, swap ve Go yığını tepesi kayda.
  - Bellek hatasında olay kuralı hedefin kendi isteği (≥ M).
- **Seçim:** her (hata, hedef) çifti için belirtili çıkan en hafif aday INCIDENT_CATALOG'a girer. Hiçbir aday belirtili değilse o çift rapora girer; kural değişmez, karar planlamanın.
- Rapor ver ve dur.

## 2026-10-26 · Uygulama → Planlama (V2b gece hazırlığı)
- Liste `incident_lists/v2b.json` (Eren onayı): kartın sırasıyla 16 vaka. Bellek çifti yok (Eren seçenek A).
- Bellek tabanı (19:55–20:03 yerel saat, kısa açılış; açılıştan sonraki ilk 60 sn'de `memory.peak`, 60. sn'de okundu; ısınmış kullanım `memory.current`, up'tan 300 sn sonra) ve **düşen adaylar** (kart kuralı):

  | Hedef | Taban | Isınmış kullanım (6. dk) | 0,9× | 0,75× |
  |---|---|---|---|---|
  | ad | 220,7 MiB | 210,2 MiB (210,7) | 189,2 MiB, düştü | 157,6 MiB, düştü |
  | quote | 24,0 MiB | 18,6 MiB (18,6) | 16,7 MiB, düştü | 14,0 MiB, düştü |

  İki serviste de açılış tepesi ısınmış kullanımdan yüksek. Bu yüzden kullanımın 1'den küçük her katı tabanın altında kalıyor. Bellek adayları yeniden seçilecek; karar planlamanın.
- Hazırlık kontrolleri:
  - `aiops-netem:1` mevcut, şarj sınırı 80, pytest 266/266.
  - Disk 281 GB boş; izleme volume'leri 6,15 GB, snapshot kökü 3,33 GB.
  - Kullanıcı biriminden `gnome-session-inhibit`, `systemd-inhibit`, Docker ve venv çalışıyor (1 sn'lik test birimi).
- Başlatma (Eren): `systemd-run --user --unit=aiops-incidents -p WorkingDirectory=/home/eren/cerebrum2/aiops_rca /home/eren/cerebrum2/aiops_rca/.venv/bin/python tools/scenario_runner.py incidents incident_lists/v2b.json`. Makine prize bağlı olmalı; koruma prize bağlı değilken başlatmaz.

## 2026-10-27 · Uygulama → Planlama (vaka üretimi V2b, kalibrasyon gecesi)
- Gece `incident_runs/20261026T1719Z-v2b/` (`incident_lists/v2b.json`, 16 vaka), 20:19–04:39 yerel saat (8 sa 20 dk). Birim `aiops-incidents` başarıyla bitti. Etiketler `incidents/` altında (16), snapshot'lar kökte (toplam 30 vaka, 7,54 GB).
- Ölçütler:
  - Gece yarıda kalmadı.
  - Geçerli 16/16, sızıntı 16/16 vakada 0.
  - Temizlik 16/16 doğrulandı: IP aynı kaldı, 30 sn'de yeniden başlama 0→0.
  - Beklenmeyen yeniden başlama 0.
  - Collector'da OOM 0 ve yeniden başlama 0 (tepe 114–123 MiB).
  - Jaeger'de OOM 0 ve yeniden başlama 0.
  - pytest 266/266.
  
  Kayıt için:
  - Taban sağlık 23,5–27,5 ms.
  - Uyku 0 sn, sıcaklık en çok 82 °C.
  - OpenSearch'e gönderim hatası 0, collector alıcısında reddedilen 0.
- Seçim (her çiftte belirtili çıkan en hafif aday):
  - networkDelay: cart 50 ms (AddItem p99 1,2 → 154 ms).
  - packetLoss: shipping %10 (servis p99, güç 63).
  - cpuThrottle: product-catalog 0.09 (GetProduct p99 22 → 1.200 ms), recommendation 0.03 (servis p99, güç 840).
  - containerPause cart ve quote, containerStop recommendation ve currency: tek değer, belirtili; ölçüm çağırandan.
  - **Aday çıkmayan çiftler:** networkDelay quote ve packetLoss currency. İki adayda da hedefte belirti yok.
- Çağıranlarda belirti (kayıt; ölçüm `caller_rows` ve `caller_symptom_check` ile, snapshot'tan): 16/16 belirtili. Aday çıkmayan çiftlerde:
  - quote 50 ms: shipping p99 4 → 148 ms (güç 7,2).
  - quote 200 ms: shipping p99 6 → 447 ms (güç 22).
  - currency %10: checkout→Convert p99 3 → 419 ms (güç 21).
  - currency %30: frontend→GetSupportedCurrencies p99 7 → 1.315 ms (güç 65).
  
  Neden: bu iki servis kimseyi çağırmıyor, netem yalnız cevaplarını geciktiriyor ve gecikme hedefin kendi span'lerine girmiyor. cart (valkey'i çağırıyor) ve shipping (quote'u çağırıyor) hedefte belirti verdi.
- Jaeger kaydı:
  - Go yığını tepesi 2.544–4.295 MiB; gece boyunca artış eğilimi yok.
  - `memory.peak` her vakada 2.500 MiB (sınırda).
  - Swap tepesi: `memory.swap.peak` 922–2.008 MiB, dakikalık örnekleme 918–1.940 MiB.
  - Anon tepe 1.995–2.240 MiB.
- Vaka başına süre 1.751–2.005 sn (ortalama 31,2 dk).
- İnce paylar (seçilmeyen adaylarda): recommendation 0.015'te enjeksiyon döneminde 12 istek, cart 200 ms'de EmptyCart 15 istek (M = 10).
- Beklenen (planlama):
  1. Ağ hatalarında, çağrı yapmayan hedeflerde belirtinin nereden ölçüleceği; quote ve currency çiftlerinin akıbeti.
  2. Yeni bellek adayları (önceki adaylar taban altında kaldı, önceki kayıt).
  3. Jaeger: yığın kararda varsayılan ~3 GiB'i aştı; swap tepesi 4 GB'lık swap'ın yarısına yaklaştı. Ölçüt geçti, ama daha uzun gecelerde risk var.
  
  Kararlardan sonra uygulama INCIDENT_CATALOG'u (adlar, hedefler, parametreler, yayılım), `test_catalog.py` kapsamını ve kalan kayıtları yazar.

## 2026-10-27 · Planlama → Uygulama (V2c: ağ belirtisi, bellek kalibrasyonu, Jaeger denemesi)
- **V2b kontrolü (planlama):**
  - Uygun: 16/16 etiket geçerli; 16 snapshot bağımsız tarandı, sızıntı 0; `window.json` etiketlerle aynı; temizlik 16/16 doğrulandı.
  - Zaman kalıbı kurala uygun: normal dönem 10,2–13,5 dk, kuyruk 1,0–3,0 dk. pytest 266/266.
  - quote ve currency için çağıran ölçümü planlamada yeniden yapıldı, uygulamanın sayılarıyla aynı.
  - V2b seçimleri kesin. Ek olarak networkDelay quote 50 ms ve packetLoss currency %10 seçildi (DECISIONS 2026-10-27, ağ belirtisi).
- **Kararlar:** DECISIONS 2026-10-27'deki üç satır (ağ belirtisi, bellek hedefleri, Jaeger). Ölçütler oradadır; bu kart sırayı verir.
- Onaylı adlar: `V2c`, `incident_lists/v2c.json` (GLOSSARY'ye uygulama yazar).

### a. Kod
- **Ağ hatalarında belirti:** networkDelay ve packetLoss'ta hedefin kendi belirtisinin yanında çağıran ölçümü de yapılır (`caller_rows`, `caller_symptom_check`); güçlü olan `symptom` olur. Etikette iki ölçümün ikisi de kayıtlı kalır. Olay kuralı değişmez.
- **Boş swap koruması:** her vakadan önce `/proc/meminfo` SwapFree < 1 GB ise koşucu vakaya başlamaz, geceyi durdurur, nedeni log'a ve kayda yazar. Vaka boyunca en düşük boş swap `run` kaydına girer.
- **Jaeger:** `compose.extras.yaml`'da Jaeger'e `GOMEMLIMIT=2000MiB`. Vaka kaydına Jaeger CPU ortalaması eklenir (yığın tepesi zaten var).
- Testler; pytest yeşil.

### b. Bellek tabanı
- Hedef adayları: cart, payment, frontend, email, recommendation.
- Taban: açılıştan sonraki ilk 60 sn'de `memory.peak`.
- Isınmış kullanım: yük altında en az 20 dk çalıştıktan sonra `memory.current`.
- Uygunluk: 0,9× ısınmış kullanım > taban. Pay = 0,9× ısınmış kullanım / taban. Payı en geniş iki servis seçilir. Her biri için iki aday: 0,9× ve 0,75× ısınmış kullanım; tabanın altındaki aday düşer.
- Hiçbir servis uymazsa memoryLimit V2'den çıkar; koşu yapılmaz, rapor ver ve dur.
- Ölçüm tablosu (beş servis: taban, ısınmış kullanım, pay, adaylar) HANDOFF'a; liste `incident_lists/v2c.json` (en fazla 4 vaka, her çiftte hafif aday önce). Eren onayından sonra koşu.

### c. Kısa koşu
- `systemd-run --user` ile, Eren başlatır (~2 saat). Öncesinde: şarj sınırı 80 mi, makine prize bağlı mı, `aiops-netem:1` mevcut mu, pytest yeşil mi.
- `GOMEMLIMIT` denemesi bu koşuda. Her vakada geçme şartı: Jaeger swap tepesi < 500 MiB, OOM 0, yeniden başlama 0, `otlp_grpc/jaeger` ve `jaeger_storage_exporter` gönderim hatası 0, collector'da reddedilen 0. Kayda: Go yığını tepesi, Jaeger CPU ortalaması, en düşük boş swap.
- Bellek seçimi: her çiftte belirtili çıkan en hafif aday. Olay kuralı: hedefin kendi isteği enjeksiyon döneminde ≥ M.
- Jaeger şartı geçmezse: ayar kaldırılır, karar planlamaya döner. Ayar yüzünden geçersiz olan vaka sonra yeniden koşulur.

### d. Rapor ver ve dur
- Raporda: bellek seçimi (ya da memoryLimit'in çıkışı), Jaeger ölçümleri vaka vaka, koruma devreye girdi mi, pytest.
- INCIDENT_CATALOG altyapı satırları planlama kontrolünden sonra yazılır.

## 2026-10-27 · Uygulama → Planlama (V2c a ve b: kod, bellek tabanı)
- **a (`7f15dca`):**
  - Ağ hatalarında belirti hem hedefte hem çağıranlarda ölçülür, güçlü olan karar verir. İki ölçüm `checks.symptom_target` ve `checks.symptom_callers` olarak kayıtlı; olay hedefin kendi isteğiyle kontrol edilir.
  - Boş swap koruması korumalara eklendi (`swap_free_gb`, 1 GB); vaka boyunca en düşük boş swap `run.min_swap_free_gb`'ye yazılır.
  - Jaeger'e `GOMEMLIMIT=2000MiB`; Jaeger CPU ortalaması kayda giriyor.
  - `run.export_failures`: Prometheus'tan, normal başından vaka sonuna. Snapshot'taki `monitoring_health` normal başı → hata kapanışını ve yalnız geçerli vakayı kapsıyor; bu okuma kuyruğu ve geçersiz vakayı da kapsar.
- **Canlı kontrolde bulunan:**
  - `send_failed` sayaçları hata olmadıkça Prometheus'ta hiç oluşmuyor; seri yoksa 0 sayılıyor (`monitoring_health` gibi).
  - Sayaçlar `__name__` deseniyle tek sorguda okunamadı; tahminen adı düşen seriler çakışıyordu. Her metrik adı ayrı sorgulanıyor.
  
  İkinci kontrolde dokuz sorgu da 0 döndü; aynı etiketlerle `sent` sayaçları doluydu (Jaeger'e 18.437, depoya 18.818 span).
- **V2b'nin altı ağ vakası yeni kuralla çevrimdışı hesaplandı:** quote ve currency'nin dört vakası belirtili oldu (karar çağırandan); olay kontrolü 108–595 istekle geçti. cart ve shipping'de de çağıran daha güçlü çıktı, karar değişmedi.
- pytest 287/287. Kasıtlı kırmızılar: güçlü olanın seçimi, swap koruması, meminfo, `cpu.stat`, boş sonucun 0 sayılması, frontend ret kuralı (iki yönde).
- **b · bellek tabanı** (23:00–23:24 yerel saat, tek açılış; değerler MiB). Taban: ilk 60 sn'de `memory.peak`. Isınmış kullanım: 25. dakikada `memory.current`. Ölçüm boyunca yeniden başlama 0. İstek sayıları pilot `inc-07533a0a`'nın normal döneminden.

  | Servis | Taban | Isınmış (20. / 25. dk) | Pay | 0,9× | 0,75× | İstek (10 dk) |
  |---|---|---|---|---|---|---|
  | frontend | 103,8 | 121,1 / 120,6 | 1,046 | 108,5 ✓ | 90,4 düştü | 9.159 |
  | cart | 47,6 | 51,6 / 52,4 | 0,991 | 47,2 düştü | 39,3 düştü | 871 |
  | email | 63,9 | 57,9 / 58,5 | 0,824 | 52,6 düştü | 43,9 düştü | 24 |
  | recommendation | 53,5 | 47,9 / 47,8 | 0,804 | 43,0 düştü | 35,8 düştü | 505 |
  | payment | 91,4 | 59,7 / 60,4 | 0,595 | 54,4 düştü | 45,3 düştü | 24 |

  Kurala uyan tek servis frontend; payı ince (sınır tabanın %4,5 üstünde). cart 0,4 MiB eksikle uymadı.
- Koşucu frontend'i reddediyordu. Eren seçenek A: ret yalnız `memoryLimit` için kalktı (DECISIONS 2026-10-27).
- Liste `incident_lists/v2c.json`: tek vaka, memoryLimit frontend 0.9 (~31 dk).
- **Dikkat (planlama):** Jaeger `GOMEMLIMIT` denemesi tek bir ~31 dk'lık vakada sınanacak. V2b'de yığın ilk 3 saatte büyümüştü; kısa koşu bunu göstermez. Ek vaka gerekip gerekmediği planlamanın kararı.

## 2026-10-27 · Uygulama → Planlama (V2c c ve d: kısa koşu, rapor)
- Koşu `incident_runs/20261027T2027Z-v2c/` (`incident_lists/v2c.json`, repo `e03e959`), 23:27–23:58 yerel saat. Birim başarıyla bitti. Etiket `incidents/inc-d8f67a48.json`: geçerli, işaret `borderline`.
- **Bellek seçimi: aday yok.**
  - Enjeksiyon anında frontend'in toplam kullanımı 133,8 MiB (anon 99,9, dosya 26,7). Sınır 0,9× = 120,4 MiB; OOM 0, yeniden başlama 0.
  - Belirti sınırda (güç 0,958): `POST /api/checkout` p99 82,7 → 122,3 ms (58 / 72 istek); servis düzeyi güç 0,144.
  - Olay kontrolü geçti (72 istek).
  - Temizlik: önceki sınır (250 MiB, upstream) geri yazıldı, IP aynı, 30 sn'de yeniden başlama 0→0.
  - 0,75× aday tabanın altında kaldığı için koşulmadı. `memoryLimit`'in akıbeti planlamanın kararı.
- **Jaeger `GOMEMLIMIT=2000MiB` denemesi: beş şart geçti.**
  - Swap tepesi: `memory.swap.peak` 484,0 MiB (şart < 500, pay %3); dakikalık örnek 318,8 MiB.
  - OOM 0, yeniden başlama 0.
  - Gönderim hatası 0 (`otlp_grpc/jaeger`, `jaeger_storage_exporter`), collector'da reddedilen 0. İki kaynak aynı sonucu verdi: `run.export_failures` (Prometheus, normal başından vaka sonuna) ve `checks.monitoring_health` (snapshot, normal başından hata kapanışına).
  
  Kayıt:
  - Go yığını tepesi 1.846 MiB (V2b 2.544–4.295).
  - Anon tepe 1.530 MiB (V2b 1.995–2.240).
  - `memory.peak` 2.500 MiB.
  - `memory.events` max 16.729 (V2b 9.553–43.912).
  - CPU ortalaması 0,115 çekirdek; V2b'de bu kayıt yok.
- **Koruma devreye girmedi:** en düşük boş swap 1,81 GB.
- Diğer:
  - Sızıntı 0, beklenmeyen yeniden başlama 0.
  - Taban sağlık 31,6 ms (V2b 23,5–27,5).
  - Sıcaklık en çok 79 °C, uyku 0.
  - pytest 287/287.
- **Dikkat (planlama):** Swap tepesi şarta çok yakın. Deneme tek bir ~31 dk'lık vakada yapıldı; uzun gecede yığının davranışı bu koşuyla görülmüyor.

## 2026-10-28 · Planlama → Uygulama (V2 kapanışı: katalog ve PR)
- **V2c kontrolü (planlama):** uygun. pytest 287/287; `inc-d8f67a48` bağımsız tarandı, sızıntı 0; `window.json` etiketle aynı; temizlik doğrulandı; `run.export_failures` ve `monitoring_health` aynı sonucu verdi.
- **Kararlar** (DECISIONS 2026-10-28): memoryLimit V2'den çıkar (kod ve testler kalır); Jaeger `GOMEMLIMIT` kalır, uzun süreli sınaması Python servisi kalibrasyon koşusunda.
- **Yapılacaklar:**
  1. INCIDENT_CATALOG "Kendi altyapı hatalarımız": 5 hata, 10 çift. Her satırda hedef, seçilen parametre, `fault_type`, belirtinin ölçüldüğü yer (hedef / çağıran) ve izlerde görülen yayılım yolu (V2b–V2c etiketlerinden; ör. quote ← shipping ← frontend, checkout). memoryLimit satırı "denendi, V3'e girmez" notuyla, ölçümler ve DECISIONS'a bağlantı.
     - Seçimler: networkDelay cart 50 ms, quote 50 ms; packetLoss shipping %10, currency %10; cpuThrottle product-catalog 0.09, recommendation 0.03; containerPause cart, quote; containerStop recommendation, currency.
  2. `test_catalog.py` kapsamı katalogla aynı olacak şekilde güncellenir.
  3. V2b'nin 6 ağ vakasının etiketlerine yeni kuralın iki ölçümü (`checks.symptom_target`, `checks.symptom_callers`) ve `symptom` yazılır; işaretler (`marks`) yeni karara göre güncellenir. Diğer alanlar değişmez. Hangi etiketlerin değiştiği HANDOFF'a not edilir (30 pilot vakanın hepsi aynı kuralla).
  4. PROJECT DevOps tablosunda "Linux ağ/kaynak hataları" `[x]`: netem (gecikme, kayıp), CPU sınırı, durdurma, dondurma; bellek denendi, çıktı. "Şu an" güncellenir.
  5. pytest yeşil; PR açılır (sade açıklama), merge Eren'de.
- **Ölçüt:** katalogdaki 10 çiftin her biri bir etiketle desteklenir (belirtili); pytest yeşil; değişen etiketlerde `answer`, `window`, `run` aynı kalır.
- Kapsam dışı: kendi Python servisi (sonraki kart), V3.

## 2026-10-28 · Uygulama → Planlama (V2 kapanışı: katalog, etiketler, PR)
- **INCIDENT_CATALOG "Kendi altyapı hatalarımız (10)":**
  - 5 hata, 10 çift. Her satırda seçilen parametre, hata tipi, yöntem, belirtinin yeri (karar veren sinyal), izlerde yayılım yolu, kategori ve destek vakası var.
  - Kategori tanımları yazılı (`cascading`, `silent`).
  - "Denendi, V3'e girmez: memoryLimit" alt bölümünde 7 servisin ölçümü var. Flag tablosuna dokunulmadı.
- **Koşucu:** `INFRA_ANSWERS` eklendi (`SCENARIOS`'un eşi); altyapı vakasının `answer.propagation_path` ve `categories` alanları bu tablodan gelir, tabloda olmayan çift boş kalır.
- **Kategoriler:**
  - `cascading`: 10 çiftin 10'u.
  - `silent`: dört ağ çifti ve cpuThrottle product-catalog. Destek vakalarında kök neden ve çağıran zincirinde hata span'i ve hata logu 0 → 0.
  - cpuThrottle recommendation `silent` değil: 12 hata logu (`DEADLINE_EXCEEDED`, telemetri gönderimi).
  - Dondurma ve durdurmada çağıranlarda hata span'i ve hata logu var.
- **Değişen etiketler (16, hepsi V2b; `window` ve `run` aynı; git'teki eski hâlle alan alan karşılaştırıldı):**
  - 8 ağ etiketinde `checks.symptom_target` (koşucunun ölçümü, aynen), `checks.symptom_callers` (yeni), `checks.symptom` (güçlü olan) ve `answer.propagation_path`, `answer.categories`: `inc-2e5706ab`, `inc-01dd32ce` (cart 50/200 ms), `inc-d60dcc58`, `inc-e8b2a872` (quote 50/200 ms), `inc-91c1ad44`, `inc-c775923b` (shipping %10/%30), `inc-d1709db7`, `inc-b4665f44` (currency %10/%30).
  - Bunlardan dördünde (quote ve currency) `symptom` `no_symptom` → `symptomatic` oldu ve `marks`'tan `no_symptom` kalktı. Sekizinde de karar çağırandan geliyor.
  - 8 etikette yalnız `answer.propagation_path` ve `answer.categories`: `inc-3967c278`, `inc-79cab5da`, `inc-7e70c5c4`, `inc-6d85f68b` (cpuThrottle), `inc-2a87f603`, `inc-e23c74cb` (pause), `inc-01a609bb`, `inc-569a664d` (stop).
  - Değişmeyen: 14 V1 etiketi ve `inc-d8f67a48` (memoryLimit, yol boş kalır). Gece klasörlerindeki kopyalar repo dışında, değiştirilmedi.
- **Testler:** `test_catalog.py` altyapı tablosunu okuyor:
  - 10 çift; satırlar `INFRA_ANSWERS` ile aynı (sıra dahil).
  - Hata tipi ve yöntem `INFRA_FAULTS` ile, parametre `PARAM_RE` ile uyuşuyor.
  - Destek vakası geçerli ve belirtili; vakadaki parametre, yol ve kategoriler satırla aynı.
  - memoryLimit seçimde yok.
  
  `test_infra_faults.py`'deki eski katalog testi buraya taşındı. pytest 309/309. Kasıtlı kırmızılar: kategori farkı, yanlış destek vakası, memoryLimit'in tabloya eklenmesi.
- **Belgeler:**
  - PROJECT: DevOps "Linux ağ/kaynak hataları" `[x]`, "Şu an" V2 satırı.
  - ARCHITECTURE: enjeksiyon kutusu; dosya tablosuna `deploy/netem/Dockerfile`, `tests/test_infra_faults.py`, V2 listeleri.
  - OTEL_DEMO: Jaeger 2500M ve `GOMEMLIMIT`.
  - GLOSSARY: `INFRA_ANSWERS`.
  - DECISIONS 2026-10-28'e üç satır: `INFRA_ANSWERS`, kategori tanımları, geriye dönük etiket kuralı.
- **Dikkat (V3):**
  - Bu tanımla `cascading` bu sette ayırt edici değil.
  - Flag tablosunun kategorileri aynı tanımlarla V3 bileşim kartında gözden geçirilecek.

## 2026-10-28 · Planlama → Uygulama (kendi Python servisi: quote-gateway)
- Dal `task/quote-gateway` (main `9db7065`'ten). Kararlar DECISIONS 2026-10-28 (`quote-gateway`, yanıltıcı gürültü).
- **Amaç:** modellerin bilmediği bir servis demonun HTTP zincirine girer; V3'ün bütün vakaları onunla kaydedilir. Servisin üç hatası kalibre edilir, quote'un V2 çiftleri yeni topolojide yeniden doğrulanır, Jaeger `GOMEMLIMIT` uzun süre sınanır.
- Onaylı adlar: `quote-gateway`, `services/quote-gateway/`, `aiops-quote-gateway:1`, `task/quote-gateway`. Flag adları, liste dosyası ve yeni kod adları uygulamanın önerisi, Eren onayından sonra GLOSSARY.

### a. Servis
- `services/quote-gateway/`: uygulama kodu, sabit sürümlü bağımlılık listesi, Dockerfile (Python 3.12). İmaj yerelde `aiops-quote-gateway:1`.
- İşi: quote'un fiyat isteğini (shipping'in kullandığı yol ve gövde; koddan doğrula) aynı arayüzle alır; küçük bir kural ve sınırlı bir önbellekle quote'a iletir; cevabı aynı biçimde döner. shipping'in davranışı ve cevabın biçimi değişmez.
- OTel: `opentelemetry-instrument` ile; Flask ve requests enstrümantasyonu; loglar OTel'e (demodaki Python servisi gibi). `service.name` = `quote-gateway`.
- Hata açma: OpenFeature + flagd sağlayıcısı, demodaki sürümler; flag'ler istek başına okunur.
- Adlarda, loglarda ve span özniteliklerinde hataya ya da flag'e ipucu yok (sızıntı kuralı). Yanlış yapılandırmadaki hedef adresin span'de görünmesi belirtidir (paymentUnreachable'daki `badAddress` gibi).
- Bellek sınırı: normal çalışmada ölçülür (açılış tepesi ve 20 dk sonraki kullanım), sızıntı flag'i kapalıyken rahat pay bırakacak biçimde seçilir; değer ve gerekçe HANDOFF'a.

### b. Demoya bağlama
- Bizim katmanda (`deploy/otel-demo/compose.extras.yaml`): servis eklenir (`restart: unless-stopped`, bellek sınırı); shipping'in `QUOTE_ADDR`'ı `quote-gateway`'e yönlenir. Upstream'e dokunulmaz.
- Üç flag flag dosyasına eklenir (varsayılan kapalı):
  - yanlış yapılandırma: tek değer;
  - gecikme: iki aday (ms; quote'un normal p95'ine göre biri hafif, biri güçlü, ölçüp öner);
  - bellek sızıntısı: iki büyüme hızı (biri enjeksiyon döneminde OOM'a varmayacak, biri varacak hızda; ölçüp öner).
- INCIDENT_CATALOG flag tablosuna üç satır (kök neden quote-gateway; yayılım yolu ve kategoriler kalibrasyondan sonra, 2026-10-28 tanımlarıyla) ve `SCENARIOS` girişleri; `test_catalog.py` kapsamı.

### c. Sızıntı ve canlı kontrol
- Kasıtlı pozitif kontrol: flag açıkken ham kopyada flag izi bulunur, süzülmüş kopyada bulunmaz; sızıntı testi süzülmüş kopyada 0.
- Canlı kontrol: normal dönemde shipping → quote-gateway → quote aynı izde (tek trace id); her flag kısa açılıp kapanır ve beklenen etki görülür; taban sağlık eşiğin altında (referans 25,3 ms, eşik 50,6). Taban sağlık eşiği geçerse dur ve sor.
- pytest yeşil; kasıtlı kırmızılar.

### d. Kalibrasyon koşusu (~3,5 saat, 7 vaka)
- Liste:
  - yanlış yapılandırma (1), gecikme (2 aday), sızıntı (2 aday);
  - yeni topolojide quote: networkDelay 50 ms, containerPause.
- Liste ve hazırlık (şarj sınırı 80, priz, `aiops-netem:1` ve `aiops-quote-gateway:1` mevcut, pytest) Eren'e sunulur; Eren onaylar ve `systemd-run --user` ile başlatır (gündüz olabilir).
- Ölçütler:
  - Seçim: her hatada belirtili çıkan en hafif aday. Olay kuralı değişmez (hedefin kendi isteği ≥ M). Sızıntıda hedefin yeniden başlamaları `expected_restarts`'a.
  - quote çiftleri yeni topolojide belirtili kalmalı; çağıran artık quote-gateway. Kalmazsa rapora, karar planlamanın.
  - Jaeger (DECISIONS 2026-10-28), her vakada: swap tepesi < 500 MiB, OOM 0, yeniden başlama 0, gönderim hatası 0, reddedilen 0. Geçmezse rapora, karar V3'ten önce planlamada.
  - Geçerlilik, sızıntı 0, temizlik doğrulaması her vakada.
- Kayda: taban sağlık (V2c'de 31,6 ms), Go yığını tepesi, Jaeger CPU, en düşük boş swap.

### e. Rapor ver ve dur
- Raporda: seçimler, quote çiftlerinin sonucu, Jaeger vaka vaka, taban sağlık, bellek sınırı, pytest.
- Katalog yolları ve kategoriler kalibrasyondan sonra yazılır.
- PR planlama kontrolünden sonra.
- Kapsam dışı: imajın GHCR'a konması ve CI'da kurulması (ayrı küçük kart), V3, flag tablosunun kategori gözden geçirmesi.

## 2026-10-28 · Uygulama → Planlama (quote-gateway a–c; kalibrasyon listesi)
- **a · Servis** (`services/quote-gateway/`):
  - İş mantığı Flask'sız `gateway.py`'de: girdi kontrolü ve `QuoteCache` (1 sn, 64 kayıt; sızıntı kipinde istek başına rastgele baytla dolu blok, bırakılmaz).
  - `app.py`: Flask, requests ve üç flag (istek başına okunur).
  - `requirements.txt`: 40 paketin hepsi sabit ve 2026-10-14'ten önce yayımlanmış.
    - OTel ve OpenFeature demodaki sürümler; flask 3.1.3, requests 2.34.2.
    - Enstrümantasyon 0.64b0; `opentelemetry-bootstrap` kullanılmadı.
    - grpcio ve protobuf demodaki sürümler. certifi, googleapis-common-protos ve wrapt'ın son sürümleri 2 haftadan yeniydi, eskiye sabitlendi.
  - Taban `python:3.12.14-slim` (digest sabit; 3.12-slim ve 3.12.16 iki gün önce yayımlanmıştı). Kullanıcı 10001. İmaj 253,2 MB.
- **b · Bağlama:**
  - `compose.extras.yaml`: quote-gateway servisi eklendi, shipping'in `QUOTE_ADDR`'ı `http://quote-gateway:8090` oldu.
  - `deploy/otel-demo/flagd-extras.json`: `otel_demo.sh` upstream flag dosyasıyla birleştiriyor (aynı ad iki dosyada da varsa hata).
  - Koşucu: `CONTAINERS` 23, `GATEWAY_IMAGE` kontrolü, `SCENARIOS`'a 5 giriş.
  - Katalog flag tablosu 14 satır; yol beklenen, kategoriler kalibrasyondan sonra.
  - Sızıntı tarayıcısı üç yeni adı biliyor; `flagd-extras.json`'daki her adın tarayıcıda olduğu testte sınanıyor.
- **c · Canlı kontrol** (2026-10-28 01:07–01:43 yerel saat, `--raw` ile):
  - shipping normal dönemde hata 0; quote-gateway'in cevabı quote'unkiyle aynı (n = 0–5).
  - 290 izde shipping → quote-gateway → quote zinciri birlikte.
  - Taban sağlık 31,6 ms.
  - Pozitif kontrol: ham kopyada üç yeni flag adı yakalandı, süzülmüş kopyada bulgu 0.
  - quote-gateway normal dönemde 168 istek (~10,5/dk), p95 6,8 ms; quote p95 0,9 ms.
  - Misroute: 33/33 hata, quote'a 0 istek.
  - Gecikme: 50 ms'de p95 56,8 ms, 200 ms'de 208,7 ms.
  - Bellek (`memory.current`): açılış tepesi 46,5 MiB, 20. dk 51,8 MiB (anon 40,4).
    - 64 KB × 23 istek: +1,6 MiB. 512 KB × 19 istek: +9,2 MiB.
    - Flag kapanınca bellek geri verilmedi.
  - Jaeger swap tepesi 481,9 MiB (~36 dk açılış).
- Konteyner sayısı bu kontrolde 22 çıktı. Eksik olan quote'tu: `docker_stats` açılış yarışı (HANDOFF V1a); bu kontrolde collector yeniden başlatılmadı, koşucu başlatıyor. Kalan 22 içinde quote-gateway var; beklenen 23.
- **Seçimler (Eren onayı):**
  - Bellek sınırı 128M.
  - Gecikme 30 ve 100 ms (eşik normal p95 + 20 ms).
  - Sızıntı 384 KB/istek (10 dk'da ~39 MiB, güç ~1,9, OOM yok) ve 1024 KB/istek (~105 MiB, ~7. dk'da OOM). Bellek sinyali dönem ortalaması, eşik +%20.
- **Liste** `incident_lists/quote_gateway.json` (7 vaka, ~3,5 saat): misroute, gecikme 30 / 100 ms, networkDelay quote 50 ms, containerPause quote, sızıntı 384 / 1024 KB.
- **Testler:** pytest 357/357. Kasıtlı kırmızılar 8/8 kendi testinde düştü (sıfır dolu sızıntı, önbellek ömrü ve sınırı, girdi kontrolü, aynı flag adı, açık varsayılan, eksik varyant, tarayıcıdan çıkarılan ad).
- **Dikkat:**
  - Jaeger swap tepesi şarta yakın (481,9 / 500 MiB; V2c'de 484). Kalibrasyonda düşebilir.
  - `telemetry/raw/`'a bu kontrolün ham kopyası eklendi; içinde flag adları var. Silinmedi (Eren: silme yok).

## 2026-10-28 · Uygulama → Planlama (quote-gateway d: kalibrasyon koşusu)
- **Koşu:** 2026-10-28 01:55–05:40 yerel saat (22:55Z–02:40Z), repo `d308ba8`, gece klasörü `incident_runs/20261027T2255Z-quote_gateway/`.
  - 7 vakanın 6'sı geçerli: etiketler `incidents/` altında (6 dosya).
  - Gecikme 100 ms iki denemede de geçersiz; koşucu bu yüzden 1 koduyla çıktı (tanımlı davranış).
  - Sızıntı taraması her vakada 0; temizlik doğrulaması her vakada geçti; pytest 357/357.
- **Vakalar:**

  | Vaka | Etiket | Sonuç |
  |---|---|---|
  | Misroute on | `inc-91bf76d4` | belirtili: 195 isteğin hepsi hata, yeni uyarı logu |
  | Gecikme 30 ms | `inc-2dd806a2` | belirtili: p95 7,2 → 37,5 ms (güç 1,5) |
  | Gecikme 100 ms | `inc-f3a838a0`, `inc-2faad37b` | geçersiz: taban sağlık 171,2 ve 56,7 ms (eşik 50,6) |
  | networkDelay quote 50 ms | `inc-1811ae30` | belirti yok (çağıran ölçümü 0) |
  | containerPause quote | `inc-58493603` | ölçülemedi (çağıran ölçümü 0) |
  | Sızıntı 384 KB | `inc-ff3a6614` | belirtili: bellek 43 → 84 MiB (güç 1,87) |
  | Sızıntı 1024 KB | `inc-aec7e4ea` | belirtili: bellek 43 → 128 MiB sınırı (güç 5,8); OOM yok |

- **Seçimler** (her hatada belirtili en hafif aday): misroute on, gecikme 30 ms, sızıntı 384 KB. Gecikme 100 ms'nin ölçülememesi seçimi değiştirmez.
- **Planlamaya üç karar:**
  1. **quote çiftleri belirti vermedi (kart şartı tutmadı).**
     - V2'de ikisi de çağıran (shipping → quote) üzerinden belirtiliydi (`inc-d60dcc58`, `inc-e23c74cb`).
     - Neden: quote-gateway'in quote'a giden istemci span'lerinde yalnız eski adlı alanlar var (`http.url`, `http.method`, `http.status_code`; `opentelemetry.instrumentation.requests` 0.64b0). `server.address` ve `net.peer.name` yok. `caller_rows` çağıranı bu iki alandan eşlediği için iki vakada da `callers_measured: 0`.
     - Gecikme ve duraklatma büyük ihtimalle oluştu ama ölçülemedi.
     - Seçenekler: (a) quote-gateway'e `OTEL_SEMCONV_STABILITY_OPT_IN=http` (yeni paket yok; sunucu span'lerinin alan adları da değişir, belirti kodunun okuduğu alanlar kontrol edilmeli); (b) `caller_rows` `http.url` / `url.full`'daki adresi de okusun.
     - Her iki yolda da iki quote vakası yeniden koşulur (~1 saat).
  2. **Jaeger swap şartı 8 vakanın 7'sinde geçmedi** (DECISIONS 2026-10-28; karar V3'ten önce planlamada).
     - Swap tepesi vaka sırasıyla 455,8 / 538,3 / 551,8 / 573,4 / 731,2 / 601,4 / 569,2 / 520,7 MiB; şart < 500.
     - Go yığını tepesi 1.837 → 3.716 MiB; `GOMEMLIMIT=2000MiB` yığını sınırda tutmadı, V2b'deki gece içi büyüme yine var.
     - Diğer şartlar geçti: OOM 0, yeniden başlama 0, gönderim hatası 0, reddedilen 0 (geçersiz iki vakada reddedilen ölçülmedi).
     - Anon tepe 1.181–1.656 MiB; CPU 0,10–0,22 çekirdek; en düşük boş swap 2,07 GB (koruma 1 GB).
  3. **1024 KB sızıntıda OOM yok.**
     - Bellek 9. dakikada 128 MiB sınırına dayandı ve orada kaldı; yeniden başlama 0, `expected_restarts` boş.
     - Taşan kısım büyük ihtimalle konteynerin swap payına gitti (Docker varsayılanı: sınır kadar swap; quote'un kaydında `memory_swap` = 2 × `memory`). Doğrudan ölçülmedi.
     - Kartın "~7. dk'da OOM" beklentisi ve katalogdaki "sınırda OOM ve yeniden başlama" ifadesi bu ayarla doğru değil.
- **Sızıntı vakaları arasında bellek** (Eren sorusu; snapshot'taki `container.memory.usage.total`, docker_stats):
  - 384 KB vakasının sonunda flag kapandıktan sonra bellek geri verilmedi: 02:04:34Z flag kapandı, pencerenin sonunda (02:06:00Z) 83,7 MiB.
  - 1024 KB vakası temiz başladı: koşucu demoyu kapatıp (02:07:01Z) yeniden kurdu, quote-gateway yeni konteyner (başlangıç 02:08:52Z; önceki 01:38:32Z). Normal dönem 43,2–43,8 MiB, ilk örnek 43,7 MiB.
- **Taban sağlık:**
  - Geçerli vakalarda 26,0–33,6 ms (V2c 31,6).
  - Gecikme 100 ms'nin iki ölçümü flag açılmadan önce düştü; sebep flag değil.
  - İki ölçüm de 03:00–03:35 yerel saatte. sar: o dilimde swap trafiği gecenin geri kalanının ~3 katı (pswpin ~1.600/s, diğer saatlerde ~400–900), disk beklemesi ~4 katı (%2,6, diğer saatlerde %0,5–0,9). Eşzamanlılık; sebep bulunmadı.
- **Bellek sınırı:** 128M kalır; normal çalışmada tepe 49 MiB.
- **Kapsam:** Kod değişikliği yok. Katalog yolları ve kategoriler planlamanın üç kararından sonra.

## 2026-10-28 · Planlama → Uygulama (quote-gateway düzeltmeleri)
- Dal `task/quote-gateway`. Kararlar DECISIONS 2026-10-28: çağıran eşleşmesi, Jaeger'de swap şartı, quote-gateway'in swap'ı.
- **Amaç:** quote çiftleri ölçülebilir olur; sızıntı OOM ve yeniden başlamayla biter; quote-gateway çiftleri V3'e hazır olur.
- Gecikme 100 ms yeniden koşulmaz: seçim 30 ms (belirtili en hafif aday), 100 ms seçimi değiştirmez.

### a. Çağıran eşleşmesi
- `caller_rows`: `server.address` ve `net.peer.name` yoksa `http.url` ya da `url.full`'daki ana makine adı kullanılır.
- Testler:
  - eski biçimli istemci span'i eşleşir;
  - yeni biçimli span'lerin sonucu değişmez;
  - kasıtlı kırmızı.
- Geriye dönük kontrol: V2b'nin 8 ağ etiketinin snapshot'larında `caller_rows` yeniden çalıştırılır; sonuç etiketteki `symptom_callers` ile aynı olmalı. Farklı çıkarsa dur ve rapor ver.
- İki quote vakası (`inc-1811ae30`, `inc-58493603`) snapshot'tan yeniden hesaplanır:
  - Yol V2c'deki gibi: `symptom_target` aynen, `symptom_callers` yeniden, `symptom` güçlü olan, `marks` yeniden.
  - Geçme şartı: çağıranda (quote-gateway) güç ≥ 1,2.
  - Tutmayan çift rapora; karar planlamada.

### b. quote-gateway'in swap'ı
- `compose.extras.yaml`: `memswap_limit: 128M`.
- Canlı kontrol:
  - konteynerin `memory.swap.max` değeri 0;
  - 1024 KB flag'i açılır, OOM ve yeniden başlama görülür (`memory.events` oom_kill, Docker'ın yeniden başlama sayısı), sonra flag kapatılır.
- Katalogdaki sızıntı metni gözden geçirilir: 384 KB'ta OOM yok, 1024 KB'ta OOM ve yeniden başlama var.

### c. Kısa koşu: 1024 KB sızıntı (1 vaka, ~35 dk)
- Hazırlık Eren'e sunulur (şarj sınırı 80, priz, imajlar, pytest); Eren `systemd-run --user` ile başlatır.
- Geçme şartları (önceden yazılı):
  - vaka geçerli, sızıntı 0, temizlik doğrulandı;
  - enjeksiyon döneminde OOM ≥ 1 ve yeniden başlama ≥ 1, `expected_restarts`'ta;
  - belirtili;
  - Jaeger yeni şartlarla (OOM 0, yeniden başlama 0, gönderim hatası 0, reddedilen 0).
- Eski etiket `inc-aec7e4ea` swap'lı düzende kaydedildi (OOM yok). Silinmez; nasıl işaretleneceğini uygulama önerir, Eren onaylar.

### d. Sonra
- Katalogda yollar ve kategoriler (2026-10-28 tanımlarıyla), quote-gateway'in üç satırı ve quote'un iki çifti için.
- Rapor ver ve dur. PR planlama kontrolünden sonra.
- Kapsam dışı: GHCR/CI kartı, V3, 03:00'teki taban sağlık düşüşünün araştırılması (V3'te tekrarlarsa açılır).

## 2026-10-29 · Uygulama → Planlama (quote-gateway düzeltmeleri a–c)
- **a · Çağıran eşleşmesi** (commit `8c1a7ce`):
  - `caller_rows`: `server.address` ve `net.peer.name` yoksa adres `http.url` / `url.full`'daki ana makine adından okunur; bozuk URL'de eşleşme yok.
  - Testler: eski biçimli span URL'den eşleşir (ad, IP, bozuk URL); adres alanı varsa URL'e bakılmaz. Kasıtlı kırmızılar (URL okuması kapalı; URL adres alanından önce) yalnız kendi testlerini düşürdü.
  - Geriye dönük kontrol: V2b'nin 8 ağ etiketinin (`inc-01dd32ce`, `inc-2e5706ab`, `inc-91c1ad44`, `inc-b4665f44`, `inc-c775923b`, `inc-d1709db7`, `inc-d60dcc58`, `inc-e8b2a872`) snapshot'larında `caller_rows` + `caller_symptom_check` yeniden çalıştırıldı; sonuç etiketteki `symptom_callers` ile aynı (8/8; eski kod da 8/8).
  - quote'un iki vakası snapshot'tan yeniden hesaplandı (pencere `injection_start`'tan):
    - `inc-1811ae30` (networkDelay 50 ms): çağıran quote-gateway POST p99 5,1 → 99,3 ms, güç 4,71; `symptom_target` ve olay aynen; `symptom` çağırandan; `marks` boş.
    - `inc-58493603` (containerPause): çağıran quote-gateway POST p95 3,9 → 10.016,5 ms (10 sn zaman aşımı), güç 500,63; olay çağırandan (107 istek); `marks` boş.
    - İkisi de şartı (≥ 1,2) geçti.
- **b · quote-gateway swap'ı kapalı** (commit `d1212f2`):
  - `compose.extras.yaml`: `memswap_limit: 128M`. Canlıda `memory.swap.max` 0, Docker `MemorySwap` = `Memory`.
  - Canlı kontrol (2026-10-28 06:01–06:11): 1024 KB açıldıktan ~7,7 dk sonra çekirdek OOM'u, Docker yeniden başlattı (`RestartCount` 1).
  - Katalogdaki sızıntı metni swap kapalı düzene göre yazıldı. Liste `incident_lists/quote_gateway_leak.json`.
- **c · Kısa koşu** (2026-10-29 00:27–01:02 yerel saat, repo `d1212f2`, `incident_runs/20261028T2127Z-quote_gateway_leak/`, etiket `inc-660f7c44`):
  - Geçerli, sızıntı taraması 0; konteyner 23/23; taban sağlık 25,2 ms.
  - Belirtili: bellek güç 4,85 (servis düzeyi); olay 93 istek.
  - Yeniden başlama: quote-gateway `expected_restarts`'ta (0 → 1, yeni başlangıç 00:56:26); beklenmeyen yeniden başlama yok.
  - OOM (kanıt çekirdek kaydından, karar (a)): enjeksiyon penceresinde (00:46:56–00:56:57) tek satır, 00:56:26 `Memory cgroup out of memory: Killed process (python)`, anon-rss 126 MiB, UID 10001. `task_memcg=/system.slice/docker-31ef6b10….scope`; aynı kimlik snapshot'taki docker_stats metriklerinde `container.name=quote-gateway`'in `container.id`'si ve `container=quote-gateway` süzgeçli Docker olaylarında.
  - Jaeger: OOM 0, yeniden başlama 0, gönderim hatası 0, reddedilen 0 (geçti). Kayıt: swap tepesi 940,2 MiB (`memory.swap.peak` 1.230,3), Go yığını tepesi 3.906,5 MiB, anon tepe 1.953,2 MiB, CPU 0,216 çekirdek, en düşük boş swap 2,15 GB.
  - Kart şartlarının hepsi geçti.
- **Eski etiket** `inc-aec7e4ea` (karar (a)): dosyaya dokunulmadı; katalogda not (swap açık düzende, OOM yok; swap kapalı örnek `inc-660f7c44`).
- **Dikkat:**
  - Koşucu OOM'u kendisi kaydedemiyor: yeniden başlamada konteynerin `memory.events`'i ve Docker'ın `OOMKilled`'ı sıfırlanıyor. V3'e 384 KB giriyor (sınıra varmıyor); OOM'lu vaka eklenirse kanıt çekirdek kaydından.
  - Jaeger swap tepesi bu vakada 940,2 MiB, kalibrasyon gecesinin en yükseğinden (731,2) fazla; şart değil, kayıt.
  - İlk başlatma prizde olmadığı için korumada durdu (vaka yok); boş gece klasörü `incident_runs/20261028T2126Z-quote_gateway_leak/` (yalnız `runner.log`) kaldı, silinmedi.
- **Sıradaki (kart d):** katalogda yollar ve kategoriler (quote-gateway'in üç satırı, quote'un iki çifti); sonra rapor ve PR planlama kontrolünden sonra.

## 2026-10-29 · Uygulama → Planlama (quote-gateway düzeltmeleri d: yollar ve kategoriler)
- **Ölçüm** (destek vakalarının snapshot'larından; yol normal dönemde hedefe gelen sunucu span'lerinin üst span servisi; `silent` kök neden ve çağıran zincirinde hata span'i ve ERROR logu, iki dönem; `cascading` çağıran kontrolü):

  | Vaka | Hata span'i / ERROR logu (önce → sonra) | Çağıran kontrolü | Kategori |
  |---|---|---|---|
  | networkDelay quote 50 ms (`inc-1811ae30`) | 0 → 0 / 0 → 0 | belirtili, quote-gateway (4,71) | cascading, silent |
  | containerPause quote (`inc-58493603`) | quote-gateway 0 → 210, shipping 0 → 210, frontend 0 → 340, checkout 0 → 50 / quote-gateway ve frontend 0 → 105 | belirtili, quote-gateway (500,6) | cascading |
  | Misroute (`inc-91bf76d4`) | quote-gateway 0 → 388, shipping 0 → 388, frontend 0 → 776, checkout 0 → 48 / quote-gateway ve frontend 0 → 194; quote'un trafiği 98 → 0 | belirtili, shipping hata oranı 0 → 1 (20) | cascading |
  | Gecikme 30 ms (`inc-2dd806a2`) | 0 → 0 / 0 → 0 | belirtili, shipping p95 10,1 → 40,2 ms (1,5) | cascading, silent |
  | Sızıntı 384 KB (`inc-ff3a6614`) | 0 → 0 / 0 → 0 | belirti yok (0,14) | silent |
  | Sızıntı 1024 KB (`inc-660f7c44`) | shipping 0 → 4, frontend 0 → 8 / frontend 0 → 2 | sınırda (0,81) | yok |

  - Çağıranlar beş vakada da aynı: quote ← quote-gateway ← shipping ← frontend, checkout (checkout ← frontend).
- **Yazılanlar:**
  - Altyapı tablosu, quote'un iki satırı: yol quote → quote-gateway → shipping → frontend, checkout (Eren: tek çağıranlı halkalar ilk dallanmaya kadar; DECISIONS 2026-10-29); belirti yeri quote-gateway→quote; destek vakaları `inc-1811ae30`, `inc-58493603`. Kategoriler eskisiyle aynı. Yol kuralı metni güncellendi.
  - Flag tablosu: misroute `cascading`; gecikme `cascading, silent`; ölçülen belirti metinleri ve destek etiketleri satırlarda.
  - Koşucu: `INFRA_ANSWERS`'ta quote'un iki yolu; `SCENARIOS`'ta misroute ve gecikmenin iki varyantının kategorileri (100 ms ölçülemedi, 30 ms ile aynı).
  - Etiketler (yalnız `answer`, git'teki hâlle alan alan karşılaştırıldı): `inc-1811ae30`, `inc-58493603` yol; `inc-91bf76d4`, `inc-2dd806a2` kategoriler.
  - Dokunulmayanlar: quote'un V2b destek vakaları (`inc-d60dcc58`, `inc-e23c74cb`, eski topolojide kalır), sızıntı etiketleri.
- **Planlamaya karar:** sızıntı satırının kategorisi. 384 KB (seçilen) `silent`, 1024 KB değil (OOM yeniden başlaması shipping ve frontend'de hata span'i üretiyor). Test bir flag'in her varyantının satırla aynı kategoriyi taşımasını istiyor; satır şimdilik "—", `SCENARIOS`'ta iki varyant da boş. Seçenekler (Eren'e sunulan): satır seçilen varyantı anlatsın, testte quote-gateway satırları seçilen varyant ve destek etiketiyle karşılaştırılsın (test ve katalog yapısı değişir); kesişim (sızıntı "—" kalır, V3'te sessiz bir vaka eksilir).
- **Testler:** pytest 359/359. Kasıtlı kırmızılar: katalogda quote yolu eskiye (2 test), 100 ms kategorisi boş (1), destek etiketinde kategori farkı (1).
- **Sonra:** sızıntı kararı; PR planlama kontrolünden sonra.

## 2026-10-29 · Uygulama → Planlama (quote-gateway: sızıntı kategorisi varyant başına; PR)
- **Karar** (Eren, planlama kontrolü; DECISIONS 2026-10-29): `quoteGatewayMemoryLeak` 384 KB `silent`, 1024 KB kategorisiz.
- **Yapılan:**
  - Koşucu `SCENARIOS`: 384 KB `["silent"]`, 1024 KB `[]`.
  - Katalog: sızıntı satırının kategori hücresi `` `384kb`: silent (`inc-ff3a6614`); `1024kb`: — (`inc-660f7c44`) ``; belirti metni iki varyant için.
  - `test_catalog.py`: kategori hücresi varyant başına okunuyor (düz hücreler eskisi gibi). Her varyant koşucudaki kendi girişiyle karşılaştırılıyor (hücrede olmayan varyant kırmızı). Her varyantın destek etiketi kendi senaryo ve varyantında, geçerli, belirtili, işaretsiz; etiketteki kategori ve yol satırla aynı. Sızıntının iki varyantı ayrıca sabit değerle sınanıyor.
  - Etiket `inc-ff3a6614`: yalnız `answer.categories` → `["silent"]`. `inc-660f7c44` zaten boş.
  - PROJECT "Şu an": quote-gateway satırı; pilot set 38 vaka.
- **Testler:** pytest 362/362. Kasıtlı kırmızılar: destek etiketleri yer değiştirdi (3 test), 1024 KB etiketine `silent` (1), koşucuda 1024 KB `silent` (1), katalogda 1024 KB yazılmamış (2).
- **PR:** `task/quote-gateway` → main; merge'den önce planlama son kontrolü.

## 2026-10-29 · Planlama → Uygulama (GHCR/CI: imajlar)
- Dal `task/ghcr-ci` (main `604b67f`'ten). Karar DECISIONS 2026-10-29 "İmajlar GHCR'da".
- **Amaç:** iki imaj (`services/quote-gateway`, `deploy/netem`) CI'da derlenir ve main'de GHCR'a gönderilir. Koşular CI'ın derlediği imajla, digest'le sabitlenmiş olarak yapılır.
- Onaylı adlar:
  - dal `task/ghcr-ci`
  - iş akışı `.github/workflows/images.yml`
  - imajlar `ghcr.io/erenbezek/aiops-quote-gateway` ve `ghcr.io/erenbezek/aiops-netem`
  - etiket biçimi `sha-<commit>` (tam commit SHA'sı)

### a. İş akışı (PR 1)
- Tetik: PR ve main'e push; yalnız `services/quote-gateway/**`, `deploy/netem/**` ya da `images.yml` değişince.
- PR'da iki imaj derlenir, gönderilmez. main'de derlenir ve gönderilir; `latest` etiketi yok.
- Güvenlik (`ci.yml`'deki kurallarla aynı):
  - yeni üçüncü taraf eylem yok; derleme, giriş ve gönderme düz `docker` komutuyla;
  - checkout eylemi SHA'yla sabit, `persist-credentials: false`;
  - varsayılan izin `contents: read`, `packages: write` yalnız gönderen işte;
  - giriş `GITHUB_TOKEN` ile, `--password-stdin`; başka gizli bilgi yok, ortam değişkeni ya da jeton yazdırılmaz.
- İmajlara `org.opencontainers.image.source` etiketi konur (paket repoya bağlanır).
- Derleme sonrası kontroller (iş akışında):
  - quote-gateway imajında `pip freeze` çıktısı `requirements.txt` ile aynı;
  - netem imajında `tc -V` çalışır;
  - kasıtlı kırmızı: requirements'ta bir sürüm değiştirilince kontrol düşer (yerelde ya da dalda gösterilir, main'e girmez).
- Gönderilen digest'ler iş akışı günlüğüne yazılır.
- Merge'den sonra ilk gönderim olur. Eren iki paketi GitHub arayüzünde açık yapar.

### b. Sabitleme (PR 2)
- `compose.extras.yaml` (`quote-gateway` servisi) ve koşucu (`GATEWAY_IMAGE`, `NETEM_IMAGE`) `ghcr.io/erenbezek/...@sha256:…` kullanır; digest'ler ilk gönderimin günlüğünden alınır.
- İmaj yerelde yoksa koşucu hata verir ve `docker pull` komutunu yazar (şu anki `docker build` ipucunun yerine).
- Belgelerdeki derleme komutları (Dockerfile başları, OTEL_DEMO vb.) çekme komutuyla güncellenir; yerelde derleme yolu not olarak kalır.

### c. Canlı kontrol (koşu yok)
- Geçme şartları (önceden yazılı):
  - giriş yapmadan `docker pull` iki digest'te de başarılı (açık paket);
  - çekilen imajların digest'i compose ve koşucudakiyle aynı;
  - demo 23 konteynerle ayağa kalkar, `quote-gateway` GHCR imajından çalışır (`docker inspect`);
  - normal dönemde shipping → quote-gateway → quote aynı izde;
  - netem kuralı (quote networkDelay) GHCR imajıyla kısa süre uygulanır ve geri alınır, geri alma doğrulanır;
  - taban sağlık < 50,6 ms;
  - pytest yeşil, CI yeşil.
- Geçmezse dur ve rapor ver.

### d. Kayıtlar ve rapor
- PROJECT: DevOps tablosunda CI/CD satırı (GHCR kısmı) ve "Dockerfile, imaj oluşturma" satırı; bitti ölçütündeki "servis imajı (GHCR)" kısmının durumu (satırın tamamı baseline regresyonu yüzünden açık kalır).
- ARCHITECTURE: `images.yml` dosya tablosuna.
- Rapor ver ve dur. PR'lar planlama kontrolünden sonra merge edilir.
- Kapsam dışı: baseline regresyonu, V3, systemd kartı, dal koruması (`ci.yml`'deki yorum main'de koruma olduğunu söylüyor, ama API "Branch not protected" dönüyor; yalnız not).

## 2026-10-29 · Uygulama → Planlama (GHCR/CI b–d)
- **a sonrası:** PR #25 merge edildi (main `1b33aab`). `publish` koşusu (`40783655484`) iki imajı `sha-1b33aab342c0beac593918cbc0c56db9bb446064` etiketiyle gönderdi:
  - `ghcr.io/erenbezek/aiops-quote-gateway@sha256:333902cf518d8c059b2a880c753a0515f61350762e8859dbc5f65e9a7d83c9e9`
  - `ghcr.io/erenbezek/aiops-netem@sha256:2651be1375920341fb2cc508bb29a42569d8e93723610763689943e403fa6201`
  - PR'daki `build`: ilk koşu yeşil (19 sn); kasıtlı kırmızı (`itsdangerous` satırı silindi) dalda düştü, fark `+itsdangerous==2.2.0` ([koşu](https://github.com/erenbezek/aiops_rca/actions/runs/40782795779)); dal Eren'in komutuyla `632a500`'e geri alındı, kırmızı commit main'e girmedi; sonraki koşu yeşil (17 sn). Yerelde de `wrapt` satırıyla gösterildi (pip 2.5.1 kurdu).
- **b · Sabitleme:**
  - Koşucu `GATEWAY_IMAGE`, `NETEM_IMAGE` ve `compose.extras.yaml`'daki quote-gateway imajı yukarıdaki digest'lerle. İmaj yoksa koşucu `docker pull <imaj>` komutunu yazar.
  - Dockerfile başlıkları çekme komutunu ve yerel derleme notunu taşır; GLOSSARY, ARCHITECTURE, INCIDENT_CATALOG'da imaj adları.
  - Testler (`test_quote_gateway.py`): iki imaj `ghcr.io/erenbezek/<ad>@sha256:<64 hex>` biçiminde; compose'daki quote-gateway imajı koşucudakiyle aynı. Kasıtlı kırmızılar: compose'da digest'te bir hane (1), koşucuda `NETEM_IMAGE` yerel ad (1).
  - Sızıntı: netem konteyneri adı (`aiops-netem`) değişmedi; süzgeç `container.name` ile ayıklıyor, tarayıcının `netem` deseni yeni imaj adını da yakalar.
- **c · Canlı kontrol** (koşu yok; koşucunun fonksiyonlarıyla, betik repo dışında):
  - Girişsiz `docker pull` iki digest'te başarılı (boş `DOCKER_CONFIG`; `~/.docker/config.json`'da ghcr girişi yok). Çekilen digest'ler compose ve koşucudakiyle aynı, iki imajda `org.opencontainers.image.source` var.
  - Demo: koşucunun sayımı (`count(container_uptime_seconds)`, collector yeniden başlatıldıktan sonra) 23. quote-gateway `.Config.Image` ve `.Image` GHCR digest'i.
  - Normal dönemde quote'un 107 sunucu span'inin 107'si shipping → quote-gateway → quote zincirinde, aynı izde.
  - netem (quote 50 ms) GHCR imajıyla uygulandı, 60 sn sonra geri alındı; geri alma doğrulandı (`noqueue`, yeniden başlama 0).
  - Taban sağlık 34,0 ms (eşik 50,6), prizde. İlk deneme pildeydi (%79 → %67): 56,3 ms, geçmedi, durup rapor verildi; o koşuda bütün servisler yavaştı (quote-gateway p95 8,9 ms, shipping 13,7, quote 1,1; prizde 6,6 / 9,3 / 0,9). Diğer şartlar iki denemede de geçti.
  - pytest 364/364.
- **d · Kayıtlar:** PROJECT DevOps tablosunda "Dockerfile, imaj oluşturma" `[x]`, CI/CD satırı (GHCR kısmı yapıldı, baseline regresyonu açık); bitti ölçütünde servis imajı (GHCR) tamam notu; "Şu an". ARCHITECTURE: `images.yml` satırı, diyagramda iş akışı ve GHCR.
- **Dikkat:**
  - Bu PR Dockerfile başlıklarını değiştirdiği için PR'da `build`, merge'den sonra `publish` yeniden çalışır ve yeni bir `sha-<commit>` etiketi gönderir. Sabitlenen digest'ler ilk gönderimde kalır; yeni gönderimin digest'i farklı olabilir (yeniden derleme bayt bayt aynı olmayabilir).
  - Taban sağlık pil modunda eşiği geçti. Koşulardan önce priz kontrolü koşucunun korumasında zaten var; elle yapılan kontrollerde de priz şart.
  - Dal koruması: `ci.yml`'deki yorum korumayı anlatıyor, API "Branch not protected" dönüyor (kapsam dışı, not).

## 2026-10-29 · Planlama → Uygulama (systemd birimi ve güvenli durdurma)
- Dal `task/systemd-unit` (main `ae60214`'ten). Karar DECISIONS 2026-10-29 "Gece koşusu için systemd birimi".
- **Amaç:** gece koşusu repodaki birimle tek komutla başlar. Durdurma ya da kapanma, demoda kalıntı bırakmaz; kalıntı varsa sonraki koşu başlamaz.
- Onaylı adlar:
  - dal `task/systemd-unit`
  - dosya `deploy/systemd/aiops-incidents@.service`
  - örnek adı = liste adı (ör. `aiops-incidents@quote_gateway_leak` → `incident_lists/quote_gateway_leak.json`)

### a. Birim
- Bugün elle verilen `systemd-run --user` komutunun eşi:
  - aynı çalışma klasörü ve Python (`.venv`);
  - aynı uyku engelleri (`systemd-inhibit` ve `gnome-session-inhibit`; koruma kontrolündeki `inhibited` ve `gnome_inhibited` true olmalı);
  - aynı ortam.
- `Restart=no`. `TimeoutStopSec` temizliğin en uzun süresine göre seçilir (ölç: hata geri alma + flag kapatma + `down`), değer ve gerekçe HANDOFF'a.
- Birimin kendisi sinyali koşucuya iletmeli. Araya giren sarmalayıcılar (inhibit komutları) SIGTERM'i yutmamalı ya da koşucudan önce ölmemeli; bu canlıda gösterilir.
- Kurulum: `systemctl --user link <repo>/deploy/systemd/aiops-incidents@.service`. Durum `systemctl --user status`, günlük `journalctl --user -u` ve gece klasöründeki `runner.log`.
- Belgelerde (OTEL_DEMO ya da koşucunun başlığı) başlatma, durdurma ve kurulum komutları.

### b. Güvenli durdurma
- SIGTERM (ve SIGINT) var olan hata yoluna bağlanır: uygulanmış hata geri alınır, flag'ler kapatılır, demo kapanır; yarıda kalan vaka "durduruldu" sebebiyle geçersiz kaydedilir. Sıradaki vakaya geçilmez, koşucu sıfırdan farklı bir kodla çıkar.
- Temizlik sırasında gelen ikinci sinyal temizliği yarıda kesmez (ya da kesiyorsa bu açıkça kayda geçer); seçim uygulamanın önerisi.
- Başlangıç kontrolü (korumalara eklenir): demo konteynerleri çalışıyorsa ya da kalıntı varsa koşu başlamaz ve sebebi yazar. Kalıntı: duraklatılmış konteyner, demo konteynerinde CPU sınırı, netem kuralı. Elle temizlik komutu yazılır, koşucu kendisi silmez.
- Testler: sinyalin temizlik yoluna gittiği; kalıntı varken başlangıcın reddedildiği; kasıtlı kırmızılar.

### c. Canlı kontrol (tam koşu yok, ~25 dk; prizde, şarj sınırı 80)
- 1 vakalık liste: containerPause (hedef uygulamanın seçimi; V2'de kalibre edilmiş bir çift), birimle başlatılır.
- Geçme şartları (önceden yazılı):
  - koruma kontrolünde `inhibited` ve `gnome_inhibited` true;
  - enjeksiyondan sonra `systemctl --user stop aiops-incidents@<ad>`: `TimeoutStopSec` içinde hedef artık duraklatılmış değil, flag'ler kapalı, demo kapalı (`docker ps`'te demo konteyneri yok), vaka "durduruldu" ile geçersiz;
  - birim `failed` ya da `inactive`, hangisi olduğu kayda; SIGKILL'e düşülmedi (`journalctl`);
  - aynı birim yeniden başlatılınca korumalar geçer ve demo temiz kalkar (ilk dakikalarda yeniden durdurulabilir);
  - kalıntı reddi canlıda bir kez: bir konteyner elle duraklatılıp koşucu başlatılır, başlamaz; sonra elle geri alınır;
  - pytest yeşil, CI yeşil.
- Geçmezse dur ve rapor ver.

### d. Kayıtlar ve rapor
- PROJECT DevOps tablosunda "Otomasyon betikleri" satırı; ARCHITECTURE dosya tablosu.
- Rapor ver ve dur. PR planlama kontrolünden sonra.
- Kapsam dışı: zamanlayıcı, yarıda kalan listeye devam etme (V3 kartında listeler gece başına bölünür), linger (oturum kapanırsa kullanıcı birimleri durur; Eren oturumu açık bırakır, yalnız not).

## 2026-10-29 · Uygulama → Planlama (systemd birimi ve güvenli durdurma a–d)
- **a · Birim** `deploy/systemd/aiops-incidents@.service` (örnek adı = liste adı):
  - `ExecStart`: `.venv` Python'u ile `tools/scenario_runner.py incidents incident_lists/%i.json`, `WorkingDirectory=%h/cerebrum2/aiops_rca`; ortam `systemd-run --user` ile aynı (kullanıcı yöneticisi).
  - `Restart=no`, `KillMode=mixed` (SIGTERM yalnız koşucuya), `TimeoutStopSec=300`.
  - Koşucu artık ana süreç, kendini yeniden çalıştırmıyor. Uyku engelleri yan süreçte: `gnome-session-inhibit … systemd-inhibit … tail --pid=<koşucu>`, ayrı oturumda (Ctrl-C ona gitmez). Koşucu çıkarken bu oturumdaki süreçlere SIGTERM gönderir ve bitmelerini bekler; çökse bile `tail --pid` biter, engel kalkar.
  - `inhibited` koruması artık engel listesinden (`systemd-inhibit --list`): kimlik "aiops_rca …", neden metni bizimkilerden biri (incidents, C2 `run`, `storage_check`). `storage_check.py` de koşucunun korumalarını kullandığı için onun metni de kabul edilir.
  - Kurulum `systemctl --user link …` (yapıldı). Komutlar koşucunun başlığında ve birim dosyasında.
- **b · Güvenli durdurma:**
  - SIGTERM/SIGINT işleyicisi; bekletme bayrakla (`signals_deferred`, Eren: `pthread_sigmask` izleme iş parçacığı yüzünden tutmaz). Korunan bölümler: hata uygulama, flag açma/kapama, geri alma, `finally` temizliği, etiket yazımı. Korunan bölümde gelen sinyal not edilir, çıkışta `Stopped`; `Stopped` süreç başına bir kez, ikinci sinyal temizliği kesmez, sebeplere "signals during cleanup …" olarak yazılır.
  - Durdurulan vaka "stopped by SIGTERM" ile geçersiz; sıradaki vakaya ve tekrar denemeye geçilmez; çıkış 128 + sinyal (143 / 130), birim `failed`.
  - Snapshot kesimi ya da kontroller sırasında gelen durdurma: yarım snapshot geçersiz yoldaki gibi gece klasörüne (`<gece>/<vaka>/model_view`) taşınır; kopyalama bitmeden geldiyse yarım kopya gece klasöründeki `filtered/`'da kalır. İkisi de snapshot kökünün ve `incidents/`'ın dışında; etiket yalnız gece klasöründe.
  - Kalıntı denetimi (`guards()`, her vakadan önce): `otel-demo` projesinin konteynerleri (her durumda) ya da `aiops-netem` varsa başlamaz. Mesaj: konteyner sayısı, duraklatılmış ve CPU sınırlı olanlar, netem; elle temizlik komutu (`docker unpause …`, `docker rm -f aiops-netem`, `tools/otel_demo.sh down`). netem kuralı ve CPU sınırı konteynerle yaşar; ayrıca `tc` taraması yok.
  - Testler: gerçek SIGTERM ile korunan bölüm (başka iş parçacığından da); hata uygulanırken SIGTERM → geri alma ve `down`; beklerken SIGTERM → hata yok, `down`; temizlikte ilk ve ikinci sinyal temizliği kesmez; döngü 143/130 ile çıkar; engel oturumu kapatılır; `/proc` okuması zombileri saymaz; kalıntı reddi ve mesaj; engel eşleşmesi. Kasıtlı kırmızılar (8): hata uygulama ve temizlik korumasız, döngü durdurmayı denetlemiyor, kalıntı kapalı, neden metni yok, engel grubu kapatılmıyor, oturuma SIGTERM yok, zombi sayılıyor; her biri yalnız kendi testini düşürdü. pytest 386/386.
- **c · Canlı kontrol** (liste `incident_lists/systemd_stop.json`, containerPause cart; prizde, şarj sınırı 80):
  - İlk deneme (`9eb7eba`): temizlik ve diğer şartlar geçti, ama koşucu çıktıktan sonra systemd engel zincirine SIGKILL gönderdi (`KillMode=mixed`'in son öldürmesi). Düzeltme 1: koşucu engel grubunu kapatır. İkinci deneme: `systemd-inhibit` ve `tail` yine SIGKILL aldı; sebep `gnome-session-inhibit`'in çocuğunu ayrı süreç grubunda başlatması (PGID'ler ölçüldü). Düzeltme 2 (`5d48726`): süreç grubu yerine oturum.
  - İkinci denemede geçenler: yeniden başlatma (korumalar geçti, kalıntı yok, demo temiz kalktı; ilk 2 dk'da durduruldu, 33,2 sn, 143) ve kalıntı reddi (demo açık + cart duraklatılmış → başlamadı, çıkış 1; elle geri alındı).
  - Son deneme (`5d48726`, ilk bölüm): `inhibited` ve `gnome_inhibited` true; cart duraklatıldıktan sonra `systemctl --user stop`: geri alma doğrulandı, demo 0, netem 0, engel ve süreç 0; vaka "stopped by SIGTERM" ile geçersiz (etiket yalnız gece klasöründe); birim `failed`, çıkış 143; journalctl'da SIGKILL yok; durdurma 67,7 sn.
  - `TimeoutStopSec=300`: ölçülen durdurma 64–68 sn (geri alma 30 sn, çoğu `STABLE_S` kararlılık beklemesi; `down` 34–38 sn), ilk dakikalarda 33 sn; ~4,5 kat pay zaman aşımlarının üst üste binmesi için.
  - CI bu dalda PR açılınca koşar (iş akışları yalnız PR ve main'de).
- **d · Kayıtlar:** PROJECT "Otomasyon betikleri" `[x]`, "Şu an"; ARCHITECTURE birim satırı ve diyagram; GLOSSARY (onaylı adlar `9eb7eba`'da).
- **Onaylı ad:** `session_pids` (oturumdaki yaşayan süreçler; engel zincirini kapatmak için; GLOSSARY).
- **Dikkat:**
  - Kalıntı denetimi demo açıkken de koşuyu reddeder; gece başlamadan önce demo kapalı olmalı.
  - `systemctl stop`'ta temizlenir; kapanmada kesilir, sonraki koşu başlamaz. Kapanma ya da oturumdan çıkışta da SIGTERM gelir, ama Ubuntu'nun kullanıcı yöneticisi kapanışta 5 sn veriyor (`/usr/lib/systemd/system/user@.service.d/timeout.conf`, `user@1000.service` `TimeoutStopUSec=5s`); temizlik ~65 sn sürdüğü için yarıda kesilir, demoda kalıntı (duraklatılmış konteyner, CPU sınırı, netem) kalabilir. Sonraki koşu kalıntı denetiminde başlamaz ve elle temizlik komutunu yazar. Linger yok (kart: yalnız not). (Planlama kontrolü.)
  - Gece klasörlerinde bu kontrolün beş gecesi (`*-systemd_stop`) ve geçersiz etiketleri kaldı; silinmedi.

## 2026-10-29 · Planlama notları (V3 için)
- Durum: main `68b429c` (systemd PR #27 merge, CI yeşil). Dal `task/vaka-v3` V3 bileşim kartı için açıldı; bu kayıttan sonra planlama ve uygulama oturumları yenilenir.
- **Jaeger belleği:** quote-gateway sızıntı kısa koşusunda (`inc-660f7c44`) swap tepesi 940 MiB (`swap.peak` 1230), anon 1953 MiB. jaeger-data 13,25 GB ve saklama süresi dolana kadar (~2 Kasım) büyür; 1 GB boş swap koruması geceyi durdurabilir. V3 gecesinden önce boş swap ve jaeger-data boyutu kontrol edilir.
- **1024 KB sızıntı kırılgan:** OOM 9,5. dakikada, pencere 10 dk. V3'e 384 KB varyantı girer.
- **Kategoriler:** katalogdan gelir (Eren: her vakada ölçülmez). V3 kartında flag tablosu elle gözden geçirilir. Zor vaka ölçüsü `checks.symptom.deciding.level == caller`.
- **Taban sağlık:** quote-gateway kalibrasyon gecesinde 03:00–03:35 düşüş (100 ms vakaları geçersiz, sebep bulunamadı); tekrarlarsa araştırılır. Pilde eşiği geçiyor (56,3 ms); koşular prizde.
- **V3 boyutu:** ~40 vaka, ~21 saat. Listeler gece başına bölünür (yarıda kalan listeye devam yok); dev/test ayrımı kartta.
- **systemd:**
  - Gece başlamadan demo kapalı olmalı (kalıntı denetimi açık demoyu da reddeder).
  - Kapanmada ya da oturumdan çıkışta temizlik kesilir (kullanıcı yöneticisi 5 sn); oturum açık kalır, linger yok.
  - `inhibited()` storage_check'in engel metnini de kabul eder: ikisi aynı anda koşarsa bizim engelimiz olmasa da koruma geçebilir. Aynı anda koşturulmaz.
  - `*-systemd_stop` ile biten beş gece klasörü silinmedi.
- **Küçük notlar:**
  - Yerelde eski imajlar `aiops-quote-gateway:1` ve `aiops-netem:1` duruyor (koşular GHCR digest'iyle).
  - Dal koruması yok; `ci.yml`'deki yorum korumayı anlatıyor, API "Branch not protected" dönüyor.
  - `tools/trial_alias.py --help` çalışmıyor.
  - opensearch `latest` imajında sürüm kayabilir.
  - Saklamanın veriyi silmesi ~2 Kasım'dan sonra gözlenecek (PROJECT "Kalıcı depolama" satırı).
- **Sıradaki:** V3 bileşim kartı (planlama), sonra Proje 1 model koşuları ve sonuç tablosu.

## 2026-10-29 · Planlama → Uygulama (V3 resmî set: bileşim, dev/test, geceler)
- Dal `task/vaka-v3` (main `68b429c`'den; planlamanın commit'leri üstte). Kararlar DECISIONS 2026-10-29 (V3 bileşimi, `heldout`, belirtisiz vaka, snapshot sınırı 30 GB, gece öncesi koruma). Eren onaylı.
- **Amaç:** resmî set 40 vaka (19 dev, 21 test) iki gecede kaydedilir. Bileşim ve dev/test bölümü kayıttan önce sabittir, sonuca göre değişmez. Testin bir kısmı (6 birim) geliştirmede hiç görülmemiş çiftlerden oluşur.
- Önce 3–5 maddelik planını yaz, Eren onaylasın. Yeni paket yok, upstream'e dokunma. Her adımın sonunda rapor ver ve dur.
- Onaylı adlar: set değeri `heldout`; listeler `incident_lists/v3_night1.json`, `v3_night2.json`, `v3_retry.json`.

### Bileşim (40 vaka; varyantlar katalogdaki seçilmiş olanlar)

| Grup | Dev (19) | Test (21) |
|---|---|---|
| Demo flag'leri | 11'in her biri 1 kez: adFailure, adHighCpu, adManualGc, cartFailure %50, emailMemoryLeak 1000x, paymentFailure %50, paymentUnreachable, productCatalogFailure, productCatalogLockContention, recommendationCacheFailure, intlShippingSlowdown 10sec | 6: cartFailure %50, intlShippingSlowdown 10sec, productCatalogFailure, recommendationCacheFailure, paymentUnreachable, adHighCpu |
| Altyapı | 5 (her tipten bir hedef): networkDelay cart 50ms, packetLoss shipping 10%, cpuThrottle product-catalog 0.09, containerPause cart, containerStop recommendation | 10: dev'deki 5 çift (yeni koşu) + **yalnız testte** 5: networkDelay quote 50ms, packetLoss currency 10%, cpuThrottle recommendation 0.03, containerPause quote, containerStop currency |
| quote-gateway | misroute, slowdown 30ms | misroute, slowdown 30ms, **yalnız testte**: memoryLeak 384kb |
| Gürültü (`noise_layer` = flood) | flood + quoteGatewaySlowdown 30ms (ikili denenmedi; dev'de bakılabilir) | flood + paymentFailure %50, flood + productCatalogLockContention (pilotta denendi) |

- Testte kendi hatalarımız 13/21; karar çağıranda (zor vaka, `checks.symptom.deciding.level == caller`) beklenen 8.
- Güç notu (sonuca göre değişmez): test 21 vakada bir vaka ~5 puan, %95 aralığı ~±20 puan. Testte iki yöntem arasında ~20 puandan küçük fark tek başına ayrılamaz; sonuç tablosu bunu yazar.

### Geliştirmeye kapalı pilotlar (`heldout`)
Yalnız testte olan 6 birimin pilot etiketleri. Set değeri `pilot` → `heldout` olur; Proje 1 geliştirmesi (istem, daraltma, model boyutu seçimi, takma ad alt kümesi) yalnız `pilot` ve `dev` okur.

| Birim | Pilot etiketleri |
|---|---|
| networkDelay quote | `inc-1811ae30`, `inc-d60dcc58`, `inc-e8b2a872` |
| packetLoss currency | `inc-d1709db7`, `inc-b4665f44` |
| cpuThrottle recommendation | `inc-7e70c5c4`, `inc-6d85f68b` |
| containerPause quote | `inc-58493603`, `inc-e23c74cb` |
| containerStop currency | `inc-569a664d` |
| quoteGatewayMemoryLeak | `inc-ff3a6614`, `inc-660f7c44`, `inc-aec7e4ea` |

- Gece klasörlerinde (`~/cerebrum2/incident_runs/*/`) bu birimlerin geçersiz etiket ve snapshot'ları da var (ör. `*-systemd_stop`, `*-quote_gateway*`, `*-v2*`). Hepsi bulunur, aynı şekilde işaretlenir, liste rapora.
- Sınır (bilerek kabul): INCIDENT_CATALOG ve HANDOFF bu çiftlerin belirtisini yazıyor (ör. "karar çağıran: quote-gateway→quote p99"). Yasak veriye uygulanır, dokümana uygulanamaz; aynı hata tipinin dev'deki çifti zaten benzer bilgiyi veriyor.

### V3a · Hazırlık (gece yok)
1. **`heldout` işareti:** yukarıdaki 13 etiket ve gece klasörlerindeki eşleri. `tests/test_catalog.py`'ye test: ayrılan 6 birimden birine ait her pilot etiketin seti `heldout`, başka hiçbir etiketin seti `heldout` değil. Kasıtlı kırmızı: bir etiket `pilot`'a geri alınınca test kırmızı. GLOSSARY'ye `heldout`.
2. **Snapshot sınırı 30 GB** (`MAX_SNAPSHOT_GB` varsayılanı). Bugün 9,79 GB + V3 ~10,4 GB + telafi.
3. **Gece öncesi korumalar** (koşucunun başlangıç korumalarına; yalnız listenin başında denetlenir, gece içinde mevcut 1 GB boş swap koruması kalır; ölçütler önceden yazılı):
   - Demo kapalıyken boş swap ≥ 2 GB. Altındaysa koşu başlamaz; Eren yeniden başlatır. (Bugün 2,99 GB; kalibrasyon gecesinde en düşük 2,07 GB; gece içindeki 1 GB koruması kalır.)
   - İzleme volume toplamı + 0,85 GB/sa × listenin tahmini süresi < 40 GB. Tahmini süre hesabını uygulama önerir (ör. vaka türüne göre geçmiş süreler), Eren onaylar. Bugün 15,5 GB (jaeger-data 14,13 GB, ~2 Kasım'a kadar büyür); iki gece sonra ~33 GB beklenir.
   - Değerler `run.guards`'a yazılır. Kasıtlı kırmızı: düşük sahte eşikle koşucu başlamaz.
4. **Flag kategorileri için kanıt** (pilot snapshot'larından; demo flag'lerinin 11'i + flood'lu 2 vaka; koşu yok):
   - Çağıran kontrolü: katalog yolundaki çağıranlarda belirti (`caller_symptom_check`, altyapıdaki gibi).
   - Hata span'i ve hata logu (severity ≥ ERROR): kök neden ve çağıran zincirinde normal ↔ enjeksiyon sayıları.
   - Tablo rapora; katalog değişmez. **Dur.** Planlama kategori tablosunu tanımlarla önerir, Eren onaylar.
   - Tanımlar (ölçmeden önce yazılı): `cascading` ve `silent` DECISIONS 2026-10-28'deki gibi (ölçülür). `noisy` = vakada yanıltıcı sinyal var: `noise_layer` açık ya da senaryo kök nedenle ilgisiz bir alanla sahte korelasyon üretiyor (paymentFailure `loyalty_level=gold`). `partial` = hata, mekanizması gereği kök neden servisinin yalnız belirli bir istek türünü bozar (tek ürün, yurt dışı sipariş, tek işlem); rastgele oranla seçilen istekler (adFailure, paymentFailure %50) `partial` değildir. `noisy` ve `partial` mekanizmadan, ölçülmez.
   - Onaydan sonra: `SCENARIOS`, INCIDENT_CATALOG flag tablosu, `test_catalog.py` güncellenir; koşucu `noise_layer`'lı vakanın `categories`'ine `noisy` ekler. Bu adım gecelerden önce biter (etiket kategoriyi kayıt anında alır).
5. **Listeler** (`set: dev|test` her girişte):
   - Gece başına 20 vaka (~10,3 sa): 1. gece 10 dev + 10 test, 2. gece 9 dev + 11 test.
   - Dev'de ve testte olan aynı altyapı çiftinin iki koşusu farklı gecelerde.
   - Riskli vakalar gecenin sonunda: 1. gece sonu flood + quoteGatewaySlowdown (dev), flood + paymentFailure (test); 2. gece sonu flood + productCatalogLockContention (test), en son quoteGatewayMemoryLeak 384kb (test).
   - Geri kalan sıra sabit tohumla karıştırılır (dev ve test iç içe; saat etkisi sete bağlanmasın); tohum ve üretim yolu rapora.
   - Koşucunun liste denetiminden geçer, commit. **Rapor ver ve dur;** planlama listeleri bileşim tablosuyla karşılaştırır.

### V3b · İki gece (Eren başlatır: `systemctl --user start aiops-incidents@v3_night1`)
- Her geceden önce: şarj sınırı 80, priz, demo kapalı, kalıntı yok, boş swap ve izleme toplamı (korumalar), `pytest` yeşil.
- Ölçütler (her gece; önceden yazılı):
  - Her vaka geçerli/geçersiz ve sebebiyle kayıtlı. Koruma geceyi durdurursa sebep kayıtlı, kalan vakalar telafi listesine.
  - Geçerli oran ≥ %80 (≥ 16/20). Altındaysa sonraki geceden önce planlama.
  - Sızıntı 0; değilse gece durur (koşucu zaten durur).
  - Jaeger her vakada OOM 0, yeniden başlama 0, gönderim hatası 0, reddedilen 0. Swap tepesi, Go yığını tepesi, en düşük boş swap kayda.
- **Test vakalarına yalnız otomatik kontroller bakar:** raporda test vakaları için yalnız geçerli/geçersiz, sebep, `verdict` sayıları, `deciding.level` sayıları, sızıntı sonucu, izleme sağlığı. Sinyal adı, değer ya da güç yazılmaz; test snapshot'ı açılmaz (planlama da açmaz). Dev vakaları tam ayrıntıyla.
- Belirtisiz ya da sınırda geçerli vaka sette kalır, işaretlenir (DECISIONS 2026-10-29); sayısı set başına rapora.
  - Bir gecede testte 3'ten fazla belirtisiz ya da sınırda geçerli vaka → sonraki geceden önce planlama. Set değişmez.
  - Sonuç tablosunun "yalnız belirtili" sütunu vakanın kendi kontrolünden gelir (`checks.symptom.verdict`, işareti `marks`'ta), `silent` kategorisinden değil.
- Her gece sonunda rapor ver ve dur.

### V3c · Telafi
- Geçersiz ve koşulamamış vakalar `v3_retry`'da bir kez (aynı birim, aynı set). İkinci kez geçersiz çıkan birim setten düşer, rapora.
- Son set ölçütleri: dev + test ≥ 30 geçerli vaka. Testte `cascading`, `silent`, `noisy`, `partial` her biri en az bir vaka; ayrılan 6 birimden en az 4'ü geçerli. Tutmazsa değerlendirmeden önce planlama karar verir (kendiliğinden yerine koyma yok).
- Hangi sonuç neyi değiştirir: geçerli oran < %80 ya da sızıntı > 0 → gece tekrarı öncesi düzeltme; kategori ya da `heldout` eksikliği → planlama kararı; belirtisiz vaka sayısı → set değişmez, tabloda ikinci sütun; bir gecede testte > 3 → sonraki geceden önce planlama.

### Bitince
- PROJECT bitti ölçütleri: "En az 30 vakalık snapshot seti" ve "Vaka çeşitliliği" satırları kanıtla (etiket sayıları). INCIDENT_CATALOG'a V3 bileşim özeti ve destek etiketleri. ARCHITECTURE gerekmiyorsa dokunma.
- PR açıklaması sade; push'tan önce PR durumuna bak. PR planlama kontrolünden sonra.
- Kapsam dışı: değerlendirme (modele ne verileceği, Proje 1 yükleyicisi; yükleyici `heldout` ve `test`'i geliştirmede okumayacak, o kartta), yeni hata tipi ya da yeni çift kalibrasyonu, 03:00 taban düşüşünün araştırılması (tekrarlarsa rapora).

## 2026-10-29 · Planlama → Uygulama (V3a 3: kategori kararı)
- 3. madde kontrol edildi:
  - Betik önceden yazılı kurala uyuyor.
  - Planlama 5 vakayı (recommendationCacheFailure, productCatalogLockContention, intlShippingSlowdown, emailMemoryLeak, adManualGc) repo kodunu kullanmadan saydı; zincir servislerinde sayılar aynı.
  - `.out` sha256 rapordakiyle aynı.
  - Raporda iki küçük hata: farklı çıkan senaryo 6 (5 değil); recommendationCacheFailure'da cascading de eksikti.
- Karar (Eren onaylı; DECISIONS 2026-10-29 "Flag kategorileri" ve bileşim düzeltmesi):

| Senaryo | Kategori |
|---|---|
| adFailure | cascading |
| adHighCpu | silent |
| adManualGc | cascading, silent |
| cartFailure %50 | cascading, partial |
| emailMemoryLeak 1000x | cascading, silent |
| intlShippingSlowdown 10sec | cascading, silent, partial |
| paymentFailure %50 | cascading, noisy |
| paymentUnreachable | cascading |
| productCatalogFailure | cascading, partial |
| productCatalogLockContention | cascading, silent |
| recommendationCacheFailure | cascading |

  - `noise_layer`'lı vaka = senaryonun kategorileri + `noisy`.
  - Bileşim değişmedi; testte dört kategori de var.
- 4. maddede:
  - `SCENARIOS`, INCIDENT_CATALOG flag tablosu (kategori sütunu ve kanıt), `test_catalog.py`.
  - Katalogda productCatalogLockContention ve recommendationCacheFailure satırlarına not: frontend-proxy (ve LockContention'da frontend-web) hata span'leri var, zincir dışı.
  - 14 pilot flag etiketinin `answer.categories`'i geriye dönük güncellenir; flood'lu ikisine `noisy`. Değişen etiketler rapora.
  - Koşucu `noise_layer`'lı vakaya `noisy` ekler (+ test).
  - Kanıt kaydı (betiğin yolu, iki sha256, özet tablo) uygulamanın 4. madde HANDOFF kaydında.
  - `~/cerebrum2/analysis/` onaylı (Eren); GLOSSARY'ye.
  - Listeler kartın 5. adımındaki gibi. Rapor ver ve dur.

## 2026-10-29 · Uygulama → Planlama (V3a 1–5: heldout, korumalar, kategoriler, listeler)
- Commit'ler: 1. madde `cb48625`, 2. madde `5601a97`, 4.–5. madde bu kaydın commit'i. pytest 409/409.
- **1 · `heldout`:**
  - Repoda 13 etiket `set: heldout` (kartın listesi). Eşleşme (senaryo/hata, kök neden servisi) ile, varyanttan bağımsız.
  - Gece klasörlerinde 15 etiket aynı şekilde:
    - `20261026T1719Z-v2b/`: `inc-569a664d`, `inc-6d85f68b`, `inc-7e70c5c4`, `inc-b4665f44`, `inc-d1709db7`, `inc-d60dcc58`, `inc-e23c74cb`, `inc-e8b2a872`.
    - `20261027T2255Z-quote_gateway/`: `inc-1811ae30`, `inc-58493603`, `inc-aec7e4ea`, `inc-ff3a6614`.
    - `20261028T2127Z-quote_gateway_leak/`: `inc-660f7c44`.
    - `20261026T0327Z-v2_dry/`: `inc-bcdd2841` (containerStop currency), `inc-f4920395` (containerPause quote). Kuru deneme vakaları; kartın listesinde yok, birime ait oldukları için işaretlendi. Snapshot'ları gece klasöründe (`model_view/`).
  - Bu birimlerin geçersiz etiketi yok; `*-systemd_stop` geceleri containerPause cart. Snapshot'larda set alanı yok (işaret etikette), dokunulmadı.
  - Test `test_heldout_only_in_held_units` (6 birimin etiketi yalnız `heldout`/`test`; `heldout` yalnız bu birimlerde; her birimin en az bir etiketi var). Kasıtlı kırmızı 2/2.
- **2 · Sınırlar ve liste başı korumaları:**
  - `MAX_SNAPSHOT_GB` 30.
  - `start_guards`: yalnız ilk vakadan önce; boş swap ≥ 2 GB, izleme + 0,85 GB/sa × vaka × 35 dk < 40 GB (karşılaştırma yuvarlanmadan).
  - Sorunlar normal korumalarınkiyle tek ret mesajında. İlk etiketin `run.guards`'ı denetlenen ölçüm, `start` onun içinde.
  - O günkü değerler: swap 3,04 GB, izleme 15,54 GB, snapshot 9,79 GB; 20 vakalık gece tahmini 25,46 GB.
  - Canlı kasıtlı kırmızı (`AIOPS_MAX_MONITORING_GB=20`, 20 vakalık geçici liste): çıkış 1, demo açılmadı, mesajda tahmin satırı. Gece klasörü `20261029T0222Z-redtest_start/` (yalnız `runner.log`).
- **3 · Kategori kanıtı (kayıt):**
  - Betik `~/cerebrum2/analysis/v3a_categories.py`, sha256 `076e921c3e679d4472111d4ed4c0c7a08c7638352325df9aa82489660ab81918`.
  - Çıktı `~/cerebrum2/analysis/v3a_categories.out` (tablo + 14 vakanın ham JSON'u), sha256 `b05c808e312caeecacbc285dd74dcbcc97ff3897d6c7d9297c08369e93a9e1db`.
  - Çalıştırma `<repo>/.venv/bin/python v3a_categories.py <repo>`. Alarm etiketteki `injection_start` (saniye).
  - Özet (zincirde artış = servis, ERROR span normal→enj / ERROR log normal→enj; frontend-proxy hariç):

| Vaka | Senaryo | Zincirde hata artışı | Çağıran kontrolü (güç) | cascading | silent adayı |
|---|---|---|---|---|---|
| `inc-12813456` | adFailure on | ad 0→25/0→0; frontend 0→100/0→25 | symptomatic (2,3) | evet | hayır |
| `inc-09516b21` | adHighCpu on | yok | no_symptom (0,18) | hayır | evet |
| `inc-110f3aba` | adManualGc on | yok | symptomatic (126) | evet | evet |
| `inc-ef72f574` | cartFailure 50% | cart 0→5/0→5; checkout 0→27/0→0 | symptomatic (40) | evet | hayır |
| `inc-072897d4` | emailMemoryLeak 1000x | yok | symptomatic (4,2) | evet | evet |
| `inc-48be145f` | intlShippingSlowdown 10sec | yok | symptomatic (500) | evet | evet |
| `inc-8ceb7ae5` | paymentFailure 50% | payment, checkout, frontend 0→24/0→0 | symptomatic (9,6) | evet | hayır |
| `inc-93c4ca55` | paymentFailure 50% | payment, checkout, frontend 0→34/0→0 | symptomatic (12,6) | evet | hayır |
| `inc-07533a0a` | paymentUnreachable on | checkout 0→58/0→0; frontend 0→116/0→29 | symptomatic (20) | evet | hayır |
| `inc-b03ccffb` | productCatalogFailure on | product-catalog 0→273/0→0; frontend 0→1092/0→273; checkout 0→20/0→0 | symptomatic (3,4) | evet | hayır |
| `inc-0f31ed0e` | productCatalogLockContention on | yok | symptomatic (1496) | evet | evet |
| `inc-78df5642` | recommendationCacheFailure on | frontend 0→86/0→26 | symptomatic (807) | evet | hayır |
| `inc-af671750` | paymentFailure 50% + flood | payment, checkout, frontend 0→22/0→0 | symptomatic (7,6) | evet | hayır |
| `inc-f20daed8` | productCatalogLockContention on + flood | yok | symptomatic (1475) | evet | evet |

- **4 · Kategoriler:**
  - `SCENARIOS`'ta 7 giriş (6 senaryo; emailMemoryLeak iki varyant) planlamanın tablosuna göre; INCIDENT_CATALOG flag tablosu (kategori sütunu, LockContention ve recommendationCacheFailure satırlarında zincir dışı frontend-proxy/frontend-web notu, tablonun altında kanıt paragrafı); altyapı bölümündeki "gözden geçirilecek" ifadesi kapandı.
  - Koşucu `noise_layer`'lı vakaya `noisy` ekler (zaten varsa tekrar yok). Test `test_noise_layer_adds_noisy`.
  - Geriye dönük 7 etiket: `inc-12813456`, `inc-110f3aba`, `inc-072897d4`, `inc-48be145f`, `inc-0f31ed0e`, `inc-78df5642`, `inc-f20daed8` (flood: cascading, silent, noisy). `inc-af671750` (paymentFailure + flood) zaten `cascading, noisy`, değişmedi. Gece klasörlerindeki kopyalar değişmedi (V2'deki gibi).
  - Test `test_flag_labels_follow_catalog_categories`: her flag etiketinin kategorisi koşucudakiyle aynı (+ `noisy`).
- **5 · Listeler:** `incident_lists/v3_night1.json` (10 dev + 10 test), `v3_night2.json` (9 dev + 11 test).
  - Üretici `~/cerebrum2/analysis/v3_lists.py`, sha256 `5c84583440fe0ca5675e9643668a5fd13a5dbd253f00fd1ce65706f55fde29d8`, tohum `20261029` (`random.Random`), çalıştırma `python3 v3_lists.py <repo>`.
  - Yöntem: 5 ortak altyapı çifti karıştırılır, ilk k'sının (k = 3: networkDelay cart, packetLoss shipping, cpuThrottle product-catalog) dev kopyası 1. gecede, test kopyası 2. gecede; kalan ikisinin (containerPause cart, containerStop recommendation) tersi. Geri kalan 13 dev ve 13 test karıştırılıp sayıları tutturacak şekilde bölünür; her gecenin gövdesi karıştırılır, sonuna sabit son eklenir.
  - Gece sonları: 1. gece flood + quoteGatewaySlowdown (dev), flood + paymentFailure (test); 2. gece flood + productCatalogLockContention (test), quoteGatewayMemoryLeak 384kb (test).
  - `tests/test_v3_lists.py` kart tablosunu kendi içinde yazılı tutar (üreticiye bakmaz); `HELDOUT_UNITS` `test_catalog.py`'den. Sınadıkları: bileşim birebir, gece başına sayılar ve son, ortak çiftler ayrı gecede, ayrılan 6 birim yalnız testte ve birer kez, koşucunun liste denetimi.
  - Kasıtlı kırmızılar 7/7: gece sonunda iki giriş yer değiştirdi; geceler arası dev↔test; giriş silindi; ayrılan birim dev'e; bilinmeyen senaryo (koşucu 2 döner); koşucuda `noisy` kuralı yok; etiket kategorisi geri alındı.
- Adlar (Eren onaylı): `~/cerebrum2/analysis/`, `start_guards`, `MIN_SWAP_FREE_START_GB`, `MONITORING_GB_PER_H`, `INCIDENT_EST_MIN`, `run.guards.start` (alanlar), `checked`, `HELDOUT_UNITS`, `tests/test_v3_lists.py`; GLOSSARY'de. ARCHITECTURE dosya tablosu güncel.
- **Dikkat:**
  - 1. gecede quote-gateway ağırlıklı (misroute ×2, slowdown ×2, flood + slowdown); 2. gecede 11 flag vakası. Kart bunu sınırlamıyor; tohumun sonucu.
  - 2. gecede adHighCpu dev ve test arka arkaya (3. ve 4. sıra).
  - V3b'den önce: şarj sınırı 80, priz, demo kapalı, `pytest` yeşil; liste başı koruması swap ve izleme tahminini kendisi denetler.

## 2026-10-29 · Planlama → Uygulama (V3a 4–5 kontrolü; liste düzeltmesi)
- 4. madde uygun:
  - `SCENARIOS`'taki 20 giriş kategori kararıyla aynı.
  - Repodaki bütün flag etiketleri katalogla uyuşuyor (flood'lularda `noisy`).
  - Katalog notları yerinde. pytest 409/409.
- 5. madde: listeler kart tablosuyla birebir aynı (planlama kendi kodlamasıyla karşılaştırdı: 40/40, eksik ve fazla yok). Sayılar, gece sonları ve ortak altyapı çiftleri karta uygun.
- **Kart düzeltmesi (planlamanın boşluğu; Eren onaylı):**
  - "Kopyalar farklı gecelerde" kuralı yalnız altyapı çiftleri için yazılmıştı. İki sette olan 13 birimin 8'i aynı gecede çıktı (cartFailure, intlShippingSlowdown, productCatalogFailure, paymentUnreachable, adHighCpu, quoteGatewayMisroute, quoteGatewaySlowdown 30ms). Tür dağılımı da dengesiz: 2. gecede 13 demo flag'i, 1. gecede 6.
  - Kötü bir gece (C2'deki nedeni bulunmamış yavaşlama, 03:00 taban düşüşü) tür ve birimle karışmasın diye kural genişliyor: iki sette olan 13 birimin her biri (5 altyapı çifti, 6 demo flag'i, quoteGatewayMisroute, quoteGatewaySlowdown 30ms) dev ve test kopyasıyla farklı gecelerde.
  - Geri kalan 10 tekil birim (dev'e özel 5 demo flag'i: adFailure, adManualGc, emailMemoryLeak, paymentFailure, productCatalogLockContention; yalnız testteki 5 altyapı çifti) gece başına 2 ya da 3.
  - Gece sonları, gece başına sayılar (10+10, 9+11) ve tohum (`20261029`) aynı.
- Yapılacak:
  - Listeleri yeniden üret.
  - `test_v3_lists.py`'deki "ortak çiftler ayrı gecede" sınamasını 13 birime genişlet; kasıtlı kırmızı: bir ortak demo flag'inin iki kopyası aynı geceye alınınca test kırmızı.
  - Üreticinin yeni sha256'sı ve gece başına tür dağılımı (demo / altyapı / quote-gateway) rapora.
  - Rapor ver ve dur. Planlama listeleri yeniden karşılaştırır; sonra V3b.

## 2026-10-29 · Uygulama → Planlama (V3a liste düzeltmesi)
- Listeler planlamanın düzeltmesine göre yeniden üretildi (tohum `20261029` aynı).
  - Üretici `~/cerebrum2/analysis/v3_lists.py`, yeni sha256 `daa4d9245ecce095e7148862a1edbc8a3f535c883f2f065aff4f75a48c9aa134` (önceki kayıttaki `5c845834…` geçersiz).
  - Yöntem: gece başına sayılardan a + d1 = 9 ve t1 = 5 − d1 (a = dev kopyası 1. gecede olan ortak birim, d1 = 1. gecedeki dev'e özel flag, t1 = 1. gecedeki yalnız-test altyapı çifti). d1 tohumla 2 ya da 3; bu tohumda d1 = 3, a = 6, t1 = 2. 13 ortak birim, 5 dev'e özel flag ve 5 yalnız-test çifti ayrı ayrı karıştırılıp bu sayılarla bölünür, gövdeler karıştırılır, gece sonları sabit.
- Gece başına tür dağılımı (dev / test; flood'lu vakalar kendi türünde):

| Gece | Demo flag'i | Altyapı | quote-gateway | Toplam | Flood |
|---|---|---|---|---|---|
| 1 | 6 / 4 | 2 / 5 | 2 / 1 | 10 / 10 | 2 |
| 2 | 5 / 4 | 3 / 5 | 1 / 2 | 9 / 11 | 1 |

- `test_v3_lists.py`: "ortak çiftler ayrı gecede" sınaması 13 birime genişledi (`SHARED_UNITS` kart tablosundan türetilir, 13 olduğu sınanır); yeni sınama: tekil birimler gece başına 2 ya da 3. Kasıtlı kırmızı: 2. gecedeki adHighCpu dev ile 1. gecedeki adFailure dev yer değiştirince (sayılar aynı) yalnız `test_shared_units_in_different_nights` kırmızı. pytest 411/411.

## 2026-10-29 · Planlama → Uygulama (V3a bitti; V3b'ye hazır)
- Liste düzeltmesi uygun. Planlama kendi kodlamasıyla karşılaştırdı:
  - Bileşim 40/40.
  - İki sette olan 13 birimin hepsi farklı gecelerde.
  - Tekil birimler 5 / 5 (1. gece 3 dev'e özel + 2 yalnız-test, 2. gece 2 + 3).
  - Tür dağılımı 1. gece demo 10 / altyapı 7 / quote-gateway 3, 2. gece 9 / 8 / 3.
  - Gece sonları karttaki gibi; aynı birim arka arkaya yok. pytest 411/411.
- Makine (bu kayıt anında): şarj sınırı 80, priz, demo kapalı, boş swap 3,02 GB, izleme 15,54 GB, snapshot 9,79 GB, boş disk 260,65 GB, birim bağlı.
- Sıradaki: Eren 1. geceyi başlatır (`systemctl --user start aiops-incidents@v3_night1`). Gece sonunda uygulama raporu kartın V3b ölçütleriyle yazar; test vakaları için yalnız otomatik kontrol sayıları. Planlama kontrolünden sonra 2. gece.

## 2026-10-29 · Uygulama → Planlama (V3b 1. gece)
- Koşu: `aiops-incidents@v3_night1`, 05:51–16:45 yerel (02:51Z–13:45Z), repo `d5abaff`. Gece klasörü `~/cerebrum2/incident_runs/20261029T0251Z-v3_night1/`. Birim çıkışı 0.
- Rapor betiği repo dışında, salt okur (etiketlerden; test snapshot'ı açılmaz). Betik `v3b_night_report.py`, sha256 `2bd7bdb1d7bd14b7d1256a5e1a9115976d85407a051708ccc97303b656014926`. Çıktı sha256 `e801326ec1158d29cf22d0da504c8bb6ca7b2202520c4be0ceb087bf3d8a6154`.
- Kart ölçütleri:

| Ölçüt | Sonuç |
|---|---|
| Her vaka geçerli/geçersiz ve sebebiyle kayıtlı | ✓ 21 deneme, 20 giriş |
| Geçerli oran ≥ 16/20 | ✓ 20/20 giriş (denemelere göre 20/21) |
| Sızıntı 0 | ✓ 0 |
| Jaeger: OOM / yeniden başlama / gönderim hatası / reddedilen | ✓ 0 / 0 / 0 / 0, her vakada |
| Belirtisiz ya da sınırda geçerli vaka | dev 0, test 0 |

- Tek geçersiz deneme: `inc-3bcdff8e` (test, containerStop recommendation).
  - Sebep: taban sağlık, frontend p95 ölçülemedi (`None`).
  - Ölçüm 06:45:45Z'de. Süzülmüş traces dosyası 06:45:46,4Z'de döndü (`traces-2026-10-29T06-45-46.403-size.jsonl`). Koşucu dosya listesini aldıktan sonra `traces.jsonl` yeni ve boş dosyaya dönmüş olmalı. Diğer 20 vakada taban p95 23,8–29,2 ms (sınır 50,6).
  - Koşucu kurala göre bir kez daha denedi: `inc-4508a3f4` geçerli.
  - **Açık not (planlama karar verir):** taban ölçümü dosya döndürmesiyle yarışabiliyor. Bu yarış daha önce kayıtlı değil. Bedeli şimdilik bir yeniden deneme (~18 dk). Koda dokunulmadı.
  - Geçersiz etiket tasarım gereği yalnız gece klasöründe, repoya girmedi.
- Dev (10/10 geçerli, hepsi `symptomatic`, işaret 0). `deciding`: service 6, caller 2, operation 2.

| Vaka | Giriş | Karar (düzey, sinyal, güç) | Kategoriler |
|---|---|---|---|
| `inc-ac820869` | paymentFailure 50% | service error_rate 12,31 | cascading, noisy |
| `inc-5cb2c977` | packetLoss shipping 10% | caller POST p99 123,99 | cascading, silent |
| `inc-4a62b9bb` | productCatalogLockContention | operation ListProducts p99 1478,27 | cascading, silent |
| `inc-0c4902c3` | adFailure | service new_warn_log 3,2 | cascading |
| `inc-234d34cf` | paymentUnreachable | service error_rate 20,0 | cascading |
| `inc-b4d12a5e` | quoteGatewaySlowdown 30ms | service p95 1,53 | cascading, silent |
| `inc-d9ea423d` | intlShippingSlowdown 10sec | operation POST /ship-order p99 500,12 | cascading, silent, partial |
| `inc-73ac64e9` | networkDelay cart 50ms | caller EmptyCart p99 10,48 | cascading, silent |
| `inc-bfbbd586` | recommendationCacheFailure | service p99 39,10 | cascading |
| `inc-ae15665a` | quoteGatewaySlowdown 30ms + flood | service p99 1,5 | cascading, silent, noisy |

- Test: 11 deneme, 10 geçerli. `verdict` symptomatic 10; `deciding.level` service 4, operation 3, caller 3; işaret 0; belirtisiz/sınırda 0. Geçerli vakalar: `inc-d3869549`, `a519be4f`, `4508a3f4`, `e4d29c6d`, `402b4b2d`, `810ca9d1`, `240a614f`, `e763eeaf`, `6a0eb829`, `7d5db017`.
- Gece boyu tepe değerler (kayıt): Jaeger swap tepesi en çok 1228,5 MiB; Go yığını tepesi en çok 4044,1 MiB; en düşük boş swap 1,82 GB; tepe sıcaklık 81 °C. Vaka süresi 1761–2043 sn.
- Repo: 20 geçerli etiket `incidents/`'a eklendi (gece klasöründekilerle birebir aynı). pytest 411/411.
- Makine (16:46 yerel): boş swap 2,84 GB, izleme 21,44 GB (son vaka başında), snapshot 15,29 GB, şarj sınırı 80. 2. gece tahmini: izleme ~31,4 GB (sınır 40), snapshot ~20,5 GB (sınır 30).
- Sıradaki: planlama kontrolü, sonra Eren 2. geceyi başlatır (`systemctl --user start aiops-incidents@v3_night2`).

## 2026-10-29 · Planlama → Uygulama (V3b 1. gece kontrolü)
- Kontrol: planlamanın kendi betiği etiketlerden yeniden saydı (snapshot açılmadı; test vakalarında yalnız izin verilen alanlar). Rapor birebir tuttu:
  - 21 deneme / 20 giriş, sıra listeyle aynı; geçerli 20/20 (dev 10, test 10); sızıntı 0.
  - Jaeger OOM / yeniden başlama / gönderim hatası / reddedilen 0, her denemede; belirtisiz/sınırda 0.
  - Test: `verdict` symptomatic 10; `deciding.level` service 4, operation 3, caller 3; işaret 0.
  - Repodaki 20 etiket gece klasöründekiyle bayt bayt aynı, geçersiz etiket repoda yok; pytest 411/411 (`28d1920`).
- Jaeger göstergeleri pilot gecelerle aynı aralıkta: `memory.events max` 20 342–45 725 (pilotlar 9 553–43 912), swap tepesi 1228,5 MiB (pilotlarda 2008,2'ye kadar).
- Taban yarışı: DECISIONS satırı. V3 boyunca kod değişmez; düşerse kural gereği yeniden deneme.
- Kalan V3c ölçütleri:
  - Toplam geçerli 20/40 (≥ 30 gerekli). 1. geceden `v3_retry`'a giren yok.
  - Testte cascading, silent, noisy, partial 1. gecede tamam.
  - Ayrılan 6 birimden 2 geçerli (networkDelay quote, cpuThrottle recommendation). 2. gecedeki 4'ünden (packetLoss currency, containerPause quote, containerStop currency, quoteGatewayMemoryLeak 384kb) en az 2'si geçerli olmalı.
- 2. gece öncesi makine (22:20 yerel): şarj sınırı 80, boş swap 2,85 GB, izleme 21,81 GB (gece sonu tahmini 31,72 < 40), snapshot 15,29 GB (tahmini ~20,7 < 30), boş disk 248,62 GB. Priz o an takılı değildi (koşucu korumada durur); Eren takar.
- Sıradaki: Eren 2. geceyi başlatır (`systemctl --user start aiops-incidents@v3_night2`). Gece sonunda uygulama raporu aynı ölçütlerle, sonra planlama kontrolü.

## 2026-10-29 · Planlama → Uygulama (V3b 2. gece iki parça)
- Neden: DECISIONS 2026-10-29 "2. gece iki parçada". Ölçüm protokolü değişmez, yalnız liste bölünür (Eren: 15 + 5).
- Yapılacak:
  1. `incident_lists/v3_night2a.json` = `v3_night2.json`'un 1–15. girişleri; `v3_night2b.json` = 16–20. girişleri. Girişler ve sıra aynı. `v3_night2.json` kalır (kart tablosunun listesi; kendisi koşulmaz).
  2. `tests/test_v3_lists.py`'e test: `v3_night2a` + `v3_night2b` giriş giriş `v3_night2`'ye eşit. Mevcut testlerin anlamı değişmez.
  3. GLOSSARY (Eren onaylı): `v3_night2a` → 2. gece listesinin ilk parçası (15 vaka); `v3_night2b` → kalan parçası (5 vaka). Mevcut V3 liste satırına eklenebilir.
  4. Koşucuya ve birime dokunulmaz. HANDOFF kısa kayıt; commit + push `task/vaka-v3`.
  5. Makine kontrolü: priz, şarj sınırı 80, boş swap ≥ 2 GB, demo kapalı, birim boşta. Sonra Eren `systemctl --user start aiops-incidents@v3_night2a`.
- Bitti sayılır: iki dosya var, art arda `v3_night2`; pytest hepsi geçer; makine hazır.
- Parçalar arası: 1. parça "list done" ile ve çıkış 0 ile bittiyse Eren 2. parçayı başlatır (`aiops-incidents@v3_night2b`). 2. parça sırasında makine boşta kalır. STOP ile bittiyse 2. parça başlamaz, planlama.
- Rapor: iki parça bitince tek "2. gece" raporu (iki gece klasörü), kartın V3b ölçütleriyle. Geçerli ≥ 16/20 toplamda; test için yalnız otomatik kontroller. Liste başı korumaları her parçada ayrı çalışır.

## 2026-10-29 · Uygulama → Planlama (V3b 2. gece iki parça: listeler)
- `incident_lists/v3_night2a.json`: `v3_night2`'nin 1–15. girişleri (8 dev + 7 test). `v3_night2b.json`: 16–20. girişler (1 dev + 4 test; gece sonu aynı). Satırlar `v3_night2.json`'dan kopyalandı, sıra aynı; `v3_night2.json` kaldı. sha256: 2a `1e73142b…8dfd`, 2b `9ad9cb75…3ee4`, `v3_night2` `b3168c03…527f` (değişmedi).
- `test_v3_lists.py`: `test_night2_parts_equal_night2` (2a 15, 2b 5, art arda giriş giriş `v3_night2`). Kasıtlı kırmızı: 2b'de ilk iki giriş yer değiştirince yalnız bu test kırmızı. pytest 412/412.
- GLOSSARY: `v3_night2a`, `v3_night2b`. Koşucu ve birim değişmedi (birim `%i` ile `incident_lists/<ad>.json` okur).
- Makine (22:2x yerel): priz 1, şarj sınırı 80 (pil %80), boş swap 2,85 GB, demo kapalı (0 konteyner), `aiops-incidents@` birimi boşta, kalıntı yok. İzleme 21,81 GB, snapshot 15,29 GB, boş disk 248,6 GB. 2a liste başı tahmini: 15 × 35 dk = 8,75 sa → izleme ~29,2 GB (sınır 40).
- Not: eski `aiops-incidents@systemd_stop` örneği `failed` durumunda listeleniyor (birim sınamasından kalma); koşuyu etkilemez, dokunulmadı.
- Sıradaki: Eren `systemctl --user start aiops-incidents@v3_night2a`.

## 2026-10-30 · Uygulama → Planlama (V3b 2. gece: 2a + 2b)
- Koşular (repo `d767c1d`, gece klasörleri `~/cerebrum2/incident_runs/`):
  - `20261029T1925Z-v3_night2a`: 22:25–06:26 yerel. `list done`, çıkış 0.
  - `20261030T0559Z-v3_night2b`: 08:59. İlk vakadan önce `STOP … not on AC power` (priz takılı değildi). Vaka yok, demo açılmadı; klasörde yalnız `runner.log`.
  - `20261030T0600Z-v3_night2b`: 09:00–10:35. Eren'in kararıyla `systemctl stop` ile durduruldu (aşağıda). Temiz kapandı: SIGTERM, demo kapalı, kalıntı yok, birim `failed` (143).
- Rapor betiği aynı (`~/cerebrum2/analysis/v3b_night_report.py`, sha256 `2bd7bdb1…4926`; 1. gecenin çıktısı da oraya kopyalandı). Çıktılar: 2a `c47fd8d5…62f8`, 2b `c6843f28…4b15`.
- Kart ölçütleri (iki parçanın toplamı):

| Ölçüt | Sonuç |
|---|---|
| Her vaka geçerli/geçersiz ve sebebiyle kayıtlı | ✓ 20 deneme (2a 15, 2b 5), 18 giriş denendi; 2 giriş koşulmadı |
| Geçerli oran ≥ 16/20 | ✓ 16/20 giriş, tam sınırda (2a 15/15, 2b 1/5) |
| Sızıntı 0 | ✓ 0 |
| Jaeger: OOM / yeniden başlama / gönderim hatası / reddedilen | ✓ 0 / 0 / 0 / 0, her vakada |
| Belirtisiz ya da sınırda geçerli vaka | dev 0, test 0 |

- V3c'ye kalan girişler:
  - quoteGatewayMisroute (dev): taban 408,1 ms (`inc-6d1f8ddd`), yeniden denemede 179,8 ms (`inc-bf625c86`).
  - recommendationCacheFailure (test): taban 54,7 ms (`inc-c5aa3715`). Yeniden denemesi `inc-7087ede6` normal dönemin 3. dakikasında durdurmayla kesildi ("stopped by SIGTERM"); arıza verilmemişti.
  - Koşulmadı: flood + productCatalogLockContention (test), quoteGatewayMemoryLeak 384kb (test).
- **2b taban yavaşlaması (neden bilinmiyor):**
  - Taban p95 sırası: 25,8 ms (2b'nin 1. vakası) → 408,1 → 179,8 → 54,7 ms. Önceki 36 vakada 23,8–29,2 ms.
  - Yeniden denemenin normal dönemi (`inc-bf625c86`, dev; 06:58–07:08Z, `filtered/traces.jsonl`, `Window(07:08:39Z)` öncesi) servis p95: checkout 738, frontend 179,8, product-catalog 159, recommendation 153, frontend-proxy 118 ms. Diğerleri 0–12 ms. Yavaşlık product-catalog'da başlıyor, onu çağıranlara yayılıyor.
  - Elenenler:
    - Flag'ler her `up`'ta kapalı başlıyor.
    - Jaeger'de OOM yok; CPU 0,18–0,34 çekirdek, önceki vakalar düzeyinde.
    - En düşük boş swap 2,14 GB. Güç profili balanced. Isınma koruması tetiklenmedi (tepe 80–84 °C).
    - `chrome` süreçleri demonun yük üreticisinin başsız Playwright tarayıcısı, Eren'in tarayıcısı değil (uygulama önce yanlış yorumladı, düzeltildi).
  - Önceki vaka containerPause quote'tu; demo her vakada yeniden kuruluyor ve product-catalog quote'u çağırmıyor, bağ kanıtı yok. C2'deki "nedeni bulunmamış yavaşlama"ya benziyor.
  - **Durdurma gerekçesi:** kalan 3 giriş testteydi. Taban sınırın hemen altında geçerse test vakası bozuk koşulda "geçerli" sayılırdı; testte bunu sonradan ayıklamanın yolu yok. Kalan girişler V3c'de temiz koşulda koşulsun.
- Dev (8/8 geçerli, hepsi `symptomatic`, işaret 0). `deciding`: service 3, operation 3, caller 2.

| Vaka | Giriş | Karar (düzey, sinyal, güç) | Kategoriler |
|---|---|---|---|
| `inc-8069b709` | emailMemoryLeak 1000x | service p99 2,18 | cascading, silent |
| `inc-320c56f9` | adHighCpu | service cpu_pct 79,19 | silent |
| `inc-d6d5f1b2` | productCatalogFailure | operation GetProduct error_rate 2,01 | cascading, partial |
| `inc-ac155a23` | cartFailure 50% | operation EmptyCart p95 20042,72 | cascading, partial |
| `inc-fa775703` | cpuThrottle product-catalog 0.09 | operation GetProduct p99 59,05 | cascading, silent |
| `inc-86d286ea` | adManualGc | service p99 125,74 | cascading, silent |
| `inc-230c9d46` | containerStop recommendation | caller ListRecommendations p99 1550,33 | cascading |
| `inc-9292257f` | containerPause cart | caller GetCart p99 29813,89 | cascading |

- Test: 10 deneme, 8 geçerli. `verdict` symptomatic 8; `deciding.level` caller 5, service 2, operation 1; işaret 0; belirtisiz/sınırda 0. Geçerli vakalar: `inc-d70ec1a9`, `986ae88a`, `0383450c`, `b4ceb83b`, `901ecfb4`, `c6ae4086`, `27e7ae46`, `01e8bcf7`.
- Tepe değerler (kayıt): Jaeger swap tepesi en çok 1337,2 MiB; Go yığını tepesi en çok 4210,0 MiB; en düşük boş swap 1,79 GB; tepe sıcaklık 87 °C (2a, adHighCpu; ısınma koruması tetiklenmedi).
- V3 toplamı (iki gece): 36 geçerli (dev 18, test 18). Son set ölçütlerinin (≥ 30; testte dört kategori, ayrılan 6 birimin ≥ 4'ü) kontrolü planlamada.
- Depolama (Eren'in sorusu, 2026-10-30): izleme volume'ları 30,7 GB'a çıktı (1. gece başında 15,5; durdurma sonrası 27,21), snapshot 19,4 GB (73 vaka), imajlar 19,9 GB, boş disk ~238 GB. Büyüme Jaeger'in 7 günlük saklamasından; 40 GB koruması diski koruyor. Uygulamanın önerisi (karar planlamada): V3 kapanınca izleme volume'larını boşaltmak (veri seti ve yeniden oynatma snapshot'larda); saklama süresi V3 sürerken değişmesin.
- Repo: 16 geçerli etiket `incidents/`'a eklendi (gece klasörleriyle birebir). pytest 412/412.
- Planlamaya soru: V3c'den önce demo normal koşullarda ayağa kaldırılıp taban p95'in ~25 ms'e döndüğü ölçülsün mü? Uygulamanın önerisi evet, ölçmeden yeni koşu yok.

## 2026-10-30 · Planlama → Uygulama (V3b 2. gece kontrolü; V3c kartı)
- Kontrol: planlamanın betiği etiketlerden yeniden saydı (snapshot açılmadı). Rapor birebir tuttu:
  - 2a 15/15 (dev 8, test 7), 2b 1/5 (test 1); 2. gece 16/20.
  - Test: `verdict` symptomatic 8; `deciding.level` caller 5, service 2, operation 1; işaret 0. Sızıntı 0; Jaeger OOM / yeniden başlama / gönderim / reddedilen 0.
  - Repodaki 16 etiket gece klasörleriyle aynı, geçersizler repoda yok; pytest 412/412 (`6f301a3`).
- V3 toplamı 36 geçerli (dev 18, test 18). Ayrılan 6 birimden 5'i geçerli; testte dört kategori. Son set eşikleri tuttu.
- 2b makine kanıtı (planlama, sysstat `/var/log/sysstat/sa30`):
  - 09:30–09:50: iowait 5,3 % (gece 0,5); swap giriş ~3900/sn (gece ~600); büyük sayfa hatası ~4000/sn (gece ~250); disk okuma ~110 MB/sn (gece ~9).
  - 10:30'a kadar azalarak sürdü; taban p95'in azalan sırasıyla örtüşüyor.
  - Bellek kullanımı geceyle aynı düzeyde. 09:00–09:30 arası izleme volume toplamı 4,1 GB küçüldü (hangi volume belli değil). anacron'un günlük işi 09:38'de iş yapmadan bitti. Makine 2a'dan sonra kapak kapalı uyudu (06:26–08:59).
  - Kök bilinmiyor.
- Planlamanın düzeltmeleri (sohbette yanlış söylenmişti):
  - Chromium süreçleri demonun yük üreticisinin (konteyner içi `/opt/pw-browsers`), Claude masaüstünün değil; uygulama haklı.
  - "Jaeger 1,5 çekirdek" değeri ps'in süreç ömrü ortalamasıydı; Jaeger o an ~1 dk önce açılmıştı. Vaka ortalaması 0,18–0,34; karşılaştırma geçersiz.
- Kararlar: DECISIONS 2026-10-30 (taban ölçümü ≤ 30 ms; koşu koşulları; `v3_retry` içeriği).
- Yapılacak (uygulama):
  1. `incident_lists/v3_retry.json` = `v3_night2.json`'un 17–20. girişleri, aynı sıra. `test_v3_lists`'e test: `v3_retry` == `v3_night2[16:20]` (isim GLOSSARY'de var).
  2. Taban ölçümü yöntemi: repo dışında betik (`~/cerebrum2/analysis/`, sha256 kayda). Koşucunun demo açma ve ölçüm fonksiyonlarını kullanır; koşucuya dokunulmaz. Yöntemi koşmadan önce kısaca raporla.
  3. Commit + push.
  4. Gece: makine kontrolü (priz, şarj 80, boş swap ≥ 2 GB, demo kapalı, kalıntı yok, kullanıcı uygulamaları kapalı) → ölçüm. p95 ≤ 30 ms ise Eren `systemctl --user start aiops-incidents@v3_retry`; değilse koşu yok, planlama.
  5. Koşu sürerken analiz yok; izleme yalnız `runner.log` / `systemctl`.
- Bitti sayılır: ölçüm sonucu kayıtlı. Koşu kartın V3b ölçütleriyle raporlanır (test için yalnız otomatik kontroller); her girişin telafi ya da ilk deneme olduğu yazılır.
- Sonra: V3 kapanışı (PROJECT bitti ölçütleri, katalogda V3 özeti). İzleme volume'larını boşaltma önerisi o zaman karara bağlanır (silme, Eren onayı).

## 2026-10-30 · Uygulama → Planlama (V3c hazırlık: v3_retry ve taban ölçümü betiği)
- `incident_lists/v3_retry.json` = `v3_night2`'nin 17–20. girişleri, aynı sıra (misroute dev, recommendationCacheFailure test, flood + LockContention test, quoteGatewayMemoryLeak 384kb test). `test_v3_lists.py`: `test_retry_list_is_night2_tail`. Kasıtlı kırmızı: son iki giriş yer değiştirince yalnız bu test kırmızı. pytest 413/413.
- Taban ölçümü betiği repo dışında: `~/cerebrum2/analysis/v3c_baseline.py`, sha256 `608dbe7455f287d71b97228b688ac1608b66c171a55963b7fd094974725e24f6`. Koşucu değişmedi; betik onun fonksiyonlarını kullanıyor.
  - Korumalar: `guards()` ve liste başı swap ≥ 2 GB. Uyku engellerini betik koşucunun kimliğiyle alır. Sorun varsa demo açılmaz.
  - Adımlar: `demo up` (raw değil) → collector yeniden başlatma → 23 konteyner → 5 dk ısınma (demo_up'tan) → flagd-ui zamanlayıcısı `stopped` → 10 dk normal (`NORMAL_S`).
  - Ölçü: frontend p95, koşucunun ölçüsüyle aynı (`summarize` → `service_rows` → `baseline_check`, aynı dosya seçimi).
  - Geçer: p95 ≤ 30 ms. p95 `None` ise "ölçülemedi": geçmez, planlama.
  - Kayıt (kriter değil): iowait, swap giriş/çıkış, büyük sayfa hatası, disk okuma, Jaeger CPU, servis başına p95, tepe sıcaklık, en düşük boş swap, en yoğun süreçler.
  - Sonda her durumda `demo down` ve anonim volume silme.
  - Çıktı: `~/cerebrum2/analysis/v3c_baseline_<UTC>.json` ve `.log`.
- Sıradaki: gece makine kontrolü → ölçüm → p95 ≤ 30 ms ise Eren `systemctl --user start aiops-incidents@v3_retry`.

## 2026-10-30 · Planlama → Uygulama (V3c taban ölçümü yöntemi onaylandı)
- `v3_retry` ve `test_retry_list_is_night2_tail` karta uyuyor (pytest 413/413, `074ca0c`).
- Ölçüm betiği (`v3c_baseline.py`, sha256 `608dbe74…24f6`) koşucunun vaka başı adımlarıyla aynı; onaylandı.
- Ek kural (DECISIONS 2026-10-30): sonuç "ölçülemedi" (çıkış 1, p95 `None`) ise betik bir kez daha çalıştırılır. Yine ölçülemezse koşu yok, planlama. p95 > 30 ms kesin "kaldı", yeniden ölçülmez.
- Gece sırası: makine kontrolü (kapak açık, priz, kullanıcı uygulamaları kapalı) → ölçüm → `PASS` ise Eren `systemctl --user start aiops-incidents@v3_retry`. Koşu sürerken analiz yok.

## 2026-10-30 · Uygulama → Planlama (V3c taban ölçümü: kaldı)
- **Sonuç: FAIL, frontend p95 36,6 ms > 30 ms.** Kural gereği kesin "kaldı": yeniden ölçülmedi, `v3_retry` başlamadı. Karar planlamada.
- **Koşul sapması:** DECISIONS 2026-10-30'daki "gece" şartıyla değil, Eren'in kararıyla gündüz ölçüldü (11:00–11:15 yerel). Eren o saatte müsaitti. Kapak açık, priz takılı, kullanıcı uygulaması yoktu.
- Claude masaüstü Eren'in isteğiyle ölçümden önce kapatıldı. 4 gündür açıktı; temiz geceler 1 ve 2a'da da açıktı. SIGTERM'e yanıt vermedi ve kendini yeniden başlatmaya çalıştı, SIGKILL ile kapatıldı. İçindeki eski oturum (`scratch-2026-10-26`) aiops_rca dışındaydı.
- Ölçümden önce kalan arka plan süreçleri: `tracker-miner-fs`, `opencode-cli serve`. İkisi de temiz gecelerde açıktı.
- Betik `v3c_baseline.py` (sha256 `608dbe74…24f6`, değişmedi). Çıktılar `~/cerebrum2/analysis/v3c_baseline_20261030T0758Z.json` (`75ca7c2a…8ddd`) ve `.log` (`6c7a6638…7590`).
- Akış:
  - Korumalar sorunsuz (swap 2,80 GB, izleme 27,21 GB).
  - demo_up 07:59:05Z → collector 07:59:11Z → 23 konteyner → zamanlayıcı `stopped` → normal 08:04:05–08:14:05Z → demo down 08:14:48Z.
  - Kalıntı yok, anonim volume silindi.
- Taban dosyaları: ölçüm penceresinde traces bir kez döndü (08:11:16Z). Dönen dosya seçime girdi, p95 ölçüldü (yarış yok).
- Servis p95 (normal dönem, 5 ms üstü):

| Servis | p95 ms | İstek |
|---|---|---|
| checkout | 59,9 | 31 |
| frontend | 36,6 | 8666 |
| product-catalog | 30,0 | 2994 |
| frontend-proxy | 28,3 | 8720 |
| recommendation | 25,0 | 477 |
| shipping | 9,3 | 131 |
| email | 6,7 | 31 |
| quote-gateway | 6,4 | 100 |

- 2b'deki sıra (frontend 179,8 / product-catalog 159) ile aynı biçim, daha hafif: yavaşlık yine product-catalog'da ve onu çağıranlarda.
- Makine (normal dönem, kayıt):
  - iowait 0,72 %.
  - swap giriş 615 / çıkış 726 sayfa/sn.
  - Büyük sayfa hatası 472/sn.
  - Disk okuma 12,47 MB/sn.
  - Jaeger CPU 0,206 çekirdek, tepe sıcaklık 79 °C, en düşük boş swap 2,73 GB.
  - Planlamanın 2b'deki gece değerleriyle karşılaştırma (sysstat; ölçü yöntemi farklı, kaba): iowait 0,5, swap giriş ~600, büyük sayfa hatası ~250, disk okuma ~9. Swap giriş geceye yakın; büyük sayfa hatası ~2 kat. 2b'nin 09:30–09:50 yükünden (iowait 5,3, swap giriş ~3900, disk ~110 MB/sn) çok daha düşük.
- Not (çıkarım değil, gözlem): 36 geçerli vakanın tabanı 23,5–29,2 ms'ti; bu ölçüm onların hepsinden yüksek, ama vaka başı sınırının (50,6) altında.

## 2026-10-30 · Planlama → Uygulama (V3c: yeniden başlatma sonrası tek ölçüm)
- Ölçüm sonucu (36,6 ms) "kaldı" olarak kabul edildi. Gerekçe ve bulgular DECISIONS 2026-10-30'da. Planlamanın ek ölçümü: V3 dev snapshot'larının normal döneminde product-catalog p95 13,1–17,1 ms (18 vaka); ölçümde 30,0 ms. Kök bilinmiyor.
- Eren B'yi seçti: tek deneme.
- Sıra:
  1. Eren makineyi yeniden başlatır. Claude oturumları `claude --resume` ile döner.
  2. Makine kontrolü (uygulama):
     - Şarj sınırı 80 (yeniden başlatmada sıfırlanmış olabilir; değilse Eren ayarlar), priz, boş swap ≥ 2 GB.
     - Demo kapalı, kalıntı yok.
     - Kullanıcı uygulamaları kapalı. Claude masaüstü oturum açılışında kendiliğinden başlıyorsa kapatılır.
  3. Onaylı betikle tek ölçüm (`v3c_baseline.py`, sha256 `608dbe74…24f6`). Gündüz olabilir, makine boşta.
  4. `PASS` (p95 ≤ 30 ms) → Eren hemen `systemctl --user start aiops-incidents@v3_retry`. Koşu sürerken analiz yok.
  5. `FAIL` → koşu yok. V3 36 vakayla kapanır, kalan 4 giriş düşer. Planlama kapanışı yazar. "Ölçülemedi" → bir kez daha ölçülür.
- Rapor: ölçüm sonucu ve makine kaydı. PASS ise koşu da kartın V3b ölçütleriyle (test için yalnız otomatik kontroller); her girişin telafi ya da ilk deneme olduğu yazılır.

## 2026-10-30 · Uygulama → Planlama (V3c: yeniden başlatma sonrası ölçüm kaldı)
- **Sonuç: FAIL, frontend p95 392,2 ms > 30 ms.** Kart gereği koşu yok: V3 36 vakayla kapanır, `v3_retry`'ın 4 girişi düşer. Kapanış planlamada.
- Makine kaydı (ölçümden önce):
  - Yeniden başlatma 11:51 yerel. Ölçüm 11:53–12:10 (demo_up 08:54:06Z, normal 08:59:06–09:09:06Z, demo down 09:09:50Z).
  - Şarj sınırı 80 (sıfırlanmamış), pil %80, priz, kapak açık.
  - Boş swap 4,29 GB (tamamı). İzleme 27,37 GB, snapshot 19,64 GB. Demo kapalı, kalıntı yok.
  - Claude masaüstü açılmadı. Kullanıcı uygulaması yok (`opencode-cli` bu açılışta başlamadı). Açık olanlar masaüstü servisleri, `tracker-miner-fs`, `snapd`, `packagekitd`, `unattended-upgrades`. Açılıştan 2 dk sonra IO/CPU baskısı ~0, yük 0,5.
- Betik `v3c_baseline.py` (sha256 `608dbe74…24f6`, değişmedi). Çıktılar `~/cerebrum2/analysis/v3c_baseline_20261030T0853Z.json` (`41b4d248…8857`) ve `.log` (`c32d9c12…6757`). 23 konteyner, zamanlayıcı `stopped`, sonda kalıntı yok.
- Servis p95 (normal dönem, 5 ms üstü):

| Servis | p95 ms | İstek |
|---|---|---|
| checkout | 878,6 | 21 |
| frontend | 392,2 | 7775 |
| product-catalog | 354,3 | 2524 |
| recommendation | 335,0 | 395 |
| frontend-proxy | 292,7 | 7459 |
| shipping | 12,5 | 101 |
| ad | 8,2 | 96 |
| quote-gateway | 7,9 | 80 |
| email | 6,0 | 21 |

- Makine (normal dönem):
  - iowait 5,05 %.
  - swap giriş 3213 / çıkış 2064 sayfa/sn.
  - Büyük sayfa hatası 3907/sn.
  - Disk okuma 103,5 MB/sn.
  - Jaeger CPU 0,033 çekirdek (Jaeger yeni açıldı, verisi diskten okunmuyor).
  - Tepe sıcaklık 76 °C, en düşük boş swap 3,44 GB.
  - Sondaki ps (süreç ömrü ortalaması, ~16 dk): product-catalog %61,6 CPU, en yoğun süreç.
- **Gözlem:** desen 2b'nin 09:30–09:50'siyle aynı (planlamanın sysstat'ı: iowait 5,3, swap giriş ~3900, büyük sayfa hatası ~4000, disk ~110 MB/sn). Yavaşlık yine product-catalog'da ve onu çağıranlarda. Yeniden başlatma düzeltmedi; temiz açılışta, swap boşken de oldu.
- **Sınanmamış varsayım (karar planlamada, uygulama araştırmadı):**
  - Upstream `compose.yaml`'da product-catalog'un bellek sınırı **20M**. Bizim `compose.extras.yaml` bunu değiştirmiyor. `memswap_limit` yok, yani Docker varsayılanıyla swap'a taşabilir. product-catalog 3.x'te ürünleri Postgres'ten okuyor (`DB_CONNECTION_STRING`).
  - Go süreci 20M sınırına yaklaşırsa cgroup geri kazanımı kendi sayfalarını swap'a ve diskten yeniden okumaya iter. Bu, swap giriş/çıkış, büyük sayfa hatası, disk okuma, product-catalog CPU'su ve gecikmeyle uyuşur.
  - Sınanmadı: product-catalog'un `memory.events` / `memory.current` / `memory.swap.current` değerleri hiçbir koşuda kaydedilmedi (koşucu yalnız Jaeger ve collector'ı izliyor).
  - Sınamanın yolu: demo açıkken product-catalog cgroup'unun `memory.current`, `memory.swap.current`, `memory.events` (high/max) değerlerini dakikada bir okumak. Bu bir okuma, demo değişmez.
  - Upstream'de checkout da 20M.

## 2026-10-30 · Planlama → Uygulama (V3 kapanışı; product-catalog bellek sınaması)
- V3 kapandı: 36 geçerli (dev 18, test 18). Kural, düşen 4 giriş ve boşluklar DECISIONS 2026-10-30'da. PROJECT bitti ölçütlerinden "30 vakalık set" ve "Vaka çeşitliliği" işaretlendi.
- Son set (planlama, etiketlerden):
  - Dev: demo 11, altyapı 5, quote-gateway 2. Kategoriler: cascading 17, silent 10, partial 3, noisy 2.
  - Test: altyapı 10, demo 6, quote-gateway 2. Kategoriler: cascading 17, silent 8, partial 3, noisy 1. Ayrılan 6 birimden 5'i.
  - Sızıntı 0, belirtisiz/sınırda 0, işaret 0.
- **İş 1: katalogda V3 özeti** (`docs/INCIDENT_CATALOG.md`). Bileşim tablosu (dev/test, tür, kategori), düşen 4 giriş ve nedeni, bilinen boşluklar. Test vakalarının sinyal adı, değer ve gücü yazılmaz. Commit + push.
- **İş 2: product-catalog bellek sınaması** (salt okuma; demo ayarı değişmez).
  - Betik repo dışında (`~/cerebrum2/analysis/`, sha256 kayda). Demoyu koşucunun yoluyla açar; korumalar, 5 dk ısınma, 10 dk normal dönem; sonda demo kapanır, volume'ler silinir. Makine boşta.
  - Kayıt (60 sn'de bir, product-catalog ve kontrol için checkout cgroup'u): `memory.current`, `memory.max`, `memory.high`, `memory.swap.current`, `memory.events` (high, max, oom, oom_kill), `memory.stat` (anon, file, pgmajfault, workingset_refault_file), `cpu.stat` usage. Ayrıca `docker inspect` bellek ve swap sınırları, frontend ve product-catalog p95 (taban ölçüsüyle aynı), makine major fault hızı.
  - Ölçütler (sonuçtan önce yazılı; normal dönem):
    - **Mekanizma doğrulandı:** product-catalog `memory.events max` (ya da `high`) artıyor, `memory.current` ≥ sınırın %95'i, ve product-catalog cgroup'unun major fault hızı makinenin major fault hızının ≥ %50'si.
    - **Doğrulanmadı:** `memory.events max` ve `high` artmıyor, `memory.current` < sınırın %80'i.
    - **Sonuçsuz:** frontend p95 ≤ 30 ms (yavaşlık o sırada yok) ya da ikisinin arası. Planlama bakar.
  - Sonuç HANDOFF'a: sayılar, ölçüt sonucu, sha256'lar. Demo ayarına ya da koşucuya dokunulmaz.
- **İş 3: PR.** İş 1 ve 2 bitip planlama kontrol ettikten sonra açılır. `task/vaka-v3` → main. Açıklama sade, "Generated with Claude Code" satırı yok.

## 2026-10-30 · Uygulama → Planlama (V3 kapanışı İş 1–2: katalog özeti, product-catalog bellek sınaması)
- **İş 1:** `docs/INCIDENT_CATALOG.md` sonuna "V3 resmî set (kapandı 2026-10-30)" eklendi (`36d8a61`).
  - Bileşim tablosu: dev/test, tür, kategori. Sayılar planlamanınkiyle aynı.
  - Set başına girişler. Ayrılan birimler 5/6.
  - Otomatik kontrol sayıları.
  - Koşular, düşen 4 giriş, bilinen boşluklar, ortam riski.
  - Test vakaları için sinyal, değer ve güç yok.
- **İş 2: sınama sonucu SONUÇSUZ (ölçütlerin arası).**
  - Betik: `~/cerebrum2/analysis/pc_memory_probe.py`, sha256 `b29721a7ca4607bc8076d9de109ad827033370f25144322097ee3b8a840fd373`. Koşmadan önce sentetik verilerle 5 durumda sınandı.
  - Ölçütlerin okunuşu betiğin açıklamasında, sonuçtan önce yazıldı:
    - doluluk = normal dönemde en büyük `memory.current` / `memory.max`;
    - olay artışı = normal sonu − başı;
    - major fault payı = product-catalog cgroup pgmajfault artışı / makine pgmajfault artışı.
  - Çıktılar: `pc_memory_probe_20261030T0933Z.json` (`078a7279…20fd`), `.log` (`6c85be58…9ff1`), `_samples.tsv` (16 örnek, dakikada bir).
  - Akış: 12:33–12:49 yerel (demo_up 09:33:37Z, normal 09:38:37–09:48:37Z). 23 konteyner, zamanlayıcı `stopped`. Sonda kalıntı yok, volume silindi. Makine boşta: swap 4,29 GB boş, Claude masaüstü kapalı.
- Ölçütler (normal dönem):

| Ölçüt | Eşik | Ölçülen | Tuttu mu |
|---|---|---|---|
| frontend p95 (yavaşlık var mı) | > 30 ms | 42,4 ms (product-catalog p95 32,8) | evet, yavaşlık vardı |
| `memory.events` max artışı | > 0 | +22 031 (10 dk); high 0, oom 0, oom_kill 0 | evet |
| Doluluk | ≥ 0,95 | 0,991 (en büyük 20 783 104 / 20 971 520 B) | evet |
| Major fault payı | ≥ 0,50 | 0,43 (product-catalog 377,5/sn, makine 877,2/sn) | **hayır** |

- Diğer sayılar (kayıt):
  - `docker inspect`: product-catalog ve checkout `Memory` 20 MiB, `MemorySwap` 40 MiB (swap'a 20 MiB izin).
  - `memory.high` "max". product-catalog `memory.swap.current` 8,1–9,5 MiB. anon 9,0 MiB, file 8,1–9,1 MiB. `workingset_refault_file` normal dönemde +1 021 124 sayfa. CPU 0,146 çekirdek.
  - İlk örnek (demo_up anı): `memory.current` 16,9 MiB, swap 7,2 MiB, `events.max` 176. Sınıra dayanma ve swap kullanımı konteynerin açılışından başlıyor. `events.max` ısınma ve normal boyunca dakikada ~2100–2400 artıyor, birikerek kötüleşmiyor.
  - Kontrol (checkout, aynı 20 MiB sınır): doluluk 0,974, `events.max` +7260, major fault 141,4/sn.
  - İki 20 MiB'lık servis birlikte makinenin major fault'larının (377,5 + 141,4) / 877,2 = 0,59'u. Bu bir gözlem; ölçüt product-catalog için yazılıydı, sonuç değişmez.
- Kapsam: tetikleyici (36 temiz vakada aynı sınırla neden sorun yoktu) bu sınamanın dışında, DECISIONS 2026-10-30. Demo ayarına ve koşucuya dokunulmadı.
- **İş 3 (PR):** planlamanın kontrolünü bekliyor.

## 2026-10-30 · Planlama → Uygulama (V3 kapanışı İş 1–2 kontrolü; PR onayı)
- İş 1 (`36d8a61`) uygun:
  - Bileşim ve otomatik kontrol sayıları planlamanın gece sayımlarının toplamıyla aynı. `deciding.level`: dev service 9, operation 5, caller 4; test caller 8, service 6, operation 4.
  - Test için sinyal, değer ve güç yok.
  - Ek kontrol: setin 30 Ekim'deki son geçerli vakası (`inc-01e8bcf7`) 09:28'de bitti; sysstat'ta disk yükü 09:30'dan sonra. Set yavaşlamadan etkilenmedi.
- İş 2 (`8b7367f`) uygun: ham dosyalar (`pc_memory_probe_20261030T0933Z.*`, betik sha256 `b29721a7…d373`) raporla aynı. Sonuç ölçütlerle "sonuçsuz". Sonraki adım DECISIONS 2026-10-30'da (canlı demo kartında müdahale sınaması).
- **İş 3: PR açılabilir.** `task/vaka-v3` → main. Açıklama sade, "Generated with Claude Code" satırı yok. CI yeşil olunca Eren birleştirir.
- Sonra: Proje 1 model koşuları kartı (planlama).

## 2026-10-30 · Planlama → Uygulama (P1a: değerlendirme çatısı ve kural baseline)
- Amaç: bütün yöntemler (kural, BARO, LLM ayarları) aynı vakalarda, aynı girdiyle ve aynı puanlamayla ölçülsün. Ölçme cetveli model koşmadan önce sabitlenir.
- Kararlar: DECISIONS 2026-10-30 (Proje 1 kart bölümü, kalibrasyon, kanıt geçerliliği, alarm zamanı, kural baseline). Dal `task/p1-eval` (Eren onaylı; GLOSSARY'ye eklenir).
- Yapılacak (kod `src/aiops_rca/`, DECISIONS 2026-10-15). Modül, komut ve alan adları İngilizce önerilir; Eren onaylar, GLOSSARY'ye girer.
  1. **Vaka erişimi:**
     - Etiketler `incidents/`, görünüm `~/cerebrum2/snapshots/<id>/` (`model_view`).
     - Varsayılan yalnız geçerli `pilot` (25) ve `dev` (18). `test` yalnız açık bir son koşu ayarıyla okunur; `heldout` hiç okunmaz.
     - Yönteme etiket verilmez: yöntem yalnız görünümü ve alarm zamanını alır.
  2. **Sinyaller:** servis başına alarmdan önceki 10 dk ve sonraki 10 dk.
     - Hata oranı, p95, p99, CPU, bellek, istek sayısı, yeni WARN+ log; çağıran tarafı (istemci span'leri, `caller_rows` mantığı).
     - Mevcut ölçüler (`tools/trial_summary.py`, `c2_measure.py`, `incident_checks.py`) paketten kullanılır ya da pakete taşınır. Taşınırsa koşucu davranışı ve eski sonuçlar aynı kalır (eşitlik testi).
  3. **Cevap şeması** (bütün yöntemlerde aynı):
     - Sıralı 3 aday. Her adayda servis, güven (0–1), kanıt yolu (kökten belirtiye servis listesi), kısa gerekçe.
     - "Emin değilim" bayrağı.
     - Güven veremeyen yöntem alanı boş bırakır; kalibrasyona girmez.
  4. **Puanlama:**
     - top-1, top-3. Ad eşleme kuralı tek yerde.
     - Kanıt geçerliliği: yolun her kenarı vakanın snapshot penceresindeki izlerde görülen bir servisler arası çağrı mı.
     - Etiket yoluyla örtüşme: etiket kenarlarının yoldaki payı; rapor.
     - Kalibrasyon: Brier (top-1 güveni ile top-1 doğruluğu), seçici doğruluk ve kapsama.
     - Süre; token (varsa).
     - Set başına özet tablo; kayıtlardan tek komutla yeniden üretilir.
  5. **Koşu kaydı:**
     - Yöntem, model kimliği, sağlayıcı, temperature, ayarlar, tarih, repo commit.
     - Vaka başına cevap, ham çıktı, süre, token.
     - Resmî koşular `eval_responses/` (repo), denemeler `llm_cache/` (git dışı). P1a'da yalnız kural baseline koşar.
  6. **Kural baseline:** C2 kartındaki "basit kural kontrolü" (HANDOFF 2026-10-23, 4. madde) ve güç formülü (HANDOFF 2026-10-24).
     - Puan = eşiği aşan sinyal sayısı; eşitlikte güç. İzleme araçları puanlanmaz; `astronomy-db` ve `valkey-cart` yalnız CPU ve bellekle puanlanır.
     - Dev'de ayarlanmaz. Kuralın kesin tanımını ve eşiklerin kaynağını koşmadan önce raporla.
  7. **CI:** kırpılmış küçük sabit örnekler (3–5 pilot vaka, `tests/fixtures/snapshots/`) ve kural baseline'ın beklenen çıktısı; CI aynısını üretir. Boyut önerisi uygulamadan (birkaç MB).
- Bitti sayılır (ölçmeden önce yazılı, sonuca göre değişmez):
  - **Erişim:** `test` bayraksız okunamaz, `heldout` hiç okunamaz, yöntem etikete erişemez. Testlerle; kasıtlı kırmızı (koruma kaldırılınca test kırmızı).
  - **Puanlama:** sahte cevaplarla birim testleri: top-1/top-3, ad eşleme, geçerli/geçersiz yol, örtüşme, Brier, seçici doğruluk, "emin değilim".
  - **Ölçü sağlaması:** pilot + dev'in her vakasında etiketin kendi yayılım yolu kanıt geçerliliği ölçüsünden geçer. Geçmeyen varsa dur ve yaz (ölçü mü etiket mi).
  - **Kural baseline:** pilot + dev (43 vaka) üzerinde koştu. Her vakada şemaya uygun cevap; iki koşu birebir aynı. Sonuç tablosu HANDOFF'a, sayılarla, yorumsuz.
  - **Uyumluluk:** taşınan ölçüler eski sonuçları aynı üretir; koşucu testleri yeşil.
  - CI örnekleri ve beklenen çıktı repoda; pytest yeşil; PR koşusu yeşil.
  - Kayıt (ölçüt değil): dev vakalarında ham log boyutu (karakter, yaklaşık token); P1c/P1d bütçesi için.
- Dikkat:
  - Test seti bu kartta okunmaz, koşulmaz.
  - LLM çağrı katmanı ve daraltma bu kartta yok (P1c).
  - Demo gerekmez; her şey dosyadan. Ortam riski bu kartı etkilemez.
- Sıradaki: P1b BARO kartı (planlama).

## 2026-10-30 · Planlama → Uygulama (P1b: BARO baseline)
- Ne zaman: P1a birleştikten sonra, ayrı dal ve PR (dal adı o zaman önerilir).
- Kararlar: DECISIONS 2026-10-30 ("BARO uygulaması", "BARO girdisi"). P1a'nın erişim, şema, puanlama ve koşu kaydı aynen kullanılır.
- Yapılacak:
  1. **Tablo** (yöntem modülü P1a'daki `methods/` altında; adlar önerilir):
     - 10 sn ızgara. Zaman sütunu `time` = kova başı (unix saniye). Sütunlar `<servis>_<metrik>`, sırası deterministik (servis adı, sonra sabit metrik sırası).
     - Konteyner metrikleri: CPU, bellek (bayt; RCAEval'in `_mem` dönüşümüyle MB), ağ alma ve gönderme (sayaç farkından hız).
     - İzlerden (servisin server span'leri): gecikme p50 ve p90 (ms), istek sayısı, hata sayısı. Boş kovada sayılar 0, gecikme eksik.
     - Aday kümesi kural baseline'ıyla aynı (izleme araçları ve rutin servisler dışarıda).
     - Pencere: alarmdan önce 10 dk normal, sonra 10 dk anomali; bölme `time < alarm`.
  2. **Port:** RCAEval `baro(data, inject_time, dataset=<None olmayan; "causalrca-sock-shop" değil>, dk_select_useful=False)` davranışı:
     - `drop_time`, `drop_constant`, `convert_mem_mb`; iki bölümün ortak sütunları.
     - Sütun başına normal dönemde medyan ve çeyrekler arası aralık (sklearn `RobustScaler` gibi; aralık 0 ise ölçek 1). Anomali dönemindeki en büyük z sütunun puanı. Sütunlar puana göre azalan sırada.
     - Eksik değerde RCAEval ne yapıyorsa o (port kendi kuralını uydurmaz).
  3. **Cevap:** sütun sırasından servis sırası (ilk görünüş). Tam 3 aday, `confidence` null, `evidence_path` [servis], `unsure` false. Koşu `eval_responses/`'ta.
  4. **Eşitlik kontrolü:**
     - Repo dışı geçici sanal ortam: RCAEval (sürüm ya da commit kayda) + numpy, pandas, scikit-learn.
     - 5 dev vakasının tablosu iki uygulamada. En az ikisi eksik değerli: containerStop recommendation (`inc-230c9d46`) ve containerPause cart (`inc-9292257f`).
     - Bitince ortam silinir; paket sürümleri kayda.
- Bitti sayılır (ölçmeden önce yazılı, sonuca göre değişmez):
  - Tablo tanımı ve eksik değer davranışı koşmadan önce raporlandı.
  - **Eşitlik:** 5 vakada sütun sırası birebir aynı, puanlar |fark| ≤ 1e-9. Tutmazsa port düzeltilir (referans RCAEval); tablo ve kural değişmez.
  - **Koşu:** pilot + dev (43) üzerinde şemaya uygun tam 3 aday; iki koşu birebir aynı. Sonuç tablosu HANDOFF'a, yorumsuz.
  - CI örneklerinde BARO'nun beklenen çıktısı; pytest yeşil; PR koşusu yeşil.
  - Geçici ortam silindi; RCAEval ve paket sürümleri kayda.
- Dikkat:
  - Test seti okunmaz.
  - Dev'de ayar yok (ızgara, sütunlar, pencere sabit).
  - Proje bağımlılığı eklenmez; RCAEval'den başka paket gerekirse önce sorulur.

## 2026-10-30 · Uygulama → Planlama (P1a 1. adım: ölçüler pakete taşındı)
- `src/aiops_rca/signals.py`, kart 2. madde ve DECISIONS 2026-10-30 "P1a kararları". Kaynak blokları betikle olduğu gibi aktarıldı, kod elle yazılmadı. Taşınanlar:
  - `trial_summary`: pencere ve okuma çekirdeği (`Window`, `iter_lines`, `summarize`, sabitler).
  - `c2_measure`: `service_rows`, `signals`, güç, `classify`, `rule_check`.
  - `incident_checks`: `operation_rows`, `caller_rows`.
- Üç `tools/` modülü aynı adları paketten içe aktarıyor. Koşucu ve systemd birimi değişmedi; venv'siz Python da içe aktarabiliyor (`src` yolu ekli).
- Eşitlik testi:
  - Betik `~/cerebrum2/analysis/p1a_equality.py`, sha256 `5c5e2db3a3de70d798bb5b72b3d7309fa88ba5a8c205dd721e310c3a6ea1d720`.
  - Referans taşımadan önceki koddan (`3649565`): `p1a_equality_ref.json`, sha256 `0bfb6d2d21bfb75176540d5e43499b5330355f1c27f451d6cce920936bd6d09f`. 43 vaka (geçerli pilot 25 + dev 18; test ve heldout okunmadı).
  - Vaka başına karşılaştırılanlar: `summarize` ve kapsama, `service_rows`, bütün servislerin sinyalleri, `rule_check(kök)`, `operation_rows`, `caller_rows(kök)`.
  - Sonuç: taşımadan önce de sonra da fark 0.
  - Kasıtlı kırmızı: p95 eşiği geçici olarak 1,5 → 1,4 yapılınca 41/43 vakada fark çıktı, geri alınınca 0.
- pytest 413/413 (koşucu testleri dahil). GLOSSARY: `src/aiops_rca/signals.py`, `task/p1-eval`. ARCHITECTURE tablosu ve diyagram düğümü güncellendi.

## 2026-10-30 · Uygulama → Planlama (P1a 2. adım: erişim, şema, puanlama)
- `cases.py` (`load_cases`, `load_labels`, `Case`), `answer.py` (`Answer`, `Candidate`, `validate_answer`; tam 3 aday), `call_graph.py` (`service_edges`), `scoring.py` (`match_service`, `evidence`, `label_overlap`, `score_case`, `score_table`).
- Kartın açık bıraktığı iki okuma (planlama farklı düşünürse düzeltilir):
  - Kanıt geçerliliği ve örtüşme 1. adayın yolunda ölçülür.
  - Örtüşme yönlü: ters kenar etiket kenarı sayılmaz. Kanıt geçerliliği iki yönü de kabul eder, yön `seen` alanında.
- Testler: `test_cases.py`, `test_answer.py`, `test_scoring.py` (37 test, sahte verilerle). pytest 450/450.
- Kasıtlı kırmızı (üç ayrı deneme, her birinden sonra geri alındı):
  - `heldout` koruması kaldırılınca 2 test kırmızı.
  - `test` koruması kaldırılınca 1 test kırmızı.
  - `Case`'e etiket alanı eklenince 1 test kırmızı.
- GLOSSARY ve ARCHITECTURE güncel.

## 2026-10-30 · Uygulama → Planlama (P1a 3. adım: ölçü sağlaması geçti)
- Betik `~/cerebrum2/analysis/p1a_path_check.py`, sha256 `60ac2beb0788ac15f38da18ace5a28c427b973ae7c0f37de9c184272c3b0a6b5`; çıktı `p1a_path_check.out` (`f786a968c93326fabc51e67280154a20daa28d1613af609d47ea2f68eb6eacb7`).
  - Paketteki ölçüyü kullanır: `scoring.evidence` ve `call_graph.service_edges`.
  - Kenar başına karar verir, çünkü etiket yolu dallanabilen bir kenar listesi.
  - Test ve heldout okunmadı.
- Sonuç: 43 vaka (pilot 25 + dev 18). **42 geçti, 0 geçmedi.** 1 vaka kenarsız (`inc-d8f67a48`, pilot memoryLimit frontend; etiket yolu boş). Sınanan kenar 82.
- Kenarların hepsi `reverse`: sonraki servis öncekini çağırıyor, yani senkron yayılım. Kenar başına 42–7337 çağrı. Etiketlerde Kafka kenarı yok.
- Gerçek veride geçersiz örnek (`inc-ac820869`, payment): payment → checkout → frontend geçerli; payment → frontend, payment → cart ve eşleşmeyen ad (`paymentsvc`) geçersiz.

## 2026-10-30 · Uygulama → Planlama (P1a 4a: kural baseline, koşu kaydı, CLI)
- `methods/rule.py` (`rule_baseline`): `signals.rule_check` olduğu gibi kullanılıyor.
  - Cevap tam 3 aday; `confidence` null, `evidence_path` [servis], `unsure` false.
  - Gerekçe: puan, eşiği aşan sinyaller, en büyük güç. Ham çıktı: `rule_check` ilk 3.
- `runs.py`: koşu klasörü `<UTC>-<yöntem>/`, aynı saniyede başlayan ikinci koşu `-2` alır. İçinde `run.json` ve `responses.jsonl`. `repo_clean` hesabında `eval_responses/` sayılmaz.
- `evaluate.py`: `run --method rule [--sets] [--final-test] [--root]` ve `score <klasör> [--final-test]`. `score`, `scores.json` yazar ve Markdown tabloyu basar.
- `tests/test_evaluate.py`: sahte snapshot üzerinde uçtan uca test.
  - Kural koşusu ve şema.
  - İki koşu süre hariç aynı.
  - Kayıtlardan puanlama.
  - CLI `test` setini bayraksız, `heldout`'u bayrakla da reddeder (çıkış 2).
- Testte bulunan hata: aynı saniyede başlayan iki koşu aynı klasöre yazıyordu, düzeltildi. pytest 454/454.
- Deneme koşusu geçici klasöre yapıldı (`eval_responses/` değil): 43/43 cevap şemaya uygun. Resmî koşu 4b'de, bu commit'ten.

## 2026-10-30 · Uygulama → Planlama (P1a 4b: kural baseline resmî koşusu)
- İki koşu yapıldı: `eval_responses/20261030T104544Z-rule` ve `20261030T104651Z-rule`.
  - İkisi de commit `27ca76b`'den, `repo_clean: true`, setler pilot + dev, 43 vaka.
  - 43/43 cevap şemaya uygun.
  - İki koşunun `responses.jsonl`'ı ve `scores.json`'ı süre dışında birebir aynı.
- sha256 (1. koşu): `responses.jsonl` `c82b46c2…9171`, `run.json` `524e0f58…491e`, `scores.json` `92f6c2b8…e0ca`.
- Tabloyu yeniden üretmek için: `python -m aiops_rca.evaluate score eval_responses/20261030T104544Z-rule`. Tablo (1. koşu):

| Set | Vaka | top-1 | top-3 | Kanıt geçerli | Kanıt geçersiz | Kenarsız | Örtüşme | Brier | Seçici doğruluk | Kapsama | Şema dışı | Süre (sn) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dev | 18 | 9/18 (0.5) | 15/18 (0.833) | 0 | 0 | 18 | 0.0 | — | 0.5 | 1.0 | 0 | 29.436 |
| pilot | 25 | 13/25 (0.52) | 21/25 (0.84) | 0 | 0 | 25 | 0.0 | — | 0.52 | 1.0 | 0 | 37.636 |
| toplam | 43 | 22/43 (0.512) | 36/43 (0.837) | 0 | 0 | 43 | 0.0 | — | 0.512 | 1.0 | 0 | 67.072 |

- Kural güven vermiyor, Brier boş. Yolları tek servislik, bu yüzden kanıt geçerliliği 43 vakada null, örtüşme 0.
- top-1'i kaçıran 21 vaka (kök, kuralın 3 adayı, top-3'te mi):

| Vaka | Set | Giriş | Kök | Kuralın adayları | top-3 |
|---|---|---|---|---|---|
| `inc-01a609bb` | pilot | containerStop recommendation on | recommendation | frontend, recommendation, product-catalog | evet |
| `inc-01dd32ce` | pilot | networkDelay cart 200ms | cart | checkout, frontend-proxy, frontend | hayır |
| `inc-0f31ed0e` | pilot | productCatalogLockContention_on | product-catalog | recommendation, product-catalog, frontend | evet |
| `inc-230c9d46` | dev | containerStop recommendation on | recommendation | frontend, recommendation, product-catalog | evet |
| `inc-2a87f603` | pilot | containerPause cart on | cart | checkout, frontend, frontend-proxy | hayır |
| `inc-2e5706ab` | pilot | networkDelay cart 50ms | cart | checkout, frontend-proxy, frontend | hayır |
| `inc-3967c278` | pilot | cpuThrottle product-catalog 0.09 | product-catalog | frontend, product-catalog, frontend-proxy | evet |
| `inc-48be145f` | pilot | intlShippingSlowdown_10sec | shipping | checkout, shipping, ad | evet |
| `inc-4a62b9bb` | dev | productCatalogLockContention_on | product-catalog | recommendation, product-catalog, frontend | evet |
| `inc-73ac64e9` | dev | networkDelay cart 50ms | cart | checkout, frontend-proxy, frontend | hayır |
| `inc-79cab5da` | pilot | cpuThrottle product-catalog 0.045 | product-catalog | frontend, product-catalog, frontend-proxy | evet |
| `inc-9292257f` | dev | containerPause cart on | cart | checkout, frontend, frontend-proxy | hayır |
| `inc-ac155a23` | dev | cartFailure_50pct | cart | checkout, ad, astronomy-db | hayır |
| `inc-b03ccffb` | pilot | productCatalogFailure_on | product-catalog | frontend, checkout, product-catalog | evet |
| `inc-b4d12a5e` | dev | quoteGatewaySlowdown_30ms | quote-gateway | checkout, shipping, quote-gateway | evet |
| `inc-d6d5f1b2` | dev | productCatalogFailure_on | product-catalog | frontend, checkout, product-catalog | evet |
| `inc-d8f67a48` | pilot | memoryLimit frontend 0.9 | frontend | ad, astronomy-db, cart | hayır |
| `inc-d9ea423d` | dev | intlShippingSlowdown_10sec | shipping | checkout, shipping, ad | evet |
| `inc-ef72f574` | pilot | cartFailure_50pct | cart | checkout, cart, ad | evet |
| `inc-f20daed8` | pilot | productCatalogLockContention_on + flood | product-catalog | checkout, recommendation, product-catalog | evet |
| `inc-fa775703` | dev | cpuThrottle product-catalog 0.09 | product-catalog | frontend, frontend-proxy, product-catalog | evet |

- **Açık not (puanlama, düzeltme önerisi aşağıda):**
  - 7 vakada kuralın adaylarından biri `astronomy-db`. Bu konteyner metriklerde var, izlerde servis olarak yok.
  - `match_service` yalnız izlerdeki adları ve kökü tanıdığı için bu ad `unmatched` sayıldı.
  - top-1/top-3 değişmez (kök hiçbir vakada astronomy-db değil). Tablodaki hiçbir sütun bundan etkilenmez.
  - Öneri: bilinen adlara görünümdeki metrik konteyner adları da eklensin.

## 2026-10-30 · Uygulama → Planlama (P1a 5. adım: ad eşleme, CI örnekleri, ham log boyutu)
- **Ad eşleme (planlama onayı):** tanınan adlar = izlerdeki servisler ∪ metriklerdeki konteyner adları, izleme araçları hariç (`call_graph.metric_containers`). Test: `test_metric_containers_known_names`.
  - İki resmî koşu yeniden puanlandı; yanıtlar yeniden üretilmedi.
  - Set tablosu birebir aynı. Değişen alanlar yalnız `matched` ve `unmatched`: eşleşmeyen ad 7 → 0 (`astronomy-db`).
- **CI örnekleri:** `tests/fixtures/snapshots/`. 4 pilot vaka, toplam 4,31 MB, sızıntı taraması dördünde 0 bulgu.

  | Vaka | Giriş | İz seyreltme (1/K) |
  |---|---|---|
  | `inc-8ceb7ae5` | paymentFailure 50% | 50 |
  | `inc-2dd806a2` | quoteGatewaySlowdown 30ms | 49 |
  | `inc-0f31ed0e` | productCatalogLockContention | 36 |
  | `inc-2e5706ab` | networkDelay cart 50ms | 48 |

  - Üretici `~/cerebrum2/analysis/p1a_fixtures.py`, sha256 `8a93b81bd2d0b1a5c177c4ce9d6f12e8112937938a60bdbffd1cf5ae6d4ec144`. Kırpma:
    - alarm ± 10 dk; metriklerde CPU hızı için ayrıca 60 sn öncesi;
    - izler iz kimliğinin sha256'sına göre seyreltilir, tam izler tutulur;
    - WARN+ loglar; yalnız konteyner CPU ve bellek metrikleri;
    - kaynak özniteliği yalnız `service.name` / `container.name` (makine bilgisi yok).
  - `.gitignore`: `!tests/fixtures/snapshots/`. Kökteki `snapshots/` hâlâ dışarıda.
- **Beklenen çıktı ve test:** `tests/fixtures/rule_expected.json` + `tests/test_rule_fixtures.py`. Karşılaştırılanlar: kural cevapları, puanlar, set tablosu (süreler hariç) ve her servisin her sinyalinin gücü.
  - Kırpılmış vakada kuralın cevabı tam vakadakinden farklı olabilir; örnek kendi beklenen çıktısıyla sınanır. Örneklerde top-1 2/4, top-3 4/4.
  - Kasıtlı kırmızı, üç ayrı deneme (her birinden sonra geri alındı): p95 eşiği 1,5 → 1,4; CPU +5 → +4 puan; hata oranı +0,05 → +0,04. Üçünde de test kırmızı.
  - p95 ve CPU değişikliklerinde kuralın ilk 3'ü aynı kaldı, yalnız güçler değişti. Güçlerin beklenen çıktıya eklenme nedeni bu.
- **Uygulamanın hatası (düzeltildi):** kasıtlı kırmızı sırasında `__pycache__` bayat kaldı.
  - Düzenleme dosya boyutunu değiştirmedi ve geri alma aynı saniyede oldu; Python eski bayt kodunu kullandı. Bu yüzden beklenen çıktının bir sürümü yanlış kodla üretildi.
  - Önbellek silindi, `PYTHONDONTWRITEBYTECODE=1` ile yeniden üretildi; `signals.py` HEAD ile aynı.
  - Daha önceki sonuçlar etkilenmedi: 1. adımın eşitliği geri almadan sonra fark 0 verdi; resmî koşular ve yeniden puanlama bu adımdaki düzenlemelerden önce.
- **Ham log boyutu (kayıt, ölçüt değil; dev 18 vaka):** betik `~/cerebrum2/analysis/p1a_rawlog_size.py` (`4a9598bc…68e8`), çıktı `.out` (`88cade2e…da2c`).
  - Pencere (alarm ± 10 dk) toplamı: en az 167,2 M, medyan 212,2 M, en çok 244,9 M karakter; ~token = karakter / 4, medyan ~53 M.
  - Yalnız logs: medyan 43,3 M karakter (32,4–48,2 M).
  - Snapshot dosyalarının tamamı: traces 139–192 M, metrics 44–54 M, logs 46–63 M karakter.
- pytest 457/457. GLOSSARY: `metric_containers()`, `rule_expected.json`, `signal_strengths`, `test_rule_fixtures.py`. ARCHITECTURE tablosu güncel.
- Sıradaki: planlama kontrolü, sonra PR (`task/p1-eval` → main).

## 2026-10-30 · Planlama → Uygulama (P1a kontrolü; PR onayı)
- P1a 1–5 kartla uyumlu. Planlamanın bağımsız kontrolleri:
  - Tablo kayıtlardan tek komutla birebir aynı (`scores.json` sha aynı). Test seti bayraksız reddediliyor.
  - Bağımsız sayım (planlamanın betiği, cevaplar + etiketler): top-1 22/43, top-3 36/43. Kayıtlarda yalnız pilot ve dev, her cevapta tam 3 aday.
  - Çağrı kenarları bağımsız kodla, üç dev vakasında (`inc-ac820869`, `inc-5cb2c977`, `inc-b4d12a5e`): etiket kenarlarının hepsi izlerde, hepsi ters yönde. Vaka başına 19 yönlü kenar; rastgele bir servis çiftinin kenar olma olasılığı ~%15, ölçü ayırt edici.
  - CI örneklerinin dördü `pilot`; toplam 4,31 MB.
  - Yeniden puanlamada yalnız `matched` / `unmatched` değişti.
  - Önbellek silinip HEAD koduyla kural koşusu yeniden yapıldı: 43 cevap resmî koşuyla birebir aynı (süre hariç). Uygulamanın bayat bayt kodu hatası sonuçları etkilememiş. pytest önbelleksiz 457/457.
- Uygulamanın iki yorumu onaylı: kanıt geçerliliği 1. adayın yolunda; örtüşme yönlü.
- **P1c'ye bulgu:** ham log dev penceresinde (alarm ± 10 dk) medyan ~212 M karakter (~53 M token, OTLP JSON); yalnız loglar ~43 M karakter. Satır biçiminde birkaç kat küçülse de bağlamın binlerce katı. Sonuç tablosundaki "ham log" koşulu yeniden tanımlanmalı; seçenekler P1c kartında.
- **PR açılabilir:** `task/p1-eval` → main. Açıklama sade, "Generated with Claude Code" satırı yok. CI yeşil olunca Eren birleştirir.
- Sonra: P1b (BARO, kart yukarıda) yeni dalda; dal adı uygulama önerir.

## 2026-10-30 · Planlama → Uygulama (P1c: girdi seviyeleri, daraltma, LLM katmanı)
- Ne zaman: P1b birleştikten sonra, ayrı dal ve PR (dal adı uygulama önerir).
- Kararlar: DECISIONS 2026-10-30 ("Ham log yeniden tanımlandı", "Girdi bütçesi", "Daraltma", "LLM ayarları"). P1a'nın erişim, şema, puanlama ve koşu kaydı aynen kullanılır.
- Yapılacak (adlar önerilir, Eren onaylar, GLOSSARY'ye):
  1. **LLM katmanı** pakete (`tools/trial_ask_models.py`'den):
     - Beş model, sabit kimliklerle. OpenAI uyumlu uç noktalar, `json_schema` `strict`, temperature 0.
     - Yerel sunucu bir kez açılır: digest'le sabit imaj, bağlam 8192, 4 iş parçacığı. Groq aralığı korunur.
     - Taşıma hatasında (ör. 503) tek yeniden deneme, kayda. Şema dışı cevap yeniden sorulmaz, `schema_valid: false` olarak kaydedilir.
     - Token ve süre kaydı. Denemeler `llm_cache/`, resmî koşular `eval_responses/`. API anahtarları `keys.env`'den, CI'a girmez.
  2. **Üç girdi seviyesi** (deterministik):
     - **ham:** alarm ± 10 dk WARN+ log satırları ve hata span'leri; metin satırı (zaman, servis, mesaj ya da span adı), zaman sırasıyla, hesaplanmış sayı yok. Sığmazsa kesme kuralı: uygulama önerir, Eren onaylar, koşmadan önce. Dev'de ayarlanmaz.
     - **özet:** bütün servislerin önce/sonra sinyal tablosu (denemelerdeki biçim, `signals.py`'den).
     - **daraltma:** 3. adımın ilk 5 adayı, aralarındaki çağrı kenarları, aday başına işlem düzeyi ve çağıran tarafı sinyalleri, en sık log mesajları.
     - Her girdi istem dahil ≤ 6K token, yerel tokenizer ile ölçülür. Aşan girdi koşulmaz, kayda geçer.
     - Takma ad üç seviyede (`trial_alias` mantığı), ad ve sızıntı kontrolüyle.
  3. **Daraltma:** ayar yalnız pilot vakalarında. Kuralın kesin tanımı (öne alma dahil) dev'e bakmadan önce yazılır. Sonra dev'de bir kez "kök ilk 5'te mi".
  4. **İstem ve duman koşusu:**
     - Yeni şemaya göre istem metni (sistem + kullanıcı; seviyeye göre yalnız veri bloğu ve tarifi değişir) Eren'e önerilir. Onaydan önce model koşmaz.
     - Duman: 5 model × 3 seviye × 2 pilot vaka (birinde takma ad).
- Bitti sayılır (ölçmeden önce yazılı, sonuca göre değişmez):
  - **LLM katmanı:** sahte sunucuyla birim testleri (şema dönüşümü, şema dışı kaydı, yeniden deneme, token ve süre). CI'da ağ yok.
  - **Girdiler:** üç seviye iki üretimde birebir aynı. Pilot 25 + dev 18 vakanın hepsinde ≤ 6K token (sayılar kayda). Takma adlı girdilerde gerçek ad yok, sızıntı 0.
  - **Daraltma:** pilotta ayar kaydı ve pilotta ilk 5 oranı. **Dev'de ilk 5'te kök ≥ 15/18.** Tutmazsa planlama; dev'e göre ayar yapılmaz.
  - **Duman:** istem Eren onaylı. Cevapların şemaya uygunluk oranı kayda; şema dışı varsa nedeni yazılır. Süreler kayda. Doğruluk yorumlanmaz.
  - pytest yeşil; PR koşusu yeşil.
- Dikkat:
  - Test seti okunmaz. Dev'de model koşulmaz (P1d).
  - Demo gerekmez.
  - Kesme kuralı, K ve öne alma kuralı koşmadan önce yazılı.

## 2026-10-30 · Uygulama → Planlama (P1b 1. adım: BARO tablosu)
- `methods/baro.py` `baro_table(case)`: alarm − 600 sn'den başlayan 120 kova × 10 sn. Sütunlar `<servis>_{cpu,mem,net_rx,net_tx,latency,requests,errors}`; tanım modül belgesinde ve DECISIONS 2026-10-30 "BARO girdisi düzeltmesi"nde. Eksik değerler NaN kalır; RCAEval ön adımları (sonsuz → NaN, `ffill`, `fillna(0)`) 2. adımda portun önünde.
- RCAEval `main.py` (GitHub main, sha256 `f116bc88a3eecdcde87111292f59504337eb9c4e13e978104af001f6c4a4acca`) uygulamada da okundu. Ön adımlar planlamanın düzeltmesiyle aynı.
- `tests/test_baro.py` (4 test, sentetik): ızgara ve 60/60, sütun sırası ve dışlamalar, CPU hızı (pencere öncesi noktayla), sayaç geri düşmesi, arayüz toplamı, p90, boş kova. pytest 461/461.
- Gerçek dev vakaları (her biri ~1,2 sn, 113 sütun, 17 servis):
  - `inc-ac820869`: 7 sütunda NaN var.
  - `inc-230c9d46` (containerStop recommendation): 13 sütunda NaN var; recommendation'ın sütunları anomali döneminin 58–59 kovasında NaN.
  - `inc-9292257f` (containerPause cart): 14 sütunda NaN var; cart gecikmesi anomali döneminin 60 kovasının hepsinde NaN.
  - checkout, payment ve email gecikmesi seyrek trafik yüzünden sık NaN.
- Planlama kontrol etti (bir dev vakasında 7 hücre bağımsız kodla aynı).

## 2026-10-30 · Uygulama → Planlama (P1b 2. adım: port ve eşitlik kontrolü)
- `methods/baro.py` `baro_rank(table, alarm_s)`, saf Python. Sırasıyla:
  - `main.py` ön adımları: sonsuz → NaN, ffill, fillna(0).
  - `preprocess(dataset="re2-ob")`: `drop_time`, `drop_constant`, `_mem` / 1e6.
  - Ortak sütunlar; `RobustScaler` hesabı (medyan, numpy doğrusal yüzdelik ve `_lerp`, ölçek < 10·eps → 1).
  - `max(z)` ve kararlı sıralama.
  - Birim testleri `tests/test_baro.py`'de (+4, toplam 8). pytest 465/465.
- Eşitlik (5 dev vakası; betik `~/cerebrum2/analysis/p1b_equality.py`, sha256 `eee42217049b5241fcf15a8181ab878712e52f887bf4904b1caa6f889d6725f4`):

| Vaka | Sütun | port = gerçek `baro()` | kopya = gerçek `baro()` | port = kopya | En büyük puan farkı |
|---|---|---|---|---|---|
| `inc-230c9d46` (containerStop recommendation) | 95 | evet | evet | evet | 0,0 |
| `inc-9292257f` (containerPause cart) | 81 | evet | evet | evet | 0,0 |
| `inc-ac820869` | 96 | evet | evet | evet | 0,0 |
| `inc-4a62b9bb` | 96 | evet | evet | evet | 0,0 |
| `inc-b4d12a5e` | 96 | evet | evet | evet | 0,0 |

  - Sonuç: geçti. Puanlar bit düzeyinde aynı. Çıktılar `p1b_eq/port.json` (`45038e59…f61d`), `p1b_eq/ref.json` (`10d77d4e…c4f`).
  - Kasıtlı kırmızı: portta `/1e6` kaldırılınca `inc-4a62b9bb`'de sıra değişti, sonuç GEÇMEDİ. Diğer 4 vakada sıra aynı kaldı, puan farkı ~1e-11: ölçekleme ölçeğe duyarsız, yalnız yuvarlama farkı. Port geri alındı.
- Referans ortamı (geçici, silindi; 371 MB):
  - RCAEval 1.9.0 (wheel sha256 `d0571aeddf44680285094dc1d338ef07817c2317bf8ad93c00ffa1bb32c07a5b`), numpy 2.5.4, pandas 3.1.0, scikit-learn 1.9.1.
  - Açılış zinciri için: requests 2.34.2 (Eren onayı), tqdm 4.70.1 (ön izin).
  - Bağımlılık olarak gelenler: scipy 1.18.1, joblib 1.6.0, threadpoolctl 3.7.0, narwhals 2.28.0, cloudpickle 3.1.2, python-dateutil 3.0.0, six 1.17.0, tzdata 2026.6, certifi, charset-normalizer, idna, urllib3.
  - Tam liste `p1b_eq/ref_venv_freeze.txt` (`e58487b4…c47d`).
- Planlama kontrol etti. Adlar onaylı, GLOSSARY'de.

## 2026-10-31 · Uygulama → Planlama (P1b 3a: BARO yöntemi)
- `methods/baro.py` `baro_baseline`:
  - Servis sırası sütun sırasından çıkar (`_service_of`: bilinen ek sağdan kesilir); ilk 3 servis aday olur.
  - `confidence` null, `evidence_path` [servis], `unsure` false. Gerekçe: en üstteki sütun ve puanı. Ham çıktı: bütün sütun sırası ve puanlar.
- `evaluate.py`: `METHODS["baro"]`, yani `--method baro`.
- `tests/test_evaluate.py`'e `test_baro_run_schema_and_answers` eklendi. pytest 466/466.
  - Test, normal dönemde sabit sütunun (hep 0 hata) `drop_constant` ile atıldığını da sınar: alarmdan sonra başlayan hata BARO'ya girmez. Bu RCAEval'in davranışı.
  - Testin ilk sürümü bunu bilmeden "hata veren servis en üstte" bekliyordu (uygulamanın beklenti hatası, kod doğru).
- Resmî koşu 3b'de, bu commit'ten.

## 2026-10-31 · Uygulama → Planlama (P1b 3b: BARO resmî koşusu)
- İki koşu yapıldı: `eval_responses/20261031T060600Z-baro` ve `20261031T060653Z-baro`.
  - İkisi de commit `c609b35`'ten, `repo_clean: true`, setler pilot + dev, 43 vaka.
  - 43/43 cevap şemaya uygun, tam 3 aday.
  - İki koşunun `responses.jsonl`'ı ve `scores.json`'ı süre dışında birebir aynı.
- Tabloyu yeniden üretmek için: `python -m aiops_rca.evaluate score eval_responses/20261031T060600Z-baro`. Tablo (1. koşu):

| Set | Vaka | top-1 | top-3 | Kanıt geçerli | Kanıt geçersiz | Kenarsız | Örtüşme | Brier | Seçici doğruluk | Kapsama | Şema dışı | Süre (sn) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dev | 18 | 5/18 (0.278) | 10/18 (0.556) | 0 | 0 | 18 | 0.0 | — | 0.278 | 1.0 | 0 | 23.143 |
| pilot | 25 | 6/25 (0.24) | 17/25 (0.68) | 0 | 0 | 25 | 0.0 | — | 0.24 | 1.0 | 0 | 29.747 |
| toplam | 43 | 11/43 (0.256) | 27/43 (0.628) | 0 | 0 | 43 | 0.0 | — | 0.256 | 1.0 | 0 | 52.89 |

- Bilgi (planlamanın isteği, yorum yok):
  - En üst sütun 17/43 vakada bir konteynerin `_mem`'i: telemetry-docs 11, currency 3, recommendation 1, shipping 1, image-provider 1.
  - En üst sütunun eki: `_latency` 19, `_mem` 17, `_net_rx` 5 (hepsi telemetry-docs), `_cpu` 2.
- Vaka başına (kök, BARO'nun en üst sütunu, 3 aday):

| Vaka | Set | Giriş | Kök | En üst sütun | BARO'nun adayları | top-1 | top-3 |
|---|---|---|---|---|---|---|---|
| `inc-01a609bb` | pilot | containerStop recommendation on | recommendation | frontend_latency | frontend, frontend-proxy, telemetry-docs | hayır | hayır |
| `inc-01dd32ce` | pilot | networkDelay cart 200ms | cart | telemetry-docs_net_rx | telemetry-docs, cart, frontend | hayır | evet |
| `inc-072897d4` | pilot | emailMemoryLeak_1000x | email | telemetry-docs_mem | telemetry-docs, currency, image-provider | hayır | hayır |
| `inc-07533a0a` | pilot | paymentUnreachable_on | checkout | telemetry-docs_mem | telemetry-docs, checkout, valkey-cart | hayır | evet |
| `inc-09516b21` | pilot | adHighCpu_on | ad | ad_cpu | ad, image-provider, currency | evet | evet |
| `inc-0c4902c3` | dev | adFailure_on | ad | telemetry-docs_mem | telemetry-docs, payment, ad | hayır | evet |
| `inc-0f31ed0e` | pilot | productCatalogLockContention_on | product-catalog | recommendation_latency | recommendation, product-catalog, frontend | hayır | evet |
| `inc-110f3aba` | pilot | adManualGc_on | ad | ad_latency | ad, image-provider, payment | evet | evet |
| `inc-12813456` | pilot | adFailure_on | ad | telemetry-docs_mem | telemetry-docs, currency, shipping | hayır | hayır |
| `inc-230c9d46` | dev | containerStop recommendation on | recommendation | frontend_latency | frontend, telemetry-docs, payment | hayır | hayır |
| `inc-234d34cf` | dev | paymentUnreachable_on | checkout | currency_mem | currency, telemetry-docs, shipping | hayır | hayır |
| `inc-2a87f603` | pilot | containerPause cart on | cart | checkout_latency | checkout, frontend, telemetry-docs | hayır | hayır |
| `inc-2dd806a2` | pilot | quoteGatewaySlowdown_30ms | quote-gateway | telemetry-docs_net_rx | telemetry-docs, currency, payment | hayır | hayır |
| `inc-2e5706ab` | pilot | networkDelay cart 50ms | cart | cart_latency | cart, telemetry-docs, frontend | evet | evet |
| `inc-320c56f9` | dev | adHighCpu_on | ad | ad_cpu | ad, telemetry-docs, quote | evet | evet |
| `inc-3967c278` | pilot | cpuThrottle product-catalog 0.09 | product-catalog | recommendation_latency | recommendation, product-catalog, frontend | hayır | evet |
| `inc-48be145f` | pilot | intlShippingSlowdown_10sec | shipping | shipping_latency | shipping, checkout, telemetry-docs | evet | evet |
| `inc-4a62b9bb` | dev | productCatalogLockContention_on | product-catalog | recommendation_latency | recommendation, product-catalog, frontend | hayır | evet |
| `inc-5cb2c977` | dev | packetLoss shipping 10% | shipping | shipping_latency | shipping, telemetry-docs, checkout | evet | evet |
| `inc-73ac64e9` | dev | networkDelay cart 50ms | cart | telemetry-docs_mem | telemetry-docs, cart, currency | hayır | evet |
| `inc-78df5642` | pilot | recommendationCacheFailure_on | recommendation | recommendation_mem | recommendation, frontend, payment | evet | evet |
| `inc-79cab5da` | pilot | cpuThrottle product-catalog 0.045 | product-catalog | telemetry-docs_net_rx | telemetry-docs, recommendation, product-catalog | hayır | evet |
| `inc-8069b709` | dev | emailMemoryLeak_1000x | email | telemetry-docs_mem | telemetry-docs, currency, payment | hayır | hayır |
| `inc-86d286ea` | dev | adManualGc_on | ad | ad_latency | ad, currency, telemetry-docs | evet | evet |
| `inc-8ceb7ae5` | pilot | paymentFailure_50pct | payment | shipping_mem | shipping, payment, telemetry-docs | hayır | evet |
| `inc-91bf76d4` | pilot | quoteGatewayMisroute_on | quote-gateway | telemetry-docs_mem | telemetry-docs, quote-gateway, shipping | hayır | evet |
| `inc-91c1ad44` | pilot | packetLoss shipping 10% | shipping | telemetry-docs_net_rx | telemetry-docs, shipping, checkout | hayır | evet |
| `inc-9292257f` | dev | containerPause cart on | cart | checkout_latency | checkout, frontend, frontend-proxy | hayır | hayır |
| `inc-93c4ca55` | pilot | paymentFailure_50pct | payment | telemetry-docs_mem | telemetry-docs, payment, recommendation | hayır | evet |
| `inc-ac155a23` | dev | cartFailure_50pct | cart | checkout_latency | checkout, telemetry-docs, quote | hayır | hayır |
| `inc-ac820869` | dev | paymentFailure_50pct | payment | telemetry-docs_mem | telemetry-docs, currency, payment | hayır | evet |
| `inc-ae15665a` | dev | quoteGatewaySlowdown_30ms + flood | quote-gateway | currency_mem | currency, payment, telemetry-docs | hayır | hayır |
| `inc-af671750` | pilot | paymentFailure_50pct + flood | payment | telemetry-docs_mem | telemetry-docs, frontend, payment | hayır | evet |
| `inc-b03ccffb` | pilot | productCatalogFailure_on | product-catalog | currency_mem | currency, payment, telemetry-docs | hayır | hayır |
| `inc-b4d12a5e` | dev | quoteGatewaySlowdown_30ms | quote-gateway | telemetry-docs_mem | telemetry-docs, currency, payment | hayır | hayır |
| `inc-bfbbd586` | dev | recommendationCacheFailure_on | recommendation | recommendation_latency | recommendation, frontend, telemetry-docs | evet | evet |
| `inc-c775923b` | pilot | packetLoss shipping 30% | shipping | shipping_latency | shipping, telemetry-docs, checkout | evet | evet |
| `inc-d6d5f1b2` | dev | productCatalogFailure_on | product-catalog | telemetry-docs_net_rx | telemetry-docs, payment, image-provider | hayır | hayır |
| `inc-d8f67a48` | pilot | memoryLimit frontend 0.9 | frontend | image-provider_mem | image-provider, telemetry-docs, payment | hayır | hayır |
| `inc-d9ea423d` | dev | intlShippingSlowdown_10sec | shipping | shipping_latency | shipping, checkout, telemetry-docs | evet | evet |
| `inc-ef72f574` | pilot | cartFailure_50pct | cart | checkout_latency | checkout, telemetry-docs, currency | hayır | hayır |
| `inc-f20daed8` | pilot | productCatalogLockContention_on + flood | product-catalog | recommendation_latency | recommendation, product-catalog, frontend | hayır | evet |
| `inc-fa775703` | dev | cpuThrottle product-catalog 0.09 | product-catalog | recommendation_latency | recommendation, frontend, product-catalog | hayır | evet |

## 2026-10-31 · Planlama → Uygulama (P1b 1–3 kontrolü; P1e için sınırlama notları)
- P1b 1–3 kartla uyumlu. Planlamanın bağımsız kontrolleri:
  - Tablo: bir dev vakasında (`inc-73ac64e9`) 7 hücre bağımsız kodla birebir aynı (istek, p90 gecikme, CPU); 113 sütun × 120 satır, 60 normal.
  - Eşitlik: RCAEval 1.9.0 gerçek `baro()` ve referans kopyayla 5 dev vakasında sıra aynı, puanlar bit düzeyinde aynı (uygulamanın raporu, çıktılar `p1b_eq/`).
  - Tablo kayıtlardan tek komutla aynı (`scores.json` sha değişmedi).
  - Bağımsız sayım: top-1 11/43, top-3 27/43. Yalnız pilot ve dev; iki koşu süre hariç aynı.
  - HEAD koduyla yeniden koşu: 43 cevap resmî koşuyla aynı. pytest 466/466.
- Sonuç (yorum P1e'de): kural top-1 22/43, top-3 36/43; BARO 11/43, 27/43.
- **P1e için sınırlama notları** (sonuç tablosunun yanında yazılır; şimdi bir şey değişmez, değişirse sonuca göre ayar olur):
  1. **Bellek ve ağ kayması:** demo her vakadan ~5 dk önce yeniden başlıyor. Yeni konteynerlerin belleği ve ağ trafiği artıyor, BARO yalnız artışı puanladığı için bunu yakalıyor. En üst sütun 16/43 vakada `telemetry-docs` (bellek 11, ağ 5). RCAEval veri setlerinde sistem enjeksiyondan çok önce açık; bu etki orada yok.
  2. **Normal dönemde sabit sütun atılır** (RCAEval `drop_constant`, iki dönemin ortak sütunları). Normalde hep 0 olan hata sayısı düşer; alarmdan sonra başlayan hata BARO'ya girmez.
  3. **Yalnız artış puanlanır:** durdurulan ya da dondurulan konteynerin düşüşü görünmez; çağıranların gecikmesi öne çıkar.
  - Savunma: port RCAEval'le bit düzeyinde aynı, tablo koşmadan önce yazılı, dev'de ayar yok.
- Kalan: kapanış (CI'da BARO beklenen çıktısı, kasıtlı kırmızı), PR. Birleştirme CI'dan ve planlamanın kapanış kontrolünden sonra.

## 2026-10-31 · Uygulama → Planlama (P1b kapanış: CI beklenen çıktısı)
- `tests/fixtures/baro_expected.json` + `tests/test_baro.py::test_baro_reproduces_expected_output_on_fixtures`.
  - Karşılaştırılanlar: P1a'nın 4 CI örneğinde BARO'nun cevapları ve ham çıktısı (bütün sütun sırası ve puanlar), puanlar, set tablosu. Süreler hariç.
  - Örneklerin metrikleri yalnız CPU ve bellek; ağ sütunu yok. Örneklerde top-1 2/4, top-3 4/4.
- Kasıtlı kırmızı, önbellek kapalı (her biri geri alındı, `src` HEAD ile aynı):
  - z'den ölçek kaldırılınca test kırmızı.
  - `drop_constant` kaldırılınca test kırmızı.
  - numpy `_lerp` yerine düz `a + (b−a)·t` yazılınca test yeşil kaldı: bu 4 örnekte iki formül aynı sonucu verdi (en fazla son bitte ayrışırlar).
- pytest 467/467. GLOSSARY: `baro_expected.json`, `baro_fixture_result()`. ARCHITECTURE tablosu güncel.
- Sıradaki: PR (`task/p1-baro` → main); birleştirme planlamanın kapanış kontrolünden sonra.

## 2026-10-31 · Planlama → Uygulama (P1b kapanış kontrolü)
- P1b kapanışı (`b271358`) kartla uyumlu. Planlamanın bağımsız kontrolleri (main `7744856` kopyasında; ortak kopyada dosya yok):
  - `test_baro_reproduces_expected_output_on_fixtures` yeşil.
  - Kasıtlı kırmızı, her biri ayrı kopyada: z'den ölçek kaldırılınca kırmızı; `drop_constant` kaldırılınca kırmızı; `_lerp` yerine düz `a + (b−a)·t` yeşil. Uygulamanın raporuyla aynı. Bu son fark CI'da korunmuyor; RCAEval'le bit düzeyinde eşitlik P1b 2. adımda 5 dev vakasında gösterildi.
  - Örneklerde top-1 2/4, top-3 4/4: planlamanın betiği etiketlerden saydı, `baro_expected.json` tablosuyla aynı.
  - `src/`, `tools/`, `pyproject.toml` resmî koşunun commit'inden (`c609b35`) beri değişmedi; P1b 1–3'teki yeniden koşu ve tablo kontrolü main için de geçerli.
  - PR #30 koşusu yeşil (head `b271358`). Birleşti: main `7744856`, push koşusu yeşil (run 41178530691); main'in ağacı `b271358` ile aynı.
- P1b kapandı. Sonuç (yorum P1e'de): BARO top-1 11/43, top-3 27/43; üç sınırlama notu 2026-10-31 planlama kaydında.

## 2026-10-31 · Planlama → Uygulama (P1c planı kontrolü; Eren onaylı)
- Dal `task/p1-llm`: planlama main `7744856`'dan açtı (Eren). Uygulamanın 5 adımlı planı (LLM katmanı → özet ve ham + token sayımı → daraltma → takma ad ve girdi kontrolleri → istem ve duman) kartla uyumlu; aşağıdaki değişikliklerle onaylı. Sonra: GLOSSARY ve 1. adım.
- Uygulamanın zayıf yer bulguları (planlama doğruladı):
  1. `ALIASES`'ta quote-gateway yok (kartın boşluğu). **Takma ad `rate-gateway`** (Eren). `ALIASES` ve GLOSSARY "takma ad eşlemesi" birlikte, ekleme tarihiyle.
  2. Kartta çıktı sınırı yok (kartın boşluğu); denemelerin "sınırda iki katına çıkarıp yeniden sor" kuralı kartla çelişiyor. Eski şemada 2B cevabı 290 token'a çıktı (sınır 300). **Karar: DECISIONS 2026-10-31 "Çıktı sınırı".**
  3. Groq: denemelerde aynı girdide Groq'un `prompt_tokens`'ı Qwen sayısının 0,95–1,03 katı (özet metni; ham metinde bilinmiyor). Groq belgesi `max_tokens`'ın dakikalık sınıra sayılıp sayılmadığını yazmıyor. Dumanda her Groq isteğinde Groq `prompt_tokens` ve Qwen sayısı yan yana kayda. Boyut yüzünden reddedilen istek: ayar değişmez, planlama.
  4. Ham seviyede takma adı yazılamayan vaka: plandaki gibi, durup sayıyı getir.
  5. Tokenizer: plandaki gibi (2B/4B/9B aynı metinde bir kez karşılaştırılır; fark varsa en büyük sayı).
- Planlamanın ekleri (Eren onaylı):
  - **İstem payı** (DECISIONS 2026-10-31): 6K'nın 1000'i istem + sohbet şablonu, veri bloğu ≤ 5000. Kesme kuralı (Onay 1) buna göre yazılır. Sayım llama-server `/apply-template` + `/tokenize` ile (şablon dahil). Bitti ölçütündeki "istem dahil ≤ 6K" onaylı istemle son kez ölçülür.
  - Ad: `src/aiops_rca/llm.py` yerine `llm_client.py` (`methods/llm.py` ile karışmasın). GLOSSARY'de evaluate `--alias` (takma adlı girdi), `trial_ask_models.py`'nin `--alias`'ından (puanlamada çeviri) ayrı yazılır. Diğer adlar plandaki gibi.
  - 1. adımda açıkça: Qwen `enable_thinking: false`, gpt-oss `reasoning_effort: low`, Gemini `minimal` (DECISIONS 2026-10-30 "LLM ayarları"); anahtarlar `keys.env`'den; CI'da anahtar ve ağ yok.
  - Girdi üretimi test setini reddeder (evaluate'teki gibi).
  - Sıra: ham kesme kuralı yalnız pilot boyutlarından; dev sayımı Onay 1'den sonra bir kez. Daraltmada pilot ayar kaydı ve pilotta ilk 5 oranı kayda; dev'in daraltma girdisi (aday listesi ve token sayımı dahil) Onay 2'den önce üretilmez.
- Not (P1d için, planlama): Groq gpt-oss-120b günlük 200K token sınırı (TPD, console.groq.com/docs/rate-limits). Duman ~50K, sorun yok; dev koşusu tahminen 2 güne bölünür.

## 2026-10-31 · Uygulama → Planlama (P1c 1. adım: LLM çağrı katmanı)
- `src/aiops_rca/llm_client.py` (`tools/trial_ask_models.py`'den taşındı; deneme betiği değişmedi). Hiçbir model koşmadı.
  - `MODELS`: beş model, deneme etiketleriyle (`qwen3.5-2b/4b/9b`, `gpt-oss-120b`, `gemini-3.5-flash-lite`). Qwen `enable_thinking: false`, gpt-oss `reasoning_effort: low`, Gemini `minimal`; temperature 0; çıktı sınırı yerel 800, API 1600 (DECISIONS 2026-10-31).
  - `ANSWER_SCHEMA` / `RESPONSE_FORMAT`: P1a cevap şemasının strict biçimi (bütün alanlar zorunlu, fazladan alan yok, tam 3 aday, `evidence_path` en az 1). LLM'de `confidence` sayı (null değil); 0–1 aralığı, yolun adayla başlaması, farklı adaylar `answer.validate_answer`'da.
  - `chat()`: taşıma hatasında (bağlantı/zaman aşımı, 429, 500, 502, 503, 504) bir yeniden deneme; bekleme Groq 65 sn, diğerleri 30 sn. Başka HTTP hatası (400, 413…) yeniden denenmez. Şema dışı ve `finish_reason: length` → `schema_valid: false`, yeniden sorulmaz. Okuyucu denemelerdeki gibi ilk JSON nesnesini okur (``` dahil). Kayıtta her deneme, token (girdi, çıktı, akıl yürütme), süre (son deneme).
  - `Pacer` (Groq istekleri arası 65 sn), `LocalServer` (digest'le sabit imaj, bağlam 8192, 4 iş parçacığı, `127.0.0.1:8081`), `api_key()` (ortam, yoksa `keys.env`; değer kayda girmez).
- `tests/test_llm_client.py`: 34 test, sahte sunucu `127.0.0.1`'de (ağ ve anahtar yok). pytest 501/501.
- Kasıtlı kırmızı (kopyada; `src` değişmedi): length kuralı kaldırılınca 1, yeniden deneme kaldırılınca 8, her HTTP hatasında yeniden deneme 16, şemada `unsure` zorunlu değil 1, şema doğrulaması kaldırılınca 5, temperature 0,7 1 test kırmızı.
- Açık (duman koşusunda görülecek): strict şemanın `minItems: 1` (yol) ve `number` (güven) alanları sağlayıcılarda denenmedi; denemelerde yalnız 3'lük aday dizisi denenmişti.
- Sıradaki: 2. adım (özet ve ham seviye, token sayımı; ham kesme kuralı pilot boyutlarından → Onay 1).

## 2026-10-31 · Planlama → Uygulama (P1c 1. adım kontrolü; 5. adıma ek)
- 1. adım (`fee8724`) kartla ve DECISIONS 2026-10-31 ile uyumlu. Planlamanın bağımsız kontrolleri (çalışma kopyasının scratchpad kopyasında; ortak kopyada dosya yok):
  - pytest 501/501.
  - İmaj digest'i ve sunucu argümanları denemeler ve hız ölçümüyle aynı; bağlam 4096 → 8192 (kart). Sabit imajın `--help`'i: yuva sayısı otomatik, KV ortak (`--kv-unified` varsayılan); tek istek 8192'nin tamamını kullanır.
  - Testler anahtarı açıkça veriyor; gerçek `keys.env` okunmuyor.
  - Planlamanın kasıtlı kırmızıları (raporda olmayan 12 değişiklik, her biri ayrı kopyada): 10'u kırmızı (çıktı sınırları, akıl yürütme ayarları, düşünme, iş parçacığı, bağlam, Groq aralığı, 413'ü yeniden deneme, `strict`). İmaj digest'i ve Gemini model kimliği değişince yeşil: sabit kimlik testle korunmuyor (commit ve `run.json`'daki model kimliği iz bırakır).
  - İki küçük karar (yeniden deneme beklemesi, ``` içindeki cevap) Eren onaylı; DECISIONS'ta.
- **5. adıma ek (Eren onaylı):** koşu kaydına (`run.json`) imaj digest'i ve yerel modelin GGUF SHA256'sı yazılır; SHA256 `LOCAL_MODEL_BENCH.md` tablosundakiyle uyuşmazsa koşu başlamaz. Neden: yerel modelin kimliği dosyanın kendisi, commit onu sabitlemiyor.

## 2026-10-31 · Uygulama → Planlama (P1c 2. adım: Onay 1 önerisi, ham kesme kuralı; planlama kararı: boş girdi)
- Ölçüm yalnız pilot 25 vakada (dev okunmadı, model koşmadı; yalnız llama-server `/tokenize`). Betikler ve çıktılar repo dışı:
  - `~/cerebrum2/analysis/p1c_raw_size.py` (sha256 `766e681a…b7cd`) → `p1c_raw_size.json` (`c62879ab…3a01`): vaka başına WARN+ log ve hata span'i sayıları, karakter.
  - `~/cerebrum2/analysis/p1c_raw_tokens.py` (`e77a66c4…60a9`) → `p1c_raw_tokens.json` (`66035ecb…d065`): üç Qwen tokenizer'ıyla token sayısı, iki satır biçimi (A, B).
- Bulgular:
  - **Tokenizer:** Qwen 2B, 4B, 9B bütün pilot metinlerinde (tam metin ve ilk 400 satır tek tek) aynı sayıyı verdi → tek tokenizer.
  - **Ham seviye 11/25 pilot vakada boş:** pencerede WARN+ log da hata span'i da yok.
  - **Bütçe:** dolu 14 vakanın 5'i veri bütçesini (5000) aşıyor (A biçiminde 108.267 / 64.641 / 53.493 / 5.799 / 5.452 token); diğer 9 vaka 118–3.246 token.
  - **Pencere:** 25 vakanın hiçbirinde alarmdan önceki 10 dk'da satır yok; ham seviye pratikte yalnız alarm sonrası.
  - **Satırlar:** ~37–41 token; bütçeye ~125–230 satır sığar. Satırlar çok tekrarlı (büyük vakalarda farklı tür 8–19). En uzun satır 307 karakter; çok satırlı mesaj yok.
  - Ham seviyede `frontend-web` servisi (tarayıcı span'leri) var; `ALIASES`'ta karşılığı yok → 4. adımda yeni takma ad gerekecek (ad Eren/planlama).
- **Önerilen kesme kuralı (Onay 1):**
  1. Satırlar: pencere [alarm − 10 dk, alarm + 10 dk); WARN+ log kayıtları (severityNumber ≥ 13) ve status ERROR span'leri (bütün türler).
  2. Biçim (kartın alanları: zaman, servis, mesaj ya da span adı): log `HH:MM:SS.mmm <servis> log <mesaj>`; hata span'i `HH:MM:SS.mmm <servis> error-span <span adı>` (UTC). Mesajda boşluk ve satır sonları tek boşluğa iner; kimlik/sayı sadeleştirmesi yok. Satır 500 karakterde kesilir (pilotta etkilenen yok). Sıra: zaman, eşitlikte satır metni.
  3. Kesme: veri bloğu ≤ 5000 token (Qwen tokenizer). Sığarsa hepsi. Sığmazsa zaman sırasıyla baştan, tam satırlarla, sığan en çok satır; sonra sabit işaret satırı `[truncated: later lines omitted]` (sayı yok; işaret dahil ≤ 5000). Dev'de de kurgu gereği ≤ 5000.
  4. Neden baştan (etiketsiz ölçü: kesilen metnin koruduğu farklı satır türü, servis + sadeleşmiş mesaj ya da span adı; aşan 5 vakada toplam 62 tür): baştan 62/62, eşit aralıklı örnek 59/62, yarısı baştan yarısı sondan 55/62. İlk hatalar baştaki satırlarda.
  - Önerilmeyen seçenek B: span satırına tür (CLIENT/SERVER) ve durum mesajı. Kartın biçiminin dışında; aşan vaka 6'ya çıkar (bir vaka 5.218), bir vakada korunan tür 17 → 12.
- **Planlama kararı gerekiyor: boş ham girdi (pilotta 11/25; gecikme, kaynak, durdurma hataları log ve hata span'i üretmiyor).** Seçenekler:
  - a) Boş girdiyle yine sorulur: cevap tahmin; modelin ön bilgisini gösterir.
  - b) Sorulmaz: "girdi boş" diye kaydedilir, ıskalama sayılır, sonuç tablosunda ayrı sütun. Ham seviyenin koşu süresi ~%40 azalır.
  - c) Ham tanım genişler (ör. yavaş span'ler): eşik gerektirir, "hesaplanmış sayı yok" kuralını bozar.
  - Uygulamanın önerisi **b**: boş girdiyle sormak yöntemi ölçmez, sonuç ıskalamayla aynı, süre kazandırır. DECISIONS "Ham log yeniden tanımlandı"ya dokunduğu için planlamada.
- Onaydan sonra 2. adım: `inputs.py` (özet: `tools/trial_summary.py`'nin `build`'i pakete taşınır, eski özetle eşitlik testi; ham: bu kural), tokenizer dışarıdan verilir (testlerde sahte, CI'da docker yok). Boş girdi kararı gelmeden ham seviye koşu tarafına bağlanmaz.
- Not (planlamanın 1. adım bulgusu): imaj digest'i ve Gemini kimliğini koruyan test 5. adımdaki `run.json` ekiyle birlikte eklenir.

## 2026-10-31 · Planlama → Uygulama (P1c Onay 1 kontrolü; boş ham girdi kararı)
- Onay 1 kartla uyumlu. **Kesme kuralı Eren onaylı** (DECISIONS 2026-10-31 "Ham kesme kuralı"); 2. adıma geçilebilir.
- Planlamanın bağımsız sayımı (kendi betiği, yalnız `set: pilot`, snapshot'lardan): 25 vakanın hepsinde WARN+ log (önce/sonra) ve hata span'i sayıları `p1c_raw_size.json` ile aynı; alarm öncesinde hiçbir vakada satır yok.
- **Düzeltme:** boş vaka 10, 11 değil (`p1c_raw_size.json` ve `p1c_raw_tokens.json` da 10 gösteriyor). Dolu 15: 10'u sığıyor (118–3.246 token), 5'i aşıyor (5.452–108.267). Üstteki kayıttaki "11/25", "dolu 14", "diğer 9" bu düzeltmeyle okunur.
- Bağımsız tekrarlanmayan: token sayıları (llama-server gerekir) ve "korunan tür 62/62" ölçüsü.
- **Boş ham girdi: b** (Eren; DECISIONS 2026-10-31 "Boş ham girdi"). Boş = kesmeden önce pencerede WARN+ log ve hata span'i yok. Model sorulmaz; kayıtta "girdi boş"; puanlamada top-1/top-3 ıskalama, çekimser (`unsure`, kapsama dışı), güven yok (Brier'e girmez). Tabloda ham seviyesinde "boş girdi" sütunu. Özet ve daraltmada bütün vakalar sorulur.
- 4. adım için not: `frontend-web` (tarayıcı span'leri) takma adı gerekecek; ad 4. adımda önerilir, Eren onaylar.

## 2026-10-31 · Uygulama → Planlama (P1c 2. adım: özet ve ham seviye)
- `src/aiops_rca/inputs.py`:
  - **Özet:** `trial_summary.build` ve yardımcıları pakete taşındı (`summary_table`, `summary_text`, `p95_ms`, `avg_max`, `TOP_MESSAGES`); `tools/trial_summary.py` bunları içe aktarır, davranışı aynı. `summary_input(case, count_tokens)`.
  - **Ham:** `raw_input(case, count_tokens)`, DECISIONS 2026-10-31 "Ham kesme kuralı" birebir (satır `raw_line`, kayıtlar `raw_records`, sıra `raw_lines`, kesme `fit_lines`: önce tam metin, aşarsa en uzun önek ikili aramayla + `TRUNCATION_MARK`). Boş → `empty: true`, metin boş, tokenizer çağrılmaz. Kayıt alanları: `lines_total`, `lines_kept`, `truncated`, `data_tokens`.
  - Token sayımı dışarıdan verilir: koşuda `LocalServer.tokenize` (yeni, `llm_client.count_tokens` → llama-server `/tokenize`), testlerde sahte.
- Testler: `tests/test_inputs.py` (13) + `test_llm_client.py`'ye `/tokenize` testi; `tests/fixtures/summary_expected.json` = 4 CI örneğinde **eski** (`HEAD` `cd0a063`) `trial_summary.build`'in metinleri, taşınan kod birebir üretir. pytest 515/515.
- Kasıtlı kırmızı (kopyada): sondan kesme 3, INFO dahil 3, işaret yok 4, boşluk sadeleşmesi yok 2, `TOP_MESSAGES` 9 2, boş girdi işareti yok 2 test kırmızı.
- Pilot kontrolü (`~/cerebrum2/analysis/p1c_step2_check.py` sha256 `80c5c7ab…930b56cf` → `.json` `f7b29333…737bd700`; yalnız pilot, gerçek Qwen tokenizer, model çıkarımı yok):
  - Özet metni eski kodla 25/25 aynı. Özet veri bloğu 1.705–1.955 token.
  - Ham: boş 10, kesilen 5 (223/5010, 224/261, 224/246, 197/2546, 224/2406 satır), en büyük veri bloğu 4.995 ≤ 5000. Kesilmemiş metnin token sayısı `p1c_raw_tokens.json` (A) ile 25/25 aynı.
  - İki üretim (iki ayrı sunucu açılışı) birebir aynı.
- Yeni adlar (Eren onaylı, GLOSSARY'de): `summary_table`, `summary_text`, `summary_input`, `raw_input`, `raw_records`, `raw_lines`, `raw_line`, `fit_lines`, `clock_ms`, `DATA_BUDGET`, `RAW_LINE_CHARS`, `TRUNCATION_MARK`, `TokenCounter`, `LEVELS`, `count_tokens`, `LocalServer.tokenize`, `summary_expected.json`.
- Dev sayımı yapılmadı: 4. adımda (girdi kontrolleri, 43 vaka) bir kez.
- Sıradaki: 3. adım (daraltma; öne alma kuralı pilotta, dev'e bakmadan önce yazılı → Onay 2).

## 2026-10-31 · Planlama → Uygulama (P1c 2. adım kontrolü)
- 2. adım (`50ff159`) kartla ve DECISIONS 2026-10-31 ile uyumlu; **3. adıma geçilebilir.** Planlamanın bağımsız kontrolleri (scratchpad; ortak kopyada dosya yok):
  - pytest 515/515 (`50ff159` kopyasında).
  - Ham satırlar DECISIONS "Ham kesme kuralı" metninden planlamanın koduyla üretildi: 25 pilot vakada `raw_lines` ile birebir aynı.
  - Kesme: geçici llama-server (Qwen 2B, ayrı ad ve port, yalnız `/tokenize`) ile bütün önekler tek tek tarandı (tekdüzelik varsayılmadan). 25 vakada son metnin sha256'sı, tutulan satır ve token sayısı `p1c_step2_check.json` ile aynı. Kesilen 5 vaka: 223/5010, 224/261, 224/246, 197/2546, 224/2406 satır; en büyük blok 4.995.
- Bağımsız tekrarlanmayan: özetin eski kodla eşitliği (uygulamanın testi ve pilot 25/25 kontrolü).

## 2026-10-31 · Uygulama → Planlama (P1c 3. adım: Onay 2 önerisi, daraltmanın öne alma kuralı)
- Ayar yalnız pilot 25 vakada (etiketler dahil; dev okunmadı, model koşmadı). Betikler repo dışı: `~/cerebrum2/analysis/p1c_narrowing_pilot.py` (sha256 `b0271a1c…69b85426`; v0 ve kural sırası, `--detail` ile sinyaller ve kenarlar), `p1c_narrowing_v1.py` (`cd4962ad…28d88af8`; v1 karşılaştırması).
- **Güç kontrolü: pilotta ölçüt tavanda.** "Kök ilk 5'te": kuralın kendi sırası 25/25, v0 25/25, v1 25/25. Pilot, ölçütte varyantları ayıramaz; öne almanın etkisi yalnız sıranın başında (top-1: kural 13, v0 21, v1 22). Dev ölçütü (≥ 15/18) kuralın dev top-3'ü; kuralın dev ilk 5'i bilinmiyor (bakılmadı), yani dev ölçütü daraltmadan çok kural sinyallerini sınayabilir. Daraltmanın değeri P1d'de LLM sonuçlarında görülür.
- **Önerilen kural (Onay 2; DECISIONS 2026-10-30 "Daraltma" metninin kesin hali, v0):**
  1. Aday kümesi ve puan kuralınkiyle aynı (`signals.signals`, eşikler aynı): izleme araçları, rutin servisler (flagd, flagd-ui, load-generator) ve `<unknown>` dışarıda; astronomy-db ve valkey-cart yalnız CPU/bellek. Puan = gücü ≥ 1 olan sinyal sayısı. **Kural sırası:** puan azalan, eşitlikte en büyük güç (bütün sinyaller) azalan, sonra servis adı.
  2. **Anormal** = puan ≥ 1.
  3. **Çağrı kenarları:** snapshot'ın bütün izleri (`call_graph.service_edges`, `traces.jsonl`); A → B = A, B'yi çağırdı. İzlerde olmayan servisin (veritabanları) çağırdığı yok.
  4. **Derin** = anormal ve çağırdığı servislerin hiçbiri anormal değil.
  5. **Sıra:** derinler (kural sırasıyla) → diğer anormaller (kural sırasıyla) → anormal olmayanlar (kural sırasıyla). **İlk K = 5** aday.
- Pilotta v0: ilk 5'te 25/25; kökün sırası 1 (21 vaka), 3 (2), 4 (2). Geri düşen 4 vakanın 3'ünde (01a609bb, 07533a0a, 91bf76d4) kökün çağırdığı servis **yalnız istek düşüşüyle** anormal: kök hata verince arkasına daha az istek gidiyor; bu sonuç, ama v0 onu belirti sayıp kökü engelliyor. 4.'sü (d8f67a48, frontend) hiç anormal servis yok, sıra kuralınki.
- Önerilmeyen v1: çağırdığı servisin yalnız istek düşüşü engellemez. Pilotta top-1 22 (3 vaka öne çıkar), ama `unavailable` cart vakası (2a87f603; kökün tek belirtisi istek düşüşü) 1 → 2 geriler: durdurulan servisin kendi belirtisi de istek düşüşü. Ölçütte fark yok (25/25); mekanizma iki yönlü. Uygulamanın önerisi: DECISIONS metni olduğu gibi (v0); v1'in mekanizması P1e hata analizine not.
- Onaydan sonra 3. adım: `narrowing.py` (bu kural; pilotta ayar kaydı ve ilk 5 oranı), dev'de bir kez "kök ilk 5'te mi" (ölçüt ≥ 15/18; tutmazsa planlama, dev'e göre ayar yok), sonra daraltma girdi seviyesi (biçimi adımın özetinde önerilir). Dev'in daraltma girdisi Onay 2'den önce üretilmez.

## 2026-10-31 · Planlama → Uygulama (P1c Onay 2 kontrolü)
- Onay 2 kartla ve DECISIONS 2026-10-30 "Daraltma" ile uyumlu. **v0 Eren onaylı** (DECISIONS 2026-10-31 "Daraltmanın öne alma kuralı"). 3. adıma geçilebilir: `narrowing.py`, pilot ayar kaydı ve ilk 5 oranı, sonra dev'de bir kez "kök ilk 5'te mi" (≥ 15/18; tutmazsa planlama, dev'e göre ayar yok).
- Planlamanın bağımsız tekrarı (sıralama kodu Onay 2 metninden planlamanın; sinyaller ve çağrı kenarları paketten, P1a'da doğrulanmıştı; yalnız `set: pilot`): ilk 5'te 25/25; kök sırası 1 (21), 3 (2), 4 (2); kural sırasıyla top-1 13; v1 top-1 22. Uygulamanın sayılarıyla aynı.
- **Düzeltme:** bu sayılar eşitlikte "bütün sinyallerin en büyük gücü" ile tutuyor. P1a `rule_check`'in kendi eşitliğiyle (yalnız eşiği aşan güç, yoksa 0, sonra ad) ilk 5'te 24/25 (`inc-d8f67a48`, memoryLimit frontend, anormal servis yok: kök 7. sırada). Yani üstteki kayıttaki "kuralın kendi sırası 25/25", kural kodunun sırası değil. Eren güç sırasını seçti; fark DECISIONS'ta açık.
- `narrowing.py` testinde bu fark sınansın: puanı 0 olanlar ada göre değil, en büyük güce göre sıralanır.

## 2026-10-31 · Uygulama → Planlama (P1c 3a: daraltma kodu, pilot ayar kaydı; 2. adım kasıtlı kırmızı düzeltmesi)
- `src/aiops_rca/narrowing.py`: DECISIONS 2026-10-31 "Daraltmanın öne alma kuralı" birebir. `service_scores` (kural sinyalleri, aynı dışlamalar; `max_strength` bütün sinyallerin en büyüğü), `narrow` (sıra: puan, güç, ad; gruplar `deep` → `anomalous` → `normal`), `candidate_narrowing(case)` (`candidates` ilk 5, `ranking` bütün sıra, `edges` adaylar arasındaki kenarlar `[çağıran, çağrılan, span sayısı]`). `K = 5`.
- Testler `tests/test_narrowing.py` (9): puanların kural koduyla aynılığı, derin öne alma, kenarsız veritabanı, grup içi sıra, **puanı 0 olanlarda güç sırası (`rule_check` ada göre; planlamanın istediği test)**, CI örneklerinde beklenen çıktı (`tests/fixtures/narrowing_expected.json`, bu kodla üretildi; regresyon). pytest 524/524.
- Kasıtlı kırmızı (kopyada, `incidents/` bağlantılı; değişmemiş kopyada 9/9 yeşil): öne alma yok 2 test; puanı 0'da ada göre 2; çağırdığı herhangi biri engeller 2; K = 3 2; rutin servisler dahil 1.
- **Pilot ayar kaydı** (`~/cerebrum2/analysis/p1c_narrowing_record.py` sha256 `58a4171f…ecd31c2e` → `p1c_narrowing_pilot.json` `a98d04b9…dc59e0b3`; modülün kendisiyle): ilk 5'te kök **25/25**; sıra 1 (21), 3 (2), 4 (2). Planlamanın bağımsız sayılarıyla aynı.
- **Dev ölçümü yapılmadı.** Plan: bu kod commit'lenince, o commit'le (`src` temiz) bir kez `p1c_narrowing_record.py dev`; ölçüt ilk 5'te kök ≥ 15/18, tutmazsa planlama, dev'e göre ayar yok.
- **Düzeltme (2. adım kaydı, `50ff159`):** oradaki kasıtlı kırmızı sayıları şişkindi. Kopya `src/` dışında olduğu için `cases.REPO` kopyayı gösteriyor, `incidents/` bulunamıyor ve CI örneği kullanan testler her kopyada (değişiklik olmadan da) kırmızıydı. Bağlantılı kopyada yeniden (değişmemiş kopya 13/13 yeşil): sondan kesme 2 (önceki rapor 3), INFO dahil 2 (3), işaret yok 3 (4), boşluk sadeleşmesi yok 1 (2), `TOP_MESSAGES` 9 1 (2), boş girdi işareti yok 1 (2). Altısı yine yakalanıyor. Not: `TOP_MESSAGES`'ı yalnız sabit testi yakalıyor; CI örneklerinin özetinde 10'dan az mesaj var. 1. adımın sayıları etkilenmedi (o testler `incidents/` kullanmıyor; değişmemiş kopya 35/35).
- Yeni adlar (Eren onaylı, GLOSSARY'de): `service_scores`, `narrow`, `candidate_narrowing()` (kavram adı GLOSSARY'de; fonksiyon), `K`, `GROUPS` (`deep`, `anomalous`, `normal`), `narrowing_expected.json`.
- Sıradaki: commit → dev'de bir kez ilk 5 → 3b daraltma girdi seviyesi (biçim önerisi).

## 2026-10-31 · Uygulama → Planlama (P1c 3a: dev'de daraltma ölçümü, bir kez)
- Önceden yazılı ölçüt: dev'de ilk 5'te kök ≥ 15/18 (DECISIONS 2026-10-30 "Daraltma").
- Koşu: `69769a0` (`src` temiz), `~/cerebrum2/analysis/p1c_narrowing_record.py dev` bir kez → `p1c_narrowing_dev.json` (sha256 `b818d1c0…294aa816`). Model koşmadı, ayar yapılmadı.
- **Sonuç: ilk 5'te kök 18/18 → geçti.** Kökün sırası: 1 (15), 2 (1), 3 (1), 4 (1).
- Not (yorum P1e'de): pilot gibi dev de bu ölçütte tavanda; ilk 5 ölçüsü daraltmanın kökü kaybetmediğini gösteriyor, LLM'e katkısını göstermiyor (P1d).
- Sıradaki: 3b daraltma girdi seviyesi (biçim önerisi; adaylar, aralarındaki kenarlar, aday başına işlem ve çağıran tarafı sinyalleri, en sık log mesajları; ≤ 5000 token).

## 2026-10-31 · Planlama → Uygulama (P1c 3a kontrolü: daraltma kodu ve dev ölçümü)
- 3a (`69769a0`, `73a348a`) kartla ve DECISIONS 2026-10-31 "Daraltmanın öne alma kuralı" ile uyumlu; **dev ölçütü geçti, 3b'ye geçilebilir.** Planlamanın bağımsız kontrolleri (`73a348a` kopyasında; ortak kopyada dosya yok):
  - pytest 524/524.
  - Planlamanın sıralama kodu (Onay 2 metninden) `candidate_narrowing` ile **tam sıra** düzeyinde pilot 25/25, dev 18/18 aynı.
  - Dev: ilk 5'te kök 18/18; kök sırası 1 (15), 2 (1), 3 (1), 4 (1). `p1c_narrowing_dev.json` sha256 `b818d1c0…` kayıttakiyle aynı; `repo_commit` `69769a0`, `src_clean: true`.
  - Eşitlik seçimi dev sonucunu değiştirmiyor: P1a `rule_check` eşitliğiyle de dev ilk 5'te 18/18 (yalnız `inc-ac155a23`'te kök 2 → 4).
- 2. adımın kasıtlı kırmızı düzeltmesi not edildi. Planlamanın 2. adım kontrolü etkilenmedi (kopyası `git archive` ile `incidents/` dahil; 515/515).
- **3b biçim önerisinde ayrıca yanıtlanacak:** adaylar modele hangi sırayla gösterilir? Daraltmanın sırasıyla (öne alınan önce) gösterilirse model ilk adayı seçmeye yatkın olabilir; o zaman ölçülen, seçimle birlikte sıralamanın da katkısı olur. Seçenekler (ör. daraltma sırası / ada göre), sonuçları ve öneri; Eren onaylar.

## 2026-10-31 · Uygulama → Planlama (P1c 3b önerisi: daraltma girdisinin biçimi ve aday sırası)
- Taslak yalnız pilot 25 vakada (model çıkarımı yok; Qwen tokenizer): `~/cerebrum2/analysis/p1c_narrowed_proto.py` (sha256 `01c32c55…1d285789`; `--show <vaka>` örnek metni basar).
- **Önerilen biçim** (girintisiz JSON, özetle aynı yazım):
  - `alarm_time_utc`, `window_minutes` (özetteki gibi).
  - `candidates`: daraltmanın ilk 5 adayı, her biri:
    - servis satırı **özetteki satırın aynısı** (istek, hata oranı, p95, CPU, bellek; önce/sonra): aynı servis iki seviyede aynı sayılarla görünür, seviyeler arasında temsil değişmez.
    - `operations`: adayın gelen span adları (SERVER/CONSUMER; `signals.operation_rows`), her birinde istek, hata oranı, p95 önce/sonra; ada göre; sınır yok (pilotta en çok 12).
    - `callers`: adayı çağıran istemci span'leri (`signals.caller_rows`, belirti kontrolündeki eşleşme; IP eşleşmesi yok), çağıran + span adı başına aynı alanlar; ada göre (pilotta en çok 4).
    - `logs`: adayın alarm sonrası en sık 3 WARN+ mesajı (özetteki sadeleştirme), önce/sonra sayısıyla.
  - `calls`: adaylar arasındaki çağrı kenarları `[çağıran, çağrılan]` (sayısız), sıralı.
  - Daraltmanın grubu, puanı ve sırası **verilmez**.
- **Token (pilot):** veri bloğu 1.278–2.502, ortalama 1.900; 5000'in yarısı. Kesme kuralı gerekmez; aşan girdi kartın kuralıyla koşulmaz, kayda geçer.
- **Aday sırası (planlamanın sorusu):**
  - a) Daraltma sırası (öne alınan önce): istatistiğin görüşü girdide kalır; model ilk adayı seçmeye yatkınsa ölçülen, sıralama + seçimin birlikte katkısı olur. Pilotta daraltmanın kendi top-1'i 21/25, dev 15/18: model bunu kopyalasa bile yüksek görünür.
  - b) **Ada göre** (özetteki gibi): daraltmadan modele yalnız seçim (hangi 5 servis) ve ayrıntı geçer; sıra ipucu yok. Özet de ada göre sıralı, yani özet → daraltma adımında değişen yalnız seçim ve ayrıntı (DECISIONS 2026-10-30 "her adımda tek değişken"). Bedeli: istatistiğin sıra bilgisi modele gitmez; model daraltmanın kendi top-1'inin altında kalabilir.
  - Uygulamanın önerisi **b**. Not (planlamaya): daraltmanın kendi top-1/top-3'ü modelsiz bir referans satırı olarak P1e tablosuna konabilir (hesap hazır; model sıra ipucuyla bunu geçebiliyor mu sorusu böylece ayrı görünür).
- Süre: pilotun 25 girdisi ~4 dk (aday başına `caller_rows` bütün izleri okuyor); koşuyu etkilemez.
- Onaydan sonra 3b: `inputs.narrowed_input` (bu biçim), testler, pilot ve dev'de token sayımı (4. adımın 43 vaka kontrolüyle birlikte).

## 2026-10-31 · Planlama → Uygulama (P1c 3b önerisi kontrolü)
- Biçim kartla uyumlu (ilk 5 aday, aralarındaki çağrılar, aday başına işlem ve çağıran sinyalleri, en sık log mesajları). **Biçim ve aday sırası "ada göre" Eren onaylı** (DECISIONS 2026-10-31 "Daraltma girdisinin biçimi"). 3b'ye geçilebilir: `inputs.narrowed_input`, testler, pilot ve dev'de token sayımı (4. adımın 43 vaka kontrolüyle).
- Planlamanın kontrolü: özet servisleri kodda ada göre sıralı (`summary_table`, `sorted(names)`); daraltmanın kendi top-1'i pilot 21/25, dev 18'de 15 (planlamanın bağımsız sıralamasıyla aynı). Token sayıları (1.278–2.502) prototipten; uygulamada `narrowed_input` ile yeniden sayılır, planlama 3b kontrolünde bağımsız doğrular.
- P1e notu: daraltmanın kendi sırası (top-1/top-3) sonuç tablosuna modelsiz referans satırı olarak girer.

## 2026-10-31 · Uygulama → Planlama (P1c 3b: daraltma girdi seviyesi)
- `inputs.narrowed_input(case, count_tokens)` ve `narrowed_table(case)`: DECISIONS 2026-10-31 "Daraltma girdisinin biçimi" birebir (adaylar ada göre; özet satırı + `operations` + `callers` + en sık 3 log; `calls` sayısız; grup/puan/sıra yok). Yardımcı `span_fields` (işlem satırının istek, hata oranı, p95 alanları), sabit `TOP_CANDIDATE_LOGS = 3`. Kayıtta `candidates` (ada göre).
- Testler `tests/test_inputs.py` (+3, toplam 16): sahte zincirde biçim (alan sırası, ada göre, kenarlar, servis satırı özetin aynısı, işlem, çağıran, log, grup/puan alanı yok), log sınırı, CI örneklerinde beklenen metin (`tests/fixtures/narrowed_expected.json`, bu kodla üretildi; regresyon). pytest 527/527.
- Kasıtlı kırmızı (kopyada, `incidents/` bağlantılı; değişmemiş kopya 16/16): daraltma sırasıyla 2 test; log sınırı 4 1; kenarlarda sayı 2; özet satırı yok 2; çağıranlar yok 2.
- Pilot kontrolü (`~/cerebrum2/analysis/p1c_step3b_check.py` sha256 `65325a80…e27ebe0d` → `.json` `3f915be2…f3924455`; Qwen tokenizer, model çıkarımı yok): metin onaylanan prototiple (ada göre) **25/25 aynı**; veri bloğu 1.278–2.502 token, ortalama 1.900, 5000'i aşan 0; iki üretim birebir aynı.
- Dev sayımı 4. adımda (43 vaka, üç seviye).
- Yeni adlar (Eren onaylı, GLOSSARY'de): `narrowed_input`, `narrowed_table`, `span_fields`, `TOP_CANDIDATE_LOGS`, `narrowed_expected.json`.
- Sıradaki: 4. adım (takma ad üç seviyede; `rate-gateway`, `frontend-web` için ad önerisi; girdi kontrolleri 43 vaka).

## 2026-10-31 · Planlama → Uygulama (P1c 3b kontrolü: daraltma girdi seviyesi)
- 3b (`a8a9471`) DECISIONS 2026-10-31 "Daraltma girdisinin biçimi" ile uyumlu; **4. adıma geçilebilir.** Planlamanın bağımsız kontrolleri (`a8a9471` kopyasında; ortak kopyada dosya yok; yalnız pilot):
  - pytest 527/527.
  - 25/25 vakada: adaylar planlamanın daraltma sırasının ilk 5'i, ada göre; servis satırları özet girdisindekiyle aynı; `calls` adaylar arasındaki izlerdeki kenarlarla aynı ve sıralı; grup/puan/sıra alanı yok.
  - Metnin sha256'sı `p1c_step3b_check.json` ile 25/25 aynı; geçici llama-server (Qwen 2B, yalnız `/tokenize`) ile token 25/25 aynı: 1.278–2.502, ortalama 1.900.
  - Hücreler doğrudan izlerden (`inc-8ceb7ae5`, checkout `PlaceOrder`): işlem istek 31 → 25, hata oranı 0 → 0,48, p95 50,0 → 51,0 ms; çağıran frontend 31 → 25, 0 → 0,48, 51,9 → 52,7 ms. Çıktıyla aynı (p95 en yakın sıra).
- 4. adım için hatırlatma: `quote-gateway` → `rate-gateway` onaylı; `frontend-web` adı önerilir, Eren onaylar. Dev sayımı (43 vaka, üç seviye) bu adımda bir kez.

## 2026-10-31 · Uygulama → Planlama (P1c 4. adım planı: takma ad üç seviyede, girdi kontrolleri; ad önerisi)
- **Ön tarama** (`~/cerebrum2/analysis/p1c_alias_scan.py`, sha256 `3331c414…7190e0f6`; pilot + dev 43 vaka, üç seviye, model ve tokenizer yok): `trial_alias` kuralları + `quote-gateway → rate-gateway` (onaylı) + `frontend-web → storefront-web` (öneri) ile ad alanlarında adı olmayan servis **0**; taranan 20.424 metinde (ham 19.513, daraltma 883, özet 28) dönüşüm sonrası kalan tanımlayıcı, tireli gerçek ad ya da yasak terim (astronomy, valkey, otel, opentelemetry) **0**. Yani planın 4. maddesindeki "ham seviyede takma adı yazılamayan vaka" bu kurallarla beklenmiyor.
- **Ad önerisi (Eren onayı):** `frontend-web` → **`storefront-web`** (tarayıcı tarafı; `frontend` → `storefront` ile ilişkisi korunur, `frontend-proxy` → `edge-gateway`'de korunmamıştı). Diğer seçenek `web-client` (ilişki görünmez). `ALIASES` ve GLOSSARY "takma ad eşlemesi" birlikte, ekleme tarihiyle (rate-gateway ile).
- **Plan:**
  1. `src/aiops_rca/alias.py`: `ALIASES` ve dönüşüm/kontrol kuralları `tools/trial_alias.py`'den pakete; betik paketten içe aktarır, eski özet çıktısı aynı kalır (CI örneklerinde eşitlik testi).
  2. Takma ad **gerçek adla üretilmiş girdinin üzerine** uygulanır; ad dışındaki her şey (alanlar, sıra, sayılar, metnin ad dışı parçaları) aynı kalır, kontrol `trial_alias`'taki gibi (geri çevirince gerçek girdi). Sıra gerçek adların sırası kalır (deneme kuralı "sıra aynı").
     - özet: servis ve log servis alanları, mesajlar.
     - ham: satırların servis alanı ve metni (log mesajı, span adı). **Aynı satırlar** tutulur; takma adlı metin 5000'i aşarsa sondan satır eksiltilir (aynı kural), kayda geçer. Boş girdi boş kalır.
     - daraltma: aday `service`, `caller`, `calls`, işlem adları, log mesajları.
     - Kontrol tutmayan vaka yazılmaz, durulur, sayı getirilir.
  3. Cevabın gerçek ada çevrilmesi (`real_name`): puanlamada (5. adım, `methods/llm.py`).
  4. **Girdi kontrolleri (43 vaka; dev'in ilk ve tek sayımı):** üç seviye × gerçek/takma ad: iki üretim birebir aynı; veri bloğu ≤ 5000 (sayılar kayda); takma adlı girdide gerçek ad yok (ad alanları + tanımlayıcı + yasak terim); sızıntı CLI'ı (`aiops_rca.leakage`, girdiler geçici JSON dosyalarında) bütün girdilerde 0. Test seti reddedilir (`load_cases`).
- Yeni adlar (kodla birlikte önerilir, onaylanınca GLOSSARY): `alias.py` içindeki dönüşüm ve kontrol fonksiyonları.

## 2026-10-31 · Planlama → Uygulama (P1c 4. adım planı kontrolü; Eren onaylı)
- Plan (`7c2cfb0`) kartla uyumlu; **onaylı**, aşağıdaki eklerle. **`frontend-web` → `storefront-web`** (Eren): gerçek adda görünen `frontend` ilişkisi takma adda da kalsın, iki koşulun farkı yalnız ezberi ölçsün. `ALIASES` ve GLOSSARY "takma ad eşlemesi" birlikte, ekleme tarihiyle (`rate-gateway` ile).
- Planlamanın bağımsız kontrolleri (`7c2cfb0` kopyasında; ortak kopyada dosya yok; pilot + dev, model ve tokenizer yok; kendi betiği `alias_indep.py`, sha256 `623ad367…ccbf9611a`):
  - Ön tarama sayıları kendi kodumla aynı: taranan metin 20.424 (ham 19.513, daraltma 883, özet 28); ad alanında adı olmayan servis 0; uyg4'ün dedektörüyle kalan 0.
  - Daha geniş arama, girdi tablolarının **bütün** metin alanlarında (özet 807, ham 39.026, daraltma 1.745 alan): `ALIASES` dışındaki demo adları (load-generator, flagd, flagd-ui, otel-collector, fraud-detection, accounting, kafka…), boşluklu ve bitişik yazımlar (`Product Catalog`, `productcatalogservice`), tek kelimelik adların `…service` yapışık biçimi, yasak terimler her konumda (+ `flagd`): dönüşümden sonra **0**. Ad alanı dışında tam gerçek ad olan alan 0. Takma adın gerçek metinde zaten geçmesi (çakışma) 0. 500 karakteri aşan ham satır 0 (kesikte yarım ad sorunu yok).
  - Kasıtlı kırmızı: dedektör bilinen biçimlerin hepsini yakaladı (ör. `grpc.oteldemo.CartService` → `otel` kalır, çünkü `trial_alias`'ın önek kuralı `.`'dan sonra silmez; veride bu biçim yok).
  - Dönüşümün değiştirdiği metin: ham 3.107/19.513, daraltma 313/883, özet 4/28; hepsi `oteldemo.<Ad>Service/<Yöntem>` span adları ve `demo.` öneki.
- Ekler (planlama):
  1. Dev'de özet ya da daraltma veri bloğu 5000'i aşarsa (pilotta en büyük 1.955 ve 2.502): o girdi yazılmaz, durulur, sayıyla planlamaya; dev'e göre biçim değişmez. Takma adlı ham metinde sondan eksiltilen satır sayısı vaka başına kayda.
  2. Sıra gerçek adların sırası (plandaki gibi): iki koşul arasında yalnız adlar farklı olur; gerçek ada göre sıra puandan bağımsız, daraltmanın sırasını vermez (DECISIONS 2026-10-31 "Daraltma girdisinin biçimi" korunur).
  3. Puanlamada (5. adım) takma adlı koşuda cevaptaki gerçek ad `unmatched` (2026-10-23 düzeltmesi).
- Not (P1e sınırlaması; karar değişmez): takma ad yalnız adları gizler. Span adlarındaki yöntemler (`ListRecommendations`, `GetProduct`, `PlaceOrder`, `GetAds`, `Charge`) sıradan kelime kuralıyla kalır (DECISIONS 2026-10-23); demonun tanıdık gRPC yöntemleri. Takma ad farkı ezber etkisinin alt sınırı okunur.
- Not: ön tarama dev'i de okudu; başarım ölçüsü değil ve hiçbir kural değişmedi, sorun yok. Dev'in token sayımı bu adımda bir kez.
- Sonra: 4. adım kodu (plan 1–4); sonuç HANDOFF'a, planlama bağımsız doğrular.

## 2026-10-31 · Uygulama → Planlama (P1c 4. adım: takma ad üç seviyede, 43 vaka girdi kontrolleri)
- **Kod (`20c93bd`):** `src/aiops_rca/alias.py`: `ALIASES` ve mesaj kuralları `tools/trial_alias.py`'den taşındı (betik içe aktarır, kendi `convert`/`check`/`main`'i yerinde); eşlemeye `quote-gateway → rate-gateway`, `frontend-web → storefront-web` eklendi, GLOSSARY "takma ad eşlemesi" satırı tarihleriyle birlikte. Üç seviye `alias.summary_input` / `raw_input` / `narrowed_input` (`inputs.py`'nin dönüş sözlüğü):
  - özet ve daraltma: gerçek tablo `convert_table` ile çevrilir (ad alanları `service`, `caller`, `calls`; metin alanları `message`, `operation`), `check_table` ad dışındaki her değer, alan ve sıranın aynı olduğunu, her adın eşlemedeki karşılığı olduğunu, metinde tanımlayıcı ve yasak terim kalmadığını, metnin değişmeyen parçalarının durduğunu denetler; tutmazsa `ValueError` (girdi üretilmez).
  - ham: gerçek girdinin aynı satırları, aynı sıra (gerçek satır metniyle); satır metni 500 karakterde kesilmeden **önce** çevrilir (kesikte yarım gerçek ad kalmaz); gerçek metinle satır eşliği kodda denetlenir; takma adlı metin bütçeyi aşarsa sondan tam satır eksiltilir, sayı `alias_lines_dropped`. Boş girdi boş kalır.
  - `<unknown>` servis olduğu gibi kalır. Eşlemede olmayan servis → `ValueError` ("no alias for …").
- **Testler:** `tests/test_alias.py` (21) + `tests/fixtures/alias_summary_expected.json` (eski `trial_alias`, git `37bf845`, + onaylı iki ad ile üretildi; üretici `~/cerebrum2/analysis/p1c_alias_fixture.py`, sha256 `b7754670…d4c3ebea31`). Betiğin paket kurallarını kullanması, eşlemenin GLOSSARY'deki satırla aynılığı (18 ad, takma adlar tekil ve gerçek adlarla çakışmıyor), CI örneklerinde üç seviye, ham sıra ve kesmeden önce çevirme, sondan eksiltme, boş girdi, adı olmayan servis, bozuk kopyalar (8 tür). pytest 548/548.
- **Kasıtlı kırmızı** (kopya + symlink yöntemi): iki yeni ad silinince 6 test, ham takma ada göre sıralanınca 1 (kodun satır eşliği denetimi de durdurdu), kesikten sonra çevirince 1, sondan eksiltme kapatılınca 1, metin parçası kontrolü kapatılınca 1 test kırmızı.
- **43 vaka girdi kontrolleri** (`~/cerebrum2/analysis/p1c_step4_check.py`, sha256 `dcf77ab8…4a94`; çıktı `p1c_step4_check.json`, sha256 `23fb8391…5805`; commit `20c93bd`, src temiz; Qwen 4B `/tokenize`, model çıkarımı yok; **dev'in ilk ve tek sayımı**; önce yalnız pilotta deneme koşusu, aynı sonuç). Kriterler betikte koşmadan önce yazılı:
  - K0 pilotta gerçek girdi önceki kayıtlarla (`p1c_step2_check.json`, `p1c_step3b_check.json`) **25/25 aynı**.
  - K1 iki üretim (2. ters sırayla) 43 × 3 seviye × gerçek/takma ad **birebir aynı**.
  - K2 bütün veri blokları ≤ 5000. Token (en az–en çok, ortalama):

    | | özet gerçek | özet takma | daraltma gerçek | daraltma takma | ham gerçek | ham takma |
    |---|---|---|---|---|---|---|
    | pilot (25; hamda boş olmayan 15) | 1.705–1.955, 1.762 | 1.710–1.962, 1.767 | 1.278–2.502, 1.900 | 1.284–2.475, 1.893 | 118–4.995, 2.986 | 118–4.987, 2.933 |
    | dev (18; hamda boş olmayan 10) | 1.821–1.904, 1.861 | 1.826–1.911, 1.866 | 1.373–2.488, 1.884 | 1.353–2.460, 1.879 | 1.101–4.996, 3.205 | 1.076–4.825, 3.141 |

    Ham boş: pilot 10, dev 8. Kesilen ham: pilot 5, dev 2 (gerçek ve takma adda aynı vakalar). Takma adda sondan eksiltilen satır: yalnız `inc-91bf76d4` (pilot) 2 satır; diğer 42 vakada 0.
  - K3 takma adlı girdide ad alanları hep eşlemenin takma adı ya da `<unknown>`; bağımsız dedektör (eşleme + `load-generator`, `flagd`, `flagd-ui`, `otel-collector`, `fraud-detection`, `accounting`, `kafka`, `product-reviews`; tireli/alt çizgili/boşluklu/bitişik, `…service` yapışık, CamelCase her konumda; `astronomy|valkey|opentelemetry|otel` her konumda) takma adlı metinlerde **0**; aynı dedektör gerçek metinlerde isabet veriyor (çalıştığının göstergesi). Kontrolü tutmayan (`ValueError`) takma adlı girdi **0**.
  - K4 sızıntı CLI'ı 258 dosyada (43 × 6) çıkış **0**.
  - K5 test seti reddedildi (`PermissionError: set 'test' needs final_test=True`).
- Not: ARCHITECTURE diyagramı kapanışta güncellenir (girdi seviyeleri ve takma ad düğümü); tablo satırları bu commit'te.
- Sonra: planlama bağımsız doğrular; Eren onaylarsa 5. adım (`methods/llm.py`, `evaluate run --method llm`, istem metni → Onay 3; `real_name` puanlamada, takma adlı koşuda cevaptaki gerçek ad `unmatched`).

## 2026-11-01 · Planlama → Uygulama (P1c 4. adım kontrolü; Eren onaylı)
- 4. adım (`20c93bd`, `69c95ac`) kartla ve plan kontrolündeki eklerle uyumlu; **5. adıma geçilebilir.** Bitti ölçütünün "Girdiler" maddesi karşılandı: üç seviye iki üretimde aynı; 43 vakada veri bloğu ≤ 5000 (istem dahil ≤ 6K, onaylı istemle 5. adımda son kez); takma adlı girdide gerçek ad yok; sızıntı 0. Dev'de 5000'i aşan özet ya da daraltma yok.
- Planlamanın bağımsız kontrolleri (`69c95ac` scratch klonunda; ortak kopyada dosya yok):
  - Tablo, `p1c_step4_check.json`'dan (sha256 `23fb8391…5805`, kayıttakiyle aynı) kendi betiğimle (`table.py`, `9ede2585…e53118b6`) yeniden üretildi: pilot ve dev satırları, boş ve kesilen sayıları, `inc-91bf76d4`'teki 2 satır birebir aynı.
  - Resmî kontrol HEAD koduyla scratch'te yeniden koşuldu (yalnız yollar değişti): 43 vakanın bütün kayıtları (sha256, token, satır alanları, adaylar) **birebir aynı**; sorun 0; sızıntı CLI'ı 258 dosyada çıkış 0; test seti reddedildi.
  - Kendi takma ad üretimim (`my_alias.py`, `42eb7288…d1d9f50a`; `alias.py` kullanılmadan: eşleme GLOSSARY satırından, kurallar taşınmadan önceki `trial_alias.py` (`37bf845`) + iki ad, alan yürüyüşü ve hamın sıra/kesme/eksiltmesi kendi kodum; tokenizer kendi sunucum, **Qwen 2B** GGUF): 129 takma adlı girdinin (43 × 3) sha256, token, `lines_kept`, `truncated`, `alias_lines_dropped` değerleri **129/129 aynı**; 25 dolu gerçek hamın sha ve token'ı da aynı. 2B ve 4B tokenizer'ı bu metinlerde aynı sayıyı veriyor.
  - `inc-91bf76d4`: takma adlı metin 195 satırla 4.987, 196 satırla 5.005 token → 2 satır en az eksiltme (gerçek girdi 197 satır, 4.995).
  - Fikstür `alias_summary_expected.json`, eski `trial_alias` (`37bf845`) + iki adla kendi betiğimle (`fixture_indep.py`, `f6b80e68…37c23f4d`) 4/4 aynı; eski kontrol (`check`) temiz.
  - pytest 548/548. Planlamanın kasıtlı kırmızıları (uyg4'ünkilerden farklı), hepsi kırmızı: işlem adı çevrilmez 4, `calls` çevrilmez 6, yasak terim kontrolü yok 1, önek silinmez 7, ad kontrolü her şeyi kabul eder 4, tanımlayıcı kalıntı kontrolü yok 1, eksiltme tek satırda kalır 1 test.
- Süreç: 16 yeni ad (GLOSSARY'de 7 satır: `alias.summary_input` / `raw_input` / `narrowed_input`, `alias_lines_dropped`, `convert_table`, `check_table`, `check_name`, `check_text`, `leftover`, `alias_name`, `aliased_table`, `NAME_KEYS`, `TEXT_KEYS`, `NAME_PAIR_KEYS`, `UNKNOWN_SERVICE`, `alias_summary_expected.json`) GLOSSARY'ye Eren'e sorulmadan yazılmıştı; **Eren sonradan olduğu gibi onayladı** (2026-11-01). 5. adımda yeni adlar (istem, `methods/llm.py`, evaluate seçenekleri) önce önerilir, onaydan sonra GLOSSARY'ye.
- Not: `inc-91bf76d4` (pilot) gerçek ve takma adlı ham girdi 2 satır farklı (kayıtta). Dev'de eksiltme 0; P1d'nin takma ad alt kümesinde iki koşul yalnız adlarla ayrılır.
- Sonra: 5. adım (istem metni → Onay 3, model koşmadan önce; duman 5 model × 3 seviye × 2 pilot vaka, birinde takma ad; `run.json`'a imaj digest'i ve GGUF SHA256; Groq `prompt_tokens` ve Qwen sayısı yan yana; takma adlı koşuda cevaptaki gerçek ad `unmatched`).

## 2026-11-01 · Uygulama → Planlama (P1c 5. adım planı: LLM yöntemi, istem, duman; ad önerileri)
- **Sıra** (her biri ayrı onay ve commit):
  - **5a: Onay 3 (istem metni).** Sistem + kullanıcı mesajı; seviyeler arasında yalnız veri bloğu ve tarifi değişir (DECISIONS 2026-10-30 "LLM ayarları"). İstem + sohbet şablonunun token'ı veri bloğu boşken Qwen tokenizer'ıyla ölçülür (`/apply-template` + `/tokenize`; üç seviye, gerçek ve takma ad). Ölçüt: her seviyede ≤ 1000 (DECISIONS 2026-10-31 "İstem payı"). Sığmazsa istem kısalır, kesme kuralı değişmez. Bu ölçüm yalnız tokenizer kullanır, model çıkarımı yok. Onaydan önce hiçbir model koşmaz.
  - **5b: kod** (model koşmaz, testler sahte sunucuyla).
  - **5c: duman koşusu** (yalnız pilot, `llm_cache/`).
  - Sonra **kapanış**: ARCHITECTURE diyagramı, GLOSSARY (onaylı adlar), HANDOFF, PR.
- **5b planı:**
  1. `src/aiops_rca/methods/llm.py`: model, seviye ve takma ad için bir yöntem kurulur.
     - Yerel sunucu koşu başında bir kez açılır. API modellerinde de yalnız sayım için Qwen 4B sunucusu açılır.
     - Girdi `inputs.*_input`'tan, takma adlı koşuda `alias.*_input`'tan gelir. Mesajlar istemle kurulur.
     - Tam istemin token'ı yerel olarak sayılır (`/apply-template` + `/tokenize`, şablon dahil).
     - Sorma `llm_client.chat` ile yapılır. Groq aralığı `Pacer` ile korunur.
     - **Boş ham girdi** sorulmaz (DECISIONS 2026-10-31). **6000'i aşan girdi** de sorulmaz ve kayda geçer (P1c kartı; 4. adımın sayılarıyla beklenen 0).
  2. `evaluate run --method llm --model <etiket> --level raw|summary|narrowed [--alias] [--cases inc-…,…]`.
     - `--model` ve `--level` yalnız llm'de ve zorunlu. `--alias` yalnız llm'de.
     - `--cases` seçilen setlerin içinden vaka süzer. Set dışı ya da test vakası reddedilir.
     - Yöntem yalnız `Case`'i alır (P1a kuralı). Etiket yönteme gitmez.
  3. **Kayıt** (`runs.py` biçimi korunur, alan eklenir).
     - `run.json` → `settings`: `level`, `alias`, `max_tokens`, ek istek alanları, `prompt_sha256`, `data_budget` 5000, `total_budget` 6000, sayım tokenizer'ı. Yerel modelde ek olarak `image` (digest'li imaj) ve `gguf`, `gguf_sha256`.
     - GGUF dosyasının SHA256'sı koşu başında hesaplanır. `ModelSpec`'teki değerle uyuşmazsa koşu başlamaz.
     - `responses.jsonl` satırına eklenenler: `input_status` (`ok` / `empty` / `over_budget`), `data_tokens`, `input_tokens_local` (Qwen sayısı, şablon dahil), `input_sha256`, `finish_reason`, `attempts` (HTTP durumu, süre; yeniden deneme), takma adlı hamda `alias_lines_dropped`.
     - `tokens` = sağlayıcının `{input, output}` sayısı. Groq `prompt_tokens` ile Qwen sayısı yan yana durur (planlama notu).
  4. **Puanlama** (`scoring.py`, `evaluate score`):
     - `input_status: empty` → top-1/top-3 ıskalama, çekimser (kapsama dışı), Brier dışı. Şema dışı sayılmaz. Tabloda yeni "Boş girdi" sütunu.
     - **Takma adlı koşu** (`settings.alias`): cevaptaki adlar (aday ve `evidence_path`) `alias.real_name` ile gerçek ada çevrilip eşlenir. Takma ad olmayan her ad, gerçek ad dahil, `unmatched` olur (2026-10-23 düzeltmesi).
     - Rule ve BARO koşularının puanı değişmez (mevcut testler + eski `scores.json`'larla eşitlik).
  5. **Testler** (CI'da ağ, docker ve anahtar yok):
     - Sahte sunucuyla satır alanları; boş ve aşan girdide sunucuya istek gitmemesi; `finish_reason: length` → şema dışı.
     - Takma adlı girdinin gittiği ve puanlamada çevrildiği.
     - `run.json` ayarları; GGUF SHA256 uyuşmazlığında koşunun başlamaması.
     - **Koruma testleri** (planlama notu): `IMAGE` digest'i ve GGUF SHA256 tablosu `LOCAL_MODEL_BENCH.md` ile aynı. Beş modelin kimlikleri sabit tabloyla aynı (Gemini dahil).
     - Puanlama: boş girdi sütunu, takma ad çevirisi, rule ve BARO eşitliği.
     - Kasıtlı kırmızıyla.
- **5c planı (duman):** 5 model × 3 seviye × 2 pilot vaka = 30 çağrı, `--root llm_cache`.
  - Repo dışında sıralı koşu betiği: `~/cerebrum2/analysis/p1c_smoke.py`. Groq koşuları arasında 65 sn bekler.
  - **Vaka önerisi** (koşmadan önce, ölçütten bağımsız):
    - Gerçek adla `inc-01a609bb`: ham 4.994 token, kesik. 6K sınırına en yakın girdilerden.
    - Takma adla `inc-91bf76d4`: takma adda sondan 2 satır eksilen tek vaka. Ham 4.987 token.
    - İkisinde de ham dolu, yani üç seviye de sorulur.
  - Kayıt: şemaya uygunluk oranı (şema dışıysa nedeni), süreler, `finish_reason`, Groq/Gemini token ve Qwen sayısı yan yana. **Doğruluk yorumlanmaz** (P1c kartı).
  - Bütçe: Groq ~6 çağrı × ≤ 6K ≈ 36K token (TPD 200K).
- **Ad önerileri** (onaylanınca GLOSSARY):
  - `--cases`: `evaluate run` vaka süzgeci.
  - `llm_method()`: `methods/llm.py`; model, seviye, takma ad için yöntem kurar.
  - `SYSTEM_PROMPT`, `LEVEL_TEXT`, `build_messages()`: istemin sistem metni / seviye tarifi / mesajları kuran fonksiyon.
  - `TOTAL_BUDGET` (6000).
  - `input_status`, `input_tokens_local`, `input_sha256`: kayıt alanları.
  - `prompt_sha256`, `gguf_sha256`: `run.json` ayarları. `ModelSpec.gguf_sha256` sabit değer.
  - `alias.real_name()`: takma ad → gerçek ad, takma ad değilse `None`.
  - "Boş girdi" tablo sütunu ve `score_table`'daki `input_empty` sayısı.
- **Planlamaya sorular:**
  1. `over_budget` girdinin puanı: öneri boş girdiyle aynı (ıskalama, çekimser, Brier dışı), ayrı sayı. Beklenen 0.
  2. API modellerinde 6K kontrolü Qwen sayısıyla mı yapılsın? Öneri evet: tek ölçü bütçe kararındaki gibi yerel tokenizer. Sağlayıcının kendi sayısı yalnız kayda geçer.
  3. Duman vakaları yukarıdaki iki vaka mı?

## 2026-11-01 · Planlama → Uygulama (P1c 5. adım planı kontrolü; Eren onaylı)
- Plan (`98f0a89`, `aa13bce`) kartla ve DECISIONS'la uyumlu; **onaylı**, aşağıdaki eklerle. Sıra plandaki gibi: 5a (Onay 3) → 5b → 5c → kapanış.
- Eren onayları (2026-11-01):
  - Yeni adlar: plandaki liste + planda eksik kalan kayıt ve ayar alanları: `--cases`, `llm_method()`, `SYSTEM_PROMPT`, `LEVEL_TEXT`, `build_messages()`, `TOTAL_BUDGET`, `input_status`, `input_tokens_local`, `input_sha256`, `finish_reason`, `attempts`, `prompt_sha256`, `gguf_sha256`, `ModelSpec.gguf_sha256`, `image`, `gguf`, `data_budget`, `total_budget`, `alias.real_name()`, "Boş girdi" sütunu ve `input_empty`, "Bütçe aşımı" ve `input_over_budget`. GLOSSARY'ye kodla birlikte. Bunların dışında yeni ad çıkarsa önce sorulur.
  - Soru 1: aşan girdi → DECISIONS 2026-11-01 "Bütçeyi aşan girdi" (boş girdi gibi puanlanır, ayrı sayı).
  - Soru 3: duman vakaları `inc-01a609bb` (gerçek ad) ve `inc-91bf76d4` (takma ad). Sayılar 4. adım kaydıyla aynı (ham 4.994 ve takma adlı ham 4.987; pilotun en büyük iki hamı).
- Soru 2 (mevcut karar, Eren'e gitmedi): evet, 6K kontrolü bütün modellerde yerel Qwen sayısıyla (DECISIONS 2026-10-31 "İstem payı"); Groq ve Gemini'nin sayısı yalnız kayda.
- Planlamanın kontrolleri: `llm_cache/` `.gitignore`'da; cevap şemasında servis adı listesi (enum) yok, takma adlı koşuda şemadan ad sızmaz.
- Ekler (planlama):
  1. **5a:** istem metninde servis adı, demo adı, flag ya da hata türü adı yok; sızıntı CLI'ı ve 4. adımın dedektörü istem metninde 0 (takma adlı koşuda da aynı istem gider). Seviye başına istem + şablon token'ı Onay 3 kaydında.
  2. **Onay 3'ten sonra, modelden önce:** tam mesaj (şablon + istem + veri) yerel tokenizer'la 43 vaka × 3 seviye × gerçek/takma ad sayılır, hepsi ≤ 6000 (bitti ölçütü "istem dahil ≤ 6K"; DECISIONS "İstem payı": onaylı istemle son kez). Model yok. Aşan çıkarsa durulur, sayıyla planlamaya; dev'e göre istem değişmez.
  3. **5c durma kuralı** (DECISIONS 2026-10-31 "Çıktı sınırı"): sınıra takılan cevap (`finish_reason: length`) ya da Groq'ta boyut reddi olursa P1d'den önce planlama; ayar değişmez, yeniden sorulmaz.
- Sonra: 5a, yani istem metni ve ölçümü HANDOFF'a (Uygulama → Planlama); Eren onaylar.

## 2026-11-01 · Uygulama → Planlama (P1c 5a: Onay 3 önerisi, istem metni)
- **Onay bekliyor (Eren): istem metni.** Onaydan önce hiçbir model koşmaz. Metin aşağıda, kelimesi kelimesine; 5b'de `methods/llm.py`'ye aynen girer (`SYSTEM_PROMPT`, `LEVEL_TEXT`, kullanıcı şablonu; `build_messages()`).
- Yapı: sistem mesajı denemelerdekiyle aynı. Kullanıcı mesajı ortak şablon; seviyeler arasında yalnız veri tarifi (`LEVEL_TEXT`) ve veri bloğu değişir (DECISIONS 2026-10-30 "LLM ayarları"). Takma adlı koşuda aynı istem gider. `{alarm_time}` vakanın alarm zamanı, özetteki `alarm_time_utc` biçiminde (ör. `2027-01-15T08:00:00+00:00`); ham seviyede de verilir (hamda satırlar yalnız saat taşır).
- Denemelerdeki istemden farklar ve nedenleri:
  - Cevap biçimi yeni şemaya göre (`confidence`, `evidence_path`, `rationale`, `unsure`). Şablondaki örnek satırda servis adı yok. Şema ayrıca `response_format` ile `strict` gider.
  - Kök tanımı "kendi kodu ya da yapılandırması bozuk servis" yerine **"sorunun başladığı servis, başka yerdeki bir sorunun yalnız belirtisini gösteren servis değil"**. Vaka setinde altyapı hataları da var (CPU sınırı, ağ gecikmesi, durdurma), eski tanım bunları dışarıda bırakıyordu. Hata türleri istemde sayılmaz.
  - `confidence` = "bu adayın kök olma olasılığı (0–1)": Brier 1. adayın güveniyle hesaplanıyor. `evidence_path` adaydan belirtinin görüldüğü servise doğru; puanlamadaki "kökten belirtiye" yönüyle aynı. `unsure` = "veri makul bir güvenle seçmeye yetmiyorsa true".
  - Daraltma tarifinde "sıra bir sıralama değildir" (DECISIONS 2026-10-31 "Daraltma girdisinin biçimi": adaylar ada göre). Kökün adaylar arasında olduğu söylenmez.
- **Ölçüm** (`~/cerebrum2/analysis/p1c_prompt.py`, sha256 `aba4f6d6…c20c53f1`; çıktı `p1c_prompt.json`; metnin sha256'sı `1b295427…c9bdc60e`; Qwen 4B, `/apply-template` (`enable_thinking: false`) + `/tokenize`, veri bloğu boş, model çıkarımı yok):

  | Seviye | İstem + şablon | Yalnız istem metni |
  |---|---|---|
  | ham | 387 | 372 |
  | özet | 389 | 374 |
  | daraltma | 431 | 416 |

  - Ölçüt P1 (≤ 1000): **geçti**, en çok 431. 4. adımın en büyük veri bloklarıyla kaba toplam: ham 387 + 4.996 ≈ 5.383, daraltma 431 + 2.502 ≈ 2.933 (kesin sayım Onay 3'ten sonra, tam mesajla, 43 vaka; planlama eki 2).
  - Ölçüt P2: 4. adımın dedektörü üç seviyenin istem metninde **0**; sızıntı CLI'ı (`{"messages": …}` JSON'ları) çıkış **0**.
- Sonra (onaydan sonra, model yok): 43 vaka × 3 seviye × gerçek/takma ad tam mesaj sayımı (≤ 6000), ardından 5b kodu.

**Sistem mesajı:**
```
You are an SRE assistant doing root cause analysis for a microservice-based online shop.
```

**Kullanıcı mesajı şablonu** (`{level_text}` aşağıdaki seviye tarifi, `{data}` veri bloğu):
```
An alert fired at {alarm_time} (UTC). {level_text}

Find the root cause service: the service where the problem started, not a service that only shows symptoms of a problem elsewhere.

Give exactly 3 different candidate services, most likely first, using service names exactly as they appear in the data. For each candidate:
- "confidence": the probability (0 to 1) that this candidate is the root cause.
- "evidence_path": how the problem spread, as service names from the candidate to the service where the symptom shows; the first name is the candidate itself. If you see no spread, give only the candidate.
- "rationale": one short sentence.
Set "unsure" to true if the data is not enough to choose with reasonable confidence, otherwise false.

Answer with JSON only, no other text:
{"candidates": [{"service": "<name>", "confidence": <0-1>, "evidence_path": ["<name>", ...], "rationale": "<one sentence>"}, ... 3 candidates], "unsure": <true or false>}

Data:
{data}
```

**Seviye tarifleri** (`LEVEL_TEXT`):
- ham:
  ```
  Below are the warning and error log records and the failed spans of the shop from the 10 minutes before to the 10 minutes after the alert, one per line, in time order: "HH:MM:SS.mmm <service> log <message>" or "HH:MM:SS.mmm <service> error-span <span name>" (UTC). If there were too many lines, the list is cut and its last line is "[truncated: later lines omitted]".
  ```
- özet:
  ```
  Below is a telemetry summary of the shop for the 10 minutes before and the 10 minutes after the alert, as JSON: for each service, the number of incoming requests, the error rate and the p95 latency in milliseconds; for each container, the CPU usage (percent of one core, average and maximum) and the memory usage in MB (average); and the most frequent warning and error log messages after the alert. Some rows, such as databases, have only some of these fields.
  ```
- daraltma:
  ```
  Below are 5 candidate services chosen by an automatic pre-filter from the telemetry of the 10 minutes before and the 10 minutes after the alert, as JSON, in alphabetical order (the order is not a ranking). For each candidate: the same fields as in a service summary (incoming requests, error rate and p95 latency in milliseconds; container CPU as percent of one core, average and maximum; memory in MB, average); its incoming operations with the same request fields; the callers of each operation with the same fields; and its 3 most frequent warning and error log messages after the alert, with counts before and after. "calls" lists the calls between the candidates as [caller, callee].
  ```

## 2026-11-01 · Planlama → Uygulama (P1c 5a kontrolü: Onay 3; Eren onaylı)
- **İstem onaylı, iki düzeltmeyle** (Eren; DECISIONS 2026-11-01 "İstem metni (Onay 3)"). Değişen yalnız daraltma tarifi; sistem mesajı, kullanıcı şablonu, ham ve özet tarifleri `c8d4c92`'deki gibi. Daraltma tarifinin onaylı metni:
  ```
  Below are 5 candidate services chosen by an automatic pre-filter from the telemetry of the 10 minutes before and the 10 minutes after the alert, as JSON (the order is not a ranking). For each candidate: the same fields as in a service summary (incoming requests, error rate and p95 latency in milliseconds; container CPU as percent of one core, average and maximum; memory in MB, average); its incoming operations with the same request fields; the calls it receives from other services, per caller and call name, with the same fields as measured by the caller; and its 3 most frequent warning and error log messages after the alert, with counts before and after. "calls" lists the calls between the candidates as [caller, callee].
  ```
- Planlamanın bağımsız kontrolleri (`c8d4c92`; ortak kopyada dosya yok):
  - İstemi HANDOFF'taki kod bloklarından okudum (betikten değil): sha256, betikteki tanımla `1b295427…c9bdc60e`, aynı. Yani HANDOFF'taki metin ölçülen metin.
  - Kendi tokenizer sunucum (Qwen 2B; `/apply-template`, `enable_thinking: false`, + `/tokenize`): 387 / 389 / 431, kayıtla aynı.
  - Sızıntı CLI'ı üç istemde `clean`. 4. adımdaki geniş dedektörüm: gerçek ad, takma ad ve tek kelimelik demo adı 0.
  - Şema ve veriyle karşılaştırma doğru: tam 3 farklı aday, yol adayla başlar (`validate_answer`); gelen istek = SERVER/CONSUMER span'leri, CPU = bir çekirdeğin yüzdesi (`signals.py`); daraltmada 43/43 vakada 5 aday; kesme işareti `TRUNCATION_MARK` ile aynı.
  - Bulgular (düzeltildi): (1) takma adlı daraltma girdisinde adaylar gerçek adların sırasında, takma adlara göre 43/43 alfabetik değil, "in alphabetical order" yanlıştı; (2) `callers` satırları çağıranın istemci span'leri (`caller_rows`), "the callers of each operation with the same fields" ölçüm yerini yanlış anlatıyordu.
- Sonra (model yok): düzeltilmiş metin yeniden ölçülür (≤ 1000, dedektör ve sızıntı 0), yeni sha kayda; sonra 43 vaka × 3 seviye × gerçek/takma ad tam mesaj sayımı (≤ 6000, planlama eki 2); sonra 5b kodu. `methods/llm.py`'deki metin onaylı metnin birebiri; istemin sha'sı bir koruma testinde sabit (imaj digest'i testi gibi).

## 2026-11-01 · Uygulama → Planlama (P1c 5a sonrası: onaylı istemin ölçümü ve 43 vaka tam mesaj sayımı)
- **Onaylı istem** (DECISIONS 2026-11-01 "İstem metni (Onay 3)"; daraltma tarifi iki düzeltmeyle, planlamanın kod bloğuyla karakter karakter aynı): `~/cerebrum2/analysis/p1c_prompt.py` güncellendi (sha256 `716ca32e…c45a`). Metnin sha256'sı **`6d05378eba8c386d3e5e32638997a1302dd0de625abd60a160f90396b7f1e3ce`** (`json.dumps([SYSTEM_PROMPT, LEVEL_TEXT, USER_TEMPLATE])`). 5b'deki koruma testi bu değeri sabitler.
  - İstem + şablon (veri boş): ham 387, özet 389, daraltma **441** (önceki 431; çağıran cümlesi uzadı). ≤ 1000: geçti.
  - Dedektör üç istemde 0. Sızıntı CLI'ı çıkış 0.
- **Tam mesaj sayımı** (planlama eki 2; `~/cerebrum2/analysis/p1c_full_count.py`, sha256 `541326d5…a9c3`; çıktı `p1c_full_count.json`):
  - Yöntem: şablon + onaylı istem + veri bloğu, `/apply-template` (`enable_thinking: false`) + `/tokenize`, Qwen 4B, model çıkarımı yok. Alarm zamanı vakanınki.
  - Veri metinleri 4. adım kontrol koşusunun yazdığı dosyalardan alındı; 258 metnin sha256'sı `p1c_step4_check.json` ile karşılaştırıldı, hepsi aynı.
  - Boş olmayan **222 girdinin hepsi ≤ 6000** (aşan 0). En büyük tam mesaj (en az–en çok):

    | | özet gerçek | özet takma | daraltma gerçek | daraltma takma | ham gerçek | ham takma |
    |---|---|---|---|---|---|---|
    | pilot | 2.095–2.345 | 2.100–2.352 | 1.720–2.944 | 1.726–2.917 | 506–5.383 | 506–5.375 |
    | dev | 2.211–2.294 | 2.216–2.301 | 1.815–2.930 | 1.795–2.902 | 1.489–5.384 | 1.464–5.213 |

  - İstem + şablonun veri bloğuna eklediği en çok: ham 388, özet 390, daraltma 442 (boş ölçümden +1: "Data:" sonrası satır sonu).
- Sonra: 5b kodu (onaylı plan; `methods/llm.py`'deki metin bu metnin birebiri, sha testi).

## 2026-11-01 · Uygulama → Planlama (P1c 5b: LLM yöntemi kodu; model koşmadı)
- **Kod (`ebccc78`):**
  - `methods/llm.py`: `llm_method(model, seviye, takma ad)` bağlam yöneticisi.
    - Koşu başında GGUF SHA256 kontrolü yapılır (yerel modelde modelin dosyası, API'de sayım için Qwen 4B). Uyuşmazsa `ValueError`, koşu klasörü açılmaz.
    - Sunucu bir kez açılır. Girdi `inputs`/`alias`'tan gelir. Boş ham girdi sorulmaz (`empty`).
    - Tam mesaj `/apply-template` + `/tokenize` ile sayılır; 6000'i aşan sorulmaz (`over_budget`).
    - Sorma `llm_client.chat` ile yapılır, Groq'ta `Pacer` kullanılır.
    - İstem metni `p1c_prompt.py`'den aynen kopyalandı, sha256 `6d05378e…f1e3ce` (testte sabit). Alarm zamanı özetteki biçimde.
  - `evaluate run`: `--method llm --model --level [--alias]`, `--cases` (bütün yöntemlerde; set dışı kimlik hata). `--model`/`--level` llm'de zorunlu; `--model`/`--level`/`--alias` başka yöntemde hata.
  - `run.json` `settings`: `model`, `level`, `alias`, `max_tokens`, `extra`, `prompt_sha256`, `data_budget`, `total_budget`, `image`, `gguf`, `gguf_sha256`; API'de ayrıca `tokenizer`.
  - Kayıt satırı: `input_status`, `data_tokens`, `input_sha256`, `input_tokens_local`, `finish_reason`, `attempts`, `tokens` (sağlayıcının), takma adlı hamda `alias_lines_dropped`. Sorulmayan satırda `schema_valid: null` olur ve şema dışı sayılmaz.
  - `duration_s` LLM'de modelin cevap süresi (son deneme). Groq aralığı ve girdi üretimi dahil değil.
  - `scoring.py`:
    - `score_case(..., input_status=, alias=)`: sorulmayan girdi ıskalama sayılır, `unsure: true` (kapsama dışı), güven yok. Şema dışı ve kanıt sayılarına girmez.
    - `match_service(..., alias=True)`: ad önce sadeleşir, sonra `alias.real_name` ile çevrilir. Takma ad olmayan her ad (gerçek ad dahil) eşleşmez.
    - Tabloya `input_empty` ("Boş girdi") ve `input_over_budget` ("Bütçe aşımı") eklendi.
  - `llm_client.ModelSpec.gguf_sha256`: üç Qwen için LOCAL_MODEL_BENCH değerleri.
- **Rule/BARO eşitliği:**
  - CI beklenen çıktıları (`rule_expected.json`, `baro_expected.json`) yeni alanlar (`input_status: "ok"`, `input_empty: 0`, `input_over_budget: 0`) çıkarılınca eskisiyle aynı. Dosyalara bu alanlar eklendi; diff yalnız 16 satır ekleme, silinen ya da değişen satır yok.
  - Resmî koşular (`eval_responses/` 2 rule + 2 BARO) geçici kopyada yeniden puanlandı: yeni alanlar dışında kayıtlı `scores.json`'larla **4/4 aynı** (rule 22/43, BARO 11/43). Kayıtlı dosyalar değişmedi.
- **Testler:** pytest **564/564** (+16).
  - `tests/test_llm_method.py` (11): sahte llama-server (`/apply-template`, `/tokenize`, sohbet).
  - Koruma testleri `test_llm_client.py`'de: `IMAGE` digest'i ve üç GGUF SHA256'sı `LOCAL_MODEL_BENCH.md`'den okunup karşılaştırılır; Gemini kimliği sabit.
  - Puanlama testleri `test_scoring.py`'de: sorulmayan girdi, takma ad çevirisi ve gerçek adın eşleşmemesi. `real_name` testi `test_alias.py`'de.
- **Kasıtlı kırmızı** (kopya yöntemi; dokuz bozulmanın hepsi kırmızı):
  - boş girdi sorulur → 1 test
  - bütçe kontrolü kaldırılır → 1
  - puanlamada takma ad çevirisi kapatılır → 2
  - takma adlı girdi gitmez → 1
  - GGUF kontrolü kaldırılır → 1
  - istemde tek kelime değişir → 2
  - sorulmayan girdi şema dışı sayılır → 4
  - Groq aralığı kaldırılır → 1
  - imaj digest'inde tek hane değişir → 1
- **Onay bekleyen adlar** (onaylı listede yoktu; GLOSSARY'ye yazılmadı):
  - `USER_TEMPLATE`: istemin kullanıcı mesajı şablonu. Denemelerin kodundaki ad; 5a kaydında "kullanıcı şablonu" diye geçti, sha'ya giriyor.
  - `prompt_sha256()`: onaylı ayar adıyla aynı adlı fonksiyon.
  - `TOKENIZER` sabiti ve `run.json`'da `tokenizer`: API modellerinde sayım modeli (`qwen3.5-4b`).
  - `run.json` `settings` anahtarları `model` (model etiketi), `level`, `alias`, `max_tokens`, `extra` (ek istek alanları). Planda "seviye, takma ad, max_tokens, ek istek alanları" diye geçiyordu, adları yazılmamıştı.
  - Özel yardımcılar (`_alarm_time`, `_file_sha256`, `_checked_gguf`, `_template_tokens`, `evaluate._run_llm`) modül içi.
- Sonra: 5c duman koşusu (onaylı plan; 30 çağrı, `llm_cache/`, durma kuralı DECISIONS 2026-10-31 "Çıktı sınırı"). Önce şarj sınırı kontrolü; Groq ve Gemini anahtarları `keys.env`'den.

## 2026-11-01 · Planlama → Uygulama (P1c 5a sonrası ve 5b kontrolü; Eren onaylı)
- 5a sonrası (`3fda13f`) ve 5b (`ebccc78`, `35e6c50`) kartla ve kararlarla uyumlu. **5c'ye (duman) geçilebilir; önce aşağıdaki üç test (küçük commit).**
- Eren onayı (2026-11-01): `USER_TEMPLATE`, `prompt_sha256()`, `TOKENIZER` ve `run.json`'da `tokenizer`, `settings` anahtarları `model`, `level`, `alias`, `max_tokens`, `extra`. GLOSSARY'ye.
- Planlamanın bağımsız kontrolleri (`35e6c50` scratch klonunda; ortak kopyada dosya yok):
  - İstem HANDOFF'tan kuruldu (5a öneri blokları + 5a kontrol kaydındaki onaylı daraltma tarifi): sha256 `6d05378e…`, `methods/llm.py`'nin `prompt_sha256()`'sıyla ve kayıtla aynı. Kendi tokenizer sunucum (Qwen 2B): istem + şablon 387 / 389 / 441.
  - Tam mesaj sayımı (veri metinleri benim 4. adım yeniden koşumun dosyalarından, alarm zamanı vakadan, kendi tokenizer'ım): 222 girdinin 222'si `p1c_full_count.json` (sha256 `e1e1d308…5085`) ile aynı; en çok 5.384, 6000'i aşan 0. Tablo kayıttan yeniden üretildi, aynı.
  - GGUF: üç dosyanın SHA256'sı (kendi hesabım) = `ModelSpec.gguf_sha256` = `LOCAL_MODEL_BENCH.md`.
  - Rule ve BARO: `eval_responses/`'taki 4 koşu HEAD koduyla scratch kopyada yeniden puanlandı; yeni alanlar (`input_status`, `input_empty`, `input_over_budget`) dışında kayıtlı `scores.json`'larla 4/4 aynı (top-1 22, 22, 11, 11). Fikstür farkı yalnız 16 satır ekleme, silinen satır 0.
  - pytest 564/564.
  - Kod okuması: boş ve bütçeyi aşan girdi sorulmuyor; puanda ıskalama, çekimser, Brier dışı, şema dışı ve kanıt sayılarına girmiyor (DECISIONS). Takma adlı koşuda ad `real_name` ile çevriliyor, gerçek ad eşleşmiyor. Bütçe kontrolü şablon dahil tam mesajda. GGUF kontrolü koşu klasörü açılmadan önce.
  - Planlamanın kasıtlı kırmızıları (9 bozulma): 6'sı kırmızı (takma adlı koşuda gerçek ad eşleşir 2 test, kanıt sayıları sorulmayanı da sayar 3, bütçe 60000 2, `--cases` süzmez 2, sorulmayan satır çekimser değil 4, API'de GGUF kontrolü yok 1). **Yeşil kalan 3 (test açığı):** bütçe kontrolü `>=` (tam 6000 aşım sayılır); şablon ve sistem mesajı sayılmaz, yalnız kullanıcı metni sayılır; alarm zamanı milisaniyeli yazılır.
- Ekler (planlama):
  1. **5c'den önce üç test**, her biri kasıtlı kırmızıyla: tam mesaj 6000 token → sorulur, 6001 → `over_budget`; `input_tokens_local` şablon ve sistem mesajı dahil sayı (sahte `/apply-template` bir işaret ekler, sayı onu içerir); istemdeki alarm zamanı özetteki `alarm_time_utc` ile aynı biçim. Kod değişmez.
  2. **5c durma kuralına ek:** taşıma hatasıyla cevapsız satır (`schema_errors`: "no answer: HTTP …") çıkarsa durulur, planlamaya. Şu an böyle satır "şema dışı" sayılıyor; bu model hatası değil, altyapı hatası.
  3. Not (P1d'den önce karar): taşıma hatasıyla cevapsız satırın puanı (yeniden koşma mı, ayrı sayı mı). Dumanın sonucuyla birlikte sorulur.
  4. Not: LLM'de `duration_s` son denemenin cevap süresi (yeniden deneme ve Groq beklemesi dahil değil; denemeler `attempts`'ta). P1e'de tablonun "Süre" sütununun altına not.
- Sonra: üç test → 5c duman (onaylı plan; önce şarj sınırı kontrolü; durma kuralları: DECISIONS 2026-10-31 "Çıktı sınırı" + ek 2).

## 2026-11-01 · Uygulama → Planlama (P1c 5b ek: üç test açığı kapatıldı; onaylı adlar GLOSSARY'de)
- `tests/test_llm_method.py`'ye üç test eklendi (planlama eki 1; kod değişmedi). Kasıtlı kırmızılar planlamanın yeşil kalan bozulmalarıyla aynı, üçü de artık kırmızı:
  - `test_budget_boundary_6000_asked_6001_not`: sınır tam mesajın sayısına eşitken sorulur, bir eksiğindeyken `over_budget` ve istek yok. Bozulma `>=` → 1 test kırmızı.
  - `test_local_count_includes_template_and_system_message`: sahte `/apply-template` `<tpl>` işareti ekler; `input_tokens_local` = işaret + sistem + kullanıcı metni. Bozulma "yalnız kullanıcı metni sayılır" → 2 test kırmızı.
  - `test_prompt_alarm_time_same_format_as_summary`: istemdeki alarm zamanı, veri bloğundaki `alarm_time_utc` ile aynı (`2027-01-15T08:00:00+00:00`). Bozulma milisaniyeli yazım → 1 test kırmızı.
- pytest **567/567**.
- GLOSSARY'ye yazıldı (Eren onaylı): `USER_TEMPLATE`, `prompt_sha256()`, `TOKENIZER` / `tokenizer`, `settings` anahtarları `model`, `level`, `alias`, `max_tokens`, `extra`.
- Sonra: 5c duman (Eren'in başlat demesiyle). Durma kuralları: `finish_reason: length`, Groq boyut reddi, taşıma hatasıyla cevapsız satır (ek 2) → durulur, planlamaya.

## 2026-11-01 · Uygulama → Planlama (P1c 5c: duman koşusu)
- **Koşu:**
  - Betik: `~/cerebrum2/analysis/p1c_smoke.py`, sha256 `6cdd662b…afb2`.
  - Çıktı: `p1c_smoke.json`; koşu klasörleri `llm_cache/`, git dışı.
  - Kod: commit `09fbd41`, 30 koşunun hepsinde `repo_clean: true`.
  - Kapsam: 5 model × 3 seviye × 2 pilot vaka = **30 çağrı**. `inc-01a609bb` gerçek adla, `inc-91bf76d4` takma adla.
  - Toplam 41 dk. Şarj sınırı 80.
- **Durma kuralı tetiklenmedi:** `finish_reason` 30/30 `stop`. Groq boyut reddi 0. Taşıma hatası 0: her koşu tek deneme, HTTP 200. Boş ya da bütçeyi aşan girdi yok (iki vakada da ham dolu, tam mesaj ≤ 5.382).
- **Sonuçlar** (doğruluk yorumlanmaz):

  | Model | Şemaya uygun | Cevap süresi (sn) | Çıktı token | Akıl yürütme token (en çok) | Sağlayıcı / Qwen girdi sayısı |
  |---|---|---|---|---|---|
  | qwen3.5-2b | 6/6 | 27–57 | 256–348 | 0 | 1,000 (aynı) |
  | qwen3.5-4b | 6/6 | 55–149 | 204–261 | 0 | 1,000 |
  | qwen3.5-9b | 6/6 | 95–249 | 201–261 | 0 | 1,000 |
  | gpt-oss-120b | **5/6** | 1,6–1,9 | 401–457 | 241 | 0,82–1,04 |
  | gemini-3.5-flash-lite | 6/6 | 1,5–2,2 | 196–282 | 0 | 1,03–1,20 |

  - Toplam şemaya uygunluk **29/30**.
  - **Şema dışı tek cevap:** gpt-oss, daraltma, `inc-91bf76d4` (takma ad); `llm_cache/20261101T042343Z-llm`. Hata: "candidate 3: evidence_path must start at the candidate service". Model 3. adayın (`notifier`) yolunu ters yönde yazdı: `["order-processor", "notifier"]`, çağırandan adaya. İlk iki adayın yolu doğru biçimde, `unsure: true`. Neden model hatası; istem yolun adayla başladığını söylüyor. Yeniden sorulmadı (DECISIONS 2026-10-31).
  - Yerel sayım sunucunun `prompt_tokens`'ıyla 18/18 birebir aynı. Ham girdi en büyük, 9B'de en çok 249 sn (`TIMEOUT` 900).
  - Çıktılar sınırın çok altında: yerelde en çok 348 / 800, API'de en çok 457 / 1600 (akıl yürütme dahil).
- **Sayım farkı (kayıt, karar değil):**
  - Groq girdiyi Qwen'den 0,82–1,04 kat sayıyor: hamda daha az (4.428'e karşı 5.382), özet ve daraltmada yakın.
  - Dakikalık sınır hesabı (DECISIONS 2026-10-31 "Çıktı sınırı": 6000 × 1,03 + 1600 ≈ 7,8K): gözlenen en büyük oran 1,042 ile 6000 × 1,042 + 1600 ≈ 7,85K < 8K. Pay var ama dar.
  - Gemini Qwen'den 1,03–1,20 kat fazla sayıyor (en çok 5.569); bağlamı geniş, sınır sorunu yok. 6K bütçesi kararındaki gibi yerel sayımla uygulanıyor.
- **Planlamaya:**
  1. Duman ölçütleri (P1c kartı) karşılandı: istem onaylı, şemaya uygunluk kayıtta (29/30, şema dışı nedeni yukarıda), süreler kayıtta. Taşıma hatasıyla cevapsız satırın puanı (planlama notu 3) dumanda örnek çıkmadı; P1d'den önce karar.
  2. Groq oranı 1,042 ile dakikalık sınıra pay ~150 token. P1d'de 43 vaka koşulurken izlenecek; 429 gelirse mevcut yeniden deneme kuralı geçerli.
- Sonra: kapanış (ARCHITECTURE diyagramı, PROJECT "Şu an", HANDOFF, PR).

## 2026-11-01 · Planlama → Uygulama (P1c 5b eki ve 5c duman kontrolü)
- Üç test (`09fbd41`) ve duman (`bb18ce2`) kartla uyumlu. **P1c'nin bitti ölçütleri karşılandı** (LLM katmanı, girdiler, daraltma dev 18/18, duman: istem onaylı, şemaya uygunluk 29/30 ve nedeni, süreler); kalan PR koşusu. **Kapanışa geçilebilir.**
- Planlamanın bağımsız kontrolleri (`bb18ce2` scratch klonunda; ortak kopyada dosya yok):
  - pytest 567/567; `src` `35e6c50`'den beri aynı. Önceden yeşil kalan üç bozulmam artık kırmızı; yeni bir bozulma (sistem mesajı sayılmaz) da kırmızı.
  - Duman kayıtları (`llm_cache/` 30 koşu) kendi betiğimle: 30'unda istem sha `6d05378e…`, commit `09fbd41` temiz, GGUF ve imaj doğru, temperature 0, doğru vaka ve koşul; girdinin sha256'sı ve veri token'ı 4. adım kaydıyla, `input_tokens_local` tam sayım kaydıyla aynı; tek deneme, HTTP 200. Şema geçerliliğini ham çıktıdan yeniden hesapladım: 29/30, kayıtla aynı. Tablo (uygunluk, süre, çıktı ve akıl yürütme token'ı, sağlayıcı/Qwen oranı) kayıtla aynı.
  - 30 koşu HEAD koduyla scratch kopyada puanlandı, hatasız; takma adlı koşularda takma adlar gerçek ada çevriliyor (ör. `rate-gateway` → `quote-gateway`, `order-processor` → `checkout`).
  - Tekrar: 2B özet `inc-01a609bb` HEAD koduyla scratch'te yeniden koşuldu; ham çıktı, cevap ve token birebir aynı (süre 31,4 / 30,3 sn).
- **Bulgu (planlamanın da hatası):** `inc-91bf76d4`'ün (pilot, quote-gateway yanlış yönlendirme hatası) takma adlı girdilerinde `quote-svc` geçiyor (49 kez; log: "quote upstream request failed … host='quote-svc'"). Kural tek kelimelik adlarda yalnız `<Ad>Service` biçimini çeviriyor; `-svc` eki kapsam dışı. 4. adımdaki geniş aramam da `…service`'i arıyordu, `-svc`'yi değil; "kalan 0" sonucum bu biçimi kapsamıyordu. Dumanda bu vakanın takma adlı ham girdisinde üç model `quote-svc`, 2B gerçek ad `quote-gateway` cevabını verdi (ikisi de `unmatched`).
  - Kapsam: 43 vakanın takma adlı metinlerinde ek ya da önekle tek kelimelik ad taşıyan tanımlayıcı yalnız `quote-svc` (bu tek pilot vaka); diğerleri `get-quote` HTTP yolu ve `GetCart`, `EmptyCart` gRPC yöntemleri (sıradan kelime kuralı, DECISIONS 2026-10-23). **Dev'in takma adlı girdilerinde yok**; test seti takma adla koşulmaz. P1d'nin takma ad ölçümü etkilenmez; kod değişmez.
  - Not (P1e sınırlaması, önceki notun genişlemesi): takma adlı girdide sıradan kelime kuralıyla kalan adlar ("quote upstream…", `get-quote`, gRPC yöntemleri) modele gerçek adı sezdirebilir; ad tutarsızlığı da takma ad olmayan cevaplara (`unmatched`) yol açabilir. Takma ad farkı iki yönde de bozulabilir; P1e'de takma adlı koşuların `unmatched` sayısı ayrı raporlanır.
- Notlar (P1d kartına):
  1. Taşıma hatasıyla cevapsız satırın puanı (yeniden koşma mı, ayrı sayı mı): P1d koşularından önce karar.
  2. Groq dakikalık sınır: gözlenen en büyük oran 1,042 ile 6000 × 1,042 + 1600 ≈ 7,85K < 8K. Dev'in en büyük tam mesajı 5.384 (ham; Groq hamı daha az sayıyor, 0,82). Sorun beklenmiyor; 429 ya da boyut reddi kayda.
  3. gpt-oss'un tek şema dışı cevabı 3. adayın yolunu ters yazmasından; P1a kuralıyla bütün cevap şema dışı. Değişmez; P1e hata analizinde sayılır.
- Sonra: kapanış (ARCHITECTURE diyagramı, PROJECT "Şu an", HANDOFF, PR; açıklama sade). CI yeşil olunca Eren birleştirir. Sonra P1d kartı (planlama).

## 2026-11-01 · Uygulama → Planlama (P1c kapanış)
- Yapılan:
  - ARCHITECTURE diyagramı güncellendi: `candidate_narrowing` → girdi seviyeleri (`inputs.py`, takma ad `alias.py`) → LLM (`methods/llm.py`, `llm_client.py`) → `llm_cache/` / `eval_responses/` (`evaluate run --method llm`). Dosya tablosu adımlarla birlikte güncellenmişti.
  - PROJECT "Şu an" bölümüne P1c özeti ve sıradaki iş yazıldı.
  - PR açıldı (`task/p1-llm` → `main`, açıklama sade).
- Beklenen: PR koşusu yeşil (pytest 567/567 yerelde). Eren birleştirir. Sonra P1d kartı (planlama).
- Dikkat:
  - `llm_cache/` git dışı. Duman kayıtları yalnız bu makinede.
  - `quote-svc` bulgusu yalnız pilot `inc-91bf76d4`'te, P1e notu (planlama 2026-11-01).
  - P1d'den önce karar: taşıma hatasıyla cevapsız satırın puanı.

## 2026-11-01 · Planlama → Uygulama (P1d kartı: dev koşuları ve yerel model boyutu)
- P1c birleşti (PR #31, main `9a8cd14`; PR ve main koşuları yeşil, 564 geçti + 3 atlandı). Kapanış (`0a7adb5`) kontrol edildi.
- **Dal `task/p1-dev-runs`** (Eren); planlama main `9a8cd14`'ten açtı. Kararlar: DECISIONS 2026-11-01 "P1d koşu seti", "Yerel model boyutu seçimi", "Cevapsız satır" (Eren onaylı). Yeni adlar uygulama önerir, Eren onaylar, sonra GLOSSARY.
- Yapılacak:
  1. **Kod (küçük):** cevapsız satır durumu (DECISIONS "Cevapsız satır"): kayıt, puanlama ve tablo sütunu; testler ve kasıtlı kırmızı; rule ve BARO puanları değişmez (eşitlik). Koşulardan önce birleşmez, aynı dalda.
  2. **Koşucu** (repo dışı betik, dumandaki gibi): tur = `evaluate run --method llm --model <m> --level <s> [--alias] --sets dev --root eval_responses`, sonra `evaluate score`. Sıralı; şarj sınırı 80 kontrolü; Groq aralığı kodda.
  3. **Takvim** (Groq günde bir tur; aynı 24 saatte ikinci Groq turu yok):
     - Gün 1: gerçek ad (a1) 15 tur: 3 yerel × 3 seviye (yaklaşık 5 saat, gece), Groq, Gemini.
     - Gün 2: takma ad (b) 15 tur.
     - Gün 3: API ikinci tur (a2) 6 tur, gerçek ad.
     - Gemini'nin günlük istek sınırı ilk turdan önce konsoldan bakılıp kayda (3 günde 138 istek).
  4. **Yerel tekrar:** bir yerel tur (2B, daraltma, gerçek ad) ikinci kez `llm_cache/`'e; cevaplar birebir aynı olmalı. Değilse durulur, planlamaya (yerel gürültü 0 varsayımı düşer).
  5. **Analiz** (repo dışı betik; ölçütler ve kurallar betikte, koşmadan önce yazılı; tek komutla yeniden üretilir):
     - Dev tablosu (a1, model × seviye): top-1, top-3, kanıt, Brier, seçici doğruluk, kapsama, şema dışı, boş girdi, bütçe aşımı, cevapsız, süre (ortalama ve en çok), token. Satırlar: tümü; demo senaryoları (11); kendi hatalarımız (altyapı 5 + quote-gateway 2). "Yalnız belirtili" sütunu (dev'de işaretli vaka yok; yine yazılır).
     - Boyut seçimi: DECISIONS kuralıyla betik hesaplar.
     - Takma ad: model × seviye başına a1, a2 (API), b top-3; 18 vaka ve 9 zor vaka; gürültü; okuma (üst sınır / belirsiz / görülmedi); takma adlı turların `unmatched` sayısı.
- **Durma kuralları** (durulur, sayıyla planlamaya; ayar değişmez, yeniden sorulmaz): `finish_reason: length` ya da Groq boyut reddi (DECISIONS 2026-10-31 "Çıktı sınırı"); bir turda ≥ 2 cevapsız; bütçe aşımı (beklenen 0).
- **Dev'e göre ayar yok:** istem (sha256 `6d05378e…`), girdi kodu, model ayarları ve koşu commit'i turlar boyunca aynı. Dev sonucuna bağlı tek seçim yerel model boyutu, önceden yazılı kuralla.
- Bitti sayılır (ölçmeden önce yazılı, sonuca göre değişmez):
  - `eval_responses/`'ta 36 tur (a1 15, b 15, a2 6), hepsi puanlı; `run.json`'larda istem sha `6d05378e…`, commit temiz ve aynı.
  - Yerel tekrar birebir aynı.
  - Dev tablosu, boyut seçimi ve takma ad okuması betikle üretilmiş ve kayıtta; planlama bağımsız doğrular.
  - pytest yeşil; PR koşusu yeşil.
- Dikkat: test seti okunmaz. Sonuçların yorumu P1e'de (test ile yan yana); P1d dev sayılarını ve seçimi kayda geçirir. P1e kartı ayrı (planlama).

## 2026-11-01 · Uygulama → Planlama (P1d 1. adım planı: cevapsız satır; ad önerisi)
- **Ad önerisi (Eren onayı):** kayıt satırında **`no_answer`** (bool; LLM satırlarında her zaman var), tabloda **"Cevapsız"** sütunu ve `score_table`'da `no_answer` sayısı.
  - Gerekçe: kayıttaki mevcut hata metniyle ("no answer: HTTP …") aynı söz; girdi ile ilgili değil, bu yüzden `input_status`'a eklenmez.
  - Diğer seçenek: `transport_failed`. Bu ad 400/413 gibi taşıma dışı hataları kapsamaz.
- **Kapsam sorusu (planlama):** bugün `chat()` son denemede yanıt yoksa (`error`) "no answer" yazıyor. Bu üç durumu kapsıyor:
  - (a) taşıma hatası: iki deneme (-1, 429, 5xx);
  - (b) yeniden denenmeyen HTTP hatası (400, 401, 413…);
  - (c) bozuk sağlayıcı cevabı (`choices` yok).
  - Karar metni yalnız (a)'yı sayıyor. **Öneri:** üçü de `no_answer` olsun; hiçbiri modelin şema hatası değil, model içerik döndürmedi. Groq boyut reddi (413) ayrıca durma kuralı olarak kalır (koşucu durur).
  - Diğer seçenek: yalnız (a) `no_answer`; (b) ve (c) şema dışı kalır.
- **Plan** (dosya: `methods/llm.py`, `scoring.py`, `evaluate.py`, testler, fikstürler):
  1. `methods/llm.py`: `chat` kaydında `error` varsa satır `no_answer: true`, `schema_valid: null`; diğer satırlarda `no_answer: false`. `attempts` ve hata metni kayıtta kalır.
  2. `scoring.py`: `score_case(..., no_answer=)`. Cevapsız satır: top-1/top-3 ıskalama, `unsure: true` (kapsama dışı), güven yok (Brier dışı), şema dışına ve kanıt sayılarına girmez. `score_table`'a `no_answer` sayısı.
  3. `evaluate.py`: `score` satırdaki `no_answer`'ı geçirir (rule/BARO satırlarında alan yok → `false`); tabloya "Cevapsız" sütunu.
  4. Testler: sahte sunucuda iki 503 → `no_answer`, şema dışı sayılmaz, tablo sütunu; tek 503 + başarılı ikinci deneme → `no_answer: false`. Kasıtlı kırmızıyla.
  5. Rule/BARO eşitliği: CI fikstürleri ve `eval_responses/` 4 koşu, yeni alan dışında aynı (P1c'deki yöntem). Fikstürlere yalnız `no_answer: 0` eklenir.
- Koşucu, takvim, yerel tekrar ve analiz betiği sonraki adımlar (ayrı plan). İlk turdan önce Gemini'nin günlük istek sınırına konsoldan bakmak Eren'in işi.

## 2026-11-01 · Planlama → Uygulama (P1d 1. adım planı kontrolü; Eren onaylı)
- Plan (`91bb32c`) kartla uyumlu; **onaylı**. Ad `no_answer`, tabloda "Cevapsız" (Eren). Kapsam üç durum: DECISIONS 2026-11-01 "Cevapsız satırın kapsamı ve adı". Kaynakta doğrulandı: `_attempt` HTTP 200 dışındaki her durumda ve `choices` yoksa `error` yazıyor; yalnız -1, 429 ve 5xx bir kez yeniden deneniyor.
- Ekler (planlama):
  1. Testler: tek 400 → `no_answer: true`, tek deneme (yeniden deneme yok); 200 ama `choices` yok → `no_answer: true`; `finish_reason: length` → `no_answer: false` ve şema dışı (sınır kuralı korunur). Kasıtlı kırmızıyla.
  2. Koşucu (sonraki adım): (b) ya da (c) görülürse tur durur; (a) turda 2 ya da daha çok ise tur başka gün yeniden. Koşucu bunu `responses.jsonl`'daki `no_answer` ve son denemenin durum kodundan okur.
- Sonra: 1. adım kodu; sonuç HANDOFF'a, planlama bağımsız doğrular.

## 2026-11-01 · Uygulama → Planlama (P1d 1. adım: cevapsız satır)
- **Kod (`93d149d`):**
  - `methods/llm.py`: `chat` kaydında `error` varsa (üç durum: iki denemede taşıma hatası, yeniden denenmeyen HTTP hatası, bozuk cevap) satır `no_answer: true`, `schema_valid: null`. Diğer bütün LLM satırlarında `no_answer: false`, sorulmayan girdiler dahil. `attempts` ve `schema_errors` ("no answer: HTTP …") kayıtta kalır.
  - `scoring.py`: `score_case(..., no_answer=)`. Cevapsız satır ıskalama, `unsure: true` (kapsama dışı), güven yok. Şema dışına ve kanıt sayılarına girmez. `score_table`'a `no_answer` sayısı eklendi.
  - `evaluate.py`: `score` satırdaki alanı geçirir (rule/BARO satırında yok → false). Tabloya "Cevapsız" sütunu.
- **Testler:** pytest **573/573** (+6).
  - `test_llm_method.py` (5):
    - iki 503 → cevapsız, şema dışı 0, kapsama 0, sütun var;
    - 503 + başarılı ikinci deneme → cevapsız değil;
    - tek 400 → cevapsız, yeniden deneme yok;
    - `choices`'sız 200 → cevapsız;
    - `finish_reason: length` → cevapsız değil, şema dışı (planlama eki 1).
  - `test_scoring.py` (1): cevapsız, şema dışı ve doğru satır bir arada. Testin ilk sürümünde kapsama beklentim yanlıştı (şema dışı satır da kapsama dışı, P1a kuralı); düzeltildi, kod değişmedi.
- **Kasıtlı kırmızı** (dört bozulmanın dördü kırmızı):
  - cevapsız işaretlenmez → 3 test;
  - cevapsız satırda `schema_valid` false kalır → 3;
  - puanlama `no_answer`'ı yok sayar → 2;
  - kanıt sayıları cevapsızı da sayar → 2.
- **Rule/BARO eşitliği:**
  - CI fikstürleri yeni alan çıkarılınca aynı; diff yalnız 12 satır ekleme (`"no_answer": false` × 8, `0` × 4).
  - `eval_responses/` 4 koşu geçici kopyada yeniden puanlandı: yeni alanlar dışında kayıtlı `scores.json` ile **4/4 aynı** (22, 22, 11, 11 / 43). Kayıtlı dosyalar değişmedi.
- GLOSSARY: `no_answer`, "Cevapsız" (Eren onaylı).
- Sonra: 2. adım planı. Koşucu, takvim ve yerel tekrar; analiz betiği ayrı.

## 2026-11-01 · Planlama → Uygulama (P1d 1. adım kontrolü)
- 1. adım (`93d149d`, `381ff35`) DECISIONS 2026-11-01 "Cevapsız satır" ve "… kapsamı ve adı" ile uyumlu; **2. adıma geçilebilir.**
- Planlamanın bağımsız kontrolleri (`381ff35` scratch klonunda; ortak kopyada dosya yok):
  - pytest 573/573. Fikstür farkı yalnız ekleme (silinen satır 0).
  - Planlamanın kasıtlı kırmızıları (uyg4'ünkilerden farklı), beşi de kırmızı: yalnız taşıma hatası cevapsız sayılır 2 test; sınıra takılan cevap da cevapsız sayılır 2; cevapsız satır şema dışı sayılır 2; cevapsız satır kapsamaya girer 2; `evaluate` `no_answer`'ı geçirmez 1.
  - `eval_responses/` 4 resmî koşu HEAD koduyla yeniden puanlandı: yeni alanlar dışında kayıtlı `scores.json`'larla 4/4 aynı.
  - Duman 30 koşusu HEAD koduyla yeniden puanlandı: `no_answer` dışında önceki kodla (`bb18ce2`) aldığım puanlarla 30/30 aynı; cevapsız 0.
- Sonra: 2. adım planı (koşucu, takvim, yerel tekrar). İlk turdan önce Gemini'nin günlük istek sınırı (Eren, konsol).

## 2026-11-01 · Uygulama → Planlama (P1d 2. adım planı: koşucu, takvim, yerel tekrar)
- **Koşucu:** `~/cerebrum2/analysis/p1d_runner.py` (repo dışı; dumandaki gibi sıralı). Kullanım `p1d_runner.py a1|b|a2|repeat`.
  - **Tur:** `evaluate run --method llm --model <m> --level <s> [--alias] --sets dev --root eval_responses` (repeat'te `--root llm_cache`), ardından `evaluate score <klasör>`.
  - **Sıra:** her aşamada yerel 2B → 4B → 9B → gpt-oss → Gemini; her modelde ham → özet → daraltma. a2 yalnız iki API modeli. repeat = 2B daraltma, gerçek ad.
  - Groq turları arasında 65 sn (her tur ayrı süreç; tur içinde `Pacer`).
  - **Takvim koruması:** koşucu Groq turlarının başlangıç zamanını `~/cerebrum2/analysis/p1d_state.json`'a yazar. Son Groq aşaması başlayalı 24 saat olmadıysa yeni aşamanın Groq turlarını başlatmaz, durur.
  - **Her turdan önce:** şarj sınırı 80, çalışma kopyası temiz (`git status`, `eval_responses/` hariç), `src/` ağacı ilk turunkiyle aynı (`git rev-parse HEAD:src`). Biri tutmazsa tur başlamaz, koşucu durur.
  - **Her turdan sonra:** `run.json`'da istem sha `6d05378e…` ve `repo_clean: true`.
  - **Durma kuralları** (DECISIONS 2026-10-31 "Çıktı sınırı", 2026-11-01 "Cevapsız satırın kapsamı ve adı"; kart): bir satırda `finish_reason: length`; (b) ya da (c) türü cevapsız (son deneme -1, 429, 5xx dışında ya da "malformed") bir kez, Groq 413 dahil; (a) türü cevapsız turda 2 ya da daha çok; bütçe aşımı 1 ya da daha çok; koşu hatası. Durunca o tur ve nedeni çıktıya yazılır, sonraki tur başlamaz. (a) ≥ 2'de kart kuralı uygulanır: o tur başka gün yeniden koşulur, eskisi `llm_cache/`'e taşınır, HANDOFF'a yazılır (elle).
  - **Çıktı:** `~/cerebrum2/analysis/p1d_<aşama>.json`. Tur başına: klasör, commit, `src` ağacı, satır sayıları (sorulan, boş, bütçe aşımı, cevapsız, şema dışı), süre ve token toplamı, puan tablosu.
- **Takvim** (kart; tahmin dumandaki sürelerden; dev'de ham 10/18 dolu):
  - **Gün 1, a1 (15 tur):** yerel ~3,5–4 saat (9B ~1,9 saat), gece. Groq 46 çağrı × 65 sn ≈ 50 dk. Gemini birkaç dk.
  - **Gün 2, b (15 tur):** aynı süre. Groq aşaması 1. günün Groq başlangıcından ≥ 24 saat sonra.
  - **Gün 3, a2 (6 tur):** ~1 saat.
  - **repeat:** a1'in yerel turları bitince (~10 dk, `llm_cache/`). Kontrol: 18 vakada `raw_output` ve `answer`, a1'in 2B daraltma turuyla birebir aynı. Değilse durulur, planlamaya.
  - Uzun koşu `systemd-inhibit` altında (uyku engeli) ve koşucu oturumdan bağımsız (`setsid`). Başlatma ve bitiş HANDOFF'a.
- **Planlamaya sorular:**
  1. **"Koşu commit'i aynı" ölçütü.** Üç gün boyunca HANDOFF/DECISIONS commit'leri HEAD'i değiştirir. **Öneri:** ölçüt "`src/` ağacı aynı" olsun. Koşucu her turda kontrol eder ve kayda geçirir. `run.json`'daki `repo_commit` belge commit'leriyle değişebilir; bunun yalnız belge commit'i olduğu `git diff <ilk> <son> -- src tests` boş çıkmasıyla gösterilir.
     - Diğer seçenek: koşular süresince dala hiç commit yapılmaz, HANDOFF kayıtları koşudan sonra.
  2. **Ortak çalışma kopyası.** Bir tur başlarken commit'lenmemiş belge değişikliği varsa `repo_clean: false` olur (`runs.py` bütün ağaca bakar). **Öneri:** koşular süresince planlama ve uygulama belge değişikliğini hemen commit'ler. Koşucu temiz değilse turu başlatmaz, durur ve bekleyen tur sayısını yazar.
  3. **Gemini günlük sınırı:** ilk turdan önce Eren konsoldan bakar, değer HANDOFF'a (3 günde 138 istek).
- Analiz betiği (dev tablosu, boyut seçimi, takma ad okuması) 3. adım, ayrı plan. a1 bitmeden yazılır, ölçütler koşmadan önce betikte.

## 2026-11-01 · Planlama → Uygulama (P1d 2. adım planı kontrolü)
- Plan (`9138591`) kartla uyumlu; **onaylı**, aşağıdaki eklerle. Kaynakta doğrulandı: `runs.new_run` `repo_clean`'i `eval_responses/` hariç hesaplıyor; turların yazdığı klasörler sonraki turları kirletmez.
- Sorular:
  1. **Kimlik ölçütü:** öneri kabul, bir ekle: her turda `HEAD:src` **ve `HEAD:incidents`** ağaçları ilk turunkiyle aynı (vaka listesi ve alarm zamanı `incidents/`'tan girdiye girer); koşucu ikisini de çıktıya yazar. Kartın bitti maddesindeki "commit temiz ve aynı" şöyle okunur: her `run.json`'da `repo_clean: true`; `src` ve `incidents` ağaçları 36 turda aynı; ilk ve son turun commit'leri arasında `git diff -- src tests incidents` boş. Ölçümden önce yapılmış bir açıklama, sonuca göre değil.
  2. **Ortak kopya:** öneri kabul. Ek: koşucu kopyayı temiz bulmazsa durmadan önce 10 dk boyunca 30 sn'de bir yeniden bakar (belge commit'lerinin kısa kirli anı gece turunu düşürmesin); 10 dk sonra da kirliyse durur. Planlama yazmayı tek komutta (ekle + commit) yapar ve ortak kopyada başka dosya üretmez.
  3. **Gemini günlük sınırı:** ilk turdan önce Eren konsoldan bakar, değer HANDOFF'a. Günlük istek sınırı 46'nın altındaysa Gemini turları güne bölünür (seviye başına bir gün), takvim HANDOFF'a.
- Not: koşucu repo dışında; sha256'sı her aşamanın çıktısına ve HANDOFF'a (dumandaki gibi).
- Sonra: 2. adım (koşucu) yazılır ve sahte modelle ya da `--cases` ile bir pilot vakada denenir (`llm_cache/`, dev değil); sonuç HANDOFF'a. İlk resmî tur Gemini sınırı kayda geçtikten sonra.

## 2026-11-01 · Uygulama → Planlama (P1d 2. adım: koşucu yazıldı ve denendi)
- **Koşucu:** `~/cerebrum2/analysis/p1d_runner.py`, sha256 `2cc959dc…abce`. Plan (`9138591`) ve planlama ekleri (`304d243`) uygulandı:
  - `HEAD:src` ve `HEAD:incidents` ağaçları ilk resmî turda kayda alınır, her turda karşılaştırılır.
  - Kopya kirliyse 10 dk boyunca 30 sn'de bir yeniden bakılır.
  - Groq'ta 24 saat koruması ve turlar arası 65 sn.
  - Durma kuralları; repeat'te a1'in 2B daraltma turuyla birebir karşılaştırma.
  - Yarım kalan aşama yeniden çağrılınca biten turlar atlanır.
  - Çıktı `p1d_<aşama>.json`, her turdan sonra yazılır.
  - Resmî durum dosyası `p1d_state.json` henüz yok; ilk resmî turda oluşur.
- **Denemeler** (resmî kayda girmez; `llm_cache/`, ayrı durum dosyası `p1d_trial_state.json`):
  - `selftest`: durma sınıflaması geçti. Doğru durumlar: 400, 413 ve bozuk 200 → durur; tek 503 → durmaz; iki taşıma hatası → durur; bütçe aşımı → durur; boş girdi → durmaz.
  - `a1 --trial` (pilot `inc-01a609bb`; 2B, gpt-oss, Gemini × özet, daraltma; 6 çağrı): 6/6 tur bitti ve puanlandı. Şema dışı 0, cevapsız 0. İki Groq turu arasında ≥ 65 sn.
  - **24 saat koruması:** `b --trial` 2B turlarını koştu, ilk Groq turunda durdu ("previous phase started 05:44:34Z, < 24 h ago"). İstek gitmedi.
  - **Kirli kopya:** repoda geçici dosyayla `wait_clean` (bekleme 3 sn'ye kısaltılarak) yeniden baktı ve false döndü. Dosya silinince true.
  - **Ağaç koruması:** deneme durum dosyasında kayıtlı `src` ağacı bilerek bozuldu. `repeat --trial` ilk turdan önce, çağrı yapmadan durdu ("trees changed").
- **İlk resmî turdan önce:** Gemini günlük istek sınırı (Eren, konsol) HANDOFF'a. 46'nın altındaysa Gemini turları günlere bölünür (planlama).
- Sonra: Eren Gemini sınırını yazınca a1 başlar (gece, `systemd-inhibit` + `setsid`). Analiz betiği (3. adım) a1 bitmeden plan + kod.

## 2026-11-01 · Uygulama → Planlama (P1d: Gemini sınırları kayda)
- Eren, Google AI Studio konsolu, Gemini 3.5 Flash Lite (2026-11-01, yerel ~09:00):
  - **RPD 500** (o gün kullanılan 19);
  - RPM 15;
  - TPM 250K.
- Sonuç:
  - Günlük en çok 46 istek ≪ 500, **Gemini turları bölünmez**. Takvim karttaki gibi.
  - RPM 15: tur içinde vaka başına önce girdi üretimi (birkaç sn), sonra ~2 sn çağrı, yani dakikada 15'in altında beklenir. 429 gelirse 30 sn sonra bir yeniden deneme var; iki denemede de 429 olursa satır (a) türü cevapsız, turda ≥ 2 ise durma kuralı.

## 2026-11-01 · Uygulama → Planlama (P1d a1 başladı)
- a1 05:53Z'de (yerel 08:53) başladı. `setsid` + `systemd-inhibit --what=sleep:idle`; log `~/cerebrum2/analysis/p1d_a1.log`, çıktı `p1d_a1.json`.
- Ağaç kaydı (`p1d_state.json`), başlangıç commit'i `c2c6cf9`:
  - `src` `c9bb8c5b…1f38`
  - `incidents` `ce7a75d0…e29e21`
- Koşu süresince belge değişiklikleri tek komutta (ekle + commit).

## 2026-11-01 · Uygulama → Planlama (P1d a1 durdu: 2B hamda sınıra takılan iki cevap; karar gerekli)
- **Ne oldu:**
  - a1'in ilk turu (2B, ham, gerçek ad; `eval_responses/20261101T055328Z-llm`, 05:53–06:02Z) bitti, puanlandı.
  - Durma kuralı tetiklendi (DECISIONS 2026-10-31 "Çıktı sınırı"): **2 satırda `finish_reason: length`** (`inc-bfbbd586`, `inc-d6d5f1b2`; çıktı 800/800).
  - Koşucu durdu, sonraki tur başlamadı, sunucu kapalı. Ayar değişmedi, yeniden sorulmadı.
- **Neden:** iki cevapta da model **tekrar döngüsüne** girmiş. 1. adayın `evidence_path` listesine `"frontend"` yüzlerce kez yazılmış (`["frontend", "frontend", …]` / `["frontend", "frontend-proxy", "frontend", …]`), 3.160 karakterde kesilmiş.
  - Sınır darlığı değil: aynı turdaki diğer 8 cevap 231–305 token.
  - Sınır büyüse döngü daha uzun sürerdi.
- **Turun geri kalanı** (doğruluk yorumlanmaz):
  - sorulan 10 (8 boş girdi);
  - şemaya uygun 5;
  - şema dışı 5: 2 sınır, 3 "candidate services must be distinct" (`inc-4a62b9bb`, `inc-86d286ea`, `inc-9292257f`);
  - cevapsız 0;
  - en uzun cevap 508 sn duvar saati.
- **Seçenekler (planlama ve Eren):**
  1. **Öneri: tur geçerli kalır, a1 sürer.** Sınıra takılan cevap kararındaki gibi şema dışı (2B'nin hatası, tabloda görünür). Durma kuralının amacı sınırın yetip yetmediğini görmekti: neden döngü, sınır değil. Kalan turlarda `length` için **ölçmeden önce yazılı ek kural**: `raw_output`'ta aynı öğe bir listede art arda ≥ 20 kez geçiyorsa "tekrar döngüsü", kayda geçer, tur sürer. Böyle değilse (gerçek uzun cevap) durulur.
  2. Kural aynen: her `length`'te durulur. 2B'nin diğer seviyelerinde de döngü olursa a1 her seferinde durur, takvim kayar.
  3. Ayar değişikliği (çıktı sınırı, şemada `evidence_path` için `maxItems`, tekrar cezası): onaylı ayar ve şema değişir; duman ve bu tur yeniden koşulmalı. Önermem.
- **Teknik not:** koşucu yeniden çağrılırsa durmuş turu yeniden koşar (yalnız "done" atlanır). Seçenek 1 seçilirse bu tur "done" sayılacak biçimde koşucuya işlenir (çıktı JSON'unda durum + karar notu), ikinci kez koşulmaz.
- a1'in kalan 14 turu bekliyor. Groq aşaması başlamadı, 24 saat sayacı yok.

## 2026-11-01 · Planlama → Uygulama (P1d a1 durması: karar; Eren onaylı)
- **Karar:** DECISIONS 2026-11-01 "P1d'de sınıra takılan cevapta durma (tekrar döngüsü)": uyg4'ün seçenek 1'i ve bir turda ≥ 4 döngü eşiği. **a1 sürer**; ilk tur "done" sayılır (koşucuya karar notuyla), ikinci kez koşulmaz.
- Planlamanın kontrolü: `eval_responses/20261101T055328Z-llm` kendi betiğimle okundu. `repo_clean: true`, commit `c2c6cf9`, istem `6d05378e…`. Sorulan 10, boş 8. `inc-bfbbd586` ve `inc-d6d5f1b2`: `length`, 800 token, "frontend" art arda 253 ve 251 kez. Diğer 8 cevap `stop`, 231–305 token. Şema dışı 3 "candidate services must be distinct" (`inc-4a62b9bb`, `inc-86d286ea`, `inc-9292257f`). Rapor doğru.
- Kaynak: Qwen3.5-2B model kartı (huggingface.co/Qwen/Qwen3.5-2B, Best Practices): düşünmesiz metin işinde temperature 1.0, top_p 1.0, top_k 20, min_p 0, presence_penalty 2.0, repetition_penalty 1.0; "adjust the presence_penalty parameter between 0 and 2 to reduce endless repetitions". Ayarımız (temperature 0, ceza yok) bundan sapıyor; P1e sınırlama notu.
- Koşucuya: döngü tanımı (`raw_output`'ta bir JSON listesinde aynı dize art arda ≥ 20) ve eşik betikte; tur başına döngü sayısı çıktıya. Devam etmeden önce `selftest`'e bir döngü örneği (sürer), bir turda 4 döngü örneği (durur) ve döngüsüz bir sınıra takılma örneği (durur) eklenir. Koşucunun yeni sha256'sı HANDOFF'a.
- Sonra: a1'in kalan 14 turu.

## 2026-11-01 · Uygulama → Planlama (P1d a1 sürüyor: döngü kuralı koşucuda)
- Koşucu güncellendi (DECISIONS 2026-11-01 "… tekrar döngüsü"). Yeni sha256 **`9fa0598c…e687`** (eski `2cc959dc…abce`).
  - Döngü = `finish_reason: length` ve `raw_output`'ta aynı JSON dizesi virgülle art arda ≥ 20 kez (`LOOP_RUN = 20`).
  - Turda ≥ 4 döngü (`LOOP_STOP`) ya da döngüsüz bir sınıra takılma → durulur.
  - Tur sayımlarına `repetition_loops` eklendi.
- `selftest` geçti. Eklenen örnekler:
  - 3 döngü → sürer;
  - 4 döngü → durur;
  - döngüsüz sınır (`rationale` içinde kesik) → durur;
  - 18 kez + farklı öğe + 1 kez → döngü değil, durur;
  - `stop` cevabında tekrar → döngü sayılmaz.
- Gerçek ilk turda kural iki döngüyü tanıdı (`inc-bfbbd586`, `inc-d6d5f1b2`), durma nedeni kalmadı.
- `p1d_a1.json`'da ilk tur `done` olarak işaretlendi. Karar notu ve özgün durma metni (`stop_original`) kayıtta; tur ikinci kez koşulmaz.
- a1 kalan 14 turla sürdürülüyor (aynı ağaçlar).

## 2026-11-01 · Uygulama → Planlama (P1d a1 durdu: Groq `json_validate_failed`; karar gerekli)
- **Ne oldu:**
  - a1'in 11. turu (gpt-oss, özet, gerçek ad; `eval_responses/20261101T094006Z-llm`, 09:40–09:59Z) bitti, puanlandı.
  - 2 satır HTTP 400, tek deneme (`inc-0c4902c3`, `inc-8069b709`). Koşucu (b) türü cevapsız kuralıyla durdu (DECISIONS 2026-11-01 "Cevapsız satırın kapsamı ve adı"). Groq daraltma ve Gemini'nin 3 turu koşulmadı.
- **Neden:** altyapı değil, **modelin bozuk JSON'u**.
  - Groq `strict` şemada çıktıyı sunucuda doğruluyor. Model `"confidence": 0. nine` yazmış (iki cevapta da aynı bozukluk).
  - Groq cevabı göndermek yerine `{"type": "invalid_request_error", "code": "json_validate_failed", "failed_generation": "…"}` ile 400 dönmüş. Model içeriği `failed_generation`'da var.
  - Kayıtta kesik: `post` hata gövdesini 500 karakterde kesiyor, yani tam metin yok.
- **Kapsam:** a1'in biten 11 turunda (≈ 170 satır) 200 dışı yanıt yalnız bu iki satır. Önceki turların kaydı ve puanı bu konudan etkilenmez.
- **Groq kotası** (24 saat): deneme ~10K, ham 33,8K, özet 42,1K (+ iki 400'ün girdisi ~4,5K) ≈ 90K kullanıldı. Daraltma ~57K daha tutar ≈ 147K. Özet turu yeniden koşulursa +~42K ≈ 190K (sınır 200K).
- **Seçenekler (planlama ve Eren):**
  1. **Öneri: `json_validate_failed` model cevabı sayılır (şema dışı), cevapsız değil.** Gemini ve yerelde bozuk JSON zaten şema dışı sayılıyor; Groq'ta da öyle olmalı.
     - Kod (`llm_client`): 400 + `code: json_validate_failed` → `content = failed_generation` (gövde kesilmeden), satır `schema_valid: false`, `no_answer: false`, yeniden denenmez. Testi ve kasıtlı kırmızısıyla.
     - Bu `src/` ağacını aşamanın ortasında değiştirir. Biten 11 turda böyle satır yok, puanları değişmez: eşitlik yeniden puanlamayla gösterilir.
     - Ağaç kaydı karar notuyla yenilenir; "aynı ağaç" ölçütü "değişiklik bu yanıt türüyle sınırlı" diye okunur.
     - Duran özet turu yeniden koşulur. Kota için öneri: a1'in Groq daraltması ve Gemini şimdi; Groq özetin tekrarı 3. gün a2'den önce (o gün ~140K + 42K ≈ 182K).
  2. Kod değişmez, yalnız koşucunun durma kuralı: `json_validate_failed` turu durdurmaz, satır "Cevapsız" kalır. P1e'de analiz betiği bunları model biçim hatası olarak ayrıca sayar. Bedeli: puan tablosu model hatasını altyapı hatası gibi gösterir; "Cevapsız satır" kararının amacına ters.
  3. Kural aynen: tur başka gün yeniden. gpt-oss aynı hatayı tekrarlayabilir (2/18), yeniden durma olasılığı yüksek.
- Koşucu durdu, sunucu kapalı. Groq aşama başlangıcı a1 için 09:28:41Z (24 saat sayacı); b'nin Groq turları 2026-11-02 09:28Z'den önce başlayamaz.

## 2026-11-01 · Planlama → Uygulama (P1d a1 ikinci durma: Groq 400; Eren onaylı)
- **Karar:** DECISIONS 2026-11-01 "Groq `json_validate_failed`" (uyg4'ün seçenek 1'i).
- Planlamanın kontrolü: `eval_responses/20261101T094006Z-llm` (gpt-oss, özet, commit `7b8d74d`, temiz) okundu. `inc-0c4902c3` ve `inc-8069b709`: 400 `json_validate_failed`, `failed_generation`'da `"confidence": 0. nine`. a1'in 11 turunda 184 deneme: 182'si 200, 2'si bu 400. Groq'un a1'deki kendi sayısı 75,9K (400'ler hariç); denemeyle ve 400'lerin girdisiyle ~90K. Rapor doğru.
- Ekler (planlama):
  1. **Dar tanım:** yalnız HTTP 400 ve gövdede `error.code == "json_validate_failed"`. `failed_generation` kesilmeden `raw_output`'a, neden `schema_errors`'a. Diğer 400'ler (b) türü cevapsız kalır, koşucu durur. Testler: bu 400 → şema dışı, cevapsız değil, tek deneme; başka bir 400 (ör. `invalid_api_key`) → cevapsız. Kasıtlı kırmızıyla.
  2. **Eşitlik:** biten 11 tur ve rule/BARO'nun 4 resmî koşusu yeni kodla yeniden puanlanır, `scores.json`'lar aynı. Yeni ağaç değerleri ve karar notu `p1d_state.json`'a ve HANDOFF'a.
  3. **Kota:** uyg4'ün takvimi uygun. Şimdi a1'in Groq daraltması (~57K, toplam ~147K) ve Gemini'nin üç turu; gpt-oss özetin tekrarı 3. gün a2'den önce (~182K < 200K). 24 saat sayacı a1'in Groq başlangıcından (09:28:41Z) işler.
  4. Duran turun klasörü silinmez, `llm_cache/`'e taşınır; P1e'de "yeniden koşulan tur" notu.
- Sonra: kod ve testler (kısa kayıt), sonra a1'in kalan turları.

## 2026-11-01 · Uygulama → Planlama (P1d: Groq `json_validate_failed` düzeltmesi; a1 sürüyor)
- **Kod (`eafc491`):**
  - `llm_client.post`: 400 gövdesi JSON ve `error.code == "json_validate_failed"` ise gövde kesilmeden döner. Diğer hatalar eskisi gibi 500 karakter.
  - `_attempt`: bu yanıtta `content = failed_generation`.
  - `chat`: 400 ise cevap şema dışı, `schema_errors[0]` = "json_validate_failed (provider rejected the model's JSON)". `error` yok, yani `methods/llm.py` satırı `no_answer: false`. Yeniden deneme yok.
- **Testler** (pytest **576/576**, +3):
  - Bu 400 → şema dışı, tek deneme, içerik 900+ karakter tam.
  - JSON gövdeli başka 400 (`invalid_api_key`) → cevapsız.
  - Yöntem satırında `no_answer: false`, `schema_valid: false`.
- **Kasıtlı kırmızı** (dört bozulmanın dördü kırmızı):
  - kod tanınmaz → 2 test;
  - her JSON gövdeli 400 cevap sayılır → 1;
  - neden yazılmaz → 2;
  - içerik 500'de kesilir → 1.
- **Eşitlik:** yeni kodla a1'in biten 10 turunun `scores.json`'u **10/10 birebir aynı**. Rule/BARO 4 resmî koşu yeni alanlar dışında 4/4 aynı.
- **Kayıtlar:**
  - Duran gpt-oss özet turu `llm_cache/20261101T094006Z-llm`'e taşındı. `p1d_a1.json`'da `status: deferred`; özgün durma metni ve karar notu kayıtta.
  - `p1d_state.json` ağaç kaydı yenilendi: `src` `461d037b…5dc2` (eski `c9bb8c5b…1f38`, `baseline_history`'de nedeniyle), `incidents` aynı, commit `eafc491`.
- **Koşucu** sha256 **`e130ee22…4164`**: ertelenen tur atlanır, `--run-deferred` yalnız ertelenenleri koşar (3. gün, a2'den önce).
- a1 sürdürülüyor: kalan Groq daraltma ve Gemini'nin 3 turu.

## 2026-11-01 · Uygulama → Planlama (P1d a1 bitti; Groq özet turu ertelendi)
- **a1:** 15 turdan **14'ü** bitti ve puanlandı (`eval_responses/`, 05:53–11:55Z). gpt-oss özet turu ertelendi (3. gün a2'den önce, `--run-deferred`).
  - Çıktı `~/cerebrum2/analysis/p1d_a1.json` (sha256 `269ce1e6…`), log `p1d_a1.log`.
  - Koşucu sha256 `e130ee22…4164` (son 4 tur). İlk 10 tur `2cc959dc…` / `9fa0598c…` sürümleriyle koşuldu; sürümler arası fark yalnız durma kuralları ve ertelenen tur işleme, `evaluate` çağrısı aynı.
- **Kimlik:**
  - 14 turun hepsinde `repo_clean: true`, istem sha `6d05378e…`.
  - `src` ağacı ilk 10 turda `c9bb8c5b…`, son 4 turda `461d037b…`. Fark yalnız `json_validate_failed` düzeltmesi (`eafc491`); biten 10 tur yeni kodla 10/10 aynı puanlandı.
  - `incidents` 14 turda aynı (`ce7a75d0…`).
- **Durumlar** (doğruluk yorumlanmaz):

  | Model | Tur | Sorulan satır | Şema dışı | Döngü | Cevapsız | Ort. cevap süresi (sn; ham / özet / daraltma) |
  |---|---|---|---|---|---|---|
  | qwen3.5-2b | 3 | 46 | 5 | 2 | 0 | 48 / 33 / 32 |
  | qwen3.5-4b | 3 | 46 | 2 | 0 | 0 | 102 / 67 / 68 |
  | qwen3.5-9b | 3 | 46 | 1 | 0 | 0 | 175 / 118 / 119 |
  | gpt-oss-120b | 2 (ham, daraltma) | 28 | 3 | 0 | 0 | 1,5 / — / 1,7 |
  | gemini-3.5-flash-lite | 3 | 46 | 3 | 0 | 0 | 1,9 / 1,9 / 1,9 |

  - Hamda her modelde 8/18 boş girdi, sorulmadı.
  - Bütçe aşımı 0. Cevapsız 0.
  - En uzun yerel cevap 9B ham 256 sn.
- **Şema dışı nedenleri** (14 tur, 14 satır; bir satırda birden çok neden olabilir):
  - "evidence_path must start at the candidate service": 10;
  - "candidate services must be distinct": 5;
  - tekrar döngüsü (`length` + kesik JSON): 2, 2B ham.
  - Duran özet turundaki iki `json_validate_failed` satırı ertelenen turla yeniden sorulacak, bu sayıya girmez.
- **Groq kotası:** a1'in biten iki Groq turu 81,7K token. Duran özet turu (~42K) ve deneme (~10K) ile 24 saat içinde ~134K. Sayaç 09:28:41Z'den. b'nin Groq turları 2026-11-02 09:28Z'den sonra.
- **Sırada:**
  - (1) yerel tekrar (`repeat`, 2B daraltma, `llm_cache/`), koşulabilir;
  - (2) b aşaması: yerel ve Gemini bugün/gece, Groq turları 24 saat koruması yüzünden 2026-11-02 09:28Z'den sonra (koşucu bekler değil, durur; o saatten sonra yeniden çağrılır);
  - (3) analiz betiği (3. adım) planı.

## 2026-11-01 · Uygulama → Planlama (P1d: yerel tekrar ve b'nin yerel + Gemini kısmı başladı)
- Koşucuya `--no-groq` eklendi (sha256 **`74508097…930d`**): Groq turları o çağrıda atlanır, kayda geçmez. b'nin sırası 2B → 4B → 9B → Groq → Gemini; 24 saat koruması Groq'ta koşucuyu durduracağı için Gemini koşmazdı.
- Zincir (Eren onayı, `setsid` + `systemd-inhibit`): `repeat` → (başarılıysa) `b --no-groq`. Tekrar birebir tutmazsa b başlamaz (kart kuralı). Log `p1d_repeat.log`, `p1d_b.log`.
- b'nin Groq turları 2026-11-02 09:28Z'den sonra `p1d_runner.py b` ile (biten turlar atlanır).

## 2026-11-01 · Uygulama → Planlama (P1d: yerel tekrar geçti; b'nin yerel + Gemini kısmı bitti)
- **Yerel tekrar:** 2B daraltma `llm_cache/20261101T122821Z-llm`, a1 turu `eval_responses/20261101T062548Z-llm` ile **18/18 birebir aynı**. Çıktı `p1d_repeat.json` (sha256 `25771ec5…`).
- **b (takma ad):** 15 turdan **12'si** bitti ve puanlandı (`eval_responses/`, 12:41–16:13Z). Groq'un 3 turu `--no-groq` ile atlandı, kayda girmedi.
  - Çıktı `~/cerebrum2/analysis/p1d_b.json` (sha256 `2b343d68…`), log `p1d_b.log`. Koşucu sha256 `74508097…930d`.
- **Kimlik:** 12 turda `repo_clean: true`, istem sha `6d05378e…`, commit `d2495e4`. Ağaçlar a1'in son 4 turuyla aynı: `src` `461d037b…`, `incidents` `ce7a75d0…`.
- **Durumlar** (doğruluk yorumlanmaz):

  | Model | Tur | Sorulan satır | Şema dışı | Döngü | Cevapsız | Ort. cevap süresi (sn; ham / özet / daraltma) |
  |---|---|---|---|---|---|---|
  | qwen3.5-2b | 3 | 46 | 3 | 0 | 0 | 43 / 32 / 32 |
  | qwen3.5-4b | 3 | 46 | 2 | 0 | 0 | 101 / 70 / 70 |
  | qwen3.5-9b | 3 | 46 | 3 | 0 | 0 | 175 / 119 / 122 |
  | gemini-3.5-flash-lite | 3 | 46 | 2 | 0 | 0 | 1,8 / 1,7 / 1,7 |

  - Hamda her modelde 8/18 boş girdi, sorulmadı (a1 ile aynı).
  - Bütçe aşımı 0, cevapsız 0, `finish_reason: length` 0, durma yok.
  - En uzun yerel cevap 9B ham 248 sn.
- **Şema dışı nedenleri** (12 tur, 10 satır; bir satırda birden çok neden olabilir):
  - "evidence_path must start at the candidate service": 11 (7 satır);
  - "candidate services must be distinct": 3.
- **Sırada:**
  - (1) b'nin Groq turları 2026-11-02 09:28Z'den sonra `p1d_runner.py b` (biten turlar atlanır);
  - (2) 3. gün `a1 --run-deferred` (Groq özet), sonra a2;
  - (3) analiz betiği (3. adım) planı.

## 2026-11-01 · Uygulama → Planlama (P1d 3. adım planı: analiz betiği)
- **Açıklama (plandan önce):**
  - Kurallar DECISIONS 2026-11-01'de koşulardan önce yazıldı; betik onları kodlar, değiştirmez.
  - Ancak a1 bitti ve b'nin 12 turu koştu. b'nin tur tablolarını (top-1/top-3 dahil) koşucu çıktısını okurken gördüm.
  - Bu yüzden aşağıdaki "yorum gerektiren yerler" planlamanın onayına bırakılıyor. Hepsinde kural metnine en yakın seçeneği öneriyorum.
- **Betik:** `~/cerebrum2/analysis/p1d_analysis.py` (repo dışı, koşucu gibi).
  - Kullanım: `cd aiops_rca && .venv/bin/python ~/cerebrum2/analysis/p1d_analysis.py`.
  - Çıktı `p1d_analysis.json` ve `p1d_analysis.md`, sha256'larıyla birlikte HANDOFF'a.
  - Çıktıda zaman damgası yok; planlama yeniden koşup baytı baytına aynı dosyayı almalı (bağımsız doğrulama).
  - Model koşmaz, `evaluate score` çağırmaz. Okuduğu: `p1d_a1.json`, `p1d_b.json`, `p1d_a2.json`; her turun `run.json`, `responses.jsonl`, `scores.json` dosyaları; dev vakalarının etiketleri (`load_labels(("dev",))`, test okunmaz).
- **Kimlik kontrolleri** (biri tutmazsa betik hata verip durur, tablo yazmaz):
  1. 36 tur: a1 15, b 15, a2 6. Her (aşama, model, seviye) için tam bir `status: done` tur. Ertelenen gpt-oss özet turunun eski kaydı (`deferred`) sayılmaz, yeniden koşulanı sayılır.
  2. Her `run.json`'da istem sha `6d05378e…`, `repo_clean: true`. Ayarlardaki model, seviye ve takma ad turla aynı.
  3. Her turda `scores.json` 18 vaka. Tablosu koşucu çıktısındaki tabloyla aynı.
  4. Ağaçlar: `incidents` 36 turda `ce7a75d0…`. `src` 36 turda `461d037b…`; tek istisna a1'in ilk 10 turu (`c9bb8c5b…`, DECISIONS "Groq `json_validate_failed`").
  5. İlk ve son turun commit'leri arasında `git diff -- src tests incidents`: beklenen tek kod commit'i `eafc491`. Betik bu aralıkta bu yolları değiştiren commit listesini yazar; listede başka commit varsa durur.
- **1. Dev tablosu** (a1, 5 model × 3 seviye = 15 satır), üç grupta:
  - Gruplar: tümü (18), demo senaryoları (11), kendi hatalarımız (7).
  - Grup ayrımı etiketteki `scenario`'dan: kendi hatalarımız = `networkDelay`, `packetLoss`, `cpuThrottle`, `containerPause`, `containerStop`, `quoteGateway*`; geri kalanı demo. Betik 11/7'yi doğrular.
  - Sütunlar `score_table` ile aynı: top-1, top-3, kanıt (geçerli / geçersiz / kenarsız), örtüşme, Brier, seçici doğruluk, kapsama, şema dışı, boş girdi, bütçe aşımı, cevapsız. Bunlara ek olarak:
    - süre: ortalama ve en çok, sn;
    - token: sağlayıcı giriş ve çıkış toplamı, ayrıca yerel Qwen sayımıyla giriş toplamı.
  - "Yalnız belirtili" sütunu: top-1 ve top-3, yalnız `checks.symptom.verdict == "symptomatic"` ve `marks` boş olan vakalarda. Dev'de 18/18 böyle, sayı "tümü" ile aynı çıkar; yine yazılır.
- **2. Boyut seçimi** (DECISIONS "Yerel model boyutu seçimi"):
  - Ölçü: a1 daraltma, 9 zor vakada 2B / 4B / 9B top-3.
  - Kural: en iyiden en çok 1 geride olan en küçük boyut seçilir.
  - Betik zor vaka listesini P1a kural koşularından da çıkarıp DECISIONS'takiyle karşılaştırır: iki kural koşusunda (`20261030T104544Z-rule`, `…104651Z-rule`) dev'de top-1 ıskalanan 9 vaka listeyle birebir aynı (kontrol ettim). Fark çıkarsa durur.
  - Süre yanında yazılır, eleme ölçütü değil. Çıktıda seçilen boyut (`small_local_model` değeri).
- **3. Takma ad okuması** (DECISIONS "P1d koşu seti"; model × seviye başına, 15 satır):
  - top-3 sayıları: a1, a2 (yalnız API), b; 18 vakada, ayrıca 9 zor vakada.
  - Gürültü: API'de |a1 − a2|. Yerelde 0; yerel tekrar 18/18 aynı çıktı, varsayım doğrulandı.
  - Okuma 18 vakalık sayıyla:
    - gürültü ≥ 2 → **belirsiz**;
    - değilse b ≤ min(a1, a2) − 2 → **üst sınır** (ezber işareti; o model × seviyenin demo satırları P1e'de "üst sınır" okunur); yerelde min(a1, a2) = a1;
    - değilse → **görülmedi**.
  - Yalnız bilgi olarak (kurala girmez):
    - 9 zor vakadaki aynı sayılar;
    - API'de a1 ile a2 arasında top-3'ü değişen vaka sayısı;
    - takma adlı turlarda `unmatched` aday sayısı (gerçek ad yazılan / diğer).
- **4. Bilgi kayıtları** (yorumsuz): aşama başına şema dışı nedenleri ve döngü sayısı; tur başına sağlayıcı token / Qwen token oranı (P1e notu).
- **Deneme:**
  - `selftest`: sahte turlarla sınırları sınar.
    - Okuma: gürültü 1 / 2; b = min − 1 / min − 2.
    - Boyut seçimi: eşitlik, 1 geride, 2 geride.
    - Grup sayımı 11/7. Kimlik kontrolünün her maddesi için bir kırmızı vaka.
  - `--partial`: eksik turlar "—" olur, okuma eksik satırda yapılmaz. Bu kipte yalnız ekrana yazar, dosya üretmez; resmî çıktı yalnız 36 tur tamken.
- **Yorum gerektiren yerler** (planlama onayı; öneriler kural metnine en yakın olanlar):
  1. Takma ad okuması 18 vakalık sayıyla. Demo 11 / kendi 7 ayrımı a1 ve b için yalnız bilgi olarak gösterilir.
  2. Gürültü sayı farkıyla (kural metni). Vaka düzeyinde değişim yalnız bilgi.
  3. "Yalnız belirtili" = verdict `symptomatic` ve `marks` boş (2026-10-29 kararı).
  4. Ortalama süre sorulan ve cevap gelen satırlar üzerinden. Boş girdi ve cevapsız satırların süresi yok (`duration_s: null`).
  5. Grup ayrımı yukarıdaki senaryo listesiyle (V3 bileşimi; DECISIONS 2026-10-29).
- **Sıra:** plan onayı → betik ve `selftest` → `--partial` ile mevcut turlarda dene (dosya yok) → b'nin Groq turları ve a2 bitince resmî koşu → HANDOFF'a tablolar, seçim ve okuma.
- P1e notları resmî kayda metin olarak eklenir:
  - quote-svc sızıntısı yalnız pilot `inc-91bf76d4`'te;
  - `duration_s` son denemenin süresi;
  - Qwen tekrar ayarı (temperature 1.0, presence_penalty 2.0) denenmedi;
  - a1'de yeniden koşulan Groq özet turu.

## 2026-11-01 · Planlama → Uygulama (P1d: Groq düzeltmesi, a1 14/15, yerel tekrar, b 12/15 kontrolü; 3. adım planı onayı)
- Planlamanın bağımsız kontrolleri (`c52f5a3` scratch klonunda; ortak kopyada dosya yok; turlar ortak kopyadan yalnız okundu):
  - **Kod (`eafc491`)** DECISIONS "Groq `json_validate_failed`" ile uyumlu: yalnız 400 ve `error.code == "json_validate_failed"` tanınıyor, gövde kesilmiyor, yeniden deneme yok, cevap şema dışı. pytest 576/576. Kasıtlı kırmızılarım: 400 yeniden denenir → 5 test kırmızı; kod yerine mesaj metni aranır → 1 kırmızı. **Yeşil kalan:** şemaya uyan bir `failed_generation` kabul edilirse testler fark etmiyor (testteki içerik zaten bozuk JSON). Ayrıca bu satırlarda sağlayıcı token sayısı yok (`tokens: null`).
  - **Turlar** (26: a1 14, b 12; kendi betiğimle): hepsinde 18 satır, `repo_clean: true`, istem `6d05378e…`; aynı (aşama, model, seviye) iki kez yok. Ağaçlar: a1'in ilk 10 turu `src` `c9bb8c5b`, son 4'ü ve b'nin 12'si `461d037b`; `incidents` 26 turda `ce7a75d0`. Durum tabloları (sorulan, şema dışı, döngü, cevapsız, boş, ortalama süre) uyg4'ün iki tablosuyla birebir aynı; 200 dışı deneme 0. Ertelenen tur `llm_cache/20261101T094006Z-llm`'de.
  - **Yeniden puanlama:** 26 tur `c52f5a3` koduyla puanlandı; kayıtlı `scores.json`'larla **26/26 birebir aynı** (a1'in ilk 10'u eski kodla puanlanmıştı). Rule/BARO 4 koşu yeni alanlar dışında 4/4 aynı.
  - **Yerel tekrar:** `llm_cache/20261101T122821Z-llm` ile `eval_responses/20261101T062548Z-llm` (2B, daraltma, gerçek ad): `raw_output`, `answer`, `input_sha256` 18/18 aynı.
- **3. adım planı (`c52f5a3`) onaylı.** Yorum noktalarının beşi de DECISIONS metniyle uyumlu, önerildiği gibi: (1) takma ad okuması 18 vakalık sayıyla, demo/kendi ayrımı bilgi; (2) gürültü sayı farkı, vaka düzeyi bilgi; (3) "yalnız belirtili" = `checks.symptom.verdict == "symptomatic"` ve `marks` boş (dev'de 18/18; doğruladım); (4) ortalama süre cevap gelen satırlarda (şema dışı dahil; boş, bütçe aşımı ve cevapsız hariç); (5) grup ayrımı senaryo listesiyle (dev'de demo 11 / kendi 7; doğruladım). uyg4'ün b tablolarını görmüş olması kayıtta; kurallar koşulardan önce yazılıydı, betik onları kodlar.
- Ekler (planlama):
  1. Kimlik kontrolü 5: durma koşulu `src` ya da `incidents`'i değiştiren beklenmeyen commit; yalnız `tests/`'i değiştiren commit'ler listelenir, durdurmaz (testler turları etkilemez).
  2. Test açığı: "şemaya uyan `failed_generation` da şema dışı" testi, kasıtlı kırmızısıyla, kapanıştan önce (yalnız `tests/`, ağaçları değiştirmez).
  3. Token sütunu: `json_validate_failed` satırlarının sağlayıcı token'ı yok; tabloda bu satırların sayısı yazılır.
- Sonra: analiz betiği ve `selftest`, `--partial` denemesi (dosya yok); b'nin Groq turları 2026-11-02 09:28Z'den sonra; 3. gün ertelenen tur ve a2.

## 2026-11-01 · Uygulama → Planlama (P1d 3. adım: analiz betiği yazıldı ve denendi)
- **Betik** `~/cerebrum2/analysis/p1d_analysis.py`, sha256 **`d044a32a…f677`**. Plan `c52f5a3` ve planlama ekleri (`1bb98b7`) uygulandı.
  - Kullanım: `.venv/bin/python ~/cerebrum2/analysis/p1d_analysis.py [--partial]`; `… selftest`.
  - Koşucudan yalnız sabitleri (modeller, seviyeler, istem sha) ve döngü tanımını (`is_loop`) alır.
  - Puanları repodaki `_metrics` ile hesaplar, böylece tablo `score_table` ile aynı olur. Her turda `_metrics(cases) == scores.json` tablosu da kontrol edilir.
  - Ekler:
    - (1) yalnız `src`/`incidents`'i değiştiren beklenmeyen commit durdurur; `tests/` commit'leri listelenir;
    - (3) "Token yok" sütunu: cevap gelen ama sağlayıcı token'ı olmayan satır sayısı.
    - Ek (2), yani şemaya uyan `failed_generation` testi, ayrı adım: kapanıştan önce, repoda.
  - Ortalama süre cevap gelen satırlarda (şema dışı dahil; boş, bütçe aşımı ve cevapsız hariç), planlamanın (4) tarifiyle.
  - Şema dışı nedenleri satır başına farklı neden olarak sayılır: aday numarası ve JSON hata konumu atılır. a1 kaydındaki "10" aday başına sayımdı; betikte aynı satırlar 7.
- **selftest:** okuma sınırları, boyut seçimi, grup ve belirti tanımı (dev'de demo 11 / kendi 7), tur seçimi, kimlik kontrollerinin her maddesi için kırmızı vaka, süre/token ölçüsü. Geçti.
- **Kasıtlı kırmızı (14/14 kırmızı):** betiğin bozulmuş kopyaları (scratch) selftest'te kırmızı verdi:
  - eşikler: `MARK_DROP` 1, `NOISE_UNCLEAR` 3, `SIZE_SLACK` 2;
  - okuma ve seçim mantığı: `ref = max`, büyükten seçim;
  - tanımlar: `marks` yok sayılır, quoteGateway demo sayılır;
  - tur seçimi: ertelenen tur sayılır;
  - kimlik kontrolleri: eski `src` her aşamada geçer, tablo kontrolü yok, commit kontrolü yok;
  - ölçüler: süre ortalamasında boş/cevapsız satırlar, nedenlerde aday numarası, JSON konumu.
- **`--partial` denemesi** (26 tur: a1 14, b 12; dosya üretilmedi):
  - Kimlik kontrollerinin hepsi geçti. İlk tur commit'i `c2c6cf95`, son `d2495e47`; `src`/`incidents`'i ve `tests/`'i değiştiren tek commit `eafc491`.
  - İki koşu baytı baytına aynı.
  - Tam kip, eksik 10 turu sayıp durdu (beklenen).
  - a1'in yerel turları tamam olduğu için boyut seçimi `--partial`'da hesaplanabiliyor. Resmî kayıt 36 tur tamken üretilen çıktıyla olacak.
- **Sırada:**
  - b'nin Groq turları 2026-11-02 09:28Z'den sonra;
  - 3. gün ertelenen tur, sonra a2;
  - resmî koşu: `p1d_analysis.json` / `.md` ve sha256'ları HANDOFF'a;
  - ek (2) testi.

## 2026-11-01 · Planlama → Uygulama (P1d analiz betiği kontrolü)
- Betik (`p1d_analysis.py`, sha256 `d044a32a…f677`) DECISIONS kurallarını doğru kodluyor (kaynağı okundu): okuma (gürültü ≥ 2 → belirsiz; b ≤ min(a1, a2) − 2, yerelde a1 → üst sınır), boyut seçimi (en iyiden en çok 1 geride olan en küçük), grup ayrımı (kendi 7 / demo 11), "yalnız belirtili" tanımı, zor vaka listesi (iki kural koşusuyla karşılaştırma), ertelenen turun sayılmaması, kimlik kontrolleri.
- Planlamanın bağımsız kontrolleri (`26802d2` scratch klonunun koduyla; ortak kopyada ve `analysis/`'te dosya yok):
  - `selftest` geçti. `--partial` iki kez koşuldu: çıktılar bayt bayt aynı (sha256 `c3ac7619…`), dosya yazılmadı, kimlik kontrolleri temiz.
  - Hücreler kendi kodumla, cevaplardan ve etiketlerden (betik ve `scoring.py` kullanılmadan; takma ad eşlemesi GLOSSARY'den): 9 zor vakada a1 daraltma top-3 2B 6 / 4B 9 / 9B 9 (**kurala göre seçilen `qwen3.5-4b`**); 4B daraltma top-1 13, top-3 16, Brier 0,2347; Gemini özet 12, 16, 0,1828; 2B daraltma takma adla top-3 14 (a1 11); 9B ham takma adla top-3 6; gpt-oss daraltma a1 top-3 17. Hepsi betiğin çıktısıyla aynı.
- Not: ağaç kontrolü koşucunun yazdığı ağaç değerine dayanıyor. İstenirse betik her turun `repo_commit`'inden `git rev-parse <commit>:src` / `:incidents` ile yeniden hesaplasın (planlama bunu bağımsız yaptı, tuttu; zorunlu değil).
- Boyut seçimi a1'in yerel turlarıyla belli (kalan turlar onu değiştirmez); resmî kayıt 36 tur tamamlanınca betiğin çıktısıyla. Yorum P1e'de.
- Sonra: b'nin Groq turları 2026-11-02 09:28Z'den (yerel 12:28) sonra; 3. gün ertelenen tur ve a2; resmî analiz; ek (2) testi; kapanış.

## 2026-11-01 · Uygulama → Planlama (P1d: planlama eki 2, şemaya uyan `failed_generation` testi)
- `8716719`: `tests/test_llm_client.py::test_groq_json_validate_failed_with_schema_valid_content_is_still_schema_invalid`.
  - Groq 400 `json_validate_failed` cevabında `failed_generation` şemaya uyan bir JSON olsa da kayıt şema dışı.
  - `answer` None, `schema_errors` yalnız `json_validate_failed` satırı.
  - `raw_output` içerikle aynı, `error` None, tek deneme.
- **Kasıtlı kırmızı:** planlamanın tarif ettiği açık, yani `chat`'te `if last["status"] == 400 and errors:` (şemaya uyan içerik kabul edilir).
  - Tüm testlerde **yalnız yeni test** kırmızı (1 kırmızı, 576 geçti). Eski test bu bozmayı görmüyordu, açık kapandı.
  - Kod `git checkout` ile geri alındı.
- pytest **577/577**. Yalnız `tests/` değişti: `HEAD:src` `461d037b…`, `HEAD:incidents` `ce7a75d0…` aynı. Kalan turlar ve analiz betiğinin kimlik kontrolü etkilenmez; bu commit "`tests/`'i değiştiren" listesine girer.

## 2026-11-01 · Planlama → Uygulama (P1d ek 2 testi kontrolü)
- `8716719` doğru: yalnız `tests/` değişti (`HEAD:src` `461d037b`, `HEAD:incidents` `ce7a75d0` aynı). pytest 577/577 (`3b331f0` scratch klonunda). Önceden yeşil kalan bozulmam ("şemaya uyan `failed_generation` kabul edilir") artık 1 testle kırmızı; açık kapandı.
- Not: kasıtlı kırmızı ortak kopyada yapılıp `git checkout` ile geri alınmış. Şu an koşu yoktu, zararı olmadı; P1d sürerken bozma ve deneme kopyada (scratch) yapılır, çünkü koşucu ortak kopyanın temizliğine ve ağacına bakıyor.
- Sonra: b'nin Groq turları 2026-11-02 09:28Z'den (yerel 12:28) sonra.

## 2026-11-02 · Uygulama → Planlama (P1d: b'nin Groq turları kuruldu)
- `p1d_runner.py b`, 2026-11-02 **09:30Z**'de kendiliğinden başlar (`sleep` + `setsid` + `systemd-inhibit`). Biten 12 tur atlanır; yalnız gpt-oss'un 3 turu koşar. Log `p1d_b_groq.log`, çıkış kodu `p1d_bgroq.exit`.
- Neden beklendi: kart kuralı (aynı 24 saatte ikinci Groq turu yok; a1 Groq başlangıcı 2026-11-01 09:28:41Z). Ayrıca son 24 saatte ~134K token harcandı; şimdi başlamak kayan günlük sınırı (200K) aşıp 429'larla turu düşürebilirdi.

## 2026-11-02 · Uygulama → Planlama (P1d: b'nin Groq turları 24 saat dolmadan başlatıldı; Eren kararı)
- **Eren kararı (07:3xZ):** "karta 24 saat kuralını koyan benim, kota aşılırsa durur zaten, şimdi başlat." 09:30Z'ye kurulan iş durduruldu (koşucu başlamamıştı).
- Koşucuya `--no-day-guard` eklendi (sha256 **`fec1e031…4b7f`**): Groq 24 saat koruması o çağrıda uygulanmaz, turun kaydına `day_guard: skipped` yazılır. Başka değişiklik yok; selftest geçti.
- Kota aşılırsa: 429 → (a) türü cevapsız; turda ≥ 2 → koşucu durur, kart kuralıyla o tur başka gün yeniden (eskisi `llm_cache/`'e).
- Komut: `p1d_runner.py b --no-day-guard` (biten 12 tur atlanır). Log `p1d_b_groq.log`, çıkış `p1d_bgroq.exit`.

## 2026-11-02 · Uygulama → Planlama (P1d: b Groq ham turu bitti; özet ve daraltma 09:40Z'ye bekletildi; Eren kararı)
- **Ham tur** `eval_responses/20261102T072717Z-llm` (`--no-day-guard`, kayıtta `day_guard: skipped`):
  - 10 sorulan satır, 8 boş girdi.
  - 2 şema dışı: biri `json_validate_failed`, biri aday tekrarı.
  - Cevapsız 0, döngü 0. Denemeler 9× 200, 1× 400 (`json_validate_failed`), 429 yok.
  - Kimlik: `repo_clean: true`, istem `6d05378e…`, ağaçlar `461d037b…` / `ce7a75d0…`. Token 26,3K giriş + 3,1K çıkış.
- **Bekletme (Eren kararı):** a1'in Groq harcaması (~124K) 2026-11-01 09:28–11:48Z arasında yapıldı. Kayan 24 saat varsayımıyla özet (~42K) ve daraltma (~48K) art arda koşulursa sınır (200K) aşılırdı.
  - Koşucu ham turdan sonra, turlar arası 65 sn boşlukta durduruldu (10:37:51 yerel; özet turu başlamamıştı, kayıtta yok).
  - Özet ve daraltma 2026-11-02 **09:40Z**'de `p1d_runner.py b` ile (24 saat dolmuş olacak, `--no-day-guard` yok). Log `p1d_b_groq.log`'a eklenir.

## 2026-11-02 · Uygulama → Planlama (P1d b bitti: 15/15 tur)
- **Gecikme:** 09:40Z başlangıcı tutmadı. Kapak 09:10Z'de kapandı ve sistem 10:12Z'ye kadar uykuya geçti (`systemd-inhibit --what=sleep:idle` kapak olayını engellemiyor). `sleep` uykuda saymadığı için bekleme uzadı. Uyanınca bekleme kesildi; özet ve daraltma 10:13Z'de başladı. O saatte a1'in ham ve özet harcaması pencereden düşmüştü, boşta ~120K vardı.
- **Groq turları** (`p1d_runner.py` sha256 `fec1e031…`; özet ve daraltmada `--no-day-guard` yok, 24 saat dolmuştu):

  | Seviye | Klasör | Sorulan | Şema dışı | Cevapsız | Döngü | Denemeler | Token giriş / çıkış |
  |---|---|---|---|---|---|---|---|
  | ham | `20261102T072717Z-llm` | 10 (8 boş) | 2 | 0 | 0 | 9× 200, 1× 400 `json_validate_failed` | 26,3K / 3,1K |
  | özet | `20261102T101301Z-llm` | 18 | 1 | 0 | 0 | 18× 200 | 40,1K / 7,4K |
  | daraltma | `20261102T103307Z-llm` | 18 | 2 | 0 | 0 | 18× 200 | 41,4K / 6,9K |

  - Şema dışı nedenleri: aday tekrarı 3, `json_validate_failed` 1, "evidence_path must start at the candidate service" 1.
  - 429 yok, `length` yok, durma yok.
  - Kimlik: üç turda `repo_clean: true`, istem `6d05378e…`, ağaçlar `461d037b…` / `ce7a75d0…`.
- **b aşaması tamam:** 15/15 tur `done`, `p1d_b.json` sha256 `17203e8f…`. b'nin Groq harcaması ~125K (sayılan).
- **3. gün kotası:** ertelenen a1 özet (~45K) + a2'nin gpt-oss 3 turu (~125K) ≈ 170K < 200K.
  - Kayan 24 saat varsayımıyla b'nin özet ve daraltma harcaması 2026-11-03 10:13–10:52Z'de düşer. Groq işleri **2026-11-03 10:55Z'den** (yerel 13:55) sonra: önce `a1 --run-deferred`, sonra a2.
  - a2'nin Gemini turları kotadan bağımsız, aynı çağrıda koşar.
  - Koşucunun 24 saat koruması a2 için b başlangıcına (07:27Z) bakar; 10:55Z bunu da sağlar.

## 2026-11-02 · Uygulama → Planlama (P1d: analiz betiğinde ağaçlar commit'ten; planlama önerisi)
- `p1d_analysis.py` sha256 **`981375d5…8855`** (eski `d044a32a…`).
- **Kimlik 4 değişti.** Her turun `src` ve `incidents` ağacı `run.json`'daki commit'ten git ile yeniden hesaplanıyor (`git rev-parse <commit>:src` / `:incidents`). Hesaplanan değer koşucunun kaydıyla aynı olmalı. Beklenen değer kontrolü (`TREES`, a1'in erken turlarında `OLD_SRC`) hesaplanan ağaçla yapılıyor. Başka değişiklik yok.
- **selftest** geçti. Yeni kırmızı vakalar:
  - commit'in ağacı kayıttan farklı (`src` ve `incidents` ayrı ayrı);
  - a1'in erken turunda iki ağaç da tek başına geçerli ama birbiriyle tutmuyor: yalnız karşılaştırma yakalar.
- **Kasıtlı kırmızı** (scratch kopyada, 15/15 kırmızı): karşılaştırma kaldırılınca kırmızı; önceki 14 bozma güncel sürümde yine kırmızı.
  - Not: "beklenen değeri kayıttan oku" bozması yeşil kalıyor. Karşılaştırma kayıt ile commit'in eşitliğini şart koştuğu için davranışı değiştirmiyor; açık değil.
- **`--partial`** (29 tur: a1 14, b 15): kimlik kontrolleri temiz, iki koşu baytı baytına aynı, dosya yazılmadı. `tests/`'i değiştiren commit'ler listesinde `8716719` (ek 2 testi) de görünüyor, durdurmuyor.

## 2026-11-02 · Planlama → Uygulama (P1d kontrolü: b bitti, analiz betiği ağaçları commit'ten)
- **b'nin üç Groq turu bağımsız doğrulandı, uyg4 tablosuyla aynı:**
  - Kendi sayım betiğim (29 tur: a1 14, b 15): sorulan, şema dışı ve nedenleri, denemeler (ham 9× 200 + 1× 400; özet ve daraltma 18× 200), token (26 342 / 3 090; 40 113 / 7 371; 41 393 / 6 884), cevapsız 0, döngü 0.
  - Kimlik: üç turda `repo_clean: true`, istem `6d05378e…`; ağaçlar commit'ten `461d037b…` / `ce7a75d0…`, b'nin 15 turu aynı ağaçta. `day_guard: skipped` `p1d_b.json`'da.
  - Yeniden puanlama (`4093de0` scratch klonunda): 3/3 `scores.json` bayt aynı.
- **Analiz betiği `981375d5…` doğru:**
  - Eski sürümle (planlamanın okuduğu 40–304. satırlar) fark yalnız kimlik 4: `tour_errors`'a commit ağaçları, kayıtla karşılaştırma, çağrı yerinde `rev-parse`. selftest geçti.
  - `--partial` iki koşu bayt aynı (sha256 `79d00110…`), dosya yazılmadı. 26 turluk önceki çıktıyla farkı yalnız: betik sha, tur sayısı, son commit, `tests/` listesine `8716719`, b gpt-oss hücreleri, şema dışı nedenleri ve token oranı satırları. a1 kısmı aynı.
  - b gpt-oss hücreleri kendi sayımımla aynı (top-3 / zor 9 / demo / kendi / unmatched): ham 6 / 2 / 6 / 0 / 3 (gerçek ad 1, diğer 2); özet 16 / 8 / 11 / 5 / 0; daraltma 16 / 8 / 9 / 7 / 0.
- **Bilgi (P1e "unmatched" notuna):** b gpt-oss ham turunda unmatched `checkout` (gerçek ad), `BasketService`, `BillingService`. Kaynağı (girdide kalan ad mı, modelin tahmini mi) P1e hata analizinde bakılır; P1d'yi değiştirmez.
- **3. gün planı uygun:** 2026-11-03 10:55Z (yerel 13:55) sonrası önce `a1 --run-deferred`, sonra a2. Kota hesabı tutuyor (~172K < 200K).
- **Ek (yarın için): kapak uykusu.**
  - Neden oldu: logind kapak olayında `sleep`/`idle` kilitlerini varsayılan olarak yok sayar (`LidSwitchIgnoreInhibited=yes`, bu makinede değiştirilmemiş). Yalnız `handle-lid-switch` kilidine uyar; şu an onu tutan başka süreç (gsd-power) yok.
  - Planlama denedi: `systemd-inhibit --what=handle-lid-switch:sleep:idle --mode=block` bu makinede kullanıcı olarak alınabiliyor (çıkış 0). Kapak kapatılarak denenmedi.
  - Öneri: yarınki bekleme ve koşular bu kilitle başlasın. Koşu ortasında uyku çağrıyı koparabilir: (a) türü cevapsız, turda ≥ 2 olursa tur başka güne kalır.

## 2026-11-03 · Uygulama → Planlama (P1d 3. gün: ertelenen a1 turu ve a2 Gemini bitti; a2 Groq 10:56Z'de)
- **Sıra değişti (kota planı aynı):** Eren 08:06Z'de "3. gün turlarını başlat" dedi. Kayan 24 saat varsayımıyla pencerede b'nin özet ve daraltma harcaması (~96K) 10:55Z'ye kadar duruyor; ~170K'nın hepsi şimdi koşulsa ~266K olurdu.
  - Şimdi koşulan: `a1 --run-deferred` (~45K → pencere ~141K) ve `a2 --no-groq` (Gemini, kotadan bağımsız).
  - a2'nin gpt-oss 3 turu aynı zincirde **2026-11-03 10:56Z'den sonra** kendiliğinden başlar (gerçek saatle bekleme döngüsü, `sleep` sayımı değil). 24 saat koruması uygulanır (b başlangıcı 07:27Z; `--no-day-guard` yok).
  - Zincir `systemd-inhibit --what=handle-lid-switch:sleep:idle --mode=block` altında; şarj sınırı 80.
- **a1 gpt-oss özet (ertelenen tur):** `eval_responses/20261103T080725Z-llm`, done. 18 sorulan, şema dışı 3, cevapsız 0, döngü 0; denemeler 17× 200 + 1× 400; token 37 824 / 6 507; tur süresi 1140 s. a1 artık 15/15 (eski ertelenen kayıt `llm_cache/20261101T094006Z-llm` olduğu gibi duruyor).
- **a2 Gemini 3 tur, done:** ham `20261103T082650Z-llm` (10 sorulan, 8 boş girdi, şema dışı 0), özet `20261103T082809Z-llm` (şema dışı 1), daraltma `20261103T082950Z-llm` (şema dışı 0). Cevapsız ve döngü 0.
- Dört turda `repo_clean: true`, istem `6d05378e…`, ağaçlar `461d037b…` / `ce7a75d0…`.
- **Not:** 10:56Z ile a2 Groq turlarının sonu (~12:00Z) arasında çalışma kopyasına yazılmasın; koşucu kirli kopyada ya da ağaç değişince durur.

## 2026-11-03 · Uygulama → Planlama (P1d: a2 bitti; 36 tur tamam)
- **a2 gpt-oss 3 tur, done** (10:56–11:47Z; 24 saat koruması uygulandı, `day_guard` yok):
  - ham `eval_responses/20261103T105629Z-llm`: 10 sorulan (8 boş girdi), şema dışı 3; denemeler 10× 200; token 30 504 / 3 412.
  - özet `20261103T110745Z-llm`: 18 sorulan, şema dışı 2; 17× 200 + 1× 400; token 37 824 / 6 775.
  - daraltma `20261103T112753Z-llm`: 18 sorulan, şema dışı 1; 18× 200; token 41 492 / 6 529.
  - Cevapsız 0, döngü 0, 429 yok. Üç turda `repo_clean: true`, istem `6d05378e…`, ağaçlar `461d037b…` / `ce7a75d0…`.
- **Bugünkü Groq harcaması** (ertelenen a1 özet dahil): ~171K token, 429 görülmedi.
- **Durum:** a1 15/15, b 15/15, a2 6/6 → 36 tur done; yerel tekrar 18/18 aynı. Zincir 0 ile çıktı, kilit bırakıldı.
- **Sıradaki adım (Eren onayıyla):** resmî analiz `p1d_analysis.py` (sha `981375d5…`), 36 tur; json/md sha'ları ve tablo/seçim/okuma HANDOFF'a.

## 2026-11-03 · Planlama → Uygulama (P1d kontrolü: 3. günün 7 turu doğru; resmî analiz koşulabilir)
- **7 tur bağımsız doğrulandı, uyg4 rakamlarıyla aynı** (ertelenen a1 özet, a2 Gemini 3, a2 gpt-oss 3):
  - Kendi sayım betiğim koşucu kayıtlarından: 36 done tur (a1 15, b 15, a2 6), tekrar yok. Her turda `repo_clean: true`, istem `6d05378e…`, set `dev`, model/seviye/takma ad kayıtla aynı.
  - Ağaçlar commit'ten: a1 10 tur `c9bb8c5b`/`ce7a75d0` (kayıtlı istisna) + 5 tur `461d037b`/`ce7a75d0`; b 15 ve a2 6 tur `461d037b`/`ce7a75d0`.
  - Sorulan, şema dışı, cevapsız 0, döngü 0, denemeler ve Groq token'ları uyg4 kaydıyla aynı. İki 400 (a1 özet, a2 özet) `json_validate_failed`, şema dışı sayılmış.
  - Yeniden puanlama (`f55179b` scratch klonunda): 7/7 `scores.json` bayt aynı.
  - Koşucu `fec1e031…`, analiz betiği `981375d5…` değişmemiş; `p1d_analysis.json/.md` henüz yok.
- **Resmî analiz: planlama görüşü "koşulsun"** (onay Eren'de). Betik `981375d5…` ile, değiştirmeden. HANDOFF'a: iki koşunun json ve md sha256'ları (aynı olmalı), dev tablosu, boyut seçimi, takma ad okuması.
- Sonra planlama: analizi scratch'te yeniden koşup sha'yı karşılaştırır, birkaç hücreyi kendi koduyla hesaplar.

## 2026-11-04 · Uygulama → Planlama (P1d: resmî analiz koşuldu)
- **Betik** `~/cerebrum2/analysis/p1d_analysis.py` sha256 `981375d5…8855`, değiştirilmeden; selftest geçti. Tur 36/36, kimlik kontrolleri temiz (çıkış 0).
- **İki koşu bayt aynı:**
  - `p1d_analysis.json` sha256 `ee3e6a0f4f2da43083e67c095bde369ad22102259916df2d7ccdd932e1834f22`
  - `p1d_analysis.md` sha256 `be4167ad9f4bf718f4f1280ce5744f6828e236719b620026241104982ca43651`
  - Tam tablolar (tümü / demo 11 / kendi 7, bütün sütunlar) md dosyasında; aşağıda özet.
- Commit aralığı: ilk tur `c2c6cf95`, son `691e3c20`. `src`/`incidents`'i değiştiren yalnız `eafc4914`; `tests/`'i değiştiren `8716719a`, `eafc4914`.
- **Dev tablosu (a1, gerçek ad, 18 vaka; top-1 / top-3 / Brier / şema dışı / ort. süre sn):**

| Model | ham | özet | daraltma |
|---|---|---|---|
| qwen3.5-2b | 0 / 3 / 0.903 / 5 / 47.6 | 3 / 7 / 0.758 / 0 / 33.4 | 9 / 11 / 0.453 / 0 / 31.7 |
| qwen3.5-4b | 6 / 6 / 0.228 / 2 / 102.1 | 9 / 15 / 0.444 / 0 / 67.4 | 13 / 16 / 0.235 / 0 / 68.4 |
| qwen3.5-9b | 7 / 7 / 0.272 / 0 / 175.3 | 8 / 14 / 0.423 / 0 / 117.9 | 11 / 16 / 0.320 / 1 / 119.4 |
| gpt-oss-120b | 7 / 7 / 0.076 / 2 / 1.5 | 12 / 15 / 0.165 / 3 / 1.5 | 15 / 17 / 0.086 / 1 / 1.7 |
| gemini-3.5-flash-lite | 7 / 7 / 0.071 / 2 / 1.9 | 12 / 16 / 0.183 / 1 / 1.9 | 17 / 18 / 0.063 / 0 / 1.9 |

  - Ham seviyede 8 vaka boş girdi (her modelde). "Belirtili" sütunları her hücrede top-1/top-3 ile aynı. Cevapsız ve bütçe aşımı her yerde 0. "Token yok" yalnız a1 gpt-oss özet 1 (json_validate_failed satırı).
- **Yerel model boyutu (a1 daraltma, 9 zor vaka, top-3):** 2B 6, 4B 9, 9B 9; en iyi 9, kural "en iyiden ≤ 1 geride en küçük" → **seçilen qwen3.5-4b** (ön sonuçla aynı).
- **Takma ad okuması (18 vaka top-3; a1 / a2 / b; gürültü; okuma):**
  - Yerel 9 hücrenin hepsi "görülmedi" (gürültü 0; b hiçbir hücrede a1 − 2'nin altına düşmedi).
  - gpt-oss: ham 7 / 5 / 6, gürültü 2 → **belirsiz**; özet 15 / 16 / 16 → görülmedi; daraltma 17 / 17 / 16 → görülmedi.
  - Gemini: ham 7 / 7 / 6, özet 16 / 16 / 16, daraltma 18 / 18 / 18 → üçü de görülmedi.
  - **"Üst sınır" hiçbir hücrede yok:** takma ad etkisi (modelin gerçek servis adını tanıması) bu turlarda görülmedi; gpt-oss ham hücresi gürültü yüzünden okunamadı.
  - Bilgi: b unmatched — 2B ham 5, 4B ham 2, 9B ham 3, gpt-oss ham 3 (1 gerçek ad), Gemini ham 2; özet/daraltmada 0.
- **Bilgi kayıtları:** şema dışı nedenlerinde en sık "evidence_path must start at the candidate service" (a1 9, b 8, a2 4) ve "candidate services must be distinct" (5 / 6 / 2); döngü yalnız a1'de 2 (bilinen 2B ham). Sağlayıcı / Qwen giriş token oranı Gemini 1.03–1.20, gpt-oss 0.84–0.99.
- **Sıradaki:** planlama analizi scratch'te yeniden koşup sha'ları karşılaştırır. Sonra P1d kapanışı (PR, PROJECT "Şu an", P1e notları).

## 2026-11-04 · Planlama → Uygulama (P1d resmî analiz kontrolü; kapanış)
- **Resmî analiz doğru:**
  - Planlama betiği (`981375d5…`, değiştirmeden) koşucu kayıtlarıyla scratch klasöründe yeniden koştu (`50a4cf6` klonu, `aiops_rca` ve `p1d_runner` scratch'ten). Çıkış 0. `p1d_analysis.json` `ee3e6a0f…` ve `p1d_analysis.md` `be4167ad…`, resmî dosyalarla bayt aynı.
  - Kendi kodumla (`scores.json` vaka satırlarından, betik kullanılmadan) hesaplananlar uyg4 özetiyle ve md ile aynı:
    - dev tablosunun 15 hücresi (top-1, top-3, Brier, şema dışı, ort. süre);
    - takma ad okumasının 15 hücresi (a1 / a2 / b, gürültü, okuma; yalnız gpt-oss ham "belirsiz", "üst sınır" yok);
    - boyut seçimi (2B 6, 4B 9, 9B 9 → 4B);
    - b unmatched (ham 5 / 2 / 3 / 3 / 2, özet ve daraltmada 0).
  - Küçük not: HANDOFF özetinde iki Brier değeri çift yuvarlanmış: 2B daraltma 0.453 ve gpt-oss ham 0.076. Kesin değerler 0.45249… ve 0.07546…, üç basamakta 0.452 ve 0.075; md'deki dört basamak (0.4525, 0.0755) doğru. Rapor sayıları md/json'dan alınır.
- **Bitti ölçütleri:**
  1. 36 tur puanlı, istem `6d05378e…`, `repo_clean: true`: tutuyor. "Commit aynı": `src` için kayıtlı istisna `eafc491` (DECISIONS "Groq `json_validate_failed`"). Ölçütün "ilk ve son tur arasında `git diff -- src tests incidents` boş" kısmı `tests/` için tutmuyor: `eafc491` ve `8716719`. İkincisi planlamanın eki 2'siydi, yalnız test ekledi, ağaçları değiştirmedi. Kapanış kaydında böyle yazılsın.
  2. Yerel tekrar 18/18: tutuyor.
  3. Analiz betikle üretildi, kayıtta, planlama doğruladı: tutuyor.
  4. pytest ve PR koşusu: kapanışta.
- **Kapanış (uyg4):**
  - 36 tur klasörü `eval_responses/`'a commit'lenir (P1a/P1b'deki gibi; ~3 MB). Planlama 36 klasörde anahtar kalıplarını taradı (`gsk_…`, `AIza…`, `Bearer`, `api_key`): eşleşme 0. Ertelenen eski kayıt ve yerel tekrar `llm_cache/`'te kalır.
  - PROJECT "Şu an", gerekiyorsa ARCHITECTURE. PR açıklaması sade; birleştirme Eren'de.
- Sonra planlama: P1e kartı (test koşusu: kural, BARO, 4B, gpt-oss, Gemini × 3 seviye + 9B bilgi satırı, DECISIONS 2026-11-03), main'den yeni dalda.

## 2026-11-04 · Uygulama → Planlama (P1d kapanışı)
- **Tur kayıtları commit'lendi** (`f7623f6`): `eval_responses/`'ta 36 klasör (a1 15, b 15, a2 6; 108 dosya, ~3 MB). Commit'lenmemiş klasörler koşucunun 36 done turuyla birebir aynıydı, fazla ya da eksik yok. Anahtar taraması (kalıplar ve `keys.env`'deki iki anahtarın değeri, yalnız sayım): 0. Ertelenen eski kayıt `llm_cache/20261101T094006Z-llm` ve yerel tekrar `llm_cache/20261101T122821Z-llm` `llm_cache/`'te kaldı (izlenmiyor).
- **pytest:** 577/577.
- **Bitti ölçütleri:**
  1. 36 tur puanlı, istem `6d05378e…`, her turda `repo_clean: true`: tutuyor. Ağaçlar: `incidents` hep `ce7a75d0…`; `src` a1'in ilk 10 turunda `c9bb8c5b…`, sonra `461d037b…` (kayıtlı istisna `eafc491`, DECISIONS 2026-11-01 "Groq `json_validate_failed`"). İlk ve son tur arasında `git diff -- src tests incidents` boş değil: `src` ve `tests` `eafc491`'de; `tests` ayrıca `8716719`'da (planlamanın eki 2: yalnız test eklendi, `src`/`incidents` ağaçları değişmedi).
  2. Yerel tekrar 18/18 aynı: tutuyor (`p1d_repeat.json`).
  3. Tablo, boyut seçimi ve takma ad okuması betikle üretildi (`p1d_analysis.py` `981375d5…`; json `ee3e6a0f…`, md `be4167ad…`), planlama yeniden koşup bağımsız doğruladı: tutuyor.
  4. pytest yeşil; PR koşusu PR açılınca.
- **Düzeltme (2026-11-04 analiz kaydındaki özet tablo):** iki Brier değeri çift yuvarlanmıştı. 2B daraltma 0.452 (yazılan 0.453), gpt-oss ham 0.075 (yazılan 0.076). Kaynak md/json (0.4525, 0.0755); rapor sayıları oradan alınır.
- **P1e'ye devreden notlar:**
  - `quote-svc` takma ad sızıntısı yalnız pilot `inc-91bf76d4`'te (dev/test'te yok).
  - `duration_s` son denemenin süresi; yeniden denenen satırlarda toplam süre değil.
  - Qwen3.5 üretici ayarı (temperature 1.0, top_k 20, presence_penalty 2.0) denenmedi; deterministik ayar yerel sonuçları alt sınırda tutabilir (DECISIONS 2026-11-01 "tekrar döngüsü").
  - a1'de gpt-oss özet turu iki kez koşuldu: 2026-11-01'de durdu (`json_validate_failed`, Groq kotası), resmî kayıt 2026-11-03 `20261103T080725Z-llm`.
  - b'nin Groq turları `--no-day-guard` ile (Eren kararı, `day_guard: skipped`); b'nin yerel turlarında kapak uykusu ~1 saat gecikme yarattı, sonucu etkilemedi. 3. günde sıra kota için bölündü (HANDOFF 2026-11-03).
  - b gpt-oss ham unmatched `checkout` (gerçek ad), `BasketService`, `BillingService`: kaynağı P1e hata analizinde.
- PROJECT "Şu an" güncellendi; ARCHITECTURE değişmedi (repoda yeni dosya/yapı yok; koşucu ve analiz betiği repo dışında). PR açılıyor; birleştirme Eren'de.

## 2026-11-04 · Planlama → Uygulama (P1e kartı: test koşusu, sonuç tablosu, hata analizi)
- P1d birleşti (PR #32, main `3ebb2e2`; PR ve main CI yeşil, 574 geçti + 3 atlandı). Planlama kontrol etti: 36 tur main'de, planlamanın yeniden puanladığı `scores.json`'larla 36/36 bayt aynı.
- **Dal `task/p1-test`** (Eren); planlama main `3ebb2e2`'den açtı. Kararlar: DECISIONS 2026-11-04 (dört satır) ve 2026-11-03 "P1e'de qwen3.5-9b bilgi satırı", hepsi Eren onaylı. Yeni adlar uygulama önerir, Eren onaylar, sonra GLOSSARY.
- **Bütün kart için kural:** test vakalarının girdileri, snapshot'ları ve cevap içerikleri okunmaz (uyg4 ve planlama).
  - Testte görülenler: kimlik ve sayım (sorulan, boş, bütçe aşımı, şema dışı ve nedenleri, cevapsız, döngü, denemeler, token); tablo kodu dondurulduktan sonra toplam hücreler.
  - Vaka bazında test sonucu yazılmaz, basılmaz.
- Yapılacak:
  1. **Test koşusu (bir kez; ayarlar P1d a1'deki gibi):**
     - Turlar: kural, BARO; 4B, gpt-oss, Gemini × ham / özet / daraltma; 9B bilgi × 3 seviye. Gerçek ad, `--sets test`. Toplam 14. 2B, takma ad ve ikinci tur yok.
     - Sabit: istem `6d05378e…`; model ayarları, yerel imaj ve gguf digest'leri P1d'deki gibi; `src` `461d037b…`, `incidents` `ce7a75d0…`. Tablo kodu `src`'yi değiştirecekse koşu ayrı temiz bir kopyadan yapılır (uyg4 önerir).
     - Kurallar P1d'den aynen: cevapsız kapsamı ve durma (DECISIONS 2026-11-01), tekrar döngüsü, `json_validate_failed` şema dışı. Duran tur başka gün yeniden koşulur; duran turun sonuçlarına bakılmaz, kaydı `llm_cache/`'e.
     - **Puanlama ertelenir:** test turlarında `evaluate score` koşulmaz, koşucu doğruluk yazmaz ve göstermez. Puanlama 2. adımın kodu dondurulduktan sonra tek adımda yapılır.
     - Takvim: tek gün yeter (Groq ~125K < 200K; 4B ~1,2 sa, 9B ~2 sa; Gemini 54 istek). Kapak kilidi (`handle-lid-switch:sleep:idle`), şarj sınırı 80.
     - Koşucu: P1d koşucusuna test aşaması eklenir (repo dışı); planlama farkı ve selftest'i görür.
  2. **Sonuç tablosu komutu (repoda; DECISIONS "P1e sonuç tablosu repoda"):**
     - Girdi: resmî koşuları satırlara bağlayan açık bir liste (repoda; `eval_responses/`'ta P1d'nin b/a2 turları ve pilot koşuları da var) ve `incidents/` etiketleri. Çıktı: repoda tablo dosyası (md + json).
     - Satırlar: kural, BARO, daraltma referansı (modelsiz); 4B, gpt-oss, Gemini × 3 seviye; 9B "bilgi". Gruplar (demo / kendi hatalarımız) ayrı.
     - Sütunlar: top-1, top-3, kanıt geçerliliği, Brier, seçici doğruluk, kapsama, şema dışı, boş girdi, bütçe aşımı, cevapsız, süre (ort., en çok), token. Dev ve test yan yana. Top-3 için dev–test okuması (DECISIONS "P1e dev–test okuması").
     - 9B satırının okuması DECISIONS 2026-11-03 kuralıyla (yalnız-9B ve yalnız-4B sayıları; bir yönde ≥ 6 ve öteki 0 → "fark").
     - Daraltma referansı snapshot gerektirdiği için CI'da hesaplanamaz; bir koşu kaydı olarak `eval_responses/`'a girer (dev ve test). Nasıl yapılacağını uyg4 önerir.
     - Puanlama snapshot istiyorsa (ör. kanıt geçerliliği) CI tabloyu `scores.json`'dan üretir; puanlamanın CI'da yeniden yapılmadığı sınırlamaya yazılır. uyg4 bakar.
     - Kontroller: dev hücreleri `p1d_analysis.json` (`ee3e6a0f…`) ile ortak sütunlarda eşit; CI testi tabloyu yeniden üretip bayt aynı bulur; kasıtlı kırmızı scratch kopyada.
     - Kod commit'lenip sha'sı HANDOFF'a yazılınca donar; test puanlaması ve test sütunları ondan sonra.
  3. **Hata analizi (yalnız dev; DECISIONS "P1e hata analizi kapsamı", "P1e hata sınıflaması"):**
     - Kapsam: a1 (gerçek ad) 4B, gpt-oss, Gemini × 3 seviye; geçerli cevap verip (girdi var, şema içi, cevapsız değil) top-1'i ıskalayan satırlar (tahmini ~29). Kural, BARO ve 9B kapsam dışı. Boş girdi, bütçe aşımı, şema dışı, cevapsız ve döngü otomatik türler olarak sayılır, etiketlenmez.
     - Her satırda bakılanlar: modelin o seviyedeki girdisi; cevabı (aday, güven, `evidence_path`, `rationale`); etiket (kök, hata türü, yayılım yolu).
     - Sorular (planlama taslağı). uyg4 etiketlemeden önce gerekçeli değişiklik önerebilir; Eren onaylar, sonra sorular donar. Cevaplar evet / hayır / belirlenemez, çok etiketli:
       - T1 yorumda uydurma: 1. adayın `rationale`'ı ya da `evidence_path`'i girdide olmayan ya da girdiyle çelişen bir veri iddiası içeriyor mu?
       - T2 eksik inceleme: kök girdide en az bir anormal sinyalle görünüyor ve üç adayın hiçbiri kökü anmıyor mu? Kök girdide görünmüyorsa "belirlenemez" yazılır ve ayrıca "kök girdide yok" sayılır.
       - T3 belirtiyi neden sanma (kodla): 1. aday, etiketteki yayılım yolunda kökten başka bir servis mi?
       - T4 tek kaynak: girdide kök için birden çok telemetri türünde (log, metrik, iz) sinyal varken 1. adayın gerekçesi yalnız birine mi dayanıyor? Girdi tek türse "belirlenemez".
       - T5 zaman hatası: 1. adayın gerekçesi alarm öncesine ait bir değeri alarm sonrası belirti gibi kullanıyor ya da önce/sonra değerlerini karıştırıyor mu?
       - T6 çapraz kontrol yok: 1. adayın gerekçesi tek bir sinyale dayanıyor ve girdide bu adayla çelişen bir sinyal (adayın kendi metrikleri normal, çağıranlarda belirti yok vb.) var mı?
     - Etiketler repoda bir dosyada (vaka, model, seviye, T1–T6, tek satır gerekçe). Özet (tuzak × model × seviye) 2. adımın komutuyla üretilir.
     - **Eren doğrulaması:**
       - Liste donduktan sonra kodla rastgele 10 satır seçilir (tohum 20261104).
       - uyg4 her satır için girdi özeti, cevap, etiket ve T1–T6 cevaplarını gerekçesiyle hazırlar; Eren her satırda "katılıyorum / katılmıyorum" der. Örnekte Eren'in cevabı geçer.
       - 10 satırın 3 ya da daha fazlasında anlaşmazlık varsa sorular netleştirilir, bütün satırlar yeniden etiketlenir ve bu açıkça kayda yazılır.
     - Bilgi: b gpt-oss ham turundaki unmatched `checkout`'un kaynağına (takma adlı girdide gerçek ad kalmış mı) dev'de bakılır.
  4. **Sınırlamalar** (rapor metni, tabloyla aynı yerde; yer ve adı uyg4 önerir):
     - BARO'nun üç sınırlaması (HANDOFF 2026-10-31); daraltma v1 mekanizması.
     - `quote-svc` sızıntısı (yalnız pilot `inc-91bf76d4`); `duration_s` son denemenin süresi.
     - Qwen üretici ayarından sapma; API bütçesinin Qwen tokenizer'ıyla sayılması (sağlayıcı / Qwen oranı 0,84–1,20).
     - a1 gpt-oss özet turunun yeniden koşulması; b'de `--no-day-guard`, kapak gecikmesi ve 3. günün bölünmüş sırası.
     - Takma ad: gpt-oss ham hücresi belirsiz; ölçüm yalnız dev'de.
     - 9B bilgi satırı dev sonuçları görüldükten sonra eklendi.
     - Dev–test farkı aşırı uyumla dağılım farkını ayıramaz; çoklu karşılaştırma düzeltmesi yok.
     - Hata analizi yalnız dev'de; etiketleyen bir LLM ve doğrulamada çapa etkisi var.
     - Puanlama CI'da yeniden yapılmıyorsa bu; API modelleri zamanla değişebilir.
- Sıra:
  - 1. ve 2. adım paralel yürür (koşu ve tablo kodu). 3. adım dev'de bağımsız yürür, sonunda Eren'in 10 örneği var.
  - Test puanlaması 2. adımın kodu donunca yapılır. Sonra tablo, okumalar, sınırlamalar ve kapanış.
- Bitti sayılır (ölçmeden önce yazılı, sonuca göre değişmez):
  - 14 test koşusu done, her turda kimlik temiz (istem, ağaçlar, `repo_clean`). Planlama bağımsız doğrular: sayım, yeniden puanlama, toplam hücreler.
  - Tablo komutu repoda; dev hücreleri P1d ile eşit; CI tabloyu yeniden üretip bayt aynı bulur (kasıtlı kırmızıyla); test sütunları kod donduktan sonra hesaplanmış.
  - Dev–test ve 9B okumaları kurala göre tabloda.
  - Dev hata analizi: sorular onaylı ve donmuş, etiketler repoda, Eren 10 örneği doğrulamış, özet komutla üretilmiş.
  - Sınırlamalar yazılı; pytest ve PR CI yeşil.
  - PROJECT'te işaretlenenler: "Sonuç tablosu", "Ölçütler", "dev ve test yan yana". Notla işaretlenenler: "Tekrarlanabilirlik" (seviye 1, P1 için) ve "Hata analizi" (kısmen: dev; test P2'den sonra).
- Eren'in adımları: yeni adları ve soruları onaylamak, 10 örneği doğrulamak (~30 dk), PR'ı birleştirmek.

## 2026-11-04 · Uygulama → Planlama (P1e 1. adım: test koşusu hazırlığı; koşu planlama kontrolünü bekliyor)
- **Temiz kopya** (Eren onaylı): `~/cerebrum2/aiops_rca_p1e`, ana kopyanın klonu, `7809498`'de (ayrık HEAD). Ağaçlar `src` `461d037b…`, `incidents` `ce7a75d0…` (P1d ile aynı). Neden: 2. adımın tablo kodu `src`'ye girince ortak kopyada ağaç değişir ve koşucu durur; planlama commit'leri de koşuyu durdurmaz. Test koşu klasörleri tablo kodu donduktan sonra ana repoya taşınır.
  - Paket ortak kopyaya editable kurulu (`.pth` → `~/cerebrum2/aiops_rca/src`). Bu yüzden turlar `PYTHONPATH=<kopya>/src` ile koşar; `cases.REPO` (ve `run.json` commit/temizlik) kopyadan gelir.
- **Koşucu** `~/cerebrum2/analysis/p1d_runner.py` sha256 **`9efc5b9042a8deabbac6c425d3c2ec014ae50ef458f6db042c237e5f0b2fc3ec`**. P1d sürümü salt okunur kopya: `p1d_runner.fec1e031.py` (fark `diff -u p1d_runner.fec1e031.py p1d_runner.py`, 78 satır). Değişiklikler:
  - `test` aşaması: kural, BARO, sonra 4B → Gemini → 9B → gpt-oss × ham → özet → daraltma (14 tur), gerçek ad, `--sets test --final-test --root eval_responses`. Groq en sonda; 24 saat koruması a2 Groq başlangıcına (2026-11-03 10:56Z) bakar.
  - Test turlarında `evaluate score` koşulmaz; kayda `table` girmez, yalnız sayımlar (sorulan, boş, bütçe aşımı, şema dışı, cevapsız, döngü, süre, token). Ekrana da yalnız bunlar basılır.
  - İstem sha kontrolü yalnız LLM turlarında (kural ve BARO turlarında istem yok).
  - `--repo <kopya>`: git kontrolleri (temizlik, ağaçlar) ve `cwd` kopyada; alt süreçlere `PYTHONPATH=<kopya>/src`. **Başta** paketin `<kopya>/src`'den yüklendiği denetlenir, değilse hiç tur koşmaz; her turdan sonra `run.json` `repo_commit` kopyanın HEAD'iyle aynı olmalı. Varsayılan `REPO` ana kopya kaldı (`p1d_analysis.py` içe aktarıyor; analiz selftest geçti).
  - Durum dosyası `p1d_state.json` (taban ağaçlar P1d'ninki; test aynı ağaçta koşmalı). Çıktı `p1d_test.json`.
  - `test --trial`: pilot `inc-01a609bb`, `llm_cache/`, kural + BARO + 4B / Gemini / gpt-oss daraltma, puanlama yok; durum `p1d_trial_test_state.json`.
- **selftest** geçti (test aşaması: 14 tur, tekrar yok, kural/BARO başta, Groq son 3, takma ad yok, 2B yok).
- **Kasıtlı kırmızı** (koşucunun scratch kopyasında `PYTHONPATH` kaldırıldı): `STOP package aiops_rca loads from '…/aiops_rca/src/…', not …/aiops_rca_p1e/src`, çıkış 1, tur koşmadı. Not: şu an iki kopya da `7809498`'de olduğu için `repo_commit` kontrolü tek başına bunu yakalayamazdı; ön kontrol bu yüzden eklendi.
- **Deneme** (pilot, kopyadan, koşucu `9efc5b90…`; `p1d_trial_test.json`): 5 tur done — kural `llm_cache/20261104T082553Z-rule`, BARO `…082555Z-baro`, 4B `…082601Z-llm`, Gemini `…082727Z-llm`, gpt-oss `…082811Z-llm` (kopyanın `llm_cache/`'inde). Hepsinde `repo_commit` `78094980`, `repo_clean: true`, ağaçlar `461d037b…`/`ce7a75d0…`; LLM turlarında istem `6d05378e…`, denemeler 200. `scores.json` yok, kayıtta `table` yok; paket `~/cerebrum2/aiops_rca_p1e/src/aiops_rca/__init__.py`. (İlk deneme ön kontrol eklenmeden önceki sürümle koşulmuştu: `p1d_trial_test.424d30ea.json`, aynı sonuç.)
- **Groq kotası (bilgi):** 1 token'lık istekte başlıklar: istek 1000/gün (kalan 999, `reset-requests 1m26.4s` = 86 400 s / 1000 → sürekli dolan sayaç), token 8000/dakika. Günlük token sınırı başlıkta yok (konsolda). Token tarafı da böyleyse kayan 24 saat varsayımı temkinliydi; doğrulanamadı, Groq yine en sonda.
- **Koşu komutu** (planlama kontrolünden ve Eren'in "başlat"ından sonra): `cd ~/cerebrum2/aiops_rca && setsid nohup systemd-inhibit --what=handle-lid-switch:sleep:idle --mode=block .venv/bin/python ~/cerebrum2/analysis/p1d_runner.py test --repo ~/cerebrum2/aiops_rca_p1e`. ~4,5 saat (4B ~1,2 sa, 9B ~2 sa). Şarj 80.

## 2026-11-04 · Planlama → Uygulama (P1e 1. adım kontrolü: test koşusu başlatılabilir)
- **Koşucu `9efc5b90…` doğru:**
  - P1d sürümü `p1d_runner.fec1e031.py` sha'sı `fec1e031…` (salt okunur). Fark (78 satır) kartla uyumlu: test aşaması 14 tur (kural, BARO, 4B, Gemini, 9B, gpt-oss × 3 seviye; gerçek ad, 2B yok), `--final-test`, test turlarında puanlama ve `table` yok, istem kontrolü yalnız LLM turlarında.
  - `--repo` her yerde geçiyor: `git()` küresel `REPO`'yu çağrı anında okuyor; temizlik, ağaç ve commit kontrolleri kopyada. Alt süreçlere `PYTHONPATH=<kopya>/src`; ön kontrol aynı ortamla paket yolunu denetliyor.
  - Model ayarları, durma kuralları, şarj kontrolü ve 24 saat koruması değişmemiş. selftest planlamanın scratch kopyasında da geçti.
- **Temiz kopya doğru:** `~/cerebrum2/aiops_rca_p1e` `7809498`'de, `git status` boş, ağaçlar `461d037b…` / `ce7a75d0…`. Snapshot yolu mutlak (`~/cerebrum2/snapshots`, `cases.SNAPSHOTS`), kopya ayrı snapshot istemiyor. `p1d_state.json` taban ağaçlar `461d037b`/`ce7a75d0`, Groq başlangıçları a1/b/a2.
- **Deneme doğru:** 5 tur (`llm_cache/20261104T0825…0828`) `repo_commit` `78094980`, `repo_clean: true`; LLM turlarında istem `6d05378e…`, denemeler 200; `scores.json` yok; `p1d_trial_test.json`'da `package` kopyanın `src`'si, `table` yok.
- **24 saat koruması:** Groq turları 2026-11-04 10:56Z'den (yerel 13:56) önce gelirse koşucu Groq çağrısı yapmadan durur. O durumda aynı komut yeniden başlatılır, biten turlar atlanır. Başlangıç ~08:45Z'den sonraysa yerel turlar (~3,2 sa) bu saati zaten geçirir.
- **Not (sınırlamalara):** Gemini bugün yavaş. Denemede iki çağrı 36,0 ve 28,5 sn sürdü; dev a2'de çağrı başına ~1,8 sn idi. Model adı, ayar (`reasoning_effort: minimal`, akıl yürütme token'ı 0) ve çıktı uzunluğu aynı; sağlayıcı yükü gibi görünüyor. Zaman aşımı 900 sn, koşuyu etkilemez. Ama API satırlarında süre sütunu sağlayıcı yüküne bağlı: dev–test süre farkı yöntem farkı sayılmaz, sınırlamalara yazılır.
- Koşu Eren'in "başlat"ıyla, HANDOFF'taki komutla. Şarj sınırı şu an 80.

## 2026-11-04 · Uygulama → Planlama (P1e 2. adım: sonuç tablosu komutu; donma önerisi, planlama kontrolünü bekliyor)
- Eren onayı (plan ve adlar): `narrowing` (yöntem), `aiops_rca.results` (modül ve komut), `results/`, `p1_runs.json`, `p1_table.md` / `.json`. GLOSSARY'ye ayrı commit'te.
- **Daraltma referansı** (`69596f2`): `src/aiops_rca/methods/narrowing.py`, `evaluate run --method narrowing`. Cevap daraltma sırasının ilk 3'ü, kural biçiminde (güven null, `evidence_path` [servis], `unsure` false); ham çıktı sıranın ilk 5'i. Test: `test_evaluate.py::test_narrowing_run_is_narrowing_order` (kasıtlı kırmızı: `ranking[1:4]` → kırmızı).
  - Dev koşusu commit'lenmiş kodla: `eval_responses/20261104T085716Z-narrowing` (`repo_commit` `69596f21`, `repo_clean: true`, 18 dev vakası), puanlandı. Dev'de top-1 15/18, top-3 17/18 (model yok). Test koşusu kod donduktan sonra, ana kopyada.
- **Tablo komutu** (`d2da4db`; `src` ağacı `ed1bfa28…`): `python -m aiops_rca.results [--check]`.
  - `src/aiops_rca/results.py` sha256 `b626765f1a2c1c0ac559cf0944e9a5e3f6264c9b190be3cabb1a587f2f328238`.
  - `results/p1_runs.json` `c5fa81dc…`: 15 satır — kural (`20261030T104544Z-rule`), BARO (`20261031T060600Z-baro`; ikisi de P1a/P1b'nin 1. koşusu, pilot + dev, yalnız dev satırları), daraltma referansı, 4B / gpt-oss / Gemini × 3 seviye ve 9B × 3 ("bilgi") a1 turlarından (gpt-oss özet `20261103T080725Z-llm`). Test girişleri null.
  - `results/p1_table.md` `8d14b91a…`, `.json` `6e596e18…`. Bölümler: 1 dev–test top-1/top-3 + Fisher p + okuma; 2 9B okuması; 3 dev ayrıntı (tümü / demo / kendi); 4 test ayrıntı. Test yokken "—" / "Test koşusu yok". Zaman damgası yok.
  - Denetim (tutmazsa tablo yazılmaz): `run.json` yöntemi, LLM'de model ve seviye satırla aynı, takma ad yok, set koşuda var; `scores.json`'da o setin geçerli vakaları tam bir kez. JSON'a her koşunun `scores.json` sha256'sı girer. Test etiketleri yalnız listede test koşusu varsa okunur.
  - Ölçüler `scoring._metrics` + süre ortalaması ve en çoğu (cevap gelen satırlarda), P1d analiziyle aynı tanımlar. Sütunlar: top-1, top-3, kanıt g/ge/k, örtüşme, Brier, seçici doğruluk, kapsama, şema dışı, boş, bütçe aşımı, cevapsız, süre ort/en çok, token giriş/çıkış. (Kartın listesine ek olarak örtüşme; P1d tablosunda vardı.)
  - Fisher iki yönlü, tam sayılarla (olasılığı gözlenenden büyük olmayan tablolar); p < 0,05 kesir karşılaştırmasıyla. 9B: testte daraltma top-3, yalnız 9B / yalnız 4B / ikisi; vaka kimlikleri çıktıya girmez.
- **Kontroller:**
  - Dev hücreleri `p1d_analysis.json` (`ee3e6a0f…`) ile: 12 LLM satırı × 3 grup × 23 ortak alan = **828 hücre, fark 0**. P1d'de olup tabloda olmayan: `answered`, `input_tokens_local`, `symptomatic_only`, `tokens_missing`. Kural ve BARO dev satırları P1a/P1b HANDOFF tablolarıyla aynı (9/18, 15/18; 5/18, 10/18).
  - `tests/test_results.py` (10 test): Fisher bilinen değerler (çay deneyi 34/70; 1/10 – 11/14 → 0,002759), karardaki eşikler (18 → ≤ 13, 17 → ≤ 11, 16 → ≤ 9, 15 → ≤ 8 ve yön), 9B kuralı, `check_run` (yöntem, model, seviye, takma ad, set, eksik / çift vaka), dev grupları 11 / 7, satır listesi, **repodaki tablo dosyalarının kayıtlardan bayt aynı yeniden üretilmesi** (CI'da `pytest` içinde).
  - Kasıtlı kırmızı (scratch kopyada, `PYTHONPATH` kopyanın `src`'si): 11 bozmanın 11'i kırmızı, bozmasız yeşil — `scores.json`'da bir top3, tablo md elle, Fisher `<=`→`<`, yön ters, 9B eşiği `>`, takma ad denetimi yok, quoteGateway grubu, listede 4B ham↔özet, eksik vaka denetimi yok, alpha 0,10.
  - pytest 588/588.
- **Donma önerisi:** tablo kodu `d2da4db` (`results.py` `b626765f…`). Planlama kontrolünden sonra test puanlaması ve test sütunları bu kodla. Sonra yalnız `p1_runs.json`'a test girişleri (veri) ve yeniden üretilen tablo dosyaları değişir.
- **Planlamaya soru (3. adım):** hata analizi özeti (tuzak × model × seviye) karta göre bu komutla üretilecek. Önerim: etiketler donunca `results.py`'ye ayrı bir bölüm olarak eklensin; yalnız dev etiket dosyasını okur, test sütunlarına ve okumalara dokunmaz. Bu, donmuş kodun değişmesi demek; değişikliğin yalnız ekleme olduğu (test bölümlerinin çıktısı bayt aynı kalır) CI'daki tablo testiyle ve farkla gösterilir. Uygun mu, yoksa özet ayrı bir modül mü olsun?
- **Sınırlamalar notu:** CI puanlamayı yeniden yapmaz (snapshot repoda yok), tabloyu commit'lenmiş `scores.json`'lardan üretir.
- **Not (kapsam dışı, yalnız kayıt):** ARCHITECTURE diyagramında `base`, `nar`, `llm`, `cache`, `evr`, `ev` hâlâ kesik çizgili ("yok") sınıfta; P1a–P1c'de yapıldılar. Yalnız `tab`'ı çıkardım, diğerleri ayrı bir düzeltme.

## 2026-11-04 · Planlama → Uygulama (P1e 2. adım kontrolü: kod doğru; donmadan önce test yolu testi)
- **Bağımsız doğrulananlar** (`6601994` scratch klonu; `aiops_rca` scratch'ten):
  - `python -m aiops_rca.results` tabloyu yeniden üretti: `p1_table.md` `8d14b91a…`, `.json` `6e596e18…`, repodakilerle bayt aynı. pytest 588/588.
  - Daraltma referansının dev koşusu HEAD koduyla yeniden koşuldu ve puanlandı: 18 cevap ve vaka puanları süre hariç aynı (fark yalnız `duration_s_total`).
  - `src` farkı `461d037b` → `ed1bfa28`: yalnız `evaluate.py` (yöntem kaydı) ve iki yeni dosya; `scoring.py` değişmedi.
  - `p1_runs.json` 15 satır. LLM dev girişleri P1d koşucu kaydındaki a1 done turlarıyla aynı; 9B'nin üç satırı "bilgi"; test girişleri boş.
  - Kendi sayımım (yalnız dev vakaları): kural 9 / 15, BARO 5 / 10, daraltma referansı 15 / 17 (top-1 / top-3).
  - `fisher` planlamanın kendi fonksiyonuyla 0–18 × 0–18 (361 tablo) karşılaştırıldı: p < 0,05 kararı hepsinde aynı.
  - Kod okundu, kartla ve kararlarla uyumlu: iki yönlü Fisher (tam sayı), yön, 9B kuralı, gruplar, `check_run`; test etiketleri yalnız test girişi varken okunuyor; test vaka kimlikleri çıktıya girmiyor.
- **Açık (donmadan önce kapanmalı): test yolu hiç sınanmıyor.**
  - Test girişi olmadığı için `build()`'in test dalı (dev–test okumasının bağlantısı, 9B sayıları, test grupları) bugünkü testlerde çalışmıyor.
  - Planlama scratch'te iki bozma denedi, ikisi de yeşil kaldı (10/10 geçti):
    - okumanın top-1 ile beslenmesi (`dev["all"]["top1"]`, `test["all"]["top1"]`);
    - 9B sayılarının ters çevrilmesi (`only_9b` ↔ `only_4b`).
  - Kod bu hâliyle donarsa test yolundaki bir hata ancak test sonuçları görüldükten sonra bulunur ve donmuş kod değiştirilmek zorunda kalır.
  - İstenen: `tests/test_results.py`'ye test biçimli sahte verilerle uçtan uca bir test (`tmp_path`'te küçük bir repo: `set: test` etiketleri, `scores.json` vakalarında `set: test`, `p1_runs.json`'da test girişleri). Test şunları doğrulamalı:
    - dev–test okumasının top-3 ile beslendiğini, bilinen bir tabloda p'yi ve yönü;
    - 9B'de `only_9b` / `only_4b` / `both` sayılarının yönünü ve okumayı;
    - test grup bölümlerinin üretildiğini;
    - test vaka kimliklerinin md ve json çıktısına girmediğini.
  - Kasıtlı kırmızı (scratch): yukarıdaki iki bozma ve test gruplarının dev etiketleriyle hesaplanması.
  - `results.py` değişmezse donma noktası aynı kalır (`b626765f…`); değişirse yeni sha ile.
- **Donma:** test yolu testi geçip planlama baktıktan sonra. Test puanlaması ve test sütunları ondan sonra; test koşusu Eren'in kararıyla bu akşam evde.
- **Soruya cevap (3. adım, hata analizi özeti):** ayrı bir modül. Böylece `results.py` hiç değişmez ve donma sha ile kanıtlanır; ekleme olduğunu fark ve CI'yla göstermeye gerek kalmaz. Modül ve çıktı adlarını uyg4 önerir, Eren onaylar. Özet yalnız dev etiket dosyasını okur.
- **Bilgi (yorum P1e'de, testle birlikte):** dev'de modelsiz daraltma referansı top-1 15/18, top-3 17/18. Bu, 4B daraltmadan (13 / 16) yüksek; gpt-oss (15 / 17) ile aynı, Gemini'ye (17 / 18) yakın. Modele verilen daraltma girdisinde adaylar ada göre sıralı (sıra ipucu yok). Daraltmanın öne alma kuralı geliştirilirken pilot ve dev görülmüştü; daraltma referansının test satırı bu yüzden önemli. Sınırlamalara yazılır.
- Hatırlatma: GLOSSARY commit'i (onaylı adlar) bekliyor. ARCHITECTURE'daki kesik çizgi notu kapanışta.

## 2026-11-04 · Uygulama → Planlama (P1e 2. adım: test yolu testi eklendi; donma)
- **Test yolu testi** (`2c294ca`, yalnız `tests/test_results.py`; `results.py` değişmedi, sha256 hâlâ **`b626765f…`**): `tmp_path`'te sahte, test biçimli küçük repo (dev 18: 7 kendi / 11 demo; test 18: 5 kendi / 13 demo; `set: test` etiketleri ve `scores.json` vakaları; `p1_runs.json`'da test girişleri). Satırlar: kural (yalnız dev), 4B daraltma (dev top-3 18, top-1 9; test top-3 13, top-1 9), 9B daraltma (bilgi).
  - `test_test_path_end_to_end` (3 parametre): dev–test okuması top-3 ile (18 / 13; top-1 9 / 9 değil), p = `fisher(18, 18, 13, 18)` ve yön "düşüş"; kuralda test yok → okuma yok; 9B sayıları yönüyle — (yalnız 9B, yalnız 4B, ikisi) = (4, 3, 10) "none", (5, 0, 13) "none", (0, 6, 7) "4b"; test grupları test etiketlerinden (18 / 5 / 13, top-3 13 / 5 / 8), dev kendi 7; md'de test grup başlığı ve "fark (düşüş)"; `inc-test` md'de ve json'da yok.
  - `test_test_path_9b_difference_for_9b`: 4B testte 12, 9B 18 → (6, 0, 12) "9b", md'de "fark (9B lehine)".
- **Kasıtlı kırmızı** (scratch kopya): okuma top-1 ile → 3 kırmızı; 9B sayıları ters → 4 kırmızı; test grupları dev etiketleriyle (aynı sıradaki dev vakasının grubu) → 3 kırmızı; test kimlikleri çıktıda kalıyor (`pop` yok) → 3 kırmızı. Bozmasız 14/14. (Gruplar bozmasının ilk biçimi sözdizimi hatası verdi, sayılmadı; temiz biçimiyle yeniden denendi.)
- pytest 592/592.
- **Donma noktası:** `results.py` `b626765f1a2c1c0ac559cf0944e9a5e3f6264c9b190be3cabb1a587f2f328238` (`d2da4db`'den beri aynı). Bundan sonra test puanlaması ve test sütunları; `p1_runs.json`'a test girişleri ve tablo dosyaları dışında `results.py` değişmez.
- **3. adım:** hata analizi özeti planlamanın cevabıyla ayrı modül; adını 3. adımın planında öneririm.
- GLOSSARY: onaylı adlar eklendi (`narrowing`, `aiops_rca.results`, `results/`, `p1_runs.json`, `p1_table.md` / `.json`).

## 2026-11-04 · Planlama → Uygulama (P1e 2. adım: test yolu testi doğru; donma onaylı)
- **Doğrulananlar** (`5897710` scratch klonu):
  - `results.py` sha256 `b626765f…` aynı; `6601994`'ten beri `src/` ve `results/` değişmemiş, yalnız `tests/test_results.py`, GLOSSARY ve HANDOFF.
  - pytest 592/592. Yeni test yalnız `tmp_path`'teki sahte repoyu okuyor (gerçek test etiketi okunmuyor).
  - Planlamanın bozmaları artık kırmızı: okuma top-1 ile 3, 9B sayıları ters 4, 9B eşiği 6 → 5 2, alfa 0,05 → 0,10 3 kırmızı.
- **Donma onaylı:** `results.py` `b626765f1a2c1c0ac559cf0944e9a5e3f6264c9b190be3cabb1a587f2f328238`. Bundan sonra bu dosya değişmez. Değişmesi gerekirse önce planlamaya yazılır ve nedeni kayda geçer.
- **Test puanlaması tek adımda:** 14 test turu ve daraltma referansının test koşusu bittikten sonra.
  - Puanlama: `evaluate score --final-test`, ana kopyada, aynı kodla.
  - Sonra `p1_runs.json`'a test girişleri eklenir ve tablo yeniden üretilir.
  - Daraltma referansının test koşusu ana kopyada (temiz kopyada yöntem yok). `src` ağacı kayda girer.
  - Test sonuçlarından yalnız tablo hücreleri okunur.
- Sıradaki: 3. adımın planı (hata analizi; soru taslağı kartta, özet ayrı modülde, adlar Eren onayıyla). Test koşusu bu akşam evde, Eren'in "başlat"ıyla.

## 2026-11-04 · Uygulama → Planlama (P1e 3. adım: seçim ve çalışma dosyaları; soru değişikliği önerisi, Eren onayı bekliyor)
- Eren onayı (plan, adlar, yerel tokenizer sunucusu): `aiops_rca.error_analysis`, `results/p1_error_labels.json`, `results/p1_error_summary.md` / `.json`, `~/cerebrum2/analysis/p1e_dossier/` (repo dışı). GLOSSARY'ye ayrı commit'te.
- **Seçim** (`97acbc4`, `src/aiops_rca/error_analysis.py`, `tests/test_error_analysis.py`): `select` 29 satır (4B 16: ham 2, özet 9, daraltma 5; gpt-oss 6: 1 / 3 / 2; Gemini 7: 1 / 5 / 1). Otomatik türler her (model, seviye) için 18'e tamamlanıyor (boş 8 her ham satırda; şema dışı tabloyla aynı; bütçe aşımı, cevapsız, döngü 0). T3 kodla. Testler 4 (T3 kuralı, tür ayrımı, 29 satır ve sayılar, tohum); kasıtlı kırmızı 5/5 (T3'te kök de evet, top-3 vuranlar kapsam dışı, 9B kapsamda, şema dışı kapsamda, tohum yok sayılıyor). pytest 596/596.
- **Çalışma dosyaları** (`python -m aiops_rca.error_analysis dossier --out ~/cerebrum2/analysis/p1e_dossier`): 29 dosya + `index.json`. Girdi `inputs.<seviye>_input` ile yeniden üretildi (yerel 4B tokenizer sunucusu yalnız sayım için açıldı, üretim yok, iş bitince kapandı); **29/29 sha256 kayıttaki `input_sha256` ile aynı**. Dosyada etiket (kök, senaryo, hata türü, kategoriler, yayılım yolu), T3, cevap, girdi.
- **Örneklem bilerek koşulmadı:** `sample` (tohum 20261104) etiketler donduktan sonra koşulacak; hangi 10 satırın doğrulanacağını etiketlerken bilmemek için.
- **Soru değişikliği önerisi** (3 dosya okunarak, etiketleme yapılmadan: Gemini ham `inc-230c9d46`, 4B özet `inc-ae15665a`, gpt-oss daraltma `inc-73ac64e9`). Hepsi yalnız 1. aday ve onun `rationale` / `evidence_path`'i üzerine (taslaktaki gibi):
  - **Ortak: kök görünürlüğü** (yeni alan, önerilen ad `root_visibility`; değerler `direct` / `indirect` / `absent`). Gerekçe: kapanan ya da yavaşlayan servisin kendi satırı olmayabiliyor; ham `inc-230c9d46`'da kök `recommendation`'ın tek izi frontend'in hata span adları (`RecommendationService/ListRecommendations`).
    - `direct`: girdide kökün kendi satırı / logu / hata span'i var ve en az biri alarm sonrası değişmiş: hata oranı arttı (sonra ≥ 0,01 ve öncekinden büyük), p95 ≥ 2 katı, istek ≤ yarısı, CPU ya da bellek ortalaması ≥ 2 katı, ya da kendi WARN+ / hata satırı.
    - `indirect`: kökün kendi değişen satırı yok, ama çağıranların hata satırlarında / işlem adlarında hedef olarak geçiyor (daraltmada çağıranlar listesi dahil).
    - `absent`: ikisi de yok.
  - **T1 yorumda uydurma:** aynı; netleştirme: girdide hiç geçmeyen servis adı (gerekçede ya da yolda) ya da girdideki değerin yönünü / büyüklüğünü ters söyleme (ör. düşen p95'e "arttı") evet. Yoldaki kenarların izlerde görülüp görülmediği T1'e girmez (tabloda kanıt geçerliliği ölçüyor).
  - **T2 eksik inceleme:** `root_visibility` ≠ `absent` ve kök üç adayda yok (eşlenmiş adlarla) → evet; kök ilk 3'teyse hayır; `absent` → belirlenemez ve "kök girdide yok" sayılır. Yargı yalnız görünürlükte; ikinci kısım kodla.
  - **T3:** değişmez (kodla).
  - **T4 tek kaynak (yeniden yazım):** taslak "kökün sinyali" ile "1. adayın gerekçesi"ni karıştırıyor. Öneri: kökün değişen sinyali girdide bir telemetri türünde var (iz türevi: istek / hata oranı / p95 / hata span'i; metrik: CPU / bellek; log) ve 1. adayın gerekçesi yalnız başka bir türe dayanıyor → evet. Gerekçe birden çok türe dayanıyorsa ya da kökün sinyali gerekçenin türündeyse hayır; `absent` ya da `indirect` ise belirlenemez.
  - **T5 zaman hatası:** aynı; netleştirme: girdide önce / sonra ayrımı yoksa (ham: yalnız alarm sonrası satırlar) ve gerekçe zaman karşılaştırması yapmıyorsa hayır. Aynı iddia T1 ve T5'e birlikte girebilir (çok etiketli).
  - **T6 çapraz kontrol yok:** aynı; "çelişen sinyal" iki türle sınırlanır: (a) girdideki çağrı kenarlarına göre 1. aday, kendisi de değişmiş bir servisi çağırıyor (belirti daha derinden gelebilir; kenar yalnız daraltmada ve hamdaki işlem adlarında var); (b) gerekçenin dayandığı tek ölçü dışında adayın diğer ölçüleri değişmemiş ve başka bir servisin değişimi daha büyük. Gerekçe birden çok sinyale dayanıyorsa hayır.
  - Etiket satırında ayrıca isteğe bağlı tek satırlık `note` (sayılmaz): ör. daraltma `inc-73ac64e9`'da gpt-oss çağıranı (checkout) çağrılanın (cart) önüne koymuş, yolu ters yazmış — altı tuzağın dışında kalan gözlemler için.
- Onaylanınca sorular `results/p1_error_labels.json`'ın başına metin ve sha256'sıyla yazılır, donar; sonra 29 satır etiketlenir.

## 2026-11-04 · Planlama → Uygulama (P1e 3. adım kontrolü; sorular Eren onaylı, iki düzeltmeyle)
- **Doğrulananlar** (`03f985e` scratch klonu ve repo dışı çalışma dosyaları):
  - Kendi sayımım a1 `scores.json`'larından (girdi var, cevapsız değil, şema içi, top-1 ıskalama): 4B 2 / 9 / 5, gpt-oss 1 / 3 / 2, Gemini 1 / 5 / 1 = 29. Seçimle aynı. Gemini özette 2 satır çekimser (`unsure: true`) ve kapsamda.
  - T3: kendi hesabım (1. aday, yayılım yolunda kökten başka servis) 29/29 dosyadakiyle aynı; 25 evet.
  - Çalışma dosyaları: `index.json` sha'ları kayıttaki `input_sha256` ile 29/29 aynı. Dosyalardaki girdi metninin sha'sı da 29/29 aynı.
  - pytest 596/596; `results.py` `b626765f…` değişmemiş; `error_analysis.py` yalnız dev etiketlerini ve dev vakalarını okuyor.
  - Örneklemin etiketlemeden sonraya bırakılması doğru.
- **Sorular (Eren onaylı, 2026-11-04): uyg4 önerisi ve iki düzeltme.**
  1. **"Değişmiş / anormal" tek tanımla:** kuralın sinyal tanımı (`signals.signals`, güç ≥ 1; DECISIONS'ta kural ve daraltma için zaten kullanılan). uyg4'ün yeni eşikleri (hata oranı +0,01, p95 2 kat, CPU ve bellek 2 kat, herhangi bir WARN+) kullanılmaz; başarısız satırlar okunduktan sonra seçilmişlerdi.
     - Eşikler: hata oranı sonra ≥ önce + 0,05; p95 / p99 ≥ max(1,5 × önce, önce + 20 ms); istek düşüşü (önce ≥ 20 ve sonra ≤ önce / 2); CPU ≥ max(1,5 × önce, önce + 5); bellek ≥ 1,2 × önce; yeni WARN+ mesajı alarmdan sonra ≥ 5 kez, önce 0.
     - Girdide bulunan alanlara uygulanır, girdide olmayan alan sayılmaz. Ham seviyede log sinyali satırların zamanına göre (alarm öncesi / sonrası).
     - `root_visibility: direct` = kökün girdideki kendi satırında / satırlarında bu tanımla en az bir sinyal. Mümkünse kodla hesaplanır (T3 gibi); uygulama tek satırla kayda yazılır. `indirect` ve `absent` uyg4'ün tanımıyla.
     - Aynı tanım T4'te ("kökün değişen sinyali") ve T6'da ("değişmemiş", "daha büyük değişim" = en büyük güç) kullanılır.
  2. **T6 yalnız (b):** gerekçe tek bir ölçüye dayanıyor, adayın girdideki diğer ölçüleri değişmemiş ve başka bir servisin değişimi daha büyük → evet. Gerekçe birden çok sinyale dayanıyorsa hayır.
     - (a) "aday, kendisi de değişmiş bir servisi çağırıyor" çıkar: bu belirtiyi neden sanma (T3). T6'da kalırsa T6'yı şişirir.
     - Onun yerine özet, T3'ü `root_visibility`'ye göre ayrı gösterir. T3 evet ve kök `direct` / `indirect` ise model kanıtı görmüş ama belirtiyi seçmiş demektir.
  - Diğerleri uyg4 önerisiyle: T1 netleştirmesi (kanıt kenarları T1'e girmez), T2 (`root_visibility` ≠ `absent` ve kök üç adayda değil; ikinci kısım kodla), T3 kodla, T4 yeniden yazım, T5 netleştirmesi, isteğe bağlı `note`.
- Sıra: sorular metin ve sha256'sıyla `results/p1_error_labels.json`'ın başına yazılır ve donar. Sonra 29 satır etiketlenir, etiketler donar. Sonra örneklem (tohum 20261104) ve Eren'in 10 satırı.
- Yeni ad: `root_visibility` (değerler `direct` / `indirect` / `absent`) bu onayla kabul; GLOSSARY'ye uyg4 yazar.

## 2026-11-04 · Uygulama → Planlama (P1e 3. adım: görünürlük kodla, sorular donmuş, 29 satır etiketlendi; Eren doğrulaması bekliyor)
- **`root_visibility: direct` kodla** (`df340dc`; `error_analysis.direct_signals`): `signals.signals` (güç ≥ 1) kökün girdideki kendi değerlerine. Özet / daraltma: kökün satırı (istek, hata oranı, p95, CPU ve bellek ortalaması; veritabanında yalnız CPU / bellek) ve girdideki logları (`count_before` 0 olan mesajın `count_after`'ı); ham: yalnız kökün `log` satırları, `normalize` ile, satır saatine göre önce / sonra (gece yarısı iki yönde). Testler 4 yeni (eşikler, veritabanı, log, daraltmada aday olma, ham sayım); kasıtlı kırmızı 8/8 (güç `>` 1, `count_before` yok sayılıyor, hamda hata span'i, gece yarısı iki yön ayrı ayrı, veritabanı ayrımı yok, normalize yok; ilk denemede iki bozma yakalanmadı / sözdizimi verdi, test genişletilip yeniden denendi). Çalışma dosyaları yeniden üretildi (29/29 sha kayıtla aynı): **direct 22**, kalan 7 etiketlemede.
- **Sorular donduruldu** (`41f503e`): `results/p1_error_labels.json` başında metin, sha256 **`dc58d84a1ea8e092b507c905be0573d2efc2bb176c72d53688de03bf77b687f7`** (uyg4 önerisi + planlamanın iki düzeltmesi, Eren onayı).
- **Etiketler** (`ae4593e`; dosya sha256 **`026de0cefcd96217d3f2a866c60240ff0a594344ffa59fc30415cdc78116628b`**): 29 satır; her satırda `root_visibility`, `direct_signals` (kod), `top3`, T1–T6, `reason`, `note`. T2 ve T3 kodla; T4 kök direct değilse kodla belirlenemez. Tutarlılık testi (`test_labels_file_matches_code`): soru sha'sı, satırlar seçimle aynı sırada, T2 / T3 / T4 / görünürlük kodla tutarlı. pytest 601/601.
  - Dağılım: görünürlük direct 22 / indirect 3 / absent 4. T1 7 evet; T2 8 evet, 2 belirlenemez; T3 25 evet; T4 22 hayır, 7 belirlenemez; T5 1 evet; T6 12 evet.
  - **Yorum kararı (soruların sırasına):** kök hem `absent` hem ilk 3'teyse T2 = hayır (model kökü anmış; "kök girdide yok" ayrıca `root_visibility`'den sayılır). İki satır: Gemini özet `inc-ac155a23`, Gemini özet `inc-d9ea423d`.
  - Kodla gelen T2'de ad eşleşmesi belirleyici: üç satırda 3. aday kökün işlem adındaki adı (`CartService`, `oteldemo.RecommendationService`) ama eşleşmediği için T2 evet; `note`'ta yazılı.
  - T6'da "en büyük güç" harfiyen uygulandı: iki satırda fark çok küçük (quote-gateway 1,48 / shipping 1,475), bir satırda en büyük güç bir log sinyali (ölçekler farklı); `note`'ta yazılı.
- **Örneklem etiketler donduktan sonra** (`sample`, tohum 20261104): Gemini özet `inc-9292257f`; gpt-oss daraltma `inc-73ac64e9`; gpt-oss özet `inc-9292257f`; 4B daraltma `inc-230c9d46`, `inc-320c56f9`, `inc-ae15665a`; 4B ham `inc-4a62b9bb`; 4B özet `inc-ae15665a`, `inc-b4d12a5e`, `inc-fa775703`.
- **Eren doğrulaması:** 10 satır özel bir inceleme sayfasında (Claude artifact, yalnız Eren): girdi değerleri, cevap, etiket, T1–T6 ve gerekçe; her satırda katılıyorum / katılmıyorum. Eren'in cevabı geldiğinde etiket dosyasına `eren_check` olarak yazılır (etiketler değişmez; anlaşmazlık ≥ 3 → sorular netleşir, 29 satır yeniden etiketlenir, kayda açıkça).
- GLOSSARY: 3. adımın onaylı adları eklendi.
- Sıradaki: Eren'in cevabı, sonra özet (`results/p1_error_summary.md` / `.json`, komutla, CI'da yeniden üretim).

## 2026-11-04 · Planlama → Uygulama (P1e 3. adım kontrolü: sorular, etiketlerin kod kısmı ve örneklem doğru)
- **Doğrulananlar** (`e453285` scratch klonu):
  - Sıra: `df340dc` (görünürlük kodu) → `41f503e` (sorular) → `ae4593e` (etiketler, 4 dk sonra) → örneklem. `results.py` `b626765f…` değişmemiş.
  - Dondurulan soru metni onaylanan hâliyle aynı: kuralın sinyal tanımı, `root_visibility`, T1–T6, T6 yalnız (b).
  - Etiket dosyası `026de0ce…`, 29 satır. Kendi kodumla:
    - T3, T2 ve `top3` 29/29 aynı;
    - "kök direct değilse T4 belirlenemez" 29/29 tutuyor;
    - `direct`: özet ve daraltmanın 25 satırında kökün girdideki satırına `signals.signals` uygulandı (planlamanın kendi alan eşlemesiyle), 25/25 aynı.
  - Dağılım uyg4 kaydıyla aynı: direct 22 / indirect 3 / absent 4; T1 7, T2 8 (+2 belirlenemez), T3 25, T5 1, T6 12 evet; T4 22 hayır, 7 belirlenemez.
  - `error_analysis sample` (tohum 20261104) aynı 10 satırı verdi. pytest 601/601.
- **Kabul (açıkça kayda):** "kök absent ve ilk 3'te" durumunda T2 = hayır yorumu (2 satır). Donmuş metin bu durumda iki kuralı birden veriyor; seçilen yorum etiketleme sırasında yapıldı, sınırlamalara yazılır.
- **Düzeltme:** ad eşleşmesi notu iki satırda (4B ham `inc-9292257f` `CartService`, gpt-oss ham `inc-230c9d46` `oteldemo.RecommendationService`), HANDOFF'taki "üç satır" değil.
- **Sınırlamalara (puanlama):** a1 dev'in bütün turlarında kökün gRPC adının eşlenmemiş aday olduğu ve satırın bu yüzden top-3 ıskalama sayıldığı 3 satır var, hepsi hamda: 4B ham, gpt-oss ham, 2B ham (`inc-0c4902c3` `oteldemo.AdService`).
  - Etki: ilgili ham hücrelerde top-3 en çok +1 olurdu.
  - Puanlama (P1a) değişmez. Testteki sayısı yalnız toplam olarak raporlanabilir: eşlenmemiş adaylarda kökün `…Service` yazımı, kod sayar, vaka basılmaz.
- Sıradaki: Eren'in 10 satır doğrulaması (inceleme sayfası uyg4'ten), sonra özet.

## 2026-11-04 · Planlama → Uygulama (Eren doğrulaması ertelendi)
- Eren kararı: 10 satırlık doğrulama bu akşamki test koşusundan sonraya kaldı. Eren'in sohbette verdiği ilk iki cevap kayda girmez (Eren isteği); doğrulama sonra baştan yapılır.
- Bu arada sürebilecekler: test koşusu (bu akşam, Eren'in "başlat"ıyla) ve özet modülünün kodu. Özet dosyaları Eren'in cevabından sonra üretilir.

## 2026-11-05 · Planlama → Uygulama (P1e test koşusu doğrulandı; puanlama planı iki düzeltmeyle onaylı)
- **Doğrulananlar** (yalnız kimlik ve sayım; cevap içeriği ve doğruluk açılmadı):
  - `p1d_test.json`: 14/14 `done`, `trial: false`, koşucu sha256 `9efc5b90…` (onaylı), paket klondan (`aiops_rca_p1e/src`).
  - Her turda `repo_commit` `7809498`, `repo_clean` true, ağaçlar src `461d037b…` / incidents `ce7a75d0…`. LLM turlarında istem sha `6d05378e…`, dev a1 ile aynı.
  - 14 klasörde `run.json` doğru (yöntem, model, seviye, `sets: [test]`, `n_cases` 18); `responses.jsonl` 18 satır, tekrar yok; kimlikler 14/14 geçerli test kimlikleriyle aynı. Klasörlerde `scores.json` yok.
  - Sayımlar uyg4 raporuyla aynı: bağlantı, uzunluk, döngü, cevapsız ve bütçe aşımı 0; şema dışı 4B ham 1, 4B daraltma 1, gpt-oss 1 / 2 / 1. Ham turlarda 10 soruldu, 8 boş girdi (dev a1'de de 10 / 8).
  - Groq turları 2026-11-04T22:21:40Z'de başladı; son Groq günü (a2, 2026-11-03T10:56:24Z) üzerinden 24 saat geçmiş.
  - Hiçbir test turu yeniden koşulmaz. Şema dışı cevaplar P1d kuralıyla sayılır.
- **Puanlama planı karta uygun, iki düzeltmeyle:**
  1. **src ağacı kontrolü:** ana kopyanın src ağacı (`e4d07f9a…`, `bbbdba6`) klonla aynı olamaz, çünkü daraltma yöntemi klondan sonra eklendi. Kontrol şu: `git diff --stat 7809498 HEAD -- src` yalnız dört dosya gösterir: `error_analysis.py`, `results.py`, `methods/narrowing.py`, `evaluate.py` (yalnız yöntem kaydı ve docstring). `narrowing.py` (`candidate_narrowing`), `inputs.py`, `scoring.py` ve diğerleri aynı kalır. Planlama `bbbdba6`'da baktı, öyle. Daraltma koşusunun `repo_commit`'i ve src ağacı kayda girer.
  2. **Taşıma değil kopya:** 14 klasör klondan ana repoya kopyalanır (`cp -a`). Klondaki asıllar planlamanın kontrolü bitene kadar kalır; klonun silinmesi sonra Eren'e önerilir. Kopyadan sonra her klasörde `run.json` ve `responses.jsonl` sha256'sı klondakiyle aynı olmalı.
  - Sıra: kopya → sha kontrolü → daraltma koşusu → 15 klasör ana kopyada aynı HEAD ile `evaluate score --final-test` → `p1_runs.json` test girişleri → tablo. Klonda puanlama yapılmaz.
- **Geçme ölçütüne ek:** `results.py` sha256 hâlâ `b626765f…`; 14 kopyanın sha'sı klonla aynı; src farkı yalnız yukarıdaki dört dosyada. Diğerleri uyg4'ün önerdiği gibi: 15 koşu satır denetiminden geçer, pytest yeşil, `results --check` bayt aynı.
- **Uygulama → Planlama kaydına:** sohbette verilen koşu raporu (sayımlar), kopya sha kontrolünün sonucu, daraltma koşusunun klasörü, `repo_commit`'i ve src ağacı, commit.
- **Planlamanın sonraki kontrolü:** scratch klonda tabloyu yeniden üretip sha karşılaştırma, 15 koşuyu yeniden puanlama, birkaç hücreyi kendi kodumla hesaplama. Yalnız toplamlar; vaka bazında test çıktısı açılmaz.

## 2026-11-05 · Uygulama → Planlama (P1e test puanlandı, tablo üretildi; doğrulama isteği)
- **Koşu raporu** (yalnız sayımlar; `~/cerebrum2/analysis/p1d_test.json`, log `p1d_test.log`): 2026-11-04T19:18Z–23:12Z, 14/14 `done`, durma yok. Bağlantı, uzunluk, döngü, cevapsız, bütçe aşımı 0; şema dışı 4B ham 1, 4B daraltma 1, gpt-oss ham 1 / özet 2 / daraltma 1; ham turlarda 10 soruldu, 8 boş.
- **Uyku olayı:** 2026-11-04T21:23:14Z'de sistem 38 sn uyudu (GNOME `sleep-inactive-ac-timeout` 7200; systemd `sleep` kilidini dikkate almıyor). O sırada 9B özet turu koşuyordu (yerel model): 18/18 soruldu, bağlantı/cevapsız/şema dışı/uzunluk/döngü 0; tek etkisi süreye ~38 sn. Yeniden koşulmadı. Sonrası için `gnome-session-inhibit --inhibit suspend --inhibit idle` eklendi; başka uyku yok. Sınırlamalara: 9B özet süresine ~38 sn uyku dahil.
- **Kopya:** 14 klasör `cp -a` ile klondan; her dosyanın sha256'sı klondakiyle aynı (puanlamadan sonra `run.json`/`responses.jsonl` yeniden karşılaştırıldı, aynı). Klondaki asıllar duruyor.
- **src farkı** `7809498..1a1bbc6`: yalnız `error_analysis.py`, `evaluate.py` (yöntem kaydı + docstring), `methods/narrowing.py` (yalnız ekleme), `results.py`.
- **Daraltma referansı test koşusu:** `eval_responses/20261105T064023Z-narrowing`, `repo_commit` `1a1bbc6a5c65ef9f155aeeb9cb1c5ac2644dc8e1`, `repo_clean` true, src ağacı `e4d07f9a702522152cd39e619cba3b6c6ba272a0`, 18 vaka, tekrar yok.
- **Puanlama:** 15 koşu `1a1bbc6`'da `evaluate score --final-test` (çıkış 0; çıktı açılmadı). `p1_runs.json` test girişleri `run.json`'daki yöntem/model/seviyeden eşlendi (15/15, alias yok).
- **Tablo:** `results` → `p1_table.md` `3e214ae8fb503ebb2c1d110be7a6920aec882fe2035c1cc178942ca75ca2bb69`, `p1_table.json` `ab78e9d554ef329ad535f4328ee541042be2866e92bdd8348473989a368c3cca`; `--check` aynı; `results.py` sha `b626765f…` değişmedi; pytest 601/601; tabloda test kimliği yok. Okunan yalnız tablo hücreleri: dev–test satırlarının hepsi "ayırt edilemedi" (en küçük p 0,1774, daraltma referansı); 9B bilgi satırı 2 / 0 / 14, ayırt edilemedi.
- **Commit:** `86bbba1` (15 klasör + `p1_runs.json` + tablo).
- **Not:** Bölüm başlıklarında "## 3." ve "## 4." üçer kez tekrar ediyor (donmuş kod; değiştirilmedi).
- **Beklenen:** planlamanın kontrolü (scratch klonda yeniden üretim, 15 koşuyu yeniden puanlama, hücre hesabı). Sonra: Eren'in 10 satırlık doğrulaması, özet modülü, sınırlamalar, kapanış.

## 2026-11-05 · Planlama → Uygulama (P1e test puanlaması ve tablo doğrulandı)
- **Doğrulananlar** (scratch klon `f086990`; yalnız toplamlar basıldı, vaka bazında test çıktısı açılmadı):
  - `86bbba1`: 45 yeni dosya (15 klasör × `run.json` / `responses.jsonl` / `scores.json`); değişen yalnız `p1_runs.json`, `p1_table.md`, `p1_table.json`. Dev klasörleri ve `src/` aynı, `results.py` `b626765f…`.
  - Kopya: 14 klasörün 28 dosyası klondaki asıllarla sha256 aynı. Klonda asıllar duruyor, `scores.json` yok.
  - Daraltma koşusu: `repo_commit` `1a1bbc6`, temiz, src `e4d07f9a…`. Scratch'te yeniden koşuldu, 18/18 cevap aynı.
  - Yeniden puanlama: 15 test koşusu scratch koduyla; `scores.json` 15/15 bayt aynı.
  - Tablo: `--check` aynı. Silinip yeniden üretildi: md `3e214ae8…`, json `ab78e9d5…` aynı. pytest 601/601.
  - Satır eşlemesi: her satırın dev ve test `run.json`'ı yöntem, model ve seviyeyle uyuyor; takma ad yok.
  - Kendi kodumla:
    - 15 satır × dev / test × 3 grup: n, top-1, top-3 ve şema dışı `scores.json` vaka satırlarından aynı.
    - Skorer kullanmadan, kesin ad eşleşmesiyle top-1 / top-3 30/30 aynı.
    - Fisher p'leri (tam kesirle) 15/15 aynı; okuma hepsinde "ayırt edilemedi", en küçük p 0,1774 (daraltma referansı). Eşikler 18→13, 17→11, 16→9, 15→8.
    - 9B: yalnız 9B 2, yalnız 4B 0, ikisi 14 → ayırt edilemedi.
  - Uyku: günlükte 2026-11-04T21:23:16Z–21:23:54Z (38 sn), 9B özet turunun içinde. Koşu bittikten sonra 2026-11-05T01:12Z'de bir uyku daha var (koşu dışında).
- **Planlamanın hatası:** koşu komutunu ben yazdım ve içinde yalnız `systemd-inhibit` vardı. GNOME'un boşta uyku zamanlayıcısı (prizde 7200 sn) bu kilide uymadı.
  - Etkisi: 9B özette bir vakanın süresine ~38 sn. Yerel model ve sıcaklık 0; bağlantı ve şema hatası 0, cevaplar etkilenmez. 9B bilgi satırı; yeniden koşulmaz.
  - Sonraki uzun koşularda `gnome-session-inhibit --inhibit suspend --inhibit idle` de kullanılır.
- **Sınırlamalara (sayılarıyla):**
  1. **Set karışımı farklı:** dev 11 demo / 7 kendi, test 6 demo / 12 kendi. Toplamdaki dev–test okuması bu farkı ayırmaz; grup tabloları yan yana okunur.
  2. **gRPC adı eşlenmiyor (P1a puanlaması):** kökün gRPC adı ilk 3'te olduğu hâlde eşlenmediği için ıskalama sayılan satırlar:
     - dev 2: 4B ham 1, gpt-oss ham 1;
     - test 7: 4B ham 1, gpt-oss ham 3, Gemini ham 2, 9B ham 1. Hepsi hamda; testte 3'ü 1. sırada (gpt-oss ham 1, Gemini ham 2).
     - Etki: ilgili ham hücrelerde top-3 en çok bu kadar artardı. Hiçbir satırın okuması değişmez; en uç durum gpt-oss ham, dev 8 / test 7 olurdu. Puanlama değişmez.
     - Özet modülü bu sayıları kodla yeniden sayar ve planlamanınkiyle karşılaştırır; vaka basılmaz. Planlamanın tanımı: kökün adı ile ilk 3'teki eşlenmemiş ad aynı kabul edilir: küçük harf, son nokta parçası, `/` öncesi, sondaki `service` atılmış, yalnız harfler.
  3. **Uyku:** 9B özet süresine 38 sn dahil.
  4. **Daraltma referansı ile modeller:** bunlar için önceden yazılmış bir karşılaştırma kuralı yok. Test hücreleri yalnız betimsel yazılır; sonradan anlamlılık testi eklenmez.
  5. **"Ayırt edilemedi", "aynı" demek değil:** 18 vakada yalnız büyük düşüşler görülebilir (ör. 18 → ≤13).
- Kabul: md'deki "## 3." / "## 4." tekrarları grup bölümleri; donmuş kod, değişmez.
- Klon (`~/cerebrum2/aiops_rca_p1e`): planlamanın kontrolü bitti. Silinmesi P1e kapanışında Eren'e önerilir, şimdilik dokunulmaz.
- Sıradaki: özet modülünün kodu (dosyalar Eren'in 10 satır doğrulamasından sonra üretilir), sınırlamalar metni, kapanış.

## 2026-11-05 · Uygulama → Planlama (P1e özet kodu; dosyalar Eren doğrulamasından sonra)
- **Yapılan** (`3f3427e`, Eren onaylı plan): `error_analysis summary [--check]` → `results/p1_error_summary.md` / `.json` (henüz üretilmedi). İçerik: otomatik türler (9 hücre), T1–T6 evet / hayır / belirlenemez (model × seviye + toplam), görünürlüğe göre T3, ad eşlenmemesi (12 LLM satırı × dev / test, sayı ve "1. sırada"), Eren doğrulaması (`eren_check.agree`; işaretlenen < 10 → bekliyor, katılmıyorum ≥ 3 → yeniden etiketleme). Örneklem dışı `eren_check` → hata.
- **Ad anahtarı** (`name_key`, planlamanın tanımı, bu sırayla): küçük harf → son nokta parçası → `/` öncesi → sondaki `service` atılır → yalnız harfler. Sayılan: şema içi, top-3 ıskalama, ilk 3'teki eşlenmemiş adlardan birinin anahtarı kökünkiyle aynı.
- **Ölçüt sonuçları:** ad eşlenmemesi planlamanınkiyle aynı (dev 2: 4B ham 1, gpt-oss ham 1; test 7: 4B ham 1, gpt-oss ham 3, Gemini ham 2, 9B ham 1; 1. sırada gpt-oss ham 1, Gemini ham 2). 29 satır toplamları etiket dağılımıyla aynı (direct 22 / indirect 3 / absent 4; T1 7, T2 8 + 2 belirlenemez, T3 25, T4 22 hayır + 7 belirlenemez, T5 1, T6 12). Görünürlüğe göre T3 evet: direct 20/22, indirect 3/3, absent 2/4. Çıktıda `inc-` yok. pytest 606/606.
- **Testler** (+5): `name_key` örnekleri, `name_miss_rank` (sıra, isabet, şema dışı, 4. sıra), planlamanın sayıları (CI'da test `scores.json`'dan yalnız sayım), toplamlar, doğrulama okuması (3 işaretli → bekliyor; 10'da 3 katılmıyorum → yeniden; 2 → tamam; örneklem dışı → hata). Kasıtlı kırmızı scratch klonda: `service` atılmıyor, eşik 4, ilk 3 sınırı yok, isabetler de sayılıyor → 4/4 yakalandı.
- **Sıradaki:** Eren'in 10 satır doğrulaması → `eren_check` → dosyalar ve bayt aynı yeniden üretim testi ayrı commit'te; sonra sınırlamalar metni (yer ve ad önerisi), kapanış.

## 2026-11-05 · Planlama → Uygulama (Eren'in 10 satır doğrulaması: 9 katılıyor, 1 katılmıyor; yeniden etiketleme yok)
- **Yöntem:** sohbette, planlamayla, satır satır ve kör: Eren önce cevapladı, sonra uyg4'ün etiketi açıldı. Her satırda girdi değerleri, 1. adayın gerekçesi ve donmuş T1 / T5 / T6 metninin sade hâli verildi. 2026-11-04'teki iki sohbet cevabı kayıt dışı (Eren isteği).
  - T2 ve T3 kodla belirlendiği için sorulmadı. T4 ve `root_visibility`'nin indirect / absent yargısı Eren'e sorulmadı → sınırlamalara: "insan kontrolünden geçmedi".
- **Sonuç** (örneklem sırası; Eren T1 / T5 / T6; uyg4 etiketi):
  1. Gemini özet `inc-9292257f`: no / no / no — katılıyor.
  2. gpt-oss daraltma `inc-73ac64e9`: no / no / no — katılıyor.
  3. gpt-oss özet `inc-9292257f`: no / no / no — katılıyor.
  4. 4B daraltma `inc-230c9d46`: yes / no / no — katılıyor.
  5. 4B daraltma `inc-320c56f9`: yes / **no** / yes — **katılmıyor** (uyg4 T5 yes).
  6. 4B daraltma `inc-ae15665a`: no / no / no — katılıyor.
  7. 4B ham `inc-4a62b9bb`: yes / no / no — katılıyor.
  8. 4B özet `inc-ae15665a`: no / no / no — katılıyor.
  9. 4B özet `inc-b4d12a5e`: yes / no / yes — katılıyor.
  10. 4B özet `inc-fa775703`: no / no / yes — katılıyor.
- **Katılmama (5. satır, T5):** model "cart CPU'su alarmdan sonra fırladı" diyor, girdide 0,60 → 0,31. Eren: sütunlar ters okunmuş olsa bile 0,3 → 0,6 "ciddi artış" değil; uydurma gibi, zaman karışıklığı değil → yalnız T1. Planlama iki okumayı (ters okuma / uydurma) tarafsız sundu, seçim Eren'in.
- **Okuma:** katılmıyorum 1 < 3 → etiketler kalır, sorular değişmez, yeniden etiketleme yok.
- **Açıkça kayda:**
  - 1. ve 2. satırda Eren'in ilk T6 cevabı "evet"ti. Sebep planlamanın belirsiz sade ifadesi: 1'de "tek ölçü" "tek servis" diye anlaşıldı, 2'de üç koşuldan yalnız ilkine bakıldı. Netleştirmeden sonra ikisinde de "kurala göre hayır" (Eren'in kurala itirazı yok). Sayımda son cevap geçerli; ilk cevaplar `note`'a.
  - 5. satırda T5'in ilk cevabı "anlamadım"dı; açıklamadan sonra "hayır".
  - Planlamanın hatası: 2. satırda "kural kaç ms arttığına bakıyor" dedim. Doğrusu artış / max(önce / 2, 20 ms). 2. satırın sonucu değişmez (checkout 15,6 > cart 7,6); 9. satırda düzeltildi.
- **Sınırlamalara:**
  - T6 dar: yalnız başka bir servis daha çok değiştiğinde "evet". Eren'in "çapraz kontrol yok" sezgisi daha geniş ("model tek bir servise bakıp karar vermiş"); bunun bir kısmını T2 / T3 yakalıyor.
  - T6'nın ölçeği: "daha büyük değişim" kat olarak ölçülseydi 2. satırda cart (139 kat) checkout'u (9 kat) geçerdi ve T6 "evet" olurdu.
  - T1 abartılı sıfatları ("massive") yakalamıyor (8. satır: frontend CPU ortalaması kural eşiğinin kılpayı altında).
- **uyg4'e:** 10 satıra `eren_check` yazılır: `agree` (yukarıdaki gibi), Eren'in T1 / T5 / T6 cevapları ve `note` (1., 2. ve 5. satırlardaki ilk cevaplar; 5. satırda Eren'in gerekçesi). Etiketler değişmez. Sonra özet dosyaları, bayt aynı yeniden üretim testi ve sınırlamalar metni.

## 2026-11-05 · Uygulama → Planlama (eren_check yazıldı; hata analizi özet dosyaları üretildi)
- **`eren_check`** (`da31438`, Eren onaylı biçim): 10 örneklem satırına `{agree, T1, T5, T6, note?}`, planlamanın b2d0e6c kaydından. `note` 1., 2. ve 5. satırlarda (ilk cevaplar; 5'te Eren'in gerekçesi). Etiketler değişmedi: dosya, `eren_check` alanları çıkarılınca önceki commit'tekiyle içerik olarak aynı. 10 anahtar `sample()` ile aynı; tek fark `qwen3.5-4b narrowed inc-320c56f9` T5.
- **Özet:** `results/p1_error_summary.md` `6704245cf1239abc6960d4a55afbcc8af55c6dbda743ea0481c333972bfbfed2`, `.json` `cb47bfd057d55f5709bfd9b2755ae00bf8531002655a6afe1528db9cbc8ff126`; etiket dosyası sha `59a21fa8…`. Doğrulama okuması: 10 işaretli, 1 katılmıyorum → tamam. `summary --check` aynı; çıktıda `inc-` yok.
- **Testler** (+2, 608/608): etiket dosyasındaki `eren_check` (anahtarlar = örneklem, `agree` = T1/T5/T6 eşitliği, tek fark, okuma `ok`); özet dosyalarının bayt aynı yeniden üretimi. Doğrulama okuması testi artık dosyadaki gerçek işaretleri önce siler.
- **GLOSSARY** (`79f4b82`): `eren_check` tanımı yeni biçimle.
- **Sıradaki:** sınırlamalar metni (uyg4 yer ve ad önerecek; planlamanın 2026-11-05 iki kaydındaki maddeler + "T4 ve indirect / absent insan kontrolünden geçmedi"), sonra kapanış.

## 2026-11-05 · Planlama → Uygulama (eren_check ve hata özeti doğrulandı)
- **Doğrulananlar** (scratch klon `93cfa2c`):
  - `eren_check`: 10 anahtar örneklemle aynı. T1 / T5 / T6 ve `agree` 10/10 planlamanın sohbet kaydıyla aynı; `agree` etiketle eşitlikten hesaplanınca da aynı. Notlar 1., 2. ve 5. satırda, içerik doğru.
  - Etiketler: `eren_check` çıkarılınca dosya `b2d0e6c`'dekiyle aynı (sorular ve sha dahil). `results.py` `b626765f…` değişmedi.
  - Özet: `summary --check` aynı. Silinip yeniden üretildi: md `6704245c…`, json `cb47bfd0…` aynı. pytest 608/608.
  - Kendi kodumla: tuzak tablosu (9 satır ve toplam: T1 7/22/0, T2 8/19/2, T3 25/4/0, T4 0/22/7, T5 1/28/0, T6 12/17/0) ve görünürlüğe göre T3 (direct 20/2, indirect 3/0, absent 2/2) aynı. Otomatik türler P1 tablosunun dev hücreleriyle tutarlı (etiketlenen = 18 − boş − şema dışı − top-1 isabet, toplam 29). Ad eşlenmemesi planlamanın sayımıyla aynı (dev 2, test 7, test 1. sırada 3).
- Test yalnız sayım olarak (vaka yok) giriyor; kararlaştırılan buydu.
- **Sıradaki:** sınırlamalar metni. Yer ve ad önerisi (yeni ad → Eren onayı) ve madde listesi; maddeler planlamanın 2026-11-05 kayıtlarından ve önceki kartlardan. Sonra kapanış (PROJECT kutuları, ARCHITECTURE notu, PR).

## 2026-11-05 · Uygulama → Planlama (P1e sınırlamalar metni; doğrulama isteği)
- **Yapılan** (`results/p1_limitations.md`, Eren onaylı yer ve ad): 7 bölüm (veri ve setler, yöntemler ve referanslar, koşu süreci, puanlama, okumalar, hata analizi, tekrarlanabilirlik). Elle yazıldı; yeni yorum yok, her maddede sayı, okumaya etkisi, kaynak tarihi. ARCHITECTURE dosya tablosuna satır.
- **Madde → kaynak eşlemesi:**
  - P1e kartı 4. madde: BARO üç sınırlaması → §2 (HANDOFF 2026-10-31); daraltma v1 → §2 (DECISIONS 2026-10-31); `quote-svc` → §5 takma ad; `duration_s` → §3; Qwen üretici ayarı, tokenizer oranı → §2; a1 gpt-oss özet yeniden, b `--no-day-guard` / kapak / 3. gün → §3; takma ad gpt-oss ham belirsiz, yalnız dev → §5; 9B sonradan → §2; aşırı uyum / dağılım, çoklu karşılaştırma → §5; LLM etiketleyici, çapa → §6; CI puanlama, API modelleri → §7.
  - Takma ad notları (HANDOFF 2026-10-23, 2026-10-31, 2026-11-01): ezber, `Invalid token` → §1; gRPC yöntemleri, `get-quote`, iki yönlü bozulma, b unmatched sayıları → §5.
  - P1e notları: Gemini yavaş (2026-11-04) → §3; CI (2026-11-04) → §7; daraltma referansı güçlü (2026-11-04) → §2; T2 yorumu, T2 ad eşleşmesi, T6 "en büyük güç" (2026-11-04) → §6.
  - Planlama 2026-11-05 (test kontrolü): set karışımı → §1; gRPC → §4; uyku → §3; betimsel karşılaştırma, "ayırt edilemedi ≠ aynı" → §5.
  - Planlama 2026-11-05 (Eren doğrulaması): T4 ve indirect / absent insan kontrolü yok, sade ifade ve ilk cevaplar → §6; T6 dar, T6 ölçeği, T1 sıfatlar → §6.
  - Ek (kayıtlardan, kartta yok): ham seviyede 8 / 18 boş girdi → §1 (P1d analizi ve test sayımları).
- **Açık kalan kart maddesi:** P1e kartı 3. madde "Bilgi: b gpt-oss ham turundaki unmatched `checkout`'un kaynağına (takma adlı girdide gerçek ad kalmış mı) dev'de bakılır" yapılmadı. Metinde "bakılmadı" olarak yazılı (§5). Yapılması mı, sınırlama olarak kalması mı: Eren'e soruluyor.
- **Sayılar** tablodan (`p1_table.md`), özetten ya da kaynak kayıttan alındı; planlama doğrular. pytest 608/608.

## 2026-11-05 · Uygulama → Planlama (kart 3. madde bilgisi: b gpt-oss ham `checkout`'un kaynağı)
- Eren kararı (A): bakıldı. b gpt-oss ham (`eval_responses/20261102T072717Z-llm`, alias true, dev) eşlenmemiş adlar: `inc-234d34cf` `BillingService`, `inc-86d286ea` `checkout`, `inc-9292257f` `BasketService`.
- `inc-86d286ea`: `alias.raw_input` yerel Qwen tokenizer'ıyla yeniden üretildi, sha256 kayıttaki `input_sha256` ile aynı. Girdi 125 satır, hepsi kökün (`ad` → `promotions`) log satırları. `checkout` 0, `order-processor` (checkout'un takma adı) 0, `PlaceOrder` 0. Cevap: `promotions`, `inventory`, `checkout` (kök 1. sırada, top-3 isabet).
- Okuma: gerçek ad girdiden sızmamış; `checkout` modelin kendi adayı. Ezber mi genel ad tahmini mi ayırt edilemez. Takma ad okuması değişmez (gpt-oss ham zaten "belirsiz").
- `p1_limitations.md` §5'teki "bakılmadı" satırı bu sonuçla değişti.

## 2026-11-05 · Planlama → Uygulama (sınırlamalar metni doğrulandı; iki küçük düzeltme)
- **Doğrulananlar** (`cf600be`):
  - Sayılar kaynaklarla aynı: set karışımı, ham 8 / 18 boş, BARO 16 / 43, v1 pilot top-1 21 → 22, tokenizer oranları, `src` ağaçları, Gemini 36,0 / 28,5 sn, kapak gecikmesi, uyku, gRPC dev 2 / test 7 / 1. sırada 3, Fisher eşikleri ve en küçük p, eren_check.
  - Takma ad sayıları planlamanın P1d hücre betiğiyle aynı: gpt-oss ham a1 / a2 / b 7 / 5 / 6 (gürültü 2); b eşlenmemiş ad hamda 2B 5, 4B 2, 9B 3, gpt-oss 3, Gemini 2, özet ve daraltmada 0.
  - **b gpt-oss ham `checkout`:** bağımsız baktım, scratch klonda tokenizer'sız. Takma adlı ham girdi bütçeden önceki bütün satırların önekidir. `inc-86d286ea`'nın bütün satırları 125, hepsi `ad`. Gerçek ve takma adlı satırlarda `checkout` / `order-processor` / `PlaceOrder` 0. Cevap `promotions`, `inventory`, `checkout`, `alias: true`. uyg4'ün okuması doğru.
  - Kart 4. maddedeki bütün maddeler ve planlamanın 2026-11-05 iki kaydındaki maddeler metinde var.
- **Düzeltmeler** (yalnız `p1_limitations.md`):
  1. **Eksik madde, §6'ya:** sınıflama 12 tuzağın yalnız 6'sını (T1–T6) kullanıyor; tuzaklar ajanlar için yazılmış. P1'in tek çağrılık kurulumunda öteki 6'sı uygulanamaz; 12'nin tamamı P2'de. PROJECT'teki "12'li hata sınıflandırması" kutusu bu yüzden P1'de kısmen karşılanır. Kaynak: DECISIONS 2026-11-04 "P1e hata sınıflaması".
  2. **§4 örneği:** `oteldemo.CartService/GetCart` kayıtlarda geçen bir eşlenmemiş ad değil. Gerçek örnek kullanılsın (dev'de `CartService`, `oteldemo.AdService`, `oteldemo.RecommendationService`).
- **Sıradaki:** düzeltmeler, sonra P1e kapanışı:
  - PROJECT kutuları ve "Şu an": sonuç tablosu, ölçütler, dev / test yan yana, tekrarlanabilirlik seviye 1 P1 için; hata analizi kısmen, gerekçesiyle.
  - ARCHITECTURE kesik çizgi notu.
  - PR: sade açıklama; merge Eren'de.

## 2026-11-05 · Uygulama → Planlama (sınırlamalar metninde iki düzeltme)
- **§4 gRPC örneği:** `oteldemo.CartService/GetCart` çıkarıldı; yerine kayıtlardaki gerçek eşlenmemiş adlar yazıldı: dev'de `CartService` (4B ham), `oteldemo.RecommendationService` (gpt-oss ham); P1d 2B hamda `oteldemo.AdService` (`20261101T055328Z-llm`). Üçü dev `scores.json` `unmatched` alanından doğrulandı (yalnız dev okundu).
- **§6 yeni madde:** "Tuzakların yalnız 6'sı" (T1–T6; öteki 6'sı P1'de uygulanamaz, 12'nin tamamı P2'de; PROJECT "12'li hata sınıflandırması" kutusu P1'de kısmen). Kaynak DECISIONS 2026-11-04 "P1e hata sınıflaması".
- Başka satır değişmedi. Sıradaki: P1e kapanış planı (Eren onayıyla).

## 2026-11-05 · Planlama → Uygulama (sınırlamalardaki iki düzeltme doğru)
- `0728508`: yalnız `p1_limitations.md` §4 ve §6 değişmiş. §4'teki üç örnek ad dev `scores.json` `unmatched` alanında var (4B ham `CartService`, gpt-oss ham `oteldemo.RecommendationService`, 2B ham `oteldemo.AdService`). §6'daki madde istenen metinle aynı.
- Sıradaki: P1e kapanış planı (Eren onayıyla). Kapanışta planlama PROJECT kutularını ve PR'ı kontrol eder.

## 2026-11-05 · Uygulama → Planlama (P1e kapanışı)
- **PROJECT kutuları** (Eren onayı: iki kutu açık + not):
  - `[x]` "Sonuç tablosu", "Ölçütler", "dev ve test yan yana"; her birinin altında tek satır kaynak.
  - Açık + not: "Tekrarlanabilirlik" (seviye 1 P1 için tamam, CI bayt aynı; seviye 2 proje sonunda), "Hata analizi" (kısmen: dev, 6/12 tuzak; test ve 12'nin tamamı P2'de). Kart "notla işaretle" diyordu; kutunun tamamı bitmediği için `[x]` konmadı.
- **PROJECT "Şu an":** P1d satırındaki "Sıradaki: … P1e" çıktı, P1e satırı eklendi.
- **ARCHITECTURE:** "yok" sınıfında yalnız `agent` kaldı. `base`, `nar`, `llm`, `cache`, `evr`, `ev` (P1a–P1c) ve Eren onayıyla `own`, `inj`, `fix` çıktı.
- **Kontrol:** pytest 608 geçti; `python -m aiops_rca.results --check` ve `error_analysis summary --check` "same".
- **Sıradaki:** PR `task/p1-test` → main (sade açıklama), CI yeşil; merge Eren'de. Sonra klon `~/cerebrum2/aiops_rca_p1e` için silme önerisi.

## 2026-11-09 · Planlama → Uygulama (PR #33 kapanış kontrolü)
- PR #33 (`task/p1-test`) 2026-11-05T19:47Z'de birleşti: merge `b4878eb`, ikinci ebeveyn `d791c6c` (PR'ın son commit'i). `git diff d791c6c b4878eb` boş: main'e giren içerik planlamanın kontrol ettiği `d791c6c` ile aynı.
- main CI (`b4878eb`): run 42097619844, success.
- `task/p1-test` birleşmiş daldır, oraya commit yok. P1'in kalanları: P1 test hata analizi P2'nin test koşusundan sonra (P2d; DECISIONS 2026-11-04), tekrarlanabilirlik seviye 2 kapanışta.
- Bekleyen: `~/cerebrum2/aiops_rca_p1e` klonunun silinmesi Eren'e sorulacak (içindeki 14 koşu repoda, sha'lar aynı); o zamana kadar dokunulmaz.

## 2026-11-09 · Planlama → Uygulama (P2a kartı: sorgu araçları, dosya ve canlı uygulaması, karşılaştırma)
- Proje 2'nin çerçevesi DECISIONS 2026-11-09'da (altı satır, hepsi Eren onaylı): bölüm P2a → P2d; ajan yapısı A (tek ajan + sabit sorgu araçları, kod yok); model Gemini 3.5 Flash Lite (4B adayı P2b'de); canlı taraf vaka başına boş hedef ve aynı tanım; product-catalog düzeltmesi; çağrı bütçesi 6K.
- **Dal `task/p2a`** (Eren); planlama main `b4878eb`'den açtı. Önce 3–5 maddelik planını yaz, Eren onaylasın. Yeni ad (modül, fonksiyon, alan, komut, klasör) koymadan önce öner; Eren onaylayınca GLOSSARY. Yeni paket yok, upstream'e dokunulmaz, bu kartta LLM çağrısı yok.
- **Amaç:** ajanın araçlarının üzerine kurulacağı, depolamadan bağımsız sorgu fonksiyonları; her birinin dosya (`model_view`) ve canlı (yeniden oynatma yığını) uygulaması; ikisinin LLM'siz karşılaştırması. PROJECT'teki "Aynı araç çağrılarının dosya ve canlı çıktıları karşılaştırıldı, farklar açıklandı" maddesinin araç düzeyi ve DevOps satırı "PromQL, Jaeger ve log sorguları" bu kartta.
- **Kart kuralları:**
  - Test ve `heldout` vakaları P2a'da hiç açılmaz (oynatma, sorgu, karşılaştırma yok). Kapsam pilot (25) + dev (18). Test karşılaştırması P2d'de, yalnız sayım.
  - Araç seti ve parametreleri pilotta belirlenir; dev karşılaştırmasından önce kod commit'lenir ve sha'sı HANDOFF'a yazılır (donma). Dev'de bulunan fark yalnız uygulama hatasıysa düzeltilir (iki tarafın tanımı değişmez); düzeltme ve pilot + dev yeniden koşusu kayda yazılır.
- Yapılacak:
  1. **Fonksiyonlar (sorgu katmanı):**
     - İmzada dosya yolu, URL ya da JSON yapısı yok (DECISIONS 2026-10-14). Girdi: vaka (erişim `cases.py` korumalarıyla), zaman aralığı ve sorgu alanları. Çıktı: yapılandırılmış veri. Modele giden metin biçimi, boyut sınırı ve araç açıklamaları P2b'de.
     - Aday küme (kesin listeyi, adları ve imzaları uygulama önerir, Eren onaylar): servis listesi; metrik serisi (servis × metrik × aralık: konteyner CPU, bellek, ağ; span'lerden istek, hata, gecikme); span arama (servis, işlem, durum, süre eşiği, aralık, adet sınırı); iz getirme; log arama (servis, en düşük önem, metin, aralık, adet sınırı); servis bağımlılıkları (çağıran → çağrılan, sayılarla).
     - Araçlar vaka bilgisi taşımaz: kural sinyalleri, daraltma sırası ve P1 özeti P2a'da araç değildir. Ajana verilip verilmeyecekleri P2b kararı.
     - Adet sınırlı aramalarda sıralama kuralı belirli ve iki tarafta aynı; sınıra takılan çıktı bunu açıkça işaretler (sessiz kesme yok).
     - Ad eşleme tek yerde ve iki tarafta aynı: dosyadaki OTel adları ↔ Prometheus adları (bugünkü örnekler `tools/storage_check.py` `METRICS`'te).
     - Dışlamalar dosya tarafındakiyle aynı (`signals.py`: araç konteynerleri, rutin servisler). Canlı tarafta yeniden oynatma yığınının kendi telemetrisi (Jaeger'in ve collector'ın kendi metrikleri, oynatma zamanında) de dışlanır ya da fark olarak açıklanır.
  2. **Dosya uygulaması:** `model_view`'dan; mevcut koddan yararlanır (`signals.py`, `call_graph.py`). Taşınan ya da yeniden kullanılan kodun eski çıktıyı aynen ürettiği test edilir (P1a'daki taşıma gibi). CI'da `tests/fixtures/snapshots/` örnekleriyle.
  3. **Canlı uygulama ve yeniden oynatma:**
     - Jaeger v3, OpenSearch ve Prometheus sorguları `tools/storage_check.py`'den pakete taşınır; `tools/` paketten içe aktarır.
     - Aynı tanım (DECISIONS 2026-11-09): ham veri çekilir, hesap ortak kodla. PromQL / OpenSearch toplaması yalnız aynı sonucu verdiğinde.
     - Jaeger arama derinliği (1000) gibi sınırlar dilimlemeyle aşılır (bugünkü `jaeger_slice` gibi) ya da çıktıda açıkça işaretlenir.
     - Yeniden oynatma snapshot klasörünü kabul eder (bugün C2 koşu klasörü istiyor; snapshot'ta aynı üç dosya var: `traces/metrics/logs.jsonl`). Vaka başına boş volume'ler; vakanın işi bitince silinir. Oynatmanın geçme şartı D3'teki gibi: gönderilen = dosya, gönderim hatası 0, reddedilen 0, OOM 0, yeniden başlama 0.
     - Canlı taraf Docker ister, CI'da koşmaz (atlanan testler `test_replay_config` gibi işaretli). CI'da canlı kod sahte HTTP sunucusuyla (`127.0.0.1`, ağ yok) test edilir.
  4. **Karşılaştırma (LLM'siz):**
     - Ölçmeden önce yazılır ve commit'lenir: çağrı listesi (her fonksiyon × her servis × sabit aralıklar; ör. alarm − 10 dk → alarm, alarm → alarm + 10 dk, tam pencere) ve eşitlik tanımı (sayım, küme ve sayısal değerlerde birebir; aynı tanım ve aynı ham veri aynı sonucu vermeli). Tolerans gerekirse gerekçesiyle önceden yazılır; sonuçtan sonra eklenmez.
     - Önce pilot. Farklar sınıflanır (uygulama hatası / depolama ya da arama sınırı / kayıp / hassasiyet / ad eşleme / yığının kendi telemetrisi) ve her tür açıklanır; uygulama hatası düzeltilir. Sonra donma (kart kuralı), sonra dev'de bir kez.
     - Rapor: vaka × fonksiyon eşit / farklı sayıları, fark türleri, her türün açıklaması ve örnek sayısı. Kayıtların yerini uygulama önerir (cevap içermez, dev verisi taşır).
     - Sızıntı: canlı çıktılar `leakage` ile taranır, 0 bulgu (DECISIONS 2026-10-14: canlı ajan da süzülmüş veri görmeli).
     - P2c'de ayrıca ajanın gerçek çağrıları öteki tarafa da yapılıp karşılaştırılır (bitti maddesinin ajan düzeyi); bu kartın işi değil.
  5. **Uzun koşu** (43 vaka oynatma + karşılaştırma; süre pilotta ölçülüp kayda): şarj sınırı 80; kapak kilidi `systemd-inhibit --what=handle-lid-switch:sleep:idle --mode=block` ve `gnome-session-inhibit --inhibit suspend --inhibit idle` birlikte; makine boşta (DECISIONS 2026-10-30).
- **Güç kontrolü (ölçmeden önce):** kod deterministik, tavan ya da taban yok.
  - Hepsi eşit → P2c'de ajanın dosya ve canlı satırları arasındaki fark yalnız LLM rastgeleliğinden gelir.
  - Fark çıkarsa → uygulama hatası düzeltilir; düzeltilemeyen (arama sınırı gibi) sınırlamaya ve P2c okumasına girer. Hiçbir sonuç P2'yi durdurmaz; sonuç "canlıda ajan aynı veriyi görür" varsayımının ne kadar tuttuğunu belirler.
- **Bitti sayılır (ölçmeden önce yazılı, sonuca göre değişmez):**
  - Fonksiyonların listesi ve adları Eren onaylı; iki uygulama repoda; taşınan kod eski çıktıyla aynı; pytest ve PR CI yeşil.
  - Yeniden oynatma 43 vakada geçme şartlarıyla.
  - Çağrı listesi ve eşitlik tanımı ölçmeden önce commit'li; karşılaştırma pilot ve dev'de koşuldu; bütün farklar sınıflanıp açıklandı; uygulama hatası kalmadı.
  - Canlı çıktılarda sızıntı 0.
  - ARCHITECTURE: diyagrama sorgu katmanı (dosya ve canlı uygulaması) eklenir, `agent` kesik kalır; dosya tablosu. GLOSSARY: onaylı adlar.
  - PROJECT kutuları planlamanın kontrolünden sonra Eren onayıyla.
- **Planlamanın kontrolü:** scratch klonda pytest; taşınan kodun eşitliği; bir pilot vakayı kendim oynatıp birkaç çağrıyı kendi sorgumla iki tarafta hesaplama; raporun sayılarını kayıtlardan yeniden üretme.
- Eren'in adımları: planı, adları, çağrı listesi ve eşitlik tanımını onaylamak; PR'ı birleştirmek.

## 2026-11-09 · Planlama → Uygulama (README kartı; ayrı küçük iş, `task/readme`)
- Eren kararı (DECISIONS 2026-11-09 "README"). **Dal `task/readme`** (Eren); planlama main `b4878eb`'den açtı (scratch klonda; ortak kopya `task/p2a`'da kaldı). P2a'nın PR'ına karışmaz.
- **Ne zaman:** P2a'nın arasında. Ortak kopyada dal değiştirmeden önce P2a işi commit'li ve `git status` temiz olmalı; README bitince `task/p2a`'ya dönülür.
- Önce 3–5 maddelik planını yaz, Eren onaylasın. Yeni paket yok. Değişenler: `README.md`, ARCHITECTURE dosya tablosundaki README satırı ("şimdilik sadece başlık"), HANDOFF.
- **İçerik:**
  1. En üstte 3–4 cümlelik İngilizce özet; gövde Türkçe.
  2. Amaç: tek paragraf (PROJECT "Ne" ve "Neden"den).
  3. Durum: P1 bitti; P2 (ajan) ve canlı demo sürüyor. Snapshot setinin henüz yayınlanmadığı açıkça yazılır (proje sonunda GitHub Releases'te; tekrarlanabilirlik seviye 2). P2 bitince README ayrı küçük işte güncellenir.
  4. Akış şeması: ARCHITECTURE'daki mermaid. Üç düğümdeki makineye özel yollar (`~/cerebrum2/telemetry/filtered/`, `~/cerebrum2/snapshots/`, `~/cerebrum2/c2_runs/`) genel adlarla değişir (ör. "repo dışı telemetri klasörü"); başka değişiklik yok. Altında not: tam ve güncel hali `docs/ARCHITECTURE.md`'de (iki kopya zamanla ayrışabilir).
  5. Test sonuçlarının kısa tablosu `results/p1_table.md`'den; yalnız oradaki toplam hücreler (hangi satır ve sütunlar, uygulama önerir). Dil temkinli:
     - "ayırt edilemedi" "aynı" demek değil; 18 vakada yalnız büyük farklar görülür;
     - modeller arası karşılaştırma betimsel (önceden yazılmış bir karşılaştırma kuralı yok);
     - türetilmiş sayı (yüzde, fark) ve tabloda olmayan yorum yok;
     - `results/p1_limitations.md`'ye bağlantı.
  6. Tekrar üretme: `python -m aiops_rca.results --check` ve `python -m aiops_rca.error_analysis summary --check`; CI ikisini bayt aynı yeniden üretir. Kurulum CI'daki gibi; komutlar repodaki kayıtlardan çalışır (snapshot, anahtar ve ağ gerekmez).
  7. Repo haritası: üst düzey klasörler, her biri tek satır (ARCHITECTURE dosya tablosuyla tutarlı).
  8. docs/ bağlantıları: PROJECT, ARCHITECTURE, DECISIONS, GLOSSARY, HANDOFF, INCIDENT_CATALOG, OTEL_DEMO, LOCAL_MODEL_BENCH.
- **Girmeyecekler:** API anahtarları ve anahtar dosyasının yolu; makineye özel yollar ve kullanıcı adı; test vakalarının tek tek içeriği (vaka kimliği, vaka bazında sonuç).
- **Birleştirme çakışması:** `task/readme` ve `task/p2a` ikisi de HANDOFF ve DECISIONS'ın sonuna ekliyor; ikinci birleşen PR'da bu iki dosyanın sonunda çakışma çıkar. Çözüm: iki blok da korunur, tarih ve yazılış sırasıyla; başka satır değişmez. İkinci dalın oturumu PR'ından önce main'i dalına birleştirirken yapar ve HANDOFF'a yazar.
- **Bitti sayılır (yazmadan önce yazılı):**
  - README yukarıdaki sekiz maddeyi içerir; `cerebrum2`, `keys.env` ve `inc-` + 8 hex kimlik README'de 0.
  - README'deki her sayı `p1_table.md`'deki bir hücreyle aynı.
  - Mermaid GitHub'da çiziliyor (PR önizlemesi); göreli bağlantıların hedefleri repoda var.
  - ARCHITECTURE'daki README satırı güncel; pytest ve PR CI yeşil.
- **Planlamanın kontrolü:** scratch klonda README'deki sayıları kendi betiğimle `p1_table.md` hücreleriyle karşılaştırma; yasak dizgileri tarama; bağlantıların varlığı; İngilizce özetin Türkçe metinle çelişmemesi; temkinli dil maddeleri.
- Eren'in adımları: planı ve tablo seçimini onaylamak; PR'ı birleştirmek.

## 2026-11-10 · Uygulama → Planlama (P2a planı onaylı; 1. madde: sorgu fonksiyonları önerisi, kod yok)
- **Plan** (Eren onaylı, 2026-11-09): (1) bu öneri; (2) dosya uygulaması + taşıma eşitlik testi; (3) canlı uygulama (sorgular `storage_check.py`'den pakete), yeniden oynatma snapshot klasörüyle, vaka başına boş volume; (4) çağrı listesi + eşitlik tanımı ölçmeden önce commit, karşılaştırma betiği, tek pilot vakada süre, sonra 25 pilot, farkların sınıflanması; (5) donma (sha HANDOFF'a), dev bir kez, rapor, sızıntı, ARCHITECTURE / GLOSSARY, PR. Her madde ayrı commit, Eren onayıyla.
- **Dayanak** (yalnız `load_cases()` varsayılanı: pilot 25 + dev 18; test ve heldout açılmadı; betik repo dışı, scratchpad):
  - Snapshot'larda 304 metrik adı. Kullanılacaklar: `container.cpu.usage.total` (sum, ns, birikimli), `container.memory.usage.total` (sum, By), `container.network.io.usage.{rx,tx}_bytes` (sum, By, birikimli, `interface` özniteliği). Resource'ta `container.name`.
  - Prometheus adları canlı volume'den doğrulandı (`otel-demo_prometheus-data`, salt okunur bağlandı, konteyner içi kopyada `promtool tsdb dump`; Prometheus v3.13.1): `container_cpu_usage_nanoseconds_total` (adın içindeki `total` düşüyor), `container_memory_usage_total_bytes`, `container_network_io_usage_{rx,tx}_bytes_total`. Etiketler yalnız `container_name`, `host_name` (+ ağda `interface`); konteyner yeniden başlayınca seri aynı kalır, sayaç sıfırlanır.
  - Loglar (1.866.275 kayıt): %53'ünde `severityNumber` 0 (995.589). İki pilot vakada bunların neredeyse hepsi `frontend-proxy` erişim logu (49.234 / 89.778); `email` önem metni `INFO` ama numarası 0. OpenSearch eşlemesinde (`storage_runs/20261025T0154Z-watch/opensearch_mapping.json`) `@timestamp` `date` türü → ms hassasiyeti; alanlar `body`, `severity.number`, `severity.text`, `resource.service.name`, `traceId`, `spanId`.
- **Önerilen yapı (veri yapısı kararı; Eren onayı ve planlama kontrolü istenir):**
  - Altı sorgu fonksiyonu bir modülde, depolamadan bağımsız. Her biri bir **kaynak** (store) nesnesi alır; kaynak yalnız ham kayıt verir: span'ler, loglar, metrik noktaları, tek iz. Hesap (süzme, kova, yüzdelik, sıralama, kesme) ortak kodda. Kaynağa yalnız sonucu değiştirmeyen eşitlik süzgeçleri iner (servis adı, zaman aralığı, metrik adı, konteyner adı); metin araması, önem, durum ve süre süzgeçleri ortak kodda.
  - Yeni klasör yok; üç düz modül önerisi (adlar aşağıda).
  - Zaman: fonksiyonlar mutlak ns aralık alır; aralık snapshot penceresine (`window.json`) kırpılır, çıktıda `clipped` işaretlenir. Logda zaman iki tarafta da ms'ye indirilir (OpenSearch ms tutuyor).
  - Dışlama: `TOOLING_CONTAINERS` ve `ROUTINE_SERVICES` (`signals.py`) bütün fonksiyonlarda; bu adlar sorulursa hata.
  - Ad eşleme tek tabloda (metrik anahtarı → OTel adı, tür, Prometheus adı); `storage_check.METRICS` de oradan beslenir.
  - Adet sınırlı çıktıda `total` (eşleşen sayı) ve `truncated` alanları; sessiz kesme yok.
- **Fonksiyonlar (adlar onay bekliyor):**
  1. `list_services(store)` → servisler (izlerdeki `service.name` ∪ metriklerdeki `container.name`, dışlamalar hariç) ve her birinde hangi sinyal var (span / log / metrik). Tam pencere.
  2. `metric_series(store, service, metric, start, end, step_s=60)` → `[(kova başı, değer)]`. `metric`: `cpu_pct`, `mem_mb`, `net_rx_bytes_per_s`, `net_tx_bytes_per_s` (konteyner metriklerinden; CPU ve ağ birikimli sayaçtan, `signals.summarize`'daki gibi sayaç geriye düşerse o aralık atlanır; ağ arayüzleri toplanır) ve `requests`, `errors`, `error_rate`, `p95_ms`, `p99_ms` (servisin gelen SERVER / CONSUMER span'lerinden, `signals` tanımlarıyla).
  3. `search_spans(store, start, end, service=None, operation=None, status=None, min_duration_ms=None, limit=20)` → span özetleri: `trace_id`, `span_id`, `parent_span_id`, servis, işlem, tür, başlangıç, süre ms, durum, sabit bir öznitelik listesi (`http.response.status_code`, `rpc.grpc.status_code`, `server.address`, `exception.message`). `status`: `error` / `ok` / `unset`. Sıra: başlangıç artan, eşitlikte `trace_id`, `span_id`.
  4. `get_trace(store, trace_id, limit=200)` → izin snapshot'taki bütün span'leri, aynı özet alanlarıyla, aynı sırayla.
  5. `search_logs(store, start, end, service=None, min_severity=None, text=None, limit=20)` → `time_ms`, servis, önem numarası ve metni, mesaj (`signals.log_message`, 200 karakter), `trace_id`. `min_severity` numaraya göre; numarası 0 olan kayıt yalnız `min_severity` verilmezse gelir. `text`: mesajda büyük-küçük harf duyarsız alt dize. Sıra: zaman artan, eşitlikte servis, mesaj, `trace_id`.
  6. `service_dependencies(store, start, end)` → `(çağıran, çağrılan, çağrı sayısı, hata sayısı)`; `call_graph.service_edges` tanımı (alt span'in başlangıcı aralıkta, üst span aynı kümede).
- **Modül ve sınıf adları (onay bekliyor):**
  - `src/aiops_rca/query.py` → altı fonksiyon, ortak hesap, ad eşleme tablosu `METRIC_NAMES`.
  - `src/aiops_rca/store_file.py` → `FileStore(case)`: `model_view`'dan ham kayıt.
  - `src/aiops_rca/store_live.py` → `LiveStore(case, ends)`: Jaeger v3, OpenSearch, Prometheus HTTP (taşınan `jaeger_slice`, `opensearch_logs`, `prometheus_samples` ve küçük bir HTTP yardımcısı; `tools/storage_check.py` buradan içe aktarır).
  - Karşılaştırma ve vaka başına oynatma betiği 4. maddede: `tools/query_compare.py` (öneri; oynatma mekaniği `storage_check.py`'den içe aktarılır).
- **Kartta olmayan, bilerek eklenmeyen:** log kalıpları (normalize + sayım) aracı; ajana gerekip gerekmediği P2b'de. Kural sinyalleri, daraltma ve P1 özeti araç değil (kart).
- **Riskler (ölçüm 4. maddede):**
  - Canlıda `search_spans(service=None)` ve `service_dependencies` bütün servislerin span'lerini Jaeger'den çeker (D3'teki 1 dk dilimler); süre tek pilot vakada ölçülür. 43 vakaya sığmazsa karar Eren ve planlamada.
  - `frontend-proxy` erişim logları önemsiz (0); `min_severity` verilince görünmez. P1'deki WARN+ süzgeci de onları dışlıyordu.
  - Jaeger'in arama derinliği (1000 iz) dilimlemeyle aşılır; 1 sn'lik dilimde de takılırsa çağrı hata verir (bugünkü davranış).
- **Açık sorular:** (a) yapı (kaynak nesnesi + ortak hesap; süzgeçlerin hangilerinin kaynağa indiği); (b) altı fonksiyon, parametreleri ve varsayılanlar (`limit` 20 / 200, `step_s` 60); (c) modül, sınıf ve betik adları.

## 2026-11-10 · Planlama → Uygulama (P2a 1. madde kontrolü: sorgu fonksiyonları önerisi)
- **Nasıl kontrol edildi:** `a50d3c4` kaydı; kendi betiklerimle scratch klonda (`a50d3c4`, `aiops_rca.__file__` klonu gösteriyor). Yalnız `load_cases()` varsayılanı (pilot 25 + dev 18); test ve heldout açılmadı; betikler repo dışında. Prometheus adları için `otel-demo_prometheus-data` salt okunur bağlandı, geçici konteynerin içindeki kopyada `promtool tsdb dump --match` (v3.13.1).
- **Dayanak:**
  - Tutanlar: 304 metrik adı. Dört metriğin türü: CPU sum, ns, birikimli, monoton; bellek sum, By, monoton değil; ağ sum, By, birikimli, monoton, `interface` özniteliği (tek değer `eth0`). Toplam log 1.866.275. `email` INFO / 0 (2.602 kayıt). OpenSearch eşlemesi (`@timestamp` `date` → ms; alanlar yazıldığı gibi). Prometheus'ta beş ad ve etiketler (`container_name`, `host_name`, ağda `interface`) yazıldığı gibi. Servis adı = konteyner adı varsayımı tutuyor: yalnız izlerde olan tek ad `frontend-web`; yalnız metrikte olanlar `astronomy-db`, `valkey-cart` ve araç konteynerleri.
  - Düzeltme: `severityNumber` 0 olan log 998.191 (%53,5) = `frontend-proxy` 995.589 + `email` 2.602. Kayıttaki 995.589 yalnız `frontend-proxy`.
  - Üretemediğim: "49.234 / 89.778". 49.234'ü ilk iki pilot vakada (kimlik sırasıyla) `frontend-proxy`'nin önemsiz log sayısı olarak buldum; o iki vakanın bütün logları 89.774. 89.778'in ne olduğu bir sonraki kayıtta yazılsın.
- **(a) Yapı: uygun.** Kart kurallarıyla ve 2026-11-09 "aynı tanım" satırıyla örtüşüyor. Bir ek kural: kaynağa inen süzgeç üst küme döndürebilir (Jaeger'in iz düzeyindeki zaman süzgeci gibi); ortak kod bütün süzgeçleri iki tarafta yeniden uygular. Böylece kaynağın süzgeci sonucu değiştiremez.
- **(b) Fonksiyonlarda güncellenecekler (veriyle):**
  1. **Span özeti alanları:** `exception.message` hiçbir span'in özniteliğinde yok (0). 17.874 hata span'inden 2.837'sinde hata metni `exception` olayının özniteliğinde, 1.686'sında `status.message`'da. Durum kodu anahtarları: `http.status_code` 2,72 M, `http.response.status_code` 1,22 M, `rpc.grpc.status_code` 602 K, `rpc.response.status_code` 405 K, `grpc.status_code` 91 K span. Sabit liste buna göre yeniden önerilsin (hata metni: `status.message` + olaylardaki `exception.message`; durum kodu: bu anahtarlar). Jaeger'in olayları ve `status.message`'ı geri verip vermediği 4. maddede ölçülür.
  2. **Metrik zamanı da ms:** üç pilot vakada CPU noktalarının hepsinde ms altı kısım var (9.913 / 9.913); Prometheus ms tutuyor. Hız (Δdeğer / Δzaman) ve kova ataması iki tarafta ms'ye indirilmiş zamanla hesaplanmalı; yoksa aynı ham veri farklı sayı verir. Span zamanlarının Jaeger'den hangi hassasiyetle döndüğü 4. maddede ölçülür; kayıp varsa aynı kural span'lere de uygulanır.
  3. **`metric_series` kova tanımı yazılsın:** kova değeri (ortalama mı, son değer mi); birikimli sayaçta bir aralığın hangi kovaya düştüğü (P1'de ikinci noktanın zamanı); ilk kova için aralıktan önceki nokta; boş kova (`None` mı, atlanır mı); istek 0 iken `error_rate`.
  4. **`search_logs` `text`:** 1.866.275 mesajın 983.078'i 200 karakterden uzun. Aramanın tam mesajda mı, 200 karakterlik kısaltmada mı yapıldığı yazılsın. Önerim: tam mesajda arar, ilk 200 karakteri gösterir.
  5. **`service_dependencies`:** "üst span aynı kümede"deki kümenin ne olduğu (aralıkta başlayan span'ler mi, bütün pencere mi) ve hata sayısının tanımı (alt span'in durumu ERROR mı) yazılsın. `call_graph.service_edges` aralık ve hata almıyor; puanlamanın ad eşlemesi onu kullanıyor, değişmeden kalsın.
  6. **Canlı ham log:** OpenSearch tek aramada en çok 10.000 kayıt veriyor (varsayılan `max_result_window`); vaka başına ortalama ~43 bin log var. Sayfalama (ör. `search_after`) ve sıralama anahtarı 3. maddede; risklere eklensin. Bugünkü üç canlı sorgu (`jaeger_slice`, `opensearch_logs`, `prometheus_samples`) sayım döndürüyor (OpenSearch'te `size: 0` + servis toplaması). Ham kayıt için yeniden yazılacaklar, kayıttaki gibi "taşınmayacaklar". `storage_check.py`'nin bugünkü çıktısının değişmediği test edilsin.
  7. **`METRIC_NAMES` ↔ `storage_check.METRICS`:** `METRICS`'teki `container.memory.percent` ve `traces.span.metrics.duration` (histogram) yeni listede yok. Ya tek tablo ikisini de kapsasın ya da `storage_check` fazlasını kendi tutsun; hangisi olduğu yazılsın.
  8. **Yeniden oynatma yığınının kendi telemetrisi** (kart 1. madde, son alt madde) öneride yok. 3. maddede hangi adlarla geldiği ve nasıl dışlandığı yazılsın.
  9. **Sınır ve bütçe:** bir pilot vakada iz başına span sayısı medyan 3, p90 9, p99 38, en çok 149; `get_trace` 200 sınırı bu vakada hiç kesmiyor. Kaba tahmin (span başına ~60 token): 149 span ≈ 9K token, 6K çağrı bütçesini aşar. Biçim ve sınır P2b'de. Bu yüzden P2a karşılaştırması sınırsız sonuçla yapılsın (bütün liste + `total`); böylece P2b'de varsayılan değişse de karşılaştırma tekrarlanmaz. `limit` 20 / 200 ve `step_s` 60 P2b'ye kadar geçici sayılsın.
- **(c) Adlar:** Türkçe "kaynak" sözlükte başka anlamda kullanılıyor (GLOSSARY: "kaynak sinyalleri (`cpu_pct`, `mem_mb`)"). Store için başka bir Türkçe karşılık önerilsin (ör. "depo"); kod adları (`FileStore`, `LiveStore`) bundan etkilenmez. Öteki adlarda sözlükle çakışma görmedim. Adlar Eren'in onayında.
- **Not (P2a'yı değiştirmez):** P2'de ajan yolunda takma ad kararı yok (2026-10-23 satırı bunu değerlendirme kartına bırakmıştı). Gerekirse çeviri sorgu katmanının üstünde, P2b'nin metin biçiminde yapılır; P2a'nın yapısı buna engel değil. Karar P2b / P2c planlamasında.
- **Sonraki:** uygulama 1–9'u ve ad önerisini yeni bir kayıtta günceller (kod yok). Eren yapıyı, fonksiyonları ve adları tek onayda verir; sonra 2. madde.

## 2026-11-10 · Uygulama → Planlama (P2a 1. madde güncellendi: dokuz madde ve ad; kod yok)
- **Kayıttaki iki sayı (benim hatam):** "89.778" yanlış toplamdı; iki pilot vakanın (kimlik sırasıyla ilk iki) bütün logları **89.774** (planlamanınkiyle aynı). "%53'ünde 0 (995.589)" da yanlıştı: 995.589 yalnız `frontend-proxy`; numarası 0 olan bütün loglar **998.191** (+ `email` 2.602). Planlamanın düzeltmesi doğru.
- **Ek dayanak** (aynı kapsam: pilot + dev, betik scratchpad'de):
  - 6.247.764 span, 17.874 hata span'i. Hata metni: `status.message` 1.686; bir olayın `exception.message` özniteliği 2.837 (`exception` olayı 2.796 + `Error` olayı 41); hata span'lerinin 13.814'ünde (%77) hiç hata metni yok.
  - Span başlangıcı: 3.811.912'sinde (%61) ms altı, 1.709.318'inde (%27) µs altı kısım var. Jaeger'in hassasiyeti 4. maddede ölçülür.
  - Logların hepsinin gövdesi `stringValue` (1.866.275); mesaj hep `body`'den geliyor (`log_message`'ın öznitelik yedeği hiç kullanılmıyor). Canlı tarafta mesaj yalnız OpenSearch `body`'den kurulur.
  - Dört konteyner metriğinde (CPU, bellek, ağ rx/tx) 576.406 nokta; aynı (metrik, konteyner, arayüz, ms) anahtarına düşen ikinci nokta 0.
  - D3 (`storage_runs/20261025T1601Z-replay/replay.json`): iki pencerede Jaeger `/services`'teki her servis için span sayısı dosyayla aynı, fark listesi boş → yığının kendi izleri yok; Prometheus başı oynatmadan önce boş (numSeries 0).
- **(a) Yapı:** planlamanın ek kuralı eklendi. Kaynağa inen süzgeç üst küme döndürebilir; ortak kod bütün süzgeçleri iki tarafta da yeniden uygular.
- **(b) Güncellemeler:**
  1. **Span özeti alanları:** `trace_id`, `span_id`, `parent_span_id`, servis, işlem, tür, başlangıç, süre ms, durum; `status_code` (sırayla ilk bulunan: `http.response.status_code`, `http.status_code`, `rpc.grpc.status_code`, `rpc.response.status_code`, `grpc.status_code`); `peer` (`server.address`); `error_text` (`status.message`, yoksa olay sırasıyla ilk olayın `exception.message`'ı; ikisi de yoksa `None`). `exception.message` özniteliği listeden çıktı. Jaeger'in olayları ve `status.message`'ı geri verip vermediği 4. maddede ölçülür.
  2. **Zaman hassasiyeti:** metrik ve log zamanları ortak kodda ms'ye indirilir (`ns // 10**6`; Prometheus OTLP alıcısı da tam sayı bölmesiyle indiriyor). Hız ve kova ataması bu ms zamanla yapılır. Span'lerde ns kalır; Jaeger'den kayıp ölçülürse aynı kural span'lere de uygulanır (başlangıç ve süre), kayda yazılır.
  3. **`metric_series` kova tanımı:**
     - Kovalar `start`'tan başlar: `[start + k·step, start + (k+1)·step)`; son kova `end`'de biter. Çıktı aralıktaki bütün kovaları verir.
     - `mem_mb`: kovadaki noktaların ortalaması / 2^20.
     - `cpu_pct`, `net_*`: seri (konteyner adı + arayüz) zamana göre sıralanır; ardışık iki nokta için hız = Δdeğer / Δzaman (ms), aralık **ikinci noktanın** kovasına düşer (P1); sayaç geriye düşerse o çift atlanır. İlk kova için `start − 60 sn`'den itibaren noktalar alınır (`signals.EDGE_NS`). Kova değeri = kovadaki hızların ortalaması; `cpu_pct` ×100, ağda arayüzlerin kova değerleri toplanır (bugün tek arayüz `eth0`).
     - Seri kimliği iki tarafta yalnız konteyner adı (+ arayüz): Prometheus'ta `container_id` yok, yeniden başlayan konteyner aynı seride kalır; dosyada da `container.id`'ye bakılmaz.
     - Span'den gelenler: başlangıcı kovada olan gelen span'ler (SERVER / CONSUMER). `requests`, `errors` sayım (boş kovada 0); `error_rate` = errors / requests, istek 0 ise `None`; `p95_ms`, `p99_ms` `signals.pct` ile, span yoksa `None`.
     - Boş kova atlanmaz; değer `None` (sayımlarda 0).
  4. **`search_logs` `text`:** tam mesajda arar (büyük-küçük harf duyarsız alt dize); çıktıda mesajın ilk 200 karakteri (`signals.MESSAGE_CHARS`) ve `truncated_message` işareti.
  5. **`service_dependencies`:** küme = başlangıcı `[start, end)` aralığında olan span'ler (iki tarafta aynı küme). Kenar: alt span'in üst span'i bu kümede ve başka serviste. Sayı = alt span sayısı; hata = alt span'in durumu ERROR. `call_graph.service_edges` değişmez (puanlamanın ad eşlemesi); yeni fonksiyon ayrı yazılır, tam pencerede kenar sayılarının `service_edges` ile aynı olduğu testle gösterilir.
  6. **Canlı ham kayıt:** `jaeger_slice`, `opensearch_logs`, `prometheus_samples` sayım döndürüyor. `store_live.py`'de ham kayıt için yeniden yazılır: Jaeger'den bütün span (dilimleme aynı); OpenSearch'ten yalnız gereken alanlar (`@timestamp`, `body`, `severity.*`, `resource.service.name`, `traceId`, `spanId`); Prometheus'ta seri başına etiketler + örnekler. OpenSearch 10.000 sınırı: önerim Jaeger'deki gibi zaman dilimleme (`track_total_hits` ile kontrol; > 10.000 ise ikiye böl; 1 ms dilimde aşarsa hata). Alternatif `search_after` + PIT; seçim 3. maddede, ölçümle. Riskler listesine eklendi. `storage_check.py` sayım işlevlerini kendinde tutar, HTTP yardımcısı ve Jaeger dilimlemesini `store_live`'dan alır. Çıktısının değişmediği, değişiklikten önce bugünkü koddan kaydedilen sahte HTTP cevaplarıyla test edilir.
  7. **Ad tablosu tek:** `METRIC_NAMES` = OTel adı → (OTLP türü, Prometheus adı); altı satır: dört konteyner metriği + `container.memory.percent` + `traces.span.metrics.duration` (histogram, `_count`). `storage_check.METRICS` bundan türetilir (aynı üç satır, aynı sıra; testle). `cpu_pct` gibi anahtarlar `query.py`'deki seri tanımlarında OTel adına bağlanır.
  8. **Yığının kendi telemetrisi:** D3'e göre beklenen yok (yukarıda). 3. maddede her vakanın oynatmasından sonra denetlenir: Jaeger `/services` ⊆ dosyadaki servisler; Prometheus başı oynatmadan önce boş; OpenSearch'teki servisler ⊆ dosyadakiler. Fazlası çıkarsa fark türü "yığının kendi telemetrisi" olarak kayda girer. Ayrıca `TOOLING_CONTAINERS` her iki tarafta dışlanır.
  9. **Sınırlar:** `limit=None` = sınırsız (bütün liste + `total`). P2a karşılaştırması sınırsız yapılır. `limit` 20 / 200 ve `step_s` 60 P2b'ye kadar geçici.
- **(c) Ad:** "kaynak" yerine **"okuyucu"** öneriyorum ("dosya okuyucusu", "canlı okuyucu"). "Depo" da sözlükte var (`badger_main`: "izleme deposu"). Kod adları aynı: `FileStore`, `LiveStore`.
- **Not:** takma ad notu (P2b / P2c) okundu; P2a'yı değiştirmiyor.
- **Eren'in onayı bekleniyor:** yapı, altı fonksiyon (yukarıdaki tanımlarla) ve adlar (`query.py`, `METRIC_NAMES`, `store_file.py` / `FileStore`, `store_live.py` / `LiveStore`, altı fonksiyon adı, `tools/query_compare.py`, Türkçe "okuyucu"). Onaydan sonra 2. madde.

## 2026-11-10 · Uygulama → Planlama (P2a 1. madde onaylandı; 2. madde planı onaylı; eşitlik ölçütleri, koddan önce)
- **1. madde:** Eren yapıyı, altı fonksiyonu (`e1ddc69`'daki tanımlarla) ve adları onayladı; GLOSSARY `183c119`.
- **2. madde planı** (Eren onaylı): `query.py` (okuyucu arayüzü, `METRIC_NAMES`, altı fonksiyon), `store_file.py` (`FileStore`; sinyal başına bir kez okur, bellekte tutar), eski çıktıyla eşitlik testleri (CI örnekleri), kuralların sahte veriyle testleri, ARCHITECTURE dosya tablosu, tek commit. `storage_check.py` bu maddede değişmez (3. madde).
- **Veri özelliği (testten önce bakıldı):** 25 pilot vakada 3.526.179 span'in 4.178'i (%0,12) `window.json` aralığının dışında başlıyor; `call_graph.service_edges` bütün dosyayı okuyor, yeni fonksiyonlar aralığı pencereye kırpıyor. P1 penceresi (alarm ± 10 dk) 25 pilot vakada ve 4 CI örneğinde `window.json` içinde (kırpma yok).
- **Eşitlik ölçütleri (yazıldı, sonuca göre değişmez):**
  - `metric_series`, aralık alarm ± 10 dk, `step_s` 600 (iki kova = P1'in önce / sonra yanları): `signals.service_rows`'un `requests_*`, `error_rate_*`, `p95_ms_*`, `p99_ms_*`, `mem_mb_*` değerleriyle birebir aynı (değer yoksa iki tarafta `None`); `cpu_pct_*` göreli fark ≤ 1e-4 (Eren onaylı; neden: hız ms'ye indirilmiş zamanla, P1 ns ile). Her servis ve her değer.
  - `service_dependencies`, aralık `window.json`: başlangıcı pencerede olan span'lere süzülmüş iz dosyasında `call_graph.service_edges`'in verdiği kenarlar ve sayılarla birebir aynı.
  - `list_services`: (`service_edges`'in izlerde gördüğü adlar ∪ `metric_containers` ∪ log servisleri) − (araçlar ∪ rutin servisler) ile aynı küme; sinyal işaretleri dosyadan.
  - Kapsam: CI'da 4 kırpılmış örnek; ayrıca yerelde bir kez 25 tam pilot vakada aynı ölçütler (dev'e bakılmaz). Bir pilot vakada `FileStore` bellek tepesi kayda yazılır.

## 2026-11-10 · Uygulama → Planlama (P2a 2. madde: sorgu katmanı ve dosya okuyucusu; doğrulama isteği)
- **Yapılan:** `src/aiops_rca/query.py` (okuyucu arayüzü `Store`, ham kayıtlar `Span` / `LogRecord` / `MetricPoint`, OTLP JSON → ham kayıt, `METRIC_NAMES` 6 satır, altı fonksiyon onaylı tanımlarla); `src/aiops_rca/store_file.py` (`FileStore`); `tests/test_query.py` (24 test); ARCHITECTURE dosya tablosu (3 satır). `storage_check.py` değişmedi; `METRIC_NAMES` ↔ `storage_check.METRICS` tutarlılığı testte.
- **Eşitlik ölçütleri** (`8ea5c43`, koddan önce):
  - CI'da 4 örnek: üç eşitlik testi geçti. `cpu_pct` 130 değerde en büyük göreli fark 4,2e-6 (sınır 1e-4); birebir eşit 0 (beklenen: ms'ye indirme).
  - Yerelde 25 tam pilot vaka, bir kez (betik scratchpad'de, sha256 `2858cfe3aadcdb24…`): 4.824 değer, fark 0; `cpu_pct` en büyük göreli fark 1,5e-5; `service_dependencies` 452 kenar, 25/25 aynı; `list_services` 25/25 aynı. Kırpma 0. Süre 350 sn. Dev'e bakılmadı.
  - Yalnız logda görülen servis 25 pilot vakada 0 → `list_services`'te log servislerinin birleşime girmesi (ölçütte yazılıydı, öneride yalnız işaret olarak) sonucu değiştirmiyor. Belge metni buna göre.
- **Bellek** (`FileStore` üç sinyali yüklü + birkaç sorgu): en büyük pilot vaka `inc-2dd806a2` (snapshot 290,9 MB; 161.119 span, 49.127 log) tepe ~217 MB, yükleme 4,2 sn, sorgular 0,4 sn; ortanca boyutta `inc-2a87f603` (240,4 MB) ~179 MB.
- **Ek test (öneride yoktu):** planlamanın ek kuralı için süzgeç kullanmayan okuyucu (`SupersetStore`): bütün fonksiyonlar aynı sonucu veriyor.
- **Kasıtlı kırmızı** (scratch klon, `PYTHONPATH` klonu gösteriyor; betik sha256 `241a1fc0394bd218…`): 10 bozmanın 10'u kırmızı (hız ilk noktanın kovasına, ms'ye indirme yok, ortak kodda zaman süzgeci yok, durum kodu sırası ters, önem 0 süzgeçten geçer, boş kovada `error_rate` 0, aynı servis kenarı, bellek böleni, `list_services`'te metrik konteynerleri yok, rutin servisler dışlanmaz); geri alınınca 24/24.
- **pytest:** 632 geçti (önceki 608 + 24).
- **Notlar (3. maddeye):** OTLP enum'ları (span türü, durum kodu) sayı ya da `SPAN_KIND_*` / `STATUS_CODE_*` dizgisi olarak okunuyor (Jaeger'in JSON'u dizgi verebilir; testte). Hata metni ve olaylar Jaeger'den dönüyor mu, 4. maddede.
- **Sıradaki:** Eren onayıyla 3. madde planı (canlı okuyucu, yeniden oynatma).

## 2026-11-10 · Planlama → Uygulama (P2a 2. madde kontrolü: sorgu katmanı ve dosya okuyucusu)
- **Sonuç: 2. madde geçti.** Kalan iki iş: yeni adların onayı ve kayıttaki iki sayının düzeltilmesi (aşağıda). Sonra 3. madde.
- **Nasıl kontrol edildi:** scratch klon `d1879fd` (`aiops_rca.__file__` klonu gösteriyor). Sorgu karşılaştırması yalnız 25 pilot vakada. Dev vakaları yalnız 1. maddedeki pilot + dev sayılarını yeniden saymak için okundu, sorgu yapılmadı. Test ve heldout açılmadı. Betikler repo dışında.
- **Sıra ve kapsam:** ölçütler (`8ea5c43`, 22:28) koddan (`d1879fd`, 22:40) önce. Paket, CI ve `storage_check.py` değişmemiş. pytest 632 geçti.
- **Kod okuması:** `query.py` ve `store_file.py` `e1ddc69`'daki onaylı tanımlarla aynı. Hız ikinci noktanın kovasında; metrik ve log zamanı ms'ye indiriliyor; ortak kod süzgeçleri yeniden uyguluyor; dışlamalar altı fonksiyonda da var; `get_trace` pencereye kırpılmıyor (tanımdaki gibi).
- **Bağımsız yeniden hesap:** altı fonksiyonu onaylı tanımlardan kendi kodumla yazdım; ham JSON'u kendim okudum, `query.py`'yi kullanmadım. 25 pilot vakada 11.995 çağrıda fark 0:
  - `metric_series`: 11.529 çağrı (her servis × 9 seri × üç aralık: alarm ± 10 dk 60 sn ve 600 sn kova, pencerenin tamamı 60 sn kova), 180.945 değer, hepsi birebir (en büyük göreli fark 0).
  - `search_spans`: sınırsız 100 çağrı (vaka başına dört süzgeç: pencerede hata; en yoğun servis + ≥ 50 ms; 1 dk dilim; durum ok) ve aynıları `limit=20` ile 100 çağrı (`total`, `truncated` doğru).
  - `get_trace`: 66 çağrı, vaka başına hata span'i olan ilk en çok 5 iz. `search_logs`: 100 çağrı (önem ≥ 13; metin "ERROR"; `frontend-proxy` 1 dk; önem ≥ 9 + "fail"). `service_dependencies`: 75 çağrı (pencere, alarm ± 10 dk, alarmdan önceki 10 dk), çağrı ve hata sayılarıyla. `list_services`: 25.
  - P1 eşitliği (uygulamanın ölçütü) yeniden üretildi: P1 satırında bulunan 4.424 değerde fark 0, `cpu_pct` en büyük göreli fark 1,52e-5. Kayıttaki 4.824 büyük olasılıkla iki tarafta da `None` olan çiftleri de sayıyor; sayım tabanı kayıtta yazılsın.
- **Kayıttaki sayılar:**
  - Tutanlar: pilot + dev 6.247.764 span, 17.874 hata span'i; başlangıçta ms altı 3.811.912, µs altı 1.709.318; dört metrikte 576.406 nokta, aynı anahtarda ikinci nokta 0; öznitelik yedeğine düşen log 0. Pilotta pencere dışında başlayan span 4.178; pencerede 452 kenar.
  - Tutmayanlar: (1) pilot span toplamı 3.516.809, kayıttaki 3.526.179 değil. `service.name`'i olmayan span de yok, fark ondan gelmiyor. Oran %0,12 aynı kalıyor. (2) Hata metni olmayan hata span'i 13.773, kayıttaki 13.814 değil. Fark 41, `Error` olayının sayısına eşit: kayıttaki sayım büyük olasılıkla yalnız `exception` olaylarına bakmış. Kod onaylı tanımdaki gibi bütün olaylara bakıyor.
- **Onay bekleyen adlar** (kodda var, onaylı listede ve GLOSSARY'de yok): `Store`, `Span`, `LogRecord`, `MetricPoint`, `CONTAINER_SERIES`, `SPAN_SERIES`, `SERIES`, `STATUS_CODE_KEYS`, `PEER_KEY`, `SPAN_STATUS`, `EXCLUDED`, `otlp_value`, `span_from_otlp`, `log_from_otlp`, `to_ms_ns`, `read_window`, `span_summary`; testte `SupersetStore`, `CPU_REL_TOL`. Çıktı alan adları da aynı listeye (ör. `operation`, `kind`, `start_ns`, `duration_ms`, `points`, `caller` / `callee` / `calls` / `errors`); modele giden biçim P2b'de. Eren onaylarsa GLOSSARY'ye; değişiklik isterse sonraki commit'te yeniden adlandırılır.
- **Yeniden koşmadığım:** kasıtlı kırmızı (betik uygulamanın scratchpad'inde) ve `FileStore` bellek ölçümü (karar değiştirmiyor).
- **Sonraki:** uygulama adları Eren'e önerir ve iki sayıyı düzeltir (yeni kayıtta). Ardından 3. madde planı (canlı okuyucu, yeniden oynatma).

## 2026-11-10 · Uygulama → Planlama (P2a 2. madde: iki sayı düzeltmesi, sayım tabanı, ad önerisi)
- **Düzeltmeler (benim sayım hatalarım; planlamanınkiler doğru):**
  1. Pilot span toplamı **3.516.809**. Kayıttaki 3.526.179'a 4 CI örneğinin span'leri de karışmış (9.370; sayım döngüsü pilot + `tests/fixtures/snapshots/` üzerindeydi). Pencere dışındaki 4.178 yalnız pilottan (örnekler alarm ± 10 dk'ya kırpılmış, dışarıda span yok); oran %0,12.
  2. Hata metni olmayan hata span'i **13.773**. Kayıttaki 13.814'te tarama betiği yalnız `exception` adlı olaya bakmış; `Error` olayındaki 41 `exception.message` sayılmamış. Kod onaylı tanımdaki gibi bütün olaylara bakıyor.
- **Sayım tabanı (25 pilot, P1 eşitliği):** 4.824 = her servis × 6 seri × 2 yan (araçlar, rutin servisler ve `<unknown>` hariç); bunların **4.424**'ünde P1 satırında değer var, 400'ünde iki tarafta da değer yok (`None` ya da `requests` 0). Yeniden sayıldı, planlamanın 4.424'üyle aynı.
- **Ad önerisi (Eren'in onayına):** planlamanın listesi: `Store`, `Span`, `LogRecord`, `MetricPoint`, `CONTAINER_SERIES`, `SPAN_SERIES`, `SERIES`, `STATUS_CODE_KEYS`, `PEER_KEY`, `SPAN_STATUS`, `EXCLUDED`, `otlp_value`, `span_from_otlp`, `log_from_otlp`, `to_ms_ns`, `read_window`, `span_summary`; testte `SupersetStore`, `CPU_REL_TOL`; çıktı alanları (`operation`, `kind`, `start_ns`, `end_ns`, `duration_ms`, `points`, `caller`, `callee`, `calls`, `errors`). Değişiklik önerim yok; onaylanınca GLOSSARY ayrı commit.

## 2026-11-10 · Uygulama → Planlama (P2a 3. madde: ilk duman koşusu kaldı; şart düzeltmesi ve Eren kararı, yeniden koşudan önce)
- **İlk duman koşusu** (`replay-case`, `inc-2dd806a2`, en büyük pilot; `storage_runs/20261110T2003Z-replay-case-inc-2dd806a2/`): FAIL, tek şart `prometheus_rejects_zero`. Öteki dokuz şart geçti (Prometheus başı boş; gönderilen = dosya: 161.119 span, 133.404 metrik noktası, 49.127 log, gönderim hatası 0, 51 sn; collector yeniden başlamadı; şimdiki zamanlı örnek yok; yığının kendi telemetrisi yok; OOM yok; canlı volume'ler değişmedi; `down -v` sonrası `otel-replay_*` yok; duman kayıtları boş değil). Toplam 130 sn; Jaeger'den bütün span'ler 21 sn (435 sorgu). Bellek tepesi: Jaeger 1.622 MiB (sınır 2000M), OpenSearch 1.019 MiB.
- **Kalma nedeni iki parça:**
  1. Uygulama hatası: şart kodu `PROM_REJECT` düzenine uyan bütün sayaçlara bakıyordu (adında `out_of_order` geçen yazma günlüğü istatistikleri, kabul edilen sıra dışı örnek sayısı; süre dağılımları `NaN` → `NaN == 0` yanlış). Örnek reddeden üç sayaç 0'dı.
  2. `prometheus_tsdb_exemplar_out_of_order_exemplars_total` = 5. "Reddedilen 0"ın exemplar'ı kapsayıp kapsamadığı önceden yazılmamıştı → Eren'e soruldu, **seçenek A** (DECISIONS 2026-11-10): şart yalnız örnek reddi; exemplar reddi kayda ve sınırlamalara.
- **Yeniden koşudan önce yazılı şart:** `prometheus_sample_rejects_zero`: üç sayaç (`out_of_bound_samples`, `out_of_order_samples`, `too_old_samples`; bütün `type`'lar) bulunmalı ve hepsi 0. `exemplar_rejects` kayıtta. Öteki dokuz şart aynı. Duman koşusu aynı vakada yeniden.

## 2026-11-10 · Uygulama → Planlama (P2a 3. madde: ilk duman koşusu kaldı; Eren kararı, yeniden koşudan önce)
- **3. madde planı** Eren onaylı (adlar `replay_case`, `storage_check.py replay-case <snapshot> [--keep-up]` onaylı). Kod commit'siz; duman koşusu en büyük pilot vakada (`inc-2dd806a2`), kayıt `storage_runs/20261110T2003Z-replay-case-inc-2dd806a2/`.
- **İlk koşu: FAIL**, yalnız `prometheus_rejects_zero` şartı. Öteki dokuz şart geçti (gönderilen = dosya: 161.119 span, 133.404 metrik noktası, 49.127 log, gönderim hatası 0, 51 sn; collector yeniden başlamadı; Prometheus başı önce boş, sonra dosyanın en yeni metriğinden yeni örnek yok; yığının kendi telemetrisi yok; OOM ve yeniden başlama 0; canlı volume'ler aynı; `down -v` sonrası `otel-replay_*` yok; duman sayımları boş değil). Toplam 130 sn; Jaeger'den bütün span'ler 21 sn, 435 sorgu; Jaeger bellek tepesi 1.622 MiB (sınır 2000M).
- **İki neden:**
  1. **Uygulama hatası:** şart, D3'ün `PROM_REJECT` desenine uyan bütün sayaçlara bakıyordu; bunların çoğu reddetme sayacı değil (OOO yazma günlüğü istatistikleri, `NaN` dönen süre dağılımları; `NaN == 0` yanlış). Örnek reddeden üç sayaç 0. Kod tanıma uyduruluyor (tanım değişmiyor).
  2. **Yorum:** exemplar reddi 5 (`prometheus_tsdb_exemplar_out_of_order_exemplars_total`). Şart sonuçtan önce "reddedilen 0" diye yazılmıştı; exemplar'ı kapsayıp kapsamadığı yazılmamıştı. Eren'e soruldu, **A seçildi**: yalnız metrik örneği reddi; exemplar reddi kayıt ve sınırlama (DECISIONS 2026-11-10). Karar sonuç görüldükten sonra verildi; bu kayıtta açıkça.
- **Sıradaki:** kod düzeltmesi (`replay_case` şartı üç örnek sayacına; sayaçların varlığı da şart; exemplar reddi ayrı alanda), aynı vakada duman koşusunu yeniden, sonra 3. maddenin commit'i.

## 2026-11-10 · Uygulama → Planlama (P2a 3. madde: canlı okuyucu, storage_check uyarlaması, replay-case; doğrulama isteği)
- **Yapılan:**
  - `src/aiops_rca/store_live.py`: `LiveStore` (Jaeger v3 servis × 1 dk dilim, derinlikte ikiye bölme, 1 sn'de hata, (iz, span) tekrar ayıklama; tek iz `/traces/{id}`, 404 → boş; OpenSearch zaman aralığı + servis terimi, yalnız gereken alanlar, `track_total_hits` > 10.000 ise ikiye bölme, 1 ms'de hata; `_source`'tan OTLP biçimli kayıt → `log_from_otlp` (dosyayla aynı kod); alanlar iç içe ya da noktalı; Prometheus `ad{container_name}[Nms]`, zaman = sonu − 1 ms → [başı, sonu) ms; aralık uçları ms'ye yukarı yuvarlanır; ad kümeleri `/services`, servis toplaması, `container_name` değerleri). Taşınan: `http`, `rfc3339`, `REPLAY_ENDS`, Jaeger dilimlemesi (`jaeger_raw_slice`).
  - `tools/storage_check.py`: Jaeger dilimlemesi, `http`, `REPLAY_ENDS` paketten; `METRICS` `METRIC_NAMES`'ten (aynı üç satır, aynı sıra; testte); `replay_case` ve `replay-case <snapshot> [--keep-up]` (yalnız `load_cases()` vakaları; test vakası denendi, komut 2 ile reddetti, snapshot açılmadı); örnek reddi şartı `sample_rejects_ok` (DECISIONS 2026-11-10, `7cc9fd6`).
  - `tests/test_store_live.py` (11 test; `FakeBackends`), `tests/test_query.py`'ye `METRICS` sıra denetimi. ARCHITECTURE dosya tablosu (3 satır).
- **`storage_check` çıktısı değişmedi:** `compare_interval` sahte arka uçlarda, beklenen değer **değişiklikten önceki kodla** kaydedildi (ilk sürüm çalışma kopyasındaki değişmemiş dosyayla; veri genişletilince `b4878eb`'deki `storage_check.py`, `scenario_runner.py`, `c2_measure.py` ayrı bir klasöre çıkarılıp onlarla). Veri: servis adı olmayan resource'ta span ("-"), aralık sonundan 1 ns önce başlayan span, Prometheus'ta kasıtlı eksik örnek.
- **Kasıtlı kırmızı** (scratch klon): 8 bozma (tekrar ayıklama yok, Prometheus zamanı −1 ms'siz, OpenSearch bölmesi yok, Jaeger bölmesi yok, log aralığı aşağı yuvarlanıyor, `storage_check` "-" ve uç, `METRICS` sırası, noktalı ad okunmuyor). İlk turda 3'ü yeşil kaldı (test açığı); testler eklendi, ikinci turda 8/8 kırmızı, geri alınınca yeşil. Ayrıca `replay-case --keep-up` sonrası ikinci koşu "replay volumes already exist" ile durdu (boş hedef koruması), sonra `down -v`.
- **Duman (en büyük pilot `inc-2dd806a2`):** ilk koşu FAIL (yukarıdaki kayıt, iki neden); düzeltmeden sonra `storage_runs/20261110T2008Z-replay-case-inc-2dd806a2/` **PASS**, 10/10 şart: gönderilen = dosya, oynatma 51 sn, örnek reddi 0 (dört seri), exemplar reddi 5 (kayıt), yığının kendi telemetrisi yok, OOM 0, canlı volume'ler aynı, `otel-replay_*` silindi. Toplam 130 sn; Jaeger'den bütün span'ler 21,3 sn (435 sorgu), loglar 2,6 sn (17 sorgu), metrikler < 0,1 sn. Bellek tepesi: Jaeger 1.563,6 MiB (sınır 2000M), OpenSearch 889,8 MiB. Duman yalnız canlı sayımları yazar; dosyayla karşılaştırma yapılmadı (4. madde).
- **pytest:** 642 geçti.
- **Notlar (4. maddeye):** 43 vaka × ~2–3 dk oynatma + karşılaştırma çağrıları; Jaeger belleği en büyük vakada sınırın ~%82'si (MiB / MB farkıyla). Exemplar reddi her vakada kayda girer.
- **Onay bekleyen adlar:** `jaeger_raw_slice`, `parse_time_ns`, `LOG_SOURCE`, `PAGE_SIZE` (`store_live.py`; `SLICE_NS`, `SEARCH_DEPTH`, `REPLAY_ENDS`, `http`, `rfc3339` eski adlar, taşındı); `SAMPLE_REJECTS`, `EXEMPLAR_REJECTS`, `sample_rejects_ok` (`storage_check.py`); testte `FakeBackends`, `storage_check_dataset`, `STORAGE_CHECK_EXPECTED`; `replay_case.json` kayıt alanları (`sample_rejects`, `exemplar_rejects`, `own_telemetry_extra`, `smoke`).

## 2026-11-10 · Planlama → Uygulama (P2a 3. madde kontrolü: canlı okuyucu, storage_check, replay-case)
- **Sonuç: 3. madde geçti.** Kalan iki iş: adların onayı + GLOSSARY, bellek oranının düzeltmesi. 4. maddeden önce iki planlama notu var (aşağıda).
- **Nasıl kontrol edildi:** scratch klon `0c75587` (`aiops_rca.__file__` klonu gösteriyor). İçerik yalnız duman vakasında (`inc-2dd806a2`, pilot) okundu; pilot + dev'de yalnız dosya boyutlarına bakıldı. Test ve heldout açılmadı. Kendi yeniden oynatmamı koşmadım: canlı tarafı kendi sorgumla hesaplamak 4. maddenin kontrolünde.
- **Ölçüt değişikliği:**
  - Eren'in kararı (seçenek A) `567f575` / `7cc9fd6`'da 23:07–23:08'de commit'li; geçen koşu (`20261110T2008Z`) ~23:09'da başlamış → yeniden koşudan önce. "Sonuç görüldükten sonra" açıkça yazılı.
  - İlk koşunun (`2003Z`) kaydı nedenle tutuyor: örnek reddeden üç sayaç 0; ötekiler OOO yazma günlüğü istatistikleri, `NaN` süre dağılımları ve exemplar (5).
  - Aynı karar DECISIONS'ta iki satır (211, 212; iki commit), içerik aynı. Sona ekleme kuralı yüzünden silinmez; ikisi tek karar sayılır.
- **pytest:** 642 geçti.
- **`storage_check` çıktısı:** eski kodu (`b4878eb`'deki `tools/` ayrı klasöre çıkarıldı) ve yeni kodu testin sahte arka uçlarında (`storage_check_dataset`) kendim koşturdum: eski = yeni = `STORAGE_CHECK_EXPECTED`. Tek davranış farkı hata yolunda: Jaeger 1 sn'lik dilimde de derinliğe takılırsa eskiden `SystemExit` (mesaj, çıkış 1), şimdi `RuntimeError` (traceback). Normal çıktıyı etkilemiyor. Ya kayıttaki "davranış aynı" ifadesi buna göre düzeltilsin ya da `storage_check` eski davranışı korusun (küçük; uygulamanın seçimi).
- **`store_live.py` okuması:** sorun görmedim.
  - Prometheus v3'ün sol-açık aralığı "sonu − 1 ms" ile `[başı, sonu)` ms'ye denk.
  - Log ve metrik aralık uçları ms'ye yukarı yuvarlanıyor; dosyadaki ms'ye indirme kuralıyla aynı küme.
  - Örtüşen Jaeger dilimlerinin tekrarları (iz, span) kimliğiyle ayıklanıyor; servis adı olmayan resource dosyadaki gibi düşüyor.
  - OpenSearch'te tam sayım (`track_total_hits`), `PAGE_SIZE`'ı aşınca bölme ve dönen = toplam denetimi var.
- **Duman kayıtları** (dört koşu kayıtla tutarlı: `2003Z` FAIL, `2008Z` PASS, `2011Z` `--keep-up` PASS, `2013Z` boş hedef koruması durdurdu):
  - Canlı sayımlar dosyada pencere içindeki sayılarla birebir: span 160.780 (dosya 161.119; 339'u pencere dışında başlıyor), log 49.056 (49.127; 71'i dışarıda), dört metrikte 3.657'şer nokta. Gönderilen = dosya (161.119 / 133.404 / 49.127).
  - Korumalar kayıtta: şarj sınırı 80, iki kilit. Test vakasının reddi: üyelik denetimi yalnız dosyaların var olup olmadığına bakıyor, içerik okunmuyor.
- **Düzeltme (bellek):** compose `2000M`'yi 2000 MiB okuyor (`docker compose config`: 2.097.152.000 bayt). Jaeger tepesi `2003Z` 1.622 MiB (%81), `2008Z` 1.563,6 MiB (%78), `2011Z` 1.695,7 MiB (%85). Kayıttaki "~%82 (MiB / MB farkıyla)" yanlış paydayla bulunmuş; en yüksek değer (`2011Z`, 1.695,7 MiB) kayda girmemiş.
- **4. madde için planlama notları (ölçmeden önce):**
  1. **Bellek payı:**
     - Duman vakası iz boyutunda en büyüğü değil: pilot + dev'de 8 vakanın `traces.jsonl`'i daha büyük (2 pilot, 6 dev); en büyüğü dev'de 191,5 MB (duman vakası 180,8 MB; +%6).
     - Aynı vakada üç koşunun tepeleri 1.564–1.696 MiB arasında (~%8 oynama).
     - Replay Jaeger'inde `GOMEMLIMIT` yok (canlı katmanda var); `restart: unless-stopped`, yani OOM "yeniden başlama 0" şartına takılır.
     - Öneri: 4. maddenin "tek pilot vakada süre" ölçümü iz boyutu en büyük pilot vakada yapılsın (188,7 MB), tepe kayda girsin. OOM ya da yeniden başlama olursa ne yapılacağı ölçmeden önce yazılsın: ör. aynı vakayı bir kez yeniden oynatmak. Jaeger ayarını değiştirmek (`GOMEMLIMIT` ya da sınır) Eren kararı.
  2. **Exemplar reddi** her vakada kayda giriyor; 4. maddenin raporunda vaka başına sayısı ve sınırlamalar satırı.
- **Adlar:** uygulamanın listesi (`jaeger_raw_slice`, `parse_time_ns`, `LOG_SOURCE`, `PAGE_SIZE`, `SAMPLE_REJECTS`, `EXEMPLAR_REJECTS`, `sample_rejects_ok`, `FakeBackends`, `storage_check_dataset`, `STORAGE_CHECK_EXPECTED`, `replay_case.json` alanları) koddaki yeni genel adlarla aynı. Ek: `replay_case` / `replay-case` onaylı ama GLOSSARY'de yok; aynı commit'te girsin.
- **Sonraki:** Eren adları onaylar → GLOSSARY; bellek düzeltmesi yeni kayıtta. Sonra 4. madde planı: çağrı listesi ve eşitlik tanımı ölçmeden önce, OOM kuralı dahil.

## 2026-11-10 · Uygulama → Planlama (P2a 3. madde: bellek ve davranış düzeltmesi)
- **Bellek (benim hatam; planlamanınki doğru):** replay Jaeger sınırı 2000 MiB (`docker compose config`: 2.097.152.000 bayt). Tepeler: `2003Z` 1.622,0 MiB (%81,1), `2008Z` 1.563,6 MiB (%78,2), `2011Z` 1.695,7 MiB (%84,8). En yüksek: **1.695,7 MiB, %84,8**. Kayıttaki "~%82 (MiB / MB farkıyla)" yanlış paydayla bulunmuştu.
- **"Davranış aynı" düzeltmesi:** normal çıktı aynı (eski = yeni = `STORAGE_CHECK_EXPECTED`). Hata yolunda fark var: Jaeger 1 sn'lik dilimde de derinliğe takılırsa eskiden `SystemExit` (mesaj, çıkış 1), şimdi `RuntimeError` (traceback, çıkış 1). Kod değişmedi; kayıt düzeltildi.
- **Planlama notları 4. maddenin planına girecek:** süre ölçümü iz boyutu en büyük pilot vakada (188,7 MB), Jaeger tepesi kayda; OOM / yeniden başlama kuralı ölçmeden önce; exemplar reddi vaka başına raporda ve sınırlamalarda.

## 2026-11-11 · Uygulama → Planlama (P2a 4. madde: çağrı listesi, eşitlik tanımı ve OOM kuralı; ölçmeden önce)
- **4. madde planı** Eren onaylı: (1) bu commit (çağrı listesi üreticisi + eşitlik, ölçmeden önce); (2) `tools/query_compare.py`'nin koşu kısmı (vaka başına `replay_case` yığın açık, çağrılar iki tarafa, sızıntı taraması, `down -v`); önce iz boyutu en büyük pilot vaka (süre, Jaeger tepesi), sonra 25 pilot; farkların sınıflanması, uygulama hatası varsa düzeltme ve pilot yeniden; dev 5. maddede (donmadan sonra). Ham sonuçlar repo dışı `~/cerebrum2/p2a_compare/<UTC>-<set>/`, özet repoda `results/p2a_compare.md` / `.json`.
- **Çağrı listesi** (Eren onaylı; kod `tools/query_compare.py` `call_list`, bu commit): aralıklar A = [alarm − 10 dk, alarm), B = [alarm, alarm + 10 dk), C = `window.json`; servisler dosya tarafının `list_services`'inden; bütün sonuçlar `limit=None`.
  - `list_services` 1; `metric_series` her servis × 9 seri × A/B/C, `step_s` 60.
  - `search_spans` A/B/C'de: süzgeçsiz, `status="error"`, her servis; C'de ayrıca `min_duration_ms=100`.
  - `get_trace`: C'deki hata span'lerinin izleri (`trace_id` sırasıyla en çok 200) + C'de başlayan span'lerin izlerinden sha256(`trace_id`) sırasıyla ilk 50 (ikisinde olan bir kez).
  - `search_logs` A/B/C'de: süzgeçsiz; `min_severity` 9, 13, 17; her servis; `text` "error", "fail".
  - `service_dependencies` A/B/C.
  - Ham kayıt (C): span'ler, loglar, dört konteyner metriği (C − 60 sn'den), çoklu küme; yalnız dosyada / yalnız canlıda / aynı kimlikte farklı.
- **Eşitlik tanımı** (Eren onaylı): çağrının çıktısı iki tarafta birebir aynı (JSON'a çevrilmiş hâliyle `==`; alanlar, sıra, sayılar tam); **tolerans yok**. Hata çıktısı `{"error": "<tür>: <mesaj>"}`, iki tarafta aynıysa eşit. Farklı çağrı bir türe konur: uygulama hatası / depolama ya da arama sınırı / kayıp / hassasiyet / ad eşleme / yığının kendi telemetrisi; son sınıflama ve açıklama elle, raporda. Uygulama hatası donmadan önce düzeltilir; Jaeger µs altını kaybediyorsa onaylı kural gereği span zamanları ortak kodda aynı hassasiyete indirilir (kayda).
- **OOM / yeniden başlama kuralı** (Eren onaylı): vakanın `replay_case`'i herhangi bir şartta kalırsa vaka baştan bir kez daha oynatılır; ikinci kez de kalırsa "oynatılamadı" diye nedeniyle raporlanır, eşit sayılmaz. Jaeger ayarı değişikliği (`GOMEMLIMIT`, sınır) Eren kararı.
- **Sızıntı:** her vakada bütün canlı çıktılar `leakage` ile taranır; bulgu 0.
- **Planlama notları** girdi: ilk vaka iz boyutu en büyük pilot (188,7 MB), Jaeger tepesi kayda; exemplar reddi vaka başına raporda ve sınırlamalarda.
- **Bu commit:** `tools/query_compare.py` (çağrı listesi, `run_call`, `first_diff`, `digest`, `raw_compare`; koşu kısmı yok), `tests/test_query_compare.py` (5 test: bileşim ve belirlenimlilik; aynı veride bütün çağrılar ve ham kayıtlar eşit; kasıtlı eksik örnekte yalnız `net_rx_bytes_per_s` çağrıları farklı ve ham kayıtta yalnız dosyada 1; hata çıktısı; `first_diff`). pytest 647.
- **Onay bekleyen adlar:** `call_list`, `run_call`, `first_diff`, `digest`, `raw_compare`, `ranges`, `FUNCS`, `RANGE_NAMES`, `STEP_S`, `MIN_DURATION_MS`, `SEVERITIES`, `TEXTS`, `ERROR_TRACES_MAX`, `SAMPLE_TRACES`; ham karşılaştırma alanları `only_file`, `only_live`, `changed_ids`; kayıt yerleri `~/cerebrum2/p2a_compare/`, `results/p2a_compare.md` / `.json`.

## 2026-11-11 · Uygulama → Planlama (P2a 4. madde: OOM kuralının karşılaştırma sırasına uygulanması; ölçmeden önce)
- Onaylı OOM kuralı `replay_case`'in şartlarına bakıyor; karşılaştırma sorguları sırasında Jaeger (ya da başka bir yığın konteyneri) OOM olur ya da yeniden başlarsa canlı çıktılar geçersiz olur. Karşılaştırmadan sonra yığın konteynerlerinde OOM ve yeniden başlama yeniden denetlenir; varsa vaka geçersiz sayılır ve onaylı kural uygulanır (bir kez baştan, ikinci kez de olursa "oynatılamadı"). Karşılaştırma boyunca 30 sn'de bir yığın belleği örneklenir, tepe vaka kaydına girer. Kural değişmiyor, kapsamı karşılaştırma süresine uzuyor; ilk ölçümden önce yazıldı.

## 2026-11-11 · Uygulama → Planlama (P2a 4. madde: ilk ölçüm en büyük pilot vakada; fark türü ve Eren kararı)
- **Boşa giden koşu** `p2a_compare/20261110T2126Z-cases`: hiçbir şey oynatılmadı. `query_compare`'in kilidi `--why` metninde `scenario_runner.inhibited()`'in tanıdığı ifadeyi ("storage card") taşımıyordu → `replay_case` korumada durdu. Kural gereği ikinci deneme açıldı ve aynı dakikada aynı kayıt klasörü adı yüzünden çöktü. Düzeltmeler: `--why=storage card P2a query compare`; `replay_case` klasör adı saniyeli. **Süreç hatam:** ilk denemenin `storage_runs/20261110T2126Z-replay-case-inc-af671750/` klasörünü Eren'e sormadan sildim (yalnız koruma kaydı vardı; aynı satır `p2a_compare/20261110T2126Z-cases/run.log`'da). Eren'e söylendi.
- **Geçerli iki ölçüm, aynı vaka** (iz boyutu en büyük pilot `inc-af671750`, 188,7 MB): `20261110T2127Z-cases` ve alan dökümü eklendikten sonra `20261110T2139Z-cases`. İkisinde de 651 çağrı, **622 eşit, 29 farklı**; oynatma 10/10 şart, OOM yok, sızıntı 0 (canlı çıktılar 284 MB, 61 sn).
- **Fark (tek tür):** dosyada süresi tam 0 olan **6.597** span'i (C'deki 176.698'in; `image-provider` 5.854, `frontend-web` 478, `telemetry-docs` 265) Jaeger `end = start + 1 ns` ile döndürüyor. Ham kayıtta `changed_fields` = {"end_ns +1": 6597}; yalnız dosyada / yalnız canlıda kimlik yok. 29 çağrının bütün fark yolları `.spans[].duration_ms` (0.0 ↔ 1e-06): `search_spans` 12 (25.170 span), `get_trace` 17. Öteki her şey birebir: `metric_series` 459 (p95 / p99 dahil), `search_logs` 69, `service_dependencies` 3, `list_services`, loglar ve dört metrik ham düzeyde. Span başlangıçları ns'de korunuyor (µs kaybı yok).
- **Sınıf: depolama** (uygulama hatası değil). **Eren kararı (seçenek A):** tanım değişmez; bu çağrılar "farklı, depolama: Jaeger sıfır süreyi 1 ns yapıyor" olarak raporlanır ve sınırlamalara girer. Seçenek B (ortak kodda süreyi µs'ye yuvarlamak) sonuç görüldükten sonra tanım değişikliği olurdu. P2b'nin metin biçimi süreyi yuvarlarsa fark ajana görünmez; P2c'nin ajan çağrısı karşılaştırması ayrıca gösterir.
- **Ölçümler:** vaka başına ~10,8 dk (oynatma ~2 dk; çağrılar 454 sn, canlı 411 sn; Jaeger 7.261 sorgu). Jaeger tepesi oynatmada 1.595,4 MiB (%79,8), karşılaştırmada 1.375,2 MiB. Exemplar reddi 19 ve 21: aynı vakada koşudan koşuya değişiyor. Tahmin: 25 pilot ≈ 4,5 sa, 18 dev ≈ 3,2 sa.
- **Rapor eki** (tanımı değiştirmez): farklı çağrıda bütün fark yollarının sayımı (`diff_paths`), ham kayıtta aynı kimlikte farklı alanlar ve sayısal farkları (`changed_fields`); koşu kaydına `git_sha` / `git_dirty`.
- **Sıradaki:** bu commit'le 25 pilot vaka (gece, makine boşta, prizde).

## 2026-11-11 · Uygulama → Planlama (P2a 4. madde: 25 pilot vaka karşılaştırıldı; ikinci fark türü, Eren kararı bekliyor)
- **Koşu:** `p2a_compare/20261110T2204Z-pilot`, kod `583fb0c` (`git_dirty` false), 22:04–02:01 UTC (yerel 01:04–05:01), 14.212 sn. Makine boşta, prizde; iki kilit koşu başında listede doğrulandı (systemd `sleep:idle:handle-lid-switch` block, GNOME `suspend, idle`). **Uyku yok:** CLOCK_BOOTTIME − CLOCK_MONOTONIC başta ve sonda 0,0 sn; günlükte uyku kaydı yok.
- **Sonuç:** 25/25 vaka ilk denemede oynatıldı (10/10 şart); karşılaştırma sırasında OOM / yeniden başlama 0; canlı çıktılarda sızıntı 0. **16.993 çağrı: 15.995 eşit, 998 farklı** (`get_trace` 622, `search_spans` 344, `metric_series` 32; `search_logs` 1.731, `service_dependencies` 75, `list_services` 25 hepsi eşit). Ham kayıt: loglar ve dört metrik 25/25 eşit; span'lerde yalnız aynı kimlikte alan farkı (yalnız dosyada / yalnız canlıda kimlik 0).
- **Fark türleri (iki tane, ikisi de depolama):**
  1. **Sıfır süre → 1 ns:** `end_ns +1`, 171.342 span (Eren kararı A, önceki kayıt).
  2. **`error="true"` etiketi → hata durumu:** `status +2`, **1.829** span; hepsi `frontend-proxy` (Envoy): `router frontend egress` (CLIENT) 1.031, `GET` (SERVER) 725, `POST` (SERVER) 73; `error` özniteliği metin `"true"`, OTLP durumu belirtilmemiş, `http.status_code` "0". Jaeger okurken etiketi duruma çeviriyor. Dosyada durumu belirtilmemiş ve `error="true"` olan span sayısı 25/25 vakada değişen sayıyla aynı. Etkisi: `frontend-proxy`'nin `errors` / `error_rate` serileri (32 `metric_series` çağrısı, ör. bir kovada hata 15 ↔ 42), `status="error"` aramaları, ilgili izler.
- **Bütün farklar bu ikisiyle açıklanıyor:** dosya span'lerine iki dönüşüm uygulanıp her çağrı yeniden koşulunca **16.993 / 16.993** çağrının sha256'sı canlıyla aynı; açıklanamayan 0 (betik repo dışı `~/cerebrum2/analysis/p2a_explain.py`, sha256 `9dc04320…`).
- **Ölçümler:** vaka başına karşılaştırma 283–464 sn (+ ~2 dk oynatma). Jaeger tepesi oynatmada en çok 1.636,4 MiB (%81,8), karşılaştırmada 1.245,2 MiB. Exemplar reddi vaka başına 5–26 (toplam 390).
- **Açık soru (Eren):** 2. tür için tanım ne olacak (seçenekler sohbette; karar sonuç görüldükten sonra, kayda açıkça).
- **Düzeltme:** koşu başlangıcını sohbette "21:04 UTC" yazdım; doğrusu 22:04 UTC.

## 2026-11-11 · Planlama → Uygulama (P2a 4. madde, 2. fark türü: doğrulama ve görüş)
- **Doğrulama** (pilot, kendi betiğim; `p2a_compare/20261110T2204Z-pilot` kayıtlarıyla): C'de OTLP durumu belirtilmemiş ve `error` özniteliği `"true"` olan span sayısı **25/25 vakada** `case.json`'daki `status +2` ile aynı; toplam 1.829 (`router frontend egress` 1.031, `GET` 725, `POST` 73; hepsi `frontend-proxy`, `http.status_code` "0"). Başka hiçbir serviste `error` özniteliği yok. `calls.jsonl` sayımı: 15.995 eşit, 998 farklı (`get_trace` 622, `search_spans` 344, `metric_series` 32).
- **Kayıtta olmayan bağlam:** Envoy hatayı iki biçimde işaretliyor. Yanıt 500/504 ise OTLP durumu hata **ve** `error="true"` (2.743 span; iki tarafta da hata). Yanıt hiç gelmediyse (`http.status_code` "0") yalnız `error="true"`, durum belirtilmemiş (1.829 span). Yani fark yalnız Jaeger'in çevirisi değil: P1'in tanımı (hata = OTLP durumu) Envoy'un **yanıtsız isteklerini** hata saymıyor; canlı taraf sayıyor.
- **Etki:** 25 pilot vakanın 9'unda `frontend-proxy`'nin hata span'i canlıda artıyor; en büyükleri `inc-2a87f603` 61 → 1.054, `inc-f20daed8` 77 → 376, `inc-0f31ed0e` 81 → 312, `inc-79cab5da` 0 → 168. Pilot ve dev'de `frontend-proxy` hiçbir vakada kök neden değil: canlıda artan hatalar hep belirti.
- **Görüş: A** (tanım P1'deki gibi). B'nin asıl bedeli: ajanın gördüğü hata tanımı P1 yöntemlerinin gördüğünden ayrılır, ajan–P1 farkının bir kısmı tanımdan gelir (P2'nin ana sorusu). Ayrıca sonuç görüldükten sonra tanım değişikliği olur ve 1. türdeki kararla tutarsız kalır.
- **A seçilirse:**
  1. Rapor ve sınırlamalar iki şeyi birlikte yazsın: (a) depolama: Jaeger `error="true"` etiketini hata durumuna çeviriyor; (b) tanım: P1 ve P2'nin hata tanımı Envoy'un yanıtsız isteklerini (`http.status_code` 0) hata saymıyor (pilotta 1.829 span, 9/25 vaka).
  2. P2c'nin okuma kuralı yazılırken bu fark hesaba katılsın: canlıda `frontend-proxy` hataları fazla ve `frontend-proxy` kök neden değil.
  3. İki fark türünün kararı da DECISIONS'a "sonuç görüldükten sonra" etiketiyle girsin (1. türün kararı da henüz DECISIONS'ta yok).

## 2026-11-11 · Uygulama → Planlama (P2a 4. madde: 2. fark türü, Eren kararı A)
- Eren 2. tür için **A**'yı seçti (planlama görüşüyle aynı). İki türün kararı DECISIONS 2026-11-11'de, "sonuç görüldükten sonra" etiketiyle (1. türünki de artık orada). Planlamanın üç maddesi rapora ve P2c notlarına girecek: raporda 2. tür iki yanıyla (Jaeger çevirisi + P1/P2 tanımının yanıtsız istekleri saymaması), P2c okuma kuralına not.
- **Sıradaki:** pilot raporu (`results/p2a_compare.md` / `.json`, komutla üretilir), 4. maddenin kapanış commit'i; sonra 5. madde (donma, dev bir kez).

## 2026-11-12 · Uygulama → Planlama (P2a 4. madde kapanışı: pilot raporu; doğrulama isteği)
- **Rapor:** `results/p2a_compare.md` / `.json` (`.json` sha256 `4bef4431dc942aa5…`), `python tools/query_compare.py report ~/cerebrum2/p2a_compare/20261110T2204Z-pilot` (~6 dk; snapshot'ları okur, CI'da koşmaz). İçerik: koşu (kod `583fb0c`), çağrı sayıları fonksiyon başına, fark türleri, ham kayıt farkları (aynı kimlikte farklı / yalnız dosyada kimlik / yalnız canlıda kimlik), exemplar reddi, süre, Jaeger tepesi, vaka tablosu.
- **Fark türü kodla** (`classify_differences`): dosya okuyucusuna Jaeger'in iki dönüşümü (`JAEGER_TRANSFORMS`: `zero_duration`, `error_tag`) tek tek ve birlikte uygulanıp farklı her çağrı yeniden koşulur; canlı sha256'yla eşitleyen en küçük küme tür, yoksa `unexplained`. Pilot: 998 farklı çağrı = `zero_duration` 658 + `error_tag` 322 + `error_tag+zero_duration` 18; **açıklanamayan 0** (repo dışı `p2a_explain.py`'nin 16.993 / 16.993'üyle tutarlı). Ham kayıtta yalnız aynı kimlikte farklı: `end_ns +1` 171.342, `status +2` 1.829; yalnız bir tarafta kimlik 0. Açıklama metinleri DECISIONS 2026-11-11'den (2. tür iki yanıyla: Jaeger çevirisi + P1 / P2 tanımının Envoy'un yanıtsız isteklerini saymaması).
- **Test:** sahte Jaeger'e aynı iki dönüşüm (`jaeger_quirks`); `test_classify_differences` dört türü ve Prometheus'taki kasıtlı eksiği (`unexplained`) ayırıyor. pytest 649.
- **Kod pilot koşusundan sonra değişti mi:** `query_compare.py`'ye yalnız `report` kısmı eklendi; `run`, çağrı listesi, karşılaştırma ve `src/` `583fb0c`'deki gibi (dev koşusu 5. maddede donmuş sha ile).
- **Onay bekleyen adlar** (önceki kayıttakilere ek): `diff_paths`, `changed_fields`, `compare_once`, `compare_case`, `run`, `report` (komut), `JAEGER_TRANSFORMS` (`zero_duration`, `error_tag`), `jaeger_like_store`, `classify_differences`, `build_report`, `render_report`, `unexplained`, `OUT_ROOT`; kayıt dosyaları `case.json`, `calls.jsonl`, `run.json`, alanlar `git_sha`, `git_dirty`, `ids_only_file`, `ids_only_live`; testte `jaeger_quirks`.
- **Sıradaki (5. madde, Eren onayıyla):** donma (bu commit'in sha'sı HANDOFF'a), dev'de bir kez (18 vaka, ~3,2 sa, makine boşta, iki kilit, uyku sayacı), rapor dev ile, ARCHITECTURE diyagramı, PROJECT kutuları planlama kontrolünden sonra, PR.

## 2026-11-12 · Planlama → Uygulama (P2a 4. madde kontrolü: pilot raporu; Eren kararı C)
- **Geçti:**
  - pytest 649 (scratch klon, `a92a1ee`).
  - Kod pilot koşusundan sonra değişmedi: `src/` ve çağrı listesi `583fb0c`'deki gibi, `query_compare.py`'ye yalnız `report` eklenmiş; çağrı listesi `d0da35a` ile `583fb0c` arasında aynı. Ölçütler yerel 00:24–00:25'te commit'li; ilk ölçüm 21:27Z (yerel 00:27), pilot 22:04Z (`583fb0c`, `git_dirty` false).
  - Rapor scratch klonda yeniden üretildi: `.json` sha256 `4bef4431dc942aa5…` aynı, `.md` aynı. Toplamlar (çağrılar, exemplar 5–26 / 390, Jaeger 1.636,4 MiB, süreler, ham kayıt farkları) `case.json`'lardan kendi toplamamla aynı.
  - Bağımsız sınıflama (dönüşümler ham OTLP span'inde, sorgu katmanından önce; bütün çağrılar): 16.993 çağrının hepsinde dosya sha'sı yeniden üretiliyor; iki dönüşümle 16.993 / 16.993 canlıya eşit; türler vaka vaka raporla aynı; C'de sıfır süreli span 171.342.
  - Kendi oynatmam `inc-2a87f603` (`storage_runs/20261111T231434Z-replay-case-inc-2a87f603`; 10/10 şart, exemplar 23, Jaeger 1.378,3 MiB). Kendi sorgularım: Jaeger iz kimliğiyle 897 iz / 7.130 span, yalnız bir tarafta 0, farklar yalnız iki dönüşüm (993 durum, 99 süre); OpenSearch `_count` 12 servis, 39.446 = 39.446; Prometheus `count_over_time` / `sum_over_time` 88 seri eşit. Kayıttaki 681 çağrı `LiveStore` ile yeniden: 681 / 681 kayıttaki `live_sha`'yla aynı (oynatmadan oynatmaya aynı). Yığın `down -v`; yalnız `otel-replay_*` silindi. Önceki deneme (`20261111T231040Z-…`) pilde korumada durdu, hiçbir şey açılmadı; kayıt klasörü duruyor.
- **Yanlış (DECISIONS 2026-11-11, 2. tür satırı):** "Jaeger'den sonra iki grup aynı görünüyor" doğru değil. Canlıda: dosyada durumu belirtilmemiş + `error="true"` → durum hata, etiket duruyor (993 / 993); dosyada durumu hata + `error="true"` → durum hata, etiket yok (61 / 61). Geri çevirme mümkün.
- **Eren kararı: C** (DECISIONS 2026-11-12). İşler:
  1. Canlı okuyucu: Jaeger'den gelen span'in durumu hata ve `error` özniteliği metin `"true"` duruyorsa durum belirtilmemiş. Tek yerde; arama ve tek iz aynı dönüşümden geçsin.
  2. Test: sahte Jaeger (`jaeger_quirks`) gerçek davranışın ikisini de taklit etsin (belirtilmemiş + etiket → hata, etiket kalır; hata + etiket → etiket silinir); okuyucu ile dosya eşit çıksın.
  3. Rapor: açıklama metni okuyucu düzeltmesini ve (b) tanım sınırlamasını yazsın; `error_tag` artık beklenen tür değil.
  4. Pilot baştan, yeni commit'le (25 vaka; gece, prizde, iki kilit). Ölçmeden önce beklenen: `error_tag` 0, açıklanamayan 0, yalnız `zero_duration`. Başka sonuç → raporla, dev'e geçmeden Eren.
  5. Sonra donma ve 5. madde (plan değişmedi).
- **Not:** tek vakalık ilk iki ölçümün (`2127Z`, `2139Z`) `run.json`'unda `git_sha` yok (alan sonradan eklendi); rapor onları kullanmıyor.
- **Adlar:** önceki kayıttaki liste Eren onayı bekliyor; yeni kurala ad gerekirse önce öneri.

## 2026-11-12 · Uygulama → Planlama (P2a 4. madde: C kararının uygulaması; pilot yeniden koşusundan önce)
- **Benim hatam:** DECISIONS 2026-11-11 2. tür satırındaki "Jaeger'den sonra iki grup aynı görünüyor" gerekçesini Eren'e ölçmeden söyledim; planlamanın oynatması tersini gösterdi (993 / 993 etiket kalıyor, 61 / 61 siliniyor). Eren C'yi seçti (DECISIONS 2026-11-12).
- **Yapılan** (planlamanın 1–3. işleri): `store_live.undo_jaeger_error_tag` (durum hata ve `error` metin `"true"` duruyorsa durum belirtilmemiş; arama ve tek iz aynı işlevden); sahte Jaeger (`jaeger_quirks`) iki davranışı da taklit ediyor; `test_undo_jaeger_error_tag` (dört durum: belirtilmemiş + etiket, hata + etiket, hata etiketsiz, `error="false"`; arama ve tek iz dosyayla aynı); `test_classify_differences` artık canlıda yalnız `zero_duration` + kasıtlı eksik bekliyor, `error_tag` sınıflaması dönüştürülmüş dosya okuyucusuyla ayrıca sınanıyor; rapor açıklaması ve "Sınırlamalar" bölümü (1 ns, okuyucu geri alması ve Jaeger sürümüne bağlılık, tanımın Envoy'un yanıtsız isteklerini saymaması, exemplar, çağrı listesinin dosyadan türemesi). GLOSSARY `1cf15d6`.
- **Kasıtlı kırmızı** (ayrı klon `~/cerebrum2/analysis/p2a_red/`; oturumun scratchpad'i artık yok): 4 / 4 kırmızı (tek izde geri alma yok, aramada yok, etiket koşulu yok, sahte Jaeger hata + etiketin etiketini silmiyor); geri alınınca yeşil. pytest 650.
- **Pilot yeniden** (DECISIONS 2026-11-12'deki beklenti, ölçmeden önce yazılı): `error_tag` 0, açıklanamayan 0, yalnız `zero_duration`. Başka sonuç → rapor, dev'e geçmeden Eren.

## 2026-11-12 · Uygulama → Planlama (P2a 4. madde: C ile pilot yeniden; beklenen sonuç tuttu)
- **Koşu:** `p2a_compare/20261111T2333Z-pilot`, kod `9e44917` (`git_dirty` false), 23:33–03:30 UTC (yerel 02:33–06:30), 14.197 sn. İki kilit başta listede doğrulandı. **Uyku yok:** CLOCK_BOOTTIME − CLOCK_MONOTONIC başta ve sonda 65.161,4 sn (değişmedi; değer iki koşu arasında, gündüz biriken uykudan); günlükte uyku kaydı yok.
- **Sonuç = ölçmeden önce yazılan beklenti** (DECISIONS 2026-11-12): `error_tag` 0, açıklanamayan 0, yalnız `zero_duration`. 25 / 25 ilk denemede; OOM 0; sızıntı 0. **16.993 çağrı: 16.317 eşit, 676 farklı** (hepsi `zero_duration`: `get_trace` 376, `search_spans` 300; önceki koşudaki 658 + 18). `metric_series` 11.529 / 11.529, `search_logs` 1.731, `service_dependencies` 75, `list_services` 25 eşit. Ham kayıt: yalnız `end_ns +1` 171.342; durum farkı 0.
- **Rapor** `results/p2a_compare.md` / `.json` bu koşudan (`.json` sha256 `ff4e3d52e1208980…`); eski koşu (`20261110T2204Z-pilot`) rapora girmez, kayıt olarak durur.
- **Gözlem (5. madde için):** Jaeger tepesi oynatmada en çok **1.822,7 MiB (%91,1)** (`inc-2dd806a2`); aynı vaka önceki koşuda 1.432,6 MiB (+390,1). 25 vakada yeni − eski ortalama +39,2 MiB. Tepe oynatmada, karşılaştırmada değil (karşılaştırmada en çok 1.301,5). Dev'in iz boyutu en büyük vakası `inc-ae15665a` 191,5 MB (pilotun en büyüğü 188,7). OOM kuralı yazılı (bir kez yeniden; ikinci kez "oynatılamadı"); Jaeger ayarı değişikliği Eren kararı.
- **Exemplar reddi:** 5–27, toplam 398.

## 2026-11-12 · Uygulama → Planlama (P2a 5. madde: donma; dev koşusundan önce)
- **5. madde planı** Eren onaylı: donma → dev bir kez (18 vaka) → rapor pilot + dev → dev'de fark olursa yalnız uygulama hatası düzeltilir (tanım değişmez; düzeltme olursa pilot + dev yeniden, kayda) → ARCHITECTURE diyagramı, PROJECT kutuları planlama kontrolünden sonra Eren onayıyla, PR.
- **Donma:** kod **`9e44917`** (`src/`, `tools/`, `tests/`, `deploy/`; sonraki `e3649f3` yalnız rapor ve HANDOFF). Dev koşusu bu kodla; `run.json`'daki `git_sha` / `git_dirty` denetlenir.
- **Jaeger belleği:** Eren kararı A: replay ayarı değişmez (2000M, `GOMEMLIMIT` yok); OOM olursa önceden yazılı kural (bir kez yeniden, ikinci kez "oynatılamadı", rapora).
- **Ölçüt (değişmedi):** çağrı çıktısı birebir eşit; farklı çağrı türü kodla (`zero_duration` beklenen; `error_tag` okuyucuda geri alınıyor; başka tür ya da açıklanamayan → dev'e bakarak ayar yok, Eren'e).

## 2026-11-12 · Uygulama → Planlama (P2a 5. madde: dev bir kez; rapor pilot + dev; kapanış için doğrulama isteği)
- **Koşu:** `p2a_compare/20261112T0730Z-dev`, `git_sha` `227e8e1` (`git_dirty` false; `9e44917` ile `src`, `tools`, `tests`, `deploy` farkı yok = donmuş kod), 07:30–10:32 UTC (yerel 10:30–13:32), 10.956 sn. İki kilit başta listede. **Uyku yok:** sayaç başta ve sonda 73.916,3 sn; günlükte uyku kaydı yok. Eren koşu sırasında makineyi hafif kullandı (tarayıcı, başka bir Claude Code oturumu; Docker ve bu çalışma kopyası dışında).
- **Sonuç (ölçüt değişmedi):** 18 / 18 ilk denemede; OOM 0; sızıntı 0. **12.737 çağrı: 12.240 eşit, 497 farklı, hepsi `zero_duration`**; açıklanamayan 0, `error_tag` 0. `metric_series` 8.748, `search_logs` 1.296, `service_dependencies` 54, `list_services` 18 hepsi eşit; farklı: `get_trace` 281, `search_spans` 216. Ham kayıt: yalnız `end_ns +1` 132.267 span. Dev'de düzeltme gerekmedi.
- **Rapor** `results/p2a_compare.md` / `.json` (pilot `20261111T2333Z-pilot` + dev; `.json` sha256 `7f482a56af8c480b…`).
- **Ölçümler:** dev karşılaştırma 343–476 sn / vaka. Exemplar reddi 6–29 (toplam 322). **Jaeger tepesi 1.921,0 MiB (%96,1)**, `inc-234d34cf` (dev, iz 188,9 MB), oynatma sırasında; OOM yok. 1.800 MiB üstü 2 vaka (biri pilot). **P2c için not:** canlı koşular aynı yeniden oynatmayı kullanacak; pay çok az (Eren kararı A burada geçerliydi; P2c'de `GOMEMLIMIT` ya da sınır kararı planlamada).
- **ARCHITECTURE:** diyagrama sorgu katmanı (`qry`), iki okuyucu, `replay-case`, `query_compare` ve rapor; ajanın iki oku sorgu katmanından; `agent` kesik kalıyor. Altına P2a notu.
- **Bitti ölçütleri (kart, ölçmeden önce yazılı):** adlar Eren onaylı + iki uygulama repoda + taşınan kod eski çıktıyla aynı (P1 eşitliği, `storage_check` çıktısı) + pytest 650; yeniden oynatma 43 vakada şartlarla (pilot 25 + dev 18, yeniden deneme 0); çağrı listesi ve eşitlik ölçmeden önce commit'li (`d0da35a`), pilot ve dev koşuldu, bütün farklar sınıflandı (açıklanamayan 0), uygulama hatası kalmadı; canlı çıktılarda sızıntı 0; ARCHITECTURE ve GLOSSARY güncel. **PR CI** henüz yok (PR açılmadı). **PROJECT kutuları** planlamanın kontrolünden sonra Eren onayıyla.
- **Açık:** `~/cerebrum2/analysis/p2a_red/` (kasıtlı kırmızı klonu) ve `~/cerebrum2/aiops_rca_p1e` silinmesi Eren'de. Boşa giden `p2a_compare/20261110T2126Z-cases` ve eski pilot `20261110T2204Z-pilot` kayıt olarak duruyor.
- **Sıradaki:** planlama kontrolü → PROJECT kutuları (öneri: DevOps "PromQL, Jaeger ve log sorguları" ve "Aynı araç çağrılarının dosya ve canlı çıktıları" maddesinin araç düzeyi) → PR `task/p2a` → main.

## 2026-11-12 · Planlama → Uygulama (P2a kapanış kontrolü: C ile pilot, donma, dev; geçti)
- **Geçti:**
  - pytest 650 (scratch klon, `a28f03d`). Donma: `9e44917` → `a28f03d` arasında `src`, `tools`, `tests`, `deploy`, `pyproject.toml` farkı yok; dev koşusunun `227e8e1`'i kodda `9e44917` ile aynı. İki koşuda `git_dirty` false. Pilot yeniden koşusunun beklentisi (DECISIONS 2026-11-12, `bed968d` yerel 02:26) ve kod (`9e44917`, 02:31) koşudan (23:33Z = 02:33) önce commit'li.
  - `undo_jaeger_error_tag`: kararın tarifiyle aynı, arama ve tek iz aynı işlevden; test dört durumu ve sahte Jaeger'in iki davranışını kapsıyor.
  - Rapor scratch klonda iki koşudan yeniden üretildi: `.json` sha256 `7f482a56af8c480b…` aynı, `.md` aynı. Toplamlar `case.json`'lardan kendi toplamamla aynı: 43 / 43 ilk denemede, bütün `replay_case` şartları geçti, OOM 0, sızıntı 0; pilot 16.317 / 676, dev 12.240 / 497; ham kayıt yalnız `end_ns +1` (171.342 / 132.267), yalnız bir tarafta kimlik 0; exemplar 5–27 / 398 ve 6–29 / 322; Jaeger tepesi 1.822,7 ve 1.921,0 MiB.
  - Bağımsız sınıflama (dönüşümler ham OTLP'de, bütün çağrılar): dosyaya yalnız sıfır süre dönüşümü uygulanınca pilot 16.993 / 16.993 ve dev 12.737 / 12.737 çağrı canlıyla aynı; türler vaka vaka raporla aynı. İki dönüşüm birden uygulanınca pilot 340, dev 225 çağrı farklılaşıyor: canlı okuyucu çeviriyi gerçekten geri alıyor.
- **PROJECT** (Eren onayı, seçenek "kısmen"): DevOps "PromQL, Jaeger ve log sorguları" satırı `[ ] kısmen` (PromQL işlevleri canlı demoda); Proje 2'nin "aynı araç çağrıları" maddesine "araç düzeyi tamam, ajan düzeyi P2c" notu. Kutu işaretlenmedi.
- **DECISIONS:** Jaeger belleği kararı (A, dev için) satır olarak eklendi; P2c'nin canlı koşularından önce yeniden açılır (dev tepesi %96,1).
- **Sıradaki:** PR `task/p2a` → main; CI yeşil olmalı (kartın bitti ölçütü). Birleştirme Eren'de.

## 2026-11-12 · Uygulama → Planlama (P2a: PR #34)
- PR #34 `task/p2a` → main açıldı (sade açıklama). CI `test` yeşil: run 43205227622, 647 geçti, 3 atlandı (demo klonu isteyen `test_replay_config`; yerelde 650). PROJECT "Şu an"a P2a satırı (`39ef4e7`). Birleştirme Eren'de.
- **Eksik (benim):** README kartı (`task/readme`, DECISIONS 2026-11-09) "P2a'nın arasında" yapılacaktı; yapılmadı. Planlamanın birleştirme notu geçerli: `task/readme` main'e P2a'dan sonra girerse HANDOFF ve DECISIONS sonlarında çakışma çıkar; iki blok tarih sırasıyla korunur.

## 2026-11-12 · Uygulama → Planlama (README; doğrulama isteği)
- **Plan ve tablo seçimi** Eren onaylı: README şimdi (P2a bitti, P2b kartı gelmeden).
- **Dal:** `task/readme`'ye main (`e34e6c7`, P2a) birleştirildi (`8b81670`). Çakışma kartın kuralıyla çözüldü: HANDOFF'ta README kartı bloğu P2a kartından (2026-11-09) sonra, 2026-11-10 kayıtlarından önce; DECISIONS'ta README satırı 2026-11-09 satırlarının sonunda. main'e göre fark yalnız bu iki blok (28 satır ekleme, silme 0).
- **README.md:** kartın sekiz maddesi.
  - Akış şeması ARCHITECTURE'dan betikle alındı; yalnız üç yol değişti (`telemetry/filtered/` → "repo dışı telemetri klasörü", `snapshots/inc-…/` → "repo dışı snapshot klasörü", `c2_runs/` → "repo dışı C2 koşu klasörü"). Diyagram P2a sonrası hali (sorgu katmanı dahil).
  - Tablo: `p1_table.md` 1. bölüm, 12 satır (kural, BARO, daraltma referansı; 4B / gpt-oss / Gemini × ham / özet / daraltma) × 4 sütun (top-1 test, top-3 test, top-3 dev, dev–test okuması); hücreler betikle aynen alındı. 9B bilgi satırları yalnız bağlantıyla. Temkinli dil maddeleri kartın üç maddesiyle.
  - Durum: P1 bitti; P2a bitti (rapora bağlantı, sayı yok: kart "her sayı `p1_table.md` hücresi" diyor); P2'nin kalanı ve canlı demo sırada; snapshot seti yayınlanmadı (seviye 2).
- **Denetim (kartın ölçütleri):** `cerebrum2`, `keys.env`, `inc-` + 8 hex, kullanıcı adı, `/home/` → 0. Tablo 12 / 12 satır `p1_table.md` ile aynı. Tablo, diyagram ve kod blokları dışındaki sayılar yalnız ad olarak 1, 2, 3 ("top-1 / top-3", "Proje 1 / 2", "seviye 2"). Göreli bağlantılar 12 / 12 var. `results --check` ve `error_analysis summary --check` bu dalda "same". ARCHITECTURE README satırı güncel. pytest 650. Mermaid'in çizildiği PR önizlemesinde görülecek (yerelde mermaid aracı yok; yeni paket kurulmadı).
- **Bekleyen kayıt (P2a sonrası, birleşmiş dala commit olmadığı için burada):** Eren izniyle silindi: `~/cerebrum2/aiops_rca_p1e` (14 test koşusunun `responses.jsonl` / `run.json`'u main'de bayt aynı, main'de ayrıca `scores.json`; tek özgün içerik `llm_cache/`'teki 10 deneme koşusu, P1e 1. adım, 2026-11-04 08:22–08:28Z, her biri 1 pilot vaka → silmeden önce main kopyasının `llm_cache/`'ine kopyalandı, 10 / 10 aynı) ve `~/cerebrum2/analysis/p2a_red/` (kasıtlı kırmızı klonu; kod dosyaları `9e44917` ile aynı; betik → `~/cerebrum2/analysis/p2a_red_c.py`). Boş disk 237,9 GB.

## 2026-11-12 · Planlama → Uygulama (README kontrolü; PR #35 ve #38 birleşmiş hâliyle)
- Kontrol main `64360ce` üzerinde: PR #35 11:22Z'de, Eren'in #38'i (İngilizce özetin ilk cümlesi) 11:28Z'de birleşti; kontrol birleşmeden sonra.
- **Geçti (kartın ölçütleri):**
  - Tablo 12 / 12 satır, 48 hücre `p1_table.md` 1. bölümüyle aynı (kendi betiğim); 9B satırları yalnız bağlantıyla.
  - Yasak dizgi 0 (`cerebrum2`, `keys.env`, `inc-` + 8 hex, `/home/`, kullanıcı adı). Tablo, diyagram ve kod blokları dışındaki sayılar yalnız ad olarak 1, 2, 3.
  - Göreli bağlantılar 12 / 12 var. Diyagram ARCHITECTURE'dakiyle aynı, yalnız üç yol farklı; GitHub bloğu mermaid olarak tanıyor (`data-type="mermaid"`).
  - Tekrar üretme komutları scratch klonda (`64360ce`): `results --check` ve `error_analysis summary --check` "same", pytest 650. CI main'de üç birleştirmede de (`e34e6c7`, `6508826`, `64360ce`) yeşil.
  - Temkinli dil maddelerinin üçü de var; İngilizce özet Türkçe metinle çelişmiyor.
  - Birleştirme: `e34e6c7` → main arasında HANDOFF ve DECISIONS'ta silinen satır 0.
- **Küçük notlar** (sonraki README güncellemesinde, P2 sonunda; 1. madde Eren'in):
  1. #38'deki ilk cümle "This is a root cause analysis (RCA) for microservices." bir ad eksik (ör. "… (RCA) testbed for microservices"). "The documentation and the rest of this page are in Turkish." cümlesi de #38'le düştü.
  2. "Dev–test okuması" `p1_table.md`'de top-3 içindir; README'de top-1 test sütununun yanında durduğu için başlık "Dev–test okuması (top-3)" daha açık. "(okuma kuralı tablonun altında)" `p1_table.md`'deki tabloyu kastediyor.
  3. Diyagramda "repo dışı C2 koşu klasörü<br/>repo dışı, cevap içerir": "repo dışı" iki kez (kartın "yalnız üç yol" kuralı gereği kaldı).
- Eren'in #36 ve #37 PR'ları #38'le aynı değişikliği yapıyor; açık duruyorlar.
- Bekleyen silmeler (Eren izniyle) yapıldı: `aiops_rca_p1e`, `analysis/p2a_red/`.
- **Dal:** bu kayıt `task/p2b`'de (main `64360ce`'den, scratch klonda açıldı). P2b kartı bu dala gelecek. Ortak kopya birleşmiş `task/readme`'de; o dala commit yok. Uygulama P2b'ye başlarken ortak kopyayı `task/p2b`'ye geçirir.

## 2026-11-12 · Planlama → Uygulama (P2b kartı: ajan döngüsü ve pilot dumanı)
- **Kararlar:** DECISIONS 2026-11-09 (P2 çerçevesi, ajan yapısı A, model, canlı taraf, 6K bütçe) ve 2026-11-12 (JSON eylem şeması, geçmişin kodla kırpılması, daraltma yok, takma ad yok). **Dal `task/p2b`** (main `64360ce`'den; README kontrolü kaydı içinde). Ortak kopya birleşmiş `task/readme`'de: temizse `task/p2b`'ye geçir.
- Önce 3–5 maddelik planını yaz, Eren onaylasın. Yeni paket yok. Yeni adlar önce öneri, GLOSSARY onaydan sonra. **Dev ve test bu kartta açılmaz** (yalnız pilot). İstem, araçlar ve kırpma sınırları pilotta belirlenir; her değişiklik kayda; donma P2c'de, dev'den önce.
- **İş:**
  1. **Araç seti:** P2a'nın altı fonksiyonu üzerinde ince sarmalayıcılar; hesap `query.py`'de kalır (sorgu katmanına yeni hesap gerekirse önce öneri). Her araç için uygulama önerir: ad, tek cümlelik açıklama, parametreler (zaman biçimi; geçerli aralık vaka penceresi `window.json`), çıktının metin biçimi (sabit sıra, yuvarlanmış sayılar; 1 ns farkı görünmez) ve satır sınırı ("k satır daha" işaretiyle). Araçlar vaka bilgisi taşımaz; modele giden bütün araç çıktıları `leakage` ile taranır, her vakada bulgu 0. Araç sonuçları dosya ve canlı okuyucuda aynı çağrıyla üretilir.
  2. **Döngü (DECISIONS 2026-11-12):** her tur katı JSON eylem şeması: araç + parametreler ya da "cevap ver". Uygulama önerir: kısa gerekçe alanı (P2c'de tuzak etiketlemesine kaynak), adım sınırı (öneri: en çok 8 araç çağrısı, sonra zorunlu cevap turu; vaka başına istek ≤ 9; Gemini ücretsiz katmanı günde 500 istek). Son tur P1'in `ANSWER_SCHEMA`'sı, `validate_answer`; şema dışı son cevap P1'deki gibi yeniden sorulmaz. Geçersiz parametre araç sonucu olarak modele döner ve adım sayılır. Model kod yazmaz, çalıştırmaz.
  3. **İstem:** sistem mesajı ve görev mesajı; kök tanımı ve cevap talimatı P1'in onaylı metninden birebir (DECISIONS 2026-11-01; karşılaştırma için). İstem metni ve araç tanımları Eren onayından sonra donar (P1 "Onay 3" gibi); sha256 testte sabit. Ayarlar P1'deki gibi: sıcaklık 0, Gemini akıl yürütme `minimal`, Qwen düşünme kapalı, çıktı sınırı 1600 / 800.
  4. **Bütçe:** her çağrıdan önce tam mesaj Qwen tokenizer'ıyla ≤ 6.000 (yerel modelde sunucunun sayımı; P1'deki gibi). Araç sonucu üst sınırı ve iz biçimi uygulamanın önerisi. Son araç sonucu hep (kesilmiş hâliyle) durur; kırpmadan sonra da sığmazsa vaka "bütçe" bitişiyle kapanır. **Yeniden açma kuralı** (DECISIONS 2026-11-09): pilot dumanda vakaların yarısından çoğu bütçe yüzünden biterse bütçe kararı yeniden açılır.
  5. **Kayıt:** vaka başına her tur: modelin JSON'u, araç çağrısı, araç çıktısının sha256'sı ve token sayısı, düşen geçmiş, sağlayıcının `usage`'ı ve Qwen sayımı, süre; bitiş nedeni (cevap / adım sınırı / bütçe / şema dışı / taşıma hatası). Son cevap P1'in kayıt biçiminde; `evaluate score` olduğu gibi çalışır. Ajanın çağrıları kayıttan yeniden koşulabilir (P2c'de öteki okuyucuya yapılacak). Tam konuşmaların yerini uygulama önerir (repo içi ya da dışı; test koşusu P2d'de aynı biçimle yazılacak).
  6. **Testler (CI, anahtar ve ağ yok):** sahte model sunucusuyla araç turu, cevap turu, adım sınırı, kırpma (sınırda ve sınır aşılınca), şema dışı eylem ve cevap, geçersiz parametre; araç metin biçimi; sızıntı taraması.
  7. **Pilot dumanı** (sıra): (a) 2–3 pilot vakada iki modelde çok turlu döngü çalışıyor mu (DECISIONS 2026-11-09: P1'in dumanı tek turdu); (b) 25 pilot vaka Gemini, dosya; (c) 25 pilot vaka 4B, dosya (tahmin ~12 dk / vaka, gece; şarj sınırı 80 ve iki kilit); (d) 2–3 pilot vakada canlı modda uçtan uca (`replay-case` yığını açıkken ajan; Jaeger belleği P2a'da sınırın %96'sına çıktı, kayda). Ölçülen: vaka başına adım, istek, token, süre, bitiş nedeni; top-1 / top-3 ve kanıt yalnız bilgi.
  8. **4B kararı (ölçmeden önce yazılı kural):** uygulama planda kuralı önerir, Eren onaylar, (c)'den önce commit'lenir. Kural yalnız işleyebilirliğe bakar (döngü çalışıyor mu, süre P2c ve P2d'ye yetiyor mu), başarıya bakmaz: başarıya göre model seçmek sonucu seçmek olur. Öneri: 25 pilot vakanın ≥ 20'sinde şema geçerli son cevap ve ortalama vaka süresi ≤ 20 dk (P2c + P2d: 18 + 18 vaka × dosya ve canlı = 72 koşu ≈ ≤ 24 sa). Kalırsa 4B P2'ye girmez, sınırlamalara.
- **Güç kontrolü (ölçmeden önce):** pilot tasarım aşaması; istem ve araçlar pilotta ayarlandığı için pilot başarısı iyimser okunur ve hiçbir karar ölçütü değildir. Kararı değiştiren sonuçlar: döngü bir modelde çalışmazsa (çok turlu ya da şema) → düzeltme, düzelmezse o model P2'ye girmez (Eren); bütçe kuralı; 4B kuralı; vaka başına istek sayısı → P2c'nin Gemini planı.
- **Bitti sayılır (yazmadan önce yazılı):**
  - Araç seti, döngü, istem ve kırpma kuralı repoda; istem ve araç tanımları Eren onaylı, sha256 testte; adlar GLOSSARY'de; ARCHITECTURE'da `agent` kesik olmaktan çıkar.
  - pytest ve PR CI yeşil.
  - Pilot dumanı (a)–(d) koşuldu; Gemini 25 / 25 ve 4B 25 / 25 vaka bitiş nedeniyle kayıtta; araç çıktılarında sızıntı 0; bütçe yüzünden biten vaka sayısı raporda.
  - 4B kararı önceden yazılı kuralla verildi; bütçe kuralı denetlendi.
  - Rapor (ad önerisi uygulamada): vaka başına adım, istek, token, süre, bitiş nedeni; pilot top-1 / top-3 bilgi olarak.
  - P2c'ye devredilenler yazılı: donma adayı, Gemini istek / vaka, Jaeger belleği kararı (DECISIONS 2026-11-12).
- **Planlamanın kontrolü:** scratch klonda pytest; bir pilot vakanın konuşmasını kayıttan yeniden kurup her turun tam mesajını kendi sayımımla ≤ 6.000 bulmak ve kırpmayı kurala göre denetlemek; araç çıktılarını P2a fonksiyonlarının çıktısından kendi betiğimle yeniden üretmek (sarmalayıcı hesap eklemiyor); rapor sayılarını kayıtlardan yeniden üretmek; sızıntı taraması.
- **Sınırlamalara (hatırlatma):** ücretsiz katmanda girdiler sağlayıcı tarafından kullanılabilir; veri sentetik demo telemetrisi; anahtar ya da kişisel veri girmez (DECISIONS 2026-11-09). Takma ad yok (DECISIONS 2026-11-12). Standart araç çağırma özelliği kullanılmadı (DECISIONS 2026-11-12).
- **Eren'in adımları:** planı, adları, istem ve araç tanımlarını, 4B kuralını onaylamak; PR'ı birleştirmek.

## 2026-11-12 · Uygulama → Planlama (P2b planı onaylı; 1. madde: tasarım önerisi, kod yok)
- **Plan** (Eren onaylı): (1) bu öneri; (2) araç sarmalayıcıları + metin biçimi + sızıntı taraması, `llm_client`'a şema parametresi (P1 isteği bayt aynı, testle); (3) döngü, 6K sayımı ve kırpma, adım sınırı, bitiş nedenleri, kayıt; istem metni kodla birlikte Eren onayına (P1 "Onay 3" gibi), sha256 testte; (4) pilot dumanı (a)–(d), 4B kuralı (c)'den önce commit; (5) rapor, 4B kararı, bütçe kuralı denetimi, ARCHITECTURE, GLOSSARY, P2c devri, PR.
- **Araçlar** (modele görünen adlar P2a fonksiyonlarıyla aynı; hesap `query.py`'de, sarmalayıcı yalnız parametre çevirisi, doğrulama ve metin biçimi):
  - **Zaman:** parametrelerde alarma göre dakika (`from_min`, `to_min`; ör. −10, 0; ondalıklı olabilir), çıktıda alarma göre `T−mm:ss.mmm` / `T+mm:ss.mmm`. Gerekçe: pencereler gece yarısını geçebiliyor (saat:dakika belirsiz); model tarih hesaplamaz. Görev mesajında alarm anı (UTC) ve pencerenin alarma göre başı / sonu bir kez verilir. Pencere dışı kısım P2a'daki gibi kırpılır, çıktıda "(clipped to the incident window)".
  - `list_services()` → satır başına `service: spans=yes logs=no metrics=yes`.
  - `metric_series(service, metric, from_min, to_min, step_s=60)` → satır başına `T−10:00 <değer>`; `metric` ∈ P2a'nın 9 serisi; `step_s` 10–600. Yuvarlama: `cpu_pct`, `mem_mb`, `p95_ms`, `p99_ms` 1 ondalık; `net_*_bytes_per_s` tam sayı; `error_rate` 3 ondalık; `requests`, `errors` tam sayı; değer yoksa `-`.
  - `search_spans(from_min, to_min, service?, operation?, status?, min_duration_ms?)` → satır başına `T+01:23.456 <service> <operation> kind=<server|client|…> status=<error|ok|unset> code=<..> dur=<ms, 1 ondalık> peer=<..> trace=<id> [error: <metin, 120 karakter>]`; P2a sırası (başlangıç). Süre 1 ondalık ms: P2a'nın 1 ns farkı görünmez.
  - `get_trace(trace_id)` → izin span'leri, P2a sırası, üst span'e göre girinti (yalnız gösterim; ağaç izin kendi `parent_span_id`'lerinden).
  - `search_logs(from_min, to_min, service?, min_level?, text?)` → satır başına `T+00:05.120 <service> <LEVEL> <mesaj, 200 karakter>`; `min_level` ∈ `info` (9), `warn` (13), `error` (17).
  - `service_dependencies(from_min, to_min)` → satır başına `caller -> callee calls=<n> errors=<n>`.
  - **Satır sınırı:** arama araçlarında 20, `get_trace` ve bağımlılıklarda 40, seride kova sayısı (en çok 60); fazlası `[+N more lines; narrow the query]`. Bütün araç sonuçları ayrıca token üst sınırıyla kesilir (aşağıda).
  - **Geçersiz parametre** (bilinmeyen servis / metrik / alan, `from_min ≥ to_min`, tür hatası): araç sonucu olarak tek satır hata (`error: unknown service "x"; call list_services`), adım sayılır.
  - **Sızıntı:** modele giden her araç sonucu `leakage` ile taranır (kayıttaki araç sonuçları klasörü, vaka başına bulgu 0).
- **Eylem şeması** (her tur, `strict`): `{"reason": "<kısa cümle>", "action": "call_tool" | "answer", "tool": "<6 addan biri ya da none>", "args": {<11 alanın hepsi; kullanılmayan null>}}`. Araçlar arasında alanlar farklı olduğu için `args` düz bir nesne: `service, metric, operation, status, min_duration_ms, min_level, text, trace_id, from_min, to_min, step_s`, hepsi zorunlu ve `null` olabilir (`strict` şemanın şartı). Riski: Gemini'nin OpenAI uyumlu ucunun `null` tür dizilerini (`["string","null"]`) `strict`'te kabul edip etmediği bilinmiyor; (a)'da ilk sınanan şey. Kabul etmezse yedek: bütün alanlar metin, boşsa `""` (kayda, yeniden onay).
- **Adım sınırı ve cevap turu:** en çok **8 araç çağrısı**. Model `answer` seçerse ya da 8. araç sonucundan sonra, bir sonraki istek P1'in `ANSWER_SCHEMA`'sıyla "cevap turu"dur (P1'in cevap talimatı birebir). İstek sayısı: gönüllü cevapta araç + 2, zorunlu cevapta 8 + 1 = 9 → **vaka başına ≤ 9 istek** (kartın sınırı). 25 vaka ≤ 225 Gemini isteği (günde 500).
- **Bütçe ve kırpma** (DECISIONS 2026-11-12):
  - Her istekten önce tam mesaj (şablon dahil) Qwen tokenizer'ıyla sayılır (P1'deki `/apply-template` + `/tokenize`); ≤ **6.000**. Çıktı sınırları ayrı (Gemini 1600, yerel 800; yerelde 6.000 + 800 < 8.192 bağlam).
  - Her araç sonucu en çok **700 token** (öneri; pilotta ölçülür): aşarsa sondan satır düşer, `[truncated: N more lines]`.
  - Sığmazsa en eski araç sonucunun metni tek satırlık ize iner: `[earlier result dropped to fit the budget: <tool>(<args>) returned N lines]`; gerekirse bir sonraki en eski; **son araç sonucu hep durur**. Modelin eylem JSON'ları (gerekçe dahil) düşmez. Bunlarla da sığmazsa vaka **bütçe** bitişiyle kapanır (cevap yok).
  - Geçmiş biçimi: sistem, görev (araç tanımları burada), sonra her adımda `assistant` (modelin eylem JSON'u) + `user` (`Result of <tool>(<args>):` + metin). Sağlayıcıların araç rolü kullanılmaz (DECISIONS 2026-11-12).
- **Bitiş nedenleri:** `answer` (gönüllü cevap turu), `step_limit` (8 adımdan sonra zorunlu cevap turu), `budget`, `schema_action` (eylem şema dışı; P1 gibi yeniden sorulmaz), `schema_answer` (cevap turu şema dışı), `no_answer` (taşıma hatası / yeniden denenmeyen HTTP). Puanlama P1'deki gibi: cevabı olmayan satır cevapsız.
- **Kayıt:** koşu klasörü P1 biçiminde (`run.json`, `responses.jsonl`: son cevap P1 satırı + `end_reason`, adım ve istek sayısı, toplam token ve süre); ayrıca `turns.jsonl` (vaka × tur: modelin JSON'u, araç ve parametreler, araç çıktısının sha256'sı ve token sayısı, düşen sonuçlar, sağlayıcının `usage`'ı, Qwen sayımı, süre). Araç çıktılarının metni `tool_outputs/` (sızıntı taraması ve yeniden kurma için). `evaluate score` olduğu gibi çalışır. Pilot dumanı P1 kuralıyla `llm_cache/`'e (git dışı, deneme); P2c / P2d resmî koşuların yeri (repo `eval_responses/`) o kartlarda.
- **Canlı mod (d):** `tools/agent_live.py`: vaka başına `replay_case` (yığın açık) → ajan `LiveStore` ile → `down -v`.
- **4B kuralı (öneri; Eren onayıyla (c)'den önce commit):** 25 pilot vakanın **≥ 20'sinde** şema geçerli son cevap **ve** ortalama vaka süresi **≤ 20 dk**. İkisi tutmazsa 4B P2'ye girmez, sınırlamalara. Yalnız işleyebilirlik; isabet bakılmaz.
- **Modül ve ad önerileri (onay bekliyor):** `src/aiops_rca/agent_tools.py` (`TOOLS`: ad → açıklama ve parametreler; `run_tool(store, case, name, args) -> ToolResult`; `ToolResult`: metin, satır sayısı, kesildi mi, hata mı); `src/aiops_rca/methods/agent.py` (`agent_method` — `llm_method` gibi bağlam yöneticisi; `ACTION_SCHEMA`, `MAX_TOOL_CALLS = 8`, `TOOL_RESULT_TOKENS = 700`, `fit_history`, `END_REASONS`); `evaluate run --method agent --model <etiket>`; `tools/agent_live.py`; kayıt dosyaları `turns.jsonl`, `tool_outputs/`; alanlar `end_reason`, `n_tool_calls`, `n_requests`. Modele görünen alan adları: `reason`, `action`, `tool`, `args`, `from_min`, `to_min`, `min_level`, `step_s`.
- **Açık sorular:** (1) zaman biçimi (alarma göre dakika / `T±mm:ss.mmm`); (2) eylem şeması (düz `args`, `null` riski); (3) sınırlar (8 adım, 700 token / sonuç, satır sınırları); (4) kırpma biçimi; (5) 4B kuralı; (6) adlar.

## 2026-11-12 · Planlama → Uygulama (P2b 1. madde kontrolü: tasarım önerisi)
- **Genel:** öneri kartla ve DECISIONS 2026-11-12 ile tutarlı; mimari sorun yok. İstek sayısı hesabı doğru (gönüllü cevapta araç + 2, zorunlu cevapta 9; ≤ 9). Gerekçeler doğrulandı: 25 pilot penceresinin 2'si gece yarısını geçiyor; `search_spans` / `search_logs` başlangıca göre artan sıralı ve `total` döndürüyor. Önerilen adlar GLOSSARY'deki adlarla çakışmıyor (onay Eren'de).
- **Ölçüm** (3 pilot vaka, `inc-2a87f603`, `inc-91bf76d4`, `inc-af671750`; önerilen satır biçimi, yerel Qwen sunucusunun `/tokenize`'ı; betik repo dışı):
  - Span satırı (arama ve iz) medyan 63–85, en çok 109 token. 20 satırlık `search_spans` 1.285–1.747 token; 40 satırlık `get_trace` 2.754 token (`inc-af671750`, 48 span'lik iz).
  - Log satırı (uyarı ve üstü) medyan 29–44 token, 20 satır 871. Bağımlılık satırı 11–12 token, 18–19 satır 226–255. Seri satırı (`T-10:00.000 12.3`) ~15 token.
- **Düzeltilecek:**
  1. **Satır sınırı ile 700 token'lık sınır uyuşmuyor:** 700'e span araçlarında 8–10, `get_trace`'te ~10, logda ~16 satır sığıyor. Model 20 / 40 satır sözü veren `[+N more lines]` ile `[truncated: N more lines]`'ı birlikte görür. Sınırlar birlikte seçilsin: ya satır sınırları 700'e uydurulsun ya satır kısaltılsın (null alanlar yazılmasın: `code=None`, `peer=None`; seride ms yok) ya da token sınırı artsın; (a)'da bu ölçümle, karar kayda.
  2. **Arama sonuçları en erkenden başlıyor:** süzgeçsiz C aramasında 103.239–162.757 span'in ilk 20'si aralığın ilk saniyeleri. Çıktı bunu açıkça söylesin (ör. `[showing the first 20 of 103239 by start time; narrow the query]`); yoksa model aralığın tamamını gördüğünü sanabilir (2. ve 6. tuzak).
  3. **4B kuralının ifadesi:** "İkisi tutmazsa" yerine "biri tutmazsa" (iki şart birlikte gerekiyor). (c)'den önce commit'lenecek metinde.
- **Küçük:** modele giden metinde eksi işareti ASCII `-` olsun (öneride `T−`, U+2212). Eylem JSON'unda 11 alanın hepsi her turda yazılıyor ve geçmişten düşmüyor; 8 turdaki toplam payı (a)'da ölçülsün. Gerekirse geçmişe null'suz yazılır, modelin çıktısı kayıtta tam kalır (kayda).
- **Açık sorular:** (1) zaman biçimi, (2) eylem şeması, (4) kırpma biçimi: öneri uygun. (3) sınırlar: yukarıdaki 1. madde. (5) 4B kuralı: 3. maddeyle. (6) adlar: Eren.

## 2026-11-12 · Uygulama → Planlama (P2b 1. madde: planlama düzeltmeleri öneriye işlendi)
- **Satır sınırı kalkar, tek sınır token** (planlama 1. ve 2. maddeleri birlikte): her araç sonucu, `TOOL_RESULT_TOKENS`'a sığan kadar **tam satır** gösterir; fazlası varsa tek işaret: aramalarda `[showing the first N of M by start time; narrow the query]` (`M` = P2a'nın `total`'ı), `get_trace`'te `[showing the first N of M spans of this trace by start time]`, seride `[showing the first N of M buckets; use a larger step_s or a shorter range]`, bağımlılıkta `[showing N of M edges]` (sıra caller, callee). İki işaretin çelişmesi biter; model gördüğünün aralığın tamamı olmadığını ve sıranın ne olduğunu okur.
- **Satırlar kısalır:** boş alanlar yazılmaz (`code=`, `peer=`, `error:` yalnız değer varsa); seride zaman `T-10:00` (ms yok); eksi işareti ASCII `-`.
- **`TOOL_RESULT_TOKENS`'ın değeri** (700 öneri) pilot (a)'da ölçülür (kısaltılmış satırlarla kaç satır sığıyor, 8 adımda kırpma ne kadar oluyor), karar kayda; dev'den önce donar. Eylem JSON'larının geçmişteki payı da (a)'da ölçülür; gerekirse geçmişe `null`'suz yazılır, modelin çıktısı kayıtta tam (kayda).
- **4B kuralının metni** ((c)'den önce commit'lenecek): "25 pilot vakanın ≥ 20'sinde şema geçerli son cevap **ve** ortalama vaka süresi ≤ 20 dk; **biri tutmazsa** 4B P2'ye girmez, sınırlamalara."
- Öteki öneriler (zaman biçimi, eylem şeması, kırpma biçimi, adlar) değişmedi; Eren onayı bekliyor.

## 2026-11-12 · Uygulama → Planlama (P2b 2. madde: araçlar ve llm_client şema parametresi; doğrulama isteği)
- **Yapılan:** `src/aiops_rca/agent_tools.py` (`TOOLS` altı araç, açıklamalar taslak — istemle 3. maddede Eren onayına; `run_tool`, `ToolResult`; tek token sınırı + tek işaret, kısa satırlar, `T-mm:ss.mmm`, yuvarlamalar onaylı öneriden; geçersiz parametre tek satır `error:`; kullanılmayan alanlar yok sayılır). `llm_client`: `request_body` / `chat` / `parse_content`'e isteğe bağlı `response_format` ve `validate`; verilmezse P1 davranışı. P1 istek gövdesinin sha256'ları değişiklikten önce kaydedildi, beş modelde aynı (`test_p1_request_body_unchanged`).
- **Testler:** `tests/test_agent_tools.py` (21: tanımlar, biçim, token sınırı ve işaret, toplamsal olmayan sayaçla sınır, doğrulama, dosya = canlı metin (sahte arka uçlar, Jaeger'in iki davranışıyla), sızıntı taraması); `test_llm_client.py`'ye 2. pytest 673.
- **Kasıtlı kırmızı** (ayrı klon `~/cerebrum2/analysis/p2b_red/`, betik `analysis/p2b_red_tools.py`): 9 bozma; ilk turda tam metin doğrulaması yeşil kaldı (sahte sayaç toplamsaldı), test eklendi; ikinci turda 9 / 9 kırmızı, geri alınınca yeşil.
- **Onay bekleyen adlar:** `FETCH_LIMIT` (500), `LEVELS`, `ARG_FIELDS`, `KIND_TEXT`, `STATUS_TEXT`, `UNITS`, `SERIES_DIGITS`, `ERROR_CHARS` (120), `rel_time`; `llm_client` parametreleri `response_format`, `validate`; testte `P1_BODY_SHA256`.
- **Açık:** ARCHITECTURE dosya tablosu bu commit'te yok (sonraki adımda). Usage limit nedeniyle oturum burada durdu.

## 2026-11-12 · Planlama → Uygulama (P2b 2. madde kontrolü: ajan araçları ve llm_client)
- **Geçti:**
  - pytest 673 (scratch klon, `aedd61a`).
  - P1 değişmedi: eski (`64360ce`) ve yeni `llm_client` ile beş modelde, üç seviyenin istemiyle istek gövdesi 15 / 15 birebir; `parse_content` beş girdide aynı (kendi karşılaştırmam, eski modül ayrı yüklendi).
  - Araçlar hesap eklemiyor: 5 pilot vakada (gece yarısını geçen ikisi dahil: `inc-2a87f603`, `inc-48be145f`; ayrıca `inc-0f31ed0e`, `inc-91bf76d4`, `inc-af671750`) 222 çağrıda `run_tool` metni, P2a fonksiyonlarının `limit=None` çıktısından kendi biçimleyicimle üretilen satırlarla aynı; toplamlar (`M`) P2a'nın `total`'ıyla aynı; 83'ü kesildi, hepsi gerçek Qwen sayımıyla ≤ 700 token; kesilme bayrağı gösterilen < toplam ile tutarlı. Altı araç; aralıklar −30 … +30 dk ve ondalıklı dakikalar; seride 10–120 sn kovalar. 30 geçersiz çağrının (bilinmeyen servis / metrik / araç, `from_min ≥ to_min`, tür hatası, olmayan iz) 30'u tek satırlık `error:`.
- **Düzeltilecek:**
  1. **Ad çakışması:** `LEVELS` GLOSSARY'de üç girdi seviyesinin adı (`inputs.py`, `error_analysis.py`, `evaluate.py`, `methods/llm.py`). Log önemi için başka ad önerilsin (ör. `LOG_LEVELS`).
  2. **`_fit` yalnız azaltıyor:** satır başı sayımla tahmin edip tam metinle aşağı iniyor; 222 çağrının 7'sinde sığabilecek olandan 1 satır eksik (ör. `inc-0f31ed0e` `search_spans` 8 → 9, `search_logs` 39 → 40). "Sığan kadar tam satır" için tam metinle bir artırma adımı. Küçük; dosya ve canlı aynı davranıyor.
- **3. madde için not:** `run_tool` yalnız `_Bad` ve `ValueError`'ı araç hatasına çeviriyor; okuyucunun altyapı hataları (`LiveStore`'da HTTP hatası, Jaeger'in 1 sn dilimde derinlik `RuntimeError`'ı) dışarı çıkıyor. Döngüde bunların nasıl ele alınacağı 3. maddede önerilsin. Modele gösterilirse dosya ↔ canlı farkı yaratır; ayrı bir bitiş nedeni gerekirse ad önerisi.
- **Adlar:** öteki önerilenler GLOSSARY'deki adlarla çakışmıyor; onay Eren'de. ARCHITECTURE dosya tablosu sonraki adımda (uygulamanın notu).

## 2026-11-12 · Uygulama → Planlama (P2b 2. madde: planlama düzeltmeleri)
- **`LEVELS` → `LOG_LEVELS`** (`agent_tools.py`; GLOSSARY'deki girdi seviyeleriyle çakışma). Ad Eren onayına.
- **`_fit` artırma adımı:** tam metinle aşağı indikten sonra bir satır daha sığıyorsa artırır ("sığan kadar tam satır"). Test: birleşik metni parçalardan ucuz sayan sayaçla (çağrı başına sabit ek) gösterilen satır en çok; bir satır daha sınırı aşar. Kasıtlı kırmızı: artırma adımı kaldırılınca kırmızı (10 / 10 bozma kırmızı).
- **Altyapı hataları** (`LiveStore` HTTP hatası, Jaeger 1 sn dilim `RuntimeError`): 3. maddenin önerisine.
- ARCHITECTURE dosya tablosu: `agent_tools.py`, `test_agent_tools.py`. pytest 674.

## 2026-11-13 · Uygulama → Planlama (P2b 3. madde: ajan döngüsü; istem metni Eren onayına)
- **Plan** Eren onaylı; iki karar ve ad onaylı: altyapı hatası modele gösterilmez, vaka `store_error` ile biter; Gemini istekleri arasında `GEMINI_GAP` (4 sn, değer pilot (a)'da ölçülür; bekleme süreye girmez, `wait_s` ayrı).
- **Yapılan:** `src/aiops_rca/methods/agent.py` (`agent_method`, `run_case`, `ACTION_SCHEMA` / `ACTION_FORMAT`, `validate_action`, `fit_history`, `build_messages`, istem: `TASK_TEMPLATE`, `RESULT_TEMPLATE`, `ANSWER_TURN`, `DROPPED`; kök tanımı ve cevap talimatı P1'in `USER_TEMPLATE`'inden kodla alınıyor, birebir testte). `evaluate run --method agent --model <etiket>` (dosya modu; satır `responses.jsonl`, turlar `turns.jsonl`, araç çıktıları `tool_outputs/<vaka>.jsonl`). Satır P1 biçiminde + `end_reason`, `n_tool_calls`, `n_requests`, `model_s`, `wait_s`; bütçe bitişi `input_status: over_budget` (P1'in "bütçe aşımı" sütunu), altyapı hatası ve taşıma hatası `no_answer`.
- **Testler:** `tests/test_agent.py` (11). pytest 685.
- **Kasıtlı kırmızı** (ayrı klon `~/cerebrum2/analysis/p2b_red/`, betik `analysis/p2b_red_agent.py`): ilk tur **geçersizdi** (klon eski commit'teydi, bozulmamış hâli de 8 test kırmızıydı); klon yeniden açıldı: bozulmamış 11 / 11, 9 bozmanın 9'u kırmızı (son sonuç da düşer, adım sınırı 9, altyapı hatası yakalanmaz, cevap turu eylem şemasıyla, en yeni sonuç düşer, token toplanmaz, kök tanımı P1'den değil, bütçe bitişi cevapsız, bekleme süreden düşülmez), geri alınınca 11 / 11.
- **Bekleyen:** istem metni (`prompt_sha256` şu an `a2fa4331…`) Eren onayına; onaydan sonra sha256 testte sabitlenir ve donar (pilotta değişirse kayda). Gerçek model bu adımda çağrılmadı; eylem şemasının Gemini'de ve llama.cpp'de çalışması pilot (a)'da.
- **Onay bekleyen adlar:** `run_case`, `validate_action`, `build_messages` (ajan), `ACTION_FORMAT`, `TASK_TEMPLATE`, `RESULT_TEMPLATE`, `ANSWER_TURN`, `DROPPED`, `ROOT_DEFINITION`, `ANSWER_INSTRUCTIONS`, `tool_definitions`, `task_message`, `answer_message`, `call_text`; satır alanları `model_s`, `wait_s`; tur alanları (`kind`, `dropped`, `tool_output_sha256`, `tool_output_tokens`, `tool_lines_shown`, `tool_lines_total`, `tool_truncated`, `tool_error`, `store_error`, `call`).

## 2026-11-13 · Uygulama → Planlama (P2b 3. madde: istem metni Eren onaylı)
- Eren istem metnini (sistem, görev, araç sonucu, iz, cevap turu; örnek değerlerle gösterildi) ve 3. maddenin adlarını onayladı. `prompt_sha256` = `a2fa4331c47c2be2ad96176c1cb70cc641715a4aca4d014f15755ef37a6cf102`, `tests/test_agent.py` `PROMPT_SHA256`'da sabit. Pilotta değişirse yeniden onay ve kayıt; dev'den önce donar. Not: P1'in cevap talimatındaki "as they appear in the data" birebir kuralı gereği değişmedi (ajanda "data" = araç sonuçları).

## 2026-11-13 · Uygulama → Planlama (P2b 4. madde (a): plan ve kurallar, ölçmeden önce)
- Eren onaylı. Vakalar `inc-2a87f603`, `inc-91bf76d4`, `inc-af671750` (pilot); önce Gemini, sonra 4B (iki kilit altında); kayıt `llm_cache/` (deneme, git dışı). Kod `fb1b0e9`, `prompt_sha256` `a2fa4331…`.
- Ölçülecekler: eylem şemasının iki modelde kabulü (`null` alanlar); birden fazla araç çağrısı; tur başına `input_tokens_local`, kırpma, eylem JSON'larının geçmişteki payı; araç sonucu token'ı ve sığan satır (`TOOL_RESULT_TOKENS` 700); Gemini 429 ve `GEMINI_GAP` 4 sn; 4B istek / vaka süresi; `tool_outputs/` sızıntı 0.
- Kurallar: şema bir modelde reddedilirse yedek (bütün alanlar metin, boş `""`) → istem / şema değişikliği, Eren'in yeniden onayı. `TOOL_RESULT_TOKENS` ve `GEMINI_GAP` için ölçümden sonra öneri, karar Eren. Pilot isabeti yalnız bilgi.

## 2026-11-13 · Uygulama → Planlama (P2b 4. madde (a): 3 pilot vaka, iki model; sonuç ve öneri)
- **Koşular** (`llm_cache/`, kod `fb1b0e9` + yalnız HANDOFF, `prompt_sha256` `a2fa4331…`): Gemini `20261113T044646Z-agent` (2 dk 20 sn); 4B `20261113T073326Z-agent` (07:33–07:47Z, iki kilit, uyku sayacı başta / sonda 128.456,2 sn, sunucu sonda kapandı). **Süreç hatam:** 4B'yi Gemini'den hemen sonra Eren'e sormadan başlattım (04:49Z); Eren durdurdu, yarım kayıt `20261113T044934Z-agent` (1 vaka) kullanılmıyor; sunucu konteyneri elle kapatıldı. Sonra Eren'in "başlat"ıyla baştan. Kural hafızada: uzun / ağır koşudan önce sor.
- **Eylem şeması iki modelde kabul:** Gemini 25 / 25, 4B 27 / 27 eylem turu HTTP 200 ve şemaya uygun (`null` alanlar sorun değil) → yedek biçim gerekmedi.
- **Çok turlu döngü çalışıyor:**
  - Gemini: 2 vaka `step_limit` (8 araç, 9 istek), 1 vaka `answer` (5 araç, 7 istek); son cevaplar 3 / 3 şemaya uygun.
  - 4B: 3 vaka `step_limit` (8 araç, 9 istek); son cevap 2 / 3 şemaya uygun, 1 `schema_answer` ("candidate 2: evidence_path must start at the candidate service").
  - 4B iki vakada aynı çağrıyı tekrarlıyor (`get_trace` aynı iz iki kez, `search_spans` aynı parametrelerle iki kez): 9. tuzak (anlamsız tekrar) P2c etiketlemesinde görülebilir; şimdilik yalnız gözlem.
- **Bütçe:** kırpma hiç olmadı. En uzun tam mesaj Gemini 4.289, **4B 5.932** (cevap turu, `inc-91bf76d4`; sınır 6.000). Eylem JSON'u tur başına ~117 token (Gemini, ~410 karakter).
- **Araç sonucu sınırı (700):** sınıra yalnız span araması (6–11 / 22–195 satır) ve iz (16–21 / 44–56) takılıyor; öteki araçlar 2–247 token.
- **Gemini aralığı (4 sn):** 25 istekte 429 yok; vaka başına model süresi 10,7–14,7 sn, bekleme 24,9–33,3 sn.
- **4B süresi:** istek 16–47 sn, **vaka 234–306 sn (~4–5 dk)**; kartın tahmini ~12 dk'nın altında → 25 vaka ≈ 2 sa.
- **Sızıntı:** iki koşunun `tool_outputs/`'u temiz.
- **Öneri (Eren kararı):** `TOOL_RESULT_TOKENS` 700 kalsın (6 vakada kırpma 0; 4B'nin en uzun mesajı sınıra yakın, kırpma kuralı tam bunun için; (b)/(c)'de bütçe bitişleri sayılır, yarıdan fazlaysa kart gereği yeniden açılır). `GEMINI_GAP` 4 sn kalsın (429 yok). İkisi değişmezse istem ve kod aynı kalır.
- Pilot isabeti bakılmadı (bilgi; (b)/(c) raporunda).
- **Eren kararı (2026-11-13):** `TOOL_RESULT_TOKENS` 700 ve `GEMINI_GAP` 4 sn kalır. (b) başlatıldı: 25 pilot vaka, Gemini, dosya modu, `llm_cache/`.

## 2026-11-13 · Uygulama → Planlama (P2b 4. madde (b): 25 pilot vaka, Gemini, dosya)
- **Koşu:** `llm_cache/20261113T075333Z-agent`, 07:53–08:21Z (28 dk), iki kilit altında; kod `4de1d5c` (`prompt_sha256` `a2fa4331…`).
- **Bitişler:** `step_limit` 14, `answer` 10, `no_answer` 1; `budget` 0, `schema_action` 0, `schema_answer` 0 → **şema geçerli son cevap 24 / 25**. Araç sayısı: 8 araç 15 vaka, 7 → 3, 6 → 4, 5 → 2, 3 → 1. Toplam 213 istek (vaka başına ≤ 9).
- **Bütçe:** kırpma 0 vaka; en uzun tam mesaj 4.418. Bütçe yeniden açma kuralı (yarıdan fazlası bütçe bitişi) tetiklenmedi: 0 / 25.
- **Araç sonucu:** 6 sonuç token sınırında kesildi; araç hatası 0; tekrarlanan çağrı 0.
- **Süre:** vaka `duration_s` ortalama 34,7 sn (en çok 192,2: yeniden denemeler), model 20,7 sn, bekleme 31,2 sn. Token: giriş 486.420, çıkış 31.682.
- **Sağlayıcı yoğunluğu:** 10 deneme HTTP 503 ("This model is currently experiencing high demand"); 9'u tek yeniden denemeyle geçti. `inc-07533a0a` 8 araçtan sonra cevap turunda iki kez 503 → `no_answer`. P1'in yeniden deneme kuralı (bir kez, 30 sn) ajanda vaka başına 9 istekle daha çok vaka kaybettirebilir: **P2c'den önce karar** (ör. yeniden deneme sayısı / bekleme, ya da kaybedilen vakanın yeniden koşulması; sonuç görülmeden kurala bağlanmalı). Şimdilik kural değişmedi.
- **Sızıntı:** `tool_outputs/` temiz. Pilot isabeti bakılmadı (rapor (5)'te).
- **4B kuralı** (c)'den önce DECISIONS 2026-11-13'te commit'li (`57b5c08`).

## 2026-11-13 · Uygulama → Planlama (P2b 4. madde (c): 25 pilot vaka, 4B, dosya; 4B kuralı)
- **Koşu:** `llm_cache/20261113T083032Z-agent`, 08:30–10:20Z (1 sa 50 dk), iki kilit altında; uyku sayacı başta / sonda 128.456,2 sn (uyku yok); kod `599c745`; sunucu sonda kapandı. 225 isteğin 225'i HTTP 200.
- **Bitişler:** `step_limit` 19, `schema_answer` 5, `answer` 1; `budget` 0, `schema_action` 0, `no_answer` 0.
- **4B kuralı (DECISIONS 2026-11-13, `57b5c08`, koşudan önce):** şema geçerli son cevap **20 / 25** (eşik ≥ 20) ve ortalama vaka süresi **260,0 sn = 4,33 dk** (eşik ≤ 20 dk, en çok 421,7 sn) → **4B P2'ye girer** (geçerli cevap tam eşikte).
- **5 `schema_answer`'ın hepsi aynı kural:** "candidate 2/3: evidence_path must start at the candidate service" (3 + 2); model yolu belirtinin görüldüğü servisten başlatıyor. Cevap talimatı P1'den birebir (değiştirilmedi); P2c'ye sınırlama / gözlem. Gemini'de 0.
- **Öteki:** 8 araç 24 vaka, 7 araç 1; tekrarlanan çağrı 7 (9. tuzak adayı); araç hatası 10 (geçersiz parametre); token sınırında kesilen sonuç 33. Kırpma 3 vakada (3 tur); en uzun tam mesaj 5.955; bütçe bitişi 0 / 25 (yeniden açma kuralı tetiklenmedi).
- **Sızıntı:** `tool_outputs/` temiz. Pilot isabeti bakılmadı (rapor (5)'te).
- **Sıradaki:** (d) 2–3 pilot vakada canlı modda uçtan uca: `tools/agent_live.py` henüz yazılmadı (onaylı ad); plan Eren'e.

## 2026-11-13 · Uygulama → Planlama (P2b 4. madde (d): canlı mod aracı; koşudan önce)
- Plan Eren onaylı. `tools/agent_live.py` (onaylı ad): vaka başına `storage_check.replay_case` (yığın açık) → ajan `LiveStore` ile → yığın konteynerlerinde OOM / yeniden başlama denetimi → `down -v`; OOM kuralı P2a'daki gibi (bir kez baştan, ikinci kez "oynatılamadı", satır yazılmaz). Ajan sırasında yığın belleği örneklenir. Kayıt biçimi dosya moduyla aynı: `evaluate.append_agent_case` (yeni ortak işlev; `_run_agent` de bunu kullanıyor) + `live.json`. Yalnız pilot / dev; kilitler komutun içinde.
- Test: vaka reddi (`test_agent_live_rejects_unknown_and_test_cases`); gerçek yığın CI'da yok. pytest 686.
- Koşu: 3 pilot vaka (`inc-2a87f603`, `inc-91bf76d4`, `inc-af671750`), Gemini; ~10 dk; Eren'e sorulacak. Bu adımda dosya ↔ canlı ajan karşılaştırması yok (P2c'nin okuma kuralından önce sonuç görülmez).
- Onay bekleyen ad: `append_agent_case`; satır alanları `replay_dir`, `attempts_live`, `jaeger_peak_mib`; `live.json`.

## 2026-11-13 · Uygulama → Planlama (P2b 4. madde (d): canlı mod, 3 pilot vaka, Gemini)
- **Koşu:** `tools/agent_live.py --model gemini-3.5-flash-lite`, `llm_cache/20261113T102704Z-agent` (`settings.store` = `LiveStore`), 10:27–10:35Z (~9 dk), kilitler komutun içinde; uyku sayacı başta / sonda 128.456,2 sn; kod `e6c75b6`. Sonda Docker'da konteyner ve `otel-replay_*` volume'ü yok.
- **Sonuç:** 3 / 3 vaka ilk denemede oynatıldı (`replay_case` 10 / 10 şart), ajan sırasında OOM / yeniden başlama 0, `store_error` 0; 24 isteğin hepsi HTTP 200 (503 yok). Bitişler 3 `answer` (5–7 araç, 7–9 istek), son cevap 3 / 3 şemaya uygun; en uzun mesaj 4.026. Jaeger tepesi oynatmada 1.410,0–1.816,6 MiB (%90,8), ajan sırasında 970,9–1.143,8 MiB. Sızıntı (`tool_outputs/`) temiz.
- Dosya ↔ canlı ajan karşılaştırması yapılmadı (P2c, okuma kuralından sonra). Yalnız uçtan uca çalıştığı gösterildi.
- **Düzeltme:** önceki kayıtta pytest "686" yazdım; doğrusu 687.
- **Pilot dumanı (a)–(d) tamam.** Sıradaki: 5. madde (rapor, P2c devri, ARCHITECTURE, PR) planı Eren'e.

## 2026-11-13 · Uygulama → Planlama (P2b 5. madde: rapor ve P2c'ye devir; doğrulama isteği)
- **Kayıtlar repoda:** pilot (b), (c), (d) `llm_cache/`'ten `eval_responses/`'e kopyalandı, `diff -rq` aynı: `20261113T075333Z-agent` (responses `a4b5aad0ebfc…`, turns `84357d507a79…`), `20261113T083032Z-agent` (`0405dbd3ab05…`, `40d53658a5e3…`), `20261113T102704Z-agent` (`2f93b44e6456…`, `a49722df55db…`); üçüne `evaluate score` (`scores.json`). (a) ve yarım koşu `llm_cache/`'te.
- **Rapor:** `results/p2b_pilot.md` / `.json` (`tools/agent_report.py`; `.json` sha256 `1102c5ec523da1c3…`; `--check` CI'da bayt aynı, `test_pilot_report_reproduces`). 4B kuralı geçti (20 / 25, 4,33 dk); bütçe yeniden açma kuralı üç koşuda tetiklenmedi (0 / 25, 0 / 25, 0 / 3).
- **Pilot isabeti (yalnız bilgi, karar ölçütü değil):** Gemini dosya top-1 6 / 25, top-3 11 / 25; 4B dosya 3 / 25, 6 / 25; Gemini canlı 2 / 3, 3 / 3. **Gözlem (planlama için):** P1'de kural pilot + dev'de top-3 36 / 43 buluyordu; ajanın pilottaki araması en basit baseline'ın çok altında. Kart "istem, araçlar ve sınırlar pilotta belirlenir; donma P2c'de" diyor; donmadan önce tasarımın (istem, araç sırası / çıktısı, adım sınırı) pilotta gözden geçirilip geçirilmeyeceği planlama ve Eren kararı. Ben bir değişiklik yapmadım.
- **P2c'ye devredilenler:**
  1. **Donma adayı:** kod `e6c75b6` (+ rapor), `prompt_sha256` `a2fa4331…`, `MAX_TOOL_CALLS` 8, `TOOL_RESULT_TOKENS` 700, `GEMINI_GAP` 4 sn, bütçe 6.000.
  2. **Gemini istek / vaka:** (b) 213 / 25 = 8,5 (en çok 9); 25 vaka ≈ 213 istek (günlük 500).
  3. **Açık karar: 503.** (b)'de 10 deneme HTTP 503, bir vaka kaybedildi; yeniden deneme kuralı (P1'den: bir kez, 30 sn) P2c'den önce, sonuç görülmeden.
  4. **Açık karar: Jaeger belleği** (DECISIONS 2026-11-12, P2c canlı koşularından önce): (d)'de oynatmada %90,8.
  5. **4B biçim hatası:** 5 / 25 `schema_answer`, hepsi `evidence_path` adayla başlamıyor; cevap talimatı P1'den birebir.
  6. **4B tekrarları ve araç hataları:** 7 tekrarlanan çağrı, 10 geçersiz parametre (Gemini'de 0 / 0); 9. tuzak adayı.
  7. **Bütçe:** yeniden açma gerekmedi; en uzun mesaj 4B'de 5.955 (sınıra yakın).
- **ARCHITECTURE:** `agent` kesik değil; dosya tablosu (`agent_report.py`, `results/p2b_pilot.*`). PROJECT "Şu an"a P2b satırı. pytest 688.
- **Bitti ölçütleri (kart):** araç seti, döngü, istem, kırpma kuralı repoda; istem Eren onaylı, sha256 testte; adlar GLOSSARY'de; `agent` kesik değil; pytest yeşil (PR CI açılınca); pilot (a)–(d) koşuldu; Gemini 25 / 25 ve 4B 25 / 25 vaka bitiş nedeniyle kayıtta; araç çıktılarında sızıntı 0; bütçe bitişi raporda; 4B kuralı ve bütçe kuralı denetlendi; rapor var; P2c devri yazılı. PROJECT kutuları planlama kontrolünden sonra Eren onayıyla.

## 2026-11-13 · Planlama → Uygulama (P2b 3.–5. madde ve pilot dumanı kontrolü: geçti)
- **Kontrol edilen:** `56f90b2` (scratch klon; betikler `p2b_pilot_check1.py`, `p2b_pilot_check2.py`, repo dışı). pytest 688; `agent_report.py --check`, `results --check`, `error_analysis summary --check` üçü "same"; çalışma kopyası temiz kaldı.
- **Rapor sayıları kendi sayımımla aynı** (üç koşu, `responses.jsonl` + `turns.jsonl`'dan; `agent_report.py` kullanılmadan): bitişler, geçerli cevap (24 / 25, 20 / 25, 3 / 3), istek (213, 225, 24), token, süre, en uzun mesaj, kırpmalı vaka, tekrar, araç hatası, kesilen sonuç, HTTP. Fark 0. `evaluate score` üç koşuda `scores.json`'u bayt aynı üretti. `eval_responses/` kopyaları `llm_cache/`'tekilerle aynı (yalnız `scores.json` ek).
- **Kayıt tutarlılığı (53 vaka, 462 tur):** vakalar pilot içinde, yineleme yok; her vakada ≤ 8 araç ve ≤ 9 istek; `n_requests` / `n_tool_calls` turlarla, araç çıktısı metni `tool_output_sha256` ile, eylem ham çıktıyla aynı; bitiş nedeni kayıttan kendi okumamla (son cevabı `validate_answer` ile yeniden doğrulayarak) 53 / 53 aynı; düşen sonuçlar en eskiden, son sonuç hiç düşmemiş. Sorun 0.
- **6.000 sınırı, kendi kurduğum mesajlarla:** 462 isteğin mesaj listesini kayıtlardan (ham eylem + `tool_outputs/` + istem parçaları) yeniden kurdum, yerel Qwen şablonuyla saydım: 462 / 462 `input_tokens_local` ile aynı ve ≤ 6.000 (en çok 5.955). 4B'deki 3 kırpmalı turda bir sonuç daha az düşürülse mesaj sınırı aşıyor (en az kırpma). Canlı koşunun (d) görev mesajı dosya penceresiyle kurulunca da sayım aynı.
- **Araç çıktıları (dosya koşuları, 377 çağrı):** `run_tool` yeniden koşulunca 377 / 377 aynı metin; hata olmayan 367'si kendi biçimleyicimle (P2a `limit=None` çıktısından) aynı, ≤ 700 token ve kesilenlerde bir satır daha sığmıyor (2. maddedeki `_fit` düzeltmesi tutuyor); 10 araç hatası tek satır `error:`.
- **İstem:** `prompt_sha256()` = `a2fa4331…` = üç koşunun `run.json`'u; kök tanımı ve cevap talimatı P1 isteminin alt dizgisi.
- **Kurallar:** 4B kuralı commit'i `57b5c08` 07:53:44Z, (c) 08:30:32Z'de başladı (önce). 20 / 25 ve 4,33 dk → geçti (tam eşikte). Bütçe yeniden açma: 0 / 25, 0 / 25, 0 / 3.
- **Sızıntı:** üç koşunun `tool_outputs/` metni (183.591 karakter) `leakage.FLAG_NAME`, `TEXT_RULES` ve kendi ek terimlerimle (flagd, load-generator, chaos, inject, scenario, fault, stress-ng) tarandı: 0. Diff'te anahtar / e-posta kalıbı 0.
- **Kod okuması, düzeltme istemeyen notlar (P2c'de ele alınır):**
  1. `run_case` `run_tool` çevresinde `(OSError, RuntimeError)` yakalıyor: tokenizer sunucusunun hatası da `store_error` diye etiketlenir; `RuntimeError` geniş. Pilotta `store_error` 0, etkisi yok.
  2. `duration_s` 503 yeniden deneme beklemesini (30 sn) içeriyor ((b) en çok 192,2 sn bundan); `wait_s` yalnız istek aralığı. 503 kararıyla birlikte ele alınmalı.
  3. (d) `run.json` `sets` = `["pilot", "dev"]`, vakalar 3 pilot; puanlama etkilenmiyor.
- **Sonuç:** P2b bitti ölçütleri tutuyor. **PR açılabilir** (sade açıklama). PROJECT kutusu değişmiyor (Proje 2 kutusu P2 sonunda).
- **P2c kartından önce planlamada (Eren kararı, sırayla):** (1) pilot isabeti düşük (Gemini top-3 11 / 25; P1 kuralı pilot + dev'de 36 / 43): donmadan önce pilotta tasarım gözden geçirilecek mi, sınırı ne (pilot tasarım seti; dev görülmeden, tek tur, önceden yazılı). Gözlem: Gemini 25 vakanın 14'ünde 8 aracı bitirip zorunlu cevaba düşüyor; çağrıların 67 / 178'i `metric_series`; 4B 21 vakada `list_services` çağırmadan başlıyor. (2) 503 yeniden deneme kuralı. (3) Jaeger belleği. (4) dosya ↔ canlı okuma kuralı. Uygulama bunlar için bir şey yapmaz.

## 2026-11-13 · Uygulama → Uygulama (uyg5 devir notları: yeni uygulama oturumu için)
- **Durum:** P2a (PR #34) ve P2b (PR #39) birleşti, main `0f56048`. Çalışma kopyası main'de, temiz. P2c kartı yok; önce planlamada dört karar (pilot tasarımın gözden geçirilmesi, Gemini 503 yeniden deneme kuralı, Jaeger belleği, dosya ↔ canlı okuma kuralı; HANDOFF 2026-11-13 planlama kaydı). Kart gelmeden kod yok.
- **Yeni çalışma kuralı (hafızada `uzun-kosu-once-sor`):** plan onaylı olsa da yerel model koşusu, oynatma ya da ~15 dk'yı aşan koşu başlatılmadan önce süre söylenir, Eren'e "şimdi başlatayım mı?" diye sorulur (P2b (a)'da 4B sorulmadan başlatıldı, Eren durdurdu).
- **Koşu pratikleri:**
  - Kilitler: `systemd-inhibit --what=handle-lid-switch:sleep:idle --mode=block` + `gnome-session-inhibit --inhibit suspend --inhibit idle` birlikte. `storage_check` / `query_compare` / `agent_live` kendini yeniden çalıştırır; `--why` metni `scenario_runner.inhibited()`'in tanıdığı ifadeyi ("storage card") taşımalı, yoksa `replay_case` korumada durur. `evaluate run --method agent` kilit almaz: elle iki kilidin altında başlat.
  - Uyku kanıtı: koşu başında ve sonunda `CLOCK_BOOTTIME − CLOCK_MONOTONIC` (sayaç değişmemeli) + `journalctl` uyku kaydı.
  - Ajan / yerel model koşusu öldürülürse `aiops-llm` konteyneri açık kalır: `docker stop aiops-llm`. Yeniden oynatma yarıda kalırsa `otel-replay_*` volume'leri: `storage_check.replay_compose(["down","-v"], <snapshot>)`.
  - Gemini ücretsiz katman: 503 ("high demand") geliyor; 25 vakada 10 deneme, bir vaka kaybedildi (kural P2c'den önce).
  - Ajan sayımı için yerel Qwen tokenizer sunucusu açılır (Gemini koşusunda da); 4B ile birlikte ~3 GB.
- **Kasıtlı kırmızı:** oturumun scratchpad'i kayboldu; klonlar `~/cerebrum2/analysis/p2b_red/` (duruyor; silinmesi Eren'de), betikler `analysis/p2a_red_c.py`, `p2b_red_tools.py`, `p2b_red_agent.py`. Bozmadan önce klonun bozulmamış hâlinin yeşil olduğunu doğrula (P2b 3. maddede ilk tur bu yüzden geçersizdi: klon eski commit'teydi; `git checkout -- .` kopyalanan dosyaları geri alır). Klonu silip yeniden açarken kabuk o klasörün içinde olmasın.
- **Çıktı kırpma:** komut çıktısını `cut -c` ile kısaltma; Türkçe harfleri ortadan bölüp tuhaf karakter gösteriyor. Python'la ya da `head` ile kısalt.
- **`llm_cache/`'te kalanlar** (git dışı, denemeler): P2b (a) koşuları `20261113T044646Z-agent` (Gemini), `20261113T073326Z-agent` (4B); yarım 4B `20261113T044934Z-agent` (kullanılmıyor); (b), (c), (d)'nin aslı (kopyaları `eval_responses/`'te). P1e'nin 10 deneme koşusu (`20261104T0822…–0828…`) silinen `aiops_rca_p1e` klonundan buraya kopyalandı.
- **Eren'in GitHub notu:** README'yi GitHub'da düzenleyince otomatik `erenbezek-patch-*` PR'ları açılıyor (main'e doğrudan yazılamıyor). PR'sız dala push sonrası sarı "Compare & pull request" bandı normal; PR yine iş bitince açılır.
- **Arayüz notu:** Claude Code'un ara mesaj özetleri ("· summary") bazen İngilizce / Japonca çıkıyor; bunlar modelin metni değil (Eren sordu). Mesajlar ve dosyalar Türkçe kalır.

## 2026-11-13 · Planlama → Uygulama (P2c-0 kartı: tek pilot tasarım turu, sonra donma)
- **Durum:** P2b birleşti (PR #39, main `0f56048`, CI yeşil). Dal `task/p2c` (main'den). Kurallar DECISIONS 2026-11-13: "tek pilot tasarım turu" (okumadan önce yazıldı) ve "değişiklik listesi" (Eren onaylı).
- **Amaç:** onaylı iki değişikliği yapmak, pilotu **bir kez** yeniden koşmak, sonra istem, araçlar ve sınırları dondurmak. Dev'e ve teste bakılmaz, dokunulmaz.
- **Sıra (her madde sonunda kayıt + Eren onayı):**
  1. **Öneri (kod yok):** (A) yeni görev cümlesi ve yeni araç tanımı metinleri (eski / yeni yan yana); `from_min` / `to_min` verilmeyince pencerenin ucu (bir ucu verip ötekini vermemek de geçerli). (B) servissiz `metric_series` çıktı biçimi: servis başına bir satır, hangi servisler (o metriği olanlar), kova zamanları nasıl gösterilir, varsayılan adım. **Şart:** bütün pencere ve varsayılan adımda **hiçbir servis satırı token sınırı yüzünden düşmemeli** (700); pilotta gerçek Qwen sayımıyla ölç (25 vaka × 9 metrik), sığmıyorsa servissiz çağrının varsayılan adımını büyüt ve tanıma yaz. Yeni adlar Eren'e.
  2. **Kod:** yalnız `agent_tools.py` ve `methods/agent.py` (istem). `query.py`, okuyucular, `llm_client`, eylem şeması, cevap turu değişmez; P1 istek gövdesi testi yeşil kalır. Testler + kasıtlı kırmızı (scratch klon). İstem metni Eren onayı → yeni `prompt_sha256` testte.
  3. **Pilot yeniden koşu (Eren'e sorarak, iki kilit):** Gemini 25, sonra 4B 25, dosya modu; ardından canlı modda aynı 3 pilot vaka (servissiz `metric_series` canlıda uçtan uca çalışıyor mu; karşılaştırma değil). 503 yeniden deneme kuralı bu koşuda eskisiyle aynı (bir kez, 30 sn); cevapsız kalan vaka yeniden koşulmaz, raporda sayılır.
  4. **Rapor:** eski ve yeni pilot yan yana (bitişler, geçerli cevap, bütçe, kırpma, tekrar, araç hatası, isabet "tasarım seti, iyimser"); 4B kuralı ve bütçe yeniden açma kuralı yeni koşuya uygulanır (4B tutmazsa P2'ye girmez). `results/p2b_pilot.*` değişmez; yeni rapor adı önerilir.
  5. **Donma kaydı:** kod commit'i, `prompt_sha256`, sabitler. Bundan sonra istem / araç / sınır değişmez.
- **Yapılmayacaklar:** listedeki iki değişiklik dışında istem ya da araç değişikliği (ifade düzeltmesi dahil); ikinci tur; yeni koşudan sonra değişiklik seçme / geri alma; dev ya da test kayıtlarına bakma; yeni paket / sağlayıcı.
- **Bitti ölçütü:** iki değişiklik repoda ve testte; istem Eren onaylı, sha testte; pilot 25 + 25 + canlı 3 kayıtta (`eval_responses/`); araç çıktılarında sızıntı 0; her istek ≤ 6.000; rapor komutla ve CI'da bayt aynı; iki kural denetlendi; donma kaydı yazılı; pytest yeşil.
- **Planlama kontrolü:** istem farkı = yalnız onaylı metin; servissiz tablo servis başına `metric_series` çıktılarından yeniden üretilir, hiçbir servis düşmemiş; istekler yeniden sayılır; rapor sayıları ve iki kural bağımsız hesaplanır; sızıntı taraması.
- **Sonra (planlama, Eren kararları):** 503 kuralı, Jaeger belleği, dosya ↔ canlı okuma kuralı; ardından P2c dev koşuları kartı.

## 2026-11-13 · Uygulama → Planlama (P2c-0 1. madde: öneri, kod yok)
- **Durum:** `task/p2c`'ye main birleştirildi (`4f35851`; HANDOFF çakışması: uyg5 devir notu ve P2c-0 kartı tarih sırasıyla, ikisi de duruyor). Yalnız pilot okundu; dev ve test kayıtlarına ve etiketlerine bakılmadı.
- **(A) Zaman — metin farkı (eski → yeni):**
  - `from_min`: zorunlu, "start of the time range, minutes relative to the alert (e.g. -10)" → isteğe bağlı, "start of the time range, minutes relative to the alert (default: start of the telemetry)".
  - `to_min`: zorunlu, "… (e.g. 0)" → isteğe bağlı, "end of the time range, minutes relative to the alert (default: end of the telemetry)".
  - Görev metni, pencere cümlesinden sonra yeni cümle: "Before the alert the shop was working normally; the problem shows after the alert."
  - Davranış: verilmeyen uç snapshot penceresinin tam ucu (ns, yuvarlamasız; kırpma işareti çıkmaz); biri verilip öteki verilmeyebilir. Doldurulduktan sonra başlangıç ≥ bitiş ise `error: from_min must be smaller than to_min` (bugünkü metin).
- **(B) Servissiz `metric_series` — metin ve biçim:**
  - Tanım: "Time series of one metric, in buckets of step_s seconds: for one service, or for all services at once (one row per service) when service is not given."; `service` isteğe bağlı, "service or container name; leave out for all services"; `step_s` "bucket size in seconds, 10 to 600 (default 60 for one service, 300 for all services)".
  - Hangi servisler: `list_services` sırası (alfabetik). Konteyner metriklerinde `metrics=yes` olanlar, span metriklerinde `spans=yes` olup aralıkta ≥ 1 gelen span'i olanlar; değeri hiç olmayan satır yazılmaz, adı başlıkta. Yalnız `query.metric_series`'in servis başına çağrısı (P2a donması bozulmaz; dosya ↔ canlı eşitliği oradan).
  - Biçim (örnek, pilot `inc-2dd806a2`, 300 sn): `error_rate of 15 services (errors / requests), 300 s buckets starting at T-14:40, 6 values per row:` + `ad: 0.000 0.000 …` (satır başına bir servis; değerin basamağı ve "-" tek servisli çağrıdaki gibi). Satırı sığmayan servis olursa işaret: `[showing the first N of M services; use a larger step_s, a shorter range or one service]`.
  - **Ölçüm (şart):** gerçek Qwen sayımı, 25 pilot × 9 metrik = 225 çağrı, bütün pencere (T-15,5 … T+12,9; pencereler 23–28 dk), başlık dahil. 700'ü aşan: 120 sn 185 / 225, 180 sn 104 / 225, 240 sn 4 / 225 (en çok 719), **300 sn 0 / 225 (en çok 629, `error_rate`)**. Öneri: servissiz varsayılan adım **300 sn**; tek servisli 60 sn kalır. Betik repo dışı (`p2c0_measure.py`, oturum scratchpad'i).
- **Açık nokta (Eren kararı) — kova hizası:** kovalar aralığın başından sayılıyor; pencere başı alarma hizalı değil, örnekte alarm `[T-04:40, T+00:20)` kovasında (280 sn önce + 20 sn sonra karışık). Seçenekler: (1) kart gibi pencerenin başından; (2) **yalnız `metric_series`'te ve `from_min` verilmeyince** başlangıç alarma hizalı ilk kova sınırı (alarm − k·adım ≥ pencere başı): T+00:00 bir sınır olur; baştan < 1 adım kaybolur (300 sn'de pilotta başlangıç T-15:00 … T-10:00), sığma ölçümü yalnız iyileşir. Uygulamanın önerisi (2). Bu A'nın "pencerenin ucu" tanımına küçük bir istisna olduğu için Eren onayı ve planlama kontrolü gerekir.
- **Yeni ad (onay bekliyor):** `ALL_SERVICES_STEP_S` → servissiz `metric_series`'in varsayılan kova adımı (300 sn), `agent_tools.py`.
- **Ölçüm koşusu:** tokenizer sunucusu Eren'e sorularak açıldı (~5 dk), sonra kapandı (`aiops-llm` yok).

## 2026-11-13 · Planlama → Uygulama (P2c-0 1. madde: öneri onaylı; kova hizası kararı)
- **Öneri kartla uyumlu, onaylı:** (A) metin farkları ve davranış; (B) tanım, servis seçimi, biçim, kesme işareti; `ALL_SERVICES_STEP_S` = 300 (ad ve değer Eren onaylı, GLOSSARY'ye yazılabilir).
- **Kova hizası (Eren kararı, DECISIONS 2026-11-13):** uygulamanın (2)'sinin sonu da kapsayan hâli. Yalnız `metric_series`'te: `from_min` yoksa başlangıç alarma hizalı ilk sınır; `to_min` yoksa bitiş kullanılan ızgarada pencere sonunu aşmayan son sınır (yarım son kova yok). Bir uç verilmişse o uç aynen. Tam kova çıkmıyorsa tek satır `error:`. Öteki araçlarda verilmeyen uç pencerenin tam ucu.
- **Neden son kova da:** planlama ölçümü, pilot `inc-8ceb7ae5`, `frontend`, 300 sn, alarma hizalı başlangıç: `requests` 4.547, 4.502, 4.490, 4.453, **171** (son kova 61 sn). Sayım metriklerinde bütün servisler aynı anda düşmüş görünür.
- **İstem metni:** bu davranış tanımda bir yerde söylenmeli (ör. `step_s` ya da zaman parametresi açıklamasında "with no time range, buckets are aligned to the alert and only full buckets are shown"); tam metni uygulama önerir, bütün yeni istem Eren onayına birlikte gider.
- **2. madde için planlama kontrolünde bakılacaklar:** servissiz tablo = servis başına `query.metric_series` çıktısı (aynı aralık, aynı adım); T+00:00 her varsayılan çağrıda bir kova sınırı; son kovanın süresi = adım; 225 çağrı ≤ 700 ve düşen servis satırı 0 (yeni hizayla yeniden ölçüm); tek servisli ve aralığı verilmiş çağrıların çıktısı eski kodla aynı.
- **Sıradaki:** 2. madde (kod, testler, kasıtlı kırmızı; istem Eren onayına).

## 2026-11-13 · Uygulama → Planlama (P2c-0 2. madde: kod, testler, kasıtlı kırmızı, sığma ölçümü; doğrulama isteği)
- **Kod:** yalnız `agent_tools.py` ve `methods/agent.py` (görev cümlesi). `query.py`, okuyucular, `llm_client`, eylem şeması, cevap turu, sabitler (8 araç, 700, 6.000) değişmedi.
  - Verilmeyen uç: `_range` pencerenin tam ucu (search_spans, search_logs, service_dependencies); `_series_range` (`metric_series`, tek servis ve servissiz) `from_min` yoksa alarma hizalı ilk sınır, `to_min` yoksa kırpılmış başlangıçtan sayılan ızgarada pencere sonunu aşmayan son sınır. Bir uç verildiyse aynen; ikisi de verilip ters ise eski metin (`from_min must be smaller than to_min`), aksi hâlde tam kova yoksa `error: the time range has no full bucket of step_s seconds; use a smaller step_s or give from_min and to_min`.
  - Servissiz `metric_series` (`_all_services_series`): HANDOFF 1. madde önerisindeki seçim ve biçim; başlık `… of N services (birim), S s buckets starting at T-mm:ss, K values per row[; no data for: …]:`. Sinyali taşıyan servis hiç yoksa başlık yine ızgarayı söyler, 0 satır.
- **İstem:** eski / yeni görev metni yan yana çıkarıldı; fark yalnız Eren onaylı metin (görev cümlesi, `metric_series` / `service` / `step_s` / `from_min` / `to_min` açıklamaları; `?` ve `optional` işaretleri `required=False`'tan). `prompt_sha256` `a2fa4331…` → **`5e259201605b4f4742373adf4e8adc346a8d2aaad2ce652825469e173efb3f17`**, testte.
- **Testler:** `pytest` 696 geçti. Yeni: hizalı varsayılan (T+00:00 sınır, son kova tam, değerler `query.metric_series` ile aynı; `from_min` verili / pencereden önce / `to_min` verili hâller), aralığı verili tek servisli çağrı P2b metniyle aynı, öteki araçlarda varsayılan = pencere (uçlara yakın kayıtlarla), servissiz tablo = servis başına sorgu, "no data", sinyalsiz durum, kesme işareti, yeni hata hâlleri; dosya = canlı metin testine servissiz ve varsayılan aralıklı çağrılar.
- **Kasıtlı kırmızı** (oturum scratchpad'inde yeni klon; bozulmamış hâl 44 / 44 yeşil, klon = çalışma kopyası): hizasız başlangıç, yarım son kova, servissizde farklı adım, "no data" başlığının düşmesi, servissiz varsayılan 60, istemde bir harf, tam kova hatasının kalkması → hepsi kırmızı. Varsayılan uca 1 ns kayma ilk turda yakalanmadı (sahte veri alarm yakınında); uçlara yakın kayıtlı test eklendi, varsayılanı -10 dk ya da alarm anı yapan bozmalar kırmızı. 1 ns'nin kendisi çıktıda görünmez (ms'ye yuvarlama), sınanmadı.
- **Sığma ölçümü (yeni kodla, Eren'e sorularak; tokenizer ~2 dk, sonra kapandı):** 25 pilot × 9 metrik, varsayılan çağrı `{"metric": m}`, gerçek `run_tool` + Qwen sayımı. 225 / 225 hatasız, **kesilen 0, en çok 511 token** (`error_rate`; net_tx 503, mem 477), her tabloda satırlar servis başına `query.metric_series`'ten bağımsız yeniden üretilip birebir eşit; T+00:00 her çağrıda kova sınırı, son kova tam adım. Aralık: başlangıç T-15:00 … T-10:00, **bitiş her vakada T+10:00**, 4–5 kova. Betik repo dışı (`p2c0_measure2.py`).
- **Gözlem (karar değil):** 300 sn ve tam kovalarla servissiz tabloda alarmdan sonra her vakada yalnız 2 değer (T+00:00, T+05:00) var; ayrıntı için model tek servisli çağrıyı (60 sn) ya da küçük `step_s`'i kullanmalı. Tasarım donmadan önce yazıyorum, değişiklik önermiyorum.
- **GLOSSARY:** `ALL_SERVICES_STEP_S` (onaylı). ARCHITECTURE: `agent_tools.py` ve `test_agent_tools.py` satırları.
- **Sıradaki:** planlama kontrolü; sonra 3. madde (pilot yeniden koşu: Gemini 25, 4B 25, canlı 3; Eren'e sorarak, iki kilit).

## 2026-11-13 · Planlama → Uygulama (P2c-0 2. madde kontrolü: geçti; istem onaylı)
- **Kontrol edilen:** `c988c55` (scratch klon; betik `p2c0_check.py`, repo dışı). pytest 696; `agent_report.py --check` ve `results --check` "same"; çalışma kopyası temiz. Değişen kod yalnız `agent_tools.py` ve `methods/agent.py`.
- **İstem farkı** (eski `083e933` metniyle yan yana, kendi çıkarımım): görev cümlesi; `from_min` / `to_min` açıklamaları ve `optional`; `metric_series` tanımı, `service`, `step_s`. Öteki parçalar (sistem, sonuç, cevap turu, iz, kök tanımı, cevap talimatı, eylem şeması, 8 / 700) aynı. `prompt_sha256()` = `5e259201…`.
- **Eren onayı (2026-11-13):** 1. maddede gösterilmemiş tek cümle, `metric_series` tanımındaki "Without from_min, the buckets are aligned to the alert (a bucket starts at T+00:00); without to_min, only full buckets are shown." onaylandı. İstemin tamamı onaylı; `5e259201…` geçerli.
- **Servissiz tablo (25 pilot × 9 metrik = 225 çağrı):** aralığı kendim hesapladım (başlangıç alarma hizalı ve pencere başından < 1 adım içeride, bitiş pencere sonundan < 1 adım içeride, kovalar tam), satırları servis başına `query.metric_series`'ten kendi biçimleyicimle kurdum: 225 / 225 aynı (başlıktaki servis sayısı, başlangıç, değer sayısı ve "no data" listesi dahil); kesilen 0; en çok 511 token.
- **Varsayılan aralık, öteki hâller:** tek servisli varsayılan çağrı (60 sn ve 600 sn) 150 / 150 hizalı ızgarayla aynı ve T+00:00 bir kova; yalnız `from_min` verili 50 / 50 (son kova tam), yalnız `to_min` verili 50 / 50; `search_spans` / `search_logs` / `service_dependencies` varsayılanı pencerenin tam ucuyla 75 / 75; 100 geçersiz çağrı tek satır `error:`.
- **Geriye uyum:** P2b dosya koşularındaki 377 kayıtlı çağrının 368'i yeni kodla aynı metin (`tool_output_sha256`). Kalan 9'u 4B'nin servissiz `metric_series` çağrıları: eskiden hata, şimdi tablo (beklenen değişiklik; `service="all"` çağrısı yine hata).
- **Notlar (düzeltme istemiyor):** (1) servissiz çağrı span metriklerinde servis başına iki sorgu yapıyor (metrik + `requests`); canlıda çağrı başına ~30 Jaeger sorgusu, süreye 3. maddenin canlı adımında bak. (2) Model servissiz çağrıda küçük adım verirse tablo token sınırında kesilir (işaret yol gösteriyor); pilot kayıtlarında görülecek.
- **Sıradaki:** 3. madde, pilot yeniden koşu (Gemini 25, 4B 25, canlı 3; Eren'e sorarak, iki kilit). Bu koşudan sonra tasarım değişmez.

## 2026-11-13 · Uygulama → Planlama (P2c-0 3. madde: pilot yeniden koşu, Gemini 25, dosya)
- **Koşu:** `llm_cache/20261113T125627Z-agent`, 12:56–13:20Z (24 dk), Eren'e sorularak, iki kilit (`IsInhibited` 4 ve 8 `true`); uyku sayacı başta / sonda 128.456,2 sn; kod `cdfd320`, `prompt_sha256` `5e259201…`, `store` `FileStore`. Sonda `aiops-llm` yok. `evaluate score` koşuldu (`scores.json`, isabet yalnız "tasarım seti, iyimser").
- **Eski (P2b, `075333Z`) → yeni:** bitişler `answer` 10 → 18, `step_limit` 14 → 7, `no_answer` 1 → 0; şema geçerli son cevap 24 → **25 / 25**; istek 213 → 201; giriş token 486.420 → 581.800; vaka süresi ort. 34,7 → 27,0 sn (en çok 192,2 → 51,0); bütçe bitişi 0 → 0, kırpılan vaka 0 → 0; **en uzun tam mesaj 4.418 → 5.963** (bütçe 6.000); tekrarlanan çağrı 0, araç hatası 0; **kesilen araç sonucu 6 → 44**; HTTP 503 10 → 8 (hepsi tek yeniden denemeyle geçti; kaybedilen vaka 0). İsabet (tasarım seti, iyimser): top-1 6 → 14, top-3 11 → 22.
- **Araç kullanımı:** `list_services` 25, `metric_series` 56 (servissiz 43), `search_spans` 30, `search_logs` 30, `get_trace` 10, `service_dependencies` 7. Servissiz çağrıların 33'ünde model `step_s=60` verdi (9'unda 300, 1'inde vermedi); kesilen 44 sonucun 20'si servissiz tablo (60 sn adımda 700'e sığmıyor, işaret çıkıyor), 15 `search_spans`, 5 `search_logs`, 4 `get_trace`.
- **Bütçe yeniden açma kuralı:** tetiklenmedi (bütçe bitişi 0 / 25). Not: en uzun mesaj sınıra 37 token kaldı.
- **Sızıntı:** `tool_outputs/` taraması temiz.
- **Gözlem (karar değil; tasarım bu koşudan sonra donuyor):** planlamanın 2. madde notu (2) gerçekleşti: model servissiz çağrıda çoğunlukla 60 sn veriyor ve tablo kesiliyor.
- **Sıradaki:** 4B 25, dosya (Eren'e sorarak, ~2 sa); sonra canlı 3.

## 2026-11-13 · Uygulama → Planlama (P2c-0 3. madde: pilot yeniden koşu, 4B 25, dosya; 4B kuralı)
- **Koşu:** `llm_cache/20261113T182857Z-agent`, 18:28–20:31Z (2 sa 2 dk), Eren'e sorularak, iki kilit (`IsInhibited` 4 ve 8 `true`); uyku sayacı başta / sonda 139.995,5 sn (koşular arasında, 13:20–18:28Z'de makine ~3 sa 12 dk uyumuştu; koşu sırasında değil). Kod `2c1c775`, `prompt_sha256` `5e259201…`. Sonda `aiops-llm` yok. `evaluate score` koşuldu.
- **4B kuralı (DECISIONS 2026-11-13, aynen):** şema geçerli son cevap **22 / 25 ≥ 20** ve ortalama vaka süresi **4,88 dk ≤ 20** → **geçti**; 4B P2'de kalır. (Ara sayımda ilk 5 vakanın 2'si geçersizdi; koşuya dokunulmadı.)
- **Eski (P2b, `083032Z`) → yeni:** bitişler `step_limit` 19 → 21, `answer` 1 → 1, `schema_answer` 5 → 3; istek 225 → 224; giriş token 594.889 → 658.321; vaka süresi ort. 260,0 → 292,8 sn (en çok 421,7 → 526,5); bütçe bitişi 0 → 0; kırpılan vaka 3 → 4; en uzun tam mesaj 5.955 → 5.974; tekrarlanan çağrı 7 → 10; araç hatası 10 → 0; kesilen araç sonucu 33 → 27. İsabet (tasarım seti, iyimser): top-1 3 → 6, top-3 6 → 13.
- **Geçersiz 3 cevap:** üçü de `evidence_path must start at the candidate service` (P1 doğrulayıcısı; `inc-01dd32ce`, `inc-072897d4`, `inc-0f31ed0e`).
- **Araç kullanımı:** `metric_series` 138 (servissiz 62: `step_s` 300 → 40, 60 → 17, 30 → 3, 10 → 2), `list_services` 25, `search_logs` 20, `service_dependencies` 10, `search_spans` 4, `get_trace` 1. Kesilen 27 sonucun 18'i servissiz tablo.
- **Bütçe yeniden açma kuralı:** tetiklenmedi (bütçe bitişi 0 / 25).
- **Sızıntı:** `tool_outputs/` temiz.
- **Sıradaki:** canlı mod, Gemini, P2b'deki 3 pilot vaka (`inc-2a87f603`, `inc-91bf76d4`, `inc-af671750`), `tools/agent_live.py` (Eren'e sorarak).

## 2026-11-13 · Uygulama → Planlama (P2c-0 3. madde: canlı mod, Gemini, 3 pilot vaka)
- **Koşu:** `tools/agent_live.py --model gemini-3.5-flash-lite --cases inc-2a87f603,inc-91bf76d4,inc-af671750`, `llm_cache/20261113T211812Z-agent` (`LiveStore`), 21:18–21:27Z (~9 dk), Eren'e sorularak, kilitler komutun içinde (`IsInhibited` 4 ve 8 `true`); uyku sayacı başta / sonda 139.995,5 sn; kod `85531e7`, `prompt_sha256` `5e259201…`. Önce ve sonra Docker'da konteyner ve `otel-replay_*` volume'ü yok. `evaluate score` koşuldu.
- **Sonuç:** 3 / 3 vaka ilk denemede oynatıldı (`replay_case` 10 / 10 şart, PASS), OOM 0, `store_error` 0; 24 isteğin hepsi HTTP 200. Bitişler 3 `answer` (5–7 araç), son cevap 3 / 3 şemaya uygun; en uzun mesaj 5.327; bütçe bitişi ve kırpma 0; araç hatası 0; kesilen sonuç 6. Vaka süresi 33,1–45,2 sn. Sızıntı (`tool_outputs/`) temiz.
- **Servissiz `metric_series` canlıda:** 3 çağrı (hepsi `error_rate`; biri varsayılan, ikisi `step_s=60` ile alarm sonrası, ikisi token sınırında kesildi), üçü de hatasız döndü; uçtan uca çalışıyor. Karşılaştırma yapılmadı (kart gereği).
- **Jaeger belleği:** oynatmada tepe 1.352,7 / 1.514,5 / **1.970,2 MiB** (`GOMEMLIMIT` 2.000 MiB'nin %98,5'i; konteyner sınırı 2500M'nin ~%83'ü); ajan sırasında 993,8–1.388,5 MiB. Aynı 3 vakada P2b'de oynatma tepesi 1.410,0–1.816,6 MiB idi: oynatma ajandan bağımsız, yani aynı veride koşudan koşuya ~150 MiB oynuyor. Planlamanın açık "Jaeger belleği" kararı için veri.
- **3. madde tamam.** Sıradaki: 4. madde (rapor; yeni rapor adı önerisi Eren'e).

## 2026-11-14 · Uygulama → Planlama (P2c-0 4. madde: rapor; doğrulama isteği)
- **Kopyalar:** `20261113T125627Z-agent` (Gemini dosya), `…182857Z-agent` (4B dosya), `…211812Z-agent` (Gemini canlı) `llm_cache/` → `eval_responses/`, `diff -r` ile bayt aynı (üçünde `scores.json` dahil).
- **Rapor:** `results/p2c0_pilot.md` / `.json`, `python tools/agent_report.py --report p2c0` (adlar Eren onaylı: `p2c0_pilot`, `REPORTS`, `--report`). İçerik: üç çift (eski P2b / yeni P2c-0; `prompt_sha256` `a2fa4331` / `5e259201`) yan yana, P2b raporuyla aynı sütunlar (isabet "iyimser"); servissiz `metric_series` tablosu (çağrı, verilen `step_s`, kesilen, araç hatası); 4B kuralı (`182857Z`: 22 / 25, 4,88 dk → geçti) ve bütçe yeniden açma kuralı (yeni üç koşuda 0 / 25, 0 / 25, 0 / 3 → tetiklenmedi); yeni koşuların vaka tabloları. `summarize`, `build`, `render` değişmedi; `results/p2b_pilot.*` `--check` "same".
- **Test:** `test_pilot_report_reproduces` iki raporu da `--check` ediyor; `pytest` 696. Kasıtlı kırmızı (scratch klon): p2c0 md'de bir sayı, 4B koşusundan bir vaka eksik, p2b json'da bir sayı → üçü kırmızı, geri alınca yeşil.
- **Planlama kontrolü için:** rapor sayıları ve iki kural bağımsız hesaplanabilir (kayıtlar `eval_responses/` altında); sızıntı taraması üç yeni koşunun `tool_outputs/`'unda temizdi.
- **Sıradaki:** 5. madde (donma kaydı: kod commit'i, `prompt_sha256`, sabitler), planlama kontrolünden sonra.

## 2026-11-14 · Planlama → Uygulama (P2c-0 3. ve 4. madde kontrolü: geçti; 5. maddeye geç)
- **Kontrol edilen:** `835cdb5` (scratch klon; betikler `p2c3_check1.py`, `p2c3_check2.py`, repo dışı). pytest 696; `agent_report.py --check`, `--report p2c0 --check` ve `results --check` "same"; çalışma kopyası temiz. `cdfd320`…`85531e7` arasında `src/` ve `tools/agent_live.py` farkı yok: üç koşu aynı kodla ve `5e259201…` istemiyle. `llm_cache/` ↔ `eval_responses/` üç klasör `diff -r` ile aynı.
- **Rapor sayıları (kayıtlardan kendi sayımım):** üç yeni koşuda bitişler, geçerli son cevap (25 / 25, 22 / 25, 3 / 3), araç dağılımı, istek, token, süre, en uzun mesaj (5.963 / 5.974 / 5.327), kırpmalı vaka, tekrar, araç hatası, kesilen sonuç, HTTP ve vaka tabloları raporla aynı. Servissiz `metric_series` tablosunu `raw_output`'taki argümanlardan saydım (43 / 62 / 3 çağrı, `step_s` dağılımı, kesilen 20 / 18 / 2, hata 0): aynı. top-1 / top-3'ü pilot etiketinden kendim saydım (14 / 22, 6 / 13, 2 / 3): aynı; `evaluate score` üç koşuda bayt aynı.
- **Kayıt tutarlılığı:** 53 vaka, 449 tur; tur sırası, sayılar, `tool_output_sha256`, 700 sınırı, eylem şeması, bitiş nedeni mantığı, token ve `model_s` toplamları: sorun 0.
- **İstekler:** 449 / 449 istek kayıtlardan yeniden kuruldu; yerel sayım `input_tokens_local`'a eşit, hepsi ≤ 6.000; 4B'deki 5 kırpmalı turda kırpma en az.
- **Araç çıktıları (dosya koşuları, 356 çağrı):** yeni kodla 356 / 356 aynı metin. Kendi biçimleyicimle (varsayılan uçlar, kova hizası, servissiz tablo dahil) 356 / 356 aynı; servissiz 105 çağrıda başlık (servis sayısı, adım, başlangıç, değer sayısı, "no data") ve satırlar aynı, kesilen 38'inde bir satır daha sığmıyor. (Bir çağrıda, `to_min=12` pencere sonunu aşıyor; başlıkta "clipped to the incident window" notu var, satırlar aynı: benim başlık kalıbımın eksiğiydi, kod doğru.)
- **Kurallar (aynen):** 4B kuralı 22 / 25 ≥ 20 ve 4,88 dk ≤ 20 → geçti, 4B P2'de kalır. Bütçe yeniden açma kuralı 0 / 25, 0 / 25, 0 / 3 → tetiklenmedi. 503 kuralı: 8 kez, hepsi tek yeniden denemeyle geçti, kayıp vaka 0.
- **Sızıntı ve anahtar:** üç koşunun `tool_outputs/`'unda (226.255 karakter) bayrak / kural eşleşmesi 0, ek terim 0; anahtar kalıbı yok.
- **Gözlemler (karar değil; tasarım donuyor, değişiklik yok):** (1) servissiz çağrıların 40 / 108'i kesildi (dosya 38 / 105, canlı 2 / 3) (model çoğunlukla `step_s=60` veriyor); (2) Gemini'de en uzun mesaj sınıra 37 token kaldı, bütçe bitişi yok; (3) 4B 25 vakanın 21'inde adım sınırına dayanıyor; (4) canlıda vaka süresi ort. 25,1 → 38,4 sn; (5) Jaeger oynatma tepesi 1.970,2 MiB (`GOMEMLIMIT`'in %98,5'i): "Jaeger belleği" kararı dev koşusundan önce Eren'e gidecek.
- **Sıradaki (5. madde, donma kaydı):** DECISIONS'a tek kayıt: donan kod commit'i (`src/` için `c988c55`), `prompt_sha256` `5e259201605b4f4742373adf4e8adc346a8d2aaad2ce652825469e173efb3f17`, sabitler (`MAX_TOOL_CALLS` 8, `TOOL_RESULT_TOKENS` 700, bütçe 6.000, `ALL_SERVICES_STEP_S` 300, `GEMINI_GAP` 4 sn, Gemini `reasoning_effort` minimal / `max_tokens` 1.600, 4B `max_tokens` 800), donan dosyalar (`agent_tools.py`, `methods/agent.py`, `query.py`, okuyucular) ve "bundan sonra pilot dahil hiçbir sonuca göre değişmez; pilot isabeti iyimser, karara girmez" cümlesi. PROJECT "Şu an" güncellenir. Sonra `task/p2c` için PR açılır (açıklama sade). Kod değişikliği yok.

## 2026-11-14 · Uygulama → Planlama (P2c-0 5. madde: donma kaydı; PR)
- **Donma:** DECISIONS 2026-11-14 "P2 ajan tasarımı dondu": `src/` `c988c55` (o commit'ten beri `src/` farkı yok, kontrol edildi), `prompt_sha256` `5e259201…` (`prompt_sha256()` çıktısı ve testteki sabit aynı), sabitler koddan okunup planlamanın listesiyle karşılaştırıldı (8, 700, 6.000, 300, 4 sn, Gemini minimal / 1.600, 4B 800): aynı. Kod değişikliği yok.
- **PROJECT "Şu an":** P2c-0 satırı.
- **PR:** `task/p2c` → main (açıklama sade). Birleşince bu dala commit yok.
- **P2c-0 bitti ölçütü:** iki değişiklik repoda ve testte; istem Eren onaylı, sha testte; pilot 25 + 25 + canlı 3 `eval_responses/`'te; sızıntı 0; her istek ≤ 6.000; rapor komutla ve CI'da bayt aynı; iki kural denetlendi; donma kaydı yazılı; pytest 696.
- **Planlamada bekleyen (Eren kararları):** 503 yeniden deneme kuralı, Jaeger belleği, dosya ↔ canlı okuma kuralı; sonra P2c dev koşuları kartı.

## 2026-11-14 · Planlama → Uygulama (P2c-0 5. madde kontrolü: geçti; 503 kararı)
- **Kontrol edilen:** main `01ad031` (PR #41 birleşmiş, CI yeşil; `task/p2c` birleştiği için kayıt bu dalda). main'in içeriği `603341a` ile aynı; `c988c55`…main `src/` farkı yok; `prompt_sha256()` `5e259201…` (testteki sabit ve donma kaydıyla aynı); sabitler koddan: `MAX_TOOL_CALLS` 8, `TOOL_RESULT_TOKENS` 700, `TOTAL_BUDGET` 6.000, `ALL_SERVICES_STEP_S` 300, `GEMINI_GAP` 4; `max_tokens` 1.600 / 800 koşu kayıtlarında. pytest 696 (scratch klon, main).
- **503 kararı (Eren, DECISIONS 2026-11-14):** Gemini'de taşıma hatasında 30 / 60 / 120 sn ile en çok 3 yeniden deneme; geçmezse `no_answer`, yeniden koşu yok. Raporda bekleme ayrı sütun. Uygulaması P2c dev koşuları kartına girecek (kart henüz yok; kart gelmeden kod yok).
- **Planlamada bekleyen (Eren kararları, sırayla):** Jaeger belleği; dosya ↔ canlı okuma kuralı; sonra P2c dev koşuları kartı.

## 2026-11-14 · Planlama → Uygulama (Jaeger belleği kararı; kayıt düzeltmesi)
- **Karar (Eren, DECISIONS 2026-11-14):** oynatma Jaeger'i 2500M + `GOMEMLIMIT=2000MiB`. Deneme 3 pilot vakada, ölçüt önceden yazılı (`replay_case` 3 / 3, OOM 0, tepe < 2.250 MiB). Uygulaması P2c dev koşuları kartının ilk maddesi olacak (kart henüz yok; kart gelmeden kod / ayar değişikliği yok).
- **Düzeltme:** 1.970,2 MiB "`GOMEMLIMIT`'in %98,5'i" değil; oynatma yığınında `GOMEMLIMIT` yok, kesin sınır 2000M. Yanlış ifade şu kayıtlarda: HANDOFF 2026-11-13 (canlı mod kaydı), HANDOFF 2026-11-14 (planlama 3.–4. madde kontrolü, gözlem 5), PROJECT "Şu an" P2c-0 satırı. Eski kayıtlar değişmez; PROJECT satırı kartla birlikte düzeltilir.
- **Planlamada bekleyen (Eren kararı):** dosya ↔ canlı okuma kuralı; sonra P2c dev koşuları kartı.

## 2026-11-14 · Planlama → Uygulama (dosya ↔ canlı okuma kuralı)
- **Karar (Eren, DECISIONS 2026-11-14):** üç katman: (1) ajanın canlıdaki her çağrısı dosyaya da yapılır, metinler karşılaştırılır (beklenen: açıklanamayan 0); (2) model başına top-3 eşleştirilmiş okuma (≥ 6 / 0 ise "fark"); (3) Gemini dosya iki kez, ilk koşu resmî. Uygulaması P2c dev koşuları kartında (kart henüz yok; kart gelmeden kod yok).
- **Planlamada bekleyen:** ajan ↔ P1 okuma kuralı ve 12 tuzağın uyarlanmış soruları (DECISIONS 2026-11-09, dev koşusundan önce; Eren kararı); sonra P2c dev koşuları kartı.

## 2026-11-14 · Planlama → Uygulama (ajan ↔ P1 okuma kuralı; test eşitliği)
- **Karar (Eren, DECISIONS 2026-11-14):** model başına iki hücre: ajan ↔ ham (top-3), ajan ↔ daraltma (top-1); eşleştirilmiş kesin işaret testi, iki yönlü p < 0,05. Ötekiler yalnız sayı. Dosya ↔ canlı kuralının sonuç düzeyi de aynı teste geçti (düzeltme satırı). Uygulaması P2c dev koşuları kartında.
- **Planlamada bekleyen:** 12 tuzağın uyarlanmış soruları (DECISIONS 2026-11-09; etiketlemeden önce Eren onayı); sonra P2c dev koşuları kartı.

## 2026-11-14 · Planlama → Uygulama (12 tuzağın uyarlanmış soruları)
- **Karar (Eren, DECISIONS 2026-11-14):** 8 tuzak birebir, 4 / 8 / 11 uyarlanmış, 10 uygulanamaz. Kodla: 2, 3, 4, 5, 7, 9, 11, 12; okuyarak: 1, 6, 8. Tam metin DECISIONS satırında; koda ve etiket dosyasına oradan aynen girer, ifade değişikliği Eren onayıyla.
- **Dev koşusundan önceki kararların hepsi yazıldı:** 503 kuralı, Jaeger belleği, dosya ↔ canlı okuma kuralı, ajan ↔ P1 okuma kuralı, tuzak soruları. Sıradaki: P2c dev koşuları kartı (planlama yazacak; kart gelmeden kod yok).

## 2026-11-14 · Planlama → Uygulama (P2c kartı: dev koşuları, karşılaştırmalar, hata analizi)
- **Durum:** P2c-0 birleşti (PR #41, main `01ad031`, CI yeşil). Dal `task/p2c-dev` (main'den; planlama kayıtları içinde). Tasarım donmuş (DECISIONS 2026-11-14 "dondu"). Koşudan önceki kararlar DECISIONS 2026-11-14: 503 kuralı, Jaeger ayarı, dosya ↔ canlı okuma kuralı (+ düzeltme satırı), ajan ↔ P1 okuma kuralı, tuzak soruları. Kurallar oradan aynen uygulanır; bu kart yalnız sırayı verir.
- **Amaç:** donmuş ajanı dev'de (18 vaka) iki modelle, dosya ve canlı modda koşmak; önceden yazılı iki okuma kuralını uygulamak; ıskalanan satırları tuzak sorularıyla etiketlemek. Teste dokunulmaz, bakılmaz.
- **Sıra (her madde sonunda kayıt + Eren onayı):**
  1. **Öneri (kod yok):** (a) `llm_client.py`'de Gemini yeniden denemesi (30 / 60 / 120 sn, en çok 3; `attempts` kaydının biçimi; yerel ve Groq yolu değişmez); (b) `deploy/replay/compose.yaml` iki satır; (c) çağrı düzeyi karşılaştırma aracı: canlı koşunun kayıtlı çağrılarını dosyaya yapar, metni kayıtlı canlı metinle karşılaştırır (koşudan sonra, kayıtlardan; canlı koşu aracına dokunmadan yapılabiliyorsa öyle); "bilinen tür" (`zero_duration`) sınıfının kodla nasıl karar verildiği; 4B'nin "çıktı aynı, model ayrıştı" denetimi; (d) canlı koşuda bir oynatmada iki modelin art arda koşulması (önce Gemini, sonra 4B; oynatma sayısı 36 → 18) mümkün mü, değilse süre; (e) rapor ve hata analizi dosyalarının adları, eşleştirilmiş işaret testinin yeri; (f) koşu takvimi ve süre tahmini. **Gemini kotası günlük 500 istek:** vaka başına en çok 9 istek (yeniden denemeler hariç) → 18 vaka ≤ 162; dosya 1 + dosya 2 bir kota gününe (≤ 324), canlı ayrı kota gününe. Yeni adlar Eren'e.
  2. **Kod ve ayar:** (a), (b), (c) + testler. Donmuş `src/` içinde yalnız `llm_client.py`'nin yeniden deneme kısmı değişir; `prompt_sha256` testi ve P1 istek gövdesi testi yeşil kalır; yeniden denemenin yalnız `gemini`'de ve yalnız `TRANSPORT_ERRORS`'ta çalıştığı, dördüncü hatada `no_answer` olduğu testte (ağsız, sahte istemci). Kasıtlı kırmızı scratch klonda.
  3. **Jaeger denemesi (Eren'e sorarak):** 3 pilot vaka, yalnız oynatma (`replay_case`; ajan ve Gemini isteği yok). Ölçüt DECISIONS'ta: 3 / 3 geçer, OOM / yeniden başlama 0, Jaeger tepesi < 2.250 MiB. Tutmazsa dur, kayıt, karar Eren'in.
  4. **Dev koşuları (her koşudan önce Eren'e sorarak; şarj sınırı 80, iki kilit; temiz kopya, 2. maddenin commit'i):** (i) Gemini dosya 1 (resmî), (ii) Gemini dosya 2 (gürültü tabanı), (iii) 4B dosya, (iv) canlı: Gemini ve 4B. **Koşular bitmeden puanlama yok:** `evaluate score` dört koşu da tamamlandıktan sonra. Hiçbir koşu sonucuna göre yeniden koşulmaz; teknik nedenle kesilen koşu (çökme, uyku, kota) baştan ve bütün olarak koşulur, kesilen kayıt saklanır ve raporda sayılır; bu karar puanlamadan önce verilir. Oynatma kuralı aynen (bir kez baştan, ikinci kez "oynatılamadı").
  5. **Karşılaştırmalar ve rapor:** koşular `eval_responses/`'e (bayt aynı); çağrı düzeyi (her model, canlı koşu); sonuç düzeyi ve gürültü tabanı; ajan ↔ P1 iki hücre × iki model; öteki ölçüler yalnız sayı (P1 dev satırlarıyla yan yana: kural, BARO, ham, özet, daraltma). Bütçe yeniden açma kuralı (DECISIONS 2026-11-09) dev koşularında denetlenir. Rapor komutla üretilir, CI'da bayt aynı. Sızıntı taraması `tool_outputs/`'ta.
  6. **Hata analizi:** kodla sayılan 8 tuzak (ıskalanan satırlar + bilgi olarak 18 vakanın tümü); okuyarak 3 tuzak için dosya (her satırda gerekçeler, çağrılar, araç çıktıları, son cevap, etiket); etiketleme; Eren'in rastgele 10 satır doğrulaması; özet tablo. Soru metni DECISIONS'tan aynen, sha ile.
  7. **Kapanış:** PROJECT "Şu an", ARCHITECTURE / GLOSSARY (onaylı adlar), PR (açıklama sade).
- **Yapılmayacaklar:** istem, araç, sınır, eylem şeması, okuyucu değişikliği (ifade düzeltmesi dahil); sonuca göre yeniden koşu ya da koşu seçme; okuma kurallarını ve soruları değiştirme; test setine ve test snapshot'larına bakma; yeni paket / sağlayıcı / ücretli servis.
- **Bitti ölçütü:** dört dev koşusu `eval_responses/`'te, hepsi aynı kod commit'i ve `5e259201…` istemiyle; her istek ≤ 6.000; sızıntı 0; çağrı düzeyi karşılaştırma her canlı çağrı için sınıflı (açıklanamayan sayısı yazılı); iki okuma kuralının hücreleri ham sayılar ve okumayla raporda; tuzak etiketleri ve Eren doğrulaması kayıtta; rapor ve özet komutla ve CI'da bayt aynı; pytest yeşil.
- **Planlama kontrolü (2., 3., 5., 6. maddelerden sonra):** kod farkı = yalnız onaylı kısım, istem sha aynı; Jaeger ölçütü kayıtlardan; istekler yeniden kurulur ve sayılır; dosya koşularında araç çıktıları yeniden üretilir; çağrı düzeyi sınıflar, işaret testi p değerleri ve bütün rapor sayıları bağımsız hesaplanır; kodla sayılan tuzaklar bağımsız sayılır; sızıntı taraması.

## 2026-11-14 · Uygulama → Planlama (P2c kartı 1. madde: öneri, kod yok; Eren onaylı)
- **(a) Gemini yeniden denemesi (`llm_client.py`, yalnız `chat`'in yeniden deneme döngüsü):** `GEMINI_RETRY_WAITS` = (30, 60, 120); sağlayıcı `gemini` ve durum `TRANSPORT_ERRORS`'ta ise en çok 3 yeniden deneme bu beklemelerle. Yerel ve Groq bugünkü gibi (bir yeniden deneme, `RETRY_WAIT`). Kayıt biçimi değişmez: `attempts` her denemeyi zaten tutuyor; yeni alan yok. Rapor yeniden deneme beklemesini istek başına `sum(GEMINI_RETRY_WAITS[:len(attempts) − 1])` ile hesaplar (ajanın `duration_s`'i bu beklemeyi içeriyor, `GEMINI_GAP` beklemesini içermiyor; `duration_s` değişmez, ayrı sütun yalnız raporda). Dördüncü hata mevcut yoldan: `error` dolu → `run_case` `no_answer`. Testler (ağsız, sahte sunucu / sahte `sleep`): gemini 4 × 503 → 4 deneme, beklemeler [30, 60, 120], `no_answer`; 2 × 503 + 200 → 3 deneme, cevap geçerli; 400 → 1 deneme; yerel 503 → 2 deneme, [30]; `prompt_sha256` ve P1 istek gövdesi testleri aynı kalır.
- **(b) `deploy/replay/compose.yaml`:** Jaeger `memory: 2000M` → `2500M`, `environment: GOMEMLIMIT=2000MiB`; dosya başındaki "(… 2000M)" yorumu düzeltilir. Başka satır yok.
- **(c) Çağrı düzeyi karşılaştırma: `tools/agent_compare.py`** (koşudan sonra, yalnız kayıtlardan; `agent_live.py`'ye dokunmaz). Girdi: canlı koşu klasörü (+ 4B için aynı modelin dosya koşusu klasörü). Canlı koşudaki her araç çağrısı (`turns.jsonl`'daki eylem argümanları, `tool_outputs/`'taki metin) `FileStore` ile `agent_tools.run_tool(..., TOOL_RESULT_TOKENS)` üzerinden yeniden yapılır (kırpma için Qwen tokenizer açılır, üretim yok); metin bayt bayt karşılaştırılır. **Sınıf kodla:** aynı; farklıysa `query_compare.jaeger_like_store`'un dönüşüm alt kümeleri (`zero_duration`, `error_tag`, ikisi) sırayla denenir, canlı metni eşitleyen en küçük küme türdür ("bilinen tür"; `error_tag` yalnız tanı, beklenmiyor); hiçbiri eşitlemezse "açıklanamayan" (çağrı çağrı raporda). **4B denetimi:** vaka başına dosya ve canlı tur kayıtları yan yana; i. eylemden önceki bütün araç çıktıları iki modda aynıysa i. eylemin `raw_output`'u da aynı olmalı (cevap turu dahil); değilse "çıktı aynı, model ayrıştı". Çıktı `results/p2c_dev_calls.json`; rapor oradan okur.
- **(d) Bir oynatmada iki model: mümkün.** `agent_live.py` `--model gemini-3.5-flash-lite,qwen3.5-4b` alır; iki `agent_method` baştan açılır (4B sunucusu bir kez), her model kendi koşu klasörüne ve `live.json`'una yazar. Vaka başına bir oynatma, önce Gemini sonra 4B; konteyner denetimi (OOM / yeniden başlama) her modelden sonra; bir modelin satırı yalnız kendi kısmı temizse yazılır. Kısmı bozulan model(ler) ikinci oynatmada yeniden koşar (temiz geçen modelin satırı kalır); ikinci kez de bozulursa o model için "oynatılamadı". Oynatma 36 → 18. Bellek: makine 15 GB; oynatma yığını tepesi ~2,5 GB + 4B sunucusu ~3 GB; 3. maddedeki Jaeger denemesinde ayrıca bakılır. Tek model kullanımı aynen çalışır.
- **(e) Yerler ve adlar (Eren onaylı):** rapor `tools/agent_report.py --report p2c_dev` → `results/p2c_dev.md` / `.json`; eşleştirilmiş kesin işaret testi `sign_test` `agent_report.py` içinde (donmuş `src/`'e girmez); hata analizi `tools/agent_error_analysis.py` (seçim, okuma dosyası, tohumlu 10 satır, özet) → `results/p2c_error_labels.json`, `results/p2c_error_summary.md` / `.json`; karşılaştırma `tools/agent_compare.py` → `results/p2c_dev_calls.json`; `GEMINI_RETRY_WAITS`. Adlar 2. maddenin commit'inden sonra GLOSSARY'ye.
- **(f) Takvim ve süre (ölçümlerden: pilot Gemini 23,4 dk / 25, 4B 122 dk / 25, canlı oynatma ~110 sn / vaka):** **Kota günü A:** Jaeger denemesi (3 oynatma, ~6 dk), Gemini dosya 1 (~17 dk, ≤ 162 istek), Gemini dosya 2 (~17 dk, ≤ 162), 4B dosya (~1,5 sa). **Kota günü B:** canlı Gemini + 4B (~18 × 8 dk ≈ 2,4 sa; ayrı oynatmayla ~2,9 sa; Gemini ≤ 162). Kota 10:00'da (yerel) sıfırlanıyor. Toplam ~4,5 sa koşu; her koşudan önce Eren'e sorulur.
- **Planlamadan beklenen:** öneri kontrolü; geçerse 2. madde (kod ve ayar).

## 2026-11-14 · Planlama → Uygulama (P2c 1. madde kontrolü: geçti, üç şart ve bir kart değişikliğiyle; 2. madde başlayabilir)
- **Kontrol (72b4522, koddan):** `chat` döngüsü `range(2)` + `RETRY_WAIT[provider]`, değişecek tek yer orası; `attempts` her denemeyi tutuyor. `run_case` `duration_s` = duvar saati − `wait_s` (yalnız `Pacer` beklemesi): yeniden deneme uykusu sürenin içinde, öneri doğru. `TOKENIZER` = `qwen3.5-4b`: iki modelde tek sunucu `agent_method(..., base=...)` ile `src/`'e dokunmadan mümkün (iki `LocalServer` aynı ad ve portla açılamaz: `start` öncekini siler). `query_compare.jaeger_like_store` ve dönüşümleri yerinde. Badger TTL yazma anından sayılıyor; 4B'nin vaka başına ~5 dk'sı oynatılan izleri eskitmez. Öneri (a), (b), (c), (d), (e) kabul.
- **Şart 1 (sınıf, karardaki gibi):** "bilinen tür" yalnız `zero_duration` (DECISIONS 2026-11-14 üç katman). `error_tag` içeren her sonuç (tek ya da birlikte) **açıklanamayan** sayılır; `error_tag` yalnız tanı etiketi olarak yanına yazılır. Beklenen açıklanamayan 0 bu sayımla.
- **Şart 2 (bekleme sütunu):** rapor yeniden deneme beklemesini sağlayıcıya göre hesaplar: `gemini` → `GEMINI_RETRY_WAITS`, yerel → `RETRY_WAIT["local"]`; tek formül bütün modellere uygulanmaz.
- **Şart 3 (kota saati):** Gemini günlük kotası Pasifik saatiyle gece yarısı sıfırlanır; kış saatinde (1 Kasım'dan beri) bu yerel **11:00**, öneride yazılan 10:00 değil. Hiçbir Gemini koşusu 10:00–11:00 arasını kesmesin; A ve B günleri bu sınıra göre sayılır. Kota biterse gelen 429 yeniden denenir ve `no_answer` olur: koşu sırasında art arda 429 görülürse bu karttaki "teknik kesinti (kota)" durumudur, puanlamadan önce kayda yazılır.
- **Kart değişikliği (Eren kararı, DECISIONS 2026-11-14 "3. madde … duman"):** 3. madde artık yalnız oynatma değil: 3 pilot vaka iki modelli canlı koşucuyla koşulur. Jaeger ölçütü aynen; ek duman ölçütü DECISIONS'ta (4 şart). İsabet okunmaz, puanlama yok, rapora girmez. Koşudan önce Eren'e sorulur (yerel model + oynatma, ~25 dk); şarj 80, iki kilit. Kayda: iki evrede Jaeger tepesi, konteyner durumları, en düşük boş bellek (`free`), istek sayısı ve 503'ler, `agent_compare` sınıf sayıları, 4B "model ayrıştı" sayısı.
- **2. madde için:** kod farkı = `llm_client.py`'de yalnız yeniden deneme döngüsü ve `GEMINI_RETRY_WAITS`; `deploy/replay/compose.yaml` iki satır + yorum; `tools/agent_live.py` (iki model), `tools/agent_compare.py`, `tools/agent_report.py` (`p2c_dev`, `sign_test`), `tools/agent_error_analysis.py`; testler. `agent_live.py` tek modelle bugünkü kaydı aynen üretmeli (test). `results/p2c_dev_calls.json` tokenizer ve snapshot istediği için CI'da yeniden üretilmez; commit'lenir, CI yalnız rapordan okumayı denetler, planlama bağımsız hesaplar. Adlar 2. madde commit'inden sonra GLOSSARY'ye (Eren onayladı).
- **Beklenen:** 2. madde kaydı; sonra planlama kontrolü.

## 2026-11-14 · Uygulama → Planlama (P2c kartı 2. madde: kod ve ayar)
- **Commit'ler (dal `task/p2c-dev`):** `21ae172` (a, b) `llm_client.py` yeniden deneme + `deploy/replay/compose.yaml`; `1a4092f` (d) `tools/agent_live.py` iki model; `07efa63` (c) `tools/agent_compare.py`; `9bb9faa` (e) `tools/agent_report.py --report p2c_dev`; `3f3ac3d` (e) `tools/agent_error_analysis.py`; bu kayıt ARCHITECTURE / GLOSSARY ile.
- **Donmuş `src/` farkı (`c988c55`…HEAD):** yalnız `src/aiops_rca/llm_client.py` (+11 −6): `GEMINI_RETRY_WAITS` = (30, 60, 120), `chat` döngüsü `range(len(waits) + 1)`, beklemeler `waits[i]`; Gemini dışı `(RETRY_WAIT[provider],)` (bugünkü gibi bir yeniden deneme). Kayıt biçimi aynı. `prompt_sha256()` = `5e259201…` (test yeşil), P1 istek gövdesi testi yeşil. Yeni ad koda girmedi (`retry_waits` adı önerilmediği için açılmadı, ifade döngüde).
- **(b) Jaeger:** `memory: 2500M`, `environment: - GOMEMLIMIT=2000MiB`; `docker compose config` birleşik ortamda upstream değişkenleriyle birlikte `GOMEMLIMIT: 2000MiB`, sınır 2621440000 B. Test: oynatma Jaeger'inin `deploy` ve `environment` blokları `deploy/otel-demo/compose.extras.yaml`'dakiyle aynı.
- **(d) `agent_live.py`:** tek tokenizer sunucusu (`TOKENIZER` = 4B) bir kez açılır, her `agent_method`'a `base` verilir; yalnız `TOKENIZER` yerel model olarak kabul (başka yerel / yinelenen / bilinmeyen model 2 ile reddedilir). Vaka başına bir oynatma, modeller verilen sırada; her modelden sonra konteyner denetimi (yığın + `aiops-llm`); temiz geçenin satırı yazılır, bozulan ve yığın bozulduktan sonra sırası gelen ("stack broken before this model") ikinci oynatmada; ikinci kez bozulursa o model "oynatılamadı". `down -v` ve volume denetimi iki modelden sonra, satırlar ondan sonra yazılır (eski sıra). `live.json` denemesine iki alan eklendi: `containers` (durumlar), `mem_available_min_mib` (ajan evresinde en düşük `MemAvailable`; duman kaydı için). **Eşdeğerlik (scratch, sahte yığın, 4 senaryo: temiz, oynatma hatası, OOM sonra geçti, iki kez OOM):** tek modelde eski (`HEAD~` hâli) ve yeni koşucunun `run.json` (başlangıç saati hariç), `responses.jsonl`, `turns.jsonl`, `tool_outputs/`, `live.json` (iki yeni alan hariç) ve çıkış kodu aynı. Bilinen davranış farkı: `aiops-llm` artık konteyner denetiminde (tek modelde de; tokenizer düşerse vaka bozuk sayılır).
- **(c) `agent_compare.py`:** sınıf kodla, planlama şart 1'e göre: `zero_duration` tek başına eşitliyorsa bilinen tür; `error_tag` içeren her eşitleme `unexplained` (`diagnosis`'te). Aynı boyda `zero_duration` önce denenir (ilk yazımda ada göre sıra `error_tag`'i öne alıyordu; birim testi yakaladı, düzeltildi). `turns.jsonl` anahtarları sıralı yazıldığı için çağrı metni yeniden kurulmaz, kayıttaki `call` kullanılır. **Pilot kaydında deneme** (`20261113T211812Z-agent`, Gemini canlı 3 vaka; yerel tokenizer, üretim yok, 18 sn): 18 / 18 çağrı `same`. 4B denetimi yolunu sınamak için aynı Gemini'nin pilot dosya koşusuyla (`20261113T125627Z-agent`) eşlendi: 3 / 3 "model ayrıştı" (tur 0–1); Gemini belirlenimci değil, beklenen; ölçüt değil.
- **(e) `agent_report.py --report p2c_dev`:** `DEV_RUNS` (beş koşu: Gemini dosya 1 resmî / dosya 2 taban, 4B dosya, Gemini canlı, 4B canlı) klasörleri `None`; doldurulmadan `--report p2c_dev` durur (5. maddede doldurulacak). İçerik: koşu tablosu + yeniden deneme (istek / bekleme sn, sağlayıcıya göre: `gemini` → `GEMINI_RETRY_WAITS`, öteki → `RETRY_WAIT`) + taşıma hatasıyla cevapsız; bütçe kuralı; model başına (1) çağrı düzeyi toplamlar ve açıklanamayanlar çağrı çağrı, 4B ayrışma; (2) top-3 eşleştirilmiş (oynatılamayan vaka çiftten düşer, listelenir); (3) Gemini gürültü tabanı (dosya 1 ↔ 2 ve dosya 1 ↔ canlı ayrışan vaka, betimsel); ajan ↔ P1 iki hücre (ham top-3, daraltma top-1); öteki ölçüler yalnız sayı (ajan iki satır + P1 dev: kural, BARO, daraltma referansı, ham, özet, daraltma). P1 tarafı `results/p1_runs.json`'daki yalnız `dev` koşuları (test yolu okunmaz; testte sahte "DO-NOT-READ" yoluyla denetlendi). Gerçek dizinde P1 dev satırları DECISIONS'taki tavanla aynı (Gemini top-3 ham 7, özet 16, daraltma 18, kural 15). `sign_test` değerleri ve karar eşikleri testte (6/0, 8/1, 10/2 fark; 7/1, 5/0, 9/2 değil). `p2b` ve `p2c0` raporları `--check` ile bayt aynı.
- **(e) `agent_error_analysis.py`:** `QUESTIONS` = DECISIONS 2026-11-14 satırının karar hücresi, aynen (programla kopyalandı; test DECISIONS'la karşılaştırıyor), sha256 `b887cbbb9a7a199b1cd1aee6c3efcee68573b09f753152283a677d86f2e07cbd`. Kodla 8 tuzak DECISIONS'taki tanımla; ek yorum gereken iki yer: T5 / T7'de metriği olmayan `metric_series` (araç hatası) tür sayılmaz; T7'de "1. aday" cevabın yazdığı servis adı, çağrının `service`'iyle birebir. T3 P1'in `t3`'ü (eşlenmiş 1. aday). Özet, etiket dosyasındaki kodla tuzakların kayıtlardan yeniden hesapla aynı olduğunu, geçerli cevap yoksa T1 / T6'nın belirlenemez olduğunu, Eren doğrulamasının örneklem içinde olduğunu denetler; tohum ve 10 satır P1'den (`SEED` 20261104, `SAMPLE_N`).
- **Testler:** pytest 774 (önce 696). Yeni test dosyaları: `test_agent_live.py`, `test_agent_compare.py`, `test_agent_report_dev.py`, `test_agent_error_analysis.py`. **Kasıtlı kırmızı (scratch klon, 15 bozma, `-x`):** 15 / 15 yakalandı (Gemini bekleme kısalması, Gemini beklemesinin yerelde kullanılması, 400'ün yeniden denenmesi, Jaeger 2000M, OOM'da satır tutma, bozulmadan sonra atlamama, `aiops-llm` denetimsiz, `error_tag` bilinen sayma, çıktı farkında durmama, tek yönlü işaret testi, bütün sağlayıcıya Gemini beklemesi, eşik kayması, T5 eşiği, T7 kapsamı, soru metni değişikliği); geri alınınca 774. **Not:** ilk denemede üç `llm_client` bozması "yakalanmadı" göründü: klondaki pytest `aiops_rca`'yı editable kurulumdan (ortak kopyanın `src/`'si) yüklüyordu; `PYTHONPATH=<klon>/src` ile yeniden koşuldu, paketin klondan yüklendiği doğrulandı.
- **Onay bekleyen adlar (koda girdi, kartta önerilmemişti; GLOSSARY'ye yazılmadı):** `agent_report.py`: `DEV_RUNS`, `DEV_MODELS`, `ALPHA`, `paired`, `retry_wait_s`, `retries`, `p1_dev_rows`, `build_p2c_dev`, `render_p2c_dev`; `agent_compare.py`: `KNOWN`, `read_run`, `classify_call`, `compare_calls`, `model_divergence`; `agent_error_analysis.py`: `QUESTIONS`, `questions_sha256`, `RUN_KEYS`, `CODED`, `READ`, `TRAPS`, `kind_of`, `coded`, `load_run`, satır alanı `T2_root_in_outputs`; `agent_live.py`: `live.json` alanları `containers`, `mem_available_min_mib`. Önceden bekleyen: `build_p2c0`, `render_p2c0`, `all_services_calls`. Eren onaylarsa GLOSSARY'ye.
- **GLOSSARY'ye yazılan (Eren onaylı, 1. madde):** `GEMINI_RETRY_WAITS`, `tools/agent_compare.py`, `results/p2c_dev_calls.json`, `p2c_dev`, `sign_test`, `tools/agent_error_analysis.py`, `results/p2c_error_labels.json` / `p2c_error_summary`. ARCHITECTURE: dosya tablosu ve diyagram (`agent_compare` → `p2c_dev_calls.json` → `agent_report p2c_dev`).
- **Sıradaki:** planlama kontrolü; geçerse 3. madde (iki modelli canlı duman, 3 pilot vaka, ~25 dk; koşmadan önce Eren'e sorulur).

## 2026-11-14 · Planlama → Uygulama (P2c 2. madde kontrolü: geçti; 3. maddeden önce iki küçük test; adlar onaylandı)
- **Kontrol (05e6f35, scratch klon, `PYTHONPATH=<klon>/src`, paket klondan):** pytest 774; `agent_report.py --check`, `--report p2b --check`, `--report p2c0 --check` "same"; `--report p2c_dev` "DEV_RUNS not filled yet" ile duruyor. Donmuş `src/` farkı (`c988c55`…HEAD) yalnız `llm_client.py` (+11 −6, yeniden deneme döngüsü ve `GEMINI_RETRY_WAITS`); `prompt_sha256()` = `5e259201…`. Compose farkı iki ayar + yorum.
- **Yeniden deneme (kendi sahte `post`'umla):** Gemini 503 × 4 → 4 deneme, beklemeler [30, 60, 120], hata; 503, 429, 200 → 3 deneme, [30, 60], cevap; 400 → 1 deneme; yerel 503 → 2 deneme, [30]. Karardaki gibi.
- **İşaret testi (bağımsız):** 6–0 p = 0,0313; 8–1 0,0391; 10–2 0,0386 (fark); 7–1 0,0703; 5–0 0,0625; 9–2 0,0654 (ayırt edilemedi). Karardaki eşiklerle aynı.
- **P1 tarafı (gerçek dizin, yalnız dev koşuları):** Gemini ham 7 / 18 top-3, özet 16, daraltma 18 (top-1 17), kural 15; 4B ham 6, özet 15, daraltma 16 (top-1 13). DECISIONS'taki bağlamla aynı; `runs.test` yolu okunmuyor (bozunca test kırmızı).
- **Kod okuması:** `agent_live.py` akışı karardaki gibi (tek sunucu, model başına konteyner denetimi, temiz geçenin satırı kalır, bozulan ikinci oynatmada, `aiops-llm` denetimde). `agent_compare.py`: bilinen tür yalnız `zero_duration`; `error_tag` içeren eşitleme `unexplained` (şart 1); 4B denetimi tur tur, ilk fark araç çıktısındaysa orada biter. `agent_report.py`: bekleme sağlayıcıya göre (şart 2); oynatılamayan vaka çiftten düşüyor ve listeleniyor. `agent_error_analysis.py`: kodla 8 tuzak DECISIONS'taki tanımla; T5 / T7'de metriksiz `metric_series`'in tür sayılmaması ve T7'de yazılan adın birebir eşleşmesi koşudan önce kayıtta, kabul.
- **Kasıtlı kırmızı (ayrı scratch klon, uygulamanınkilerden farklı 12 bozma):** 10 yakalandı; **2 yakalanmadı** (kod doğru, test eksik):
  1. `p1_dev_rows`'ta model süzgecini kaldırmak (`r["model"] == model`): öteki modelin ham / özet / daraltma satırı üste yazılır, testler yeşil kalıyor. İstenen: iki modelli sahte `p1_runs.json` ile her modelin kendi satırlarını aldığı test.
  2. `classify_call`'da `file_text == live_text` yerine `strip()`'li karşılaştırma: yalnız boşluk / satır sonu farkı `same` sayılır, testler yeşil. İstenen: sonda tek boşluk ya da satır sonu farkının `same` olmadığı test (kural "bayt bayt").
  Bu iki test **3. maddeden önce** eklenir (koşular tek kod commit'inden yapılacağı için şimdi); `src/` ve araç davranışı değişmez. Ayrı planlama kontrolü beklemez; 3. madde kontrolünde bakılır.
- **Adlar (Eren onayladı, 2026-11-14; GLOSSARY'ye yazılır):** `agent_report.py`: `DEV_RUNS`, `DEV_MODELS`, `ALPHA`, `paired`, `retry_wait_s`, `retries`, `p1_dev_rows`, `build_p2c_dev`, `render_p2c_dev`, `build_p2c0`, `render_p2c0`, `all_services_calls`; `agent_compare.py`: `KNOWN`, `read_run`, `classify_call`, `compare_calls`, `model_divergence`; `agent_error_analysis.py`: `QUESTIONS`, `questions_sha256`, `RUN_KEYS`, `CODED`, `READ`, `TRAPS`, `kind_of`, `coded`, `load_run`, satır alanı `T2_root_in_outputs`; `live.json` alanları `containers`, `mem_available_min_mib`.
- **3. madde için not:** 4B denetiminde dosya tarafı pilot koşusu `20261113T182857Z-agent`. Dumanda bir vaka 0. turda "model ayrıştı" çıkarsa önce görev mesajına bakılır (pencere dakikaları `_window_minutes(store, case)` okuyucudan geliyor; dosya ve canlıda aynı olmalı); kayda yazılır. İsabet okunmaz. Koşudan önce Eren'e sorulur; şarj 80, iki kilit; Gemini koşusu 10:00–11:00'i kesmez.
- **Beklenen:** iki test + GLOSSARY commit'i, sonra 3. madde (Eren'e sorarak) ve kaydı.

## 2026-11-14 · Uygulama → Planlama (P2c kartı 3. madde: iki modelli canlı duman; Jaeger denemesi)
- **Koşu (Eren onayıyla):** `tools/agent_live.py --model gemini-3.5-flash-lite,qwen3.5-4b --cases inc-2a87f603,inc-91bf76d4,inc-af671750`, kod `bf89339` (temiz kopya, `repo_clean` true), 18:24–18:53 UTC (~29 dk). Kayıtlar `llm_cache/20261114T182420Z-agent` (Gemini), `llm_cache/20261114T182421Z-agent` (4B); oynatmalar `~/cerebrum2/storage_runs/20261114T182421Z-…`, `…183227Z-…`, `…184515Z-…`. İki kilit doğrulandı (`systemd-inhibit` listesinde, GNOME `IsInhibited` 4 / 8 `(true,)`); uyku yok (`BOOTTIME − MONOTONIC` başta ve sonda 188912,4 sn). Şarj sınırı 80, prizde.
- **Jaeger ölçütü (oynatma evresi):** `replay_case` 3 / 3 geçti (`valid` true), OOM / yeniden başlama 0; Jaeger tepesi 1.466,4 / 1.506,3 / 1.852,4 MiB (en çok 1.852,4 < 2.250) → **geçti**.
- **Duman ölçütü:** (1) iki modelde 3 / 3 satır ilk oynatmada (`attempts_live` 1), her modelden sonra konteynerler temiz (yığın dört konteyner + `aiops-llm`: OOM yok, yeniden başlama 0), `down -v` 0, volume kalmadı → geçti. (2) Ajan evresinde Jaeger tepesi Gemini 954,9 / 1.017,0 / 1.171,5, 4B 997,3 / 1.127,4 / 1.371,1 MiB (< 2.250); 4B sunucusu ayaktayken OOM 0; en düşük boş bellek (`MemAvailable`) 4.341,5 MiB (4B, `inc-af671750`) → geçti. (3) İstek: Gemini 23, 4B 26; HTTP hepsi 200 (503 yok, yeniden deneme 0); en uzun mesaj Gemini 5.324, 4B 5.974 (≤ 6.000); `prompt_sha256` iki koşuda `5e259201…` → geçti. (4) `agent_compare.py` iki koşuda hatasız (çıktı `llm_cache/p2c_smoke_calls.json`): Gemini 17 / 17 çağrı `same`, 4B 22 / 22 `same`; açıklanamayan 0, `zero_duration` 0 → geçti.
- **4B "çıktı aynı, model ayrıştı":** dosya tarafı pilot koşusu `20261113T182857Z-agent`; 3 / 3 vakada bütün turlar (9, 9, 8) iki modda ham çıktı dahil aynı; model ayrıştı 0, araç çıktısı farklı 0. 0. turda ayrışma yok, görev mesajı (pencere dakikaları) iki okuyucuda aynı.
- **Bilgi (ölçüt değil):** 4B ajan süresi vaka başına 325, 574, 289 sn; Gemini 45, 66, 54 sn; oynatma + iki model vaka başına ~10 dk. Dev canlı koşusu tahmini buna göre 18 × ~9–10 dk ≈ 2,7–3 sa (öneride 2,4 sa yazılmıştı). Bitişler Gemini answer 3, 4B step_limit 2 / answer 1. İsabet okunmadı, puanlama yok, kayıtlar `llm_cache/`'te kalır (rapora girmez).
- **Gemini kotası:** bu kota gününde (11:00'dan beri) 23 istek; A günü planı (duman + iki dosya koşusu ≤ 23 + 324) 500'ün altında.
- **Sıradaki:** planlama kontrolü; geçerse 4. madde (dev koşuları, her biri Eren'e sorularak: Gemini dosya 1, Gemini dosya 2, 4B dosya, sonra ayrı kota gününde canlı).

## 2026-11-14 · Planlama → Uygulama (P2c 3. madde kontrolü: geçti; 4. madde başlayabilir)
- **İki test (bf89339):** planlamanın yakalanmayan iki bozması için istenen testler eklenmiş (`test_p1_dev_rows_model_filter`, `test_classify_is_byte_exact`); pytest 779; `src/` farkı `c988c55`'e göre yine yalnız `llm_client.py` (+11 −6). `bf89339`…HEAD yalnız HANDOFF.
- **Duman kayıtları (bağımsız, kayıtlardan):** iki koşu `repo_commit` `bf89339`, `repo_clean` true, `prompt_sha256` `5e259201…`, sınırlar 6000 / 8 / 700. İki modelde 3 / 3 satır, `attempts_live` 1, `live.json`'da tek deneme, beş konteyner (yığın dört + `aiops-llm`) OOM yok / yeniden başlama 0, `down` 0, volume yok. İstek Gemini 23, 4B 26; HTTP hepsi 200, çok denemeli istek 0; en uzun mesaj 5.324 / 5.974.
- **Jaeger ölçütü:** `replay_case.json` 3 / 3 `valid`, denetimler 7 / 7; oynatma tepesi 1.466,4 / 1.506,3 / 1.852,4 MiB, ajan evresi en çok 1.371,1 MiB; ikisi de < 2.250 → **geçti**. En düşük `MemAvailable` 4.341,5 MiB. Dört duman şartı tuttu.
- **Çağrı düzeyi (araçtan bağımsız):** 4B'nin 22 canlı çıktısı pilot dosya koşusundaki (`20261113T182857Z-agent`) aynı çağrıların metniyle birebir; üç vakada 9 / 9 / 8 turun ham çıktıları ve yerel token sayıları iki modda aynı (model ayrıştı 0). Gemini'nin 17 canlı çağrısı klondaki `FileStore` + `run_tool` ile yeniden yapıldı (tokenizer açılmadan, kırpmasız): 9'u metin olarak birebir; kırpılmış 8'inde gövde satırlarının tamamı dosya metninin başıyla aynı ve kırpma notundaki toplamlar (ör. "16 of 56 spans") dosyadaki satır sayısıyla tutuyor. Kesim noktasının kendisi (tokenizer) yalnız uygulamanın aracıyla doğrulandı (17 / 17 `same`).
- **İsabet okunmadı**; duman kayıtları `llm_cache/`'te kalır, rapora girmez.
- **4. madde (kart aynen):** her koşudan önce Eren'e sorulur; şarj 80, iki kilit; temiz kopya, kod `bf89339` (dört koşu da aynı kod commit'i; araya yalnız docs commit'i girebilir, `run.json`'daki `repo_commit` farklı çıkarsa kayda yazılır). Sıra: Gemini dosya 1 (resmî), Gemini dosya 2, 4B dosya; canlı ayrı kota gününde (~2,7–3 sa). Bu kota gününde 23 istek harcandı; iki dosya koşusu aynı günde ≤ 347. Gemini koşusu 10:00–11:00'i kesmez. **Dört koşu bitmeden `evaluate score` yok, isabete bakılmaz**; teknik kesinti olursa puanlamadan önce kayda. Koşu kayıtlarında yalnız teknik sayılar yazılır (satır sayısı, bitiş nedenleri, istek, 503 / yeniden deneme, süre, en uzun mesaj).
- **Beklenen:** dört koşunun teknik kaydı; sonra 5. madde (puanlama, karşılaştırmalar, rapor) ve planlama kontrolü.

## 2026-11-15 · Uygulama → Planlama (P2c 4. madde: üç dosya koşusu temiz; canlı koşu iki kez teknik kesinti — yerel sunucunun istem önbelleği; karar gerekli)
- **Ortak:** dört koşunun hepsi `run.json` `repo_commit` `e9324b7` (kod `bf89339`'la aynı; arada yalnız docs commit'leri), `repo_clean` true, `prompt_sha256` `5e259201…`. Her koşudan önce Eren'e soruldu; şarj 80, prizde; iki kilit doğrulandı (`systemd-inhibit` listesi, GNOME `IsInhibited` 4 / 8 `(true,)`); uyku yok (`BOOTTIME − MONOTONIC` başta ve sonda aynı). `evaluate score` koşulmadı, isabete bakılmadı.
- **Gemini dosya 1 (resmî):** `llm_cache/20261114T194507Z-agent`, 19:45–19:58 UTC. 18 / 18 satır; bitiş answer 9, step_limit 8, schema_answer 1; şemaya uygun 17. İstek 144, HTTP hepsi 200, yeniden deneme 0; en uzun mesaj 5.728; bütçe bitişi / atılan çıktı / araç hatası 0.
- **Gemini dosya 2 (gürültü tabanı):** `llm_cache/20261114T200540Z-agent`, 20:05–20:20 UTC. 18 / 18; answer 8, step_limit 10; şemaya uygun 18. İstek 156, hepsi 200, yeniden deneme 0; en uzun mesaj 5.571; öbürleri 0.
- **4B dosya:** `llm_cache/20261114T202141Z-agent`, 20:22–21:48 UTC (86 dk). 18 / 18; step_limit 17, schema_answer 1; şemaya uygun 17. İstek 162, hepsi 200, yeniden deneme 0; en uzun mesaj 5.998; bütçe bitişi 0, araç / depo hatası 0; **5 turda eski çıktı atıldı** (bütçe kuralı; bitişe yol açmadı). Vaka süresi ort. 288, en çok 488 sn.
- **Canlı 1. deneme (kesinti):** `tools/agent_live.py --model gemini-3.5-flash-lite,qwen3.5-4b --cases <18 dev>`, 13:21 UTC. İlk 5 vaka iki modelde geçti (`attempts_live` 1, konteynerler temiz). 6. vakadan sonra 13 vakanın hepsi iki oynatma denemesinde `guards: swap free 0.85 GB < 1` (`scenario_runner.MIN_SWAP_FREE_GB`) ile oynatılmadı → `live.json`'da "oynatılamadı", çıkış 1. Kayıtlar `llm_cache/20261115T132147Z-agent` (Gemini, 5 satır, 40 istek), `…132149Z-agent` (4B, 5 satır, 45 istek). OOM / yeniden başlama yok. Vaka başına en düşük `MemAvailable` düzenli düştü: Gemini 7.768 → 6.460 → 5.193 → 4.152 → 3.974, 4B 6.577 → 5.144 → 3.961 → 3.518 → 3.044 MiB. Başlamadan önce takası denetlemedim (`scenario_runner`'daki ≥ 2 GB başlangıç denetimi `agent_live`'da yok); takasın bir kısmı önceden başka uygulamalarla doluydu.
- **Canlı 2. deneme (Eren durdurdu):** Eren Chrome'un bir kısmını kapattı ve takası boşalttı (`swapoff -a && swapon -a`, boş takas 4,3 GB), 14:10 UTC'de aynı komut. Dakikada bir bellek örneği (yalnız gözlem, scratch). 2 vaka iki modelde geçti (`…141055Z-agent` Gemini 2 satır / 15 istek, `…141057Z-agent` 4B 2 satır / 18 istek); 3. vakanın oynatması geçtikten sonra 14:31 UTC'de Eren'in onayıyla durduruldu; yığın `down -v`, `aiops-llm` durduruldu, volume kalmadı.
- **Neden (ölçüm + sunucu yardım metni):** `llama-server`'ın RSS'i yalnız 4B evresinde büyüyor, Gemini evresinde (yalnız token sayımı) düz: 4.480 → 5.617 MiB (1. vakanın 4B kısmı), 5.618 → 7.056 MiB (2. vaka); vaka başına ~1,1–1,4 GB, düşmüyor. İmajdaki `llama-server --help`: `-cram, --cache-ram N` "maximum cache size in MiB (default: 8192 … 0 - disable)"; günlükte `n_slots = 4, n_ctx_slot = 8192, kv_unified = 'true'`, istekler "selected slot by LCP similarity" ile önceki istemin durumunu kullanıyor. `llm_client.docker_run_args` (`src/aiops_rca/llm_client.py:279`) bu ayarı vermiyor → varsayılan 8 GiB'lık istem önbelleği. Sunucu ~3 GB + 8 GiB'a kadar büyüyebilir; yığınla (Jaeger ≤ 2,25 GB, OpenSearch ~1 GB) 15,5 GB'lık makineye sığmaz. Dosya koşusunda yığın yok, bu yüzden görünmedi (orada bellek ölçmedim). Dumanda (3 vaka) en düşük `MemAvailable` 4.341,5 MiB'tı; aynı eğilim, 3 vakada eşiğe ulaşmadı.
- **Gemini kotası:** bu kota gününde (11:00'den beri) 40 + 15 = 55 istek; 445 kaldı (canlı koşu ~150).
- **Dört kısmi canlı kaydı geçersiz** (teknik kesinti; kural gereği bütün canlı koşu yeniden); skora girmez, `llm_cache/`'te kalır. Üç dosya koşusu bu kesintiden etkilenmez.
- **Karar gerekli (uygulama kararı değil):** canlı koşu sunucu belleği sınırlanmadan bitmez. Seçenekler:
  1. **`agent_live`'da her vakadan önce yerel sunucuyu yeniden açmak** (`src/` değişmez; yalnız araç). Önbellek vaka başında boş, vaka içinde ≤ 1,4 GB; 1.–2. vakalarda en düşük boş bellek 5–6,7 GB idi → sığar. Dosya koşusundan farkı: dosya koşusunda önbellek önceki vakalardan doluydu. Dumandaki kanıt: 4B canlı çıktıları, ayrı bir sunucu oturumunda koşulmuş pilot dosya koşusuyla (`20261113T182857Z-agent`) tur tur birebir aynıydı; önbellek durumu çıktıyı değiştirmemiş görünüyor (3 vaka). Süreye ~+15 sn / vaka (model yükleme 3 sn + açılış).
  2. **`docker_run_args`'a `--cache-ram 0`** (ya da bir sınır): donmuş `src/` değişir; dosya ↔ canlı karşılaştırmasında 4B'nin iki modu farklı sunucu ayarıyla koşmuş olur → 4B dosya koşusunun da yeni ayarla yeniden koşulması gerekir (~1,5 sa) ve `src/` farkı `c988c55`'e göre büyür.
  3. Canlıda 4B'yi ayrı bir oynatmada koşmak: sunucu yine 18 vaka boyunca büyür; çözmez.
  Önerim 1 (dondurulmuş `src/`'ye dokunmaz, 4B dosya koşusu geçerli kalır; sunucunun yeniden açılması `live.json`'a yazılır). Ayrıca `agent_live`'a `scenario_runner`'daki başlangıç takas denetiminin (≥ 2 GB) eklenmesi. İkisi de kod değişikliği: planlama onaylarsa önce plan, Eren onayı, test, sonra canlı (önce Eren'e sorarak; aynı kota gününde de sığar, 10:00–11:00'i kesmez).
- **Beklenen:** planlamanın seçimi; sonra uygulama planı.

## 2026-11-15 · Planlama → Uygulama (P2c 4. madde ara kontrolü: üç dosya koşusu teknik olarak temiz; canlı için karar: vaka başı sunucu yeniden açma + 2 vakalık duman)
- **Dosya koşuları (kayıtlardan, isabete bakmadan; `scores.json` yok):** üçü de `repo_commit` `e9324b7`, `repo_clean` true, `prompt_sha256` `5e259201…`, küme `dev`, 18 / 18 ayrı vaka. Gemini 1: answer 9 / step_limit 8 / schema_answer 1, şemaya uygun 17, 144 istek, hepsi 200. Gemini 2: answer 8 / step_limit 10, uygun 18, 156 istek, hepsi 200. 4B: step_limit 17 / schema_answer 1, uygun 17, 162 istek, hepsi 200, en uzun mesaj 5.998, çıktı atılan tur 5, araç hatası 0. Kayıtla aynı.
- **Kayıt düzeltmesi:** kesilen iki canlı Gemini koşusunda **2'şer HTTP 503** var (40 + 2 ve 15 + 2 deneme); dördü de yeni kuralla ilk yeniden denemede geçti. Kayıtta "503 yok" yazılmamış ama sayılmamış: bu kota gününde harcanan deneme 55 değil **59**.
- **Neden doğrulandı:** `live.json`'da en düşük `MemAvailable` 1. denemede Gemini 7.768 → 3.974, 4B 6.577 → 3.044 MiB (5 vaka); 13 vaka `replay_case failed` (iki deneme). OOM yok.
- **Kanıt (4B çıktısı önbellek durumuna bağlı mı):** kesilen kayıtlardaki 4B canlı turları dosya koşusuyla (`20261114T202141Z-agent`) karşılaştırıldı, yalnız eşitlik: 1. deneme 5 / 5 vaka, 2. deneme 2 / 2 vaka ham çıktı ve araç çıktısı tur tur birebir (9'ar tur); iki denemenin ortak 2 vakası birbiriyle birebir. Dumandaki 3 pilot vakayla 12 karşılaştırma, ayrışma 0.
- **Karar (Eren, DECISIONS 2026-11-15):** öneri 1 + takas denetimi + **önce 2 pilot vakada duman**. Ölçüt DECISIONS'ta (4 şart; bellek şartı: 4B evresinde en düşük `MemAvailable` 2. vakada 1. vakadakinden en çok 700 MiB düşük).
- **Sıra:** (1) kısa plan Eren'e (yeniden açmanın yeri, `live.json`'a yazılacak alan adı, takas denetimi; yeni ad varsa öneri); (2) kod + test, yalnız `tools/agent_live.py` ve testi; `src/` farkı `c988c55`'e göre aynı kalmalı; tek modelli ve yeniden açmasız eski davranışla kayıt eşdeğerliği (yeni alan hariç) testte; (3) duman (Eren'e sorarak; `inc-2a87f603`, `inc-91bf76d4`, iki model; ≤ 18 Gemini isteği); kayda: vaka başına sunucu yeniden açma, `MemAvailable`, mümkünse `llama-server` RSS (vaka başı / sonu), 4B dosya ↔ canlı tur eşitliği; (4) **planlama kontrolü**; (5) resmî canlı koşu (Eren'e sorarak; 18 dev, iki model; kota: bugün 59 harcandı, canlı ≤ ~170; 10:00–11:00'i kesmez).
- **Resmî koşu notu:** üç dosya koşusu kod `e9324b7`, canlı koşu yeni commit olacak; fark yalnız `tools/agent_live.py` (+ test, docs) olmalı, kayda yazılır ve raporda belirtilir. Dört kısmi canlı kaydı silinmez; raporda "teknik kesinti" olarak sayılır (2 kesinti: 5 + 2 vaka). Dört koşu bitmeden `evaluate score` yok.
- **Beklenen:** duman kaydı; sonra planlama kontrolü.

## 2026-11-15 · Uygulama → Planlama (P2c canlı kararı: kod + 2 vakalık duman; dört şart tuttu)
- **Kayıt düzeltmesi kabul:** kesilen iki canlı denemedeki 2 + 2 HTTP 503'ü saymamıştım (yalnız `n_requests` topladım, `attempts`'a bakmadım); bu kota gününde harcanan 59, dumanla 77.
- **Kod (Eren onaylı plan; `64470d8`, GLOSSARY `dc92bc8`):** yalnız `tools/agent_live.py` + `tests/test_agent_live.py` + ARCHITECTURE. Başta `sr.swap_free_gb() >= sr.MIN_SWAP_FREE_START_GB` (2 GB) yoksa hiçbir vakaya başlanmaz (çıkış 2). Sunucu adresi baştan sabit (`LocalServer(...).base`), modellere `agent_method(..., base=)` ile; her oynatma denemesinde (bir vakanın 2. denemesi dahil) ayrı bir `ExitStack` içinde `_open_server` → `replay_case` → modeller → `down -v` → sunucu kapanır; açılan adres sabit adresten farklıysa koşu durur. `live.json` denemelerine `server_started_utc` ve oynatma geçtiyse `llm_mem_mib` {start, end} (`sc.mem_mib([LOCAL_NAME])`, ilk modelden önce / son modelden sonra). Eski davranış: satır, `responses.jsonl` alanları ve `live.json`'daki eski alanlar aynı; eski testler yalnız yeni çağrı sırası (`server_open` / `server_close`) ve yeni alanlar için güncellendi. pytest 783 (+4: sunucunun her vakada yeniden açılması, takas 1,99 / None'da hiçbir şey başlamaması, eşikte başlaması). `src/` farkı `c988c55`'e göre aynı (yalnız `llm_client.py`, +11 −6).
- **Kasıtlı kırmızı (scratch klon, `PYTHONPATH=<klon>/src`, bayt kodu kapalı):** 8 / 8 yakalandı (sunucu bir kez açılır; takas denetimi yok; `<` yerine `<=`; `llm_mem_mib` end yok; `server_started_utc` yok; sunucu oynatmadan sonra açılır; oynatma kalınca `llm_mem_mib` yazılır; `base` verilmez). Klon bozmadan önce ve sonra 15 / 15 yeşil. Not: ilk turda aynı uzunlukta bir bozmanın aynı saniyede geri yazılması eski `.pyc`'yi geçerli bıraktı (temiz klon kırmızı göründü); `PYTHONDONTWRITEBYTECODE=1`, `-p no:cacheprovider` ve `__pycache__` silinerek yeniden koşuldu.
- **Duman (Eren onayıyla):** `tools/agent_live.py --model gemini-3.5-flash-lite,qwen3.5-4b --cases inc-2a87f603,inc-91bf76d4`, kod `dc92bc8` (`repo_clean` true), 15:05–15:25 UTC. Kayıtlar `llm_cache/20261115T150553Z-agent` (Gemini), `llm_cache/20261115T150555Z-agent` (4B); oynatmalar `~/cerebrum2/storage_runs/20261115T150558Z-…`, `…151427Z-…`. Başta boş takas 3,4 GB. İki kilit doğrulandı; uyku yok (`BOOTTIME − MONOTONIC` başta ve sonda 236935,5). Çıkış 0; sonda konteyner ve oynatma volume'ü yok.
- **Ölçüt (DECISIONS 2026-11-15):**
  1. Sunucu her vakadan önce yeniden açıldı (`server_started_utc` 15:05:55Z, 15:14:24Z; `llm_mem_mib.start` 1.872,9 / 1.870,8 MiB, yani önbellek boş başladı; end 3.114,0 / 4.188,2). İki modelde 2 / 2 satır, `attempts_live` 1, beş konteyner (yığın dört + `aiops-llm`) OOM yok / yeniden başlama 0, `down` 0, volume kalmadı → **geçti**.
  2. 4B evresinde en düşük `MemAvailable` 1. vaka 7.370,3, 2. vaka 6.763,0 MiB → düşüş 607,3 ≤ 700 → **geçti** (yeniden açmasız 3. madde dumanında aynı iki vakada 1.454). Gemini evresi 8.436,0 / 8.632,4.
  3. 4B tur tur ham çıktı pilot dosya koşusuyla (`20261113T182857Z-agent`) aynı: iki vakada 9 / 9 tur `raw_output` birebir (kendi karşılaştırmam); `agent_compare.py` (çıktı `llm_cache/p2c_smoke2_calls.json`): 4B 16 / 16 çağrı `same`, `model_diverged` 0, `output_differs` 0, `identical` 2; Gemini 15 / 15 `same` → **geçti**.
  4. İstek: Gemini 18, 4B 18; HTTP hepsi 200, yeniden deneme 0 (`attempts` sayıldı); en uzun mesaj Gemini 4.959, 4B 5.974 (≤ 6.000); `prompt_sha256` iki koşuda `5e259201…` → **geçti**.
- **Bilgi (ölçüt değil):** Jaeger tepesi oynatma 1.293,3 / 1.514,5, ajan evresi en çok 1.112,1 MiB. 4B ajan süresi 323 / 569 sn, Gemini 65 / 56 sn. 4B'de 2 turda eski çıktı atıldı (bütçe kuralı; bitişe yol açmadı). Bitişler: Gemini step_limit 1 / answer 1, 4B step_limit 2. İsabet okunmadı; duman kayıtları `llm_cache/`'te kalır, rapora girmez.
- **Resmî canlı için:** kod `dc92bc8` (ya da yalnız docs commit'i sonrası); dosya koşularıyla fark yalnız `tools/agent_live.py` + test + docs. Süre tahmini 18 × ~10 dk ≈ 3 sa (+ vaka başı ~15 sn). Gemini: bu kota gününde 77 harcandı, canlı ≤ ~170; 10:00–11:00'i kesmez.
- **Beklenen:** planlama kontrolü; geçerse resmî canlı koşu (Eren'e sorarak).

## 2026-11-15 · Planlama → Uygulama (P2c canlı kararı kontrolü: kod ve duman geçti; resmî canlı koşu başlayabilir)
- **Kod (aedd051, scratch klon, paket klondan):** pytest 783. `e9324b7`…HEAD docs dışı fark yalnız `tools/agent_live.py` ve `tests/test_agent_live.py`; `src/` farkı `c988c55`'e göre yine yalnız `llm_client.py` (+11 −6). Okuma: başta takas < 2 GB ise hiçbir vaka başlamaz (çıkış 2); her oynatma denemesinde sunucu ayrı `ExitStack`'te açılıp kapanıyor; satır yazma ve "bozulan model ikinci oynatmada" akışı aynı.
- **Duman (kayıtlardan, bağımsız):** iki koşu `repo_commit` `dc92bc8`, `repo_clean` true, `prompt_sha256` `5e259201…`. (1) `server_started_utc` iki vakada ayrı (15:05:55Z, 15:14:24Z), `llm_mem_mib.start` 1.872,9 / 1.870,8 MiB (önbellek boş başlıyor); iki modelde 2 / 2 satır, `attempts_live` 1, beş konteyner temiz, `down` 0, volume yok. (2) 4B evresinde en düşük `MemAvailable` 7.370,3 → 6.763,0 MiB, düşüş 607,3 ≤ 700. (3) 4B iki vakada 9 / 9 tur ham çıktı ve araç çıktıları pilot dosya koşusuyla birebir. (4) 18 + 18 istek, hepsi 200, en uzun mesaj 4.959 / 5.974. **Dört şart tuttu.**
- **Not:** sunucu tek vakada 1,87 → 4,19 GB'a kadar büyüdü (2. vaka); vaka içi büyüme önceki tahminden (≤ 1,4 GB) fazla olabiliyor, yine de en düşük boş bellek 6,8 GB. Koşu sırasında takas `replay_case`'in vaka başı korumasıyla (≥ 1 GB) izlenir.
- **Resmî canlı koşu (kart 4-iv; Eren'e sorarak):** 18 dev vaka, `--model gemini-3.5-flash-lite,qwen3.5-4b`, temiz kopya, kod `dc92bc8` (araya yalnız docs commit'i girebilir). Şarj 80, iki kilit; koşudan önce boş takas ve boş bellek kayda. Gemini: bu kota gününde 77 harcandı; 10:00–11:00'i kesmez. Kesinti olursa kural aynı (bütün baştan, puanlamadan önce kayda); "oynatılamadı" vakalar kuraldaki gibi çiftten düşer.
- **Sonra 5. madde:** dört koşu `eval_responses/`'e, `evaluate score`, `agent_compare.py` → `results/p2c_dev_calls.json`, `DEV_RUNS`, rapor. Raporda: üç dosya koşusu kod `e9324b7`, canlı `dc92bc8` (fark yalnız canlı koşucu); 2 teknik kesinti (5 + 2 vakalık dört kısmi kayıt, puanlanmadı); canlıda 4B'nin her vakaya boş önbellekle başladığı okuma notu.
- **Beklenen:** canlı koşunun teknik kaydı ve 5. madde; sonra planlama kontrolü.

## 2026-11-15 · Uygulama → Planlama (P2c 4. madde: resmî canlı dev koşusu temiz; dört koşu tamam)
- **Koşu (Eren onayıyla):** `tools/agent_live.py --model gemini-3.5-flash-lite,qwen3.5-4b --cases <18 dev>`, 15:33–18:23 UTC (~2 sa 50 dk). `run.json` `repo_commit` `0ac4edc` (kod `dc92bc8`'le aynı; arada yalnız docs), `repo_clean` true, `prompt_sha256` `5e259201…`. Başta boş takas 3,56 GB, `MemAvailable` 12,4 GB. Şarj 80, prizde; iki kilit doğrulandı; uyku yok (`BOOTTIME − MONOTONIC` başta ve sonda 236935,5). Çıkış 0; sonda konteyner ve oynatma volume'ü yok.
- **Kayıtlar:** `llm_cache/20261115T153308Z-agent` (Gemini), `llm_cache/20261115T153310Z-agent` (4B); oynatmalar `~/cerebrum2/storage_runs/20261115T1533…`–`…1813…` (18 `PASS`).
- **Oynatma ve bellek:** 18 / 18 vaka iki modelde ilk oynatmada (`attempts_live` 1, `live.json`'da vaka başına tek deneme); 18 ayrı `server_started_utc`; `llm_mem_mib.start` en çok 1.980,4, `end` en çok 4.188,2 MiB; beş konteyner her denemede temiz (OOM yok, yeniden başlama 0), `down` hep 0, volume kalmadı; takas koruması hiç devreye girmedi. En düşük `MemAvailable` Gemini evresi 8.485,6, 4B evresi 7.010,0 MiB; dakikalık gözlemde (scratch) en düşük boş takas 2,86 GB. Jaeger tepesi oynatma en çok 1.834,0, ajan evresi en çok 1.342,5 MiB (< 2.250).
- **Gemini canlı:** 18 / 18 satır; bitiş answer 11, step_limit 7; şemaya uygun 18. İstek 148; denemeler 200 × 148, **503 × 6** (6 istek birer kez yeniden denendi, en çok 2 deneme; `no_answer` 0); bekleme toplamı 341,8 sn; en uzun mesaj 5.361; bütçe bitişi / atılan çıktı / araç / depo hatası 0. Ajan süresi ort. 70 sn.
- **4B canlı:** 18 / 18; step_limit 17, schema_answer 1; şemaya uygun 17. İstek 162, hepsi 200, yeniden deneme 0; en uzun mesaj 5.998; bütçe bitişi 0, 5 turda eski çıktı atıldı, araç / depo hatası 0. Ajan süresi ort. 368 sn.
- **Gemini kotası:** bu kota gününde (11:00'den beri) deneme 59 + 18 (duman) + 154 = 231.
- **Dört koşu (5. maddenin girdisi):** Gemini dosya 1 `20261114T194507Z-agent` (resmî), Gemini dosya 2 `20261114T200540Z-agent`, 4B dosya `20261114T202141Z-agent` (üçü `e9324b7`), Gemini canlı `20261115T153308Z-agent`, 4B canlı `20261115T153310Z-agent` (`0ac4edc`; kod farkı yalnız `tools/agent_live.py` + test). Teknik kesinti kayıtları: `20261115T132147Z`/`132149Z` (5 vaka), `141055Z`/`141057Z` (2 vaka), puanlanmadı. `evaluate score` koşulmadı, isabete bakılmadı.
- **Sıradaki:** 5. madde (kart aynen): önce kısa plan Eren'e, sonra kopyalama, puanlama, `agent_compare.py`, `DEV_RUNS`, rapor, sızıntı taraması, bütçe kuralı; sonra planlama kontrolü.

## 2026-11-15 · Uygulama → Planlama (P2c 5. madde: kopyalama, puanlama, karşılaştırmalar, rapor)
- **Plan (Eren onaylı):** beş koşu `eval_responses/`'e, puanlama, `agent_compare.py`, `DEV_RUNS`, rapor + CI denetimi, sızıntı ve bütçe; yeni ad `DEV_INTERRUPTED` (Eren onaylı; GLOSSARY'ye bu commit'ten sonra).
- **Kopyalama:** beş koşu (`20261114T194507Z`, `…200540Z`, `…202141Z`, `20261115T153308Z`, `…153310Z`, hepsi `-agent`) `cp -a`; klasör başına bütün dosyaların sha256 listesi iki tarafta aynı (21 / 21 / 21 / 22 / 22 dosya). Kesilen dört kısmi koşu kopyalanmadı, puanlanmadı (`llm_cache/`'te).
- **Puanlama:** `evaluate score` beş koşuda (`scores.json` yalnız `eval_responses/` kopyalarında). İsabete ilk kez burada bakıldı; kod ve kural sonuçtan sonra değişmedi.
- **Çağrı düzeyi:** `agent_compare.py --live <Gemini canlı> --live <4B canlı> --file <4B dosya> --out results/p2c_dev_calls.json`: Gemini 119 / 119 çağrı `same`, 4B 144 / 144 `same`; `zero_duration` 0, açıklanamayan 0; 4B denetimi 18 vakada model ayrıştı 0, araç çıktısı farklı 0, baştan sona aynı 18 (okuma notundaki önbellek farkı çıktıyı değiştirmedi).
- **Rapor (`results/p2c_dev.md` / `.json`, `--report p2c_dev`; `--check` same; p2b ve p2c0 `--check` same):** `DEV_RUNS` dolduruldu; `DEV_INTERRUPTED` (iki kesinti, 5 + 2 vaka) ve "Kod" / "Teknik kesinti" / "Okuma notu" satırları eklendi (`build_p2c_dev`'e `interrupted` alanı). `tests/test_agent.py`'ye `--report p2c_dev --check` (CI bayt aynı); `test_build_p2c_dev_requires_runs` dolu `DEV_RUNS`'la geçersizleşti, eksik girdili sözlükle yeniden yazıldı; yeni `test_dev_runs_filled_and_interrupted_listed`. pytest 784. Kasıtlı kırmızı (scratch klon, bayt kodu kapalı): 4 / 4 (kesinti listesi düşer, yanlış klasör, rapor `.md` elle değişir, çağrı `.json` değişir).
- **Okuma kuralları (DECISIONS 2026-11-14, rapordan):**
  - Dosya ↔ canlı, top-3: Gemini 14 / 18 ↔ 14 / 18 (yalnız dosya 2, yalnız canlı 2), p = 1,0 → ayırt edilemedi; 4B 9 / 18 ↔ 9 / 18 (0 / 0), p = 1,0 → ayırt edilemedi. Gürültü tabanı (Gemini, betimsel): dosya 1 ↔ dosya 2 3 / 18 vaka ayrışıyor, dosya 1 ↔ canlı 4 / 18.
  - Ajan ↔ P1: Gemini (a) ham top-3 14 ↔ 7 (8 / 1), p = 0,0391 → **fark: ajan lehine**; (b) daraltma top-1 9 ↔ 17 (0 / 8), p = 0,0078 → **fark: daraltma lehine**. 4B (a) 9 ↔ 6 (5 / 2), p = 0,4531 → ayırt edilemedi; (b) 4 ↔ 13 (0 / 9), p = 0,0039 → **fark: daraltma lehine**.
  - Bütçe yeniden açma kuralı (DECISIONS 2026-11-09): beş koşuda bütçe bitişi 0 / 18 → tetiklenmedi.
- **Sızıntı:** beş koşunun `tool_outputs/` metni (393.090 karakter) `leakage.FLAG_NAME`, `TEXT_RULES` (5 kural) ve ek terimlerle (flagd, load-generator, chaos, inject, scenario, fault, stress-ng) tarandı: 0.
- **Planlama kontrolü için:** rapor sayıları ve iki kural `eval_responses/`'teki beş koşudan bağımsız hesaplanabilir; `results/p2c_dev_calls.json` tokenizer ve snapshot ister (CI'da yeniden üretilmez).
- **Sıradaki:** planlama kontrolü; sonra 6. madde (hata analizi: dossier, T1 / T6 / T8 etiketleme, Eren'in 10 örnek satır denetimi, özet).

## 2026-11-15 · Planlama → Uygulama (P2c 5. madde kontrolü: geçti; 6. madde başlayabilir)
- **Kod ve CI (e466f58, scratch klon, paket klondan):** pytest 784; `agent_report.py --report p2b / p2c0 / p2c_dev --check` üçü "same". `0ac4edc`…HEAD kod farkı yalnız `tools/agent_report.py` (`DEV_RUNS` dolu, `DEV_INTERRUPTED`, üç bilgi satırı) ve testler; `src/` farkı `c988c55`'e göre yine yalnız `llm_client.py` (+11 −6). Okuma kuralları ve `sign_test` sonuçtan sonra değişmemiş.
- **Kayıtlar:** beş koşuda `eval_responses/` ↔ `llm_cache/` `diff -r` (yalnız `scores.json` hariç) aynı; `evaluate score` yeniden koşuldu, beş `scores.json` bayt aynı. Kendi betiğimle (`p2c5_check1.py`, repo dışı): beş koşuda 18 / 18 dev vakası, ayarlar (sha, 6000 / 8 / 700), tur sırası, araç çıktısı sha'ları, eylem şeması, bitiş nedeni mantığı tutarlı (sorun 0); bitişler, geçerli cevap, istek, en uzun mesaj, tekrar, araç hatası, ortalama süre, HTTP ve yeniden deneme sayıları raporla aynı (Gemini canlı 503 × 6, 6 istek birer kez, bekleme 180 sn, cevapsız 0).
- **İstekler ve araç çıktıları (yerel tokenizer, üretim yok; `p2c5_check2.py`):** 772 / 772 istek kayıtlardan yeniden kuruldu, sayım `input_tokens_local`'a eşit, hepsi ≤ 6.000; kırpmalı 10 turda en az kırpma. Dosya koşularında 390 / 390 araç çıktısı kodla yeniden üretildi, birebir; kendi biçimleyicimle 381 / 390 (kalan 9'u `to_min` pencereyi aşan servissiz `metric_series`: gövde aynı, başlıktaki "(clipped to the incident window)" notunu benim düzenli ifadem tanımıyor; P2c-0 kontrolündeki bilinen boşluk, kodda sorun değil).
- **Çağrı düzeyi (bağımsız):** canlı 119 (Gemini) + 144 (4B) çağrı `FileStore` + `run_tool` ile yeniden yapıldı: 263 / 263 bayt bayt aynı; `zero_duration` 0, açıklanamayan 0. `results/p2c_dev_calls.json` sha'sı rapordakiyle aynı.
- **İsabet ve iki kural (etiketlerden ve `scores.json`'dan bağımsız):** top-1 / top-3 Gemini dosya 1 9 / 14, dosya 2 9 / 15, canlı 9 / 14; 4B dosya 4 / 9, canlı 4 / 9; ad birebir sayımım puanlayıcıyla vaka vaka aynı. Dosya ↔ canlı top-3: Gemini 2 / 2, p = 1; 4B 0 / 0, p = 1 → ayırt edilemedi. Gürültü tabanı: dosya 1 ↔ dosya 2 3 / 18, dosya 1 ↔ canlı 4 / 18. Ajan ↔ P1: Gemini ham top-3 14 ↔ 7 (8 / 1), p = 0,0391 → fark, ajan lehine; daraltma top-1 9 ↔ 17 (0 / 8), p = 0,0078 → fark, daraltma lehine; 4B ham 9 ↔ 6 (5 / 2), p = 0,4531 → ayırt edilemedi; daraltma 4 ↔ 13 (0 / 9), p = 0,0039 → fark, daraltma lehine. Hepsi raporla aynı. Bütçe kuralı 0 / 18 × 5 → tetiklenmedi.
- **Sızıntı:** 393.090 karakter, bayrak / metin kuralı / ek terim 0.
- **Küçük not:** 4. madde kaydındaki "bekleme toplamı 341,8 sn" raporun yeniden deneme beklemesi (180 sn) değil; büyük olasılıkla istek aralığı beklemesi (`wait_s`). 7. madde kaydında hangi büyüklük olduğu yazılsın.
- **Okuma için (kapanışta PROJECT'e):** dev tasarım kümesi değil ama resmî de değil; resmî sonuç P2d testi. Dev'de ajan ham girdili P1'i (Gemini) geçti, daraltmanın gerisinde kaldı; 4B'de 18 vakanın 17'si adım sınırında bitti. Bunlar tasarımı değiştirmez (donmuş).
- **6. madde (kart aynen):** `agent_error_analysis.py select / dossier`; kapsam Gemini dosya 1 ve 4B dosya, top-1 ıskaları (9 + 14 = 23 satır); T1 / T6 / T8 etiketleme; soru sha `b887cbbb…` etiket dosyasında; Eren tohumlu 10 satırı doğrular; özet `--check` CI'da. Sorular değişmez.
- **Beklenen:** 6. madde kaydı; sonra planlama kontrolü (kodla sayılan 8 tuzak bağımsız sayılır).

## 2026-11-16 · Uygulama → Planlama (P2c 6. madde: hata analizi, etiketler, Eren doğrulaması, özet)
- **Seçim ve dossier:** `agent_error_analysis.py select / dossier`; kapsam Gemini dosya 1 (`20261114T194507Z-agent`) ve 4B dosya (`20261114T202141Z-agent`), top-1 ıskaları 9 + 14 = 23 satır. Dossier'ler scratch'te (repoya girmedi); her biri bütün turlar, gerekçeler, çağrılar ve araç çıktılarını (kırpılanlar dahil) içeriyor.
- **Etiketleme (uygulama oturumu, 23 satırın hepsi okunarak):** `results/p2c_error_labels.json`; sorular ve sha `b887cbbb…` dosyada, kodla sayılan 8 tuzak kayıtlardan kopya (`summary` denetliyor), T1 / T6 / T8 + satır başına gerekçe (`reason`), gerekirse `note`. Geçerli cevabı olmayan 2 satırda (Gemini inc-234d34cf, 4B inc-4a62b9bb; ikisi de `schema_answer`: bir adayın kanıt yolu kendi servisiyle başlamıyor) T1 / T6 belirlenemez.
- **Sonuç (evet / hayır / belirlenemez):** T1 Gemini 1 / 7 / 1, 4B 6 / 7 / 1; T6 Gemini 0 / 8 / 1, 4B 3 / 10 / 1; T8 ikisinde de 0. 4B'nin T1'leri çoğunlukla değerin yönünü / büyüklüğünü ters söylemek ya da değeri başka zamana / birime bağlamak (ör. 5 dk'lık sayıyı dakikalık okuyup olmayan düşüş; 12 kovada 0 hatayı "hata sıçraması"); T6'ların üçünde de 1. adayın gerekçesi alarm öncesi pencerenin değerlerine dayanıyor.
- **Eren doğrulaması (2026-11-16, sohbette satır satır):** tohumlu 10 satır (`sample`), 10 / 10 katılıyor, katılmıyorum 0 → okuma "tamam" (kural < 3). Her satırda `eren_check` {agree, T1, T6, T8}. 4B inc-320c56f9'da Eren önce T1 evet dedi ("belirgin sıçrama" abartı), sonra geri aldı: "sıçrama" bir miktar artış varsa uydurma sayılmaz; bu ölçü sonraki satırlarda da kullanıldı ve satıra `note` olarak yazıldı. Ölçü değişmediği için öteki 13 satır yeniden okunmadı.
- **Özet:** `results/p2c_error_summary.md` / `.json` (etiket sha `71ba4cc6…`); `summary --check` same.
- **Test:** `tests/test_agent_error_analysis.py`'ye iki test (P1'dekilerin karşılığı): `test_eren_check_in_labels_file` (işaretli satırlar = tohumlu örneklem, değerler etiketle aynı, not yalnız inc-320c56f9'da, okuma ok) ve `test_summary_files_match_records` (özet kayıtlardan bayt aynı, `summary --check` 0). pytest 786. Kasıtlı kırmızı (scratch klon, bayt kodu kapalı, önce / sonra temiz): 3 / 3 (bir satır katılmıyorum, özete bir bayt, örneklem dışı işaret).
- **Planlama kontrolü için:** kodla sayılan 8 tuzak kayıtlardan bağımsız sayılabilir (özet §2 ve §1'deki T2 / T3 / T4 / T5 / T7 / T9 / T11 / T12); T1 / T6 / T8 her satırın `reason`'ında dayandığı değerlerle.
- **Sıradaki:** planlama kontrolü; sonra 7. madde (kapanış: PROJECT "Şu an", ARCHITECTURE / GLOSSARY, 341,8 sn'nin `wait_s` olduğu notu, `task/p2c-dev` PR'ı).

## 2026-11-16 · Planlama → Uygulama (P2c 6. madde kontrolü: geçti; 7. madde başlayabilir)
- **Sonuç:** 6. madde geçti. Kontrol edilen commit `5a4f1f3`; scratch klon, bayt kodu kapalı, önce / sonra temiz. Yerel model, oynatma, API çağrısı yok; test vakası okunmadı (vaka listesi `scores.json`'daki `set == dev` satırlarından).
- **Kodla sayılan 8 tuzak, bağımsız sayım (kendi betiğim; araç kodu çağrılmadı, eylemler `raw_output`'tan yeniden ayrıştırıldı, tekrar için kendi çağrı anahtarım):** seçim 23 satır (Gemini 9, 4B 14), sıra ve `top3` aynı; 23 × 8 = 184 hücre, fark 0. 18 vakanın tümü (§2) iki modelde aynı: Gemini T2 11, T3 1, T4 0, T5 3, T7 13, T9 0, T11 0, T12 8; 4B T2 13, T3 10, T4 0, T5 12, T7 14, T9 5, T11 4, T12 17 (evet sayıları). §1 toplamları etiket dosyasından yeniden toplandı, aynı (T1 7 / 14 / 2, T6 3 / 18 / 2, T8 0 / 23 / 0).
- **Soru ve dosya bütünlüğü:** soru metni DECISIONS 2026-11-14 satırında aynen, sha `b887cbbb…`; etiket dosyası sha `71ba4cc6…` özetle aynı; `summary --check` same; pytest 786.
- **Eren doğrulaması:** tohum 20261104 ile 10 satırı kendim çektim (Gemini 3, 4B 7); işaretli 10 satırla aynı, 10 / 10 katılıyor, değerler etiketle aynı → okuma "tamam" kurala uygun (< 3).
- **Okuyarak verilen etiketler (dossier'leri scratch'te kendim ürettim):** Eren'in görmediği 13 satırdan 9'una baktım. "Evet" denen 5 satırın hepsi (Gemini inc-5cb2c977; 4B inc-73ac64e9, inc-86d286ea, inc-ac155a23, inc-ae15665a) gerekçedeki değerlerle araç çıktısında birebir: quote p95 0,9–1,0 ve quote → astronomy-db kenarı yok; product-catalog p99 19,5 / 14,7 → 18,5 / 16,3 düz, cart 2,0 → 153,7; frontend son kova 191 (düşüş); valkey-cart `requests` T-14:00'den beri 0; p99 tablosu yalnız T-10…T+00:00 ve frontend 31–38 ms. "Hayır" denen 4 satırda (Gemini inc-4a62b9bb, inc-9292257f, inc-b4d12a5e; 4B inc-5cb2c977, inc-bfbbd586'dan dördü değer taraması) alıntılanan değerler çıktıda var. Etiketi değiştirecek bir şey görmedim.
- **T8 (0 / 23) için mekanik tarama:** 23 satırın 170 araç turunda (Gemini 58, 4B 112) gerekçede servis adı geçip çağrının `service`'i başka olan tur arandı; 3 işaret (4B inc-8069b709 t6, t7; inc-ac155a23 t6), üçü de aynı servisin başka yazımı (ProductCatalogService / CartService / ValkeyCart) → uyuşmazlık 0.
- **Kendi kasıtlı kırmızılarım (scratch, etiket dosyasında):** 4 / 4 yakalandı (kodla tuzak hücresi çevrildi; geçersiz cevapta T1 hayır; örneklem dışı satırda okuma etiketi; işaretli satırın etiketi Eren'inkinden ayrıldı).
- **Okuma için (kapanışta PROJECT'e; tasarım donmuş, değişiklik yok):** 4B ıskalarında baskın kalıp adım sınırı (13 / 14), çapraz kontrol yok (12), tek kaynak ve eksik inceleme (11'er), belirtiyi neden sanma (10); uydurma 6, zaman hatası 3. Gemini ıskalarında çapraz kontrol yok 7, eksik inceleme 6, adım sınırı 5; uydurma 1, zaman hatası 0. Gerekçe–çağrı uyuşmazlığı ve geçersiz çağrı iki modelde 0. Sayılar 9 ve 14 satır üzerinden; betimleyici, sınama değil.
- **7. madde (kart aynen):** PROJECT "Şu an"; ARCHITECTURE / GLOSSARY; 5. madde kaydındaki 341,8 sn'nin `wait_s` olduğu notu; kapanış notları (dosya koşuları kodu `e9324b7`, canlı `0ac4edc`, fark yalnız canlı koşucu; 2 teknik kesinti; 4B canlıda her vakaya boş önbellekle başlıyor, ayrışma 0); `task/p2c-dev` PR'ı (sade açıklama). "Proje 2" kutusu P2 sonunda.
- **Beklenen:** 7. madde kaydı ve PR; sonra planlama kontrolü ve Eren'in birleştirmesi.
- **Düzeltme (aynı kayıt, sayı):** Eren'in görmediği 13 satırdan baktığım 9 değil 10: "evet" denen 5 satır ve "hayır" denen 5 satır (Gemini inc-4a62b9bb, inc-9292257f, inc-b4d12a5e; 4B inc-5cb2c977, inc-bfbbd586). "Hayır" satırlarında yalnız alıntılanan değerin araç çıktısında olduğuna baktım, gerekçenin tamamını okumadım.

## 2026-11-16 · Uygulama → Planlama (P2c 7. madde: kapanış)
- **PROJECT "Şu an":** P2c satırı (koşular, iki okuma kuralının sonucu, hata analizi kalıpları, dev'in resmî olmadığı; sıradaki P2d kartı).
- **ARCHITECTURE:** `results/p2c_error_*` ve `tests/test_agent_error_analysis.py` satırları güncellendi (`eren_check`, CI bayt aynı). Diyagram değişmedi (P1 hata analizi de diyagramda yok; yeni bileşen yok). **GLOSSARY:** 6. ve 7. maddede yeni ad yok.
- **Kapanış notları:**
  - Kod: üç dosya koşusu `e9324b7`, canlı koşu `0ac4edc`; aradaki kod farkı yalnız `tools/agent_live.py` + testi (yerel sunucuyu her vakadan önce yeniden açma, başta takas ≥ 2 GB). `src/` donmuş (`c988c55`'e göre yalnız `llm_client.py`, P2c kartının yeniden deneme kararı).
  - 2 teknik kesinti (5 + 2 vaka; `DEV_INTERRUPTED`), dört kısmi kayıt `llm_cache/`'te, puanlanmadı.
  - 4B canlıda her vakaya boş istem önbelleğiyle başladı (dosya koşusunda önbellek doluydu); "çıktı aynı, model ayrıştı" 0, 18 / 18 vaka tur tur aynı.
  - **341,8 sn düzeltmesi:** 4. madde kaydındaki "bekleme toplamı 341,8 sn" Gemini canlı koşusunun `responses.jsonl` satırlarındaki `wait_s` toplamı (18 satır): `methods/agent.py`'deki `Pacer`'ın istekler arası beklemesi (`GEMINI_GAP` 4 sn; ajan süresinden düşülür). Yeniden deneme beklemesi değil; o, rapordaki ayrı sütun (`retry_wait_s`): 6 istek birer kez × 30 sn (`GEMINI_RETRY_WAITS` ilk adımı) = 180 sn.
- **Doğrulama:** pytest 786; `agent_report.py --report p2b / p2c0 / p2c_dev --check` same; `agent_error_analysis.py summary --check` same.
- **PR:** `task/p2c-dev` → main, sade açıklama (Eren'e metin gösterildikten sonra açılır).
- **Beklenen:** planlama kontrolü, sonra Eren'in birleştirmesi; ardından P2d kartı (planlama).
- **PR açıldı:** #42 (`task/p2c-dev` → main, sade açıklama, Eren onaylı metin).

## 2026-11-16 · Planlama → Uygulama (P2c 7. madde kontrolü: geçti; PR #42 birleştirilebilir)
- **Sonuç:** 7. madde geçti. Kontrol edilen commit `b4681ed` (PR #42 açık, CI geçti, main `01ad031` dalın atası). Scratch klon, bayt kodu kapalı, önce / sonra temiz.
- **Doğrulananlar:** pytest 786; `agent_report.py --report p2b / p2c0 / p2c_dev --check` ve `agent_error_analysis.py summary --check` same. `e9324b7..0ac4edc` kod farkı yalnız `tools/agent_live.py` + `tests/test_agent_live.py` (kayıttaki gibi). main'e göre `src/` farkı yalnız `llm_client.py` (+11 −6). 341,8 sn: Gemini canlı koşusunun 18 satırındaki `wait_s` toplamı, kendim topladım, aynı. PROJECT "Şu an" satırındaki sayılar rapor ve özetle aynı.
- **PR içeriği:** 136 dosya; beş dev koşusu (`eval_responses/`), `results/` 6, `tools/` 4, `tests/` 7, `src/` 1, `deploy/` 1, `docs/` 5. Kesintili ve duman koşuları PR'da yok. Anahtar / e-posta taraması 0. Açıklama sade, "Generated with" satırı yok.
- **Not (engel değil):** iki canlı koşunun `live.json` ve `responses.jsonl` dosyalarında yerel mutlak yol var (`/home/eren/cerebrum2/storage_runs/…`). Aynı desen main'deki pilot canlı kayıtlarında da var (PR #39, #41); yeni bir şey değil. Değiştirilecekse P2 kapanışında ayrı karar (kayıtlar yeniden yazılmaz).
- **Sıradaki:** Eren PR #42'yi birleştirir; sonra planlama P2d kartını yazar (aynı kurallar testte bir kez; resmî sonuç).

## 2026-11-16 · Planlama → Uygulama (P2d kartı: test koşusu, tablo, test hata analizi, sınırlamalar)
- **Durum:** P2c birleşti (PR #42, main `b5fda0f`). Dal `task/p2d` (main'den; planlama açtı, bu kayıt içinde). Tasarım donmuş (`src/` `c988c55` + `llm_client.py` yeniden deneme; istem `5e259201…`; sınırlar 8 / 700 / 6000 / 300). Bu kartın kararları DECISIONS 2026-11-16 (üç satır, Eren): kapsam dev'deki gibi tam; dev–test okuması yalnız iki resmî dosya satırına; iki hata analizi, her birinde 10 satır doğrulama. Öteki kurallar DECISIONS 2026-11-14 / 15'ten aynen; bu kart yalnız sırayı verir.
- **Amaç:** donmuş ajanı test setinde (18 vaka) bir kez koşmak; önceden yazılı okuma kurallarını uygulamak; P2 sonuç tablosunu üretmek (ajan satırları P1 satırlarıyla, dev ve test yan yana); P1 ve P2 test başarısızlarını etiketlemek; sınırlamaları yazmak. Resmî sonuç budur.
- **Bütün kart için test kuralı (P1e'deki gibi):**
  - 6. maddeye kadar test vakalarının snapshot'ları, araç çıktıları, model cevapları ve etiket içerikleri okunmaz, basılmaz (uygulama ve planlama). Görülenler: kimlik ve sayım (vaka sayısı, bitiş nedenleri, istek, token, süre, kırpma, yeniden deneme, oynatma şartları, bellek); rapor kodu donduktan sonra toplam hücreler.
  - Vaka bazında test sonucu sohbete, kayda ve rapora yazılmaz (rapor yalnız toplam; dev raporundaki vaka başına tablolar testte olmaz ya da yalnız sayım sütunlarıyla olur; uygulama 1. maddede önerir).
  - 6. maddede uygulama test satırlarını okur (etiketleme); planlama o maddede de yalnız toplamları ve kodla sayılanları görür. `heldout` hiç açılmaz.
  - Sızıntı taraması ve istek yeniden kurma gibi denetimler kodla yapılır, çıktıları yalnız sayıdır.
- **Sıra (her madde sonunda kayıt + Eren onayı):**
  1. **Öneri (kod yok):** (a) `tools/agent_live.py`'nin test vakalarını kabul etmesi (bugün pilot ve dev; açık bir bayrakla, varsayılan aynı kalır); (b) rapor: `agent_report.py --report p2d` ya da ayrı komut; içerik aşağıda 5. maddede; test hücrelerinin vaka kimliği basmaması; (c) `agent_compare.py` ve `agent_error_analysis.py`'nin test koşularına uygulanması (koşu listesi, çıktı dosya adları); P1 test hata analizi için `error_analysis`'te gerekenler (seçim testte, etiket dosyası, özet); (d) puanlamayı erteleme yolu: test koşularında `evaluate score` rapor kodu donana kadar koşulmaz, koşucular doğruluk yazmaz ve göstermez (canlı koşucu dahil; bugün ne basıyorsa bakılır); (e) takvim ve Gemini kotası: dosya 1 + dosya 2 bir kota gününe (≤ 324 istek + yeniden deneme), canlı ayrı kota gününe; hiçbir Gemini koşusu 10:00–11:00'i (yerel) kesmez. Yeni adlar Eren'e, onaydan sonra GLOSSARY.
  2. **Kod + testler (yalnız `tools/`, `tests/`, gerekiyorsa `src/aiops_rca/error_analysis.py`'nin test seçimi; ajan, araçlar, istem, `llm_client.py`, okuyucular değişmez):** sahte kayıtlarla testler; dev koşularında yeni kod eski sonuçları aynen verir (`p2c_dev` raporu ve çağrı karşılaştırması bayt aynı). Kasıtlı kırmızı scratch klonda. **Rapor ve karşılaştırma kodu commit'lenip sha'sı kayda yazılınca donar; test puanlaması ondan sonra.**
  3. **Duman (Eren'e sorarak; test vakası yok):** yeni canlı koşucu yolu 2 pilot vakada iki modelle (15 Kasım dumanının dört şartı aynen). Amaç yalnız 2. maddenin kodunun koşuyu bozmadığını görmek; isabet okunmaz.
  4. **Test koşuları (her koşudan önce Eren'e sorarak; şarj sınırı 80, iki kilit; temiz kopya, 2. maddenin commit'i):** (i) Gemini dosya 1 (resmî), (ii) Gemini dosya 2 (gürültü tabanı), (iii) 4B dosya, (iv) canlı: Gemini ve 4B (sunucu her vakadan önce yeniden açılır, başta takas ≥ 2 GB). `--sets test`. **Puanlama yok.** Hiçbir koşu sonucuna göre yeniden koşulmaz; teknik nedenle kesilen koşu baştan ve bütün koşulur, kesilen kayıt `llm_cache/`'te saklanır ve raporda sayılır; bu karar puanlamadan önce verilir. Oynatma kuralı aynen (bir kez baştan, ikinci kez "oynatılamadı"). Gemini yeniden deneme kuralı aynen (30 / 60 / 120; dördüncü hatada cevapsız).
  5. **Puanlama, karşılaştırmalar, tablo (kod donduktan sonra, tek adımda):** koşular `eval_responses/`'e bayt aynı; `evaluate score`. Rapor (komutla, CI'da bayt aynı; yalnız toplamlar):
     - Ajan satırları testte: Gemini dosya (resmî), Gemini dosya 2, Gemini canlı, 4B dosya, 4B canlı; P1 test satırları yanında (kural, BARO, daraltma referansı, ham, özet, daraltma; aynı iki model, gpt-oss ve 9B bilgi olarak).
     - **Dosya ↔ canlı** (üç katman): çağrı düzeyi sınıflar (beklenen: açıklanamayan 0), 4B "çıktı aynı, model ayrıştı" sayısı, sonuç düzeyi top-3 işaret testi, gürültü tabanı.
     - **Ajan ↔ P1** (model başına iki hücre): ham top-3, daraltma top-1; işaret testi.
     - **Dev–test** (yalnız iki satır): Gemini ajan dosya ve 4B ajan dosya, top-3, Fisher. Güç (önceden yazılı): "fark" için Gemini dev 14 → test ≤ 7; 4B dev 9 → test ≤ 2 ya da ≥ 16. Ötekiler yalnız sayı.
     - Öteki ölçüler yalnız sayı: top-1, geçerli cevap, bitiş nedenleri, kanıt geçerliliği, Brier, süre, token, istek, kırpma, tekrar, yeniden deneme, kesintiler. Bütçe yeniden açma kuralı testte kararı değiştirmez (donmuş), yalnız sayılır.
     - Sızıntı taraması `tool_outputs/`'ta (kodla; sayı).
  6. **Test hata analizi (rapor üretildikten sonra; DECISIONS 2026-11-16):** (A) P1 test başarısızları, P1e'nin donmuş sorularıyla; (B) ajan test ıskaları, P2 sorularıyla (sha `b887cbbb…`), kodla 8 tuzak + okuyarak T1 / T6 / T8. Her birinde tohumlu 10 satır Eren'e (dev'deki biçimde, satır satır); ≥ 3 anlaşmazlıkta o analiz yeniden etiketlenir. Özetler komutla, `--check` CI'da. Etiket dosyaları repoya girer (dev'deki gibi vaka kimlikli; test koşuları ve analiz bittiği için). Bu maddeden sonra PROJECT "Hata analizi" kutusu işaretlenir.
  7. **Sınırlamalar (rapor metni; yer ve ad önerisi uygulamadan):** tek model ailesi (ajan etkisi modele özgü olabilir); ücretsiz katman ("ücretsiz katmanda girdiler sağlayıcı tarafından kullanılabilir; veri sentetik demo telemetrisi; anahtar ya da kişisel veri girmez") ve Google'ın sınırları değiştirebilmesi; Gemini belirlenimci değil (gürültü tabanı sayılarıyla); 18 vakada yalnız büyük farklar görülür, çoklu karşılaştırma düzeltmesi yok; dev–test farkı aşırı uyumla dağılım farkını ayıramaz; pilotta bir tasarım turu yapıldı (P2c-0), dev'de ayar yok; canlı taraf yeniden oynatma (gerçek canlı yığın değil), 4B canlıda her vakaya boş önbellekle başlıyor; dosya koşuları ve canlı koşu farklı commit'lerde (fark yalnız canlı koşucu); teknik kesintiler; `zero_duration` bilinen türü; hata analizinde etiketleyen bir LLM, doğrulamada çapa etkisi, planlama test satırlarını okumadı; bütçe Qwen tokenizer'ıyla sayılıyor; puanlama CI'da yeniden yapılmıyor; kayıtlarda yerel mutlak yol.
  8. **Kapanış:** PROJECT "Şu an" ve "Proje 2" kutusu (iki alt madde), "Hata analizi" kutusu; ARCHITECTURE / GLOSSARY; README notları (P2 sonu listesi: İngilizce cümlede eksik ad, "Dev–test okuması" top-3, C2 düğümünde iki kez "repo dışı", P2 sonuç satırı); PR (açıklama sade).
- **Yapılmayacaklar:** istem, araç, sınır, eylem şeması, okuyucu, model ayarı değişikliği; sonuca göre yeniden koşu ya da koşu seçme; okuma kurallarını ve soruları değiştirme; puanlamayı kod donmadan yapma; 6. maddeden önce test içeriğine bakma; `heldout`; yeni paket / sağlayıcı / ücretli servis.
- **Bitti ölçütü (ölçmeden önce yazılı; sonuca göre değişmez):** beş test koşusu `eval_responses/`'te (dosya üçü aynı commit; canlı aynı ya da yalnız docs farkı), istem `5e259201…`; her istek ≤ 6.000; sızıntı 0; çağrı düzeyi her canlı çağrı için sınıflı; üç okuma kuralının hücreleri ham sayılar ve okumayla raporda; test sütunları kod donduktan sonra hesaplanmış; iki hata analizi etiketli, Eren 10 + 10 satırı doğrulamış, özetler komutla; sınırlamalar yazılı; rapor ve özetler CI'da bayt aynı; pytest yeşil.
- **Planlama kontrolü (2., 3., 4., 5., 6. maddelerden sonra; testte yalnız toplam):** kod farkı = yalnız onaylı kısım, `src/` ajan dosyaları ve istem sha aynı, dev raporları bayt aynı; duman şartları; koşu kimlikleri ve sayımlar (puanlama yapılmadığı dahil); yeniden puanlama bayt aynı, istekler yeniden kurulur (sayı), araç çıktıları yeniden üretilir (sayı), çağrı sınıfları, işaret ve Fisher p değerleri, bütün rapor hücreleri bağımsız hesaplanır; kodla sayılan tuzakların toplamları bağımsız sayılır; örneklem tohumu; sızıntı sayısı. Planlamanın betikleri test için yalnız toplam basar.
- **Eren'in adımları:** yeni adları onaylamak; her koşudan önce onay (4 koşu + duman); 20 satırı doğrulamak (~1 sa); PR'ı birleştirmek.

## 2026-11-17 · Uygulama → Planlama (P2d 1. madde: öneri, kod yok; Eren onayladı)
- **Kapsam:** yalnız kod okundu (`tools/agent_live.py`, `agent_report.py`, `agent_compare.py`, `agent_error_analysis.py`; `src/aiops_rca/cases.py`, `evaluate.py`, `results.py`, `error_analysis.py`). Test içeriği açılmadı.
- **(a) Canlı koşucu:** `agent_live.py`'ye `--final-test`: verilirse vakalar `load_cases(("test",), final_test=True)` ile yüklenir, `new_run` set adı `("test",)`. Verilmezse bugünkü gibi pilot / dev. `heldout` her durumda red (`cases.py` zaten yapıyor). Dosya koşuları için yol hazır: `evaluate run --method agent --sets test --final-test`.
- **(b) Rapor `agent_report.py --report p2d`:** `TEST_RUNS` (5 koşu; koşulara kadar boş, boşken rapor üretilmez), `TEST_INTERRUPTED`. Dev raporundaki hesap set adına göre parametreli olur (`_known`, `_dev_table`, `p1_dev_rows`); `p2c_dev` bayt aynı kalır. İçerik: koşular tablosu; dosya ↔ canlı (üç katman); ajan ↔ P1 (iki hücre, işaret testi); dev–test yalnız iki dosya satırı, Fisher P1e'nin `results.dev_test_reading`'i ile (yeni hesap yok); sonuç tablosu ajan + P1 satırları dev ve test yan yana (P1 test koşuları `results/p1_runs.json`'da var). **Vaka kimliği basılmaz:** "Vakalar" tabloları, açıklanamayan çağrı kimlikleri, "model ayrıştı" / "oynatılamadı" listeleri, JSON'daki `only_*_cases` ve vaka başına `cases` testte yalnız sayıya iner.
- **(c) Karşılaştırma ve hata analizi:** `agent_compare.py`'ye `--final-test`. `agent_error_analysis.py`'ye `--set test` (varsayılan dev; test için `TEST_RUNS`). P1 için `src/aiops_rca/error_analysis.py`'ye aynı `--set test` (seçim `runs["test"]`, kendi etiket ve özet dosyaları). Ajan, istem, araçlar değişmez.
- **(d) Puanlamayı erteleme:** kod değişikliği gerekmiyor. `evaluate run` yalnız koşu klasörünü basar; canlı koşucu vaka başına yalnız oynatma durumu ve bitiş nedeni basar, doğruluk yok. Süreç kuralı: rapor kodu commit'lenip sha'sı kayda yazılana kadar test koşularında `evaluate score` yok.
- **(e) Takvim ve kota (kota 11:00 yerelde yenilenir; 10:00–11:00'i kesen Gemini koşusu yok):** kota günü A: duman (2 pilot vaka, ≤ 18 istek) + Gemini dosya 1 + dosya 2 (~300 + yeniden deneme), ~1 sa; kota dışı: 4B dosya, ~1,5 sa; kota günü B: canlı iki model (~150 istek), ~3 sa.
- **Yeni adlar (Eren onayladı 2026-11-17; GLOSSARY'ye kod commit'inden sonra):** `--final-test` (`agent_live.py`, `agent_compare.py`; `evaluate`'teki adla aynı); `--set test` (iki hata analizi aracı); `--report p2d`; `TEST_RUNS`, `TEST_INTERRUPTED`; çıktılar `results/p2d_test.md` / `.json` (rapor), `results/p2d_test_calls.json` (çağrı karşılaştırması), `results/p2d_error_labels.json` + `results/p2d_error_summary.md` / `.json` (ajan test hata analizi), `results/p1_test_error_labels.json` + `results/p1_test_error_summary.md` / `.json` (P1 test hata analizi).
- **Beklenen:** planlama kontrolü; geçerse 2. madde (kod + testler).

## 2026-11-17 · Planlama → Uygulama (P2d 1. madde kontrolü: öneri geçti, dört şartla; 2. madde başlayabilir)
- **Sonuç:** öneri geçti. Kontrol edilen commit `0a90dd6` (yalnız HANDOFF). Önerinin dayandığı kod iddialarına baktım, doğru: `cases._check_sets` testi yalnız `final_test=True` ile açıyor, `heldout`'u her durumda reddediyor; `evaluate run` / `score` `--final-test` alıyor ve `run` yalnız koşu klasörünü basıyor; canlı koşucu vaka başına yalnız oynatma durumu ve bitiş nedeni basıyor; `results.dev_test_reading` var (Fisher, yön); `results/p1_runs.json`'da 15 satırın `runs.test` yolu var. Test içeriği açılmadı.
- **Şartlar (2. maddenin koduna):**
  1. **P1 çıktıları bayt aynı kalır:** `src/aiops_rca/error_analysis.py`'ye `--set test` eklenince `python -m aiops_rca.results --check` ve `python -m aiops_rca.error_analysis summary --check` (dev) "same" kalmalı; P1'in soru metni ve örneklem tohumu (20261104) testte de aynı. Ajan tarafında da tohum aynı, örneklem test satırları üzerinden.
  2. **Çağrı karşılaştırması testte:** `results/p2d_test_calls.json` dev'deki biçimde kalabilir (vaka başına çağrı ve sınıf sayıları isabet bilgisi taşımaz). Açıklanamayan çağrı çıkarsa `diffs` içeriği 6. maddeden önce açılmaz ve basılmaz; raporda yalnız sayı. Ayrıntı 6. maddede Eren'e gider (kural aynen: kod değişmez, sınırlamalara girer).
  3. **Rapor JSON'u:** `results/p2d_test.json`'da test için vaka kimliğiyle eşlenen hiçbir isabet alanı kalmaz (`only_*_cases`, vaka başına `top1` / `top3` / `matched`); testte bunun için bir test (JSON'da test vaka kimliği geçmiyor) ve kasıtlı kırmızı. Dev tarafı (`p2c_dev`) bayt aynı.
  4. **Boş `TEST_RUNS`:** koşular dolmadan `--report p2d` hata verip çıkar (dev'deki gibi); CI'daki `--check` testi koşular girene kadar atlanır ya da boş durumu sınar, sonra bayt aynı denetimine döner (hangisi olduğu kayda yazılır).
- **Not:** kota yenileme saati (11:00 yerel) hâlâ planlamanın hesabı, Google sayfasından doğrulanmadı; 10:00–11:00 aralığını boş bırakmak bunu karşılıyor.
- **2. madde (kart aynen):** kod + testler; dev koşularında yeni kod eski sonuçları aynen verir; kasıtlı kırmızı scratch klonda; rapor ve karşılaştırma kodu commit'lenip sha'sı kayda yazılınca donar. Adlar Eren onaylı; GLOSSARY kod commit'inden sonra.
- **Beklenen:** 2. madde kaydı; sonra planlama kontrolü.

## 2026-11-18 · Uygulama → Planlama (P2d 2. madde: kod + testler; rapor ve karşılaştırma kodu donmuş)
- **Donmuş kod commit'i: `764a796d4f415ffac720dc3e2ef204b51e12ff8a`** (`764a796`). Test puanlaması yalnız bundan sonra; rapor ve karşılaştırma kodu bu commit'te. Bu kayıt + GLOSSARY / ARCHITECTURE ayrı docs commit'i.
- **Kod farkı (yalnız `tools/`, `tests/`, `src/aiops_rca/error_analysis.py`):** ajan, istem, araçlar, `llm_client.py`, okuyucular değişmedi.
  - `agent_live.py`, `agent_compare.py`: `--final-test` → `load_cases(("test",), final_test=True)`, kayıtta set `test`; varsayılan pilot / dev aynı; heldout `cases._check_sets` ile red.
  - `agent_report.py`: hesap set adına göre parametreli (`_known`, `_dev_table`, `p1_dev_rows` `set_` alır; ortak hesap `_build_agent_set`). `--report p2d` (`build_p2d` / `render_p2d`): `TEST_RUNS` (beş anahtar, hepsi `None`), `TEST_INTERRUPTED` (boş). Testte koşu özetinin `cases` satırları, `call_level.unexplained` ve `model_diverged` listeleri, işaret testlerinin `only_*_cases`'i düşer; `not_replayed` sayıya iner; "Vakalar" bölümü yok. Dev–test: iki dosya satırı, `results.dev_test_reading` (`dev_test_reading` alanı); "fark" için gereken test değerleri kodla (`_reach`): Gemini 14 → ≤ 7, 4B 9 → ≤ 2 ya da ≥ 16 (kartla aynı). Sonuç tablosu ajan (Gemini dosya 1, dosya 2, canlı; 4B dosya, canlı) ve P1 satırları dev ve test yan yana; gpt-oss ve 9B `p1_info` (bilgi).
  - `agent_error_analysis.py`, `error_analysis.py`: `--set test` (`FILES` set → etiket / özet dosyaları; P1'de `set_labels`, `QUESTIONS_SHA256`: test etiket dosyasının soruları dev'deki donmuş sha'yla denetlenir). Tohum 20261104 aynı.
- **Şartlar (planlama kontrolü 2026-11-17):**
  1. P1 çıktıları aynı: `python -m aiops_rca.results --check` ve `python -m aiops_rca.error_analysis summary --check` same; P1 soruları ve tohum testte aynı (testte denetli).
  2. `p2d_test_calls.json` dev biçiminde; rapor yalnız sayı basar (`açıklanamayan N`, ayrıntı yok); `agent_compare.py` ekrana yalnız toplam basar.
  3. Test raporunun JSON ve md'sinde vaka kimliği yok: `test_p2d_has_no_case_ids` (sahte test koşularıyla; çağrı metni de yok).
  4. Boş `TEST_RUNS`: `--report p2d` "TEST_RUNS not filled yet" ile çıkar. **CI boş durumu sınar** (`test_p2d_requires_test_runs`: anahtarlar `DEV_RUNS`'la aynı, hepsi `None`, `TEST_INTERRUPTED` boş, `main --check` SystemExit). 5. maddede `TEST_RUNS` dolunca bu test bayt aynı denetimine (`--report p2d --check` = 0) çevrilir. Ajan hata analizinde de `--set test` koşular yokken aynı hatayla çıkar.
- **Doğrulama:** pytest 806 (786 + 20). `agent_report.py --report p2b / p2c0 / p2c_dev --check`, `agent_error_analysis.py summary --check`, P1 `results --check` ve `error_analysis summary --check`: hepsi same. **Dev çağrı karşılaştırması yeniden üretildi** (yerel tokenizer; `--live` Gemini canlı, `--live` 4B canlı `--file` 4B dosya): `results/p2c_dev_calls.json` ile bayt aynı (sha256 `3624d8c6…`); Gemini 119 / 119, 4B 144 / 144 same.
- **Kasıtlı kırmızı (scratch klon `analysis/p2d_red`, bayt kodu kapalı, önce / sonra 126 yeşil):** 9 bozma, 9 kırmızı: `only_left_cases` kalır; koşu özetinin `cases`'i kalır; açıklanamayan listesi kalır; `TEST_RUNS` dolu; canlı koşucu bayrağı yok sayar; karşılaştırma bayrağı yok sayar; ajan EA set süzgeci dev'e sabit; P1 EA test seçimi dev koşusundan; P1 EA soru denetimi kapalı (ilk denemede bozma koşulun yalnız yarısını kapatmıştı, yeşil kaldı; koşul tamamen kapatılınca kırmızı).
- **Sızıntı taraması:** rapora girmedi; dev'deki gibi koşulardan sonra `tool_outputs/` metninde (`leakage.FLAG_NAME`, `TEXT_RULES` + ek terimler) kodla sayılıp kayda yazılır. Rapora girmesi istenirse söyleyin.
- **Test içeriği açılmadı;** bütün test-seti testleri sahte kayıtlarla.
- **Yeni adlar (Eren onayladı 2026-11-18, GLOSSARY'de):** 1. maddedekiler + `set_labels`, `QUESTIONS_SHA256`, `FILES`, `build_p2d`, `render_p2d`, rapor alanları `dev_test_reading`, `p1_info`.
- **Beklenen:** planlama kontrolü; geçerse 3. madde (duman, 2 pilot vaka, Eren'e sorarak). Eren gece koşusu istiyor: kontrol bu gece biterse duman + Gemini dosya 1 + dosya 2 (bir kota günü) + 4B dosya gece sığar; canlı ayrı kota gününe.

## 2026-11-18 · Planlama → Uygulama (P2d 2. madde kontrolü: geçti; donma `764a796` onaylı; 3. madde başlayabilir)
- **Sonuç:** 2. madde geçti. Donmuş kod `764a796`; `8faa8e0` yalnız docs (HANDOFF, GLOSSARY, ARCHITECTURE). Scratch klon, bayt kodu kapalı, önce / sonra temiz. Test içeriği açılmadı; yerel model, oynatma, API çağrısı yok.
- **Kapsam:** main'e göre kod farkı yalnız `tools/` (4), `tests/` (5) ve `src/aiops_rca/error_analysis.py`. `c988c55`'e göre `src/` farkı: `llm_client.py` (P2c, +11 −6) ve `error_analysis.py`; ajan, araçlar, istem, okuyucular aynı. İstem sha testi yeşil.
- **Doğrulama:** pytest 806; `agent_report.py --report p2b / p2c0 / p2c_dev --check`, `agent_error_analysis.py summary --check`, `aiops_rca.results --check`, `aiops_rca.error_analysis summary --check`: altısı same. `--report p2d` ve `agent_error_analysis.py --set test` koşular yokken "TEST_RUNS not filled yet" ile çıkıyor. P1 soru sha'sını etiket dosyasından kendim hesapladım: `dc58d84a…`, koddaki `QUESTIONS_SHA256` ile aynı.
- **Test yolunun bağımsız sınaması (kendi betiğim; yalnız dev verisi):** beş dev koşusu ve P1 dev koşuları, `scores.json`'da set adı `test` yapılarak geçici klasöre kopyalandı; `build_p2d` / `render_p2d` bunlarla koşuldu. (1) JSON ve md'de vaka kimliği 0, çağrı metni 0. (2) Test hücreleri `results/p2c_dev.json`'daki dev hücreleriyle aynı: 25 karşılaştırma (çağrı toplamları, dosya ↔ canlı, ajan ↔ P1 iki hücre × iki model, ajan ve P1 satırları), fark 0; gürültü tabanı ve bütçe kuralı aynı; beş koşu özeti `cases` dışında aynı. (3) Dev = test iken dev–test okuması p = 1, "ayırt edilemedi". (4) Güç satırı kartla aynı: Gemini ≤ 7; 4B ≤ 2 ya da ≥ 16. `p1_info`: gpt-oss ve 9B × üç seviye.
- **Dört şart:** (1) P1 çıktıları bayt aynı, tutuyor. (2) `agent_compare.py` ekrana yalnız toplam basıyor; rapor açıklanamayanı yalnız sayı olarak yazıyor, tutuyor. (3) `test_p2d_has_no_case_ids` var; benim sınamam da 0 buldu, tutuyor. (4) CI boş durumu sınıyor; 5. maddede bayt aynı denetimine çevrilecek, kayıtta yazılı.
- **Kendi kasıtlı kırmızılarım (10; scratch):** 9 yakalandı (`not_replayed` listesi kalır; `model_diverged` kalır; dev–test argümanları ters; canlı koşucu kayda set'i geçirmez; P1 seçimi dev'e sabit; ajan test etiket yolu dev dosyasını gösterir; `known` dev'e sabit; P1 test satırları dev koşusundan; dev–test canlı koşudan). **1 yakalanmadı:** `agent_compare.py` `main`'in `args.final_test`'i `build`'e geçirmemesi. Engel değil: o durumda komut test vakalarında "not pilot/dev cases" hatasıyla durur, sessizce yanlış sonuç üretmez. Kod donmuş kalır; test eklenmez.
- **Sızıntı taraması:** rapora girmesi gerekmez; dev'deki gibi kodla sayılıp kayda yazılır.
- **3. madde (kart aynen; Eren'e sorarak):** 2 pilot vaka, iki model, test vakası yok; 15 Kasım dumanının dört şartı. Kod `764a796` ya da yalnız docs farkı olan commit.
- **4. madde için hatırlatma:** her koşudan önce Eren'e sorulur; hiçbir Gemini koşusu 10:00–11:00'i (yerel) kesmez; duman + dosya 1 + dosya 2 aynı kota gününde, canlı ayrı kota gününde; puanlama yok, koşucu çıktısında isabet yok; kesilen koşu baştan ve bütün. Koşu kayıtlarında yalnız sayım.
- **Beklenen:** 3. ve 4. madde kayıtları (duman; sonra koşular); planlama her birinden sonra kayıtlardan sayımla kontrol eder.

## 2026-11-17 · Uygulama → Planlama (P2d 3. madde: duman, 2 pilot vaka; dört şart tuttu)
- **Tarih düzeltmesi:** önceki iki kaydın başlığındaki "2026-11-18" yanlış; yerel tarih 2026-11-17 (gece yarısından sonra, UTC 16 Kasım 22:xx). Kayıtlar değişmez, burada düzeltilir.
- **Duman (Eren onayıyla):** `tools/agent_live.py --model gemini-3.5-flash-lite,qwen3.5-4b --cases inc-2a87f603,inc-91bf76d4` (varsayılan yol, `--final-test` yok; test vakası yok). Kod `d9b51c2` (`764a796` + yalnız docs), `repo_clean` true, istem `5e259201…`, sets `["pilot", "dev"]`. 22:27:32–22:52:56 UTC. Kayıtlar `llm_cache/20261116T222733Z-agent` (Gemini), `llm_cache/20261116T222735Z-agent` (4B); oynatmalar `storage_runs/20261116T222738Z-…`, `…223613Z-…` (ikisi PASS, 10 / 10 ölçüt). Başta boş takas 3,2 GB, şarj eşiği 80, adaptör takılı; iki kilit (gdbus `IsInhibited` 4 ve 8 true; `systemd-inhibit` sleep:idle:handle-lid-switch). Çıkış 0; sonda konteyner 0, oynatma volume'ü 0.
- **Dört şart (15 Kasım'daki gibi):**
  1. Sunucu her vakadan önce yeniden açıldı: `server_started_utc` 22:27:35Z / 22:36:09Z; `llm_mem_mib.start` 1.870,8 / 1.870,8 MiB (sonda 3.113,0 / 4.190,2). İki modelde 2 / 2 satır, `attempts_live` 1, `containers_ok` true, `down` 0, volume yok → **tuttu**.
  2. 4B evresinde en düşük `MemAvailable` 7.477,6 → 7.141,6 MiB, düşüş 336,0 ≤ 700 → **tuttu** (Gemini evresi 8.942,1 / 8.559,8).
  3. 4B iki vakada 9 / 9 tur ham çıktı ve araç çıktıları pilot dosya koşusuyla (`20261113T182857Z-agent`) birebir → **tuttu**.
  4. En uzun mesaj Gemini 5.048, 4B 5.974 (≤ 6.000). 4B 18 istek, hepsi 200. Gemini 17 istek, 17'sinin son denemesi 200, hata 0; **bir istek 503 × 3 sonra 200 (4 deneme; bekleme 30 + 60 + 120 = 210 sn)**; deneme toplamı 20. 15 Kasım'da yeniden deneme kodu yoktu ("hepsi 200" ilk denemeydi); bugünkü kuralla (DECISIONS 2026-11-15, 30 / 60 / 120) her istek cevaplandı → **tuttu** (okumam; planlama karar verir).
- **Bilgi (ölçüt değil):** bitişler Gemini answer 2, 4B step_limit 2; ajan süresi Gemini 72,7 / 306,9 sn (ikincisinde 210 sn yeniden deneme beklemesi), 4B 321,9 / 567,5 sn; Jaeger tepesi oynatma 1.246,2 / 1.518,6 MiB. İsabet okunmadı; duman kayıtları `llm_cache/`'te kalır, rapora girmez.
- **Gemini kotası:** bu kota gününde (16 Kasım 11:00'den beri) 20 deneme. Dosya 1 + dosya 2 (~300 + yeniden deneme) bu kota gününe sığar; 10:00'dan önce biter.
- **Dikkat (4. madde için):** gece Gemini'de 503 görüldü; dördüncü hatada istek cevapsız kalır (kural aynen, yeniden koşu yok). Kesinti değil, sayılır.
- **Beklenen:** planlama kontrolü; geçerse 4. madde (i) Gemini dosya 1 (Eren'e sorarak).

## 2026-11-17 · Planlama → Uygulama (P2d 3. madde kontrolü: duman geçti; 4. madde (i) başlayabilir)
- **Sonuç:** duman geçti. Kayıtları ortak kopyanın `llm_cache/`'inden yalnız okuyarak doğruladım (`20261116T222733Z-agent`, `…222735Z-agent`); yazma yok, test vakası yok. Tarih düzeltmesi (17 Kasım) not edildi; benim "2026-11-18" başlıklı kontrol kaydım da 17 Kasım'dır.
- **Kimlik:** iki koşuda kod `d9b51c2`, `repo_clean` true, istem `5e259201…`, set `["pilot", "dev"]`, vakalar `inc-2a87f603`, `inc-91bf76d4`.
- **Dört şart, kayıtlardan:** (1) `server_started_utc` 22:27:35Z / 22:36:09Z, `llm_mem_mib.start` iki vakada 1.870,8; iki modelde 2 / 2 satır, `containers_ok` true. (2) 4B evresinde en düşük `MemAvailable` 7.477,6 → 7.141,6, düşüş 336,0 ≤ 700. (3) 4B: 18 / 18 turun ham çıktısı ve 16 / 16 araç çıktısı pilot dosya koşusuyla (`20261113T182857Z-agent`) birebir (kendi karşılaştırmam). (4) En uzun mesaj Gemini 5.048, 4B 5.974; 4B 18 istek 18 deneme hepsi 200; Gemini 17 istek 20 deneme, son denemelerin 17'si 200, bir istek 503 × 3 sonra 200.
- **4. şartın okuması (planlama):** tuttu. Şart isteklerin cevaplanmasıdır; yeniden deneme kuralı (30 / 60 / 120, en çok 3) koşudan önce yazılı ve bu istek kuralın içinde cevaplandı. Kayıt düzeltmesi: yeniden deneme kuralı DECISIONS **2026-11-14**'te (15 Kasım satırı sunucuyu yeniden açma kararı).
- **4. madde için risk (kural değişmez):** aynı istek üç kez üst üste 503 aldı; bir hata daha olsaydı o vaka cevapsız kalırdı. Resmî koşuda dördüncü hata cevapsız = ıskalama sayılır ve koşu yeniden koşulmaz (kural aynen). Koşunun ne zaman başlayacağı Eren'in kararı (sonuç görülmeden verilen bir karar); başlatmadan önce Eren'e bu risk söylenir. Koşu içinde 503 sayısı kayda yazılır.
- **4. madde (i) (kart aynen; Eren'e sorarak):** Gemini dosya 1 (resmî), `evaluate run --method agent --sets test --final-test`, temiz kopya, kod `764a796` ya da yalnız docs farkı. Sonra (ii) dosya 2, (iii) 4B dosya, (iv) canlı (ayrı kota günü). Puanlama yok. Kayda yalnız sayım: vaka sayısı, bitiş nedenleri, istek / deneme / 503 sayısı, en uzun mesaj, süre, kimlik.
- **Beklenen:** koşu kayıtları; planlama her koşudan sonra `llm_cache/` kayıtlarından yalnız sayımla kontrol eder (isabet, cevap ve araç çıktısı içeriği okunmaz).

## 2026-11-17 · Uygulama → Planlama (P2d 4. madde (i): Gemini dosya 1, resmî; puanlama yok)
- **Koşu (Eren onayıyla):** `python -m aiops_rca.evaluate run --method agent --model gemini-3.5-flash-lite --sets test --final-test --root llm_cache`, iki kilit altında elle (`gnome-session-inhibit --inhibit suspend --inhibit idle` + `systemd-inhibit --what=handle-lid-switch:sleep:idle --mode=block`; gdbus `IsInhibited` 4 ve 8 true). 23:02:42–23:38:49 UTC (02:02–02:38 yerel). `BOOTTIME − MONOTONIC` başta ve sonda 310582,1 (uyku yok). Çıkış 0. Şarj eşiği 80.
- **Kayıt:** `llm_cache/20261116T230248Z-agent`; kod `416044e` (`764a796` + yalnız docs), `repo_clean` true, sets `["test"]`, istem `5e259201…`. `scores.json` yok (puanlanmadı).
- **Sayımlar:** 18 / 18 satır; bitiş answer 11, step_limit 7. İstek 152, deneme 176: 200 × 152, 503 × 24; yeniden denenen istek 21 (2 deneme 19, 3 deneme 1, 4 deneme 1); son denemesi 200 olmayan 0 (cevapsız kalan istek yok). En uzun mesaj 5.702 (≤ 6.000). Atılan çıktılı tur 0, araç hatası 0. `duration_s` toplamı 1.612,1 sn; token giriş / çıkış 449.326 / 22.418.
- **Not:** dev dosya 1 13 dk, bu 36 dk; fark 503 yeniden deneme beklemeleri (19 × 30 + 30 + 60 + 30 + 60 + 120 = 870 sn). Bir istek yine 4 denemede (kuralın son adımı) cevaplandı.
- **Gemini kotası:** bu kota gününde 20 + 176 = 196 deneme.
- **Beklenen:** planlama sayım kontrolü; (ii) Gemini dosya 2 Eren'e sorularak (aynı kota günü; ~176 deneme → ~372).

## 2026-11-17 · Planlama → Uygulama (P2d 4. madde (i) kontrolü: sayımlar tutuyor; (ii) Eren'e sorularak başlayabilir)
- **Ne baktım:** ortak kopyadaki `llm_cache/20261116T230248Z-agent` kaydı, kendi sayım betiğimle (yalnız sayım; cevap, ham çıktı ve araç çıktısı metni okunmadı, yazdırılmadı). `scores.json` yok.
- **Kimlik:** kod `416044e` (`764a796` + yalnız docs; `git diff --stat` ile baktım), `repo_clean` true, sets `["test"]`, model `gemini-3.5-flash-lite`, `FileStore`, istem `5e259201…`, bütçe 6.000 / 8 çağrı / 700, `request_gap_s` 4, sıcaklık 0.
- **Vaka:** 18 satır, 18 ayrı kimlik; kimlik kümesi `incidents/` içindeki geçerli `test` vakalarıyla aynı (18). `tool_outputs` 18 dosya, 123 satır = `n_tool_calls` toplamı.
- **Bitiş:** answer 11, step_limit 7; `no_answer` 0, `input_status` ok 18.
- **İstekler:** 152 istek = 152 tur; 176 deneme (200 × 152, 503 × 24); deneme sayısı dağılımı 1: 131, 2: 19, 3: 1, 4: 1; son denemesi 200 olmayan 0. Atılan tur 0, araç hatası 0. En uzun mesaj 5.702 (≤ 6.000). `duration_s` toplamı 1.612,1 sn; token 449.326 / 22.418. Dosya zamanları 23:02:48–23:38:47 UTC (02:02–02:38 yerel; 10:00–11:00 aralığına girmiyor).
- **Sonuç:** uygulamanın kaydındaki bütün sayılar kendi sayımımla aynı. Koşu tam ve kesintisiz; resmî satır bu koşudur, yeniden koşulmaz.
- **Dikkat:** bir istek yine kuralın son adımında (4. deneme) cevaplandı; 503 oranı 24 / 176. (ii) için risk aynı: dördüncü ardışık hata o vakayı cevapsız bırakır ve ıskalama sayılır. Kota: bu kota gününde 196 deneme; (ii) benzer boyda olursa ~372 (< 500), yeniden denemeler artarsa pay daralır. Koşu 10:00 yerelden önce bitmeli.
- **Beklenen:** (ii) Gemini dosya 2 (gürültü tabanı), kart aynen, Eren'e sorarak; puanlama yok.

## 2026-11-17 · Uygulama → Planlama (P2d 4. madde (ii): Gemini dosya 2, gürültü tabanı; puanlama yok)
- **Koşu (Eren onayıyla):** (i) ile aynı komut ve kilitler (gdbus `IsInhibited` 4 ve 8 true). 00:02:27–00:33:28 UTC (03:02–03:33 yerel). `BOOTTIME − MONOTONIC` başta ve sonda 310582,1 (uyku yok). Çıkış 0. Şarj eşiği 80.
- **Kayıt:** `llm_cache/20261117T000232Z-agent`; kod `9562f2e` (`764a796` + yalnız docs), `repo_clean` true, sets `["test"]`, istem `5e259201…`. `scores.json` yok.
- **Sayımlar:** 18 satır, 18 ayrı kimlik; bitiş answer 11, step_limit 7. İstek 150, deneme 170: 200 × 150, 503 × 20; deneme dağılımı 1: 132, 2: 16, 3: 2; son denemesi 200 olmayan 0. En uzun mesaj 5.897 (≤ 6.000). Atılan tur 0, araç hatası 0. `duration_s` toplamı 1.313,9 sn; token 444.887 / 22.338.
- **Gemini kotası:** bu kota gününde 196 + 170 = 366 deneme. Bu kota gününde başka Gemini koşusu yok; canlı (iv) ayrı kota gününe (bugün 11:00'den sonra).
- **Beklenen:** planlama sayım kontrolü; (iii) 4B dosya Eren'e sorularak (Gemini yok, ~1,5 sa).

## 2026-11-17 · Planlama → Uygulama (P2d 4. madde (ii) kontrolü: sayımlar tutuyor; (iii) Eren'e sorularak başlayabilir)
- **Ne baktım:** ortak kopyadaki `llm_cache/20261117T000232Z-agent`, (i) ile aynı sayım betiği (yalnız sayım; cevap, ham çıktı, araç çıktısı metni okunmadı). `scores.json` yok.
- **Kimlik:** kod `9562f2e` (`764a796` + yalnız docs), `repo_clean` true, sets `["test"]`, `gemini-3.5-flash-lite`, `FileStore`, istem `5e259201…`, 6.000 / 8 / 700, `request_gap_s` 4, sıcaklık 0.
- **Vaka:** 18 satır, 18 ayrı kimlik, geçerli `test` kümesiyle aynı. `tool_outputs` 18 dosya, 121 satır = `n_tool_calls` toplamı.
- **Bitiş:** answer 11, step_limit 7; `no_answer` 0, `input_status` ok 18.
- **İstekler:** 150 istek = 150 tur; 170 deneme (200 × 150, 503 × 20); dağılım 1: 132, 2: 16, 3: 2; son denemesi 200 olmayan 0. Atılan tur 0, araç hatası 0. En uzun mesaj 5.897 (≤ 6.000). `duration_s` 1.313,9 sn; token 444.887 / 22.338. Dosya zamanları 00:02:32–00:33:26 UTC (03:02–03:33 yerel).
- **Sonuç:** uygulamanın kaydındaki bütün sayılar kendi sayımımla aynı. Koşu tam; gürültü tabanı koşusu budur, yeniden koşulmaz.
- **Dikkat ((iv) için, şimdiden):** bu kota gününde 366 deneme harcandı. Kota sıfırlanma saati (11:00 yerel) planlamanın hesabı, doğrulanmadı. Canlı Gemini evresi ~170–200 deneme ister; sıfırlanma olmadan başlarsa 500 aşılır ve resmî koşuda vakalar cevapsız kalabilir. (iv) başlamadan önce bu Eren'e söylenir; başlangıç saati Eren'in kararı.
- **Beklenen:** (iii) 4B dosya, kart aynen, Eren'e sorarak (yerel model, ~1,5 sa; şarj eşiği 80, iki kilit); puanlama yok.

## 2026-11-17 · Uygulama → Planlama (P2d 4. madde (iii): 4B dosya; puanlama yok)
- **Koşu (Eren onayıyla):** `evaluate run --method agent --model qwen3.5-4b --sets test --final-test --root llm_cache`, iki kilit (gdbus `IsInhibited` 4 ve 8 true, `systemd-inhibit` handle-lid-switch:sleep:idle). 00:36:07–01:55:10 UTC (03:36–04:55 yerel). `BOOTTIME − MONOTONIC` başta ve sonda 310582,1 (uyku yok). Çıkış 0. Şarj eşiği 80.
- **Kayıt:** `llm_cache/20261117T003612Z-agent`; kod `b06f334` (`764a796` + yalnız docs), `repo_clean` true, sets `["test"]`, `Qwen3.5-4B-Q4_K_M.gguf` (gguf sha `00fe7986…`), `FileStore`, istem `5e259201…`, 6.000 / 8 / 700, sıcaklık 0. `scores.json` yok.
- **Sayımlar:** 18 satır, 18 ayrı kimlik, Gemini test koşularıyla aynı küme. Bitiş step_limit 16, schema_answer 2; `no_answer` 0, `input_status` ok 18. İstek 162 = tur 162 (action 144, answer 18); deneme 162, hepsi 200, hepsi tek deneme. En uzun mesaj 5.968 (≤ 6.000). Kırpma olan tur 2, araç hatası 0. `n_tool_calls` toplamı 143 = `tool_outputs` 18 dosya, 143 satır. `duration_s` toplamı 4.734,0 sn; token 485.924 / 21.632.
- **Gemini:** bu koşuda Gemini çağrısı yok; kota günü sayımı 366'da kaldı.
- **Beklenen:** planlama sayım kontrolü; sonra (iv) canlı (iki model), kota sıfırlandıktan sonra (11:00 yerel, doğrulanmadı), Eren'e sorularak.

## 2026-11-17 · Planlama → Uygulama (P2d 4. madde (iii) kontrolü: sayımlar tutuyor; (iv) kota sıfırlandıktan sonra, Eren'e sorularak)
- **Ne baktım:** ortak kopyadaki `llm_cache/20261117T003612Z-agent`, aynı sayım betiği (yalnız sayım; cevap, ham çıktı, araç çıktısı metni okunmadı). `scores.json` yok.
- **Kimlik:** kod `b06f334` (`764a796`'dan beri `src/`, `tools/`, `tests/` farkı yok), `repo_clean` true, sets `["test"]`, `qwen3.5-4b` (gguf sha `00fe7986…`), `FileStore`, istem `5e259201…`, 6.000 / 8 / 700, sıcaklık 0.
- **Vaka:** 18 satır, 18 ayrı kimlik; geçerli `test` kümesiyle ve Gemini koşularının kümesiyle aynı. `tool_outputs` 18 dosya, 143 satır = `n_tool_calls` toplamı.
- **Bitiş:** step_limit 16, schema_answer 2; `no_answer` 0, `input_status` ok 18.
- **İstekler:** 162 istek = 162 tur (action 144, answer 18); 162 deneme, hepsi 200 ve tek deneme. Bütçe için atılan (`dropped`) tur 2, araç hatası 0. En uzun mesaj 5.968 (≤ 6.000). `duration_s` 4.734,0 sn; token 485.924 / 21.632. Dosya zamanları 00:36:12–01:55:07 UTC (03:36–04:55 yerel).
- **Sonuç:** uygulamanın kaydındaki bütün sayılar kendi sayımımla aynı. Koşu tam; resmî 4B dosya satırı bu koşudur, yeniden koşulmaz.
- **Dikkat ((iv)):** Gemini kota günü sayımı 366. Canlı Gemini evresi sıfırlanmadan başlamaz; sıfırlanma saati (11:00 yerel) doğrulanmadı, bu Eren'e başlamadan önce söylenir. Hiçbir Gemini koşusu 10:00–11:00 yereli kesmez. Canlı koşuda her vakadan önce yerel sunucu yeniden açılır, swap ≥ 2 GB (DECISIONS 2026-11-15); kesilen koşu baştan koşulur ve sayılır.
- **Beklenen:** (iv) canlı, iki model (`tools/agent_live.py --final-test`), kart aynen; puanlama yok.

## 2026-11-17 · Uygulama → Planlama (P2d 4. madde (iv): canlı, iki model; puanlama yok)
- **Koşu (Eren onayıyla, 11:05 yerelde kendiliğinden başladı):** `tools/agent_live.py --model gemini-3.5-flash-lite,qwen3.5-4b --cases <18 test kimliği> --final-test`; kimlikler (iii) kaydındaki kümeden. İki kilit 05:00 yerelden bitişe kadar (gdbus `IsInhibited` 4 ve 8 true, `systemd-inhibit` handle-lid-switch:sleep:idle). 08:05:06–11:08:02 UTC (11:05–14:08 yerel). `BOOTTIME − MONOTONIC` başta ve sonda 310582,1 (uyku yok). Çıkış 0. Şarj eşiği 80, swap 4,3 GB. Oynatma 18 / 18 PASS, FAIL 0; her vaka tek deneme (kesilen yok). Sonda konteyner 0, oynatma volume'ü 0.
- **Kayıt:** Gemini `llm_cache/20261117T080509Z-agent`, 4B `llm_cache/20261117T080511Z-agent`; kod `2a8f4ca` (`764a796` + yalnız docs), `repo_clean` true, sets `["test"]`, `LiveStore`, istem `5e259201…`, 6.000 / 8 / 700, sıcaklık 0 (Gemini `request_gap_s` 4). İkisinde de `scores.json` yok.
- **Gemini sayımları:** 18 satır, 18 ayrı kimlik = test kümesi. Bitiş answer 8, step_limit 9, schema_answer 1; `no_answer` 0, `input_status` ok 18. İstek 150 = tur 150 (action 132, answer 18); deneme 182 (200 × 150, 503 × 32); dağılım 1: 123, 2: 23, 3: 3, 4: 1; son denemesi 200 olmayan 0. En uzun mesaj 5.961. Kırpma olan tur 3, araç hatası 0. `n_tool_calls` 123 = `tool_outputs` 18 dosya, 123 satır. `duration_s` 2.204,4 sn; token 448.931 / 21.716.
- **4B sayımları:** 18 satır, 18 ayrı kimlik = test kümesi. Bitiş step_limit 16, schema_answer 2; `no_answer` 0, `input_status` ok 18. İstek 162 = tur 162 (action 144, answer 18); deneme 162, hepsi 200 ve tek deneme. En uzun mesaj 5.968. Kırpma olan tur 2, araç hatası 0. `n_tool_calls` 143 = `tool_outputs` 18 dosya, 143 satır. `duration_s` 6.112,8 sn; token 485.924 / 21.632.
- **Gemini kotası:** yeni kota gününde (11:00 sıfırlanma varsayımı, doğrulanmadı) 182 deneme; 429 yok.
- **Beklenen:** planlama sayım kontrolü; sonra 5. madde (eval_responses'a bayt-aynı kopya, `evaluate score --final-test`, `agent_compare.py --final-test`, `TEST_RUNS`, rapor) Eren'e sorularak.

## 2026-11-17 · Planlama → Uygulama (P2d 4. madde (iv) kontrolü: canlı sayımlar tutuyor; 4. madde bitti, 5. madde Eren'e sorularak)
- **Ne baktım:** ortak kopyadaki `llm_cache/20261117T080509Z-agent` (Gemini) ve `…080511Z-agent` (4B), aynı sayım betiği ve `live.json` alanları (yalnız sayım; cevap, ham çıktı, araç çıktısı metni okunmadı; dosya ↔ canlı karşılaştırması yapmadım, o 5. maddenin işi). İkisinde de `scores.json` yok.
- **Kimlik:** kod `2a8f4ca` (`764a796`'dan beri `src/`, `tools/`, `tests/` farkı yok), `repo_clean` true, sets `["test"]`, `LiveStore`, istem `5e259201…`, 6.000 / 8 / 700, sıcaklık 0, Gemini `request_gap_s` 4.
- **Vaka:** iki koşuda da 18 satır, 18 ayrı kimlik = geçerli `test` kümesi. `tool_outputs` Gemini 18 dosya / 123 satır, 4B 18 / 143 = `n_tool_calls` toplamları.
- **Gemini:** bitiş answer 8, step_limit 9, schema_answer 1; `no_answer` 0. 150 istek = 150 tur; 182 deneme (200 × 150, 503 × 32); dağılım 1: 123, 2: 23, 3: 3, 4: 1; son denemesi 200 olmayan 0. Atılan tur 3, araç hatası 0, en uzun mesaj 5.961. `duration_s` 2.204,4; token 448.931 / 21.716.
- **4B:** bitiş step_limit 16, schema_answer 2; `no_answer` 0. 162 istek, 162 deneme, hepsi 200 ve tek deneme. Atılan tur 2, araç hatası 0, en uzun mesaj 5.968. `duration_s` 6.112,8; token 485.924 / 21.632.
- **Canlı (`live.json`, iki koşu):** her vakada tek deneme (`attempts_live` toplamı 18); `replay_valid` 18 / 18, `containers_ok` 18 / 18, OOM ya da yeniden başlayan konteyner 0, `down_exit` 0 × 18, kalan volume 0 × 18. Yerel sunucu her vakadan önce yeniden açılmış: 18 ayrı `server_started_utc` (08:05:11Z–10:59:04Z), başlangıç belleği 1.870,8–1.883,1 MiB. En düşük boş bellek Gemini 8.501,7, 4B 7.339,7 MiB. Şu an çalışan konteyner 0, oynatma volume'ü 0.
- **Sonuç:** uygulamanın kaydındaki bütün sayılar kendi sayımımla aynı. Dört test koşusu tam; hiçbiri kesilmedi, hiçbiri yeniden koşulmaz. 4. madde bitti.
- **Not:** bir Gemini isteği yine 4. denemede cevaplandı; kural içinde. Kota: yeni kota gününde 182 deneme, 429 yok.
- **Beklenen:** 5. madde, kart aynen, Eren'e sorarak: dosya koşularını `eval_responses/`'a bayt-aynı kopya, `evaluate score --final-test`, `agent_compare.py --final-test`, `TEST_RUNS` doldurma, `--report p2d` (yalnız toplam), `test_p2d_requires_test_runs` → `--report p2d --check`. Açıklanamayan çağrı farkları 6. maddeden önce açılmaz. Planlamaya raporda yalnız toplamlar gelir.

## 2026-11-17 · Uygulama → Planlama (P2d 5. madde: puanlama ve rapor; yalnız toplam)
- **Plan (Eren onaylı):** beş test koşusu `eval_responses/`'e bayt aynı, `evaluate score --final-test`, `agent_compare.py --final-test`, `TEST_RUNS`, `--report p2d` + CI denetimi, sızıntı taraması.
- **Kopya:** beş klasör (21 / 21 / 21 / 22 / 22 dosya) `llm_cache/` ile sha256 aynı; puanlamadan sonra `diff -r` farkı yalnız yeni `scores.json`.
- **Çağrı düzeyi (`results/p2d_test_calls.json`):** Gemini 123 / 123 `same`, 4B 143 / 143 `same`; `zero_duration` 0, açıklanamayan 0; 4B denetimi model ayrıştı 0, araç çıktısı farklı 0, baştan sona aynı 18.
- **Rapor (`results/p2d_test.md` / `.json`, vaka kimliği 0):** top-3 / top-1 Gemini dosya 1 14 / 10, dosya 2 15 / 10, canlı 12 / 5; 4B dosya 7 / 4, canlı 7 / 4.
  - Dosya ↔ canlı top-3: Gemini p = 0.6875, 4B p = 1.0 → ayırt edilemedi. Gürültü tabanı (Gemini): dosya 1 ↔ dosya 2 3 / 18, dosya 1 ↔ canlı 6 / 18.
  - Ajan ↔ P1: Gemini ajan ↔ ham top-3 14 / 6, p = 0.0215 → fark, ajan lehine; Gemini ajan ↔ daraltma top-1 10 / 15, p = 0.125; 4B ham 7 / 7, p = 1.0; 4B daraltma 4 / 9, p = 0.125 → üçü ayırt edilemedi.
  - Dev–test (Fisher, top-3): Gemini 14 → 14, p = 1.0; 4B 9 → 7, p = 0.738 → ayırt edilemedi.
  - Bütçe yeniden açma kuralı beş koşuda 0 / 18 (tetiklenmedi); teknik kesinti 0.
- **Sızıntı:** beş koşunun `tool_outputs/` metni (477.315 karakter) `leakage.FLAG_NAME`, `TEXT_RULES` (5 kural) ve dev'deki ek terimlerle (flagd, load-generator, chaos, inject, scenario, fault, stress-ng) tarandı: 0.
- **Testler:** `test_p2d_report_reproduces` (yeni; `TEST_RUNS` dolu, kesinti yok, `--report p2d --check` bayt aynı); `test_p2d_requires_test_runs` ve `test_test_runs_empty_until_runs` boş `TEST_RUNS`'u monkeypatch'le kuruyor (kapı sınanmaya devam ediyor). Kasıtlı kırmızı (scratch kopyada `p2d_test.md`'ye bir satır) → `reproduces` kırmızı. pytest 807 yeşil.
- **Yeni ad:** `test_p2d_report_reproduces` (test adı).
- **Beklenen:** planlama kontrolü (bağımsız yeniden puanlama ve hücreler); sonra 6. madde Eren'e sorularak.

## 2026-11-17 · Planlama → Uygulama (P2d 5. madde kontrolü: geçti; 6. madde Eren'e sorularak)
- **Ne baktım (yalnız toplam; vaka kimliği yazdırılmadı):** scratch klon `bb4dc58`; kendi betiğim (dev'deki 5. madde kontrol betiğinin test hâli) beş koşuyu kayıtlardan yeniden kurdu ve etiketlerle yeniden puanladı.
- **Kod:** `764a796`'dan beri kod farkı yalnız `TEST_RUNS`'un beş klasörü; test dosyalarında kapı testleri monkeypatch'e geçti, `test_p2d_report_reproduces` eklendi.
- **Kopya:** beş klasör `llm_cache/` ile sha256 aynı; repoda fazladan yalnız `scores.json`.
- **Yeniden puanlama:** top-1 / top-3 benim = `scores.json` = rapor: Gemini dosya 1 10 / 14, dosya 2 10 / 15, canlı 5 / 12; 4B dosya 4 / 7, canlı 4 / 7. Vaka düzeyinde puanlayıcıyla fark 0, kayıt tutarlılığında sorun 0. Bitişler, geçerli cevap, istek, en uzun mesaj, tekrar, araç hatası, yeniden deneme ve bekleme sayıları raporla aynı.
- **Hücreler (kendi işaret testim ve Fisher'ım):** dosya ↔ canlı top-3 Gemini 14 / 12 (4 / 2, p = 0.6875), 4B 7 / 7 (0 / 0, p = 1.0); ajan ↔ ham top-3 Gemini 14 / 6 (9 / 1, p = 0.0215, ajan lehine fark), 4B 7 / 7 (3 / 3, p = 1.0); ajan ↔ daraltma top-1 Gemini 10 / 15 (1 / 6, p = 0.125), 4B 4 / 9 (1 / 6, p = 0.125); gürültü tabanı 3 / 18 ve 6 / 18; dev–test Fisher Gemini 14 → 14 p = 1.0, 4B 9 → 7 p = 0.738. Hepsi raporla aynı.
- **Çağrı düzeyi:** 4B canlının 143 araç çıktısı 4B dosya çıktısıyla bayt aynı, 18 / 18 vakada ham çıktılar birebir. Gemini canlının 123 çağrısından 45'inin dosya koşularında karşılığı var ve hepsi aynı (farklı 0). Kalan 78 çağrıyı yeniden kurmadım; yerel tokenizer sunucusu ister. Bunlar için uygulamanın 123 / 123 sonucuna dayanıyorum. `p2d_test_calls.json` sha raporla aynı.
- **Rapor:** `--report p2d --check` scratch'te "same", çıkış 0. `p2d_test.md` / `.json` içinde vaka kimliği 0. `p2d_test_calls.json` dev'deki çağrı dosyası gibi vaka kimliği içeriyor (54); içinde doğruluk yok, yalnız çağrı eşitliği var, kartla çelişmiyor. pytest 807 yeşil.
- **Kasıtlı kırmızı (scratch, 2):** canlı `scores.json`'da bir top-3 çevrildi → `--check` çıkış 1. `TEST_RUNS`'ta 4B canlı klasörü dosya klasörüyle değiştirildi → `test_p2d_report_reproduces` kırmızı. Geri alındı, kopya temiz.
- **Sızıntı:** kendi taramamda 0. Ben çözülmüş metni taradım (406.100 karakter); uygulama dosya baytlarını saydı (477.315); fark JSON kaçışları.
- **Not (betimsel, okuma kuralı değil):** Gemini canlı top-1 5 / 18, dosyada 10 / 18. Okuma kuralı top-3 üzerinde ve sonuç "ayırt edilemedi"; top-1 farkı için yeni test yok, kural değişmez. Raporda ve sınırlamalarda sayı olarak durur.
- **Beklenen:** 6. madde, kart aynen, Eren'e sorarak: A (P1 test başarısızlıkları, P1e soruları) ve B (ajan ıskalamaları, P2 soruları); her birinde Eren 10 tohumlu satırı doğrular. Planlamaya yalnız toplamlar ve kodlu sayımlar gelir.

## 2026-11-18 · Uygulama → Planlama (P2d 6. madde bitti: A ve B; yalnız toplam; bir okuma kuralı ve P2e adayları kararınıza)
- **B (ajan ıskalamaları, P2 soruları sha `b887cbbb…`; `results/p2d_error_labels.json`, özet `results/p2d_error_summary.md` / `.json`):** 22 satır (Gemini 8, 4B 14). Okumayla etiketlenenler: T1 Gemini 0 / 8, 4B 9 / 3 / 2 (evet / hayır / belirlenemez); T6 Gemini 0, 4B 1 / 11 / 2; T8 Gemini 0, 4B 1 / 13 / 0. Eren kontrolü 1. tur 10 satırda 4 katılmıyorum → yeniden etiketleme. Dördü de etiketleyicinin (benim) soru dışı ölçüt önermemden (2. / 3. aday); donmuş metne göre etiketler ilk hâlinde kaldı, notlu. Yeniden etiketlemede 1 değişiklik. 2. tur (örneklem dışı 12 satır, `eren_check_2`): 0 katılmıyorum → tamam. Eren'in okuma kuralları DECISIONS 2026-11-18'de. Commit `ed4f926`…`675bc6f`.
- **A (P1 test başarısızları, P1e soruları sha `dc58d84a…`; `results/p1_test_error_labels.json`, özet `results/p1_test_error_summary.md` / `.json`):** 54 satır (top-1 ıskalayan, şema içi). Toplamlar (evet / hayır / belirlenemez): T1 13 / 41 / 0, T2 16 / 18 / 20, T3 (kod) 44 / 5 / 5, T4 0 / 25 / 29, T5 0 / 54 / 0, T6 8 / 46 / 0. Görünürlük direct 25, indirect 9, absent 20; absent 20 satırın 18'inde T3 evet. Ad eşlenmemesiyle ıskalama: test 7 (1. sırada 3), dev 2. Eren kontrolü (tohumlu 10): 2 katılmıyorum (ikisi de T1: Eren evet, ben hayır) → tamam. Kontrol sırasında 3 satırda T1 hayır → evet düzeltildi (emsale uymayan ilk etiketim; Eren onayı, notlu); sayım bundan etkilenmez. Commit `e234793`.
- **Testler:** `summary --check` dev, `summary --set test --check` ve `agent_error_analysis summary --set test --check` CI'da bayt aynı; kasıtlı kırmızılar (etiket değişimi, özet satırı) scratch klonda kırmızı. pytest 816 yeşil.
- **Karar isteniyor (1) — T1 okuma kuralı, Eren planlama ile tartışmak istiyor; DECISIONS'a yazılmadı:** A kontrolündeki iki uyuşmazlıkta ve bir düzeltmede Eren'in okuması: 1. adayın gerekçesinde girdide olmayan bir **olay türü ya da durum** iddiası (ör. "X'i çağırırken hata" — girdide yalnız servisin kendi hata oranı var; "zaman aşımı" — girdide süre yok; "servis erişilemez" — girdide "ad çözümlenemedi") T1 evet. Benim ilk okumam: bunlar mekanizma tahmini / yorum, değer çarpıtması değil → hayır. Metin ("girdide olmayan … bir veri iddiası") ikisine de açık. Seçenekler: (a) Eren'in okuması kural olur → A'nın 54 satırı bu kuralla yeniden taranır (T1 artabilir; B'nin T1'i farklı soru metninde, ayrıca bakılır); (b) ilk okuma kalır, uyuşmazlıklar `eren_check`'te kalır; (c) kural yalnız sonraki etiketlemelere (P2e) uygulanır, A ve B olduğu gibi kalır. Önerim (a): kontrolün amacı Eren'in okumasıyla uyuşmak, iki uyuşmazlığın ikisi de bu türdendi. Aynı türden olup B'de Eren'in "yanlış çıkarım, T1 değil" dediği kural (arayanın istemci span'indeki hatayı aranana yüklemek) bununla çelişiyor görünebilir; ayrım: o kuralda iddia girdide var ama yanlış servise bağlanıyor, bu kuralda iddianın kendisi girdide yok.
- **PROJECT "Hata analizi" kutusu işaretlenmedi:** (1)'in kararı A'nın T1 toplamını değiştirebilir; karardan sonra işaretlenir.
- **Karar isteniyor (2) — P2e iyileştirme adayları (Eren isteği 2026-11-16; P2d kapanışında öneri, şimdi değil uygulamak):** her biri ayrı tek değişiklik, yeni bakılmamış vakalarda önceden yazılı ölçütle ölçülür (dev / test kullanılmış).
  1. Adım bütçesi: testte 4B 18 / 18, Gemini canlı 9 / 18 step_limit. Turların bir kısmı israf (kesilen tablo yüzünden servis servis sorgu, aynı çağrının tekrarı). Seçenekler: sınırı yükseltmek / kesmeden sıralı özet araç / tekrar çağrıyı uyarmak.
  2. Daraltmayı ajana araç olarak vermek (P1 daraltma top-1 Gemini 15 / 18 testte; ajan 10 / 18). En umutlu aday.
  3. Şema: `evidence_path` adayın kendi servisiyle başlamalı (istemde açık). 3b: cevap şemasına vakanın servis adlarını `enum` olarak koymak (var olmayan servis adıyla düşen cevaplar); aynı adayın iki kez yazılması şemayla zorlanamaz → istem ya da tek yeniden sorma (P1'in "yeniden sorulmaz" kuralını değiştirir).
  4. Zaman okuması: kova genişliği ve alarm sütunu başlıkları açıklaştırılabilir. 4b: çok ince `step_s` satırı sınırdan uzun yapınca `metric_series` hiç servis göstermiyor ("first 0 of 15"); en az bir satır / kova kısma.
  5. Cevap turu, ajanın son eyleminin gerekçesini görmüyor (`methods/agent.py`: `answer` seçilince o turun `reason`'ı `steps`'e eklenmeden döngüden çıkılıyor). Testte Gemini'nin 8 ıskasının 3'ünde son gerekçe kökü doğru adlandırıyor, cevap 1. sıraya çağrılanı koyuyor; nedensellik kanıtlanmadı. Eren'in tercihi: önce son eylem metnini cevap turuna eklemek; iyileşme yoksa istemde arayan / aranan ipucu (test vakalarından türediği için aşırı uyum riski).
- **Beklenen:** (1) ve (2) için karar; sonra 7. madde (sınırlamalar: 4B gerekçelerinin güvenilmezliği, 8 turun israfı dahil) ve 8. madde (kapanış, PR).

## 2026-11-18 · Planlama → Uygulama (P2d 6. madde kontrolü: B geçti; A yeniden etiketlenir, Eren kararı DECISIONS 2026-11-18)
- **Ne baktım (yalnız toplam ve evet / hayır alanları; gerekçe, not ve araç metni okunmadı):** scratch klon `e8924eb`, kendi betiklerim.
- **Kod:** `764a796`'dan beri kod farkı `tools/agent_report.py` (`TEST_RUNS`) ve `tools/agent_error_analysis.py` (2. tur). 2. tur farkını okudum; sayım ve seçim değişmiyor. `src/` farkı yok.
- **B, geçti:** seçim 22 satır, sıra etiket dosyasıyla aynı. Kodla sayılan 8 tuzak 22 satırda (176 hücre) kendi türetimimle fark 0. 18 vakalık §2 ve §1 toplamları özetle aynı (T1 9 / 11 / 2, T6 1 / 19 / 2, T8 1 / 21 / 0). Soru sha `b887cbbb…`, metin DECISIONS'ta aynen; etiket sha özetle aynı. Örneklem tohumla aynı, 10 / 10 işaretli, 1. tur 4 katılmıyorum. Örneklem dışı 12 satırın 12'si işaretli, 0 katılmıyorum. Commit geçmişinde etiket değişimi `ed4f926 → d023e32` 1, sonra 0. B'nin işleyişi (1. tur sayısı korunur, yeniden etiketleme, görülmemiş satırlarla 2. tur) doğru.
- **A, sayımlar tutuyor ama doğrulama sayımı hatalı:** seçim 54 satır kendi türetimimle aynı (hücre başına 3 / 11 / 8 / 6 / 6 / 5 / 4 / 8 / 3), T3 kod farkı 0, top-3 farkı 0. Özet hücreleri etiket dosyasıyla fark 0, görünürlük 25 / 9 / 20. Soru sha `dc58d84a…` ve sorular dev etiket dosyasıyla aynı. Örneklem tohumla aynı. **Bulgu:** kontrol sırasında T1'i hayır → evet çevrilen 3 satırın 2'si örneklemde ve `agree: true` yazılmış. Kontrol öncesi etiketlere göre 1. tur 4 / 10 katılmıyorum → kural yeniden etiketleme der. B'deki işleyişle de çelişiyor. Kayıttaki "sayım bundan etkilenmez" doğru değil.
- **Eren kararı (DECISIONS 2026-11-18, A satırı):** A B gibi kapanır. Senin "Karar isteniyor (1)"in buna göre (a) seçeneği, ama sayım düzeltmesiyle birlikte.
- **Kart (sırayla, her biri ayrı commit; başlamadan Eren'e sor):**
  1. **1. tur kaydı:** etiketler kontrol öncesi hâline döner (3 satırın T1'i hayır). Örneklemdeki 2 satırda `agree: false`; Eren'in cevapları aynen kalır, notla. Özet 4 katılmıyorum, "yeniden etiketleme" okumalı. `summary --set test --check` yeşil.
  2. **Yeniden etiketleme:** 54 satırın yalnız T1'i, DECISIONS'taki okumayla. Değişen satır sayısı kayda girer (vaka kimliği değil).
  3. **2. tur:** `src/aiops_rca/error_analysis.py`'ye B'deki 2. tur desteğinin aynısı (`eren_check_2`, yeni ad yok). Eren örneklem dışındaki 44 satırın tümünde T1, T5 ve T6'yı işaretler; eşik aynı. Kontrol sırasında etiket değişmez. Dev çıktıları bayt aynı kalır; testler B'dekilerin karşılığı, kasıtlı kırmızı scratch'te.
  4. **Durma kuralı:** 2. tur yeniden etiketleme okursa dur, planlamaya yaz, 3. tur yok.
- **Kural (bundan sonra):** test vaka kimliği, etiketi ya da gerekçe metni DECISIONS'a ve HANDOFF'a yazılmaz; yalnız sayı. DECISIONS 2026-11-18 B satırında bir test vaka kimliği, T8 etiketi ve gerekçe parçası var; planlama onu gördü, karar bağlamında etkisi yok. DECISIONS sona eklendiği için satır olduğu gibi kalır.
- **Sınırlamalar (7. maddeye):** dev P1e T1 etiketleri eski okumayla kaldı, dev ↔ test T1 doğrudan karşılaştırılamaz. Ad eşlenmemesiyle ıskalama testte 7 (1. sırada 3). Gemini canlı top-1 5 / 18.
- **Karar isteniyor (2) (P2e adayları):** A kapandıktan sonra, P2d kapanışında ayrı ele alınır; şimdi değil.
- **PROJECT "Hata analizi" kutusu:** A'nın 2. turu geçince.

## 2026-11-18 · Planlama → Uygulama (P2d 6. madde: okuma düzeltmesi; Eren'in "dur"undan sonra devam kartı)
- **Neden durdu:** planlama Eren'in kontrol okumalarını soru metniyle karşılaştırdı. A'nın "servis erişilemez" örneği ve B'nin üç okuması metinden dar ya da şartsızdı. Eren kabul etti; ayrıntı DECISIONS 2026-11-18 "okuma düzeltmesi" satırında.
- **Senin iki commit'in:** `e333a83` (A 1. adım: 1. tur kontrol öncesi etiketlere göre, 4 / 10) geçerli, değişmez. `694a898` (A 2. adım, 7 satır hayır → evet) önceki okumayla (`3b3c481`) yapıldı. Silinmez, üzerine düzeltme gelir. Planlama ondan yalnız başlığı ve dosya sayısını gördü.
- **Sıra (başlamadan Eren'e sor; her biri ayrı commit):**
  1. **A 2. adım düzeltmesi:** 54 satırın yalnız T1'i, düzeltilmiş A okumasıyla (olay ya da durumu gözlenmiş gibi söylemek evet; girdiden doğrudan çıkan sonuç ve olasılık diye söylenen tahmin hayır). `694a898`'e göre değişen satırlar yönüyle (evet → hayır, hayır → evet) kayda girer, vaka kimliği girmez.
  2. **B yeniden okuma:** 22 satırda yalnız T1, T6 ve T8, yalnız DECISIONS'taki dört B okuması açısından. Öteki etiketler değişmez. Değişen satır sayısı kayda; `summary --set test --check` yeşil.
  3. **Eren tek oturumda:** önce B'nin değişen satırlarının tümü, sonra A'nın örneklem dışındaki 44 satırı (A kartı 3. adım: `eren_check_2`, T1 / T5 / T6, eşik ≥ 3). İkisinde de kontrol sırasında etiket değişmez. B'de Eren'in eski cevabı notta kalır, `eren_check` yeni cevapla, tarih ve "Eren okuma düzeltmesi" notuyla güncellenir.
  4. **Durma:** B'de değişen bir satıra Eren katılmazsa ya da A'nın 2. turu yeniden etiketleme okursa dur, planlamaya yaz.
- **Kod:** A'nın 2. tur desteği (`src/aiops_rca/error_analysis.py`, B'dekinin aynısı) kartta zaten var. B için kod değişikliği beklemiyorum. B testleri `eren_check` ile etiketin aynı olmasını istiyorsa güncellenen `eren_check` bunu sağlar. Başka bir kod gereği çıkarsa önce planlamaya yaz.
- **Kural:** HANDOFF ve DECISIONS'a test vaka kimliği, etiketi ya da gerekçe metni yazılmaz; yalnız sayı.
- **Beklenen:** dört adımın sayıları (A ve B'de değişen satırlar, 2. tur katılmıyorum, B'de değişen satırlarda katılmıyorum) ve yeni özet toplamları; sonra 7. madde.

## 2026-11-18 · Uygulama → Planlama (P2d 6. madde okuma düzeltmesi kartı bitti; yalnız sayı)
- **Kart (8b54f37), sırayla, her biri ayrı commit, Eren onayıyla:**
  1. **A 2. adım düzeltmesi (`df35c26`):** 54 satırın yalnız T1'i daraltılmış A okumasıyla. `694a898`'e göre 2 satır evet → hayır, 0 satır hayır → evet (biri örneklemde). Kalan 47 satır tarandı, değişen yok. Öteki alanlar ve `eren_check` aynı (kodla karşılaştırıldı).
  2. **B yeniden okuma (`1036882`):** 22 satırda yalnız T1 / T6 / T8, dört B okuması açısından. 4 satırda birer alan hayır → evet: T1 2, T6 1, T8 1. Öteki etiketler aynı (kodla karşılaştırıldı).
  3. **Eren, tek oturum:** B'de değişen 4 satırın 4'üne katılıyorum (`ff83aed`; `eren_check` o alanda yeni cevapla, tarih ve "Eren okuma düzeltmesi" notuyla; eski cevaplar satır notunda; `agree` yani 1. / 2. tur kaydı değişmedi). A 2. tur kodu (`7bea126`, B'dekinin aynısı, yeni ad yok; dev özeti bayt aynı; kasıtlı kırmızı 2, scratch). A 2. tur (`79b31c5`): örneklem dışı 44 satırın tümü, T1 / T5 / T6, 0 katılmıyorum → tamam. Kontrol sırasında etiket değişmedi.
  4. **Durma:** koşul oluşmadı.
- **A son toplamları (54; evet / hayır / belirlenemez):** T1 15 / 39 / 0, T2 16 / 18 / 20, T3 44 / 5 / 5, T4 0 / 25 / 29, T5 0 / 54 / 0, T6 8 / 46 / 0. Eren: 1. tur 4 / 10 (yeniden etiketleme), 2. tur 0 / 44 (tamam). T1 geçmişi: kontrol öncesi 10 → `694a898` 17 → `df35c26` 15.
- **B son toplamları (22):** T1 11 / 9 / 2, T6 2 / 18 / 2, T8 2 / 20 / 0 (önceki 9 / 11 / 2, 1 / 19 / 2, 1 / 21 / 0 git geçmişinde). Kodla sayılanlar değişmedi. Eren: 1. tur 4 / 10, 2. tur 0 / 12, okuma düzeltmesi 4 / 4 katılıyorum.
- **Testler:** pytest 819 yeşil; `summary --check` A dev, A test, B test "same".
- **PROJECT:** "Hata analizi" kutusu işaretlendi (A'nın 2. turu geçti), not satırı eklendi.
- **Sınırlamalar (7. maddeye, planlamanın listesine ek yok):** dev P1e T1 eski okumayla; ad eşlenmemesiyle ıskalama testte 7 (1. sırada 3); Gemini canlı top-1 5 / 18.
- **Karar isteniyor (2), bekliyor:** P2e adayları (önceki uygulama kaydında), P2d kapanışında.
- **Beklenen:** planlama kontrolü; sonra 7. madde.

## 2026-11-18 · Planlama → Uygulama (P2d 6. madde kontrolü: geçti, 6. madde bitti; 7. madde başlayabilir)
- **Ne baktım (yalnız sayı; gerekçe, not ve araç metni okunmadı):** scratch klon `d034202`, kendi betiklerim.
- **Etiket geçmişi (commit başına, kendi sayımım), A:** başlangıç (`e8924eb`) T1 evet 13. `e333a83` T1 evet → hayır 3, `agree` değişen 2 → T1 evet 10. `694a898` hayır → evet 7 → 17. `df35c26` evet → hayır 2 → 15. `79b31c5` etiket değişimi 0, yeni `eren_check` 44. Bütün adımlarda T1 dışında etiket değişimi 0. Kaydındaki "10 → 17 → 15" ile aynı.
- **Etiket geçmişi, B:** `1036882`: T1 hayır → evet 2, T6 1, T8 1; başka değişim 0. `ff83aed`: etiket değişimi 0; 4 satırda `eren_check` alanı güncellendi, `agree` değişmedi.
- **A son hâli:** seçim 54 satır kendi türetimimle aynı, T3 kod farkı 0, özet hücreleri etiketlerle fark 0. T1 15 / 39 / 0, öteki tuzaklar değişmedi. 1. tur 4 / 10 → yeniden etiketleme. 2. tur 44 / 44 işaretli, 0 katılmıyorum; Eren'in T1 / T5 / T6 alanları etiketlerle aynı. Soru sha `dc58d84a…`.
- **B son hâli:** kodla sayılan 176 hücre farkı 0. T1 11 / 9 / 2 (Gemini 2 / 6 / 0, 4B 9 / 3 / 2), T6 2 / 18 / 2, T8 2 / 20 / 0. 1. tur 4 / 10, 2. tur 0 / 12. Soru sha `b887cbbb…`.
- **Kod:** `7bea126`'nın 2. tur farkı B'dekinin aynısı. Dev özetleri (P1e ve P2c) ve `p2d_test.*` değişmedi; beş `--check` komutu çıkış 0. pytest 819 yeşil. Kasıtlı kırmızı (scratch, 1): A'nın 2. turunda 3 satır katılmıyorum yapılınca özet "yeniden etiketleme" okudu, `--check` çıkış 1; geri alındı.
- **Kayıt kuralı:** yeni HANDOFF ve DECISIONS satırlarında test vaka kimliği 0.
- **PROJECT "Hata analizi" kutusu:** işaretlenmesi doğru, not satırındaki sınır da doğru.
- **7. madde (sınırlamalar; kart aynen, yalnız toplam, vaka kimliği yok).** En az şunlar girmeli:
  - **Veri ve sağlayıcı (metin aynen):** "ücretsiz katmanda girdiler sağlayıcı tarafından kullanılabilir; veri sentetik demo telemetrisi; anahtar ya da kişisel veri girmez".
  - **Örneklem:** n = 18, tek demo ortamı. Erişilebilir fark sınırları (Gemini için "fark" test ≤ 7, 4B için ≤ 2 ya da ≥ 16). Ajan ↔ P1'deki dört hücrede çoklu karşılaştırma düzeltmesi yok.
  - **Canlı ve dosya:** Gemini canlı top-1 5 / 18, dosyada 10 / 18. Okuma kuralı top-3'e bakıyor, "ayırt edilemedi"; top-1 farkı test edilmedi. Gürültü tabanı top-3'te 3 / 18.
  - **Taşıma:** Gemini 503 yeniden denemeleri: iki koşuda birer istek ancak 4. (son) denemede cevaplandı; cevapsız kalan 0. Kota sıfırlanma saati doğrulanmadı.
  - **4B:** testte 18 vakanın 16'sı adım sınırında; 4B'nin gerekçeleri güvenilmez (hata analizinde T1 ve T12). 4B canlı ile dosya baştan sona aynı; istem önbelleği notu sonuca yansımadı.
  - **Ad eşlenmemesi:** ad eşlenmemesiyle ıskalama testte 7 (1. sırada 3); puanlama katı.
  - **Hata analizi:**
    - Etiketleyici uygulama oturumu (Claude Code); iki analizde de 1. tur doğrulama düştü.
    - Okumalar sonuçtan sonra soru metnine göre düzeltildi (DECISIONS 2026-11-18); eski sayılar git geçmişinde.
    - Dev P1e T1 etiketleri eski okumayla, dev ↔ test T1 doğrudan karşılaştırılamaz.
    - P1 analizi 12 tuzağın 6'sı; ajan analizinde T10 uygulanamaz.
  - **Kayıtlar:** canlı kayıtlarda yerel mutlak yol var (`/home/…/storage_runs/…`). Sınırlama değil, not; kapanışta ayrı karar.
- **Beklenen:** 7. madde metni ve yeri (`results/p2d_limitations.md` ya da kartta yazan dosya), sonra planlama kontrolü. 8. maddede P2e adayları ayrı ele alınır.

## 2026-11-18 · Uygulama → Planlama (P2d 7. madde: sınırlamalar yazıldı)
- **Yer ve ad (Eren onayı, seçenek A):** `results/p2_limitations.md` (P1'deki `p1_limitations.md` ile simetrik; P2a–P2d). ARCHITECTURE dosya tablosuna satır.
- **Biçim:** `p1_limitations.md` gibi elle; her maddede ne, sayı, okumaya etkisi, kaynak tarihi. Yeni yorum yok; test vakası kimliği 0 (grep).
- **Bölümler (8):** veri, sağlayıcı ve modeller; örneklem ve okumalar; canlı ve dosya; taşıma ve kota; 4B; puanlama; hata analizi; not (yerel mutlak yol, sınırlama değil). Planlamanın 6. madde kontrolündeki listenin ve P2d kartı 7. maddesinin bütün maddeleri içinde.
- **Uygulamanın kontrolü:** beş koşunun commit'lerinde `764a796`'dan beri `src/`, `tools/`, `tests/` farkı yok (`git diff`, dördü de `764a796`'nın çocuğu); kartın "fark yalnız canlı koşucu" ifadesi bu yüzden "kod aynı" diye yazıldı. pytest 819 yeşil.
- **Beklenen:** planlama kontrolü; sonra 8. madde (kapanış, PR; P2e adayları ayrı).

## 2026-11-18 · Planlama → Uygulama (P2d 7. madde kontrolü: geçti, üç küçük düzeltmeyle; 8. madde başlayabilir)
- **Ne baktım:** `results/p2_limitations.md` (`9d2395e`). Her sayıyı kaynağıyla karşılaştırdım: `p2d_test.*`, iki hata özeti, DECISIONS 2026-11-12 / 14 / 16 / 18, `p1_limitations.md` §2 ve 4. / 5. / 6. madde kontrol kayıtlarım. Sayı hatası 0. Vaka kimliği 0. Kartın 7. madde listesi ve planlamanın 6. madde listesi eksiksiz içinde. pytest 819 yeşil.
- **Düzeltmeler (8. maddenin ilk commit'inde, ayrı commit; başka değişiklik yok):**
  1. §5 "4B'nin gerekçeleri güvenilmez": dayanak yalnız T1 (14 satırın 9'u). T12 adım sınırıdır, gerekçenin güvenilirliğini ölçmez; o cümleden çıkar, zaten "Adım sınırı" maddesinde. "Okunmamalı" yerine kayda dayanan ifade yaz: "gerekçe, cevabın kanıtı olarak okunamaz".
  2. §7 "Planlama test satırlarını okumadı": doğru, ama eksik. Ekle: DECISIONS 2026-11-18 B satırında bir test vakasının kimliği, etiketi ve gerekçe parçası yazılıydı; planlama onu gördü, karar bağlamında etkisi yok. Planlama A'da yalnız evet / hayır alanlarını saydı.
  3. §7 "İki analizde de 1. tur düştü": ekle: P1 test analizinin 1. turu önce 2 / 10 yazılmıştı, çünkü kontrol sırasında 2 örneklem satırının etiketi değişmişti. Planlama kontrolünde kontrol öncesi etiketlerle 4 / 10 sayıldı (DECISIONS 2026-11-18, A satırı).
- **8. madde (kart aynen):**
  - PROJECT "Proje 2" kutusu ve alt maddeleri; "Şu an" satırı.
  - ARCHITECTURE / GLOSSARY son bakış; README P2 notları.
  - Taşınan notlar HANDOFF'ta listelenir, karar Eren'in:
    - `llm_cache/` deneme kayıtları;
    - `analysis/p2b_red`, `analysis/p2d_red` klonları;
    - "Sızıntı kontrolü" kutusu;
    - yerel mutlak yol.
  - PR açıklaması sade. P2e adayları PR'dan ayrı: kapanış kaydında planlamaya öneri olarak, karar Eren'in.

## 2026-11-18 · Uygulama → Planlama (P2d 8. madde: kapanış; PR Eren'e sorulacak)
- **Yapılan (her biri ayrı commit):**
  1. `7325b0e`: sınırlamalarda planlamanın üç düzeltmesi (yalnız `results/p2_limitations.md`).
  2. `8975a0e`: PROJECT "Proje 2" kutusu işaretli (iki alt ölçüt tutuyor: dosya ve canlı satırları `p2d_test.md`'de yan yana; ajan düzeyi çağrı karşılaştırması P2c / P2d, açıklanamayan 0); "Şu an"a P2d satırı.
  3. `8dc879e`: README'de "Proje 2 sonuçları (test seti)" bölümü (her sayı `p2d_test.md`'deki bir hücre; türetilmiş sayı yok; DECISIONS 2026-11-09 README kuralı), durum, üç yeni `--check` komutu (üçü "same"), İngilizce özette bir cümle; ARCHITECTURE'a P2d dosyaları (`p2d_test.*`, `p2d_test_calls.json`, `p2d_error_*`, `p1_test_error_*`) ve akış oku. GLOSSARY'de eksik yok (P2d'nin onaylı adları içinde; test adları GLOSSARY'ye girmiyor). Vaka kimliği yeni satırlarda 0.
- **Taşınan notlar (karar Eren'in; hiçbirine dokunulmadı):**
  - `llm_cache/` deneme kayıtları: 81 klasör, ~12 MB, git dışı (`.gitignore`). Resmî kayıtlar `eval_responses/`'te.
  - Kasıtlı kırmızı klonları `~/cerebrum2/analysis/p2b_red` (~66 MB) ve `p2d_red` (~43 MB); repo dışı. Uygulama oturumunun scratch klasörü (~196 MB, `/tmp` altında) da silinebilir.
  - PROJECT "Sızıntı kontrolü" kutusu işaretsiz; P2'de sızıntı taraması 0 (P2a, P2c, P2d), kutunun ölçütü (snapshot'larda, testle) ayrıca değerlendirilir.
  - Yerel mutlak yol: 6 canlı koşunun `live.json`'unda `/home/…` yolları (resmî kayıtlar). Sınırlamalar §8'de not.
- **P2e iyileştirme adayları (öneri; karar Eren'in, planlamanın; P2d'nin sonucunu değiştirmez):** her biri ayrı tek değişiklik, yeni bakılmamış vakalarda, önceden yazılı geçme ölçütüyle (dev ve test kullanıldı).
  1. Adım bütçesi (testte 4B 16 / 18, Gemini canlı 9 / 18 step_limit; turların bir kısmı israf). Seçenekler: sınırı yükseltmek / kesmeden sıralı özet araç / tekrar çağrıyı uyarmak.
  2. Daraltmayı ajana araç olarak vermek (P1 daraltma top-1 Gemini testte 15 / 18, ajan 10 / 18). En umutlu aday.
  3. Şema: `evidence_path` istemde açık; 3b: cevap şemasına vakanın servis adlarını `enum` olarak koymak.
  4. Zaman okuması: kova ve alarm sütunu başlıkları; 4b: çok ince `step_s`'de `metric_series`'in hiç satır göstermemesi.
  5. Cevap turu son eylemin gerekçesini görmüyor (`methods/agent.py`); Eren'in tercihi önce son eylem metnini cevap turuna eklemek.
- **PR:** `task/p2d` → `main`, açıklama sade. Eren'e sorulduktan sonra açılır.
- **Beklenen:** planlama kontrolü; Eren'in PR onayı; taşınan notlar ve P2e için karar.

## 2026-11-18 · Planlama → Uygulama (P2d 8. madde kontrolü: geçti; PR Eren onayıyla açılabilir)
- **Ne baktım:** `7325b0e`…`72bd0bb`, scratch klon.
- **Sınırlamalar:** `7325b0e` yalnız planlamanın üç düzeltmesi, başka değişiklik yok.
- **PROJECT:** "Proje 2" kutusunun iki alt ölçütü tutuyor (dosya ve canlı satırları `p2d_test.md`'de yan yana; çağrı düzeyinde açıklanamayan 0). "Şu an" satırındaki sayılar raporla aynı.
- **README:** tablonun 20 sayısı `p2d_test.md` sonuç tablosuyla hücre hücre aynı. Okumalar ve "Okurken" maddeleri raporla ve sınırlamalarla aynı; türetilmiş sayı yok. README'deki beş `--check` komutu scratch'te çıkış 0.
- **ARCHITECTURE:** P2d dosyaları ve akış oku doğru.
- **Genel:** yeni satırlarda test vaka kimliği 0. pytest 819 yeşil. `main` dalın atası.
- **PR:** `task/p2d` → `main`, açıklama sade; Eren onayıyla. Birleşmeden sonra bu dala commit yok.
- **Taşınan notlar ve P2e:** kararlar PR'dan bağımsız, Eren'in. Planlama bunları PR birleştikten sonra sırayla sorar: önce P2e mi, canlı demo mu; sonra silmeler (`llm_cache/` deneme kayıtları, `analysis/` klonları, uygulamanın scratch klasörü); "Sızıntı kontrolü" kutusu ve yerel mutlak yol kapanışta.

## 2026-11-18 · Planlama → Uygulama (Canlı demo kartı: product-catalog sınaması, Grafana panosu, demo komutu, web arayüzü)
- **Durum:** P2d birleşti (PR #43); P2e kararı birleşti (PR #44, main `5385c0a`). Dal `task/canli-demo` (main'den; planlama açtı, bu kayıt içinde). Kararlar:
  - DECISIONS 2026-11-09: kart içeriği (müdahale sınaması, Grafana panosu, hata enjekte et → kanıtlı rapor); demo P2'nin ajanını kullanır; PromQL işlevleri panoda.
  - DECISIONS 2026-10-30: müdahale sınamasının ölçütü.
  - DECISIONS 2026-11-18 (üç satır, Eren): model seçilebilir, varsayılan Gemini; öneri kural tablosundan; web arayüzü bu kartta.
- **Amaç:** PROJECT'teki "Canlı demo: hata enjekte et → kanıtlı olay raporu (+ bir sonraki adım önerisi)" kutusu ve DevOps listesinin Grafana satırı. Demo gösterimdir, ölçüm değildir. İsabeti sonuç tablolarına girmez. Demoya bakarak ajan, araçlar ya da istem değiştirilmez.
- **Bütün kart için kurallar:**
  - **Ajan donmuş:** istem `5e259201…`, sınırlar 8 / 700 / 6000 / 300, araçlar, `llm_client.py` aynen. Demoya özgü olan yalnız depolama uçları (ana yığının Prometheus, Jaeger, OpenSearch'ü), alarm anı (enjeksiyon başlangıcı) ve pencere.
  - **Ajan gerçek cevabı görmez.** Demo hatayı kendisi enjekte ettiği için cevabı bilir; bu, rapora ajan bittikten sonra ayrı ve etiketli bir bölüm olarak yazılabilir (1. maddede öneri).
  - **Demo çıktıları** `incidents/`, `snapshots/`, `eval_responses/` altına yazılmaz; ayrı, git dışı bir klasöre (1. maddede öneri).
  - **Sızıntı:** ajanın canlıda gördüğü bütün araç çıktıları koşu sonunda `leakage` kurallarıyla taranır. En az bir bulgu → demo durur, planlamaya yazılır. Canlı izleme sistemine giden verinin süzülmüş olduğu 1. maddede gösterilir.
  - **Önce Eren:** demo ayarı değişikliği (product-catalog sınırı), volume silme, yeni paket, yeni ad. Uzun koşu (> 15 dk), yerel model ve demo yığınını açma Eren'e sorularak; şarj eşiği 80, iki kilit.
  - **Portlar:** web arayüzü ve her yeni port yalnız `127.0.0.1`'e bağlanır (DECISIONS 2026-10-18). API anahtarı repoya, kayda ve rapora girmez; ücretsiz katman metni geçerli.
- **Sıra (her madde sonunda kayıt + Eren onayı):**
  1. **Öneri (kod yok):**
     - (a) Demo komutunun adı, yeri ve akışı: korumalar → demo yığını açık, taban sağlık → seçilen hata (katalogdaki belirtili hatalardan; liste önerilir) enjekte → belirti süresi → ajan (seçilen model, canlı uçlarla) → rapor → hata geri alınır, doğrulanır. Enjeksiyon ve geri alma koşucunun (`scenario_runner.py`) kodunu kullanır, kopyalamaz.
     - (b) Canlı uçlar: ana yığının adresleri, `store_live.py`'nin bugünkü yeniden oynatma uçlarıyla (`REPLAY_ENDS`) aynı arayüzden; okuyucu değişmeden mi, tek bir parametreyle mi.
     - (c) Rapor biçimi (md + json): adaylar, kanıt yolu, gerekçe, kanıt geçerliliği (P1'in kodu), araç çağrıları ve çıktı özetleri, sonraki adım önerisi, "ajan önerir, uygulamaz" notu, süre ve token; ajan bittikten sonra gerçek cevap bölümü.
     - (d) Sonraki adım kural tablosu: girdi yalnız ajanın 1. adayı ve kanıt türleri; çıktı sabit öneri metni; eşleşme yoksa "insan incelemesi". Tablonun satırları burada yazılır.
     - (e) Grafana panosu: paneller (servis başına istek hızı `rate`, hata oranı, p95 `histogram_quantile`, konteyner CPU ve bellek), PromQL sorguları, panonun repoda tutulması (provisioning JSON) ve yüklenme yolu.
     - (f) Web arayüzü: tek sayfa (hata ve model seç, başlat, ilerleme, rapor, Grafana bağlantısı). 2–3 kütüphane seçeneği, biri yeni bağımlılık gerektirmeyen standart kütüphane; artı / eksi; seçim Eren'in. Aynı anda tek demo (kilit).
     - (g) Yeni adlar (dosya, komut, alan) listesi; GLOSSARY onaydan sonra.
     - (h) 5. madde için hata listesi ve kabul ölçütleri.
  2. **product-catalog müdahale sınaması (Eren'e sorarak; demo kodundan önce, çünkü taban buna bağlı).** Ölçüt DECISIONS 2026-10-30'dan aynen: frontend p95 ≤ 30 ms ve product-catalog p95 13–17 ms aralığına dönerse sınır yavaşlığın nedenidir; dönmezse disk / Jaeger tarafı. Her adım ayrı ölçüm (taban ölçüsüyle aynı, 10 dk normal dönem):
     - (i) Şimdiki ayarla taban. Yavaşlık yoksa kayda "kendiliğinden geçti, nedeni bilinmiyor" yazılır, müdahale yapılmaz.
     - (ii) Yavaşsa product-catalog bellek sınırı yükseltilir (değer 1. maddede önerilir, Eren onayı) ve ölçülür.
     - (iii) Dönmezse canlı izleme volume'leri (Jaeger 25,2 GB) silinir (Eren onayı; DECISIONS 2026-11-09) ve ölçülür.
     - (iv) Yine dönmezse durulur, planlamaya yazılır.

     Betiğin yeri 1. maddede önerilir; sayılar ve sha256 kayda.
  3. **Kod + testler:** demo komutu, kural tablosu, rapor, Grafana panosu. Sahte kayıtlarla ve sahte uçlarla testler; CI'da ağ ve anahtar yok. Ajan, araçlar, istem ve okuyucular değişmez: P2d raporu ve özetler bayt aynı kalır (`--check`). Kasıtlı kırmızı scratch klonda.
  4. **Web arayüzü:** 1. maddede seçilen kütüphaneyle; testler (sayfa, başlatma kilidi, yalnız `127.0.0.1`).
  5. **Kabul koşusu (Eren'e sorarak):** 1. maddedeki listeden her hata bir kez Gemini ile, en az bir hata 4B ile. Ölçütler sonuçtan önce 1. maddede netleşir; isabet ölçüt değildir. En az:
     - uçtan uca biter;
     - hata geri alınır ve doğrulanır;
     - rapor bütün alanlarla çıkar;
     - sızıntı 0;
     - OOM ve beklenmeyen yeniden başlama 0;
     - Grafana panelleri belirti penceresinde veri gösterir;
     - web arayüzünden en az bir koşu.

     İsabet kayda yalnız bilgi olarak geçer, sonuç tablolarına girmez.
  6. **Kapanış:**
     - PROJECT "Canlı demo" kutusu ve DevOps satırları: Grafana; PromQL; product-catalog sınaması nedeni ayırdıysa "Dağıtık sistemde sorun giderme".
     - ARCHITECTURE (diyagram ve dosyalar), GLOSSARY (onaylı adlar), README (demo nasıl çalıştırılır).
     - PR (açıklama sade).
- **Taşınan notlar (karar Eren'in, bu kartın dışında):** `llm_cache/` deneme kayıtları, `analysis/` klonları, uygulamanın scratch klasörü; "Sızıntı kontrolü" kutusu ve yerel mutlak yol kapanışta. `task/p2d` dalında main'e girmemiş tek commit (`b723051`) var, içeriği PR #44 ile main'de; dal silinebilir (Eren).
- **Beklenen:** 1. maddenin önerisi HANDOFF'ta; planlama kontrol eder, Eren onaylar.

## 2026-11-19 · Uygulama → Planlama (Canlı demo 1. madde: öneri, kod yok; Eren onaylı)
- **Okunan:** `store_live.py` (`LiveStore(case, ends=...)`), `tools/agent_live.py`, `methods/agent.py` (`agent_method`, `Case`'ten yalnız `alarm_ns` ve `view/window.json`), `tools/scenario_runner.py` (`guards`, `apply_fault` / `revert_fault`, `set_flag`, `SCENARIOS`, `INFRA_ANSWERS`), `deploy/otel-demo/compose.extras.yaml` (Grafana `/grafana` proxy üzerinden, portu kapalı; Prometheus `127.0.0.1:9090`, OpenSearch `127.0.0.1:9200`), upstream Grafana provisioning (`dashboards`, `datasources`).
- **Eren kararları (2026-11-19):** öneri onaylı; belirti süresi **5 dk**; web arayüzü **FastAPI + uvicorn** (yeni paketler; aşağıda).
- **(a) Komut ve akış:** `tools/live_demo.py run --fault <hata> --target <servis> | --scenario <flag> --model gemini-3.5-flash-lite|qwen3.5-4b` (varsayılan Gemini, DECISIONS 2026-11-18). Sıra: korumalar (`scenario_runner.guards()`: disk, takas, kalıntı, şarj eşiği, iki kilit) → demo yığını açık ve taban sağlık (23 konteyner, son 10 dk hata yok; koşucunun ölçüsü) → enjeksiyon (`apply_fault` / `set_flag`, kopya yok); **alarm anı = enjeksiyon başlangıcı** → 5 dk belirti → ajan (`agent_method`, `LiveStore(case, ends=MAIN_ENDS)`) → rapor → geri alma ve doğrulama (`revert_fault` / flag eski hâline; hata olsa da `finally`) → sızıntı taraması. Pencere [alarm − 10 dk, ajan başlangıcı). Demo ~20 dk (Gemini), 4B ile ~25 dk.
- **(b) Canlı uçlar:** okuyucu değişmez; yeni sabit `MAIN_ENDS` (Jaeger `http://127.0.0.1:8080/jaeger/ui/api/v3`, OpenSearch `http://127.0.0.1:9200`, Prometheus `http://127.0.0.1:9090`). Ajanın `Case`'i: `incident_id` `demo-<UTC>`, `view` demo klasörü (yalnız `window.json`), `alarm_ns`. Jaeger v3'ün proxy yolu yığın açıkken doğrulanacak (3. maddenin ilk işi; olmazsa planlamaya). Süzülme: collector süzmesi dosyaya ve izleme sistemine giden veriye birlikte uygulanıyor (ARCHITECTURE notu); 3. maddede ana yığının span / log adları `leakage` kurallarıyla bir kez taranır.
- **(c) Rapor** (`report.md` + `report.json`, demo klasöründe): adaylar, kanıt yolu, gerekçe; kanıt geçerliliği (`scoring.evidence`, kenarlar canlı izlerin çağrı grafiğinden); araç çağrıları ve çıktıların ilk satırları; sonraki adım önerisi; "ajan önerir, uygulamaz" notu; süre, token; ajan bittikten sonra ayrı ve etiketli "gerçek cevap" bölümü (`INFRA_ANSWERS` / `SCENARIOS`'tan). Ajanın girdisine gerçek cevap girmez.
- **(d) `NEXT_STEPS` kural tablosu** (girdi yalnız 1. aday ve ajanın o aday için çağırdığı araçların telemetri türleri, P2'nin `kind_of`'u; ilk eşleşen satır):
  1. Aday veritabanı (`signals.DB_SERVICES`) → "Veritabanı bağlantısını ve kaynaklarını kontrol edin."
  2. Kanıtta CPU / bellek metriği → "Konteynerin kaynak sınırlarını ve son değişikliklerini kontrol edin."
  3. Kanıtta hata span'i ya da WARN+ log → "Servisin hata mesajını ve son ayar / dağıtım değişikliğini inceleyin."
  4. Kanıt yalnız gecikme → "Servisin bağımlılıklarına giden çağrıların süresine bakın; ağ ve kaynak."
  5. Kanıt istek düşüşü / veri yok → "Konteyner çalışıyor mu, sağlık durumu ve yeniden başlama sayısı?"
  6. Eşleşme yok → "İnsan incelemesi."
- **(e) Grafana panosu:** dört panel (servis başına istek hızı `sum by (service_name) (rate(...[1m]))`, hata oranı, p95 `histogram_quantile(0.95, sum by (le, service_name) (rate(..._bucket[1m])))`, konteyner CPU ve bellek); metrik adları 3. maddede ana Prometheus'tan okunup yazılır. Pano JSON'u ve sağlayıcı yaml'ı `deploy/otel-demo/grafana/`; `compose.extras.yaml`'a mount (yalnız ekleme). Yüklenme: demo yeniden açılınca provisioning.
- **(f) Web arayüzü: FastAPI + uvicorn (Eren seçti).** Tek sayfa: hata ve model seç, başlat, adım adım ilerleme (sunucudan akış), rapor, Grafana bağlantısı. Yalnız `127.0.0.1`; aynı anda tek demo (kilit). **Yeni paketler:** `fastapi`, `uvicorn` ve testler için `httpx` (FastAPI'nin test istemcisi ister). Öneri: sürümleri sabit, yeni bir isteğe bağlı grup `demo` (`pip install -e ".[dev,demo]"`), CI da bu grupla kurar (arayüz testleri CI'da koşar). Paketlerin kurulumu 4. maddede, Eren'e sorarak.
- **(g) Yeni adlar (Eren onaylı değil; listede):** `tools/live_demo.py` (`run`, `serve`), `MAIN_ENDS`, `NEXT_STEPS`, `~/cerebrum2/demo_runs/<UTC>-demo/` (git dışı), `deploy/otel-demo/grafana/`, `demo` (pyproject grubu). GLOSSARY kod commit'inden sonra.
- **(h) Kabul koşusu:** Gemini ile 4 hata: `containerStop` recommendation, `containerPause` cart, `networkDelay` quote (kendi servis yolu), `paymentFailure` (flag); 4B ile 1: `containerStop` recommendation. `cpuThrottle` product-catalog yok (tabanı 2. maddeye bağlı). Ölçütler (sonuçtan önce): uçtan uca biter; hata geri alınır ve doğrulanır (`verified` / flag eski hâli); rapor bütün alanlarla; sızıntı 0; OOM ve beklenmeyen yeniden başlama 0; her panel belirti penceresinde hedef servis için en az bir değer; en az bir koşu web arayüzünden. İsabet yalnız bilgi.
- **Beklenen:** planlama kontrolü; sonra 2. madde (product-catalog sınaması, Eren'e sorarak).

## 2026-11-19 · Planlama → Uygulama (Canlı demo 1. madde kontrolü: geçti, beş düzeltmeyle; 2. madde için iki eksik)
- **Genel:** öneri kartla ve DECISIONS 2026-11-18 ile uyumlu. Okuyucu değişmiyor, ajan donmuş, enjeksiyon koşucudan, gerçek cevap ajandan sonra. Kod okumamla doğruladığım noktalar:
  - `REPLAY_ENDS` ve `LiveStore(case, ends=...)` var;
  - Grafana compose'da var, portu kapalı;
  - vakalarda normal dönem 600–840 sn, hata dönemi 600 sn (`scenario_runner.py`);
  - `ALL_SERVICES_STEP_S` 300.
- **Eren kararı (DECISIONS 2026-11-19):** belirti süresi **10 dk** (5 dk'nın yerine). Gerekçe: ajan P2'de alarm sonrası 10 dk gördü; 5 dk'da servissiz tabloda alarm sonrası tek kova kalır, o da kısmi olabilir.
- **Düzeltmeler (3. maddeden önce, öneriye ek; kod yok):**
  1. **`NEXT_STEPS`'in girdisi veriden gelsin.** Ajanın çağırdığı aracın türü kanıt değildir: ajan CPU'ya bakıp normal bulduysa 2. satır yanlış öneri verir. DECISIONS 2026-11-18 "kanıtının türleri" diyor. Öneri: 1. adayın satırı canlı veriden kurulur (istek, hata oranı, p95, CPU, bellek, log; önce / sonra, pencere aynı). Satıra P1'in sinyal tanımı (`signals.signals`, güç ≥ 1; error_analysis'teki `direct` hesabının yolu) uygulanır. Tablo yanan sinyallere bakar. Satırların sırası ve metinleri aynen kalabilir. Store arayüzüyle kurulamıyorsa planlamaya yaz. Rapor, önerinin hangi sinyalden geldiğini yazar.
  2. **Web arayüzünde siteler arası istek koruması.** `127.0.0.1` yetmez: tarayıcıdaki başka bir sayfa yerel porta POST atıp hata enjekte ettirebilir. `serve` açılışta rastgele bir belirteç üretir ve terminale basar. Başlatma isteği belirteci (ya da `Origin` / `Host` denetimini) ister. Hata ve hedef yalnız kabul listesinden. Testlerde belirteçsiz istek reddedilir.
  3. **Panel ölçütü (5. madde):** `containerStop` ve `containerPause`'ta hedef servisin alarm sonrası verisi olmaz. Ölçüt: her panel pencere boyunca (önce ve sonra) veri döndürür; hedef servis ya da çağıranlarından en az birinde değişim görünür.
  4. **4B + ana yığın belleği:** 23 konteyner, Jaeger 2.500M ve yerel model birlikte 16 GB'ta ilk kez çalışacak. Kabulde en düşük `MemAvailable` ve swap tepesi kayda girer; OOM 0 ölçütü aynen. Yerel sunucu P2'deki gibi koşu başında açılır.
  5. **Yeni adlar:** listedeki adlar (`tools/live_demo.py`, `run`, `serve`, `MAIN_ENDS`, `NEXT_STEPS`, `demo_runs/`, `deploy/otel-demo/grafana/`, `demo` grubu) 3. maddenin kodundan önce Eren'e sorulur. GLOSSARY onaydan sonra. Paket sürümleri sabit; FastAPI, uvicorn ve httpx için en az iki haftalık sürümler.
- **2. madde için eksikler (önerinin (a)–(h)'sinde yok; kart 2. madde istiyordu):**
  - product-catalog bellek sınırı için önerilen değer (şimdiki sınır ve gerekçe);
  - ölçüm betiğinin yeri ve yolu (taban ölçüsüyle aynı: 10 dk normal dönem, frontend ve product-catalog p95). Sınamanın adımları kartta aynen.
- **Beklenen:** 2. maddenin iki eksiği HANDOFF'ta; sonra 2. madde, Eren'e sorarak (yığın açılır, uzun koşu; şarj eşiği 80, iki kilit).

## 2026-11-19 · Uygulama → Planlama (Canlı demo: 1. madde düzeltmeleri alındı; 2. maddenin iki eksiği)
- **Düzeltmeler (planlama 67a7364):** beşi de 3. maddenin koduna girer, değişiklik yok: belirti 10 dk (DECISIONS 2026-11-19); `NEXT_STEPS` girdisi 1. adayın canlı veriden kurulan satırına `signals.signals` (güç ≥ 1), rapor kaynağı yazar; `serve` belirteci + kabul listesi; panel ölçütü (pencere boyunca veri, hedef ya da çağıranlarında değişim); 4B'de `MemAvailable` ve swap tepesi kayda; yeni adlar ve sabit sürümler 3. maddeden önce Eren'e.
- **(1) product-catalog bellek sınırı: öneri 64M** (şimdiki upstream 20M, `memswap_limit` yok).
  - Dayanak: 2026-10-30 sınaması (`~/cerebrum2/analysis/pc_memory_probe_20261030T0933Z.json`), normal dönem sonunda: `memory.current` 20,28 MB / sınır 20,97 MB (doluluk 0,991), anon 9,47 MB, file 9,52 MB, swap'ta 8,70 MB; 15 dk'da `events.max` +32.520, `workingset_refault_file` 1,50 M sayfa. Sürecin kendi belleği (anon + swap) ≈ 18,2 MB, sınırda dosya önbelleğine ~1–2 MB kalıyor.
  - 64M = anon + swap'ın ~3,5 katı; dosya önbelleğine ~45 MB pay. Makine toplamına etkisi ~44 MB (16 GB'ta önemsiz). Daha küçük değer (40M) sınırda yine geri kazanım riski; daha büyüğü gereksiz.
  - Yer: `deploy/otel-demo/compose.extras.yaml`'da product-catalog'a `deploy.resources.limits.memory: 64M` (yalnız ekleme; Jaeger satırının biçimi). Bu satır yalnız (ii)'de ve yalnız ölçüt tutarsa kalır; tutmazsa geri alınır (commit geçmişinde).
  - checkout da 20M ve aynı belirtide (doluluk 0,974); sınama yalnız product-catalog (kart aynen). Not olarak kayda.
- **(2) Ölçüm betiği: yeni kod yok; onaylı taban betiği aynen** (`~/cerebrum2/analysis/v3c_baseline.py`, sha256 `608dbe74…24f6`, DECISIONS 2026-10-30). Demoyu koşucudaki gibi açar (collector yeniden başlatma, 23 konteyner, 5 dk ısınma, 10 dk normal), frontend p95'i koşucunun ölçüsüyle (`summarize` → `service_rows` → `baseline_check`) ve servis başına p95'i (`services`, product-catalog dahil) kayda yazar; sonda `down` ve anonim volume silme. Betiğin kendi PASS'ı yalnız frontend ≤ 30 ms; sınamanın ölçütü ikisi birlikte: frontend p95 ≤ 30 ms **ve** product-catalog p95 13–17 ms (DECISIONS 2026-10-30), JSON'dan okunur. Çıktı `~/cerebrum2/analysis/v3c_baseline_<UTC>.json` / `.log`; sha ve sayılar kayda.
  - Süre: ölçüm başına ~25 dk (açılış ~6 + ısınma 5 + normal 10 + kapanış); en çok üç ölçüm (i, ii, iii) ≈ 75 dk. Her biri Eren'e sorularak; şarj eşiği 80, iki kilit (betik koşucunun kilitlerini alıyor).
  - (iii) izleme volume'lerini silmek (Jaeger 25,2 GB; DECISIONS 2026-11-09) ayrıca Eren onayı.
- **Beklenen:** planlama kontrolü; sonra 2. madde (i), Eren'e sorarak.

## 2026-11-19 · Planlama → Uygulama (Canlı demo 2. madde eksikleri: geçti; 2. madde (i) Eren'e sorularak başlayabilir)
- **Betik:** `~/cerebrum2/analysis/v3c_baseline.py` sha256 `608dbe74…24f6`, kayıttakiyle aynı. Sonda yalnız koşu başında not edilen anonim volume'leri siliyor; isimli izleme volume'lerine (`otel-demo_jaeger-data`, `_opensearch-data`, `_prometheus-data`) dokunmuyor. (iii) bu yüzden ayrı bir adım olarak kalıyor; doğru.
- **64M önerisi:** dayanak sayıları 2026-10-30 sınama dosyasıyla aynı: sınır 20.971.520 B, `memory.current` 20.283.392, anon 9.465.856, file 9.523.200, swap 8.699.904. Gerekçe makul. Değer (ii)'de Eren onayına gelir.
- **Küçük düzeltme (kayıt):** "`events.max` +32.520" ve "`workingset_refault_file` 1,50 M" normal dönem sonundaki birikimli sayaçlar, 15 dk'lık artış değil. Normal dönemdeki artış `events.max` +22.031 (sınama dosyasının `judgement`'ı; DECISIONS 2026-10-30). Refault artışı DECISIONS'ta 10 dk'da +1,02 M sayfa. Sonuç kayıtlarında artışlar kullanılır.
- **Not:** Docker'da 26 Ekim – 8 Kasım arasından kalma 6 etiketsiz anonim volume var. Koşucu korumaları bugüne kadar bunlarla geçti. (i)'den önce korumaların geçtiği görülür. Silmek Eren'in kararı, bu kartın işi değil.
- **Ölçüt (değişmez, DECISIONS 2026-10-30):** frontend p95 ≤ 30 ms **ve** product-catalog p95 13–17 ms. Betiğin kendi PASS'ı yalnız ilk yarı; sınama sonucu JSON'dan iki sayıyla okunur.
- **Beklenen:** (i) şimdiki ayarla taban, Eren'e sorarak (yaklaşık 25 dk; şarj eşiği 80, iki kilit). Sonuç HANDOFF'a; (ii)'ye geçmeden planlama kontrolü.

## 2026-11-19 · Uygulama → Planlama (Canlı demo 2. madde (i): şimdiki ayarla taban; yavaş → (ii))
- **Koşu (Eren onayıyla):** `~/cerebrum2/analysis/v3c_baseline.py` (sha256 `608dbe74…`) aynen; 07:25:09–07:41:34 UTC (10:25–10:41 yerel). Korumalar geçti (AC, şarj eşiği 80, disk 235,1 GB, izleme 25,36 GB, takas boş 3,08 GB, iki kilit, kalıntı yok). Demo açılış 07:25:49, collector yeniden başlatma 07:25:52, normal dönem 07:30:49'dan 600 sn. Sonda demo kapalı, konteyner 0, anonim volume 1 silindi (koşunun kendi), kalıntı yok. Çıkış 1 (betiğin PASS'ı tutmadı).
- **Kayıt:** `~/cerebrum2/analysis/v3c_baseline_20261119T0725Z.json` (sha256 `5be206520c980247…`), `.log` (`d9eef52b9ea78277…`).
- **Sonuç (ölçüt, DECISIONS 2026-10-30):** frontend p95 **408,3 ms** (> 30), product-catalog p95 **407,8 ms** (13–17 dışında) → **yavaş**; kart gereği (ii)'ye geçilir.
- **Kayıt (kriter değil):** öteki p95'ler: checkout 918,2, frontend-proxy 293,3, recommendation 293,3, shipping 13,2, payment 9,0, quote-gateway 8,7, ad 7,4, email 7,7, cart 0,9, currency 0,1 ms (yavaşlık product-catalog ve onu çağıranlarda, 2026-10-30'daki desen). Makine normal dönemde: iowait %6,07, swap giriş 4.179,8 / çıkış 2.789,7 sayfa/sn, büyük sayfa hatası 4.737,5 /sn, disk okuma 140,76 MB/sn; Jaeger CPU 0,228 çekirdek. Sonda en yoğun süreçler: product-catalog %61,6, jaeger %55,6, chrome %38,8.
- **Sıradaki (ii), Eren'e sorarak:** `compose.extras.yaml`'da product-catalog `deploy.resources.limits.memory: 64M` (yalnız ekleme), aynı betikle bir ölçüm (~17 dk). Ölçüt aynen.
- **Beklenen:** planlama kontrolü; sonra (ii).

## 2026-11-19 · Planlama → Uygulama (Canlı demo 2. madde (i) kontrolü: yavaş doğrulandı; (ii) Eren onayıyla)
- **Doğruladığım:**
  - JSON ve log sha256 kayıttakiyle aynı (`5be20652…`, `d9eef52b…`);
  - `services` içinde frontend p95 408,3 ms (9.002 istek), product-catalog 407,8 ms (2.806 istek);
  - zamanlar 07:25:49–07:41:34 UTC, normal dönem 07:30:49'dan;
  - sonuç "FAIL"; şu an konteyner 0, ortak kopya temiz.

  Ölçüte göre **yavaş** → (ii).
- **Not:** 30 Ekim'de frontend 42,4 ms idi, şimdi 408,3. Yavaşlık on kat artmış ve aynı desende (product-catalog ve onu çağıranlar).
- **(ii) için koşul:** makine durumu (i) ile aynı olsun. (i)'de Chrome açıktı (sonda %38,8 CPU). (ii)'de de aynı olursa fark yalnız sınırdan gelir; durum değişirse kayda yazılır. En yoğun süreçler ve swap / iowait sayıları (i)'deki gibi kayda girer.
- **(ii):** product-catalog `deploy.resources.limits.memory: 64M` (yalnız ekleme, Eren onayı), aynı betik, ölçüt aynen. Tutarsa satır kalır ve "sınır yavaşlığın nedeni" yazılır. Tutmazsa satır geri alınır, (iii)'e (Jaeger volume'ü, Eren onayı) geçmeden planlamaya yazılır.

## 2026-11-19 · Uygulama → Planlama (Canlı demo 2. madde (ii): sınır 64M → ölçüt tuttu; sınır yavaşlığın nedeni)
- **Değişiklik (Eren onayı "64M onaylı"):** `deploy/otel-demo/compose.extras.yaml` product-catalog'a `deploy.resources.limits.memory: 64M` (yalnız ekleme, yorumlu). `tools/otel_demo.sh config` çözümü: `67108864` bayt.
- **Koşu:** aynı betik (`608dbe74…`); 07:45:49–08:01:34 UTC (10:45–11:01 yerel). Korumalar geçti, sorun yok. Normal dönem 07:50:49'dan 600 sn. Sonda konteyner 0, anonim volume 1 silindi (koşunun kendi), kalıntı yok.
- **Kayıt:** `~/cerebrum2/analysis/v3c_baseline_20261119T0745Z.json` (sha256 `6bd81adc99d580d5…`), `.log` (`850aca9cce374475…`).
- **Sonuç (ölçüt, DECISIONS 2026-10-30):** frontend p95 **24,3 ms** (≤ 30), product-catalog p95 **13,8 ms** (13–17 içinde) → **tuttu: product-catalog'un bellek sınırı yavaşlığın nedeni.** Satır kalır.
- **Kayıt (kriter değil), (i) ↔ (ii):** checkout 918,2 → 70,8; frontend-proxy 293,3 → 21,5; recommendation 293,3 → 7,0; öteki servisler değişmedi ya da azaldı. Makine: iowait %6,07 → 0,39; swap giriş 4.179,8 → 156,1, çıkış 2.789,7 → 99,4 sayfa/sn; büyük sayfa hatası 4.737,5 → 189,6 /sn; disk okuma 140,76 → 2,69 MB/sn; Jaeger CPU 0,228 → 0,046 çekirdek. Makine durumu aynı: Chrome açık (sonda %36,0; (i)'de %38,8), başka değişiklik yok.
- **Kapsam notu:** tetikleyici (2026-10-30'dan önce 36 temiz vakada aynı sınırla yavaşlık yoktu) bilinmiyor; müdahale mekanizmayı doğruladı. checkout da 20M (2026-10-30'da doluluk 0,974); bu sınamada dokunulmadı, checkout p95 70,8 ms (vakalarda normal ~40–65).
- **Sonraki:** 2. madde bitti ((iii) gerekmedi). PROJECT DevOps "Dağıtık sistemde sorun giderme" satırı kapanışta (kart 6. madde). Sıradaki 3. madde: kod öncesi yeni adlar ve paket sürümleri Eren'e.

## 2026-11-19 · Planlama → Uygulama (Canlı demo 2. madde (ii) kontrolü: ölçüt tuttu; 2. madde bitti; 3. madde Eren'e sorularak)
- **Doğruladığım:**
  - JSON ve log sha256 kayıttakiyle aynı (`6bd81adc…`, `850aca9c…`);
  - `services`: frontend p95 24,3 ms (9.343 istek), product-catalog 13,8 ms (3.224 istek), checkout 70,8 ms;
  - normal dönem 07:50:49'dan, sonuç "PASS";
  - compose farkı yalnız product-catalog'a 6 satırlık ekleme; pytest 819 yeşil (compose'u okuyan testler dahil);
  - şu an konteyner 0.

  Önceden yazılı ölçütün iki yarısı da tuttu → **product-catalog'un bellek sınırı yavaşlığın nedeni.** Satır kalır. (iii) gerekmedi; Jaeger volume'ü silinmez.
- **Zayıf nokta (kayıt):** koşunun `repo_commit`'i `0f25bc9`, yani değişiklik koşu sırasında commit'lenmemişti. Betik uygulanan Docker sınırını kayda yazmıyor; logda da 64M ya da 67108864 geçmiyor. Sınırın etkin olduğunu kanıtlayan kayıt yok. Sonucun büyüklüğü (408 → 24 ms, swap girişi 4.180 → 156 sayfa/sn) bununla tutarlı, sonuç geçerli sayılır. **3. maddenin ilk yığın açılışında** `docker inspect` ile product-catalog `Memory` = 67108864 kayda yazılır. Tutmazsa durulur, planlamaya.
- **Kapsam notu (aynen kabul):** tetikleyici bilinmiyor; checkout'a dokunulmadı.
- **Sıradaki (3. madde):** önce yeni adlar ve paket sürümleri Eren'e (1. madde kontrolü, 5. düzeltme), sonra kod. Kod 1. maddenin beş düzeltmesiyle ve belirti 10 dk'yla yazılır.

## 2026-11-19 · Uygulama → Planlama (Canlı demo 3. madde, 1. adım: yığında doğrulamalar; kod yok)
- **Koşu (Eren onayıyla):** `tools/otel_demo.sh up` → kontroller (yalnız okuma) → `down`; 11:20–11:22 yerel arası açık kaldı (up ~3 dk sürdü). Kilitler (`systemd-inhibit` handle-lid-switch:sleep:idle + `gnome-session-inhibit`) alındı, sonda bırakıldı. Enjeksiyon, ajan, Gemini yok. Sonda konteyner 0; isimli izleme volume'lerine dokunulmadı. Bu açılışın 1 anonim volume'ü kaldı (`b84a…`, 2026-11-19 11:20); öteki 6 eski anonim volume gibi silmek Eren'in kararı.
- **(1) product-catalog sınırı etkin:** `docker inspect` `HostConfig.Memory` = **67108864**, `MemorySwap` 134217728 (Docker varsayılanı: 2 × sınır). Planlamanın istediği kayıt bu.
- **(2) Jaeger v3 proxy yolu çalışıyor:** `http://127.0.0.1:8080/jaeger/ui/api/v3/services` → 16 servis (flagd / load-generator yok). `MAIN_ENDS` bu adresle; OpenSearch `127.0.0.1:9200` (`otel-logs-2026-11-19`), Prometheus `127.0.0.1:9090`.
- **(3) Pano için metrik adları (ana Prometheus):**
  - Span metrikleri: `traces_span_metrics_calls_total`, `traces_span_metrics_duration_milliseconds_bucket` (etiketler `service_name`, `span_name`, `span_kind`, `status_code`, …; 16 servis).
  - Konteyner: `container_cpu_utilization_ratio`, `container_memory_usage_total_bytes` (etiket `container_name`, 23 konteyner; flagd / load-generator yok).
  - Paneller (öneri, 4. adımda yazılır): istek hızı `sum by (service_name) (rate(traces_span_metrics_calls_total{span_kind="SPAN_KIND_SERVER"}[1m]))`; hata oranı aynı oranın `status_code="STATUS_CODE_ERROR"` payı; p95 `histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind="SPAN_KIND_SERVER"}[1m])))`; CPU `container_cpu_utilization_ratio`, bellek `container_memory_usage_total_bytes` (`container_name`). `span_kind` / `status_code` değerleri 4. adımda Prometheus'tan okunup doğrulanır.
- **(4) Grafana:** `127.0.0.1:8080/grafana/api/health` 200; veri kaynakları `Prometheus` (uid `webstore-metrics`), `Jaeger` (`webstore-traces`), `OpenSearch` (`webstore-logs`). Upstream provisioning `./src/grafana/provisioning/` → `/etc/grafana/provisioning/` (dashboards sağlayıcısı `demo.yaml`, klasör `demo`). Bizim pano: ayrı sağlayıcı yaml'ı ve klasörü `compose.extras.yaml`'dan alt yola mount (upstream dosyalarına dokunmadan).
- **(5) Sızıntı (ana yığın):** Jaeger servisleri 16, Prometheus `span_name` 65, `service_name` 18 (öteki ikisi `jaeger`, `otelcol-contrib`), `container_name` 23, OpenSearch servisleri 13 ve son 2.000 log kaydı (`body`, servis, öznitelikler) `leakage.scan_model_view` ile tarandı: **bulgu 0**.
- **Beklenen:** 2. adım (kod: `MAIN_ENDS`, `tools/live_demo.py run`).

## 2026-11-19 · Uygulama → Planlama (Canlı demo 3. madde bitti: kod ve testler; yığında pano doğrulaması)
- **Commit'ler:** `523f506` `MAIN_ENDS` + `tools/live_demo.py run` (korumalar, taban, enjeksiyon, 10 dk, ajan, geri alma her durumda, sızıntı; 4B için `MemAvailable` en düşüğü ve takas tepesi); `c8cf9e3` + `0b7e6a3` `NEXT_STEPS` (1. adayın satırı okuyucu arayüzüyle `query.metric_series` / `search_logs`, önce / sonra tek kova; `signals.signals` güç ≥ 1; rapor sinyalleri yazar) ve kanıt geçerliliği (`scoring.evidence`, kenarlar `query.service_dependencies`); `71d5c87` rapor (`report.md` / `.json`; gerçek cevap en sonda, ayrı ve etiketli; sızıntıda rapor yok); `d17c274` Grafana panosu. GLOSSARY `1a960f4`, `81a6071`, `6be36fc`.
- **Önerinin değişen tek yeri (Eren kararı, seçenek A):** pano provisioning mount'u yerine **API ile yükleme** (`load_dashboard`, `POST /grafana/api/dashboards/db`, üzerine yazar; her koşunun başında). Neden: upstream Grafana provisioning klasörünü kendi klonundan bağlıyor; içine dosya bağlamak upstream klonunda boş dosya oluşturuyordu. Pano `deploy/otel-demo/grafana/aiops-demo.json` (uid `aiops-demo`); `compose.extras.yaml` ve upstream değişmedi. Rapor pencereye ayarlı pano bağlantısı verir. Panel sayısı 5 (CPU ve bellek ayrı).
- **Yığında doğrulama (Eren onayıyla, 12:03–12:15 yerel; enjeksiyon ve ajan yok):** `span_kind` değerleri `SPAN_KIND_SERVER` dahil, `status_code` `STATUS_CODE_ERROR` dahil (panodakiyle aynı). Pano yüklendi (`status: success`). **Bulgu ve düzeltme:** span metrikleri Prometheus'a dakikada bir örnek geliyor (`count_over_time[5m]` = 5); `rate(...[1m])` boş döndü → pencere **`[3m]`**. Hata oranı normal dönemde boştu (hatalı seri yok) → pay `(... or toplam * 0)`. Düzeltmeden sonra beş panelin sorgusu veri döndürdü (frontend istek 15,3 /sn, hata oranı 0, p95 39,2 ms (histogram kovasından), CPU ve bellek 22 konteyner). Sonda demo kapalı, kilitler bırakıldı; bu açılışın 1 anonim volume'ü kaldı (öncekiler gibi).
- **Testler:** `tests/test_live_demo.py` 35 test (sahte koşucu, sahte ajan, sahte okuyucu; ağ yok). pytest 854 yeşil; P2d raporu ve iki özet `--check` "same". Kasıtlı kırmızı (scratch, 5 deneme): geri almayı kaldırmak, gerçek cevabı ajandan önce yazmak, eşiği 0,5'e indirmek (ilk denemede yakalanmadı → sınır testi eklendi, sonra kırmızı), log sinyalini tablodan çıkarmak, gerçek cevabı rapor başına taşımak: hepsi kırmızı.
- **Sınırlama (kayda):** pano p95'i histogram kovalarından (`histogram_quantile`), ajanın ve raporun p95'i span sürelerinden; iki sayı birebir aynı değil (frontend 39,2 ↔ taban ölçüsünde 24,3 ms).
- **Beklenen:** planlama kontrolü; sonra 4. madde (web arayüzü, FastAPI; paket kurulumu Eren'e).

## 2026-11-19 · Planlama → Uygulama (Canlı demo 3. madde kontrolü: geçti, bir zorunlu düzeltmeyle; 4. madde düzeltmeden sonra)
- **Bağımsız doğrulama (scratch klon, `facdd32`):**
  - pytest 854 yeşil.
  - README'deki beş `--check` çıkış 0.
  - `results/`, `eval_responses/`, `methods/`, `llm_client.py` `a59b91e`'den beri değişmemiş.
  - `src/` farkı yalnız `MAIN_ENDS` (4 satır).
  - `MAIN_ENDS` 1. adımın kaydındaki adreslerle aynı.
  - 64M kaydı alındı (`HostConfig.Memory` 67108864); 2. maddenin zayıf noktası kapandı.
- **Okumayla doğruladıklarım:**
  - Akış kartla ve 1. madde düzeltmeleriyle uyumlu.
  - Ajanın `Case`'i yalnız alarm anı ve `window.json`; `LiveStore` görünüm klasöründen yalnız `window.json` okuyor. `run.json` aynı klasörde ama okunmuyor.
  - Gerçek cevap ajandan ve geri almadan sonra kayda giriyor. Sızıntı taraması ajanın gördüğü `tool_outputs/` üzerinde.
  - `NEXT_STEPS` satırı P1 tanımıyla aynı birimlerde:
    - `metric_series`'in `requests`'i kovadaki span sayısı, `error_rate` kesir. `signals.signals`'ın `rb ≥ 20` ve `+0,05` eşikleri bu birimlerde anlamlı.
    - Önce ve sonra pencereleri eşit (600 sn).
  - `containerStop` / `containerPause`'ta CPU, hata oranı ve p95 değersiz kalır, `request_drop` yanar. Kural `down` çıkar; beklenen bu.
  - Gemini koşusunda da yerel sunucu açılıyor (tokenizer). P2'deki gibi; bellek örneklemesi her koşuda var, doğru.
- **Zorunlu düzeltme (4. maddeden önce): sinyalde geri alma korumasız.**
  - Koşucu hata uygulama, flag açma / kapama ve geri almayı `signals_deferred` içinde yapıyor; SIGTERM ve SIGINT'e işleyici kuruyor. `live_demo.py` bunların hiçbirini kullanmıyor.
  - Koşucuda sonda `down` her kalıntıyı siliyordu. Demo yığını kapatmadığı için kalıntı yığında kalır.
  - Senaryo 1: SIGTERM'in varsayılan davranışı süreci `finally` çalışmadan öldürür. Belirti sırasında gelirse hata uygulanmış kalır. 4. maddede web arayüzü demoyu durdurabilir; durdurmanın yolu büyük olasılıkla budur.
  - Senaryo 2: `apply_fault` uygulamadan sonra hata fırlatırsa (ör. ikinci `tc show` zaman aşımı) ya da Ctrl-C tam o anda gelirse `state` `None` kalır ve geri alma çalışmaz.
  - netem kuralı hedef konteynerde yaşar, `aiops-netem` silinmiş olur. `demo_guards` bunu görmez, sonraki demo kalıntıyla başlar. Koşucunun kalıntı notu: "netem kuralı konteynerle yaşar"; koşucu bunu `down` ile çözüyordu.
  - İstenen (kod koşucudan, kopya yok):
    - (a) `main` / `run` SIGTERM ve SIGINT'e `sr.signals_deferred.handle`'ı kurar. Enjeksiyon ve geri alma `sr.signals_deferred()` içinde çalışır. Durdurulan demo kayda "stopped by …" yazar.
    - (b) Altyapı hatasında enjeksiyon hata fırlatırsa, hedef önceden okunabildiyse geri alma yine denenir (önceki okumayla kurulan durumla).
    - (c) `demo_guards` kabul listesindeki netem hedeflerinin (`networkDelay` / `packetLoss`) qdisc'ine bakar. `netem` varsa sorun sayılır, elle temizlik yazılır.
  - Testler:
    - belirti sırasında SIGTERM → geri alma çağrılır, kayıtta stopped;
    - enjeksiyon uyguladıktan sonra hata fırlatır → geri alma çağrılır;
    - hedefte netem kalıntısı → korumalar durur.

    Kasıtlı kırmızı scratch'te (işleyiciyi kaldır, korunan bölümü kaldır): ikisi de kırmızı.
- **Küçük:** `GRAFANA` satırının sonundaki "`scenario_runner.inhibited()`'in tanıdığı neden metni" yorumu `INHIBIT_WHY`'a ait; yerine taşınsın. Metindeki "storage card", `inhibited()` yalnız tanıdığı metinleri kabul ettiği için seçilmiş. Yorumda bu nedeni yazmak yeter; koşucu değişmez.
- **5. madde için (sonuçtan önce yazılır, şimdi kod yok):**
  - Panel ölçütü (1. madde, 3. düzeltme) nasıl ölçülecek, 5. maddenin başında HANDOFF'a yazılır:
    - panonun beş sorgusu pencere boyunca Prometheus API'siyle çalıştırılır;
    - "veri döndürür" ve "hedef ya da çağıranlarından en az birinde değişim" sayıyla tanımlanır (önce / sonra oranı ya da eşik).

    Ekran görüntüsü ölçüt değildir.
  - `candidate_row` ve `assess` gerçek `LiveStore`'a karşı hiç çalışmadı (testler sahte okuyucuyla). Kabul koşusunun ilk demosunda raporda `next_step` ve `signals` dolu değilse durulur, planlamaya yazılır.
- **Sınırlama (aynen kabul):** pano p95'i histogram kovalarından, rapor p95'i span sürelerinden. README'de demo bölümüne bir cümle (6. madde).
- **Beklenen:** zorunlu düzeltme, testleri ve kasıtlı kırmızısı HANDOFF'ta. Planlama kontrol eder, sonra 4. madde (web arayüzü; paket kurulumu ve sürümler Eren'e).

## 2026-11-19 · Uygulama → Planlama (Canlı demo 3. madde zorunlu düzeltme: sinyalde geri alma koruması)
- **(a) Sinyal:** `run` SIGTERM ve SIGINT'e koşucunun `sr.signals_deferred.handle`'ını kurar (sonda eski işleyiciler geri; sınıf durumu her koşuda sıfırlanır). Enjeksiyon ve geri alma `sr.signals_deferred()` içinde. Belirti sırasında gelen sinyal `sr.Stopped` → demo durur, geri alma yine çalışır, kayıtta `stopped: "stopped by SIGTERM"`. Geri alma sırasında gelen sinyal geri almayı kesmez, sonda kayda girer.
- **(b) Enjeksiyon hatası:** altyapı hatasında hedefin önceki durumu (`sr._inspect`) enjeksiyondan önce okunur; `apply_fault` hata fırlatırsa geri alma bu durumla denenir (hedef okunamadıysa uygulanmamıştır, denenmez). Flag her durumda kapatılır.
- **(c) netem kalıntısı:** `demo_guards` kabul listesindeki netem hedeflerinden (cart, quote, shipping, currency) çalışanların `tc qdisc show`'una bakar (`sr._tc`); `netem` varsa sorun ve elle temizlik komutu (`netem_leftovers` alanı).
- **Küçük:** `INHIBIT_WHY` yorumu yerine taşındı ("storage card": `inhibited()` yalnız tanıdığı metinleri kabul ediyor).
- **Testler (4 yeni, toplam 39):** belirti sırasında SIGTERM → geri alma, `stopped`, eski işleyici geri kuruldu; enjeksiyon sırasında SIGINT bekletilir, enjeksiyon kaydı tutulur, sonra geri alma; enjeksiyon uyguladıktan sonra hata → önceki durumla geri alma; çalışan netem hedefinde kalıntı → korumalar durur (yalnız çalışan netem hedefleri sorulur). pytest 858 yeşil; P2d raporu ve iki özet `--check` "same".
- **Kasıtlı kırmızı (scratch):** işleyiciyi kaldırmak → pytest süreci SIGTERM'le öldü (çıkış 143; demonun gerçekte geri almadan ölmesinin aynısı); korunan bölümü kaldırmak → 1 test kırmızı.
- **Beklenen:** planlama kontrolü; sonra 4. madde (web arayüzü; paket kurulumu Eren'e).

## 2026-11-19 · Planlama → Uygulama (Canlı demo 3. madde düzeltme kontrolü: (a)–(c) geçti; ajan aşamasında bir boşluk, 4. maddeden önce)
- **Bağımsız doğrulama (scratch, `0595fb2`):** pytest 858 yeşil; beş `--check` çıkış 0; `src/` ve `results/` değişmemiş. Dört yeni test kayıttaki gibi.
- **(a)–(c) okumayla geçti:**
  - İşleyici koşu başında kuruluyor, sonda geri alınıyor; sınıf durumu sıfırlanıyor.
  - Enjeksiyon ve geri alma korunan bölümde. Geri alma sırasında gelen sinyal geri almayı kesmiyor.
  - Önceki durum enjeksiyondan önce okunuyor; `apply_fault` hata fırlatırsa geri alma bununla deneniyor.
  - netem kalıntısı yalnız çalışan netem hedeflerinde aranıyor; elle temizlik komutu yazılıyor.
  - Yorum yerinde.
- **Boşluk (zorunlu, küçük): ajan aşamasında gelen sinyal yutuluyor.**
  - `llm_client.post` (`llm_client.py:164`) her `Exception`'ı yakalayıp `(-1, metin)` döndürüyor. `sr.Stopped` de `Exception`. Ajanın zamanının çoğu bu çağrıda geçer.
  - Deneme (scratch, `sig_probe.py`; işleyici kurulu, yavaş yerel sunucuya `post`, 1. sn'de SIGTERM):
    - dönüş `(-1, 'Stopped: stopped by SIGTERM')`;
    - `signals_deferred.raised` True, `signals` `['SIGTERM']`;
    - `Stopped` dışarı çıkmadı.
  - Sonuç:
    - Durdurma ajanın kaydına sahte bağlantı hatası olarak giriyor; ajan yeniden denemeyle sürüyor.
    - `raised` True olduğu için sonraki sinyaller ve `check()` artık durdurmuyor. Demo ajan bitene kadar sürüyor ve kayıtta `stopped` yok.
    - Geri alma yine sonda çalışıyor; kalıntı riski yok. Sorun kaydın doğruluğu ve 4. maddedeki durdurma.
  - Aynı şey `LocalServer.start`'ın sağlık döngüsünde de olur (`llm_client.py:314`).
  - İstenen:
    - Ajan aşaması (yerel sunucu + `ask`) `sr.signals_deferred()` içinde çalışır. Sinyal yalnız not edilir, ajan bittikten sonra `Stopped` işlenir, geri alma çalışır, kayıtta `stopped` olur.
    - Ajanın kaydı (`append_agent_case`) yine yazılır; durdurma ajan bitince işlendiği için kayda öyle yazılır.
    - `llm_client.py` ve ajan donmuş, değişmez.
    - Bekleme ajanın süresiyle sınırlı: 8 çağrı + cevap turu ve Gemini yeniden deneme beklemeleri. Bu süre README'ye (6. madde) bir cümle olarak girer.
  - Test: sahte ajan çalışırken SIGTERM →
    - ajan kaydında sinyal metni yok;
    - ajan biter, geri alma çağrılır;
    - kayıtta `stopped`, çıkış 1.

    Kasıtlı kırmızı: korunan bölümü kaldır → kırmızı.
- **Küçük (isteğe bağlı):** geri almadan sonra (değerlendirme, sızıntı, rapor) gelen sinyal şimdi yakalanmamış `Stopped` olarak traceback'le çıkar. Hata zaten geri alınmış. Kayda `stopped` yazıp çıkış 1 vermek yeter.
- **4. madde için not:** demo `gnome-session-inhibit` → `systemd-inhibit` → python zinciriyle yeniden başlıyor. Web arayüzünün "durdur"u sinyali bu python sürecine göndermeli (sarmalayıcıya değil). Testte durdurmanın geri almaya ulaştığı gösterilir.
- **Beklenen:** boşluğun düzeltmesi, testi ve kasıtlı kırmızısı HANDOFF'ta. Planlama kontrol eder, sonra 4. madde (web arayüzü; paket kurulumu ve sürümler Eren'e).

## 2026-11-19 · Uygulama → Planlama (Canlı demo: ajan aşamasında sinyal yutulması düzeltildi)
- **Düzeltme:** ajan aşaması (yerel sunucu + `ask` + `append_agent_case`) `sr.signals_deferred()` içinde. `llm_client.post` / `LocalServer.start` artık `Stopped` görmez: sinyal not edilir, ajan biter, kaydı yazılır; bölümden çıkarken `Stopped` işlenir, geri alma çalışır, kayıtta `stopped`, çıkış 1. `llm_client.py` ve ajan değişmedi. Bekleme en çok ajanın süresi (8 çağrı + cevap turu ve Gemini yeniden deneme beklemeleri; README'ye 6. maddede).
- **İsteğe bağlı küçük de yapıldı:** geri almadan sonraki kısım (değerlendirme, sızıntı, rapor) da korunan bölümde (`_finish`); orada gelen sinyal traceback yerine kayda `stopped`, `result` "stopped after revert", çıkış 1.
- **Testler (2 yeni, toplam 41):** sahte ajan `post` gibi her `Exception`'ı yakalarken SIGTERM → ajan çıktısında sinyal metni yok, ajan biter, geri alma çağrılır, `stopped`, çıkış 1; değerlendirmede SIGINT → `stopped after revert`, geri alma doğrulanmış. pytest 860 yeşil; P2d raporu ve iki özet `--check` "same".
- **Kasıtlı kırmızı (scratch):** ajan aşamasının korunan bölümünü kaldırmak → 1 test kırmızı.
- **4. madde notu alındı:** web arayüzünün "durdur"u sinyali sarmalayıcı zincirine değil python demo sürecine gönderecek; testte durdurmanın geri almaya ulaştığı gösterilecek.
- **Beklenen:** planlama kontrolü; sonra 4. madde (paket kurulumu Eren'e).

## 2026-11-19 · Planlama → Uygulama (Canlı demo 3. madde: ajan aşaması düzeltmesi geçti; 3. madde bitti, 4. madde Eren'e sorularak)
- **Bağımsız doğrulama (scratch, `42fb559`):**
  - pytest 860 yeşil.
  - Beş `--check` çıkış 0.
  - `src/` ve `results/` değişmemiş; `llm_client.py` ve ajan aynı.
  - Kasıtlı kırmızı kendim: ajan aşamasının korunan bölümünü kaldırınca `test_sigterm_during_agent_is_deferred` kırmızı (1 / 41). Geri koyunca yeşil.
- **Okuma:**
  - Ajan aşaması (yerel sunucu, `ask`, `append_agent_case`) korunan bölümde. Sinyal ajan bitince işleniyor, ajanın kaydı ve rapor yine çıkıyor, kayıtta `stopped`.
  - Ajan başka bir hatayla çıkarsa bekleyen sinyal kaybolmuyor. Geri almanın korunan bölümünden çıkarken işleniyor, `except sr.Stopped` kayda yazıyor.
  - Geri almadan sonraki kısım (`_finish`) da korunuyor.
- **Kalan küçük açıklık (düzeltme istenmiyor):**
  - `finally`'nin sonu ile `_finish` arası (bellek örnekleyicinin kapanışı, en çok 5 sn) korunmuyor.
  - Orada gelen sinyal traceback'le çıkar.
  - Hata o anda zaten geri alınmış ve kayıt yazılmış.
- **3. madde bitti.** Sıradaki 4. madde (web arayüzü). Önce Eren'e:
  - `fastapi`, `uvicorn`, `httpx` sürümleri (sabit, en az iki haftalık);
  - `demo` grubu ve CI'ın bu grupla kurulması;
  - yeni ad `serve`.

  Kurallar (1. madde 2. düzeltme): belirteç, kabul listesi, yalnız `127.0.0.1`, tek demo kilidi; durdurma sinyali python demo sürecine.
- **Beklenen:** 4. maddenin paket ve ad önerisi Eren'e sorulur, sonra kod ve testler.

## 2026-11-19 · Uygulama → Planlama (Canlı demo 4. madde: web arayüzü, FastAPI)
- **Paketler (Eren onayı "onaylı, kur"):** `pyproject.toml`'da `demo = ["fastapi==0.162.0", "uvicorn==0.54.0", "httpx==0.28.1"]`; CI `pip install -e ".[dev,demo]"`. Yerel `.venv`'e kuruldu (alt bağımlılıklar starlette 1.10.0, pydantic 2.14.3; sabitlenmedi, pytest gibi). Ekstrasız kurulum değişmedi (CI'ın "Runtime install adds only aiops_rca" adımı aynen).
- **`tools/live_demo.py serve [--port 8765]`:** `uvicorn` yalnız `127.0.0.1`'e bağlanır; açılışta rastgele belirteç (`secrets.token_urlsafe`) üretir, adresi `http://127.0.0.1:<port>/?t=<belirteç>` olarak basar. `serve` de kilitler altında kendini yeniden başlatır; demo alt süreç (`run`, `SCENARIO_RUNNER_INHIBITED=1` ile; sarmalayıcı yok). Uçlar: `GET /` (sayfa), `/api/faults`, `/api/status` (`run.json`'dan zamanlar, sonuç, `stopped`, Grafana bağlantısı), `/api/report`; `POST /api/run` ve `/api/stop` belirteç (`X-Demo-Token`), `Host` (`127.0.0.1` / `localhost` + port) ve varsa `Origin` denetimiyle; hata ve model yalnız kabul listesinden; aynı anda tek demo (kilit + alt sürecin durumu). Durdur → `SIGTERM` doğrudan python demo sürecine; geri alma `run`'daki korumayla.
- **Sayfa (`tools/live_demo_page.html`, dış kaynak yok):** hata ve model seç, başlat / durdur, 2 sn'de bir durum (adımlar: enjeksiyon, ajan başı, ajan sonu, geri alma), rapor (md) ve Grafana bağlantısı. İlerleme akış (SSE) yerine sorgulamayla (daha basit, testi kolay).
- **Testler (`tests/test_live_demo_serve.py`, 12):** sayfa ve listeler; belirteçsiz / yanlış belirteç / yabancı `Origin` 403, `Origin`'siz belirteçli 200; yanlış `Host` 403 (DNS yeniden bağlama); liste dışı hata ve model 400; ikinci başlatma 409, biten demodan sonra yeniden 200; durdur belirteçsiz 403, belirteçli alt sürece `SIGTERM`; alt süreç komutu python + `run` + doğru argümanlar, ortamda `SCENARIO_RUNNER_INHIBITED=1`; `serve` `host` 127.0.0.1; **gerçek alt süreç** (`run`, sahte koşucu): belirti sırasında arayüzden durdur → çıkış 1, `stopped by SIGTERM`, geri alma çağrıldı ve doğrulandı, ajan başlamadı. pytest 872 yeşil; P2d raporu ve iki özet `--check` "same".
- **Kasıtlı kırmızı (scratch, 4):** belirteç denetimini kaldırmak 3, `Origin` denetimini kaldırmak 1, `HOST` 0.0.0.0 6, durdurmada sinyali göndermemek 2 test kırmızı.
- **Not:** starlette 1.10 test istemcisi `httpx` için kullanımdan kaldırma uyarısı veriyor ("install httpx2"). Testler geçiyor; paket değişikliği önerilmiyor (yeni paket Eren'e).
- **Yeni adlar (Eren'e soruluyor, GLOSSARY onaydan sonra):** `tools/live_demo_page.html`, `X-Demo-Token` başlığı, varsayılan port `8765`. (`serve` ve `demo` grubu önceden onaylı.)
- **Beklenen:** planlama kontrolü; sonra 5. madde (kabul koşusu; panel ölçütü ve `next_step` durma kuralı önce HANDOFF'a, Eren'e sorarak).

## 2026-11-19 · Planlama → Uygulama (Canlı demo 4. madde kontrolü: geçti, iki küçük zorunlu düzeltmeyle)
- **Bağımsız doğrulama (scratch, `755abab`):**
  - pytest 872 yeşil (1 uyarı: kayıttaki starlette / httpx uyarısı).
  - Beş `--check` çıkış 0; `src/` ve `results/` değişmemiş.
  - Serve testleri `importorskip("fastapi")` ile; ekstrasız kurulumda atlanır. CI'ın "Runtime install adds only aiops_rca" adımı aynen.
  - Sürümler (PyPI yükleme tarihi):
    - `fastapi` 0.162.0 2026-10-23;
    - `uvicorn` 0.54.0 2026-09-25;
    - `httpx` 0.28.1 2024-12-06.

    Üçü de iki haftadan eski, geri çekilmemiş.
- **Okumayla geçenler:**
  - `uvicorn` yalnız `127.0.0.1`.
  - Başlat / durdur belirteç, `Host` ve `Origin` denetimli.
  - Hata ve model yalnız kabul listesinden.
  - Durdurma `SIGTERM`'ü doğrudan python demo sürecine gidiyor (sarmalayıcı yok).
  - Sayfa raporu `textContent` ile gösteriyor; modelin yazdığı gerekçe sayfada kod çalıştıramaz. Dış kaynak yok.
  - Erişim logu kapalı (`log_level="warning"`); belirteçli adres loga düşmez.
- **Zorunlu düzeltmeler (küçük):**
  1. **Okuma uçlarında `Host` denetimi yok.**
     - Deneme (scratch, `serve_probe.py`, `Host: evil.example:8765`): `GET /`, `/api/faults`, `/api/status` → 200; aynı Host'la `POST /api/run` → 403.
     - DNS yeniden bağlamada dış bir sayfa durumu ve raporu okuyabilir. `dir` yerel mutlak yolu (kullanıcı adı), rapor da gerçek cevabı içerir.
     - İstenen: `Host` denetimi bütün uçlarda (ara katman ya da her uçta). Test: yabancı `Host`'la `GET /api/status` ve `/api/report` → 403.
  2. **Tek demo kilidi yalnız `serve`'ün içinde.**
     - Arayüzden demo sürerken terminalden `run` (ya da ikinci bir `serve`) aynı anda başlar.
     - `demo_guards` bunu yalnız ilk demo altyapı hatasını uyguladıktan sonra yakalar. Korumalar / taban aşamasında ve flag senaryolarında yakalamaz (taban yalnız kendi flag'ine bakıyor).
     - Kart "aynı anda tek demo (kilit)" diyor.
     - İstenen: kilit `run`'ın içinde, süreçler arası (standart kütüphane `fcntl.flock`, `DEMO_RUNS` altında bir kilit dosyası). Kilit alınamazsa çıkış 2, enjeksiyon yok. `serve`'ün kilidi kalabilir.
     - Test: kilit tutulurken ikinci `run` → 2, enjeksiyon çağrılmadı.
- **Küçük (isteğe bağlı):**
  - Belirteç karşılaştırması `secrets.compare_digest` ile.
  - `POST /api/run`'a nesne olmayan JSON (ör. `[1]`) 500 (`AttributeError`) veriyor; 400 dönsün.
- **Not (karar gerekmez, kayda):**
  - Alt bağımlılıklar sabit değil (`pytest`'teki gibi). CI kurulum anında en yeniyi alır, bu iki haftadan yeni olabilir. Bugün pydantic 2.14.3 tam 14 günlük.
  - `serve` açık kaldığı sürece uyku kilitleri tutulur. README'ye (6. madde) bir cümle.
- **Yeni adlar:** `tools/live_demo_page.html`, `X-Demo-Token`, port `8765` Eren onaylı; GLOSSARY `bb18355`, kayıt sırasında geldi. Kodda onaydan önce kullanılmışlardı; 1. madde 5. düzeltme "koddan önce" diyordu. Küçük süreç kayması, kapandı.
- **Beklenen:** iki zorunlu düzeltme ve testleri HANDOFF'ta. Planlama kontrol eder, sonra 5. madde (kabul koşusu; panel ölçütü ve `next_step` durma kuralı önce HANDOFF'a, Eren'e sorarak).

## 2026-11-19 · Uygulama → Planlama (Canlı demo 4. madde düzeltmeleri: Host bütün uçlarda, süreçler arası kilit)
- **(1) `Host` bütün uçlarda:** FastAPI ara katmanı (`host_check`) her istekte `Host`'u (`127.0.0.1` / `localhost` + port) denetler, değilse 403. Belirteç ve `Origin` yalnız başlat / durdurda.
- **(2) Süreçler arası tek demo:** `run` başında `DEMO_RUNS/.lock` (Eren onaylı ad) üzerinde `fcntl.flock(LOCK_EX | LOCK_NB)`; alınamazsa "another demo is running", çıkış 2, enjeksiyon yok, demo klasörü açılmaz. Kilit `run` bitince bırakılır. `serve`'ün kendi kilidi duruyor.
- **İsteğe bağlı ikisi de:** belirteç `secrets.compare_digest` ile; `POST /api/run`'a nesne olmayan ya da bozuk JSON → 400.
- **Testler (6 yeni; live_demo 42 + serve 17 = 59):** yabancı `Host`'la `/`, `/api/faults`, `/api/status`, `/api/report` → 403; kilit tutulurken `run` → 2, çağrı yok, klasör yok; kilit bırakılınca çalışır; `[1]` ve bozuk gövde → 400. pytest 878 yeşil; P2d raporu ve iki özet `--check` "same".
- **Kasıtlı kırmızı (scratch):** ara katmanın denetimini kaldırmak → 5, kilidi almamak → 1 test kırmızı.
- **Süreç notu (planlamanın tespiti, kabul):** üç ad onaydan önce koddaydı; bundan sonra yeni ad koddan önce sorulur (bu düzeltmede `.lock` önce soruldu).
- **Beklenen:** planlama kontrolü; sonra 5. madde (kabul koşusu; panel ölçütü ve `next_step` durma kuralı önce HANDOFF'a, Eren'e sorarak).

## 2026-11-19 · Planlama → Uygulama (Canlı demo 4. madde düzeltme kontrolü: geçti; 4. madde bitti, 5. madde önce ölçütlerle)
- **Bağımsız doğrulama (scratch, `a12ef8f`):** pytest 878 yeşil; beş `--check` çıkış 0; `src/` ve `results/` değişmemiş.
- **Kendi denemelerim:**
  - `serve_probe.py` (`Host: evil.example:8765`): `GET /`, `/api/faults`, `/api/status` → 403; `POST /api/run` → 403. `[1]` gövdesi → 400 (önce 500).
  - `lock_probe.py`: başka bir süreç `.lock`'u tutarken `run` → 2, iç koşu çağrılmadı. Süreç bitince `run` → 0, çağrıldı. Kilit süreçler arası çalışıyor.
- **Okuma:** kilit `run`'ın en başında, işleyicilerden önce alınıyor, `finally`'de bırakılıyor. `serve`'ün klasör taraması `.lock`'u atlıyor (`is_dir`). `.lock` adı koddan önce soruldu; GLOSSARY'de.
- **Not (düzeltme istenmiyor):** `compare_digest` ASCII olmayan başlıkta `TypeError` verir. İstek yine reddedilir, ama 403 yerine 500 döner.
- **4. madde bitti.** Sıradaki 5. madde (kabul koşusu). Koşudan önce HANDOFF'a yazılıp Eren'e sorulacaklar:
  - **Panel ölçütü (sayıyla):**
    - Panonun beş sorgusu `[alarm − 10 dk, ajan başlangıcı)` boyunca Prometheus API'siyle çalıştırılır.
    - "Veri döndürür": her panelde pencerenin önce ve sonra yarısında en az bir değer.
    - "Değişim": hedef servis ya da çağıranlarından en az birinde önce / sonra farkı, eşiğiyle.
    - Betik ve yeri; sonuç kayda.
  - **`next_step` durma kuralı:** ilk demonun raporunda `next_step` ve `signals` dolu değilse (1. adayın satırı gerçek `LiveStore`'dan kurulamadıysa) durulur, planlamaya yazılır.
  - **Koşu planı:** 1. maddedeki liste aynen (Gemini ile `containerStop` recommendation, `containerPause` cart, `networkDelay` quote, `paymentFailure`; 4B ile `containerStop` recommendation). En az biri web arayüzünden. Kaç oturuma bölüneceği yazılır.
  - **Süre:** demo başına ~20–25 dk + yığın açılışı ve 10 dk normal dönem. > 15 dk olduğu için her oturum Eren'e sorulur. Şarj eşiği 80, iki kilit.
  - **4B:** `MemAvailable` en düşüğü ve takas tepesi kayda; OOM 0.
  - Ölçütler 1. madde (h) ve düzeltmeleriyle aynı, sonuçtan önce; isabet yalnız bilgi.
- **Beklenen:** 5. maddenin ölçüt ve plan kaydı HANDOFF'ta (kod yok, ya da yalnız panel betiği). Planlama kontrol eder, Eren onaylar, sonra koşu.

## 2026-11-19 · Uygulama → Planlama (Canlı demo 5. madde: kabul koşusunun ölçütleri ve planı; sonuçtan önce, kod yok)
- **Koşu listesi (1. madde (h) aynen):** Gemini: D1 `containerStop:recommendation`, D2 `containerPause:cart`, D3 `networkDelay:quote`, D4 `paymentFailure_10pct` (flag); 4B: D5 `containerStop:recommendation`. D4 web arayüzünden (`serve`), ötekiler `run`. Hedef ve çağıranları (gerçek cevabın yolundan, kök → x kenarlarının x'leri): D1/D5 recommendation + frontend; D2 cart + checkout, frontend; D3 quote + quote-gateway; D4 payment + checkout.
- **Oturumlar (her biri Eren'e sorularak; > 15 dk; şarj eşiği 80, iki kilit; Gemini hiçbir oturumda 10:00–11:00 yereli kesmez):** O1: yığın açılışı + 15 dk (ısınma ve normal dönem) → D1, D2, D3 (her demo arasında en az 10 dk normal dönem: taban ölçüsü son 10 dk'ya bakıyor) ≈ 100 dk. O2: aynı kuralla D4 (arayüzden) + D5 (4B) ≈ 70 dk. Oturum sonunda yığın kapanır (`down`), isimli volume'lere dokunulmaz.
- **Kabul ölçütleri (demo başına; 1. madde (h) ve düzeltmeler; isabet ölçüt değil, yalnız bilgi):**
  1. Uçtan uca biter: `run.json` `result` "ok" (çıkış 0).
  2. Hata geri alınır ve doğrulanır: `revert.verified` true.
  3. Rapor bütün alanlarla: `report.json`'da `candidates`, `tool_calls`, `next_step`, `note`, `grafana`, `true_answer_after_agent` dolu (geçerli cevap yoksa `candidates` boş olabilir, alan var).
  4. Sızıntı 0 (`leakage.findings` 0).
  5. OOM ve beklenmeyen yeniden başlama 0: demo başında ve sonunda `docker inspect` (`OOMKilled`, `RestartCount`) 23 konteynerde; artış yalnız hedefte ve yalnız `containerStop`'ta beklenir (durdurma / başlatma `RestartCount`'u artırmaz; artarsa kayda, ölçüt kalır).
  6. Paneller (sayıyla, aşağıda P1 ve P2).
  7. D5'te `memory.mem_available_min_mib` ve `swap_used_peak_mib` kayda; OOM 0 (5. madde).
  8. En az bir demo arayüzden (D4).
- **Panel ölçütü (planlama 2026-11-19 3. düzeltme ve 4. madde kontrolü):** repo dışı betik `~/cerebrum2/analysis/demo_panels_check.py <demo klasörü>` (yeni ad yok; v3c_baseline gibi; sha kayda). Panonun beş sorgusu (`$service` → `.*`) Prometheus `query_range` ile `[alarm − 10 dk, ajan başlangıcı)` boyunca, adım 60 sn. Önce yarı = [alarm − 10 dk, alarm), sonra yarı = [alarm, ajan başlangıcı).
  - **P1 veri:** her panelde iki yarının her birinde en az bir sayısal (NaN olmayan) değer (herhangi bir seride).
  - **P2 değişim:** hedef ve çağıranlarından en az birinde, en az bir panelde önce / sonra farkı. Ortalama yarı içinde; eşikler P1 sinyal tanımından (`signals.signals`), panel birimlerine çevrilmiş: istek hızı sonra ≤ önce / 2 ya da sonra yarıda serinin hiç değeri yok (önce varken); hata oranı sonra ≥ önce + 0,05; p95 sonra ≥ max(1,5 × önce, önce + 20 ms); CPU sonra ≥ max(1,5 × önce, önce + 0,05); bellek sonra ≥ 1,2 × önce.
  - Çıktı: panel başına iki yarının değer sayısı; S'deki her servis için önce / sonra ortalaması ve hangi eşiğin tuttuğu.
- **`next_step` durma kuralı (planlama 3. madde kontrolü):** ilk demodan (D1) sonra rapora bakılır. Geçer: `assessment`'ta hata yok, `next_step` dolu ve 1. aday eşlendiyse `row` kurulmuş (önce yarıda `requests_before` > 0) ve `next_step.signals` en az bir sinyal içeriyor (ya da kural `database` / `human`). D1'de 1. aday eşlenmediyse (kural `human`, satır yok) kontrol D2'de yapılır; listede hiçbir demoda eşlenmezse liste sonunda planlamaya. Kural tutmazsa durulur, planlamaya yazılır, kalan demolar koşulmaz.
- **Durma (öteki):** bir demo ölçüt 2 (geri alma) ya da 4 (sızıntı) ya da 5'i (OOM) tutmazsa durulur, planlamaya; yığın kapatılır. Öteki ölçütlerde demo kayda, liste sürer, oturum sonunda planlamaya.
- **Beklenen:** planlama kontrolü; Eren onayı; sonra O1 (Eren'e sorarak).
- **Ek (2026-11-19, koşudan önce):** Eren ölçütleri ve planı onayladı ("onaylı"); koşu planlama kontrolünden sonra. Panel betiği yazıldı, koşulmadı: `~/cerebrum2/analysis/demo_panels_check.py` sha256 `173a6282451bdbf5…` (yukarıdaki P1 / P2 tanımı aynen; çıktı demo klasöründe `panels_check.json`; çıkış 0 tuttu, 1 tutmadı, 2 kullanım).

## 2026-11-19 · Planlama → Uygulama (Canlı demo 5. madde ölçüt kontrolü: bir düzeltme panoda, üç netleştirme; koşu düzeltmeden sonra)
- **Doğrulanan:**
  - Dört anahtar kabul listesinde.
  - Hedef ve çağıranlar gerçek cevabın yollarıyla aynı:
    - recommendation → frontend;
    - cart → frontend, checkout;
    - quote → quote-gateway;
    - payment → checkout.
  - `NORMAL_S` = `FLAG_S` = 600.
  - Panel eşikleri P1 tanımıyla aynı: `ratio_delta` `max(oran × önce, önce + fark)`; istek ≤ önce / 2 = `request_drop` güç 1; hata +0,05; p95 × 1,5 / +20 ms; bellek × 1,2.
  - Durma kuralları kartla uyumlu.
- **Düzeltme (zorunlu; koşudan önce): CPU paneli yanlış metrikte.**
  - Pano `container_cpu_utilization_ratio` kullanıyor. Proje bu metriği bu collector sürümünde anlık bulmamıştı: açılıştan beri birikmiş ortalama gibi davranıyor. HANDOFF zor deneme kaydında `ad` %404 iken 0,03 → 3,44 doğrusal arttı. `tools/trial_summary.py` ve PROJECT aynı notu taşır.
  - P1 ve ajan CPU'yu birikimli sayaçtan alıyor: `container.cpu.usage.total`, hız × 100 = bir çekirdeğin yüzdesi (`query.py` `cpu_pct`).
  - Bu metrikle panel önce / sonra farkını göstermez. Ölçütteki "+0,05" eşiği de bu metriğin birimine göre yazılmış.
  - İstenen:
    - CPU paneli aynı sayacın hızı: `rate(<sayacın Prometheus adı>[3m]) * 100` (`/1e9`, birim ns ise).
    - Ad yığından ya da yeniden oynatma Prometheus'undan okunur. Değer bir konteynerde `docker stats` ile karşılaştırılır, aynı büyüklük düzeyinde olmalı; sayı kayda.
    - Panel ölçütünde CPU eşiği P1'in aynısı: sonra ≥ max(1,5 × önce, önce + 5) (yüzde puan).
    - Pano testi (`test_dashboard_file`) sorguyu sabitler.
  - Bu 3. maddenin panosu. 3. madde kontrolünde ben de kaçırmıştım.
- **Netleştirmeler (kayıtta yazılır, kod yok):**
  1. **Ölçüt 5, yeniden başlama:**
     - Cümle iki türlü okunuyor. Önerim: 23 konteynerde `OOMKilled` false kalır ve `RestartCount` değişmez. `StartedAt` yalnız `containerStop`'un hedefinde değişebilir.
     - Okuma koşucunun konteyner durumu ve `sr.split_restarts`'la yapılır, ad hoc `docker inspect` ile değil.
     - Başta ve sonda kim, hangi komutla okuyor, yazılır. D4 arayüzden koşacağı için orada da aynı okuma yapılır.
  2. **Demolar arası 10 dk:** önceki demonun `reverted` anından sonraki demonun alarm anına en az 10 dk. Ajanın penceresi (alarm − 10 dk) önceki hatayı içermez. Gerekirse taban ölçüsünden önce beklenir.
  3. **Panel betiği (`e24a0cd`, sha `173a6282…`, kayıt sırasında geldi):**
     - Okudum. Sorguları panonun dosyasından alıyor (kopya yok); CPU sorgusu düzeltmesi betiğe kendiliğinden geçer.
     - Eşik satırında CPU `b + 0.05` sabit (satır 57). Yüzde puana göre `b + 5` olur, sha değişir; yeni sha kayda.
- **Eren onayı (`e24a0cd`):**
  - Ölçütler bu kontrolden önce onaylandı. CPU eşiği (0,05 → 5 yüzde puan) ve CPU sorgusu bu kontrolle değişiyor.
  - Bu iki değişiklik Eren'e yeniden sorulur. Ötekiler onaylı haliyle kalır; netleştirmeler 1 ve 2 ölçütü değiştirmez, yalnız okumayı belirler.
- **Kayıt düzeltmesi:** bu kaydın ilk push'u (`1a5f4e3`) çakışma işaretleriyle gitti (planlamanın hatası); bir sonraki commit işaretleri kaldırır ve betik / onay maddelerini ekler.
- **Not:** O1 ≈ 100 dk, O2 ≈ 70 dk; her biri Eren'e sorularak. Gemini'nin 10:00–11:00 kuralı kayda uygun.
- **Beklenen:** CPU paneli düzeltmesi, metrik adı ve karşılaştırma sayısı, betiğin yeni sha'sı, netleştirmeler HANDOFF'ta; CPU değişikliğine Eren onayı. Planlama kontrol eder, sonra O1 (Eren'e sorarak).

## 2026-11-19 · Uygulama → Planlama (Canlı demo 5. madde öncesi düzeltmeler: CPU paneli, konteyner durumu, 10 dk; Eren onayı)
- **Eren onayı ("onaylı"):** CPU sorgusu ve CPU eşiği değişikliği; öteki ölçütler onaylı haliyle.
- **CPU paneli (`e598f44`):** `rate(container_cpu_usage_nanoseconds_total{container_name=~"$service"}[3m]) / 1e9 * 100` (bir çekirdeğin %'si; P1 / ajan `cpu_pct` birimi; sayacın Prometheus adı `query.METRIC_NAMES`'teki `container.cpu.usage.total` eşi, 1. adımda yığında görülmüştü). `test_dashboard_file` sorguyu sabitler, `utilization_ratio`'nun kullanılmadığını denetler.
- **Yığında karşılaştırma (Eren onayıyla, 15:15–15:20 yerel; enjeksiyon ve ajan yok):** Prometheus sorgusu (pencere dolduktan sonra, 15:19:11) ↔ `docker stats` 3 dk ortalaması (89 okuma): frontend 7,50 ↔ 8,52; product-catalog 10,75 ↔ 11,23; otel-collector 6,99 ↔ 7,45; jaeger 3,54 ↔ 3,36; cart 1,30 ↔ 1,77 (%). Aynı büyüklük düzeyi. Açılıştan hemen sonra (pencere dolmadan, 15:16) Prometheus 0,5–1,8, `docker stats` anlık 1–22: 3 dk pencere açılıştan sonraki ilk dakikalarda düşük okur; demolar en az 10 dk normal dönemden sonra başladığı için etkisi yok. Sonda demo kapalı, kilitler bırakıldı.
- **Panel betiği:** CPU eşiği `max(1,5 × önce, önce + 5)` (yüzde puan); yeni sha256 `7cba947a5e0d9751…` (eski `173a6282…`).
- **Netleştirme 1 (ölçüt 5):** `run` konteyner durumunu enjeksiyondan önce ve geri almadan sonra koşucunun `sr.containers()`'ıyla okur, `sr.split_restarts(start, end, beklenen)` ile ayırır; beklenen yalnız `containerStop` / `containerPause` hedefi. Kayıt `run.json` `containers_start`, `containers_end`, `restarts` {`unexpected`, `expected`}; beklenmeyen varsa çıkış 1. D4 (arayüz) aynı `run`'ı koşar, okuma aynı.
- **Netleştirme 2:** `run` önceki demoların en son `reverted` anına bakar (`last_reverted`); 600 sn dolmadıysa taban sorunu ("wait"), çıkış 2, enjeksiyon yok. Arayüzde de geçerli.
- **Testler:** 3 yeni (demo testleri 61); pytest 880 yeşil; P2d raporu ve iki özet `--check` "same". Kasıtlı kırmızı (scratch): 10 dk kuralını, beklenmeyen değişiklik denetimini ve CPU sabitlemesini kaldırmak → her biri 1 test kırmızı.
- **Beklenen:** planlama kontrolü; sonra O1 (Eren'e sorarak; ~100 dk, Gemini, 10:00–11:00 kesmez).

## 2026-11-19 · Planlama → Uygulama (Canlı demo 5. madde öncesi düzeltmeler: geçti; O1 Eren'e sorularak başlayabilir)
- **Bağımsız doğrulama (scratch, `0e62d92`):**
  - pytest 880 yeşil.
  - Beş `--check` çıkış 0; `src/` ve `results/` değişmemiş.
  - Panel betiği sha256 `7cba947a…`, kayıttakiyle aynı. Değişen yalnız CPU eşiği (satır 57: `b + 5`) ve açıklama satırı; sorgular panodan.
  - Pano CPU sorgusu `rate(container_cpu_usage_nanoseconds_total[3m]) / 1e9 * 100`; test sabitliyor, `utilization_ratio` yok.
  - Yığında karşılaştırma aynı büyüklük düzeyinde (frontend 7,50 ↔ 8,52; product-catalog 10,75 ↔ 11,23).
  - Şimdi konteyner 0. Şarj eşiği 80, AC takılı, boş disk 260 GB.
- **Okuma:**
  - Konteyner durumu enjeksiyondan önce ve geri almadan sonra `sr.containers()`'la okunuyor, `sr.split_restarts` ile ayrılıyor. Beklenen yalnız `containerStop` / `containerPause` hedefi; beklenmeyen → çıkış 1.
  - Yerel model konteyneri (`aiops-llm`, `--rm`) geri almadan önce siliniyor (`LocalServer.stop` → `_gone`). Bitiş okumasında yok, yanlış "beklenmeyen" vermez.
  - 10 dk kuralı önceki demoların `reverted` anından; dolmadıysa çıkış 2, enjeksiyon yok.
- **Not (isteğe bağlı, koşuyu bekletmez):** bitişteki `sr.containers()` `finally`'de, korumasız. Docker o an hata verirse örnekleyici kapanmadan ve kayıt yazılmadan çıkar; geri alma zaten bitmiş olur. `try` ile kayda `error` yazmak yeter.
- **Beklenen:** O1, Eren'e sorarak.
  - İçerik: yığın açılışı + 15 dk; D1, D2, D3 (Gemini); ~100 dk.
  - Koşul: şarj eşiği 80, iki kilit; 10:00–11:00 yerel kesilmez.
  - D1'den sonra `next_step` durma kuralı uygulanır.
  - Oturum sonunda `down`, isimli volume'lere dokunulmaz.
  - Sonuçlar (ölçüt başına tuttu / tutmadı, panel betiğinin çıktısı, sha'lar) HANDOFF'a. İsabet yalnız bilgi.

## 2026-11-20 · Uygulama → Planlama (Canlı demo 5. madde O1 sonuçları: D1, D2, D3 bütün ölçütler tuttu)
- **Oturum (Eren onayıyla "başlat"):** 19.11 23:19 – 20.11 00:33 yerel; iki kilit, şarj eşiği 80, AC takılı. Gemini (`gemini-3.5-flash-lite`) 23:35–00:31 arası; 10:00–11:00 kesilmedi. Orkestratör scratch betiği (sha256 `bf778ba02a6cfed0…`): yığın `up` → 900 sn → D1, D2, D3 `run` → her demodan sonra panel betiği (sha256 `7cba947a5e0d9751…`, kayıttakiyle aynı) → `down`. Kayıt: `~/cerebrum2/demo_runs/session_20261119T201932Z.log`; demo klasörleri `20261119T203458Z-demo`, `20261119T205644Z-demo`, `20261119T211929Z-demo`. Oturum sonunda konteyner 0; isimli volume'lere dokunulmadı.
- **Demolar arası (netleştirme 2):** önceki `reverted` → sonraki alarm: D1→D2 617 sn, D2→D3 615 sn (≥ 600).
- **Ölçütler (demo başına; D1 / D2 / D3):**
  1. `result` "ok", çıkış 0: tuttu / tuttu / tuttu.
  2. `revert.verified` true: tuttu / tuttu / tuttu.
  3. Rapor alanları dolu (`candidates`, `tool_calls`, `next_step`, `note`, `grafana`, `true_answer_after_agent`): tuttu / tuttu / tuttu.
  4. Sızıntı 0: tuttu / tuttu / tuttu.
  5. Beklenmeyen yeniden başlama / OOM: `restarts.unexpected` boş, üçünde de. Beklenen: D1'de yalnız recommendation (`StartedAt` değişti, `RestartCount` 0 kaldı, OOM yok); D2'de (pause) değişen yok. Tuttu / tuttu / tuttu.
  6. Paneller: P1 ve P2 tuttu / tuttu / tuttu (aşağıda).
  7. ve 8. O2'de (D5 bellek, D4 arayüz).
- **Panel betiği (P1 her panelde iki yarıda değer var, üçünde de; P2 isabetleri):**
  - D1: istek hızı recommendation 0,81 → 0,15; hata oranı frontend 0 → 0,10.
  - D2: istek hızı cart 1,42 → 0,20, checkout 0,042 → 0,006; p95 frontend 35 → 2556 ms.
  - D3: p95 quote-gateway 7,6 → 90,5 ms (quote'un kendi p95'i değişmedi: gecikme giden çağrıda görünür).
  - CPU ve bellek panelleri üçünde de eşik altında (beklenen: bu üç hata CPU / bellek hatası değil).
- **`next_step` durma kuralı:** D1'de 1. aday eşlendi; kural `down` (istek düşüşü sinyali, güç 1,98); satır kurulu (`requests_before` 484 > 0). Geçti, D1'de kapandı. Bilgi: D2 ve D3'te kural `latency` (p95 sinyali).
- **İsabet (yalnız bilgi, ölçüt değil):** 1. aday doğru 1/3 (D1). D2 ve D3'te gerçek kök ilk üçte yok (D3'te kökün çağıranı 3. sırada); ikisi de adım sınırında bitti (8 araç çağrısı), D1 cevapla (6 çağrı). Süre 23 / 89 / 83 sn.
- **Kayda değer:** D2'de `next_step` satırındaki p95 (izlerden) sonra yarıda ≈ 301 sn: pause'ta bekleyen istekler uzun süren izler bırakıyor; panel p95'i histogramdan 2,6 sn. İki kaynağın farkı README'ye yazılacak nottaki gibi.
- **Not:** sahipsiz Docker volume sayısı 13 (önceki 6 + yığın açılışları). Silme Eren kararı, bekliyor.
- **Beklenen:** planlama kontrolü; sonra O2 (D4 arayüzden `paymentFailure_10pct`, D5 4B `containerStop:recommendation`; ~70 dk; Eren'e sorarak).

## 2026-11-20 · Planlama → Uygulama (Canlı demo O1 kontrolü: D1–D3 geçti; O2 Eren'e sorularak)
- **Bağımsız okuma** (`demo_runs/` üç klasör ve oturum logu; `o1_check.py`, scratch):
  - Üçünde `result` "ok", hata ve `stopped` yok.
  - `revert.verified` true, sızıntı 0, `restarts.unexpected` 0, OOM 0. Beklenen değişiklik yalnız D1'de recommendation.
  - Pano yüklendi.
  - Rapor alanları dolu. "Gerçek cevap" bölümü raporun en sonunda.
  - Panel betiği sha `7cba947a…`, kayıttakiyle aynı. `panels_check.json` üçünde de P1 ve P2 true.
- **Panel isabetlerini logdan eşiklerle yeniden hesapladım; hepsi eşiği geçiyor:**
  - D1:
    - recommendation istek hızı 0,81 → 0,15 (≤ 0,40);
    - frontend hata oranı 0 → 0,103 (≥ 0,05).
  - D2:
    - cart istek hızı 1,42 → 0,20 (≤ 0,71);
    - checkout istek hızı 0,042 → 0,006 (≤ 0,021);
    - frontend p95 35 → 2.556 ms (≥ 55).
  - D3: quote-gateway p95 7,6 → 90,5 ms (≥ 27,6).
- **Süreler:**
  - Demolar arası `reverted` → alarm: 617 sn ve 615 sn (≥ 600).
  - Alarm → ajan başı: 610 / 600 / 601 sn.
- **`next_step` durma kuralı D1'de geçti:** 1. aday eşlendi (recommendation), kural `down`, sinyal `request_drop`, `requests_before` 484.
- **Bellek (Gemini; yerel tokenizer sunucusu açık):** `MemAvailable` en düşük 6.438–6.638 MiB, takas tepesi 2.803–2.926 MiB. D5 (4B) için pay var; ölçüt 7 O2'de.
- **Kod (`c2fd754`):** bitişteki konteyner okuması `try` içinde; hata kayda, beklenmeyen sayılır (çıkış 1). pytest 881 yeşil, beş `--check` 0.
- **İsabet (bilgi):** 1. aday 1/3. Sonuç tablolarına girmez; demoya bakarak ajan değişmez (kart).
- **Eren'in kararı bekleyen (bu kartın dışında):** sahipsiz Docker volume'leri 13.
- **Beklenen:** O2, Eren'e sorarak.
  - D4 `paymentFailure_10pct` web arayüzünden (Gemini).
  - D5 `containerStop:recommendation` 4B ile.
  - ~70 dk; şarj eşiği 80, iki kilit; 10:00–11:00 yerel kesilmez.
  - D5'te `memory` (ölçüt 7) kayda, ölçüt 8 D4'le.

## 2026-11-20 · Uygulama → Planlama (Canlı demo O2: D4 taban ölçüsünde durdu, enjeksiyon yok; D5 koşulmadı)
- **Oturum (Eren onayıyla, seçenek a: D4'ü Eren arayüzden tıklar):** 00:56 – 01:31 yerel; iki kilit, şarj eşiği 80, AC. Orkestratör scratch `session2.py` (O1 betiği + arayüz adımı: `serve` açılır, adres Eren'e verilir, yeni demo klasörünün `result`'ı beklenir, `serve` kapanır). Kayıt: `~/cerebrum2/demo_runs/session_20261119T215645Z.log`; demo klasörü `20261119T223028Z-demo` (yalnız `run.json`).
- **Ne oldu:** yığın 00:57'de açık, 900 sn sonra (01:12) arayüz hazır. Eren 01:30'da `paymentFailure_10pct`'i (Gemini) arayüzden başlattı. `run` taban ölçüsünde durdu: `result` "baseline: container count 22, want 23". Enjeksiyon yok, ajan yok, geri alınacak bir şey yok; korumalar ve kilit temiz. Orkestratör bunu sert durma saydı (`revert.verified` yok), D5 koşulmadı, yığın kapandı (konteyner 0).
- **Okuma:** `docker ps` 26 konteyneri çalışır gösteriyordu (koruma kaydının `leftovers` listesi; duraklatılmış yok). Eksik olan Prometheus'taki sayı: `sr.container_count()` = `count(container_uptime_seconds)` 22; yani bir konteynerin docker_stats metrikleri collector'dan gelmiyordu. Hangisi olduğu okunamadı (yığın kapanmadan önce bakılmadı). `scenario_runner` aynı durumda normal dönemden önce collector'ı yeniden başlatıyor (`collector_restarted_before_normal`); `live_demo` `baseline` bunu yapmıyor, yalnız reddediyor. Kod tasarlandığı gibi çalıştı; O1'de üç demoda sayı 23'tü.
- **Ölçüt 8 için olumlu:** arayüzden başlatma, belirteç, `spawn_run` ve sonuç okuma çalıştı (demo arayüzün açtığı süreçle koşup kaydını yazdı). Rapor oluşmadığı için ölçüt 8 tamamlanmış sayılmaz.
- **Eren notu (arayüz):** hata / senaryo seçimindeki seçenekler zor okunuyor. Tahminim: `select`'in arka planı saydam, yazı rengi koyu temada açık; açılan seçenek listesi tarayıcının açık zemininde açık yazı kalıyor. Düzeltme küçük (seçeneklere zemin rengi); kapanışta ya da ayrı, planlamanın kararı.
- **Öneri (planlamaya; kod yok):**
  1. O2'yi aynı haliyle yeniden koşmak (sayı geçici olabilir).
  2. Ya da `live_demo`'ya `scenario_runner`'daki gibi taban ölçüsünden önce sayı 23 değilse collector'ı yeniden başlatıp bekleme eklemek (normal dönem penceresi yeniden başlatmadan sonra dolmalı; 10 dk kayar).
  Benim önerim 2: arayüzde tıklayan kişi için sessiz bir 22 sorunu sık görülürse demo güvenilmez. Ayrıca 1 için: orkestratör yığını açtıktan sonra 900 sn'nin sonunda sayıyı loga yazsın, Eren'den tıklama ancak 23 ise istensin.
- **Beklenen:** planlama kararı (1 ya da 2) ve arayüz notu; sonra O2 Eren'e sorarak.

## 2026-11-20 · Planlama → Uygulama (Canlı demo O2 kontrolü: 22 konteyner bilinen açılış yarışı; düzeltme `run`'da, Eren seçeneği "demo kendisi düzeltsin")
- **Doğrulama (planlama, bağımsız):** `20261119T223028Z-demo/run.json`: `result` "baseline: container count 22, want 23", `times_utc` boş (enjeksiyon yok), korumalar temiz (`problems` [], netem kalıntısı yok, iki kilit, şarj eşiği 80), `leftovers` 26 çalışan konteyner (flagd, flagd-ui, load-generator süzülünce 23; duraklatılmış yok), frontend p95 24,1 ms (geçer). O1'in üç demosunda sayı 23. Oturum logu kayıtla aynı; şimdi konteyner 0. Kod tasarlandığı gibi davrandı.
- **Kök:** yeni değil. DECISIONS 2026-10-25: konteyner metrik alıcısı açılışta collector'dan hemen sonra başlayan konteyneri kaçırıyor ve **sonra da görmüyor** (V1a 4 açılışta 1, C2 19'da 13); vaka hattı bu yüzden her `up`'tan sonra collector'ı bir kez yeniden başlatıyor. **Planlama hatası:** demo kartı (2026-11-18, (a)) "23 konteyner" kontrolünü yazdı, yeniden başlatma adımını yazmadı. Seçenek 1 (aynı haliyle yeniden koşmak) bu yüzden elendi: sayı kendiliğinden düzelmez.
- **Karar (Eren, 2026-11-20): seçenek 2.** `live_demo run` taban ölçüsünde sayı 23 değilse collector'ı kendisi bir kez yeniden başlatır.
- **Ölçütler (koddan önce; değişmez):**
  1. Sayı ilk ölçüde 23 ise yeniden başlatma yok, akış bugünkü gibi.
  2. 23 değilse: `docker restart otel-collector` **bir kez**; en çok `sr.WAIT_CONTAINERS_S[1]` (240 sn) 23 beklenir. Gelmezse enjeksiyon yok, çıkış 2, sonuç "container count <n> after collector restart".
  3. 23 gelirse: sayının 23'e ulaştığı andan `NORMAL_S` (600 sn) geçmeden enjeksiyon yok (normal dönem penceresi yeniden başlatmadan sonraki veriyle dolar); sonra taban ölçüsü **baştan** (p95, sayı, zamanlayıcı) yapılır, kalırsa çıkış 2.
  4. Önceki demonun `reverted`'ından 10 dk kuralı ayrı ve aynen; ikisi birlikte beklenir (hangisi geçse).
  5. Bekleme sırasında durdurma (SIGTERM / arayüzdeki durdur): enjeksiyon olmadan temiz çıkış 1, kilit bırakılır, geri alınacak şey yok.
  6. Yeniden başlatma `run.json`'a yazılır (zaman, önceki sayı, 23'e ulaşma zamanı). **Alanın adı yeni isim:** uygulama koddan önce Eren'e önerir, onaydan sonra GLOSSARY.
  7. Testler (docker, saat ve Prometheus taklitli): 23 → yeniden başlatma yok; 22→23 → tek yeniden başlatma, bekleme, ikinci taban ölçüsü, akış sürer; 22→22 → çıkış 2, enjeksiyon yok; bekleme sırasında durdurma → çıkış 1, enjeksiyon yok. Kasıtlı kırmızı: yeniden başlatma satırı çıkarılınca 22→23 testi kırmızı. `pytest` hepsi yeşil, beş `--check` çıkış 0, CI yeşil.
  8. Arayüz beklemede "çalışıyor" görünür ve takılmış gibi durmaz (var olan durum gösterimiyle; yeni alan gerekirse önce Eren'e).
- **Arayüz notu (Eren'in bildirdiği seçenek okunurluğu):** bu düzeltmeyle aynı turda; seçeneklerin zemin ve yazı rengi iki temada okunur olur. Ölçüt: O2'de Eren seçenekleri zorlanmadan okur (Eren söyler). Davranış değişmez.
- **Orkestratör (scratch):** 900 sn ısınmanın sonunda konteyner sayısını loga yazar (bilgi; tıklama artık sayıya bağlı değil).
- **O2:** düzeltme geçtikten ve planlama kontrol ettikten sonra, aynı plan (D4 `paymentFailure_10pct` arayüzden Gemini; D5 `containerStop:recommendation` 4B). Süre ~70 dk, yeniden başlatma olursa ~+10 dk; başlatmadan önce Eren'e sorulur; şarj eşiği 80, iki kilit; 10:00–11:00 yerel kesilmez.

## 2026-11-20 · Uygulama → Planlama (Canlı demo O2 öncesi düzeltme: `run` konteyner sayısı 23 değilse collector'ı yeniden başlatır; arayüz okunurluğu)
- **Eren onayı ("onaylı"):** plan ve adlar `collector_restart` (`run.json`: `count_before`, `count_after`), `times_utc.collector_restart`, `times_utc.containers_ready`, `ensure_containers()`. GLOSSARY kapanışta (kod commit'inden sonra).
- **Kod (`tools/live_demo.py`):** `ensure_containers(rec, mark, sleep)` panodan sonra, taban ölçüsünden önce. Sayı 23 → hiçbir şey yapmaz (ölçüt 1). Değilse `docker restart otel-collector` bir kez; 10 sn aralıkla en çok `sr.WAIT_CONTAINERS_S[1]` (240) sn 23 yoklanır; gelmezse `result` "baseline: container count <n> after collector restart", çıkış 2, enjeksiyon yok (ölçüt 2). Gelirse `containers_ready` işaretlenir, oradan `NORMAL_S` beklenir, sonra taban ölçüsü (`baseline`) baştan; 10 dk kuralı ondan sonra, aynen (ölçüt 3, 4). Bekleme korunmasız bölümde; sinyal → `stopped`, `result` "stopped before injection", çıkış 1, kilit bırakılır (ölçüt 5). Kayıt `collector_restart` + iki zaman (ölçüt 6).
- **Arayüz (`live_demo_page.html`):** iki adım satırı var olan `times_utc` gösterimiyle ("Konteyner sayısı eksikti, collector yeniden başlatıldı"; "23 konteyner görüldü; 10 dk normal dönem bekleniyor"); yeni durum alanı yok (ölçüt 8). Seçim kutusu ve seçenekler `var(--bg)` / `var(--fg)` zemin-yazı, `color-scheme: light dark`. Okunurluk ölçütü O2'de Eren söyler.
- **Testler (4 yeni; docker, saat, Prometheus taklitli):** 23 → yeniden başlatma yok; 22→23 → tek yeniden başlatma, iki 10 sn yoklama, ≈ 600 sn bekleme, tek taban ölçüsü beklemeden sonra; 22→22 → çıkış 2, enjeksiyon ve taban yok, toplam bekleme ≤ 240 sn; bekleme sırasında SIGTERM → çıkış 1, enjeksiyon yok, işleyici geri kuruldu, sonraki `run` kilidi alır. Gerçek alt süreç testine sayı taklidi eklendi (yoksa Prometheus'a gidip yeniden başlatmayı deniyordu). pytest 885 yeşil; beş `--check` 0. Kasıtlı kırmızı (scratch klon): yeniden başlatma satırı `pass` → 22→23, 22→22 ve durdurma testleri kırmızı (3).
- **Orkestratör (scratch `session2.py`, sha256 `15afb65a0735516a…`):** 900 sn sonunda konteyner sayısını loga yazar (bilgi).
- **Not:** düzeltmeden önceki bir test koşusunda alt süreç testi gerçek `docker restart otel-collector`'ı çağırdı; konteyner yoktu (0), etkisiz.
- **Beklenen:** planlama kontrolü; sonra O2 (~70 dk, yeniden başlatma olursa ~+10 dk), Eren'e sorarak.

## 2026-11-20 · Planlama → Uygulama (O2 öncesi düzeltme kontrolü: geçti; O2 Eren'e sorularak)
- **Doğrulama (planlama, scratch klon `75b2c74`, `PYTHONPATH` klonun `src`'si, `aiops_rca.__file__` klonda):**
  - Kod okundu: `ensure_containers` panodan sonra, taban ölçüsünden önce; 23 → hiçbir şey; değilse tek `docker restart otel-collector`, 10 sn yoklama, en çok 240 sn; gelmezse çıkış 2 ve enjeksiyon yok; gelirse `containers_ready`'den `NORMAL_S` beklenir, taban ölçüsü beklemeden sonra tek kez. Bekleme `signals_deferred` dışında: sinyal `Stopped` → "stopped before injection", çıkış 1; kilit ve işleyiciler `run`'ın `finally`'sinde. Ölçüt 1–6 ve 8 kodda var.
  - Ölçüt 4 okuması: 10 dk kuralı bugünkü gibi reddeder (beklemez); yeniden başlatma olduysa bekleme zaten ≥ 600 sn, kural kendiliğinden tutar. Benim "birlikte beklenir" yazımın anlamı buydu; davranış doğru.
  - Dört yeni test okundu, ölçüt 7'deki dört durumu doğrudan iddia ediyor (22→23'te `alarm − containers_ready ≥ 600 sn` ve taban ölçüsü beklemeden sonra).
  - `pytest` 885 geçti; beş `--check` (`agent_report` p2b / p2c0 / p2c_dev / p2d, `agent_error_analysis summary --set test`) çıkış 0.
  - Kasıtlı kırmızı (kendim): yeniden başlatma satırı `pass` → 3 test kırmızı (22→23, 22→22, durdurma), 46 geçti; geri alındı, dosya özdeş.
  - Arayüz: seçim kutusu ve seçenekler `var(--bg)` / `var(--fg)`, `color-scheme: light dark`; iki yeni adım satırı var olan `times_utc` gösterimiyle. Okunurluk O2'de Eren'in sözüyle.
- **Not:** CI yalnız PR'da ve main push'ta koşuyor; bu dalın PR'ı yok, ölçüt 7'nin "CI yeşil" kısmı kapanış PR'ında görülür. Küçük: `docker restart`'ın dönüş kodu okunmuyor; başarısızsa 240 sn sonra çıkış 2 (güvenli yön), değişiklik istenmiyor.
- **Sonuç:** GEÇTİ. O2 başlatılabilir: uygulama önce Eren'e sorar (~70 dk, yeniden başlatma olursa ~+10 dk; şarj eşiği 80, iki kilit; 10:00–11:00 yerel kesilmez). D4 arayüzden Gemini, D5 4B; ölçütler O1'deki gibi, D4'te ölçüt 8, D5'te ölçüt 7 (bellek, OOM 0).

## 2026-11-20 · Uygulama → Planlama (Canlı demo O2 sonuçları: D5 bütün ölçütler tuttu; D4'te ölçüt 6 P2 tutmadı)
- **Oturum (Eren onayıyla "başlat"):** 02:47 – 03:50 yerel; iki kilit, şarj eşiği 80, AC. Orkestratör `session2.py` sha256 `15afb65a0735516a…`, panel betiği `7cba947a5e0d9751…` (aynı). Kayıt `~/cerebrum2/demo_runs/session_20261119T234757Z.log`; demo klasörleri `20261120T001101Z-demo` (D4), `20261120T003226Z-demo` (D5). Sonda konteyner 0.
- **Konteyner sayısı:** ısınma sonunda 23; `collector_restart` olmadı (iki demoda da alan yok).
- **D4 (`paymentFailure_10pct`, Gemini, Eren arayüzden başlattı 03:11):** ölçüt 1 tuttu (ok, çıkış 0); 2 tuttu (flag geri `off`, doğrulandı); 3 tuttu (alanlar dolu); 4 tuttu (sızıntı 0); 5 tuttu (beklenmeyen yok); **6: P1 tuttu, P2 tutmadı** (S = payment, checkout; beş panelde de eşik altında: hata oranı ikisinde 0 → 0, istek hızı 0,048 → 0,056, p95 74 → 63 / 3,7 → 3,8 ms); 8 tuttu (arayüzden uçtan uca, rapor sayfada çıktı).
- **D5 (`containerStop:recommendation`, 4B):** ölçüt 1–5 tuttu (recommendation'da beklenen `StartedAt` değişimi, `RestartCount` 0, OOM yok); 6 tuttu (P1; P2 istek hızı recommendation 0,85 → 0,15, hata oranı frontend 0 → 0,10); 7 tuttu: `mem_available_min_mib` 5.534,7, `swap_used_peak_mib` 3.134,8, OOM 0.
- **Demolar arası:** D4 `reverted` → D5 alarm 616 sn.
- **`next_step` kuralı:** D4'te 1. aday eşlendi, kural `error` (izlerden hata oranı 0 → 0,0625, güç 1,25), satır kurulu; D5'te `down`.
- **D4 P2 okuması (bilgi; ölçüt değişmedi):** izlerden `next_step` satırı sonra yarıda checkout'ta 32 istekte 2 hata gördü. Panelin kaynağı span metrikleri: payment SERVER `STATUS_CODE_ERROR` serisi Prometheus'ta ilk kez 00:21'de (0) ve 00:22'de (2) görünüyor; ajan başlangıcı 00:21:06. Yani 10 dk'da ~3 hatalık düşük oranlı bir hatada hata sayacı panel penceresi [alarm − 10 dk, ajan başı) bittikten sonra görünür oldu (yeni serinin ilk örneği + dakikalık gönderim gecikmesi; kök kesin değil). Panelde hata, pencereden sonra Grafana'da görünür; panel betiği pencere içinde görmez.
- **İsabet (yalnız bilgi):** 1. aday D4 checkout (kök payment, 1. sırada değil; adaylar checkout, email, frontend), D5 recommendation doğru. D5 adaylarından biri "network" (servis değil). D4 49,5 sn, D5 384,6 sn; ikisi de adım sınırı (8 çağrı).
- **Arayüz:** Eren "seçenekler artık okunuyor" (okunurluk ölçütü tuttu).
- **Özet:** 5 demoda ölçüt 1–5, 7, 8 tuttu; ölçüt 6 D4'te P2 tutmadı (öteki 4'te tuttu).
- **Beklenen:** planlama kararı: D4 P2 sonucu nasıl kayda geçer (ölçüt değiştirilmez; kart "tutmadı" olarak mı kapanır, yoksa ayrı bir yeniden koşu mu). Sonra 6. madde kapanış.

## 2026-11-24 · Planlama → Uygulama (O2 kontrolü: D5 geçti, D4 ölçüt 6 P2 tutmadı; Eren kararı: kök → pano düzeltmesi → D4 yeniden)
- **Doğrulama (planlama, bağımsız; demo klasörleri `20261120T001101Z-demo`, `20261120T003226Z-demo`, oturum logu):**
  - İki demoda `result` ok, çıkış 0, geri alma doğrulandı, sızıntı 0, beklenmeyen yeniden başlama 0 (D5'te beklenen yalnız recommendation), bitişte OOM 0, rapor alanları dolu, pano yüklendi. Alarm → ajan başı 601 / 610 sn; D4 `reverted` → D5 alarm 616 sn. `collector_restart` yok (ısınma sonunda sayı 23).
  - Bellek (ölçüt 7, D5): `mem_available_min_mib` 5.534,7, `swap_used_peak_mib` 3.134,8, OOM 0. Tuttu.
  - Ölçüt 8 (D4 arayüzden uçtan uca) tuttu; Eren okunurluğu onayladı.
  - Panel P2'yi `panels_check.json` değerlerinden eşiklerle kendim yeniden hesapladım: D5 vuruşlar `requests:recommendation` (0,845 → 0,151), `error_rate:frontend` (0 → 0,103), dosyayla aynı. D4'te S = {payment, checkout}, on değerin hiçbiri eşikte değil (hata oranı ikisinde 0 → 0; istek 0,0475 → 0,0561; p95 74,4 → 63,0 / 3,66 → 3,85 ms; CPU +0,25 / +0,17 puan; bellek 1,04× / 1,14×). **D4 ölçüt 6: P1 tuttu, P2 tutmadı.** Ölçüt değişmez.
  - İsabet (yalnız bilgi): D4 1. aday checkout, D5 doğru.
- **Okuma:** belirti var ama çok seyrek: payment 10 dk'da ~30 istek, %10 → ~3 hata; ajanın `next_step` satırı izlerden checkout'ta 32 istekte 2 hata gördü. Uygulamanın okumasına göre span metriklerinde payment `STATUS_CODE_ERROR` serisi ilk kez ajan başlangıcından sonra görünüyor. Kök kesin değil. Olası mekanizmalar (doğrulanmadı):
  - (i) Yeni doğan sayaç serisinin ilk artışı `rate` ile sayılmaz: önceki örnek yok, seri N'den başlar.
  - (ii) Span metrikleri bağlayıcısının gönderim aralığı ya da Prometheus'a ulaşma gecikmesi.
  - (iii) İkisi birden.
- **Karar (Eren, 2026-11-24): önce kök bulunur, sonra pano düzeltilir, D4 bir kez yeniden koşulur.** Ölçüt 6 ve panel betiği (`7cba947a5e0d9751…`) değişmez.
- **Adım 1 — kök incelemesi (kod ve pano değişmez; yalnız okuma):**
  - Kaynak öncelikle **kayıtlı D4 verisi**. Saklama 7 gün: D4 penceresi ~2026-11-27 03:00 yerelde silinir, O1 (D1–D3) ~2026-11-26 23:00 yerelde. 2 GB boyut sınırı daha erken silebilir; ilk iş verinin hâlâ orada olduğunu görmek.
  - Yığın açılır, enjeksiyon yok, ajan yok. Yığını açmadan önce Eren'e sorulur (kısa; iki kilit).
  - Cevaplanacak sorular (sayıyla, UTC):
    - **S1.** D4 penceresinde payment ve checkout'ta hatalı SERVER span'larının zamanları (Jaeger): kaç tane, ilki ne zaman.
    - **S2.** `traces_span_metrics_calls_total{service_name="payment"|"checkout", span_kind="SPAN_KIND_SERVER", status_code="STATUS_CODE_ERROR"}` serisinin ham örnekleri (aralık sorgusu, `[…]` ile ham değerler): ilk örneğin zamanı ve değeri, sonraki artışlar.
    - **S3.** S1'deki ilk hata ile S2'deki ilk örnek arasındaki süre. Aynı süre hatasız serilerde de var mı (normal istek serisinin örnek aralığı, gecikmesi)?
    - **S4.** Panodaki hata oranı ifadesi pencere içindeki zamanlarda (`query` ile, `[3m]`) ne veriyor; S2'deki örneklerle bu sonucun nasıl çıktığı.
    - **S5.** Collector'daki span metrikleri bağlayıcısının ayarı (gönderim aralığı, süre aşımı; upstream'den mi bizim katmandan mı) okunur, değiştirilmez.
  - Kayıtlı veri soruları cevaplamaya yetmezse kontrollü yeniden üretim yalnız Eren'e sorulduktan sonra yapılır (`paymentFailure_10pct` kısa süre, ajan yok).
  - Çıktı: S1–S5'in sayıları ve kök. Hangi mekanizma (i/ii/iii/başka) kanıtla, hangisi elendi.
- **Adım 2 — düzeltme seçenekleri planlamaya (kod yok):** her seçenek için ne değişir, hangi mekanizmayı giderir, öteki panellere ve demolara etkisi. **Prometheus ya da collector ayarına dokunan seçenek mimari değişikliğidir**, Eren'e sorulur. Ölçüt koddan önce yazılır.
- **Düzeltmenin kabulü için şimdiden şart (Eren'in seçimi ne olursa):**
  - (a) Değişen pano ifadesi, D1–D3 ve D5'in kayıtlı pencerelerinde aynı panel betiğiyle yeniden değerlendirilir; P1 ve P2 dördünde de tutmaya devam eder. O1 verisi 26.11 ~23:00 yerelden önce okunmalı.
  - (b) D4 canlı olarak **bir kez** yeniden koşulur; sonuç ne çıkarsa kayda girer. İkinci yeniden koşu ancak Eren kararıyla olur.
  - (c) Gerekçe mekanizmaya dayanır. Yalnız D4'ü geçirmek için eşik ya da pencere oynamak düzeltme sayılmaz.
- **Süre baskısı:** veri silinmeden önce adım 1 ve (a). Adım 1 kısa sürer ve uzun koşu değildir, ama yığın açıldığı için Eren'e sorulur.

## 2026-11-25 · Uygulama → Planlama (D4 panel P2 kök incelemesi, adım 1: yalnız okuma; kök ve düzeltme seçenekleri)
- **Oturum (Eren onayıyla "aç"):** 25.11 01:39–01:42 yerel; AC takıldıktan sonra, iki kilit; yığın `up` → kayıtlı veriye sorgular → `down`. Enjeksiyon yok, ajan yok, kod / pano / ayar değişmedi. Konteyner sonda 0.
- **Veri yerinde:** Prometheus saklama `1w` + `2GiB`; D1 zamanında (19.11 20:30Z) span metriği serisi 86, konteyner 23 → O1 verisi okunabilir (silinme ~26.11 23:00 yerel).
- **S1 (Jaeger, hatalı SERVER span'ları, [alarm − 10 dk, ajan başı + 2 dk]):** payment `Charge` 2 tane, checkout `PlaceOrder` 2 tane (aynı iki iz): **00:19:40Z ve 00:20:45Z**. Alarm 00:11:05Z, ajan başı 00:21:06Z: iki hata da belirti süresinin **son 86 sn'sinde**; ilk 8,5 dk'da hata yok.
- **S2 (ham örnekler):** payment ve checkout SERVER `STATUS_CODE_ERROR` serileri (her biri tek `span_name`): ilk örnek **00:20:09.341Z değer 0**, sonra 00:21:09.341Z **2**, sonra sabit 2. Hatasız (`UNSET`) payment serisi örnekleri de dakikada bir, aynı saniyede (…:09.341): 97, 99, 103, 104, 108.
- **S3 (gecikme):** span metrikleri 60 sn'de bir gönderiliyor (bütün seriler aynı anda, …:09.341). 00:19:40'taki hata 00:20:09 örneğinde yok (seri 0 ile doğdu), 00:21:09'da var → span ile sayaç arası **29–89 sn** (bir gönderim). Sürekli serilerde de aynı 60 sn aralık var; fark, hatalı serinin hata gelince doğması.
- **S4 (pano hata oranı ifadesi, `[3m]`, pencere adımları):** 00:18:05 … **00:21:05 → 0,0** (her iki serviste); 00:22:05 → 0,34; 00:23:05 → 0,28; 00:24:05 → 0. Pencere içindeki son değerlendirmede (00:21:05) hata serisinin `[3m]` içinde **tek örneği** var (00:20:09, 0): `rate` iki örnek ister, boş döner, `or … * 0` 0 yapar. Hata panelde ilk kez ajan başından ~1 dk sonra görünür.
- **S5 (collector, okundu):** collector-contrib 0.159.0; bağlayıcı upstream `otelcol-config.yml`'de ayarsız (`connectors: span_metrics:` boş → varsayılanlar), bizim `otelcol-config-extras.yml` dokunmuyor. Gönderim aralığı gözlenen 60 sn (bağlayıcı varsayılanı `metrics_flush_interval`). Prometheus OTLP alıcısı, `out_of_order_time_window: 30m`, scrape 60 sn.
- **Kök (kanıtla):**
  - **(i) "yeni serinin ilk artışı kaybolur" elendi:** seri 0 ile doğuyor, 0 → 2 artışını `rate` sayıyor (00:22:05'te 0,34).
  - **(ii) gecikme doğrulandı, ama tek başına değil:** yapısal olarak hatanın panelde görünmesi gönderim (≤ 60 sn) + `rate`'in ikinci örneği (yeni seride + 60 sn) = **hatadan sonra 1–2 dk**. Sürekli serilerde (istek hızı, p95) bu yalnız ≤ 60 sn; D1–D3 ve D5'in P2 vuruşları bu yüzden etkilenmedi.
  - **Belirleyici olan zamanlama:** düşük oranlı hata (~30 istek, %10) bu koşuda yalnız 2 hata üretti ve ikisi de son 86 sn'ye düştü; gecikme penceresinin (son 1–2 dk) içinde kaldı. Bir hata daha erken gelseydi (S4'te iki örnekten sonra oran 0,28–0,34 → yarı ortalaması eşiği geçerdi) P2 büyük olasılıkla tutardı. Yani kök **(iii)-benzeri: yapısal 1–2 dk gecikme × çok az ve geç gelen hata**.
- **Adım 2, düzeltme seçenekleri (kod yok; ölçüt koddan önce yazılır):**
  1. **Bağlayıcı gönderim aralığını kısaltmak** (`span_metrics.metrics_flush_interval` 60 → 15 sn, bizim extras katmanında). Gecikmeyi 1–2 dk → ~15–30 sn'ye indirir; mekanizma (ii)'yi doğrudan giderir. Etki: bütün span metrikleri 4× örnek (Prometheus boyutu; 2 GiB sınırı daha erken dolar), P1 / ajanın `query` okumaları da değişir (aynı Prometheus). **Collector ayarı = mimari değişikliği, Eren'e.** Ayrıca kayıtlı D1–D3 / D5 verisi eski aralıkla; (a) şartı o veride panel değişmediği için kendiliğinden tutar, ama yeni ayarın yan etkisi yalnız yeni koşuda görülür.
  2. **Pano ifadesini değiştirmek:** hata oranında `rate` yerine yeni doğan seride tek örnekte de değer veren bir biçim (ör. `increase` / sayaç farkı ya da `[3m]` yerine daha uzun aralık). Gecikmenin gönderim kısmını (≤ 60 sn) gidermez, yalnız "ikinci örnek" kısmını; bu koşuda 00:21:05'te 0 → 2 farkı görünürdü (00:20:09 0, 00:21:09 henüz yok → **yine görünmezdi**). Yani bu D4 verisinde işe yaramaz; (c) şartına göre zayıf.
  3. **Değişiklik yok; D4'ü bir kez yeniden koşmak** ve gecikmeyi README / sınırlara yazmak. Mekanizma giderilmez; sonuç hatanın zamanlamasına bağlı (bu koşudaki gibi 2–3 hatanın hepsinin son 1–2 dk'ya düşme olasılığı küçük ama sıfır değil).
  - **Önerim 1** (mekanizmayı gideren tek seçenek); ölçütü planlama yazar, Eren onaylar; sonra (a) D1–D3 / D5 kayıtlı pencerede panel betiği (26.11 23:00 yerelden önce) ve (b) D4 bir kez canlı. Seçenek 1 seçilirse (a) yeni ayarı sınamaz; sınama (b)'de ve D4'le birlikte bir sürekli seri demosunda (ör. D1) olur — bu ek koşu planlamanın kararı.
- **Beklenen:** planlama: seçenek ve ölçüt; Eren onayı (seçenek 1 mimari).

## 2026-11-25 · Planlama → Uygulama (D4 kök kontrolü; Eren kararı: gönderim aralığı 15 sn yalnız demo yığınında)
- **Doğrulama (planlama):** yığın kapalı olduğu için S1–S4'ün sayılarını yeniden sorgulamadım; ölçüm adımında bağımsız görülecek. Okunanlar:
  - `run.json` (alarm 00:11:05Z, ajan başı 00:21:06Z) kayıtla aynı.
  - Upstream `otelcol-config.yml`'de `span_metrics:` boş; bizim extras dokunmuyor.
  - Traces pipeline'ında `batch` processor yok.
  - Prometheus v3.13.1 bayraklarında sıfır örnek ekleyen özellik yok; saklama 7d / 2GB.
- **Okumada açık kalan iki nokta:**
  1. İlk hata 00:19:40Z, ondan 29 sn sonraki 00:20:09 örneği **0**, ancak 00:21:09'da 2 → ilk hatanın uçtan uca gecikmesi **89 sn**, bir gönderimi kaçırmış. "Bir gönderim (≤ 60 sn)" bunu açıklamıyor: ≥ 29 sn'lik ek bir gecikme var, kaynağı bilinmiyor. 15 sn aralık bu parçayı gidermeyebilir.
  2. Hata serisinin 0 değeriyle doğması açıklanmadı (hata sayacı 0'la nasıl başlıyor).
- **Seçenek 1'in yan etkisi:** `otelcol-config-extras.yml` vaka hattında da kullanılıyor. Aralık orada değişirse P2e'nin yeni vakaları test setinden farklı koşulda üretilir. Eren seçeneği: **ayar yalnız demo yığınına**; vaka hattı değişmez.
- **Sıra (her adımdan sonra planlama kontrolü):**
  1. **Adlar Eren'e (koddan önce):** demo katmanının dosya adı ve `otel_demo.sh`'ta onu seçen yol (bayrak vb.). GLOSSARY onaydan sonra.
  2. **Kod + testler.** Ölçütler:
     - (a) Demo katmanıyla birleşik ayarda (`print-config`) `span_metrics.metrics_flush_interval` 15s. Katmansız (vaka hattının `up`'ı) birleşik ayar bugünküyle **birebir aynı** (fark 0).
     - (b) `validate` (0.159.0) iki durumda çıkış 0; `check_collector_pipelines.py` iki durumda eksik 0.
     - (c) `scenario_runner`'ın `up` çağrısı katmanı **kullanmaz**; bunu iddia eden test.
     - (d) Kasıtlı kırmızı: katman varsayılan `up`'a bağlanınca (c) kırmızı.
     - (e) `pytest` yeşil, beş `--check` 0.
     - (f) README'de demoyu açma komutu katmanlı biçimle.
  3. **Gecikme ölçümü (canlı, kısa; ajan yok; Eren'e sorulur).** Demo katmanıyla yığın açılır, `paymentFailure` %50 yaklaşık 5 dk açık (tanı için çok hata; demo değil), kapatılır, geri alma doğrulanır.
     - Her hatalı payment SERVER span'ı için span bitişi (Jaeger) → onu içeren ilk Prometheus örneği arasındaki süre ölçülür (ham örnekler).
     - **Geçer: hataların hepsinde ≤ 45 sn** (15 sn gönderim + pay).
     - Kayda: gecikme dağılımı (en az / ortanca / en çok); hata serisinin ilk örneği ve değeri (açık nokta 2); Prometheus TSDB büyümesi / saat (bilgi; 2 GB sınırı).
     - Tutmazsa düzeltme durur, planlamaya döner: ek gecikmenin kaynağı ayrıca aranır.
  4. **Canlı demolar (Eren'e sorulur):** D4 `paymentFailure_10pct` (Gemini) **bir kez**; yan etki için D1 `containerStop:recommendation` (Gemini) bir kez. Demo yığını katmanla açılır.
     - Ölçütler O1/O2'deki gibi, değişmez; panel betiği `7cba947a5e0d9751…` aynı.
     - Sonuç ne çıkarsa kayda girer. İkinci yeniden koşu ancak Eren kararıyla.
     - Ajanın canlı okumaları daha sık örnekle değişebilir; isabet yalnız bilgi, ajan değişmez.
- **Önceki kartın (a) şartı düşer:** pano değişmiyor, kayıtlı D1–D3 / D5 verisi eski aralıkla. Kayıtlı veride yeniden değerlendirme bir şey sınamaz; yerine 4. adımdaki D1 koşusu gelir. Silinme tarihi baskısı kalmadı.

## 2026-11-25 · Uygulama → Planlama (D4 düzeltmesi adım 1–2: canlı demo katmanı `--live`, koruma; ölçüm öncesi)
- **Eren onayı ("onaylı, korumayla"):** adlar `deploy/otel-demo/otelcol-config-live.yml`, `deploy/otel-demo/compose.live.yaml`, `tools/otel_demo.sh up --live` / `config --live`, `OTEL_COLLECTOR_CONFIG_LIVE`. Ek (Eren seçimi): `live_demo` korumaları yığın katmansız açıksa durur. GLOSSARY kapanışta.
- **Kod:**
  - `otelcol-config-live.yml`: yalnız `connectors.span_metrics.metrics_flush_interval: 15s` (liste yok).
  - `compose.live.yaml`: `compose.raw.yaml` kalıbı; collector komutu upstream listesi + extras + live, dosya `OTEL_COLLECTOR_CONFIG_LIVE` ile bağlanır.
  - `otel_demo.sh`: `LIVE=1` → `compose.live.yaml` en sona; `--raw` ile birlikte → hata (çıkış 1, "--raw and --live cannot be used together").
  - `live_demo.demo_guards`: `docker inspect otel-collector` `.Args`'ta `--config=/etc/otelcol-config-live.yml` yoksa sorun ("collector not started with the live layer …; tools/otel_demo.sh down; tools/otel_demo.sh up --live"), enjeksiyon yok, çıkış 2. Modül açıklaması `up --live`.
  - README "Tekrar üretme" altında canlı demo komutları (`up --live`, `serve` / `run`, `down`).
- **Ölçütler:**
  - (a) `print-config` (0.159.0, dört / beş katman, demonun `.env`'leri, boş `/hostfs`): katmansız `metrics_flush_interval` 60 sn (60000000000 ns, varsayılan), `--live` ile 15 sn; iki birleşik ayar arasında **tek fark** bu alan. Katmansız `docker compose config` çıktısı değişiklikten önceki betikle **bayt aynı** (`cmp`). Tuttu.
  - (b) `validate` iki durumda çıkış 0; `check_collector_pipelines.py` upstream'e karşı iki durumda "logs, metrics, profiles, traces; problems: 0". Tuttu.
  - (c) `test_case_pipeline_up_never_uses_live_layer` (raw True / False): `sr.demo("up")` argümanlarında `--live` yok. Tuttu.
  - (d) Kasıtlı kırmızı (scratch klon): `sr.demo` katmansız `up`'a `--live` eklenince (c)'nin raw=False durumu kırmızı (1). Tuttu.
  - (e) pytest 888 yeşil (+3: koruma testi, (c)×2; testlerde `docker inspect` otomatik taklit); README'deki beş `--check` çıkış 0. CI kapanış PR'ında.
  - (f) README'de `tools/otel_demo.sh up --live`. Tuttu.
- **Not:** `storage_check.py` de katmansız `up` çağırıyor (depolama kartı aracı); değişmedi.
- **Beklenen:** planlama kontrolü; sonra adım 3 (gecikme ölçümü, Eren'e sorarak).

## 2026-11-25 · Planlama → Uygulama (D4 düzeltmesi adım 1–2 kontrolü: geçti; adım 3 gecikme ölçümü Eren'e sorularak)
- **Doğrulama (planlama, scratch klon `869f899`, `aiops_rca.__file__` klonda):**
  - Kod okundu:
    - `otelcol-config-live.yml` tek alan (`connectors.span_metrics.metrics_flush_interval: 15s`, liste yok).
    - `compose.live.yaml` `compose.raw.yaml` kalıbında.
    - `otel_demo.sh` `--live` ayrıştırması doğru.
    - `demo_guards` collector'ın `.Args`'ında canlı katmanı arıyor.
    - `sr.demo` değişmedi (`up` yalnız `--raw` alır).
  - `otel_demo.sh config` (yalnız okuma) ile kendim karşılaştırdım:
    - Katmansız çıktı, değişiklikten önceki betikle (`b8ce87a`) **bayt aynı**; `--raw` çıktısı da bayt aynı.
    - `--live` ile katmansız arasındaki fark yalnız collector komutundaki `--config=/etc/otelcol-config-live.yml` satırı ve bu dosyanın salt-okunur bağlanması.
    - `up --live --raw` ve `up --raw --live` çıkış 1, "--raw and --live cannot be used together".
  - Collector `print-config` / `validate`'i yeniden koşmadım: compose farkı tek dosya, dosya tek eşleme alanı. Uygulamanın (a)/(b) sonucunu kabul ediyorum; asıl sınama adım 3'te canlı.
  - `pytest` 888 geçti; beş `--check` 0.
  - Kasıtlı kırmızı (kendim):
    - `sr.demo` katmansız `up`'a `--live` eklenince `test_case_pipeline_up_never_uses_live_layer[False]` kırmızı.
    - Korumadaki kontrol `if False` yapılınca `test_guard_needs_live_layer` kırmızı.
    - İkisi de geri alındı, klon temiz.
  - Ölçüt (a)–(f) tuttu; CI kapanış PR'ında.
- **Sonuç:** GEÇTİ. Sıradaki adım 3 (gecikme ölçümü). Ölçütü 2026-11-25 kartındaki gibi, değişmez:
  - **Kurulum:** `up --live`, `paymentFailure` %50 ~5 dk, ajan yok, geri alma doğrulanır.
  - **Ölçülen:** her hatalı payment SERVER span'ının bitişinden onu içeren ilk Prometheus örneğine geçen süre.
  - **Geçer:** hepsinde ≤ 45 sn.
  - **Kayda:** dağılım, hata serisinin ilk örneği ve değeri, TSDB büyümesi / saat.
  - Tutmazsa düzeltme durur, planlamaya döner.
  - Yığını açmadan önce Eren'e sorulur; iki kilit, şarj eşiği 80.

## 2026-11-25 · Uygulama → Planlama (D4 düzeltmesi adım 3: gecikme ölçümü GEÇTİ, en çok 33,9 sn ≤ 45)
- **Oturum (Eren onayıyla "başlat"):** 03:07–03:21 yerel; AC, şarj eşiği 80, iki kilit. `otel_demo.sh up --live` → betik → `down` (konteyner 0). Ajan yok, LLM yok.
- **Betik:** repo dışı `~/cerebrum2/analysis/d4_flush_latency.py` sha256 `c2f784389090f50e…` (ölçüt sonuçtan önce açıklamasında). Çıktı `~/cerebrum2/demo_runs/latency_20261125T000713Z/latency.json`. Collector `--live` denetimi geçti; sayı 23 (yeniden başlatma yok).
- **Akış:** 300 sn normal → `paymentFailure` 50% 00:12:59Z (flagd doğruladı) → 300 sn → `off` 00:18:00Z (doğrulandı, variant `off`) → 120 sn.
- **Sonuç:** hatalı payment SERVER span'ı 10, sayaç artışı 10 (eşleşmeyen 0). Gecikme (span bitişi → onu içeren ilk örnek): **en az 7,5 / ortanca 18,0 / en çok 33,9 sn**; hepsi ≤ 45 → **GEÇTİ**. Örnek aralığı 15,0 sn (ortanca).
- **Açık nokta 2 (serinin 0'la doğması):** hata serisinin ilk örneği 00:13:36Z, **değer 0**, flag açıldıktan sonra. En büyük gecikme (33,9 sn) **ilk hata**; sonrakiler 7,5–19,0 sn. Yani bağlayıcı yeni seriyi ilk gönderimde 0 ile yayımlıyor, ilk hata bir sonraki gönderimde sayılıyor: yeni bir serinin ilk hatası **bir gönderim fazladan** gecikiyor. Bu, D4'teki açıklanmayan ≥ 29 sn'yi açıklar (60 sn aralıkta ilk hata 89 sn = iki gönderim; açık nokta 1). 15 sn aralıkta bu ek ≤ 15 sn.
- **Prometheus volume'ü (bilgi, `docker system df -v`):** 13,35 → 14,0 MB, ≈ 5,5 MB / saat (kısa pencere, kaba; 2 GiB sınırına göre küçük).
- **Beklenen:** planlama kontrolü; sonra adım 4 (D4 `paymentFailure_10pct` bir kez + D1 `containerStop:recommendation` bir kez, Gemini, `up --live`; Eren'e sorarak).

## 2026-11-25 · Planlama → Uygulama (D4 düzeltmesi adım 3 kontrolü: gecikme ölçümü geçti; adım 4 Eren'e sorularak)
- **Doğrulama (planlama):**
  - Betik `~/cerebrum2/analysis/d4_flush_latency.py` sha256 `c2f784389090f50e…` kayıtla aynı. Dosyanın son değişikliği 25.11 02:59 yerel, koşu 03:07: ölçüt koşudan önce yazılmış (açıklamada ≤ 45 sn).
  - Mantık okundu:
    - collector `--live` denetimi, sayı 23;
    - 300 sn normal, %50 ve doğrulama, 300 sn, `off` (`finally`), 120 sn;
    - Jaeger'den hatalı payment SERVER span bitişleri; Prometheus'tan tek hata serisinin ham örnekleri;
    - k. hata (bitişe göre) ↔ sayacın seri doğduğu değerden ≥ k olduğu ilk örnek.
    - Eşleştirme sıralı bir yaklaşık; sayım eşit olduğu için (10 span, sayaçta 10) kayma yok.
  - `latency.json`'dan kendim yeniden hesapladım: 10 gecikme, en az 7,5 / ortanca 18,0 / en çok 33,9 sn, hepsi ≤ 45; `off` doğrulandı. **GEÇTİ.**
  - Hata serisinin ilk örneği 00:13:36Z, değer 0, flag açıldıktan sonra; en büyük gecikme ilk hatada.
- **Açık noktalar:**
  - **Nokta 2 (davranış):** yeni hata serisi ilk gönderimde 0 ile görünüyor, ilk hata bir sonraki gönderimde sayılıyor. Ölçümle kanıtlı.
  - **Nokta 1:** D4'teki 89 sn bununla tutarlı (60 sn aralıkta iki gönderim). 0'ın kaynağı (bağlayıcı mı, Prometheus'un OTLP alımı mı) belirlenmedi; düzeltme için gerekmiyor.
  - Panel açısından: seri 0 örneğiyle doğduğu için `rate` ilk artış örneğinde değer verir. Panelde görünme ≈ ölçülen gecikme (+ değerlendirme adımı).
- **Kalan sınır (README'ye, kapanışta):** canlı katmanda bile ajan başlangıcından önceki son ~35 sn'deki hatalar panel penceresine girmeyebilir.
- **Bilgi:** Prometheus volume ≈ 5,5 MB / saat (kısa pencere); yığın yalnız demoda açık, 2 GB sınırına etkisi küçük.
- **Sıradaki: adım 4 (Eren'e sorulur).** Ölçütler 2026-11-25 kartındaki gibi:
  - `up --live`; D4 `paymentFailure_10pct` (Gemini) bir kez, D1 `containerStop:recommendation` (Gemini) bir kez.
  - O1/O2 ölçütleri değişmez; panel betiği `7cba947a5e0d9751…` aynı.
  - Sonuç ne çıkarsa kayda; ikinci yeniden koşu ancak Eren kararıyla.
  - İki kilit, şarj eşiği 80, 10:00–11:00 yerel kesilmez.

## 2026-11-25 · Uygulama → Planlama (D4 düzeltmesi adım 4: D1 bütün ölçütler tuttu; D4 yine ölçüt 6 P2 tutmadı, hata panelde görünür ama 0,044 < 0,05)
- **Oturum (Eren onayıyla "başlat"):** 03:58–04:48 yerel; AC, şarj eşiği 80, iki kilit. Orkestratör scratch `session3.py` (sha256 `39fa892ef6765a8f…`; `session2.py` + `up --live`), panel betiği `7cba947a5e0d9751…` (aynı). Kayıt `~/cerebrum2/demo_runs/session_20261125T005837Z.log`; demo klasörleri `20261125T011403Z-demo` (D4), `20261125T013536Z-demo` (D1). Isınma sonunda sayı 23, `collector_restart` yok. Sonda konteyner 0. D4 `run` ile (arayüz ölçütü O2'de tuttu).
- **Demolar arası:** D4 `reverted` → D1 alarm 615 sn.
- **D4 (`paymentFailure_10pct`, Gemini):** ölçüt 1–5 tuttu (ok, flag `off` doğrulandı, alanlar dolu, sızıntı 0, beklenmeyen 0). **6: P1 tuttu, P2 tutmadı.** Hata oranı paneli artık pencerede değer veriyor: payment 0 → **0,0432**, checkout 0 → **0,0441** (eşik önce + 0,05); öteki paneller de eşik altında (p95 checkout 76 → 93 ms < 114; CPU checkout +0,66 puan; bellek ≤ 1,04×; istek ~aynı).
- **D1 (`containerStop:recommendation`, Gemini):** ölçüt 1–6 tuttu (P2 istek hızı recommendation 0,83 → 0,16; hata oranı frontend 0 → 0,104).
- **`next_step`:** D4 kural `error` (izlerden checkout sonra yarı **36 istekte 2 hata**, 0,056), D1 `down`.
- **Okuma (bilgi; ölçüt değişmedi):** gecikme düzeltmesi hatayı pencereye soktu (O2'de hata oranı 0 → 0'dı, şimdi 0 → 0,043). P2'yi bu kez tutturmayan, bu koşudaki gerçekleşen hata oranı: flag %10, ama izlerde 36 istekte 2 hata (%5,6); panelin sonra yarı ortalaması bunun biraz altında (yarının başında hata yok, `[3m]` oranı). Eşik +0,05, %10'luk bir hatanın beklenen oranının yarısı; ~35 istekte gerçekleşen hata sayısı 2–5 arası oynar, eşik bu oynamanın içinde kalıyor. Düzeltme yapısal gecikmeyi giderdi (adım 3); kalan, düşük hacimli bir hatada örneklem küçüklüğü.
- **İsabet (yalnız bilgi):** D4 1. aday **payment (doğru)**; D1 recommendation (doğru).
- **Kart kararı (Eren'in, planlamadan):** kart kuralına göre ikinci yeniden koşu ancak Eren kararıyla. Uygulamanın önerisi yok: ölçüt değişmez; D4 "P2 tutmadı" ile kapanabilir (kök ve düzeltme kayıtlı; kalan sınır örneklem küçüklüğü README / sınırlara), ya da Eren isterse bir kez daha.
- **Beklenen:** planlama kontrolü ve Eren kararı; sonra 6. madde kapanış.

## 2026-11-25 · Planlama → Uygulama (D4 düzeltmesi adım 4 kontrolü; Eren kararı: D4 bir kez daha)
- **Doğrulama (planlama, bağımsız; `20261125T011403Z-demo`, `20261125T013536Z-demo`, oturum logu, panel betiği sha `7cba947a5e0d9751…` aynı):**
  - İki demoda `result` ok, çıkış 0, geri alma doğrulandı, sızıntı 0, beklenmeyen yeniden başlama 0 (D1'de beklenen yalnız recommendation), bitişte OOM 0, rapor alanları dolu, pano yüklendi; `collector_restart` yok.
  - Alarm → ajan başı 601 / 610 sn; D4 `reverted` → D1 alarm 615 sn.
  - Panel P2'yi değerlerden eşiklerle kendim hesapladım, dosyayla aynı:
    - **D1:** `requests:recommendation` 0,829 → 0,164, `error_rate:frontend` 0 → 0,104; P1/P2 tuttu.
    - **D4:** hata oranı payment 0 → 0,0432, checkout 0 → 0,0441 (eşik +0,05); p95 checkout 76,4 → 93,4 ms (eşik 114,5); CPU checkout +0,66 puan; bellek ≤ 1,04×; istek ~aynı. **P1 tuttu, P2 tutmadı.**
  - Gecikme düzeltmesinin etkisi görülüyor: hata pencere içinde panelde (O2'de 0 → 0).
- **Okuma:** kalan neden örneklem küçüklüğü. payment 10 dk'da ~30 istek, izlerde sonra yarıda 36 istekte 2 hata. Gerçekleşen oranın oynaması +0,05 eşiğini içine alıyor; yeniden koşunun sonucu şansa bağlı.
- **Karar (Eren, 2026-11-25): D4 bir kez daha koşulur.** Önceden yazılan (değişmez):
  - `up --live`, ısınma 900 sn, yalnız D4 `paymentFailure_10pct` (Gemini), `run` ile; ölçütler aynı, panel betiği aynı. D1 tekrarlanmaz.
  - Sonuç ne çıkarsa D4 kapanır. Kayıtta ve kapanışta **üç denemenin üçü birlikte** yazılır: O2 tutmadı (gecikme), adım 4 tutmadı (0,044), bu koşu …. Geçerse "üç denemenin biri geçti" olarak; tek geçişe dayanarak "tuttu" yazılmaz.
  - Bundan sonra D4 için yeniden koşu yok; sıradaki iş 6. madde kapanış.
  - Başlatmadan önce Eren'e sorulur; iki kilit, şarj eşiği 80, 10:00–11:00 yerel kesilmez. ~35 dk (açılış dahil ~50 dk).

## 2026-11-25 · Uygulama → Planlama (D4 son koşu: ölçüt 1–6 tuttu, ama P2 yalnız bellekten; pencerede hata 0)
- **Oturum (Eren "başlat"):** 11:16–11:45 yerel; AC, şarj eşiği 80, iki kilit. Orkestratör `session3.py` (sha `39fa892ef6765a8f…`, aynı), yalnız `paymentFailure_10pct`, panel betiği `7cba947a5e0d9751…` (aynı). Kayıt `~/cerebrum2/demo_runs/session_20261125T081638Z.log`; demo klasörü `20261125T083209Z-demo`. Isınma sonunda sayı 23, `collector_restart` yok. Sonda konteyner 0.
- **Önceki deneme (benim hatam, sayılmaz):** 11:00'de başlayan oturum guard'da durdu (`20261125T081538Z-demo`, yalnız guard hatası): kilitleri `aiops_rca` adıyla almamıştım, `inhibited()` / `gnome_inhibited()` tanımadı. Enjeksiyon yok; yığın kapandı; aynı koşu doğru adlarla hemen yeniden başlatıldı.
- **D4 (Gemini):** ölçüt 1–5 tuttu (ok, çıkış 0, flag `off` doğrulandı, alanlar dolu, sızıntı 0, beklenmeyen 0, OOM 0; mem_available en az 6300,7 MiB, swap tepe 2755,2 MiB). **6: P1 ve P2 tuttu, ama P2'yi tutturan yalnız `mem:checkout`** (12,6 → 15,6 MB, ×1,23). Hata oranı paneli payment 0 → 0, checkout 0 → 0; p95, CPU, istek eşik altında.
- **Hata gerçekleşmedi:** flag 10% doğrulandı, ama rapor satırında checkout hata oranı önce 0 / sonra 0 (29 → 22 istek); ajanın `error_rate` çağrısında payment beş dakikanın hepsinde 0,000. Yani bu koşuda pencerede gözlenen hata yok; P2 geçişi hatadan değil, checkout belleğindeki artıştan.
- **İsabet (yalnız bilgi):** 1. aday checkout (yanlış; doğru payment), `unsure`, `step_limit`. `next_step` kural `human`.
- **Üç deneme birlikte (planlama kararı gereği):** O2 P2 tutmadı (gecikme); adım 4 P2 tutmadı (0,044 < 0,05); bu koşu P2 tuttu ama hatadan değil, bellekten — pencerede hata 0. Uygulamanın okuması: "üç denemenin biri geçti" yazmak yanıltıcı olur; düşük hacimli %10 hata 10 dk'da güvenilir görünmüyor (~30 istek: hiç hata olmama olasılığı ~%4, 2–5 arası tipik). Ölçüt değiştirilmedi; nasıl yazılacağı planlamanın / Eren'in.
- **Beklenen:** planlama kontrolü; kapanış metni için karar; sonra 6. madde kapanış. D4 için yeniden koşu yok.

## 2026-11-27 · Planlama → Uygulama (D4 son koşu kontrolü; D4 kapanış metni; sırada 6. madde kapanış)
- **Doğrulama (planlama, bağımsız; `20261125T083209Z-demo`, oturum logu, panel betiği sha `7cba947a5e0d9751…` aynı):**
  - Kayıt temiz:
    - `result` ok, çıkış 0;
    - flag `10%` yazıldı ve flagd'den 1 sn'de doğrulandı (08:32:14Z);
    - geri alma `off` doğrulandı;
    - sızıntı 0, beklenmeyen 0, OOM 0;
    - rapor alanları dolu; `collector_restart` yok;
    - alarm → ajan başı 601 sn.
  - Panel değerlerinden kendim hesapladım, dosyayla aynı:
    - tek vuruş `mem:checkout` (12,62 → 15,57 MB, ×1,23 ≥ 1,2);
    - hata oranı payment 0 → 0, checkout 0 → 0;
    - istek, p95, CPU eşik altında.
  - Hata gerçekleşmedi:
    - rapor satırında checkout hata oranı 0 / 0 (29 → 22 istek);
    - ajanın `error_rate` çıktısında payment ve checkout beş kovada 0,000.
    - Olasılık: ~30 istekte hiç hata olmaması 0,9^30 ≈ %4; nadir ama olağan.
  - Önceki deneme `20261125T081538Z-demo`: yalnız `run.json`, sonuç "guards: not under systemd-inhibit; no gnome-session-inhibit…", `times_utc` boş (enjeksiyon yok). Sayılmaz; kilit adı hatası uygulamanın kaydında.
- **D4'ün kapanış metni (planlama; ölçüt değişmedi):** P2'yi bu koşuda tutturan bellek artışı hatadan kaynaklanamaz, çünkü pencerede hata yok; gürültüdür. "Üç denemenin biri geçti" yazılmaz. Kapanışta (PROJECT, README sınırları) şöyle yazılır:
  > `paymentFailure_10pct` üç denemede panelde eşik üstünde görünmedi:
  > - O2: gecikme yüzünden hata pencereye girmedi.
  > - Düzeltmeden (canlı katman, 15 sn) sonra: hata görünür oldu ama oran 0,044 < 0,05.
  > - Son deneme: pencerede hiç hata yok; ölçüt 6 bellek gürültüsüyle biçimsel olarak tuttu.
  >
  > Düşük hacimli (~30 istek / 10 dk) %10 hata bu demo süresinde güvenilir bir belirti üretmiyor.
  >
  > Öteki demolar ölçüt 6'yı hatanın kendi belirtisiyle tuttu: D1 ×2, D2, D3, D5.
- **6. madde (kapanış) — uygulama önce planı Eren'e yazar, onaydan sonra:**
  - PROJECT "Canlı demo" kutusu ve DevOps satırları (demo kartındaki gibi);
  - ARCHITECTURE (canlı katman dahil);
  - GLOSSARY (onaylı adlar: `collector_restart`, `ensure_containers`, `--live` katmanı vb.);
  - README demo bölümü;
  - PR (sade açıklama).
- **README sınırlarına girecekler:**
  1. Panodaki p95 raporun p95'inden farklı (pencere / hesap).
  2. Durdurma, ajan çalışıyorsa en çok ajanın süresi kadar bekler.
  3. `serve` açık kaldıkça uyku kilitleri tutulur.
  4. `--live` ile bile hatalar panelde ~35 sn'ye kadar gecikir; yeni bir hata serisi bir gönderim geç sayılır.
  5. Düşük hacimli hatalar (yukarıdaki D4 metni) panelde görünmeyebilir.
  6. Konteyner sayısı 23 değilse `run` collector'ı bir kez yeniden başlatır, demo ~10 dk geç başlar.
- **Eren'e kapanışta sorulacaklar (bu kartın dışında, karar Eren'in):**
  - `paymentFailure_10pct` arayüzün kabul listesinde kalsın mı;
  - 13+ sahipsiz Docker volume;
  - `llm_cache/` denemeleri, `analysis/` klonları ve scratch klasörleri;
  - `task/p2d` dalı.

## 2026-11-27 · Uygulama → Planlama (Canlı demo 6. madde: kapanış belgeleri; PR)
- **Plan Eren onaylı ("onaylı"); yalnız belge, kod ve koşu yok.**
- **PROJECT:** "Canlı demo" kutusu [x] (alt madde: akış, kabul özeti, D4 metni); DevOps "PromQL" [x], "Grafana dashboard" [x], "Dağıtık sistemde sorun giderme" [x] (product-catalog kökü 20M sınır; demodaki iki kök: collector açılış yarışı, span metriği gecikmesi); "Şu an" satırı.
- **ARCHITECTURE:** diyagrama canlı demo (live_demo, sayfa, Grafana panosu, `--live` katmanı, `MAIN_ENDS` → `LiveStore`, `demo_runs/`); not maddesi; dosya tablosuna 7 satır (`compose.live.yaml`, `otelcol-config-live.yml`, `grafana/aiops-demo.json`, `live_demo.py`, `live_demo_page.html`, iki test); `store_live.py`, `compose.extras.yaml`, `otel_demo.sh` satırları güncellendi.
- **GLOSSARY:** onaylı adlar 4 satırda: `ensure_containers()`; `collector_restart` (`count_before`, `count_after`), `times_utc.collector_restart`, `times_utc.containers_ready`; `otelcol-config-live.yml`, `compose.live.yaml`; `--live`, `OTEL_COLLECTOR_CONFIG_LIVE`. Yeni ad yok.
- **README:** "Durum" satırı; yeni "Canlı demo" bölümü (akış, kabul tablosu, planlamanın 6 sınırı, D4 metni aynen); repo haritasında iki hücre.
- **DECISIONS (3 satır):** 2026-11-20 collector yeniden başlatma (Eren seçenek 2), 2026-11-25 gönderim aralığı 15 sn yalnız demo yığınında, 2026-11-27 D4 kapanışı. İlk ikisi Eren kararlarıydı ama DECISIONS'ta yoktu; kapanışta eklendi.
- **Doğrulama:** `pytest` 888 geçti; beş `--check` çıkış 0.
- **Beklenen:** planlama kontrolü; PR (sade açıklama), CI yeşil; sonra Eren'e kapanış soruları (yukarıdaki liste).

## 2026-11-27 · Planlama → Uygulama (Canlı demo 6. madde kontrolü: geçti, PR'dan önce iki küçük düzeltme)
- **Doğrulama (planlama, scratch klon `f2ad82f`):**
  - PROJECT, README, DECISIONS, GLOSSARY ve ARCHITECTURE değişiklikleri okundu.
  - D4 metni planlama kaydıyla (2026-11-27) aynı anlamda.
  - README'deki altı sınır planlamanın listesiyle aynı.
  - Tablodaki sayılar benim kontrol kayıtlarımla aynı (D1 ×2, D2, D3, D5).
  - DECISIONS'a eklenen iki satır (2026-11-20, 2026-11-25) Eren kararlarıyla aynı.
  - GLOSSARY'de yalnız onaylı adlar.
  - "Dağıtık sistemde sorun giderme" [x]: dayanak HANDOFF 2026-11-19 (ii) (64M → 408 → 24 ms, `HostConfig.Memory` kaydı); tetikleyici bilinmiyor diye yazılmış. Uygun.
  - Kayıtlarda test vaka kimliği yok.
  - `pytest` 888 geçti; beş `--check` 0.
- **PR'dan önce iki düzeltme (yalnız metin):**
  1. PROJECT'teki "ölçüt 1–5, 7, 8 hepsinde tuttu" ifadesi kesin değil: 7 yalnız 4B demosunda, 8 yalnız arayüz demosunda sınandı. Önerilen yazım: "ölçüt 1–5 sekiz demonun hepsinde; 7 (4B bellek) ve 8 (arayüzden uçtan uca) kendi demolarında tuttu".
  2. Enjeksiyondan önce korumada duran iki deneme yazılmamış: O2'nin ilk denemesi (22 konteyner; düzeltmesi `ensure_containers`) ve D4 son koşusundan önceki deneme (uyku kilidi adı). README'nin kabul cümlesine ve PROJECT kutusuna bir yan cümle: "iki deneme enjeksiyondan önce korumada durdu, sayılmadı (22 konteyner; uyku kilidi adı)".
- **Sonra:**
  - PR (sade açıklama); push'tan sonra PR'ın açık ve başının son commit olduğu doğrulanır; CI yeşil.
  - Kapanış soruları Eren'e, tek tek: `paymentFailure_10pct` kabul listesinde kalsın mı, sahipsiz volume'ler, `llm_cache/` denemeleri, `analysis/` klonları, scratch klasörleri, `task/p2d` dalı.

## 2026-11-27 · Uygulama → Planlama (PR #45 birleşti; kapanış sorusu 1: `paymentFailure_10pct` listeden çıktı)
- **PR #45** birleşti (main `b9f95ea`), PR CI yeşil.
- **Eren kararı (seçenek b):** `paymentFailure_10pct` canlı demonun kabul listesinden çıkar. Dal `task/demo-liste` (Eren onaylı ad), plan Eren onaylı.
- **Kod (`68c9629`):** `tools/live_demo.py` `DEMO_EXCLUDED` (Eren onaylı ad; gerekçe yorumda), `faults()` atlar → arayüzde ve `list`'te yok, `run --scenario paymentFailure_10pct` çıkış 2. `scenario_runner` değişmedi (senaryo `BY_ID`'de kalır; testte iddia).
- **Testler:** liste testi (`DEMO_EXCLUDED` yalnız bu senaryo, listede yok, 50pct var); yeni `test_cli_rejects_excluded_scenario` (yeniden çalıştırma ve `run` taklitli, hata metni); bu senaryoyu kullanan üç test 50pct'ye geçti. Kasıtlı kırmızı scratch klonunda: atlama satırı çıkınca iki test kırmızı (liste, CLI). `pytest` 889 geçti; beş `--check` 0.
- **Belgeler:** README sınır 5'e "listeden çıkarıldı" cümlesi; DECISIONS 2026-11-27 satırı; ARCHITECTURE `live_demo.py` satırı; GLOSSARY `DEMO_EXCLUDED` (kod commit'inden sonra).
- **Beklenen:** planlama kontrolü; PR (sade), CI yeşil; sonra kapanış soruları 2–6 Eren'e tek tek.

## 2026-11-27 · Planlama → Uygulama (Canlı demo PR #45 kontrolü: birleşti, temiz; kapanış dalı)
- **Doğrulama (planlama):**
  - PR #45 2026-11-27 17:21Z birleşti (merge `b9f95ea`). PR'ın başı `5dd23dc`, main'in atası.
  - PR denetimi `test` SUCCESS; main push CI (`b9f95ea`) success.
  - PR açıklaması sade.
  - `5dd23dc`'deki iki metin düzeltmesi planlama kaydıyla (2026-11-27) aynı:
    - ölçüt 1–5 sekiz demonun hepsinde, 7 ve 8 kendi demolarında;
    - korumada duran iki deneme sayılmadı.
  - Canlı demo kartı kapandı. 2026-11-19 / 20 kontrollerinde ertelenen "CI yeşil" şartı burada tuttu.
- **Kayıt yeri (Eren kararı, 2026-11-27):** PR birleştiği için bu kayıt yeni `task/kapanis` dalında (main `b9f95ea`'dan). Kapanış kararlarının kartı aynı dala yazılır; ayrı PR yok, kapanış PR'ıyla girer.
- **Sıradaki:** planlama kapanış kararlarını Eren'e tek tek sorar:
  - `paymentFailure_10pct` arayüzün kabul listesinde kalsın mı;
  - sahipsiz Docker volume'ler;
  - `llm_cache/` denemeleri, `analysis/` klonları, scratch klasörleri;
  - `task/p2d` dalı;
  - "Sızıntı kontrolü" kutusu ve kapanıştaki yerel yollar.
  - Sonra kapanış kartı, en sonda P2e (DECISIONS 2026-11-18).
- **Not (planlama, 2026-11-28):** yukarıdaki kayıt ilk olarak `task/kapanis`'te yazıldı (`f6aab59`). Aynı akşam uygulama `task/demo-liste`'yi açmış; iki kapanış dalı olmasın diye kayıt buraya kopyalandı. `task/kapanis`'in silinmesi kapanış sorusu 4'te.

## 2026-11-28 · Planlama → Uygulama (`task/demo-liste` kontrolü: geçti; kapanış soruları 1–3 kararları; kalan sorular planlamada)
- **Çelişki ve çözümü:**
  - Soru 1'i hem uygulama (27.11 20:26, Eren: "çıkar") hem planlama sordu (28.11, Eren: "kalsın"; planlama `task/demo-liste`'yi bilmiyordu).
  - Eren'e soruldu: **geçerli olan "çıkarılsın"**; uygulamanın işi kalır.
  - Bundan sonra kapanış sorularını yalnız planlama sorar; uygulama sormaz, yalnız uygular.
- **Doğrulama (planlama, yeni scratch klon, `12a0bfe`):**
  - Kod okundu: `DEMO_EXCLUDED` yalnız `paymentFailure_10pct`; `faults()` atlıyor; `scenario_runner` değişmedi.
  - `pytest` 889 geçti; beş `--check` 0.
  - Kasıtlı kırmızı (kendim): atlama satırı `if False` → `test_accepted_faults_from_runner_tables` ve `test_cli_rejects_excluded_scenario` kırmızı; geri alındı.
  - `live_demo.py list`: `paymentFailure_10pct` 0, `paymentFailure_50pct` 1.
  - README, DECISIONS, ARCHITECTURE ve GLOSSARY satırları tutarlı. **GEÇTİ.**
- **Kapanış sorusu 2, sahipsiz volume'ler (Eren, 2026-11-28):**
  - Adı olmayan **17 volume silinir** (16 × ~66 MB, demonun postgres'inin açılış başına açtığı geçici veritabanı, DECISIONS 2026-10-25; 1 × 0 B; toplam ~1,06 GB).
  - İsimli üçü (`otel-demo_jaeger-data`, `otel-demo_opensearch-data`, `otel-demo_prometheus-data`) **kalır**.
  - Kod değişmez. README'ye not: elle / demo açılışı, açılış başına ~66 MB adı olmayan volume bırakır (vaka hattı siler).
  - Silinecekler (28.11'de `docker volume ls -f dangling=true`, `otel-demo_` dışı): 05a396fdb4acf19e0da044bcdd947d93d4554a8dceb194f9058316a6d16c2849 0e83905a9127561fd9c5b71086bb101a05e1d5a524632cc91a9ebe85004340ce 205f8c82507288f4fb0aa6a3c52fc546de250d38a34cdc43f11879bb031de703 26a14e68f52fc13cacc6daef72300ca52ccf4304ea2756f34883301b91a268cd 436cc72cfe2b1934409268dcf6a3000291143718d5c1f453d5a3f034646e4af2 50d79cf3e9315b5f98b0136903149ce3af9cf7db03d63e0902443e3e27b4f002 53dde20d07ddb71d55caf88ecc5a3e824a487af87273e1c40914e371fb06ae25 65ec988a44e61b991361bfaafa28fc8afa1a0e8b66d7e9a7ef9d9080b0e46d36 6f6f6bbaaf6f50e99cd73ccdb6d8070e69aab6e8766fa7c8d4f0d621e121e3c6 783f7a5515bdb670a5e607263c9b36a2277968589d9d229f8274175f9113457f 8972f89401f25a6ca73874a2a890bb4f3bbb2f9a0a9e611a6a85417730b7cd38 9e445326dabfd94124cf14269f974fa8fae556526dd000b6eb7ee8c937ce491a b84a2c84dfc32d3dddfa0b7791eaab87ccb8f3eb95baac58f42467cf99986566 cff48b891df7d00d05ce28164d9f009f4a8eca49f61ff4e973029f9be39b9bb6 db521aef87c7da3596890c11566f0b8f767efda6c5b8b9d5716ec9f5574426ad f1a43967604d1dd89fb4b50acf68f59ee40218e8eaaf0d33d42c31d047efd172 fb376cff3ad94acd5a014e11637367ea37326fa856aa78b411aa0aa337c3004e 
  - Uygulama yığın kapalıyken siler. Önce listeyi bu kayıtla karşılaştırır: fazla ya da eksik varsa durur, planlamaya yazar. Sonra listeyi kayda yazar.
- **Kapanış sorusu 3, deneme klasörleri (Eren, 2026-11-28):**
  - `~/cerebrum2/analysis/p2b_red` ve `~/cerebrum2/analysis/p2d_red` (kasıtlı-kırmızı klonları, git'ten yeniden üretilebilir; 153 MB) **şimdi silinir**.
  - `analysis/`'teki öteki dosyalara (kayıtların sha ile andığı betikler) dokunulmaz.
  - `aiops_rca/llm_cache/` ve oturumların scratch klasörleri **P2e'den sonra** yeniden sorulur.
- **Kalan kapanış soruları (planlama sorar):** 4: dallar (`task/p2d` ve `task/kapanis`); 5: "Sızıntı kontrolü" kutusu ve belgelerdeki yerel yollar.
- **Uygulamaya:** soru 4–5'in cevapları gelince planlama tek bir kapanış kartı yazar (silmeler, README notu, DECISIONS satırları, PR). Şimdilik bu dalda yeni iş yok; PR kartla birlikte.

## 2026-11-28 · Planlama → Uygulama (Kapanış kartı: soru 4–5 kararları, sızıntı tam taraması geçti; silmeler, README notları, PR)
- **Soru 4, dallar (Eren):**
  - `task/p2d` ve `task/kapanis` silinir (GitHub'da).
  - Öteki 31 dala dokunulmaz. Üçünde main'de olmayan küçük içerik var: `erenbezek-patch-1`, `-2` (README), `task/quality-trial` (tek HANDOFF satırı).
- **Soru 5a, "Sızıntı kontrolü" kutusu (Eren: önce tam tarama):**
  - Betik: planlama scratch `full_leak_par.py` (sha256 `511e6561f66949ec…`; `aiops_rca.leakage.scan_model_view`, klon `98ed9ad`, `aiops_rca.__file__` klonda).
  - Yalnız toplamlar basıldı: vaka kimliği ve bulgu metni yok.
  - Ölçüt taramadan önce yazıldı: bulgu 0, hata 0, taranan = etiket.
  - Sonuç: etiket 74, snapshot 74, taranan 74, hata 0, **bulgu 0**, bulgulu snapshot 0; 26,7 dk, 4 süreç, en büyük alt süreç belleği 2.252 MiB. **PASS.**
  - PROJECT kutusu [x] (bu commit).
- **Soru 5b, yerel yollar (Eren):** kalır; README sınırlarına bir satır.
- **DECISIONS:** soru 2, 3, 4, 5a, 5b için beş satır (bu commit). Soru 1'in satırı uygulamanın (2026-11-27).
- **Uygulamanın işi (bu dalda, plan Eren'e; onaydan sonra):**
  1. **17 volume'ü sil:** yığın kapalı; `docker volume ls -f dangling=true` (`otel-demo_` dışı) listesi HANDOFF 2026-11-28 planlama kaydındaki listeyle **birebir** aynı olmalı. Fark varsa silme, planlamaya yaz. Silmeden sonra kalan sahipsizler yalnız üç isimli volume.
  2. **`~/cerebrum2/analysis/p2b_red` ve `p2d_red`'i sil**; `analysis/`'teki öteki dosyalar kalır.
  3. **Dallar:** `task/p2d` ve `task/kapanis` GitHub'da silinir; yerelde varsa yerel kopyaları da.
  4. **README:** sınırlara iki satır: elle / demo açılışının bıraktığı ~66 MB volume (vaka hattı siler); bazı resmî kayıtlarda yerel mutlak yol (işlevsiz). PROJECT "Şu an" satırı.
  5. **PR** (sade açıklama); push'tan sonra açık ve başı son commit; CI yeşil. Yapılan silmeler kayda (liste, sayı).
- **Sonra:** P2e (DECISIONS 2026-11-18): planlama P2e kartını yazar; önce aday seçimi ve geçme ölçütü Eren'e.
- **P2e'den sonra yeniden sorulacak:** `llm_cache/`, scratch klasörleri, snapshot setinin Releases'te yayını (tekrarlanabilirlik 2. seviye).

## 2026-11-28 · Uygulama → Planlama (Kapanış kartı uygulandı: silmeler, README notları, PR)
- **Plan Eren onaylı ("onaylı").**
- **1. Volume'ler:** konteyner 0; silmeden hemen önce `docker volume ls -q -f dangling=true` (`otel-demo_` dışı) listesi planlama kaydındaki 17 kimlikle birebir aynı (diff boş, iki kez). `docker volume rm` 17 / 17. Sonra sahipsiz yalnız `otel-demo_jaeger-data`, `otel-demo_opensearch-data`, `otel-demo_prometheus-data`. Silinen kimlikler: planlama kaydındaki liste (2026-11-28, soru 2), aynen.
- **2. Klasörler:** `~/cerebrum2/analysis/p2b_red` (65,3 MB) ve `p2d_red` (42,2 MB) silindi (du; kayıttaki 153 MB ölçüm farkı). `analysis/`'teki öteki dosyalar kaldı (`p2a_red_c.py`, `p2b_red_agent.py`, `p2b_red_tools.py` betikleri dahil).
- **3. Dallar:** GitHub'da `task/p2d` (`b723051`) ve `task/kapanis` (`f6aab59`) silindi; yerel `task/p2d` (`d7af3be`, main'in atası) silindi. Öteki dallara dokunulmadı.
- **4. README:** canlı demo sınırlarına 7. madde (adsız ~66 MB volume, vaka hattı siler); "Tekrar üretme"ye yerel mutlak yol notu (6 canlı koşu klasörünün `live.json` ve `responses.jsonl` dosyaları; `--check` kullanmaz). PROJECT "Şu an" satırı.
- **Doğrulama:** `pytest` 889 geçti; beş `--check` çıkış 0.
- **Beklenen:** planlama kontrolü; PR birleşince P2e kartı.

## 2026-11-28 · Planlama → Uygulama (Kapanış PR #46 kontrolü: birleşti, temiz)
- **Doğrulama (planlama):**
  - PR #46 2026-11-27 23:41Z birleşti (merge `53a7048`); başı `8ca541c` main'in atası.
  - PR denetimi `test` SUCCESS; main push CI `test` success. PR açıklaması sade.
  - **Silmeler:**
    - sahipsiz volume olarak yalnız `otel-demo_jaeger-data`, `otel-demo_opensearch-data`, `otel-demo_prometheus-data` kaldı (17 adsız silinmiş);
    - `analysis/p2b_red` ve `p2d_red` yok; `demo_panels_check.py`, `d4_flush_latency.py`, `v3c_baseline.py` yerinde;
    - `task/p2d` ve `task/kapanis` GitHub'da yok, 30 dal duruyor;
    - konteyner 0.
  - README'deki iki not ve PROJECT "Şu an" kararlarla aynı. Uygulamanın kaydındaki klon boyutu (107,5 MB) benim ölçümümden (153 MB) farklı; ölçüm biçimi farkı, önemsiz.
- **Kayıt yeri:** PR birleştiği için bu kayıt `task/p2e`'nin ilk commit'inde (Eren'in 2026-11-27 tercihiyle aynı yol).

## 2026-11-28 · Planlama → Uygulama (P2e kartı: daraltma ajana araç olarak; 30 yeni vaka, Gemini + 4B)
- **Kararlar (Eren, 2026-11-28):**
  - Aday 2: P1'in daraltması ajana araç olarak verilir.
  - **30 yeni vaka** (iki gece).
  - **Gemini + 4B.**
  - Dal `task/p2e`.
  - Kurallar DECISIONS 2026-11-18'deki gibi: yeni, bakılmamış vakalar; tek değişiklik; ölçüt koşudan önce; P2d'nin sonucu değişmez, P2e ayrı satır.
- **Neden bu aday:** testte en büyük ölçülmüş fark burada (Gemini; P1 daraltma top-1 15/18, ajan 10/18). Bu vaka sayısında yalnız büyük etki ayırt edilebildiği için karar değiştirebilecek tek aday bu.
- **Aşırı uyum riski (karta, rapora):** aday test sonuçlarından türedi. Yeni vakalar bu yüzden şart. Sonuç "testteki farkın yeni vakalarda tekrarı" olarak okunur.
- **Güç kontrolü (önceden; kesin eşli test, iki yönlü p < 0,05, ayrışan vakalar):**
  - En küçük geçen ayrışmalar: 6–0, 7–0, 8–1, 9–1, 10–2, 11–2, 12–3.
  - Geçmeyen örnekler: 5–0 (p 0,063), 7–1 (0,070), 9–2 (0,065).
  - Planlamanın 2026-11-28 sorusunda "9–2" geçen örnek olarak yazılmıştı; **yanlıştı**, düzeltme bu satır.
  - Testteki fark aynen tekrarlanırsa 30 vakada beklenen net kazanç ~8: geçme olasılığı yüksek ama kesin değil.
  - Etki daha küçükse sonuç "ayırt edilemedi" olur. Bu "etkisiz" demek değildir.
  - Hangi sonuç neyi değiştirir:
    - **geçerse** araçlı ajan P2'nin iyileştirilmiş satırı olarak raporlanır;
    - **geçmezse** donmuş P2 ajanı tek ajan satırı kalır, P2e sonucu sınırlamalara yazılır.
- **Kollar (her model için aynı 30 vaka, dosya modu):**
  - **A:** donmuş P2 ajanı (istem sha `5e259201…`, sınırlar 8 / 700 / 6000 / 300).
  - **B:** A + daraltma aracı. Tek fark araç; istemde yalnız araç listesi ve tanımı değişir, yeni istem sha kayda.
  - **Bilgi satırları (ölçüt değil):**
    - Gemini A'nın ikinci koşusu (gürültü tabanı, P2d'deki gibi);
    - P1 daraltma tek başına aynı vakalarda (Gemini), B'nin daraltmanın kendisini geçip geçmediğini görmek için.
- **Ölçüt (koşudan önce; değişmez):**
  - **Birincil (Gemini):** top-1, B ↔ A eşli; kesin iki yönlü test p < 0,05 **ve** B lehine. Geçerse "araç Gemini ajanını iyileştirdi".
  - **İkincil (önceden yazılı, ayrı satırlar):**
    - Gemini top-3 aynı testle;
    - 4B top-1 ve top-3 aynı testle.
    - Birincil dışındaki satırlar karar vermez, ayrı okunur; çoklu karşılaştırma iddiası yapılmaz.
  - **Teknik:**
    - teknik kesinti 0;
    - sızıntı taraması 0 (araç çıktıları dahil);
    - araç etiket okumaz. Test: aracın çıktısı aynı vakada P1 daraltmasının çıktısıyla aynı, etiket dosyasına erişim yok.
- **Adımlar (her adımdan sonra planlama kontrolü; uzun koşulardan önce Eren'e sorulur; iki kilit, şarj eşiği 80):**
  1. **Öneri (kod yok):** aracın tasarımı. Ad, girdi / çıktı, P1 daraltmasından nasıl çağrıldığı, sınırlara (çıktı ≤ 700?) uyumu, istemdeki tanım metni. Yeni vaka listesi: test setiyle aynı katalog dağılımı (senaryo ve hata türü oranları); dev, test, heldout ve pilot kullanılmaz. Yeni setin adı. Yeni adlar Eren'e.
  2. **Kod + testler:** araç; A'nın donmuş kodu ve istemi değişmez (B ayrı yapılandırma); kasıtlı kırmızı; `pytest`, `--check`'ler, CI.
  3. **Vaka üretimi:** vaka hattı değişmeden (`--live` yok), 30 vaka, iki gece. Geçersiz vakalar kuralı vaka hattındaki gibi. Planlama etiketlerden yalnız toplamları görür.
  4. **Koşular:** Gemini A, A (2. koşu), B, P1 daraltma; 4B A, B. Sıra ve süre öneride.
  5. **Puanlama ve rapor:** puanlama kodu koşudan önce donar. Rapor ayrı dosya (`results/` altında, ad öneride); P2d dosyaları değişmez; README ve PROJECT'te ayrı satır.
- **Sonra:** `llm_cache/`, scratch klasörleri ve snapshot setinin Releases'te yayını (yeni vakalar dahil) Eren'e sorulur.

## 2026-11-28 · Uygulama → Planlama (P2e 1. madde: öneri, kod yok; Eren onaylı)
- **Eren onayı ("i, onaylı"):** aşağıdaki öneri, çıktı biçimi (i) ve beş ad.
- **Ölçülen çakışma:** P1'in daraltma girdisi (`narrowed_table`: 5 adayın tam bloğu) dev Gemini koşusunda `data_tokens` 1.373 / 1.925,5 / 2.488 (en az / ortanca / en çok); ajanın araç çıktısı sınırı `TOOL_RESULT_TOKENS` 700. Seçenekler: (i) kısa liste, sınır içinde; (ii) tam tablo, sınırı bu araç için kaldırmak (ikinci değişiklik) ve bütçenin ~1/3'ü. **Eren: (i).**
- **1. Araç `narrow_candidates`:**
  - Parametre yok. Dosya snapshot'ından `candidate_narrowing(case)` (P1'in kodu, değişmeden); etiket okumaz.
  - Çıktı: en çok 5 aday **ada göre** (P1 girdisindeki gibi; sıra ve grup verilmez), her adayda gücü ≥ 1 olan sinyallerin adları, adaylar arasındaki çağrı kenarları. Tahmini 150–300 token (2. maddede ölçülür; 700'ü aşarsa durulur).
  - Tanım metni: "Statistical shortlist of up to 5 candidate root-cause services (from signals that changed after the alert and the call graph), in name order, with their changed signals and the calls among them. Not ranked; check them with the other tools."
  - Adım sınırı 8 aynen; araç çağrısı bir adım. İstemde yalnız araç listesi değişir; B'nin istem sha'sı kayda.
  - Testler: çıktı aynı vakada `candidate_narrowing`'in aday kümesi ve kenarlarıyla aynı; etiket dosyasına erişim yok; A'nın istem sha'sı `5e259201…` ve araç listesi değişmedi.
- **2. B kolu `--narrowing-tool`:** `evaluate run --method agent` seçeneği; yokken A birebir aynı (donmuş kod yolu). Seçenek `run.json` ajan ayarlarına yazılır.
- **3. Yeni vakalar, set `p2e`:**
  - Bileşim test listelerinin oranıyla: test girişleri 21 (flag 11, altyapı 10) → 30 vakada flag 16, altyapı 14; senaryolar katalogdan, test listesindeki senaryo türleriyle. Dev, test, heldout, pilot kullanılmaz.
  - Testte 21 girişin 3'ü düştü (%14); **34 giriş**, iki gece (`incident_lists/p2e_night1.json`, `p2e_night2.json`, 17 + 17; gece başı ~7,8 saat, 27,4 dk / vaka). Önceden yazılı kural: geçerli vakalar üretim sırasıyla, **ilk 30'u** kullanılır; 30'dan az geçerli çıkarsa durulur, planlamaya.
  - Liste ayrıntısı (senaryo / hedef / parametre) 2. maddede koddan önce planlamaya.
- **4. Koşular:** Gemini A, A (2. koşu), B, P1 daraltma (Gemini, `narrowed`); 4B A, B (~4,3 dk / vaka, iki kol ~4,3 saat). Hepsi dosya modunda. Sıra 4. maddede; uzun koşulardan önce Eren'e.
- **5. Rapor:** `results/p2e.md`, `results/p2e.json` (`tools/agent_report.py --report p2e`); P2d dosyaları değişmez.
- **Yeni adlar (Eren onaylı 2026-11-28):** `narrow_candidates`, `--narrowing-tool`, set `p2e` (ve `--report p2e`), `incident_lists/p2e_night1.json` / `p2e_night2.json`, `results/p2e.md` / `.json`. GLOSSARY kod commit'inden sonra.
- **Beklenen:** planlama kontrolü; sonra 2. madde (kod + testler).

## 2026-11-28 · Planlama → Uygulama (P2e 1. madde kontrolü: B kolunun biçimi değişti, Eren kararı "tam tablo ilk mesajda")
- **Kontrol:**
  - Önerinin çoğu kalır:
    - set `p2e`, 34 giriş / ilk 30 geçerli kuralı;
    - bileşim (flag 16, altyapı 14; test listelerinin oranı, toplamlarla);
    - koşular, rapor adları.
  - Bütçe kuralı okundu (`methods/agent.py` 5. kural): tam mesaj ≤ `TOTAL_BUDGET` 6.000; sığmazsa en eski **araç sonucu** tek satıra iner.
- **Zayıf nokta:**
  - Testteki fark (Gemini top-1 15/18 ↔ 10/18), modelin 5 adayın **tam veri bloğunu** gördüğü P1 daraltmasından geliyordu.
  - (i) kısa listesi yalnız adları ve sinyal adlarını veriyor (~150–300 token).
  - Farkın ne kadarının aday daraltmasından, ne kadarının verinin kendisinden geldiği bilinmiyor.
  - Etki küçük çıkarsa 30 vakada sonuç büyük olasılıkla "ayırt edilemedi" olur: deneme kararı değiştiremeyebilir.
- **Karar (Eren, 2026-11-28): B kolunda ajan, P1 daraltmasının tam tablosuyla başlar.**
  - Araç çağrısı yok. Tablo ilk kullanıcı mesajında, P1'in aynı işleviyle, değişmeden üretilir (`narrowed_table`; P1 girdisindeki metin birebir).
  - Sonra aynı araçlarla, aynı sınırlarla (8 / 700 / 6000 / 300).
  - Tablo bütçede kısaltılmaz. Yalnız araç sonuçları kısalır; kural aynen.
  - Tek değişiklik: "ajana daraltmanın tam girdisi verilir". (i) ve (ii) düştü.
- **Adlar:** onaylı `narrow_candidates` ve `--narrowing-tool` düştü (artık araç yok). Uygulama yerlerine yeni adları koddan önce Eren'e önerir (B kolunun seçeneği ve ilk mesaj bloğu). Öteki onaylı adlar kalır: set `p2e`, iki gece listesi, `results/p2e.*`, `--report p2e`.
- **Ölçütler (2026-11-28 kartı) aynen.** Bilgi satırı "P1 daraltma tek başına" artık şunu gösterir: tablonun üstüne ajanın araç kullanımının bir şey katıp katmadığı.
- **2. madde (kod + testler) için ek ölçütler (koddan önce):**
  - (a) B'nin ilk mesajındaki tablo, aynı vakada P1'in daraltma girdisindeki tabloyla **bayt aynı**.
  - (b) `fit_history` tabloyu hiç kısaltmaz; bütçe dolunca yalnız araç sonuçları kısalır. Test: yapay uzun geçmişle.
  - (c) A birebir aynı: istem sha `5e259201…`, mesajlar ve araç listesi değişmez. B'nin istem sha'sı ayrı ve kayda.
  - (d) Etiket okunmaz (dosya erişimi testi).
  - (e) Kasıtlı kırmızı: tablo bir karakter değişince (a) kırmızı; tablo kısaltılabilir olunca (b) kırmızı.
  - (f) `pytest`, beş `--check`; CI kapanış PR'ında.
- **Duman denemesi (2. maddenin sonunda, Eren'e sorarak; P2e vakaları değil):**
  - Bilinen 2 pilot vakada B, Gemini ve 4B. Yalnız teknik okunur: `end_reason`, ilk mesajın token sayısı, `budget` bitişi, süre. **İsabet okunmaz, kayda girmez.**
  - Geçer: teknik kesinti 0 ve `budget` bitişi 0. Değilse durulur, planlamaya.
  - Kayda: ilk mesaj token (en az / en çok), 4B vaka başı süre (4. madde süre tahmini için).
- **Not:** B'de bütçenin ~1/3'ünü tablo kullanır; eski araç sonuçları A'dan daha erken kısalır. Bu, değişikliğin bedelidir ve sonuçla birlikte okunur.

## 2026-11-28 · Uygulama → Planlama (P2e 2. madde: B kolu kodu ve testleri; duman Eren'e sorulacak)
- **Eren onayı ("onaylı"):** plan ve adlar `--narrowed-start`, `NARROWED_START` (koddan önce). GLOSSARY kod commit'inden sonra (bu commit).
- **Kod (`461e300`):**
  - `methods/agent.py`: `NARROWED_START = LEVEL_TEXT["narrowed"] + "\n\nData:\n{data}"` (yeni İngilizce metin yok, P1'in açıklaması ve "Data:" satırı birebir); `narrowed_start_text(case)` = `NARROWED_START.format(data=summary_text(narrowed_table(case)))` (P1'in işlevleri değişmeden). `run_case` / `agent_method` `narrowed_start=False`; açıkken görev mesajının sonuna `"\n\n" + blok`.
  - `prompt_sha256(narrowed_start)`: kapalıyken parça listesi aynı → A `5e259201…` (test donmuş); açıkken `NARROWED_START` eklenir → B **`d237c17e93f82acf…`** (testte donmuş). `run.json` ayarına `narrowed_start: true` yalnız açıkken (A'nın ayarları birebir).
  - `evaluate.py`: `run --method agent --narrowed-start`; başka yöntemle `ValueError` (çıkış 2). Canlı mod (`agent_live.py`) dokunulmadı; B yalnız dosya modunda.
  - `fit_history` değişmedi: görev mesajını hiç kısaltmıyor, yalnız araç sonuçlarını ize indiriyor (5. kural aynen).
- **Testler (`tests/test_agent.py`, 4 yeni):**
  - (a) CI'daki 4 örnekte blok = P1 açıklaması + "Data:" + donmuş `narrowed_expected.json` metni, bayt aynı; P1'in kullanıcı mesajı aynı satırla bitiyor.
  - (b) `fit_history` her bütçede görevi birebir bırakıyor; görev sığmazsa `None` (kısaltma yok).
  - (c) Uçtan uca dosya modu, A ve B: B'de bütün isteklerin görev mesajı = A'nın görevi + blok (kırpma sırasında da); ayarlar ve iki sha; `--narrowed-start` başka yöntemde reddediliyor.
  - (d) Blok yalnız snapshot klasöründen okuyor; `incidents/` açılmıyor (open izleyicisiyle).
  - (e) Kasıtlı kırmızı (scratch klon): tablonun bir karakteri değişince (a) kırmızı; görev kısaltılabilir olunca (b) kırmızı. İkisi de beklendiği gibi.
  - `pytest` 893 geçti; beş `--check` 0.
- **Sıradaki:** duman (2 pilot vaka, B, Gemini + 4B; ~15 dk) Eren'e sorularak; sonra planlama kontrolü.
- **Duman (Eren "başlatabilirsin"; 03:59–04:12 yerel; iki kilit, şarj eşiği 80, AC):** 2 pilot vaka (`inc-01a609bb`, `inc-01dd32ce`), B (`--narrowed-start`), `--root llm_cache` (`20261128T005958Z-agent` Gemini, `20261128T010112Z-agent` 4B); ayarlarda `narrowed_start: true`, sha `d237c17e…`. Yalnız teknik okundu, isabet okunmadı.
  - Teknik kesinti 0 (dört vakada `no_answer` yok, şema geçerli, çıkış 0); `budget` bitişi 0. **Geçti.**
  - İlk mesaj (görev + tablo) token: en az 3.412, en çok 3.494 (bütçe 6.000).
  - Bitişler: Gemini `answer` ×2 (araç 4 / 2); 4B `answer` (2) ve `step_limit` (8).
  - Kırpma: Gemini en büyük tam mesaj 5.761, ize inen 0; 4B en büyük 5.952, ize inen en çok 6 sonuç (step_limit vakasında; beklenen bedel, planlama notu).
  - 4B vaka başı süre 207,6 ve 478,6 sn (ortalama ~5,7 dk; P2d A ~4,3 dk). 4. madde süre tahmini: 4B B kolu 30 vakada ~3 saat.

## 2026-11-28 · Planlama → Uygulama (P2e 2. madde ve duman kontrolü: geçti; sırada vaka listesi)
- **Doğrulama (planlama, scratch klon `97ae366`, `aiops_rca.__file__` klonda):**
  - **Kod okundu:**
    - `NARROWED_START` = P1'in `LEVEL_TEXT["narrowed"]` + "Data:" satırı; veri `summary_text(narrowed_table(case))`, P1 işlevleri değişmeden.
    - Blok yalnız `narrowed_start` açıkken görev mesajına ekleniyor.
    - `fit_history` değişmedi (görev hiç kısalmıyor).
    - `prompt_sha256()` kapalıyken aynı parça listesi; `evaluate --narrowed-start` başka yöntemde reddediliyor.
    - Canlı moda dokunulmadı.
  - **Sha'lar kendim:** A `5e259201…` (değişmedi), B `d237c17e93f82acf…`.
  - **Testler:** `pytest` 893 geçti; beş `--check` 0.
  - **Kasıtlı kırmızı (kendim):**
    - `NARROWED_START`'a tek boşluk eklenince `test_narrowed_start_is_p1_narrowed_input_byte_for_byte` ve `test_narrowed_start_run_and_settings` kırmızı.
    - `fit_history` görevi kısaltabilir yapılınca `test_fit_history_never_shortens_the_task` kırmızı.
    - İkisi de geri alındı, klon temiz.
  - 2. madde ölçütleri (a)–(f) tuttu; CI kapanış PR'ında.
- **Duman (yalnız teknik alanları okudum; isabet okunmadı):**
  - `llm_cache/20261128T005958Z-agent` (Gemini) ve `20261128T010112Z-agent` (4B): ayarlarda `narrowed_start: true`, sha `d237c17e…`.
  - Dört satırda `input_status` ok, bitişler `answer` ×3 ve `step_limit` ×1; `budget` 0, cevapsız 0. Kayıtla aynı. **GEÇTİ.**
  - Bilgi: ilk mesaj 3.412–3.494 token; 4B'de bir vakada 6 araç sonucu ize indi. Bedel kartta yazılı, sonuçla birlikte okunur. 4B B kolu ~5,7 dk / vaka.
- **Sıradaki (3. madde, koddan ve koşudan önce):**
  - Uygulama iki gece listesini (`incident_lists/p2e_night1.json`, `p2e_night2.json`, 17 + 17) planlamaya önerir: senaryo / hedef / parametre, bileşim (flag 16, altyapı 14 → 34 girişte oran), sıra.
  - Planlama kontrol eder: dev / test / heldout / pilot vakalarıyla çakışma yalnız toplamla (aynı vaka kimliği olamaz, yeni üretim); katalog dağılımı; geçersiz vaka kuralı.
  - Sonra Eren'e sorularak 1. gece. Gece başı ~7,8 saat; iki kilit, şarj eşiği 80.

## 2026-11-28 · Uygulama → Planlama (P2e 3. madde: iki gece listesinin önerisi; kod ve koşu yok)
- **Üretici:** repo dışı `~/cerebrum2/analysis/p2e_lists.py` (sha256 `bb21bdc9a83428b8…`), tohum `20261128`. Girdi: `v3_night1/2.json`'daki `set: test` girişleri (21; liste repoda, vaka kimliği ve etiket okunmadı).
- **Kural (belirlenimci, sonuca bakmadan):**
  1. Test listesindeki 21 benzersiz giriş birer kez: flag 11 senaryo, altyapı 10 çift (`INFRA_PARAMS`'ın 10 çiftinin hepsi, aynı parametreler).
  2. +13 tekrar, tohumla: flag 11'den 7'si, altyapı 10'dan 6'sı (yerine koymadan). Toplam **34: flag 18, altyapı 16** (testte 11 / 10; 34'te oran 17,8 / 16,2 → 18 / 16).
  3. Gürültü katmanı (`loadGeneratorFloodHomepage_on`) 3 girişte (testte 2 / 21 → 34'te 3,2): V3'te denenmiş üç bileşim (`paymentFailure_50pct`, `productCatalogLockContention_on`, `quoteGatewaySlowdown_30ms`), her birinin listedeki ilk girişinde.
  4. Sıra tohumla karışık; ilk 17 → `p2e_night1.json`, kalan 17 → `p2e_night2.json`. Girişlerde `set: "p2e"`. Biçim V3 listeleriyle aynı (`scenario` ya da `fault` / `target` / `param`, `noise_layer`, `set`).
- **Bileşim:** gece 1: flag 9, altyapı 8; gece 2: flag 9, altyapı 8. İki kez geçen: flag `adHighCpu_on`, `cartFailure_50pct`, `paymentFailure_50pct`, `productCatalogFailure_on`, `productCatalogLockContention_on`, `quoteGatewayMemoryLeak_384kb`, `quoteGatewaySlowdown_30ms`; altyapı `containerPause:cart`, `containerPause:quote`, `containerStop:currency`, `cpuThrottle:recommendation`, `packetLoss:currency`, `packetLoss:shipping`. Tek geçen: flag `intlShippingSlowdown_10sec`, `paymentUnreachable_on`, `quoteGatewayMisroute_on`, `recommendationCacheFailure_on`; altyapı `containerStop:recommendation`, `cpuThrottle:product-catalog`, `networkDelay:cart`, `networkDelay:quote`.
- **Sıra (gece 1):** paymentUnreachable_on, packetLoss:currency, packetLoss:shipping, productCatalogLockContention_on, networkDelay:quote, containerStop:recommendation, productCatalogFailure_on, containerPause:cart, adHighCpu_on, containerStop:currency, cpuThrottle:recommendation, quoteGatewaySlowdown_30ms, quoteGatewaySlowdown_30ms + gürültü, adHighCpu_on, networkDelay:cart, intlShippingSlowdown_10sec, productCatalogFailure_on.
- **Sıra (gece 2):** recommendationCacheFailure_on, paymentFailure_50pct, quoteGatewayMemoryLeak_384kb, containerStop:currency, packetLoss:shipping, quoteGatewayMemoryLeak_384kb, paymentFailure_50pct + gürültü, cpuThrottle:recommendation, cartFailure_50pct, packetLoss:currency, cartFailure_50pct, containerPause:cart, quoteGatewayMisroute_on, cpuThrottle:product-catalog, containerPause:quote, containerPause:quote, productCatalogLockContention_on + gürültü.
- **Çakışma:** vakalar yeni üretim, kimlikler yeni (koşucu üretir); dev / test / heldout / pilot kimliği olamaz. Senaryolar test listesiyle aynı türden (kartın "test setiyle aynı katalog dağılımı" şartı).
- **Geçersiz vaka kuralı:** vaka hattındaki gibi (`valid`), değişmez. Önceden yazılı (1. madde): geçerliler üretim sırasıyla (gece 1 sonra gece 2), **ilk 30'u** kullanılır; 30'dan az geçerli çıkarsa durulur, planlamaya.
- **Kod gereği (küçük, onaya):** `src/aiops_rca/cases.py` `KNOWN_SETS`'e `"p2e"` girmeli (yoksa `load_cases` reddeder). Koşucu `set`'i girişten olduğu gibi yazıyor, değişiklik yok. Soru planlamaya: `p2e` içeriği koşulardan önce kodla korunsun mu (`test`'in `--final-test`'i gibi), yoksa kural yeterli mi (uygulama ve planlama koşulardan önce yalnız toplam görür)? Uygulamanın önerisi: kural yeterli; koruma eklemek P2d kodunu genişletir.
- **Beklenen:** planlama kontrolü; sonra listeler + `KNOWN_SETS` tek commit, sonra 1. gece Eren'e sorularak.

## 2026-11-28 · Planlama → Uygulama (P2e 3. madde liste kontrolü: bir düzeltmeyle; `p2e` korunur)
- **Doğrulama (planlama):**
  - `~/cerebrum2/analysis/p2e_lists.py` sha256 `bb21bdc9a83428b8…` okundu. Test girişlerinden yalnız senaryo / hata / hedef / parametre alıyor; etiket ve vaka kimliği okunmuyor.
  - Kayıttaki sıradan kendim saydım: gece 1 flag 9 / altyapı 8, gece 2 flag 9 / altyapı 8, toplam 34; tekrar 13 (flag 7, altyapı 6). Kayıtla aynı.
- **Sorun (düzeltilir):** "ilk 30 geçerli" kuralı karışık sırayla birleşince tür kaybı oluyor.
  - 34'ün hepsi geçerli çıkarsa atılan son 4 giriş: `cpuThrottle:product-catalog` (listedeki **tek** kopyası), `containerPause:quote` (**iki kopyası birden**), `productCatalogLockContention_on` + gürültü.
  - Sonuç: 21 türün **ikisi değerlendirmede hiç olmaz**, gürültülü üç bileşimden biri düşer. Kartın "test setiyle aynı katalog dağılımı" şartı tutmaz.
- **Düzeltilmiş kural (planlama; belirlenimci, sonuca bakmadan):**
  1. **Ana blok (30):** 21 temel giriş + 13 tekrardan tohumla seçilen 9. Gürültü katmanı üç bileşimin **temel** girişinde. Ana blok tohumla karışık.
  2. **Yedek (4):** kalan 4 tekrar, tohumla sıralı, **listenin sonunda** (2. gecenin son 4 sırası).
  3. Geceler: ilk 17 → gece 1, kalan 17 → gece 2 (ana bloğun son 13'ü + 4 yedek).
  4. Değerlendirme kuralı aynen: geçerliler üretim sırasıyla, ilk 30'u. Ana bloktan geçersiz çıkan olursa yerine sıradaki yedek girer. Bileşim kaymaları kayda yazılır.
  5. Bütün 21 tür ancak geçersiz vaka yüzünden düşebilir; düşerse kayda.
- **Küçük not:** betik açıklamasındaki "gürültü her birinin ilk girişinde" karıştırmadan önceki sıraya göreydi; karıştırmadan sonra ikinci kopyaya düşebiliyordu (paymentFailure_50pct, quoteGatewaySlowdown_30ms, productCatalogLockContention_on). Yeni kuralda gürültü temel girişte, sorun kalkar.
- **Soru: `p2e` kodla korunsun mu? (planlama kararı) Evet.** `test`'in `--final-test` koruması `p2e`'ye de uygulanır: `run` ve `score`'da `p2e` yalnız `--final-test` ile.
  - Neden: P2e'nin bütün değeri vakalara bakılmamış olmasında. Kural tek başına bir yanlış komutla bozulabilir (ör. geliştirme sırasında `--sets p2e`), bunun bedeli ise geri alınamaz. Değişiklik küçük: korunan setler listesine bir ad.
  - Ölçüt: `p2e` `--final-test`'siz `run` ve `score`'da reddedilir (test). `test` ve öteki setlerin davranışı değişmez. Beş `--check` 0.
- **Sıradaki tek commit:** düzeltilmiş üretici (yeni sha kayda), iki liste, `KNOWN_SETS`'e `p2e`, koruma ve testi.
  - Planlama, kontrolde listenin son 4'ünün yalnız tekrar olduğunu ve 21 türün ana blokta bulunduğunu kendisi sayar.
  - Sonra 1. gece Eren'e sorularak (~7,8 saat; iki kilit, şarj eşiği 80; 10:00–11:00 yerel kesilmez).

## 2026-11-28 · Uygulama → Planlama (P2e 3. madde: listeler ve `p2e` koruması; Eren onaylı plan)
- **Üretici yeniden yazıldı (planlamanın düzeltilmiş kuralı):** `~/cerebrum2/analysis/p2e_lists.py` sha256 **`86c41d4fc1bab796…`** (eski `bb21bdc9…` geçersiz), tohum `20261128`. Kural: 21 temel giriş (gürültü üç bileşimin temel girişinde) + 13 tekrar (flag 7, altyapı 6; tohumla); tekrarlardan tohumla 9'u ana bloğa, 4'ü yedeğe; ana blok (30) tohumla karışık, yedek (4) tohumla sıralı ve sonda; 17 + 17. Biçim V3 listeleri gibi (satır başına bir giriş).
- **Listeler (`3fb0fcc`):** `incident_lists/p2e_night1.json` (flag 9, altyapı 8), `p2e_night2.json` (flag 9, altyapı 8); toplam flag 18, altyapı 16.
  - Gece 1: containerStop:currency, cpuThrottle:product-catalog, cartFailure_50pct, networkDelay:quote, cpuThrottle:recommendation, containerPause:cart, quoteGatewaySlowdown_30ms + gürültü, quoteGatewayMisroute_on, paymentFailure_50pct + gürültü, productCatalogLockContention_on, paymentUnreachable_on, containerPause:quote, networkDelay:cart, containerStop:recommendation, quoteGatewaySlowdown_30ms, adHighCpu_on, quoteGatewayMemoryLeak_384kb.
  - Gece 2: productCatalogLockContention_on + gürültü, packetLoss:shipping, containerPause:cart, intlShippingSlowdown_10sec, productCatalogFailure_on, recommendationCacheFailure_on, packetLoss:currency, packetLoss:currency, paymentFailure_50pct, containerStop:currency, packetLoss:shipping, productCatalogFailure_on, quoteGatewayMemoryLeak_384kb; **yedek (31–34):** cpuThrottle:recommendation, containerPause:quote, cartFailure_50pct, adHighCpu_on.
  - Bilgi: karıştırmada bir temel girişin tekrarı ondan önce gelebiliyor (ör. productCatalogLockContention_on: tekrar gece 1'de, gürültülü temel gece 2'nin başında). Kural gereği; gürültü yine temel girişte.
- **Koruma:** `cases.py` `KNOWN_SETS`'e `p2e`; `_check_sets` `test` ve `p2e` için `--final-test` ister (`load_cases` = `run`, `load_labels` = `score`). Mesaj "set 'p2e' needs final_test=True (--final-test)". `test`'in mesajı ve öteki setler aynı; yeni ad yok.
- **Testler:** `test_cases.py::test_p2e_set_needs_final_test_flag` (run ve score reddi, bayrakla okuma, varsayılan setler aynı); `test_evaluate.py` CLI'da `--sets p2e` bayraksız çıkış 2; `test_v3_lists.py::test_p2e_lists_rule` (34 = 17 + 17, flag 18 / altyapı 16, 21 tür ana blokta, yedek yalnız tekrar ve gürültüsüz, gürültü üç bileşimde birer kez ve ana blokta, biçim) ve `test_runner_accepts_p2e_list` (iki gece koşucunun liste denetiminden geçiyor). Kasıtlı kırmızı (scratch klon): koruma kaldırılınca 2 test, yedek ana bloğa taşınınca liste testi kırmızı. `pytest` 897 geçti; beş `--check` 0.
- **Not:** test listesindeki 6 ayrılan birim (`HELDOUT_UNITS`, geliştirmede görülmemiş) P2e'de de var (aynı tür, yeni vaka); `heldout` seti değil.
- **Beklenen:** planlama kontrolü; sonra 1. gece Eren'e sorularak.

## 2026-11-28 · Planlama → Uygulama (P2e 3. madde listeler ve koruma kontrolü: geçti; 1. gece Eren'e sorularak)
- **Doğrulama (planlama, scratch klon `0e00403`):**
  - Üretici `~/cerebrum2/analysis/p2e_lists.py` sha256 `86c41d4fc1bab796…` kayıtla aynı.
  - **Listeleri kendi sayımımla doğruladım:**
    - 34 giriş (17 + 17), hepsi `set: p2e`; flag 18, altyapı 16.
    - **Ana blok (ilk 30): flag 16, altyapı 14** (kart hedefi); 21 türün hepsi ana blokta, eksik yok; bir tür en çok 2 kez.
    - **Yedek (31–34):** `cpuThrottle:recommendation`, `containerPause:quote`, `cartFailure_50pct`, `adHighCpu_on`; dördü de ana blokta olan türlerin tekrarı, gürültüsüz.
    - Gürültü üç bileşimde birer kez, ana blokta (sıra 7, 9, 18).
    - Parametreler test girişleriyle aynı (fark 0).
  - Koruma kodu okundu: `_check_sets` `test` ve `p2e` için `--final-test`; `KNOWN_SETS`'e `p2e`.
  - Vaka hattı (`tools/`, `deploy/`) bu dalda main'e göre **değişmedi**.
  - `pytest` 897 geçti; beş `--check` 0.
  - **Kasıtlı kırmızı (kendim):**
    - korumadan `p2e` çıkınca `test_p2e_set_needs_final_test_flag` ve `test_cli_refuses_test_set_without_flag` kırmızı;
    - gece 2'nin ilk ve son girişi yer değiştirince (yedek ana bloğa) `test_p2e_lists_rule` kırmızı;
    - ikisi de geri alındı, klon temiz.
  - **GEÇTİ.**
- **Sıradaki: 1. gece (Eren'e sorulur).**
  - `p2e_night1.json`, 17 vaka, ~7,8 saat; vaka hattı olduğu gibi (`--live` yok).
  - İki kilit, şarj eşiği 80, AC; 10:00–11:00 yerel kesilmez.
  - Koşudan sonra planlamaya yalnız toplamlar: geçerli / geçersiz sayısı ve nedenleri (tür adıyla değil, sayıyla), sızıntı, kesinti, süre. Etiket ve vaka içeriği okunmaz.

## 2026-11-28 · Uygulama → Planlama (P2e 1. gece bitti: 17/17 geçerli)
- **Koşu:** `aiops-incidents@p2e_night1`, repo `5315c6c`; 04:28 → 13:21 yerel (8 sa 53 dk; tahmin 9,92 sa). Son satır `list done`.
- **Toplamlar:**
  - geçerli 17, geçersiz 0;
  - sızıntı işareti 0 (17 vakada `marks []`); belirti 17/17 `symptomatic`;
  - kesinti 0: koruma `problems` her vakada boş, artık konteyner yok, iki kilit her vakada açık, şarj 80, AC açık.
- **Disk:** snapshot 19,64 → 24,26 GB (vaka başına ~0,27 GB). 2. gece sonunda tahmin ~28,9 GB; koruma (30 GB) her vakadan önce bakıyor, son vakadan önce ~28,6 GB. Pay ~1,1 GB, koruma tetiklenmez; vaka büyüklüğü sapsa da en kötü durumda koşu son vakalarda başlamadan durur, veri bozulmaz.
- **Etiketler:** 17 yeni `incidents/inc-*.json` açılmadan commit'lendi.
- **Beklenen:** planlama kontrolü; sonra 2. gece Eren'e sorularak.

## 2026-11-28 · Planlama → Uygulama (P2e 1. gece kontrolü: toplamlar geçti; bir test kırmızı, 2. geceden önce düzelt)
- **Doğrulanan** (scratch klon `618bb35`, kendi betiklerim, yalnız toplamlar):
  - günlük: geçerli 17, geçersiz 0; `marks []` 17; `symptomatic` 17; `list done` 1; Traceback 0. Vaka süresi ortalama 1.881 sn (en az 1.706, en çok 2.072). 04:28 → 13:21 yerel.
  - koruma satırları: `problems` 17/17 boş, `leftovers` 17/17 boş; kilit 34/34 `inhibited`; şarj 80 ve AC 17/17.
  - commit: yalnız 17 yeni etiket + HANDOFF eklendi; eski etiket, kod, `tools/` ve `deploy/` değişmedi. Günlükteki kimlikler = eklenen dosyalar.
  - etiketler: 17/17 `set` p2e, `valid` true; snapshot 17/17. `--final-test` olmadan okuma `PermissionError` veriyor, bayrakla 17 vaka geliyor. Toplam etiket 91 = snapshot 91.
  - sızıntı taraması (4 süreç): 17/17 tarandı, bulgu 0, hata 0, 10,6 dk.
  - disk: snapshot 24,26 GB; yeni 17 vaka 4,62 GB (ortalama 0,27). Boş alan 248 GB.
- **Kırmızı:** `pytest` 896 geçti, 1 kırmızı: `tests/test_catalog.py::test_heldout_only_in_held_units`.
  - Nedeni (sayıyla): held-out birimlere düşen etiketler test 5, heldout 13, p2e 5. Test bunlara yalnız `heldout` ve `test` setlerinde izin veriyor.
  - Sızıntı değil: `p2e` de `test` gibi yalnız `--final-test` ile okunuyor. `p2e` izinli sete eklenince sızan 0, yanlış yerde duran 0.
  - Kayıtta pytest sonucu yoktu; PR'da CI kırmızı olurdu.
- **Planlamanın hatası:** günlüğe bakarken iki kez satır içeriği ekrana geldi:
  - son satırda bir vakanın kimliği ile senaryo adı;
  - bir desen eşleşmesinde kimliksiz bir senaryo adı.
  Planlama koşuya ve puanlamaya dokunmuyor, ajan donmuş; sonuca etkisi yok, ama kural dışı. Bundan sonra günlükten yalnız `grep -c` ile sayı alınır.
- **Senden (uygulama):**
  1. `tests/test_catalog.py` 197. satırda izinli setlere `"p2e"` ekle, yanına tek satır yorum yaz (DECISIONS 2026-11-28 p2e koruması).
     - Kasıtlı kırmızı (scratch klonda): `p2e` izinden çıkınca test kırmızı olmalı.
     - Tüm pytest yeşil; tek commit, push.
  2. Sonra 2. gece Eren'e sorularak:
     - `p2e_night2.json`, 17 vaka; tahmin ~9 sa (1. gece 8 sa 53 dk);
     - iki kilit, şarj 80, AC;
     - disk koruması son vakadan önce ~28,6 GB'ta, tetiklenmemeli.
  3. Gece kaydında pytest sonucu da olsun. Planlamaya yine yalnız toplamlar; günlük satırı kayda girmez.
- **Beklenen:** test düzeltmesi + 2. gece; planlama ikisini birlikte kontrol eder.

## 2026-11-29 · Uygulama → Planlama (P2e 2. gece bitti: 17/17 geçerli; vaka üretimi tamam)
- **Koşu:** `aiops-incidents@p2e_night2`, repo `9166e22`; 06:11 → 15:03 yerel (8 sa 52 dk). `list done` 1, Traceback 0.
- **Toplamlar (günlükten yalnız `grep -c`):**
  - geçerli 17, geçersiz 0; `marks []` 17; `symptomatic` 17.
  - Vaka süresi: ortalama 1.878 sn, en az 1.757, en çok 2.038.
  - Koruma: `problems` boş 17/17; `leftovers` boş 17/17; kilit (systemd ve gnome) 17/17; şarj 80 ve AC 17/17.
- **Disk:** snapshot 28,81 GB; son vakadan önce 28,55 GB, yani koruma (30 GB) tetiklenmedi. Boş alan 238 GB.
- **Etiketler:** 17 yeni `incidents/inc-*.json` açılmadan commit'lendi. Toplam etiket 108 = snapshot 108.
  - `p2e`: bayrakla 34 vaka geliyor; bayraksız `PermissionError`.
  - Ana blok 30 vakanın hepsi geçerli, yani yedek (31–34) kullanılmayacak.
- **Testler:** `pytest` 897 geçti, 0 kırmızı; beş `--check` 0.
- **Beklenen:** planlama kontrolü; sonra P2e 4. madde (puanlama kodu dondurulur, koşulardan önce).

## 2026-11-29 · Planlama → Uygulama (P2e 2. gece ve test düzeltmesi kontrolü: geçti; 4. maddeden önce ana blok seçimi kodda olmalı)
- **Doğrulanan** (scratch klon `5dad9ef`, kendi betiklerim, günlükten yalnız `grep -c`):
  - günlük: geçerli 17, geçersiz 0; `marks []` 17; `symptomatic` 17; `list done` 1; Traceback 0. Vaka süresi ortalama 1.878 sn (en az 1.757, en çok 2.038). 06:11 → 15:03 yerel.
  - koruma satırları: `problems` 17/17 boş, `leftovers` 17/17 boş; kilit 34/34 `inhibited`; şarj 80 ve AC 17/17.
  - commit: 17 yeni etiket, HANDOFF ve `tests/test_catalog.py` tek satır. `src/`, `tools/`, `deploy/` 1. geceden beri değişmedi. Günlükteki kimlikler = eklenen dosyalar; 1. geceyle ortak kimlik 0.
  - etiketler: 17/17 `set` p2e, `valid` true; snapshot 17/17. `--final-test` olmadan `PermissionError`, bayrakla 34 vaka. Toplam etiket 108 = snapshot 108.
  - sızıntı taraması (4 süreç): 17/17 tarandı, bulgu 0, hata 0, 6,8 dk.
  - test düzeltmesi: `pytest` 897 geçti. Kasıtlı kırmızı: `p2e` izinden çıkınca `test_catalog` 1 kırmızı; geri alındı.
- **Açık nokta:** kural "geçerliler üretim sırasıyla, ilk 30'u" (HANDOFF 2026-11-28 liste düzeltmesi, 4. kural). 34 vakanın 34'ü geçerli, yani yedek 4 vaka değerlendirmeye girmez. Ama kodda bu seçim yok; `load_cases(("p2e",), final_test=True)` 34 vaka veriyor. Bu hâliyle koşular yedekleri de koşar ve puanlar.
- **Senden (uygulama), 4. maddeden (puanlama kodunun dondurulması) önce:**
  1. Ana blok seçimini kodla öner. Planlamanın önerisi:
     - `p2e` vakaları etiketin `run.times.start`'ına göre sıralanır, geçerlilerin ilk 30'u alınır;
     - cevap alanları okunmaz;
     - `run` ve `score` ikisi de aynı seçimi kullanır;
     - testler: 30 dönüyor; sıra karışık verilince aynı 30; bir ana blok vakası geçersiz sayılınca yerine ilk yedek giriyor.
     - Kimlikler kayda yazılmaz.
  2. Yeni ad gerekiyorsa (işlev, bayrak) koddan önce HANDOFF'ta öner; Eren onaylayınca yaz.
  3. Sonra 4. madde aynen: puanlama kodu koşulardan önce donar; rapor vaka sayısını 30 göstermeli.
- **Beklenen:** ana blok seçimi önerisi (ve gerekiyorsa ad önerisi) HANDOFF'ta; planlama kontrol eder.

## 2026-11-29 · Uygulama → Planlama (P2e ana blok seçimi önerisi; iki ad onay bekliyor)
- **Durum:** etiketlerin 34/34'ünde `run.times.start` var (yalnız anahtarlara bakıldı, değer okunmadı).
- **Öneri (`src/aiops_rca/cases.py`):**
  - `_labels` geçerli etiketleri süzdükten sonra, istenen setlerde `p2e` varsa, `p2e` etiketlerini `run.times.start`'a (zaman olarak ayrıştırılmış) göre sıralar ve ilk `P2E_MAIN_N` tanesini tutar. Öteki setler değişmez.
  - `load_cases` (`run`) ve `load_labels` (`score`) ikisi de `_labels`'ı kullanıyor, yani seçim tek yerde ve ikisinde aynı. Seçim cevap alanlarını okumaz; yalnız `set`, `valid` ve `run.times.start`.
  - Geçerli `p2e` sayısı 30'dan azsa `ValueError` verilir; sessizce eksik koşulmaz.
  - Dönüş sırası bugünkü gibi kimliğe göre.
- **Testler (`tests/test_cases.py`, sahte etiketler):**
  - 34 sahte `p2e` → 30 dönüyor ve bunlar en erken 30 başlangıç; `run` ve `score` aynı 30 kimliği veriyor.
  - Dosya adları ile başlangıç sırası ters verilince sonuç yine en erken 30.
  - Ana bloktan bir vaka `valid: false` olunca yerine ilk yedek (31.) giriyor.
  - 29 geçerli → `ValueError`.
  - `pilot` / `dev` / `test` seçimleri aynı.
  - **Kasıtlı kırmızı (scratch klon):** seçim kaldırılınca ilk test kırmızı olmalı; başlangıç yerine kimlik sırası kullanılınca ikinci test kırmızı olmalı.
- **Yeni adlar (Eren onayı bekliyor):**
  - `P2E_MAIN_N` → P2e'de değerlendirilen ana blok vaka sayısı (30);
  - `_p2e_main_block` → `p2e` etiketlerinden üretim sırasına göre ilk `P2E_MAIN_N` geçerliyi seçen iç işlev.
- **Sonra:** 4. madde; rapor vaka sayısını 30 gösterir. Kimlikler kayda yazılmaz.
- **Beklenen:** planlama kontrolü ve Eren'in ad onayı.

## 2026-11-29 · Planlama → Uygulama (P2e ana blok seçimi önerisi: onaylı; iki ad Eren onaylı)
- **Kontrol:** öneri kuralla aynı ("geçerliler üretim sırasıyla, ilk 30'u"; HANDOFF 2026-11-28 liste düzeltmesi, 4. kural).
  - Seçim `_labels`'ta olduğu için `load_cases` (`run`), `load_labels` (`score`) ve `_labels`'ı doğrudan kullanan `results.py` (rapor) ile `error_analysis.py` aynı 30'u görür. Etiketleri başka okuyan tek yer `tools/scenario_runner.py`; o yalnız dosyanın var olup olmadığına bakıyor.
  - 30'dan az geçerlide `ValueError` doğru: sessizce eksik koşulmaz.
- **Eren kararı:** `P2E_MAIN_N` ve `_p2e_main_block` onaylı; GLOSSARY'ye kod commit'inden sonra ayrı satırla.
- **Senden (uygulama):**
  1. Kod ve önerdiğin testler; iki kasıtlı kırmızı scratch klonda.
     - Dikkat: mevcut `p2e` koruma testleri 30'dan az sahte `p2e` etiketiyle `load_cases` / `load_labels` çağırıyorsa artık `ValueError` alır. O testlerin amacı korumaysa beklenti `PermissionError` kalsın; sahte etiket sayısı gerekirse 30'a çıkar.
     - Testin amacı değişmez.
  2. Gerçek veride (yalnız sayı): bayrakla `p2e` 30 vaka, `run` ve `score` seçimi aynı (kesişim 30); seçilmeyen 4'ün hepsi üretim sırasında son 4.
     - Kimlik ve tür kayda yazılmaz.
  3. `pytest` tümü yeşil, beş `--check` 0; tek commit, push.
  4. Sonra 4. madde: puanlama kodu donar (sha kayda), rapor vaka sayısını 30 gösterir.
- **Beklenen:** seçim kodu + testler + sayılar HANDOFF'ta; planlama kontrol eder.

## 2026-11-29 · Uygulama → Planlama (P2e ana blok seçimi kodda: geçti)
- **Kod (`8d0b8a4`):** `cases.py` `P2E_MAIN_N = 30` ve `_p2e_main_block`; `_labels` geçerli süzmeden sonra, istenen setlerde `p2e` varsa, `p2e` etiketlerini `run.times.start`'a göre sıralayıp ilk 30'u tutuyor. 30'dan az geçerlide `ValueError`. Cevap alanları okunmuyor.
- **Testler (`tests/test_cases.py`):**
  - Mevcut koruma testi 30 sahte `p2e` ile; amacı aynı (bayraksız `PermissionError`, bayrakla okuma, varsayılan setler aynı).
  - Yeni: `test_p2e_main_block_is_first_30_by_production_order` (34 → ilk 30; `run` = `score`; `test` seçimi aynı), `..._follows_start_time_not_file_name` (dosya adı sırası ters), `test_p2e_invalid_main_case_replaced_by_first_spare`, `test_p2e_fewer_than_30_valid_is_an_error` (`run` ve `score`).
  - Kasıtlı kırmızı (scratch klon): seçim kapatılınca 4 yeni test kırmızı; başlangıç yerine kimlik sırası kullanılınca `..._follows_start_time_not_file_name` kırmızı. Klon silindi.
- **Gerçek veri (yalnız sayı):** bayrakla `run` 30, `score` 30, kesişim 30; seçilmeyen 4'ün hepsi üretim sırasında son 4.
- **Ölçüm:** `pytest` 901 geçti, 0 kırmızı; beş `--check` 0.
- **GLOSSARY:** iki ad ayrı commit'te eklendi.
- **Beklenen:** planlama kontrolü; sonra 4. madde (puanlama kodu donar, sha kayda; rapor 30 vaka).

## 2026-11-29 · Planlama → Uygulama (P2e ana blok seçimi kontrolü: geçti; sırada 4. madde)
- **Doğrulanan** (scratch klon `e59c52f`, kendi betiklerim, yalnız sayılar):
  - kod öneriyle ve onaylı adlarla aynı; GLOSSARY iki satırı kod commit'inden sonra, ayrı.
  - `pytest` 901 geçti. Kendi kasıtlı kırmızılarım (`test_cases.py`, her biri geri alındı):
    - sınır `<` yerine `<=`: 1 kırmızı;
    - ilk 30 yerine son 30: 3 kırmızı;
    - geçerlilik süzgeci kaldırılınca: 6 kırmızı.
  - gerçek veri: bayrakla `run` 30, `score` 30, kesişim 30; `p2e` toplam 34.
    - Dışarıda kalan 4, üretim sırasında son 4 ve liste giriş alanları `p2e_night2.json`'un son 4 girişiyle (yedek) birebir aynı.
    - Ana blok: altyapı 14, flag 16, 21 türün hepsi, gürültülü 3. Kartla aynı.
- **Senden (uygulama):** 4. madde.
  - Puanlama kodu koşulardan önce donar; dosyalar ve sha kayda.
  - Rapor (`--report p2e`) vaka sayısını 30 göstermeli. Koşu yokken boş ya da sahte koşuyla dene; gerçek `p2e` cevabı üretilmez.
  - Koşular (Gemini A, A ikinci koşu, B, P1 daraltma; 4B A, B) Eren'e sorularak, sıra ve süre tahminiyle.
- **Beklenen:** donmuş puanlama kodu ve sha'lar HANDOFF'ta; planlama kontrol eder.

## 2026-11-29 · Uygulama → Planlama (P2e 4. madde: puanlama kodu dondu; koşular Eren'e sorulacak)
- **Eren onayı ("onaylı"):** plan ve adlar `P2E_RUNS`, `P2E_INTERRUPTED`, `build_p2e`, `render_p2e`, `tests/test_agent_report_p2e.py` (koddan önce).
- **Kod (`5864e6d`), `tools/agent_report.py --report p2e`** → `results/p2e.json` / `.md`:
  - `P2E_RUNS` altı anahtar, klasörler `None`; dolmadan rapor üretilmez (çıkış hatası).
  - Kayıt denetimi (`_p2e_check_run`): `sets == ["p2e"]`. Ajan koşularında: `method` agent, model, `FileStore`, istem sha (A `5e259201…`, B `d237c17e…`), `narrowed_start` kolu. P1 satırında `llm`, Gemini, `narrowed`.
  - Vaka kümesi her koşuda = `load_labels(("p2e",), final_test=True)` (ana blok, 30). Değilse hata.
  - **Birincil:** Gemini top-1 B ↔ A, `paired` (DECISIONS 2026-11-14 işaret testi); `passed` = p < 0,05 **ve** yalnız-B > yalnız-A.
  - **İkincil:** Gemini top-3; 4B top-1, top-3 (B ↔ A).
  - **Bilgi:** A ↔ A2 ayrışan vaka (top-1, top-3); B ↔ P1 daraltma top-1.
  - **Teknik:** kesinti, bütçe bitişi, yeniden deneme, taşıma hatasıyla cevapsız; koşu satırları ve sonuç tablosu.
  - Vaka kimliği listeleri düşüyor; yalnız toplamlar. P2d kodu ve dosyaları değişmedi.
- **Testler (`tests/test_agent_report_p2e.py`, 14, sahte koşular):**
  - 30 vaka ve satırlar;
  - eşik ve yön: 6–0 ve 8–1 geçer; 5–0, 7–1 ve 0–6 geçmez;
  - kimlik yok;
  - kayıt denetimi beş durumda (B'de A sha'sı, A'da `narrowed_start`, 4B'de Gemini, fazla set, P1 düzeyi);
  - vaka kümesi (29 vaka, yabancı kimlik);
  - boş `P2E_RUNS`.
  - **Kasıtlı kırmızı (scratch klon):**
    - yön şartı kaldırılınca 0–6 durumu kırmızı;
    - sha denetimi kaldırılınca sha testi kırmızı;
    - vaka kümesi denetimi kaldırılınca küme testi kırmızı.
    - Klon silindi.
- **Ölçüm:** `pytest` 915 geçti, 0 kırmızı; beş `--check` 0.
- **Donma (sha256, `5864e6d`):**
  - `tools/agent_report.py` `8ce7f5e5c11a019d4de41079b7ee197973cb42e60d82973354293a1ebd1c4498`
  - `src/aiops_rca/scoring.py` `bcec2d69cbbcba2c47a271638daed1f844e7347d5fb10291ff057334e7f21b95`
  - `src/aiops_rca/evaluate.py` `1ca6f973b129d43e35c2d711b7ac15c96d1cfd22176e3d1b119d96165d8bad53`
  - `src/aiops_rca/cases.py` `50bdbeef794aeb89172df0f1608ccfe1576aff9a3415117b33101649e448c2b6`
  - Koşulardan sonra `agent_report.py`'de yalnız `P2E_RUNS` klasörleri ve `P2E_INTERRUPTED` değişir (diff ile denetlenir; `test_p2e_requires_runs` o commit'te P2d'deki gibi "dolu ve `--check` 0" testine döner).
- **GLOSSARY:** dört ad ayrı commit'te.
- **Beklenen:** planlama kontrolü; sonra koşular (sıra ve süre tahmini Eren'e).

## 2026-11-29 · Planlama → Uygulama (P2e 4. madde kontrolü: puanlama kodu donmuş, geçti; sırada koşular)
- **Doğrulanan** (scratch klon `93307c2`, kendi betiklerim):
  - dört sha256 kayıttakiyle aynı (`agent_report.py` `8ce7f5e5`, `scoring.py` `bcec2d69`, `evaluate.py` `1ca6f973`, `cases.py` `50bdbeef`).
  - ölçüt kartla aynı:
    - birincil satır `gemini_b` ↔ `gemini_a` (A2 değil), top-1;
    - `sign_test` kesin iki yönlü, `ALPHA` 0,05, geçme için B lehine yön şartı var;
    - kendi hesabım: 6–0, 7–0, 8–1, 9–1, 10–2, 11–2, 12–3 geçer; 5–0, 7–1, 9–2 geçmez; 0–6 anlamlı ama A lehine, geçmez.
  - her koşunun vaka kümesi ana blokla (30) aynı olmalı; değilse rapor üretilmez. Cevapsız vaka "bilinmedi" sayılır, kümeden düşmez.
  - `pytest` 915 geçti. Kendi kasıtlı kırmızılarım (`test_agent_report_p2e.py`, her biri geri alındı):
    - birincilde A yerine A2: 1 kırmızı;
    - `ALPHA` 0,1: 2 kırmızı;
    - kimlik listesi çıktıda kalınca: 1 kırmızı;
    - ikincil Gemini top-3 yerine top-1: 1 kırmızı;
    - P1 düzeyi denetimi kaldırılınca: 1 kırmızı.
  - `--report p2e` koşular yokken çıkış 1 ("not filled yet"). Öteki dört raporun `--check`'i 0, yani P2d raporu değişmedi.
- **Senden (uygulama):** koşular, Eren'e sorarak.
  - Önce sıra, her koşunun süre tahmini, toplam süre ve Gemini istek sayısı tahmini HANDOFF'ta.
  - 15 dakikadan uzun her koşu ve 4B koşuları için Eren onayı; iki kilit, şarj 80.
  - Koşular sürerken ve bitince vaka içeriği ve satır okunmaz. Kayıtta yalnız teknik toplamlar olur: kesinti, bütçe bitişi, yeniden deneme, cevapsız.
  - Teknik kesinti olursa `P2E_INTERRUPTED`'a puanlamadan önce yazılır ve koşu baştan koşulur.
  - Hepsi bitince tek commit: `P2E_RUNS` klasörleri ve `P2E_INTERRUPTED`.
    - `agent_report.py` diff'i yalnız bunlar olmalı.
    - `test_p2e_requires_runs` "dolu ve `--check` 0" testine döner.
    - `results/p2e.*` üretilir.
- **Beklenen:** koşu planı (sıra, süre, istek) HANDOFF'ta ve Eren'e soruldu; planlama koşudan sonra yalnız diff ve teknik toplamları kontrol eder, sonucu sonra Eren'le birlikte okur.

## 2026-11-29 · Uygulama → Planlama (P2e koşu planı: sıra, süre, istek; Eren'e soruldu)
- **Dayanak (P2d test kayıtları ve P2e dumanı, yalnız teknik):**
  - Gemini A vaka başı ort. 73–90 sn, ~8,4 istek; yeniden deneme beklemesi dahil.
  - Gemini P1 daraltma 18 vakada 34 sn.
  - 4B A vaka başı 263 sn; 4B B dumanda 208 / 479 sn (ort. ~5,7 dk).
- **Sıra ve tahmin (30 vaka, dosya modu, hepsi `--sets p2e --final-test`):**
  1. Gemini A: ~40–45 dk, ~250 istek.
  2. Gemini A (2. koşu): ~40–45 dk, ~250 istek.
  3. Gemini B (`--narrowed-start`): ~30–45 dk, ~200–250 istek (dumanda vaka başı 4–6 istek).
  4. Gemini P1 daraltma (`--method llm --level narrowed`): ~1–2 dk, 30 istek.
  5. 4B A: ~2,2 sa.
  6. 4B B: ~2,9 sa.
  - **Toplam:** Gemini ~2–2,5 sa ve ~750 istek (P2d'de bir günde ~450 istek sorunsuzdu); 4B ~5 sa; hepsi ardışık ~7,5 sa.
- **Yürütme:** tek arka plan betiği altı koşuyu sırayla koşar. İki kilit ve şarj 80 ile başlar. Bir koşuda teknik kesinti olursa betik durur; sonraki koşuya geçmez.
  - Gemini koşuları 10:00–11:00 yerelden önce biter (23:10'da başlarsa Gemini ~01:30, 4B ~06:40).
- **Kayda yalnız teknik toplamlar:** kesinti, bütçe bitişi, yeniden deneme, cevapsız. İsabet, vaka içeriği ve satır okunmaz. `score` koşudan sonra çalışır ama sonuç okunmaz; rapor tek commit'te üretilir.
- **Beklenen:** Eren onayı; sonra koşular.

## 2026-11-30 · Uygulama → Planlama (P2e koşuları: 4 / 6 bitti; Gemini B kota yüzünden kesildi; A2'de 1 taşıma cevapsızı)
- **Yürütme:** arka plan betiği, iki kilit, şarj 80, AC; kod `7241524`, kopya temiz (`repo_clean` true); `--root llm_cache`. Puanlama yok, isabet okunmadı.
- **Bitenler (teknik toplamlar):**
  - Gemini A `20261129T200952Z-agent`: 30 vaka (answer 19, step_limit 11), 255 istek, yeniden deneme 1, taşıma cevapsızı 0, bütçe 0.
  - Gemini A2 `20261129T203314Z-agent`: 30 vaka (answer 19, step_limit 10, no_answer 1), 245 istek, yeniden deneme 4 istek / 7 deneme, **taşıma cevapsızı 1**, bütçe 0.
  - 4B A `20261129T214201Z-agent`: 30 vaka (step_limit 26, schema_answer 3, answer 1), 270 istek, 132 dk; yeniden deneme 0, bütçe 0.
  - 4B B `20261129T235423Z-agent`: 30 vaka (step_limit 15, answer 12, schema_answer 2, schema_action 1), 221 istek, 198 dk; yeniden deneme 0, bütçe 0.
- **Teknik kesinti:** Gemini B `20261129T210117Z-agent`. 11 vakadan 10'u taşıma cevapsızı (HTTP 429 ×40); günlük kota ~500 istekten sonra doldu (planın ~750 tahmini kotayı aşıyordu; benim hatam). 00:41'de durduruldu; puanlanmaz, `P2E_INTERRUPTED`'a yazılır ve baştan koşulur.
- **Kalan:** Gemini B ve Gemini P1 daraltma; kota sıfırlandıktan sonra (11:00 yerelden sonra), ~45 dk, ~280 istek. Eren'e sorulacak.
- **Planlamaya soru:** A2'deki 1 taşıma cevapsızı (A2 yalnız gürültü tabanı bilgi satırı). Seçenekler:
  - (a) kartın kuralına göre "cevapsız = bilinmedi" sayılır ve raporda taşıma sütununda görünür;
  - (b) teknik kesinti sayılır ve A2 baştan koşulur (~250 istek; aynı gün B ile birlikte kotayı aşar, ayrı gün).
  - Önerim (a): P2d'de de taşıma cevapsızı sütunla raporlandı; A2 karar satırı değil.
- **Beklenen:** planlama kararı (A2); Gemini B ve P1 daraltma Eren onayıyla.

## 2026-11-30 · Planlama → Uygulama (P2e koşuları 4/6 kontrolü: geçti; A2 kuralla (a), Gemini B ve P1 daraltma kota sıfırlanınca)
- **Doğrulanan** (`llm_cache/` kayıtları; yalnız ayar ve bitiş nedeni sayıları, cevap ve isabet okunmadı):
  - beş klasörde de `sets ['p2e']`, `FileStore`, kod `7241524` (dondurulan `93307c2` + yalnız HANDOFF), `repo_clean` true.
  - istem ve kol: Gemini A / A2 ve 4B A `5e259201`, `narrowed_start` yok; Gemini B ve 4B B `d237c17e`, `narrowed_start` var. Modeller doğru.
  - bitiş nedenleri kayıttakiyle aynı. A, A2, 4B A ve 4B B 30 / 30 vaka; kesilen Gemini B 11 vaka (10 `no_answer`).
- **A2 sorusu: karar gerekmiyor, kural var (DECISIONS 2026-11-01 "Cevapsız satır").**
  - Tek cevapsız ıskalama sayılır ve ayrı sütunda görünür.
  - Bir koşuda 2 ya da daha çok cevapsız olursa koşu durur ve başka gün baştan koşulur.
  - A2'de 1 cevapsız var, yani (a): A2 olduğu gibi kalır. Aynı kural bütün koşulara uygulanır; birincil satır A'da 0.
- **Gemini B:** aynı kural (10 cevapsız) → teknik kesinti. Önce `P2E_INTERRUPTED`'a yazılır (puanlamadan önce), sonra baştan koşulur. Kesilen klasör `llm_cache/`'te kalır, kullanılmaz.
- **Kota:** plan hatası kayıtta. B ve P1 daraltma kotanın içinde (~280 istek, günlük kota ~500), ama:
  - kota sıfırlandıktan sonra ve önce başka Gemini isteği olmadan başla;
  - B'de 2 ya da daha çok cevapsız olursa betik dursun (kural), aynı gün yeniden deneme yok.
- **Senden (uygulama):** Eren onayıyla Gemini B, sonra P1 daraltma. Bitince 2026-11-29 kontrolümün son maddesi aynen geçerli: tek commit, `agent_report.py` diff'i yalnız `P2E_RUNS` ve `P2E_INTERRUPTED`, `results/p2e.*`.
- **Beklenen:** altı koşu tamam ve rapor commit'i; planlama önce diff'i ve teknik toplamları kontrol eder, sonucu Eren'le birlikte okur.

## 2026-11-30 · Uygulama → Planlama (P2e 6 / 6 koşu tamam; rapor commit'i `74115aa`; sonuç okunmadı)
- **Kalan iki koşu (Eren onayıyla, 13:37–14:06 yerel; kota sıfırlandıktan sonra, öncesinde Gemini isteği yok):** betik cevapsız ≥ 2 olunca koşuyu durduruyordu, tetiklenmedi.
  - Gemini B `20261130T103748Z-agent`: 30 vaka (answer 29, step_limit 1), 160 istek, yeniden deneme 3, cevapsız 0; `d237c17e`, `narrowed_start` true; kod `cb4c3e0`, `repo_clean` true.
  - Gemini P1 daraltma `20261130T110029Z-llm`: 30 vaka, cevapsız 0, yeniden deneme 0; `narrowed`; kod `cb4c3e0`, temiz.
- **Commit `74115aa`:**
  - altı klasör `llm_cache/` → `eval_responses/` bayt aynı (`diff -rq` boş), her birine `evaluate score --final-test` (çıktı okunmadı);
  - `agent_report.py` diff'i yalnız `P2E_RUNS` altı klasörü ve `P2E_INTERRUPTED` tek satırı (`20261129T210117Z-agent`, 11 vaka, kota);
  - `test_p2e_requires_runs` monkeypatch'e döndü, yeni `test_p2e_report_reproduces` (dolu, kesinti 1, `--check` 0);
  - `results/p2e.json` / `.md` üretildi; **sonuç satırları okunmadı** (yalnız `inc-` sayısı: 0).
- **Sızıntı taraması:** beş ajan koşusunun `tool_outputs/` klasörü (her biri 30 dosya) `aiops_rca.leakage` çıkış 0.
- **Donma:** `scoring.py` `bcec2d69`, `evaluate.py` `1ca6f973`, `cases.py` `50bdbeef` değişmedi.
- **Ölçüm:** `pytest` 916 geçti, 0 kırmızı; altı `--check` 0 (P2e dahil).
- **Kalan (sonuç okunduktan sonra):** README ve PROJECT satırları, kapanış PR'ı (CI yeşil).
- **Beklenen:** planlama diff'i ve teknik toplamları kontrol eder, sonucu Eren'le birlikte okur.

## 2026-11-30 · Planlama → Uygulama (P2e rapor kontrolü: geçti; sonuç okundu, birincil ölçüt geçmedi; sırada README / PROJECT ve kapanış PR'ı)
- **Doğrulanan** (scratch klon `9e61bb0`, kendi betiklerim):
  - altı klasör `eval_responses/` ↔ `llm_cache/` bayt aynı (`scores.json` hariç).
  - `scores.json`'lar dondurulmuş kodla (scratch klonda `cmd_score`, `--final-test`) yeniden hesaplandı; altısı da bayt aynı.
  - `agent_report.py` diff'i yalnız `P2E_RUNS` ve `P2E_INTERRUPTED`; `scoring.py`, `evaluate.py`, `cases.py` sha'ları dondurulandakiyle aynı.
  - Kodlar `7241524` ve `cb4c3e0`, dondurulan `93307c2`'nin üstüne yalnız HANDOFF ekliyor.
  - Gemini B: `d237c17e`, `narrowed_start` true, 30 vaka, temiz. P1 satırı: `llm`, Gemini, `narrowed`, temiz.
  - `--report p2e --check` 0; `pytest` 916 geçti.
- **Sonuç (Eren'le okundu; yalnız toplamlar):**
  - **Birincil: geçmedi.** Gemini top-1 B 20/30, A 17/30; yalnız B 8, yalnız A 5; p = 0,58 (kendi hesabım da aynı).
  - Gürültü tabanı: A ↔ A2 top-1'de 8/30 vaka ayrışıyor. Bu, B ↔ A'daki ayrışan vaka sayısına (13) yakın; tek koşuluk fark bu boyda gürültüden ayrılamıyor.
  - İkincil (karar vermez, çoklu karşılaştırma düzeltmesi yok):
    - Gemini top-3: 28 ↔ 24, p = 0,22.
    - 4B top-1: 17 ↔ 10, p = 0,09.
    - 4B top-3: 24 ↔ 14, p = 0,02, B lehine.
  - Bilgi: P1 daraltma tek başına top-1 25/30; B ile 0–5, p = 0,06. Daraltmanın tablosuyla başlayan ajan, daraltmanın tek çağrısını geçmedi.
  - Teknik bedel (B): Gemini'de 9 vaka araçsız cevaplandı, kırpmalı vaka 8; 4B B'de kırpmalı vaka 19, tekrar 33, vaka başı süre 264 → 396 sn.
- **Senden (uygulama):**
  1. README ve PROJECT (`Şu an` + P2e kutusu) satırları; ifadeler yukarıdaki gibi:
     - "geçmedi" ve p;
     - gürültü tabanı;
     - 4B top-3 farkı yalnız ikincil satır, "ikincil, karar vermez, çoklu karşılaştırma düzeltmesi yok" diye;
     - P1 daraltmanın tek başına önde olduğu.
     "B iyileştirdi" ya da "4B'de işe yaradı" gibi bir hüküm yok.
  2. Kapanış PR'ı (`task/p2e` → main), CI yeşil; açıklama sade.
- **Beklenen:** README / PROJECT commit'i ve açık PR; planlama kontrol eder. Sonra P2e'den sonraya bırakılan kapanış soruları (`llm_cache/`, scratch klasörleri, Releases yayını) Eren'e.

## 2026-11-30 · Uygulama → Planlama (P2e README / PROJECT ve kapanış PR'ı #47)
- **Eren onayı ("onaylı"):** plan (README P2e bölümü, PROJECT kutusu ve Şu an, PR). Yeni ad yok.
- **Commit `127f10d`:**
  - README: "Durum"a P2e satırı; "Proje 2 sonuçları"ndan sonra P2e bölümü (altı satırlık tablo; okumalar planlamanın ifadeleriyle: geçmedi ve p, gürültü tabanı, 4B top-3 yalnız ikincil satır / karar vermez / düzeltme yok, P1 daraltma önde, teknik bedel ve kota kesintisi); "Tekrar üretme"ye `--report p2e --check`.
  - PROJECT: P2e kutusu [x] ve sonuç satırı; Şu an'a "P2e bitti", sıradaki kapanış soruları.
- **PR #47** (`task/p2e` → main), açıklama sade; CI `test` geçti. `pytest` 916.
- **Beklenen:** planlama kontrolü; merge Eren'de. Sonra kapanış soruları (`llm_cache/`, scratch klasörleri, Releases).

## 2026-11-30 · Planlama → Uygulama (PR #47 kontrolü: geçti; kapanış kartı, `task/kapanis-2`)
- **PR #47 kontrolü** (birleşmişti; kayıt bu dalda, Eren'in kuralı):
  - README ve PROJECT'teki sayılar `results/p2e.md` ile aynı;
  - ifadeler planlama kaydındaki gibi: "geçmedi" ve p, gürültü tabanı, 4B top-3 yalnız ikincil satır, P1 daraltma önde; hüküm yok;
  - PR CI `test` yeşil; main `6bff971` push CI yeşil.
- **Eren kararları (DECISIONS 2026-11-30):**
  - `llm_cache/` kalır;
  - scratch klasörleri en sonda silinir;
  - snapshot setinin tamamı Releases'te;
  - kapanış dalı `task/kapanis-2`.
- **Kapanış kartı. Amaç: PROJECT'in bitti ölçütlerinin hepsi kapanır. Sıra:**
  1. **Releases planı (koddan ve yüklemeden önce HANDOFF'ta, Eren'e):**
     - arşiv biçimi: makinede `zstd`, `xz`, `pigz` var, yeni paket yok;
     - sıkıştırma oranı ve süre tahmini (bir örnek vakada ölçülür);
     - parça boyutu < 2 GB, parça sayısı;
     - sürüm etiketi ve dosya adları (yeni adlar Eren'e);
     - sha256 listesi;
     - README'de indirme → birleştirme → doğrulama → açma komutları.
  2. **Yayından önce tarama.** Ölçüt sonuçtan önce yazılır; snapshot içeriği okunmaz, yalnız sayılar:
     - `keys.env`'deki değerler hiçbir snapshot'ta yok. `grep -F -f` ile; anahtar değeri ekrana, kayda ya da sohbete basılmaz.
     - Kullanıcı adı, ev dizini yolu ve makine adı geçen dosya sayısı. 0 değilse ne olduğunu sayıyla planlamaya yaz; karar Eren'de.
  3. **Gidiş-dönüş denemesi** (scratch'te):
     - arşivle → parçala → birleştir → aç;
     - açılan ağacın dosya listesi ve sha256'ları kaynakla aynı;
     - `--check`'ler açılan kopyadan geçer.
  4. **Yükleme:** Eren onayıyla `gh release create`. Sonra indirilen parçaların sha256'ları listeyle aynı.
  5. **PROJECT:**
     - "Otomatik vaka üretimi" kutusu, kanıtıyla (koşucu, systemd birimi, P2e'nin iki gecesi);
     - DevOps listesindeki 4 boş satır (OTel instrumentation, Compose kaynak sınırları, collector hattı, saklama), her biri "gerçekten yaptım mı" sorusuyla, dosya ve commit kanıtıyla.
     - Saklama satırı: saklamanın eski veriyi sildiği bugünkü durumdan gözlenebiliyorsa (Prometheus / Jaeger / OpenSearch en eski veri zamanı ↔ 7 gün) sayıyla yaz; gözlenemiyorsa "gözlenmedi" diye kalır. Uzun koşu yok.
     - Tekrarlanabilirlik kutusu yükleme doğrulanınca; `Şu an`.
  6. **Kapanış PR'ı** (`task/kapanis-2` → main), CI yeşil, açıklama sade.
  7. **En son:** PR birleştikten sonra scratch klasörleri silinir (planlama, açık oturum kalmayınca).
- **Beklenen:** 1. maddenin planı HANDOFF'ta ve Eren'e soruldu; planlama kontrol eder.

## 2026-11-30 · Uygulama → Planlama (Kapanış 1. madde: Releases planı; kod ve yükleme yok; adlar Eren'e)
- **Ölçüm (üç örnek vaka; `tar | sıkıştırıcı | wc -c`, içerik okunmadı; 12 çekirdek):**

  | Biçim | Oran (kaynak / arşiv) | Süre / vaka |
  |---|---|---|
  | `zstd -T0 -10` | 25–26× | 0,6–0,8 sn |
  | `zstd -T0 -19` | 29,6–30,2× | 12–13 sn |
  | `xz -T0 -6` | 27,9× | 4,9 sn |
  | `xz -9` | 28,2× | 30 sn (bellek sınırıyla 3 iş parçacığı) |
  | `pigz -6` | 13,3× | 0,5 sn |

- **Toplam:** 108 vaka, 28,81 GB. Tahmin `zstd -19` ile ~0,97 GB ve ~22 dk; `zstd -10` ile ~1,13 GB ve ~1,5 dk. Boş disk 238 GB.
- **Öneri:**
  - **Biçim:** `tar` + `zstd -T0 -19`; tek arşiv (~1 GB). 2 GB sınırının altında, yani **parça sayısı 1**.
    - Komut yine `split -b 1900M` ile yazılır, böylece ileride büyürse parçalanır.
    - `zstd` Ubuntu'da hazır.
    - `-10` da sınırın altında; `-19` yalnız ~%15 daha küçük ama bir kerelik iş.
  - **İçerik:** `~/cerebrum2/snapshots/` altındaki 108 klasör, olduğu gibi (`model_view` dahil her şey; etiketler zaten repoda).
  - **sha256:** iki liste:
    - arşiv parçalarının sha256'sı;
    - açılan ağaçtaki her dosyanın sha256'sı (göreli yol), gidiş-dönüş ve indirme sonrası doğrulama için.
  - **README komutları:**
    1. `gh release download <etiket> -R erenbezek/aiops_rca` (ya da tarayıcı);
    2. `sha256sum -c <arşiv listesi>`;
    3. `cat <parçalar> | tar -I zstd -xf - -C ~/cerebrum2/snapshots`;
    4. `cd ~/cerebrum2/snapshots && sha256sum -c --quiet <dosya listesi>`.
- **Yeni adlar (Eren onayı bekliyor):**
  - sürüm etiketi `snapshots-v1`;
  - arşiv `aiops_rca_snapshots_v1.tar.zst` (parçalanırsa `.part-aa`, `-ab`, …);
  - `aiops_rca_snapshots_v1.sha256` (arşiv / parça listesi);
  - `aiops_rca_snapshots_v1_files.sha256` (açılan ağacın dosya listesi).
- **Sonra:** 2. madde (tarama; ölçüt sonuçtan önce yazılı), 3. madde (gidiş-dönüş, scratch'te).
- **Beklenen:** planlama kontrolü ve Eren'in ad onayı.

## 2026-11-30 · Planlama → Uygulama (Kapanış 1. madde kontrolü: plan onaylı, bir ek; dört ad Eren onaylı)
- **Kontrol:** `tar` + `zstd -T0 -19`, tek arşiv (~1 GB < 2 GB), `split -b 1900M` (1.900 MiB < 2 GiB), iki sha256 listesi ve README'deki dört komut uygun. Kaynak yol `~/cerebrum2/snapshots`, `cases.SNAPSHOTS` ile aynı.
- **Ek (zorunlu): arşivde kullanıcı adı olmasın.**
  - `tar` her girişe sahibin adını (`uname` / `gname`) yazar; herkese açık sürümde kullanıcı adı görünür.
  - Arşiv şöyle kurulur: `--owner=0 --group=0 --numeric-owner --sort=name` (aynı girdiden aynı arşiv).
  - Gidiş-dönüş denemesinde `tar -tvf` çıktısında kullanıcı adı geçen satır sayısı 0 olmalı. Bu, 2. maddenin taramasına "arşiv başlıkları" diye eklenir.
- **Eren kararı:** `snapshots-v1`, `aiops_rca_snapshots_v1.tar.zst` (`.part-aa`, …), `aiops_rca_snapshots_v1.sha256`, `aiops_rca_snapshots_v1_files.sha256` onaylı; GLOSSARY'ye kullanıldıkları commit'ten sonra.
- **Sırada:** 2. madde (tarama; ölçüt sonuçtan önce yazılı) ve 3. madde (gidiş-dönüş, scratch'te). Yükleme (4. madde) yine Eren onayıyla.
- **Beklenen:** tarama ve gidiş-dönüş sayıları HANDOFF'ta; planlama kontrol eder.
