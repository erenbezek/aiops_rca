#!/usr/bin/env bash
# P3 Kaggle betiği (HANDOFF 2026-12-02 "P3 1. madde: Kaggle planı" ve planlama kontrolü).
#
# Kaggle defterinde (GPU T4 x2, internet açık; anahtar ve kişisel bilgi konmaz) her oturumda TEK model:
#
#   Hücre 1:  !git clone https://github.com/erenbezek/aiops_rca ~/cerebrum2/aiops_rca \
#               && git -C ~/cerebrum2/aiops_rca checkout --detach <donmuş commit>
#   Hücre 2:  !bash ~/cerebrum2/aiops_rca/tools/p3_kaggle.sh setup
#   Hücre 3:  !bash ~/cerebrum2/aiops_rca/tools/p3_kaggle.sh model qwen3.5-27b
#   Hücre 4:  !bash ~/cerebrum2/aiops_rca/tools/p3_kaggle.sh serve qwen3.5-27b
#   Hücre 5:  !bash ~/cerebrum2/aiops_rca/tools/p3_kaggle.sh run qwen3.5-27b test,p2e      # duman: run <etiket> pilot <vaka,vaka>
#   Hücre 6:  !bash ~/cerebrum2/aiops_rca/tools/p3_kaggle.sh pack qwen3.5-27b
#   (sonra)   !bash ~/cerebrum2/aiops_rca/tools/p3_kaggle.sh stop
#
# Alt komutlar:
#   setup             disk / GPU kaydı, repo commit'i, `pip install -e .`, llama.cpp b11723 CUDA derlemesi (yalnız
#                     llama-server), snapshots-v1 indirme + sha256, yalnız P3 vakalarının (test + p2e ana blok + ilk
#                     2 pilot) açılması ve dosya sha256 doğrulaması.
#   model <etiket>    GGUF'u Hugging Face'ten sabit commit'le indirir (öteki GGUF'lar silinir: diskte tek model),
#                     SHA256'yı `llm_client.MODELS` ile karşılaştırır.
#   serve <etiket>    llama-server'ı dizüstü ayarlarıyla (-c 8192 -t 4) + GPU (-ngl 99, iki T4'e katman bölme) açar;
#                     "offloaded N/N layers to GPU" satırı ve nvidia-smi bellek kullanımı kayda; N/N değilse çıkış 1.
#                     `server.json` yazar (evaluate run --server).
#   run <etiket> <setler> [vakalar]
#                     python -m aiops_rca.evaluate run --method llm --level narrowed --server server.json
#                     (test / p2e varsa --final-test).
#   pack <etiket>     son koşu klasörü + server.json + günlükler -> $P3_OUT/p3_<etiket>.tar ve .sha256.
#   stop              llama-server'ı kapatır.
#
# Yollar dizüstüyle aynı biçimde (~/cerebrum2/{aiops_rca,models,snapshots}); iş klasörü ~/cerebrum2/p3_work,
# çıktı $P3_OUT (varsayılan /kaggle/working). Yeni Python bağımlılığı yok; zstd yoksa apt ile kurulur (sistem aracı).
set -euo pipefail

ROOT="$HOME/cerebrum2"
REPO="$ROOT/aiops_rca"
MODELS="$ROOT/models"
SNAPS="$ROOT/snapshots"
WORK="$ROOT/p3_work"
OUT="${P3_OUT:-/kaggle/working}"
PY="${P3_PYTHON:-python3}"

LLAMA_TAG="b11723"
LLAMA_COMMIT="31288c9c6"   # LOCAL_MODEL_BENCH.md: dizüstü imajı (full-b11723) aynı commit
# Sürücü kütüphanesi: CMake yalnız CUDA klasörlerinde arıyor; Kaggle'da gerçek sürücü /usr/local/nvidia/lib64'te
# (cuda-13.0/compat'taki eski kopya seçilmesin diye yol açıkça verilir).
CUDA_DRIVER_LIB="${P3_CUDA_DRIVER_LIB:-/usr/local/nvidia/lib64/libcuda.so}"
# Web arayüzü yok: hazır arayüz paketi HF'ten inmesin (b11723'te inen paket doğrulamada kaldı); kullanılan uçlar
# (/v1/chat/completions, /tokenize, /apply-template, /props) etkilenmez.
CMAKE_FLAGS=(-DGGML_CUDA=ON -DCMAKE_CUDA_ARCHITECTURES=75 -DCMAKE_BUILD_TYPE=Release
             "-DCUDA_cuda_driver_LIBRARY=$CUDA_DRIVER_LIB" -DLLAMA_USE_PREBUILT_UI=OFF)
LLAMA_DIR="$WORK/llama.cpp"
SERVER_BIN="$LLAMA_DIR/build/bin/llama-server"
PORT=8081
# -lv 4: yalnız günlük; kütüphanenin "offloaded N/N layers to GPU" satırı trace (4) düzeyinde, varsayılan eşik 3.
SERVER_ARGS=(-t 4 -c 8192 --host 127.0.0.1 --port "$PORT" -ngl 99 --split-mode layer -ts 1,1 -lv 4)

RELEASE_URL="https://github.com/erenbezek/aiops_rca/releases/download/snapshots-v1"
ARCHIVE="aiops_rca_snapshots_v1.tar.zst"

# etiket -> "HF repo|repo commit" (HANDOFF 2026-12-02; 4B / 9B LOCAL_MODEL_BENCH.md). Dosya adı ve SHA256 kodda.
hf_source() {
  case "$1" in
    qwen3.5-4b)      echo "unsloth/Qwen3.5-4B-GGUF|e87f176479d0855a907a41277aca2f8ee7a09523" ;;
    qwen3.5-9b)      echo "unsloth/Qwen3.5-9B-GGUF|3885219b6810b007914f3a7950a8d1b469d598a5" ;;
    qwen3.5-27b)     echo "unsloth/Qwen3.5-27B-GGUF|3221f178a6b842d04f1fb42f1c413534adcc0a6a" ;;
    qwen3.5-35b-a3b) echo "unsloth/Qwen3.5-35B-A3B-GGUF|bc014a17be43adabd7066b7a86075ff935c6a4e2" ;;
    qwen3.6-27b)     echo "unsloth/Qwen3.6-27B-GGUF|82d411acf4a06cfb8d9b073a5211bf410bfc29bf" ;;      # P3b
    qwen3.8-27b)     echo "unsloth/Qwen3.8-27B-GGUF|4af51b3542f775b0a8e4b310bfb3f17e01c306c9" ;;      # P3b
    *) echo "unknown model label: $1" >&2; return 1 ;;
  esac
}

log() { echo "[p3 $(date -u +%H:%M:%SZ)] $*"; }
spec() {  # spec <etiket> gguf|sha256
  "$PY" -I -c 'import sys; from aiops_rca.llm_client import MODELS; m = MODELS[sys.argv[1]]
print(m.gguf if sys.argv[2] == "gguf" else m.gguf_sha256)' "$1" "$2"
}

cmd_setup() {
  mkdir -p "$WORK" "$MODELS" "$SNAPS" "$OUT"
  exec > >(tee -a "$WORK/setup.log") 2>&1
  log "disk"; df -h "$HOME" "$OUT" /tmp
  log "gpu"; nvidia-smi --query-gpu=index,name,memory.total --format=csv
  log "repo commit $(git -C "$REPO" rev-parse HEAD)"
  [ -z "$(git -C "$REPO" status --porcelain)" ] || { echo "repo is not clean" >&2; exit 1; }
  "$PY" -m pip install -q -e "$REPO"

  if [ ! -x "$SERVER_BIN" ]; then
    log "llama.cpp $LLAMA_TAG"
    [ -e "$CUDA_DRIVER_LIB" ] || { echo "CUDA driver library not found: $CUDA_DRIVER_LIB" >&2; exit 1; }
    rm -rf "$LLAMA_DIR"
    git clone -q --depth 1 --branch "$LLAMA_TAG" https://github.com/ggml-org/llama.cpp "$LLAMA_DIR"
    got=$(git -C "$LLAMA_DIR" rev-parse --short=9 HEAD)
    [ "$got" = "$LLAMA_COMMIT" ] || { echo "llama.cpp commit $got != $LLAMA_COMMIT" >&2; exit 1; }
    cmake -S "$LLAMA_DIR" -B "$LLAMA_DIR/build" "${CMAKE_FLAGS[@]}" > "$WORK/cmake.log"
    cmake --build "$LLAMA_DIR/build" --target llama-server -j "$(nproc)" > "$WORK/build.log"
    printf '%s\n' "${CMAKE_FLAGS[@]}" > "$WORK/cmake_flags.txt"
  fi
  "$SERVER_BIN" --version 2>&1 | tee "$WORK/llama_version.txt"

  command -v zstd >/dev/null || { log "zstd kuruluyor (apt)"; apt-get -qq update && apt-get -qq install -y zstd; }
  cd "$WORK"
  for f in "$ARCHIVE" aiops_rca_snapshots_v1.sha256 aiops_rca_snapshots_v1_files.sha256; do
    [ -f "$f" ] || curl -fsSL -o "$f" "$RELEASE_URL/$f"
  done
  sha256sum -c aiops_rca_snapshots_v1.sha256

  # P3 vakaları: test + p2e ana blok (48) + duman için ilk 2 pilot. Etiketlerin yalnız kimlik/set alanı okunur.
  "$PY" -I -c 'from aiops_rca.cases import load_cases
ids = [c.incident_id for c in load_cases(("test", "p2e"), final_test=True)]
assert len(ids) == 48, len(ids)
ids += [c.incident_id for c in load_cases(("pilot",))][:2]
print("\n".join(ids))' > cases.txt
  log "vaka: $(wc -l < cases.txt) (48 + 2 pilot); pilot: $(tail -2 cases.txt | paste -sd,)"
  sed 's#^#./#' cases.txt > members.txt
  zstd -dc "$ARCHIVE" | tar -xf - -C "$SNAPS" -T members.txt
  grep -F -f <(sed 's#^#./#; s#$#/#' cases.txt) aiops_rca_snapshots_v1_files.sha256 > files_p3.sha256
  while read -r id; do
    grep -q " \./$id/" files_p3.sha256 || { echo "no checksum lines for $id" >&2; exit 1; }
  done < cases.txt
  (cd "$SNAPS" && sha256sum -c --quiet "$WORK/files_p3.sha256")
  log "snapshot dosyaları doğrulandı: $(wc -l < files_p3.sha256) dosya"
  log "disk"; df -h "$HOME" "$OUT"
}

cmd_model() {
  local label=$1 src repo commit gguf want got
  src=$(hf_source "$label"); repo=${src%%|*}; commit=${src##*|}
  gguf=$(spec "$label" gguf); want=$(spec "$label" sha256)
  mkdir -p "$MODELS"
  find "$MODELS" -maxdepth 1 -name '*.gguf' ! -name "$gguf" -print -delete   # diskte tek model
  if [ ! -f "$MODELS/$gguf" ]; then
    log "indiriliyor $repo@$commit/$gguf"
    curl -fL --retry 3 -o "$MODELS/$gguf.part" "https://huggingface.co/$repo/resolve/$commit/$gguf"
    mv "$MODELS/$gguf.part" "$MODELS/$gguf"
  fi
  got=$(sha256sum "$MODELS/$gguf" | cut -d' ' -f1)
  [ "$got" = "$want" ] || { echo "$gguf sha256 $got != $want" >&2; exit 1; }
  log "$gguf sha256 uyuşuyor"
  df -h "$HOME"
}

cmd_serve() {
  local label=$1 gguf logf line n m
  gguf=$(spec "$label" gguf)
  logf="$WORK/server_$label.log"
  cmd_stop
  nohup "$SERVER_BIN" -m "$MODELS/$gguf" "${SERVER_ARGS[@]}" > "$logf" 2>&1 &
  echo $! > "$WORK/server.pid"
  for _ in $(seq 600); do
    curl -fs "http://127.0.0.1:$PORT/health" >/dev/null 2>&1 && break
    kill -0 "$(cat "$WORK/server.pid")" 2>/dev/null || { tail -50 "$logf"; echo "llama-server exited" >&2; exit 1; }
    sleep 1
  done
  curl -fs "http://127.0.0.1:$PORT/health" >/dev/null || { tail -50 "$logf"; echo "llama-server not healthy" >&2; exit 1; }
  line=$(grep -m1 -E 'offloaded [0-9]+/[0-9]+ layers to GPU' "$logf" || true)
  n=$(sed -E 's#.*offloaded ([0-9]+)/([0-9]+).*#\1#' <<<"$line"); m=$(sed -E 's#.*offloaded ([0-9]+)/([0-9]+).*#\2#' <<<"$line")
  nvidia-smi --query-gpu=index,name,memory.used,memory.total --format=csv | tee "$WORK/gpu_$label.csv"
  log "katman: ${line:-YOK}"
  [ -n "$line" ] && [ "$n" = "$m" ] || { echo "not all layers on GPU" >&2; exit 1; }
  "$PY" -I - "http://127.0.0.1:$PORT" "$label" "$gguf" "$line" "$WORK/gpu_$label.csv" "$WORK/llama_version.txt" \
      "$WORK/cmake_flags.txt" "$WORK/server.json" \
      "${SERVER_ARGS[@]}" <<'EOF'
import csv, json, sys
url, label, gguf, line, gpu_csv, version, cmake_flags, out, *args = sys.argv[1:]
gpus = [{k.strip(): v.strip() for k, v in row.items()} for row in csv.DictReader(open(gpu_csv))]
json.dump({"url": url, "platform": "kaggle", "model": label, "gguf": gguf,
           "llama_cpp": {"tag": "b11723", "commit": "31288c9c6", "version": open(version).read().strip(),
                         "cmake": open(cmake_flags).read().split("\n")[:-1]},
           "server_args": args, "offload": line.strip(), "gpus": gpus}, open(out, "w"), indent=1, ensure_ascii=False)
EOF
  log "server.json yazıldı"
}

cmd_run() {
  local label=$1 sets=$2 cases=${3:-} extra=()
  [[ ",$sets," == *",test,"* || ",$sets," == *",p2e,"* ]] && extra+=(--final-test)
  [ -n "$cases" ] && extra+=(--cases "$cases")
  mkdir -p "$WORK/runs"
  cd "$REPO"
  "$PY" -m aiops_rca.evaluate run --method llm --model "$label" --level narrowed --sets "$sets" \
      --server "$WORK/server.json" --root "$WORK/runs" "${extra[@]}" | tee "$WORK/last_run_$label"
}

cmd_pack() {
  local label=$1 run tarf
  run=$(tail -1 "$WORK/last_run_$label")
  [ -d "$run" ] || { echo "no run dir for $label" >&2; exit 1; }
  tarf="$OUT/p3_$label.tar"
  tar -cf "$tarf" -C "$WORK" "runs/$(basename "$run")" server.json "server_$label.log" "gpu_$label.csv" \
      setup.log llama_version.txt cmake_flags.txt
  (cd "$OUT" && sha256sum "p3_$label.tar" | tee "p3_$label.tar.sha256")
}

cmd_stop() {
  if [ -f "$WORK/server.pid" ]; then
    kill "$(cat "$WORK/server.pid")" 2>/dev/null || true
    rm -f "$WORK/server.pid"
    sleep 2
  fi
}

case "${1:-}" in
  setup) cmd_setup ;;
  model) cmd_model "${2:?label}" ;;
  serve) cmd_serve "${2:?label}" ;;
  run)   cmd_run "${2:?label}" "${3:?sets}" "${4:-}" ;;
  pack)  cmd_pack "${2:?label}" ;;
  stop)  cmd_stop ;;
  *) sed -n '2,32p' "$0"; exit 2 ;;
esac
