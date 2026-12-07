"""P2b pilot dumanı raporu (HANDOFF 2026-11-13, 5. madde; Eren onaylı ad), P2c-0 pilot tasarım turu raporu ve P2c
dev raporu; P2d test raporu.

    python tools/agent_report.py [--report p2b|p2c0|p2c_dev|p2d|p2e|p3|p3b] [--check]

`REPORTS` rapor adını çıktıya, koşulara ve 4B kuralının koşusuna bağlar; `--report` verilmezse `p2b`.
- `p2b`: `eval_responses/`'teki üç pilot koşusu (`RUNS`; `responses.jsonl`, `turns.jsonl`, `scores.json`). Çıktı
  `results/p2b_pilot.json` ve `.md` (P2c-0'dan önceki hâliyle bayt aynı).
- `p2c0`: eski (P2b) ve yeni (P2c-0, tek yeniden koşu) pilot yan yana (`PAIRS`), iki kural yeni koşulara; servissiz
  `metric_series` çağrıları. Çıktı `results/p2c0_pilot.json` ve `.md` (DECISIONS 2026-11-13 "tek pilot tasarım turu").
- `p2c_dev`: dev koşuları (`DEV_RUNS`; dört koşu, canlı iki model) ve önceden yazılı iki okuma kuralı (DECISIONS
  2026-11-14 "P2c dosya ↔ canlı okuma kuralı" + düzeltme, "P2c ajan ↔ P1 okuma kuralı"); çağrı düzeyi sınıflar
  `results/p2c_dev_calls.json`'dan (`tools/agent_compare.py`). Çıktı `results/p2c_dev.json` ve `.md`. Yalnız dev
  satırları okunur; P1 tarafı `results/p1_runs.json`'daki dev koşuları (test koşuları okunmaz).
- `p2d`: test koşuları (`TEST_RUNS`, anahtarlar dev'deki gibi; teknik kesintiler `TEST_INTERRUPTED`), aynı iki okuma
  kuralı ve dev–test okuması (DECISIONS 2026-11-16: yalnız iki dosya satırı, top-3, P1e'nin `results.dev_test_reading`
  Fisher testi); çağrı düzeyi sınıflar `results/p2d_test_calls.json`'dan. Sonuç tablosu ajan ve P1 satırları dev ve test
  yan yana (P1 gpt-oss ve 9B bilgi olarak, `p1_info`). Çıktı `results/p2d_test.json` ve `.md`. **Yalnız toplamlar**
  (HANDOFF 2026-11-16 P2d kartı; planlama kontrolü 2026-11-17 şart 3): vaka tablosu yok; vaka kimliği listeleri
  (açıklanamayan çağrılar, "model ayrıştı", "oynatılamadı", işaret testinin `only_*_cases`'i, koşu özetinin vaka
  satırları) testte sayıya iner ya da düşer. `TEST_RUNS` dolmadan rapor üretilmez (çıkış hatası).
- `p2e`: P2e koşuları (`P2E_RUNS`: Gemini A, A 2. koşu, B, P1 daraltma; 4B A, B), set `p2e`'nin ana bloğunda
  (HANDOFF 2026-11-28 P2e kartı). Birincil ölçüt Gemini top-1 B ↔ A; ikincil ve bilgi satırları ayrı. Koşu kayıtları
  karta göre denetlenir (set, model, istem sha'sı, kol; vaka kümesi = ana blok). Yalnız toplamlar. Çıktı
  `results/p2e.json` ve `.md`. `P2E_RUNS` dolmadan rapor üretilmez.
- `p3`: P3 sunucu modeli koşuları (`P3_RUNS`; HANDOFF 2026-12-02 P3 kartı): P1 daraltma girdisi, test + p2e ana blok
  (48 vaka). Birincil 27B ↔ Kaggle 4B top-1; ikincil ve bilgi satırları ayrı. Koşu kayıtları karta göre denetlenir
  (yöntem, model, seviye, takma ad, istem sha'sı, sunucu / imaj, set, vaka kümesi). Yalnız toplamlar. Çıktı
  `results/p3.json` ve `.md`. `P3_RUNS` dolmadan rapor üretilmez.
- `p3b`: P3b yeni nesil 27B koşuları (`P3B_RUNS`; HANDOFF 2026-12-06 P3b kartı) ve P3'ün 3.5-27B, Kaggle 4B, daraltma
  referansı koşuları (`P3_RUNS`'tan); aynı 48 vaka. Dört top-1 okuması (bilgi), `length` sayısı. Koşu denetimi P3'ünkü
  (`_P3B_LLM` ile). Yalnız toplamlar. Çıktı `results/p3b.json` ve `.md`. `P3B_RUNS` dolmadan rapor üretilmez.
`--check`: yeniden üretir ve repodakiyle bayt aynı mı bakar (CI; snapshot gerekmez).

İçerik: koşu başına bitiş nedenleri, araç / istek / token / süre, kırpma, tekrarlanan çağrı, araç hatası, kesilen
sonuç, HTTP durumları; 4B kuralı (DECISIONS 2026-11-13) ve bütçe yeniden açma kuralı (DECISIONS 2026-11-09);
vaka tablosu. Pilot isabeti (`scores.json`) yalnız bilgi: istem ve araçlar pilotta belirlendi, hiçbir karara girmez.
"""
from __future__ import annotations

import hashlib
import json
import re
import statistics
import sys
from collections import Counter
from math import comb
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]

from aiops_rca.llm_client import GEMINI_RETRY_WAITS, IMAGE, MODELS, RETRY_WAIT, TRANSPORT_ERRORS  # noqa: E402
EVAL = REPO / "eval_responses"
OUT = REPO / "results" / "p2b_pilot"
# (koşu klasörü, etiket); kopyalar llm_cache/'tekilerle bayt aynı (HANDOFF 2026-11-13).
RUNS = [("20261113T075333Z-agent", "(b) Gemini, dosya, 25 vaka"),
        ("20261113T083032Z-agent", "(c) qwen3.5-4b, dosya, 25 vaka"),
        ("20261113T102704Z-agent", "(d) Gemini, canlı, 3 vaka")]
RULE_4B = {"run": "20261113T083032Z-agent", "min_valid": 20, "max_mean_min": 20}
# P2c-0: (eski koşu, yeni koşu, etiket). Yeni koşular kod `cdfd320`…`85531e7`, `prompt_sha256` 5e259201….
PAIRS = [("20261113T075333Z-agent", "20261113T125627Z-agent", "Gemini, dosya, 25 vaka"),
         ("20261113T083032Z-agent", "20261113T182857Z-agent", "qwen3.5-4b, dosya, 25 vaka"),
         ("20261113T102704Z-agent", "20261113T211812Z-agent", "Gemini, canlı, 3 vaka")]
# P2c dev koşuları (kart 4. madde); klasörler koşulardan sonra yazılır (5. madde). Anahtar → (klasör, etiket).
# Kopyalar llm_cache/'tekilerle bayt aynı (HANDOFF 2026-11-15).
DEV_RUNS = {"gemini_file": ("20261114T194507Z-agent", "Gemini, dosya, 1. koşu (resmî)"),
            "gemini_file_2": ("20261114T200540Z-agent", "Gemini, dosya, 2. koşu (gürültü tabanı)"),
            "qwen_file": ("20261114T202141Z-agent", "qwen3.5-4b, dosya"),
            "gemini_live": ("20261115T153308Z-agent", "Gemini, canlı"),
            "qwen_live": ("20261115T153310Z-agent", "qwen3.5-4b, canlı")}
DEV_MODELS = {"gemini-3.5-flash-lite": ("gemini_file", "gemini_live"), "qwen3.5-4b": ("qwen_file", "qwen_live")}
# Canlı dev koşusunun teknik kesintileri (HANDOFF / DECISIONS 2026-11-15): puanlanmadı, `llm_cache/`'te kalır
# (repoda değil). (Gemini klasörü, 4B klasörü, iki modelde oynatılan vaka, neden).
DEV_INTERRUPTED = [("20261115T132147Z-agent", "20261115T132149Z-agent", 5,
                    "takas koruması (boş takas < 1 GB) kalan 13 vakayı oynatmadı"),
                   ("20261115T141055Z-agent", "20261115T141057Z-agent", 2,
                    "durduruldu (yerel sunucunun istem önbelleği vaka başına büyüyordu)")]
# P2d test koşuları (kart 4. madde); klasörler koşulardan sonra yazılır (5. madde). Anahtarlar ve etiketler dev'deki gibi.
TEST_RUNS = {"gemini_file": ("20261116T230248Z-agent", "Gemini, dosya, 1. koşu (resmî)"),
             "gemini_file_2": ("20261117T000232Z-agent", "Gemini, dosya, 2. koşu (gürültü tabanı)"),
             "qwen_file": ("20261117T003612Z-agent", "qwen3.5-4b, dosya"),
             "gemini_live": ("20261117T080509Z-agent", "Gemini, canlı"),
             "qwen_live": ("20261117T080511Z-agent", "qwen3.5-4b, canlı")}
# Test koşularının teknik kesintileri (kart 4. madde; puanlamadan önce yazılır): (Gemini klasörü, 4B klasörü, iki modelde
# oynatılan vaka, neden).
TEST_INTERRUPTED: list[tuple[str, str, int, str]] = []
REPORTS = {"p2b": {"out": REPO / "results" / "p2b_pilot", "rule_4b": RULE_4B},
           "p2c0": {"out": REPO / "results" / "p2c0_pilot",
                    "rule_4b": {**RULE_4B, "run": "20261113T182857Z-agent"}},
           "p2c_dev": {"out": REPO / "results" / "p2c_dev", "calls": REPO / "results" / "p2c_dev_calls.json",
                       "p1_runs": REPO / "results" / "p1_runs.json"},
           "p2d": {"out": REPO / "results" / "p2d_test", "calls": REPO / "results" / "p2d_test_calls.json",
                   "p1_runs": REPO / "results" / "p1_runs.json"}}
ALPHA = 0.05  # DECISIONS 2026-11-14: iki yönlü p < 0,05


def _jsonl(p: Path) -> list[dict]:
    return [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x]


def summarize(run_dir: Path) -> dict:
    run = json.loads((run_dir / "run.json").read_text(encoding="utf-8"))
    rows = _jsonl(run_dir / "responses.jsonl")
    turns = _jsonl(run_dir / "turns.jsonl")
    scores = json.loads((run_dir / "scores.json").read_text(encoding="utf-8"))
    by_case = {r["incident_id"]: r for r in rows}
    sc = {c["incident_id"]: c for c in scores["cases"]}
    cases = []
    for cid in sorted(by_case):
        r = by_case[cid]
        ts = [t for t in turns if t["incident_id"] == cid]
        calls = [t["call"] for t in ts if t.get("call")]
        cases.append({"incident_id": cid, "end_reason": r["end_reason"], "schema_valid": r["schema_valid"],
                      "n_tool_calls": r["n_tool_calls"], "n_requests": r["n_requests"],
                      "tokens_input": r["tokens"]["input"], "tokens_output": r["tokens"]["output"],
                      "duration_s": r["duration_s"], "max_message_tokens": max(t["input_tokens_local"] for t in ts),
                      "turns_with_drop": sum(1 for t in ts if t["dropped"]),
                      "repeated_calls": len(calls) - len(set(calls)),
                      "tool_errors": sum(1 for t in ts if t.get("tool_error")),
                      "tool_truncated": sum(1 for t in ts if t.get("tool_truncated")),
                      "top1": sc[cid]["top1"], "top3": sc[cid]["top3"]})
    http = Counter(str(a.get("status")) for t in turns for a in (t.get("attempts") or []))
    d = [c["duration_s"] for c in cases]
    table = scores["table"]["all"]
    return {"run": run_dir.name, "model": run["settings"]["model"], "store": run["settings"].get("store"),
            "repo_commit": run["repo_commit"], "prompt_sha256": run["settings"]["prompt_sha256"],
            "n_cases": len(cases), "end_reasons": dict(sorted(Counter(c["end_reason"] for c in cases).items())),
            "schema_valid": sum(1 for c in cases if c["schema_valid"]),
            "tool_calls": dict(sorted(Counter(c["n_tool_calls"] for c in cases).items())),
            "requests": sum(c["n_requests"] for c in cases),
            "tokens_input": sum(c["tokens_input"] for c in cases), "tokens_output": sum(c["tokens_output"] for c in cases),
            "duration_s_mean": round(statistics.mean(d), 1), "duration_s_max": round(max(d), 1),
            "max_message_tokens": max(c["max_message_tokens"] for c in cases),
            "cases_with_drop": sum(1 for c in cases if c["turns_with_drop"]),
            "budget_endings": sum(1 for c in cases if c["end_reason"] == "budget"),
            "repeated_calls": sum(c["repeated_calls"] for c in cases),
            "tool_errors": sum(c["tool_errors"] for c in cases),
            "tool_truncated": sum(c["tool_truncated"] for c in cases), "http": dict(sorted(http.items())),
            "info_top1": table["top1"], "info_top3": table["top3"], "cases": cases}


def all_services_calls(run_dir: Path) -> dict:
    """Servissiz `metric_series` çağrıları (P2c-0 B): sayı, verilen `step_s` (yoksa "default"), kesilen."""
    ts = [t for t in _jsonl(run_dir / "turns.jsonl")
          if t.get("tool") == "metric_series" and "service=" not in (t.get("call") or "")]
    steps = Counter((m.group(1) if (m := re.search(r"step_s=(\d+)", t["call"])) else "default") for t in ts)
    return {"calls": len(ts), "step_s": dict(sorted(steps.items(), key=lambda kv: (kv[0] == "default", int(kv[0]) if kv[0] != "default" else 0))),
            "truncated": sum(1 for t in ts if t.get("tool_truncated")),
            "errors": sum(1 for t in ts if t.get("tool_error"))}


def _rule_4b(runs: list[dict], spec: dict) -> dict:
    r4 = next(r for r in runs if r["run"] == spec["run"])
    mean_min = r4["duration_s_mean"] / 60
    return {"run": spec["run"], "valid": r4["schema_valid"], "min_valid": spec["min_valid"],
            "mean_min": round(mean_min, 2), "max_mean_min": spec["max_mean_min"],
            "passed": r4["schema_valid"] >= spec["min_valid"] and mean_min <= spec["max_mean_min"]}


def build_p2c0() -> dict:
    pairs = []
    for old, new, label in PAIRS:
        o, n = summarize(EVAL / old), summarize(EVAL / new)
        n["all_services_metric_series"] = all_services_calls(EVAL / new)
        pairs.append({"label": label, "old": o, "new": n})
    new_runs = [p["new"] for p in pairs]
    budget = {r["run"]: {"budget_endings": r["budget_endings"], "n_cases": r["n_cases"],
                         "reopen": r["budget_endings"] > r["n_cases"] / 2} for r in new_runs}
    return {"pairs": pairs, "rule_4b": _rule_4b(new_runs, REPORTS["p2c0"]["rule_4b"]), "budget_rule": budget}


_COLS = ("| Koşu | Klasör | Bitişler | Geçerli son cevap | Araç sayısı (vaka) | İstek | Token giriş / çıkış | "
         "Süre ort / en çok (sn) | En uzun mesaj | Kırpmalı vaka | Bütçe bitişi | Tekrar | Araç hatası | Kesilen sonuç | "
         "HTTP | top-1 (iyimser) | top-3 (iyimser) |")


def _run_row(label: str, r: dict) -> str:
    er = ", ".join(f"{k} {v}" for k, v in r["end_reasons"].items())
    tc = ", ".join(f"{k}: {v}" for k, v in r["tool_calls"].items())
    http = ", ".join(f"{k}: {v}" for k, v in r["http"].items())
    return (f"| {label} | `{r['run']}` | {er} | {r['schema_valid']}/{r['n_cases']} | {tc} | {r['requests']} | "
            f"{r['tokens_input']} / {r['tokens_output']} | {r['duration_s_mean']} / {r['duration_s_max']} | "
            f"{r['max_message_tokens']} | {r['cases_with_drop']} | {r['budget_endings']} | {r['repeated_calls']} | "
            f"{r['tool_errors']} | {r['tool_truncated']} | {http} | {r['info_top1']}/{r['n_cases']} | "
            f"{r['info_top3']}/{r['n_cases']} |")


def render_p2c0(rep: dict) -> str:
    L = ["# P2c-0 pilot tasarım turu", "",
         "Komutla üretilir: `python tools/agent_report.py --report p2c0` (kaynak `eval_responses/`'teki altı pilot "
         "koşusu). Tek tur (DECISIONS 2026-11-13): onaylı iki değişiklik (A zaman varsayılanı ve görev cümlesi, "
         "B servissiz `metric_series`), pilot bir kez yeniden koşuldu; bu koşudan sonra istem, araçlar ve sınırlar donar. "
         "**Pilot tasarım setidir: isabet (top-1 / top-3) iki turda da iyimser okunur ve hiçbir karara girmez.**", "",
         "## Eski ve yeni pilot", "", _COLS, "|" + "---|" * 17]
    for p in rep["pairs"]:
        L.append(_run_row(f"{p['label']}: eski (P2b, `{p['old']['prompt_sha256'][:8]}`)", p["old"]))
        L.append(_run_row(f"{p['label']}: yeni (P2c-0, `{p['new']['prompt_sha256'][:8]}`)", p["new"]))
    L += ["", "## Servissiz `metric_series` (yeni koşular)", "",
          "| Koşu | Çağrı | Verilen step_s (çağrı) | Kesilen | Araç hatası |", "|---|---|---|---|---|"]
    for p in rep["pairs"]:
        a = p["new"]["all_services_metric_series"]
        st = ", ".join(f"{k}: {v}" for k, v in a["step_s"].items()) or "-"
        L.append(f"| {p['label']} | {a['calls']} | {st} | {a['truncated']} | {a['errors']} |")
    k = rep["rule_4b"]
    L += ["", "## Kurallar (yeni koşulara, aynen)", "",
          f"- **4B kuralı** (DECISIONS 2026-11-13, koşudan önce; `{k['run']}`): geçerli son cevap {k['valid']} / 25 "
          f"(≥ {k['min_valid']}) ve ortalama vaka süresi {k['mean_min']} dk (≤ {k['max_mean_min']}) → "
          f"**{'geçti: 4B P2’de kalır' if k['passed'] else 'kaldı: 4B P2’ye girmez'}**.",
          "- **Bütçe yeniden açma kuralı** (DECISIONS 2026-11-09: vakaların yarısından çoğu bütçe yüzünden biterse): " +
          "; ".join(f"`{run}` {v['budget_endings']}/{v['n_cases']}" for run, v in rep["budget_rule"].items()) +
          f" → **{'yeniden açılır' if any(v['reopen'] for v in rep['budget_rule'].values()) else 'tetiklenmedi'}**.",
          "", "## Vakalar (yeni koşular)", ""]
    for p in rep["pairs"]:
        L += _case_table(p["label"], p["new"])
    return "\n".join(L)


def _case_table(label: str, r: dict) -> list[str]:
    L = [f"### {label}", "", "| Vaka | Bitiş | Araç | İstek | Süre (sn) | En uzun mesaj | Kırpmalı tur | Tekrar | "
         "Araç hatası | top-1 / top-3 (bilgi) |", "|---|---|---|---|---|---|---|---|---|---|"]
    for c in r["cases"]:
        hit = f"{'evet' if c['top1'] else 'hayır'} / {'evet' if c['top3'] else 'hayır'}"
        L.append(f"| `{c['incident_id']}` | {c['end_reason']} | {c['n_tool_calls']} | {c['n_requests']} | "
                 f"{c['duration_s']} | {c['max_message_tokens']} | {c['turns_with_drop']} | {c['repeated_calls']} | "
                 f"{c['tool_errors']} | {hit} |")
    L.append("")
    return L


def build() -> dict:
    runs = [{"label": label, **summarize(EVAL / name)} for name, label in RUNS]
    r4 = next(r for r in runs if r["run"] == RULE_4B["run"])
    mean_min = r4["duration_s_mean"] / 60
    rule_4b = {"valid": r4["schema_valid"], "min_valid": RULE_4B["min_valid"], "mean_min": round(mean_min, 2),
               "max_mean_min": RULE_4B["max_mean_min"],
               "passed": r4["schema_valid"] >= RULE_4B["min_valid"] and mean_min <= RULE_4B["max_mean_min"]}
    budget = {r["run"]: {"budget_endings": r["budget_endings"], "n_cases": r["n_cases"],
                         "reopen": r["budget_endings"] > r["n_cases"] / 2} for r in runs}
    return {"runs": runs, "rule_4b": rule_4b, "budget_rule": budget}


def render(rep: dict) -> str:
    L = ["# P2b pilot dumanı", "",
         "Komutla üretilir: `python tools/agent_report.py` (kaynak `eval_responses/`'teki üç pilot koşusu). Pilot "
         "tasarım aşamasıdır: istem, araçlar ve sınırlar pilotta belirlendi; **isabet (top-1 / top-3) yalnız bilgi, "
         "iyimser okunur ve hiçbir karara girmez** (P2b kartı).", "",
         "## Koşular", "",
         "| Koşu | Klasör | Bitişler | Geçerli son cevap | Araç sayısı (vaka) | İstek | Token giriş / çıkış | "
         "Süre ort / en çok (sn) | En uzun mesaj | Kırpmalı vaka | Bütçe bitişi | Tekrar | Araç hatası | Kesilen sonuç | "
         "HTTP | top-1 (bilgi) | top-3 (bilgi) |", "|" + "---|" * 17]
    for r in rep["runs"]:
        er = ", ".join(f"{k} {v}" for k, v in r["end_reasons"].items())
        tc = ", ".join(f"{k}: {v}" for k, v in r["tool_calls"].items())
        http = ", ".join(f"{k}: {v}" for k, v in r["http"].items())
        L.append(f"| {r['label']} | `{r['run']}` | {er} | {r['schema_valid']}/{r['n_cases']} | {tc} | {r['requests']} | "
                 f"{r['tokens_input']} / {r['tokens_output']} | {r['duration_s_mean']} / {r['duration_s_max']} | "
                 f"{r['max_message_tokens']} | {r['cases_with_drop']} | {r['budget_endings']} | {r['repeated_calls']} | "
                 f"{r['tool_errors']} | {r['tool_truncated']} | {http} | {r['info_top1']}/{r['n_cases']} | "
                 f"{r['info_top3']}/{r['n_cases']} |")
    k = rep["rule_4b"]
    L += ["", "## Kurallar", "",
          f"- **4B kuralı** (DECISIONS 2026-11-13, koşudan önce): geçerli son cevap {k['valid']} / 25 (≥ {k['min_valid']}) "
          f"ve ortalama vaka süresi {k['mean_min']} dk (≤ {k['max_mean_min']}) → "
          f"**{'geçti: 4B P2’ye girer' if k['passed'] else 'kaldı: 4B P2’ye girmez'}**.",
          "- **Bütçe yeniden açma kuralı** (DECISIONS 2026-11-09: vakaların yarısından çoğu bütçe yüzünden biterse): " +
          "; ".join(f"`{run}` {v['budget_endings']}/{v['n_cases']}" for run, v in rep["budget_rule"].items()) +
          f" → **{'yeniden açılır' if any(v['reopen'] for v in rep['budget_rule'].values()) else 'tetiklenmedi'}**.",
          "", "## Vakalar", ""]
    for r in rep["runs"]:
        L += [f"### {r['label']}", "", "| Vaka | Bitiş | Araç | İstek | Süre (sn) | En uzun mesaj | Kırpmalı tur | Tekrar | "
              "Araç hatası | top-1 / top-3 (bilgi) |", "|---|---|---|---|---|---|---|---|---|---|"]
        for c in r["cases"]:
            hit = f"{'evet' if c['top1'] else 'hayır'} / {'evet' if c['top3'] else 'hayır'}"
            L.append(f"| `{c['incident_id']}` | {c['end_reason']} | {c['n_tool_calls']} | {c['n_requests']} | "
                     f"{c['duration_s']} | {c['max_message_tokens']} | {c['turns_with_drop']} | {c['repeated_calls']} | "
                     f"{c['tool_errors']} | {hit} |")
        L.append("")
    return "\n".join(L)


# --- P2c dev ---------------------------------------------------------------------------------------------------

def sign_test(b: int, c: int) -> float:
    """Eşleştirilmiş kesin işaret testi, iki yönlü (DECISIONS 2026-11-14): p = 2 · P[Bin(b + c; 0,5) ≤ min(b, c)],
    en çok 1; b + c = 0 ise 1."""
    n = b + c
    if n == 0:
        return 1.0
    return min(1.0, 2 * sum(comb(n, k) for k in range(min(b, c) + 1)) / 2 ** n)


def paired(left: dict[str, bool], right: dict[str, bool], left_name: str, right_name: str) -> dict:
    """Aynı vakalarda iki taraf (vaka → bildi mi): yalnız soldakinin ve yalnız sağdakinin bildiği vaka sayıları,
    p ve okuma ("fark" yönüyle ya da "ayırt edilemedi")."""
    if set(left) != set(right):
        raise ValueError(f"case sets differ: {sorted(set(left) ^ set(right))}")
    b = sorted(k for k in left if left[k] and not right[k])
    c = sorted(k for k in left if right[k] and not left[k])
    p = sign_test(len(b), len(c))
    if p < ALPHA:
        reading = f"fark: {left_name} lehine" if len(b) > len(c) else f"fark: {right_name} lehine"
    else:
        reading = "ayırt edilemedi"
    return {"n": len(left), "left": sum(left.values()), "right": sum(right.values()), "only_left": len(b),
            "only_right": len(c), "only_left_cases": b, "only_right_cases": c, "p": round(p, 4), "reading": reading}


def retry_wait_s(provider: str, n_attempts: int) -> int:
    """Bir isteğin yeniden deneme beklemesi (sn), deneme sayısından (planlama kontrolü şart 2: sağlayıcıya göre)."""
    waits = GEMINI_RETRY_WAITS if provider == "gemini" else (RETRY_WAIT[provider],)
    return sum(waits[:max(0, n_attempts - 1)])


def retries(run_dir: Path) -> dict:
    """Yeniden denemeler: istek başına deneme sayısından; toplam bekleme ayrı sütun (`duration_s` değişmez)."""
    run = json.loads((run_dir / "run.json").read_text(encoding="utf-8"))
    provider = MODELS[run["settings"]["model"]].provider
    turns = _jsonl(run_dir / "turns.jsonl")
    n = [len(t.get("attempts") or []) for t in turns]
    rows = _jsonl(run_dir / "responses.jsonl")
    failed = {t["incident_id"] for t in turns
              if t.get("error") is not None and (t.get("attempts") or [{}])[-1].get("status") in TRANSPORT_ERRORS}
    return {"requests_retried": sum(1 for k in n if k > 1), "retries": sum(max(0, k - 1) for k in n),
            "retry_wait_s": sum(retry_wait_s(provider, k) for k in n),
            "transport_no_answer": sum(1 for r in rows if r["end_reason"] == "no_answer" and r["incident_id"] in failed)}


def _known(run_dir: Path, key: str, cases: set[str] | None = None, set_: str = "dev") -> dict[str, bool]:
    """`set_` vakaları → `key` (top1 / top3) bildi mi; `scores.json`'dan (geçerli cevabı olmayan bilinmemiş)."""
    sc = json.loads((run_dir / "scores.json").read_text(encoding="utf-8"))
    out = {c["incident_id"]: bool(c[key]) for c in sc["cases"] if c["set"] == set_}
    return {k: v for k, v in out.items() if cases is None or k in cases}


def _dev_table(run_dir: Path, set_: str = "dev") -> dict:
    t = json.loads((run_dir / "scores.json").read_text(encoding="utf-8"))["table"][set_]
    return {k: t.get(k) for k in ("n", "top1", "top3", "schema_invalid", "no_answer", "evidence_valid", "brier",
                                  "duration_s_total", "tokens_input", "tokens_output")}


def p1_dev_rows(p1_runs: Path, model: str, set_: str = "dev") -> dict[str, Path]:
    """P1'in `set_` satırları (kural, BARO, daraltma referansı, modelin ham / özet / daraltma): ad → koşu klasörü."""
    spec = json.loads(p1_runs.read_text(encoding="utf-8"))
    base = p1_runs.resolve().parents[1]  # yollar repo köküne göre (results/p1_runs.json)
    out = {}
    for r in spec["rows"]:
        name = r["method"] if r["method"] != "llm" else r["level"] if r["model"] == model else None
        if name and not r["info"]:
            out[name] = base / r["runs"][set_]
    return out


def build_p2c_dev(runs: dict = DEV_RUNS, eval_dir: Path = EVAL, calls_path: Path | None = None,
                  p1_runs: Path | None = None) -> dict:
    cfg = REPORTS["p2c_dev"]
    return _build_agent_set(runs, eval_dir, calls_path or cfg["calls"], p1_runs or cfg["p1_runs"], "dev",
                            DEV_INTERRUPTED, "DEV_RUNS")


def _build_agent_set(runs: dict, eval_dir: Path, calls_path: Path, p1_runs: Path, set_: str, interrupted: list,
                     runs_name: str) -> dict:
    """Dev ve test raporunun ortak hesabı (set adına göre); test için vaka kimliği listeleri `build_p2d`'de düşer."""
    missing = [k for k, (d, _) in runs.items() if d is None]
    if missing:
        raise SystemExit(f"error: {runs_name} not filled yet: {missing}")
    dirs = {k: eval_dir / d for k, (d, _) in runs.items()}
    summ = {k: {"label": runs[k][1], **summarize(dirs[k]), "retry": retries(dirs[k])} for k in runs}
    calls = json.loads(calls_path.read_text(encoding="utf-8"))
    by_live = {r["live"]["dir"]: r for r in calls["runs"]}
    rep = {"runs": summ, "budget_rule": {k: {"budget_endings": s["budget_endings"], "n_cases": s["n_cases"],
                                             "reopen": s["budget_endings"] > s["n_cases"] / 2}
                                         for k, s in summ.items()},
           "calls_file": {"sha256": hashlib.sha256(calls_path.read_bytes()).hexdigest()},
           "interrupted": [{"gemini": g, "qwen": q, "cases": n, "reason": why} for g, q, n, why in interrupted],
           "models": {}}
    known = lambda d, key, cases=None: _known(d, key, cases, set_)  # noqa: E731
    for model, (fkey, lkey) in DEV_MODELS.items():
        live_cases = set(known(dirs[lkey], "top3"))
        file_top3 = known(dirs[fkey], "top3")
        c = by_live.get(runs[lkey][0])
        if c is None:
            raise SystemExit(f"error: {calls_path.name} has no entry for {runs[lkey][0]}")
        m = {"call_level": {"totals": c["totals"],
                            "unexplained": [{"incident_id": cid, **d} for cid, v in sorted(c["cases"].items())
                                            for d in v["diffs"] if d["class"] == "unexplained"]},
             "file_vs_live_top3": {**paired(known(dirs[fkey], "top3", live_cases), known(dirs[lkey], "top3"),
                                            "dosya", "canlı"),
                                   "not_replayed": sorted(set(file_top3) - live_cases)}}
        if c.get("divergence") is not None:
            m["call_level"]["model_diverged"] = sorted(k for k, v in c["divergence"].items() if v["model_diverged"])
        p1 = p1_dev_rows(p1_runs, model, set_)
        m["agent_vs_p1"] = {
            "raw_top3": paired(known(dirs[fkey], "top3"), known(p1["raw"], "top3"), "ajan", "ham"),
            "narrowed_top1": paired(known(dirs[fkey], "top1"), known(p1["narrowed"], "top1"), "ajan", "daraltma")}
        m["p1_rows"] = {name: {"run": d.name, **_dev_table(d, set_)} for name, d in p1.items()}
        m["agent_rows"] = {k: {"run": dirs[k].name, **_dev_table(dirs[k], set_)} for k in (fkey, lkey)}
        rep["models"][model] = m
    g1, g2 = known(dirs["gemini_file"], "top3"), known(dirs["gemini_file_2"], "top3")
    gl = known(dirs["gemini_live"], "top3")
    rep["noise_floor"] = {"file_vs_file_differ": sum(g1[k] != g2[k] for k in g1),
                          "file_vs_live_differ": sum(g1[k] != gl[k] for k in gl), "n_file": len(g1), "n_live": len(gl)}
    return rep


def _cell(p: dict, left: str, right: str) -> str:
    return (f"{left} {p['left']} / {p['n']}, {right} {p['right']} / {p['n']}; yalnız {left} {p['only_left']}, yalnız "
            f"{right} {p['only_right']}; p = {p['p']} → **{p['reading']}**")


def render_p2c_dev(rep: dict) -> str:
    L = ["# P2c dev koşuları", "",
         "Komutla üretilir: `python tools/agent_report.py --report p2c_dev` (kaynak `eval_responses/`'teki dev "
         "koşuları, `results/p2c_dev_calls.json` sha256 `" + rep["calls_file"]["sha256"] + "`, `results/p1_runs.json`'"
         "daki P1 dev koşuları). Tasarım donmuş (DECISIONS 2026-11-14); okuma kuralları koşudan önce yazıldı. "
         "Resmî sonuç P2d'deki test koşusudur; dev okuması tasarımı değiştirmez.", "",
         "## Koşular", "", _COLS.replace("(iyimser)", "(dev)") + " Yeniden deneme (istek / bekleme sn) | "
         "Taşıma hatasıyla cevapsız |", "|" + "---|" * 19]
    for s in rep["runs"].values():
        r = s["retry"]
        L.append(_run_row(s["label"], s) + f" {r['requests_retried']} / {r['retry_wait_s']} | "
                                           f"{r['transport_no_answer']} |")
    L += ["", "Süre sütunu kayıttaki `duration_s` (yeniden deneme beklemesi içinde; istek aralığı beklemesi hariç); "
              "yeniden deneme beklemesi ayrı sütunda.", "",
          "- **Bütçe yeniden açma kuralı** (DECISIONS 2026-11-09): " +
          "; ".join(f"{rep['runs'][k]['label']} {v['budget_endings']}/{v['n_cases']}"
                    for k, v in rep["budget_rule"].items()) +
          f" → **{'yeniden açılır' if any(v['reopen'] for v in rep['budget_rule'].values()) else 'tetiklenmedi'}**.",
          "- **Kod:** " + "; ".join(f"{s['label']} `{s['repo_commit'][:7]}`" for s in rep["runs"].values()) +
          ". Dosya koşuları ile canlı koşu arasındaki kod farkı yalnız canlı koşucu (`tools/agent_live.py`: yerel "
          "sunucu her oynatmadan önce yeniden açılır, başta takas denetimi); `src/` ve istem aynı.",
          f"- **Teknik kesinti:** {len(rep.get('interrupted', []))} (puanlanmadı; canlı koşu baştan koşuldu): " +
          "; ".join(f"`{i['gemini']}` / `{i['qwen']}`, {i['cases']} vaka, {i['reason']}"
                    for i in rep.get("interrupted", [])) + ".",
          "- **Okuma notu (sonuçtan önce yazıldı, DECISIONS 2026-11-15):** 4B dosya koşusunda yerel sunucunun istem "
          "önbelleği önceki vakalardan doluydu, canlıda her vaka boş önbellekle başladı; \"çıktı aynı, model "
          "ayrıştı\" çıkarsa sayılır ve bu fark olası neden olarak sınırlamalara yazılır.",
          "", "## Dosya ↔ canlı (DECISIONS 2026-11-14, üç katman)", ""]
    for model, m in rep["models"].items():
        t = m["call_level"]["totals"]
        L += [f"### {model}", "",
              f"- **(1) Çağrı düzeyi:** {t['calls']} canlı çağrı ({t['cases']} vaka): aynı {t.get('same', 0)}, "
              f"bilinen tür (`zero_duration`) {t.get('zero_duration', 0)}, **açıklanamayan "
              f"{t.get('unexplained', 0)}** (beklenen 0)."]
        for u in m["call_level"]["unexplained"]:
            L.append(f"  - `{u['incident_id']}` tur {u['turn']}: `{u['call']}` (tanı: {u['diagnosis'] or 'yok'})")
        if "model_diverged" in m["call_level"]:
            d = t.get("divergence", {})
            L.append(f"- **4B denetimi:** {d.get('cases_paired')} vakada çıktı aynıyken model ayrıştı: "
                     f"{d.get('model_diverged')} ({', '.join(f'`{x}`' for x in m['call_level']['model_diverged']) or '-'}); "
                     f"bir araç çıktısı farklı: {d.get('output_differs')}; baştan sona aynı: {d.get('identical')}.")
        f = m["file_vs_live_top3"]
        L += [f"- **(2) Sonuç düzeyi, top-3 (eşleştirilmiş kesin işaret testi):** {_cell(f, 'dosya', 'canlı')}."
              + (f" Oynatılamadı (çiftten düştü): {', '.join(f'`{x}`' for x in f['not_replayed'])}."
                 if f["not_replayed"] else ""), ""]
    nf = rep["noise_floor"]
    L += [f"- **(3) Gürültü tabanı (Gemini, betimsel):** top-3 sonucu ayrışan vaka: dosya 1 ↔ dosya 2 "
          f"{nf['file_vs_file_differ']} / {nf['n_file']}, dosya 1 ↔ canlı {nf['file_vs_live_differ']} / {nf['n_live']}.",
          "", "## Ajan ↔ P1 (DECISIONS 2026-11-14, model başına iki hücre)", "",
          "Ajan tarafı dosya modunun ilk koşusu; P1 tarafı aynı modelin dev koşuları (P1d a1, gerçek ad). Geçerli "
          "cevabı olmayan vaka bilinmemiş. Dört hücrede çoklu karşılaştırma düzeltmesi yok.", ""]
    for model, m in rep["models"].items():
        a = m["agent_vs_p1"]
        L += [f"- **{model}, (a) ajan ↔ ham, top-3:** {_cell(a['raw_top3'], 'ajan', 'ham')}.",
              f"- **{model}, (b) ajan ↔ daraltma, top-1:** {_cell(a['narrowed_top1'], 'ajan', 'daraltma')}."]
    L += ["", "## Öteki ölçüler (yalnız sayı; dev, 18 vaka)", "",
          "| Model | Satır | Koşu | top-1 | top-3 | Şema dışı | Cevapsız | Kanıt geçerli | Brier | Süre toplam (sn) | "
          "Token giriş / çıkış |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for model, m in rep["models"].items():
        for name, r in [*m["agent_rows"].items(), *m["p1_rows"].items()]:
            label = rep["runs"][name]["label"] if name in rep["runs"] else name
            L.append(f"| {model} | {label} | `{r['run']}` | {r['top1']} | {r['top3']} | {r['schema_invalid']} | "
                     f"{r['no_answer']} | {r['evidence_valid']} | {r['brier']} | {r['duration_s_total']} | "
                     f"{r['tokens_input']} / {r['tokens_output']} |")
    L += ["", "## Vakalar", ""]
    for s in rep["runs"].values():
        L += _case_table(s["label"], s)
    return "\n".join(L)


# --- P2d test ----------------------------------------------------------------------------------------------------

def _table_dev_test(dev_dir: Path, test_dir: Path) -> dict:
    return {"dev": {"run": dev_dir.name, **_dev_table(dev_dir, "dev")},
            "test": {"run": test_dir.name, **_dev_table(test_dir, "test")}}


def build_p2d(runs: dict | None = None, eval_dir: Path = EVAL, calls_path: Path | None = None,
              p1_runs: Path | None = None, dev_runs: dict = DEV_RUNS, dev_eval_dir: Path | None = None) -> dict:
    """Test raporu: dev raporunun hesabı test setinde + dev–test okuması (iki dosya satırı) + dev ve test yan yana
    sonuç tablosu. Vaka kimliği taşıyan bütün alanlar düşer ya da sayıya iner (planlama kontrolü 2026-11-17 şart 3)."""
    from aiops_rca.results import dev_test_reading

    runs = TEST_RUNS if runs is None else runs
    cfg = REPORTS["p2d"]
    calls_path, p1_runs = calls_path or cfg["calls"], p1_runs or cfg["p1_runs"]
    dev_eval_dir = dev_eval_dir or eval_dir
    rep = _build_agent_set(runs, eval_dir, calls_path, p1_runs, "test", TEST_INTERRUPTED, "TEST_RUNS")
    for s in rep["runs"].values():
        s.pop("cases")
    for model, (fkey, _) in DEV_MODELS.items():
        m = rep["models"][model]
        m["call_level"].pop("unexplained")
        m["call_level"].pop("model_diverged", None)
        f = m["file_vs_live_top3"]
        f["not_replayed"] = len(f["not_replayed"])
        for cell in (f, *m["agent_vs_p1"].values()):
            cell.pop("only_left_cases")
            cell.pop("only_right_cases")
        dev3 = _known(dev_eval_dir / dev_runs[fkey][0], "top3", set_="dev")
        test3 = _known(eval_dir / runs[fkey][0], "top3", set_="test")
        m["dev_test_reading"] = dev_test_reading(sum(dev3.values()), len(dev3), sum(test3.values()), len(test3))
        keys = [k for k in runs if rep["runs"][k]["model"] == model]
        m["agent_rows"] = {k: _table_dev_test(dev_eval_dir / dev_runs[k][0], eval_dir / runs[k][0]) for k in keys}
        p1_dev, p1_test = p1_dev_rows(p1_runs, model, "dev"), p1_dev_rows(p1_runs, model, "test")
        m["p1_rows"] = {name: _table_dev_test(p1_dev[name], p1_test[name]) for name in p1_dev}
    spec = json.loads(p1_runs.read_text(encoding="utf-8"))
    base = p1_runs.resolve().parents[1]
    rep["p1_info"] = {f"{r['model']} {r['level']}": _table_dev_test(base / r["runs"]["dev"], base / r["runs"]["test"])
                      for r in spec["rows"] if r["method"] == "llm" and r["model"] not in DEV_MODELS}
    return rep


def _reach(dev: int, n_dev: int, n_test: int) -> str:
    """Dev top-3'üne göre "fark" okuması veren test top-3 değerleri (önceden hesaplanabilir güç)."""
    from aiops_rca.results import dev_test_reading

    ts = [t for t in range(n_test + 1) if dev_test_reading(dev, n_dev, t, n_test)["reading"] != "none"]
    lo = [t for t in ts if t * n_dev < dev * n_test]
    hi = [t for t in ts if t * n_dev > dev * n_test]
    parts = ([f"≤ {max(lo)}"] if lo else []) + ([f"≥ {min(hi)}"] if hi else [])
    return " ya da ".join(parts) or "yok"


def render_p2d(rep: dict) -> str:
    from aiops_rca.results import READING_TEXT as DT_TEXT

    L = ["# P2d test koşuları", "",
         "Komutla üretilir: `python tools/agent_report.py --report p2d` (kaynak `eval_responses/`'teki test ve dev "
         "koşuları, `results/p2d_test_calls.json` sha256 `" + rep["calls_file"]["sha256"] + "`, `results/p1_runs.json`'"
         "daki P1 koşuları). Tasarım donmuş (DECISIONS 2026-11-14); okuma kuralları koşudan önce yazıldı (DECISIONS "
         "2026-11-14, 2026-11-16). **Resmî sonuç budur.** Testte yalnız toplamlar: vaka başına sonuç yok.", "",
         "## Koşular", "", _COLS.replace("(iyimser)", "(test)") + " Yeniden deneme (istek / bekleme sn) | "
         "Taşıma hatasıyla cevapsız |", "|" + "---|" * 19]
    for s in rep["runs"].values():
        r = s["retry"]
        L.append(_run_row(s["label"], s) + f" {r['requests_retried']} / {r['retry_wait_s']} | "
                                           f"{r['transport_no_answer']} |")
    L += ["", "Süre sütunu kayıttaki `duration_s` (yeniden deneme beklemesi içinde; istek aralığı beklemesi hariç); "
              "yeniden deneme beklemesi ayrı sütunda.", "",
          "- **Bütçe yeniden açma kuralı** (DECISIONS 2026-11-09; testte yalnız sayılır, tasarım donmuş): " +
          "; ".join(f"{rep['runs'][k]['label']} {v['budget_endings']}/{v['n_cases']}"
                    for k, v in rep["budget_rule"].items()) +
          f" → {'tetiklenirdi' if any(v['reopen'] for v in rep['budget_rule'].values()) else 'tetiklenmedi'}.",
          "- **Kod:** " + "; ".join(f"{s['label']} `{s['repo_commit'][:7]}`" for s in rep["runs"].values()) +
          "; istem " + ", ".join(sorted({f"`{s['prompt_sha256'][:8]}`" for s in rep["runs"].values()})) + ".",
          f"- **Teknik kesinti:** {len(rep['interrupted'])}" +
          (" (puanlanmadı; koşu baştan koşuldu): " + "; ".join(
              f"`{i['gemini']}` / `{i['qwen']}`, {i['cases']} vaka, {i['reason']}" for i in rep["interrupted"])
           if rep["interrupted"] else "") + ".",
          "- **Okuma notu (sonuçtan önce yazıldı, DECISIONS 2026-11-15):** 4B dosya koşusunda yerel sunucunun istem "
          "önbelleği önceki vakalardan doluydu, canlıda her vaka boş önbellekle başladı; \"çıktı aynı, model "
          "ayrıştı\" çıkarsa sayılır ve bu fark olası neden olarak sınırlamalara yazılır.",
          "", "## Dosya ↔ canlı (DECISIONS 2026-11-14, üç katman)", ""]
    for model, m in rep["models"].items():
        t = m["call_level"]["totals"]
        L += [f"### {model}", "",
              f"- **(1) Çağrı düzeyi:** {t['calls']} canlı çağrı ({t['cases']} vaka): aynı {t.get('same', 0)}, "
              f"bilinen tür (`zero_duration`) {t.get('zero_duration', 0)}, **açıklanamayan "
              f"{t.get('unexplained', 0)}** (beklenen 0; ayrıntı yalnız hata analizi maddesinde)."]
        if "divergence" in t:
            d = t["divergence"]
            L.append(f"- **4B denetimi:** {d['cases_paired']} vakada çıktı aynıyken model ayrıştı: "
                     f"{d['model_diverged']}; bir araç çıktısı farklı: {d['output_differs']}; baştan sona aynı: "
                     f"{d['identical']}.")
        f = m["file_vs_live_top3"]
        L += [f"- **(2) Sonuç düzeyi, top-3 (eşleştirilmiş kesin işaret testi):** {_cell(f, 'dosya', 'canlı')}."
              + (f" Oynatılamadı (çiftten düştü): {f['not_replayed']} vaka." if f["not_replayed"] else ""), ""]
    nf = rep["noise_floor"]
    L += [f"- **(3) Gürültü tabanı (Gemini, betimsel):** top-3 sonucu ayrışan vaka: dosya 1 ↔ dosya 2 "
          f"{nf['file_vs_file_differ']} / {nf['n_file']}, dosya 1 ↔ canlı {nf['file_vs_live_differ']} / {nf['n_live']}.",
          "", "## Ajan ↔ P1 (DECISIONS 2026-11-14, model başına iki hücre)", "",
          "Ajan tarafı dosya modunun ilk koşusu; P1 tarafı aynı modelin test koşuları (P1e). Geçerli cevabı olmayan "
          "vaka bilinmemiş. Dört hücrede çoklu karşılaştırma düzeltmesi yok.", ""]
    for model, m in rep["models"].items():
        a = m["agent_vs_p1"]
        L += [f"- **{model}, (a) ajan ↔ ham, top-3:** {_cell(a['raw_top3'], 'ajan', 'ham')}.",
              f"- **{model}, (b) ajan ↔ daraltma, top-1:** {_cell(a['narrowed_top1'], 'ajan', 'daraltma')}."]
    L += ["", "## Dev–test (DECISIONS 2026-11-16: yalnız iki dosya satırı, top-3, iki yönlü Fisher)", ""]
    for model, m in rep["models"].items():
        d = m["dev_test_reading"]
        L.append(f"- **{model}, ajan dosya (1. koşu):** dev {d['dev_top3']} / {d['n_dev']}, test {d['test_top3']} / "
                 f"{d['n_test']}; p = {d['p']} → **{DT_TEXT[d['reading']]}** (\"fark\" için test "
                 f"{_reach(d['dev_top3'], d['n_dev'], d['n_test'])}).")
    L += ["", "Öteki satırlarda dev ve test yalnız sayı (aşağıdaki tablo).", "",
          "## Sonuç tablosu (dev ve test yan yana; öteki ölçüler testte, yalnız sayı)", "",
          "| Model | Satır | Koşu (test) | dev top-1 | dev top-3 | test top-1 | test top-3 | Şema dışı | Cevapsız | "
          "Kanıt geçerli | Brier | Süre toplam (sn) | Token giriş / çıkış |", "|" + "---|" * 13]

    def row(model, label, r):
        d, t = r["dev"], r["test"]
        return (f"| {model} | {label} | `{t['run']}` | {d['top1']} / {d['n']} | {d['top3']} / {d['n']} | "
                f"{t['top1']} / {t['n']} | {t['top3']} / {t['n']} | {t['schema_invalid']} | {t['no_answer']} | "
                f"{t['evidence_valid']} | {t['brier']} | {t['duration_s_total']} | {t['tokens_input']} / "
                f"{t['tokens_output']} |")

    for model, m in rep["models"].items():
        for name, r in m["agent_rows"].items():
            L.append(row(model, "ajan, " + rep["runs"][name]["label"], r))
        for name, r in m["p1_rows"].items():
            L.append(row(model, f"P1 {name}", r))
    for cell, r in rep["p1_info"].items():
        model, level = cell.rsplit(" ", 1)
        L.append(row(model, f"P1 {level} (bilgi)", r))
    L.append("")
    return "\n".join(L)


# --- P2e ---------------------------------------------------------------------------------------------------------
# HANDOFF 2026-11-28 P2e kartı: aynı 30 yeni vakada (set `p2e`, ana blok `cases.P2E_MAIN_N`) A ↔ B. Ölçüt koşudan önce
# yazıldı ve bu kodla dondu (4. madde); koşulardan sonra yalnız `P2E_RUNS` klasörleri ve `P2E_INTERRUPTED` yazılır.

P2E_GEMINI, P2E_QWEN = "gemini-3.5-flash-lite", "qwen3.5-4b"
P2E_PROMPT_A = "5e259201605b4f4742373adf4e8adc346a8d2aaad2ce652825469e173efb3f17"  # donmuş P2 ajanı
P2E_PROMPT_B = "d237c17e93f82acf1bca8ee6b9e4efcca0e8500c73f41c7c12ea8365ef7bfd03"  # --narrowed-start
# Anahtar → (klasör, etiket); klasörler koşulardan sonra yazılır.
P2E_RUNS: dict[str, tuple[str | None, str]] = {
    "gemini_a": ("20261129T200952Z-agent", "Gemini, A (donmuş P2 ajanı)"),
    "gemini_a2": ("20261129T203314Z-agent", "Gemini, A, 2. koşu (gürültü tabanı)"),
    "gemini_b": ("20261130T103748Z-agent", "Gemini, B (daraltma tablosuyla başlar)"),
    "gemini_p1_narrowed": ("20261130T110029Z-llm", "Gemini, P1 daraltma (bilgi)"),
    "qwen_a": ("20261129T214201Z-agent", "qwen3.5-4b, A (donmuş P2 ajanı)"),
    "qwen_b": ("20261129T235423Z-agent", "qwen3.5-4b, B (daraltma tablosuyla başlar)")}
# Ajan koşusunun beklenen modeli ve kolu (B = `narrowed_start`).
_P2E_AGENT = {"gemini_a": (P2E_GEMINI, False), "gemini_a2": (P2E_GEMINI, False), "gemini_b": (P2E_GEMINI, True),
              "qwen_a": (P2E_QWEN, False), "qwen_b": (P2E_QWEN, True)}
# Teknik kesintiler (puanlanmaz; puanlamadan önce yazılır): (klasör, oynatılan vaka, neden).
P2E_INTERRUPTED: list[tuple[str, int, str]] = [
    ("20261129T210117Z-agent", 11, "Gemini B: günlük kota doldu (HTTP 429), 10 cevapsız; durduruldu, ertesi gün baştan "
                                   "koşuldu (`llm_cache/`'te kalır)")]
REPORTS["p2e"] = {"out": REPO / "results" / "p2e"}


def _p2e_check_run(key: str, run_dir: Path) -> None:
    """Koşu kaydı karta uyuyor mu: set yalnız `p2e`; ajan koşusunda model, istem sha'sı ve kol; P1 satırında Gemini
    daraltma. Uymazsa rapor üretilmez."""
    run = json.loads((run_dir / "run.json").read_text(encoding="utf-8"))
    s = run["settings"]
    errs = [] if run["sets"] == ["p2e"] else [f"sets {run['sets']}"]
    if key in _P2E_AGENT:
        model, b = _P2E_AGENT[key]
        want = P2E_PROMPT_B if b else P2E_PROMPT_A
        errs += [f"{k} {v!r}" for k, v, ok in (("method", run["method"], run["method"] == "agent"),
                                               ("model", s["model"], s["model"] == model),
                                               ("store", s.get("store"), s.get("store") == "FileStore"),
                                               ("prompt_sha256", s["prompt_sha256"], s["prompt_sha256"] == want),
                                               ("narrowed_start", s.get("narrowed_start", False),
                                                s.get("narrowed_start", False) is b)) if not ok]
    else:
        errs += [f"{k} {v!r}" for k, v, ok in (("method", run["method"], run["method"] == "llm"),
                                               ("model", s["model"], s["model"] == P2E_GEMINI),
                                               ("level", s.get("level"), s.get("level") == "narrowed")) if not ok]
    if errs:
        raise SystemExit(f"error: P2E_RUNS[{key!r}] ({run_dir.name}) does not match the card: {', '.join(errs)}")


def _p2e_cell(left: dict[str, bool], right: dict[str, bool], left_name: str, right_name: str) -> dict:
    """Eşli kesin test (`paired`), vaka kimlikleri düşer (yalnız toplamlar)."""
    p = paired(left, right, left_name, right_name)
    p.pop("only_left_cases")
    p.pop("only_right_cases")
    return p


def build_p2e(runs: dict | None = None, eval_dir: Path = EVAL, expected_cases: set[str] | None = None) -> dict:
    """P2e raporu. Her koşu aynı ana blokta (`expected_cases`; verilmezse `load_labels(("p2e",))`'in 30'u) olmalı.
    Birincil: Gemini top-1, B ↔ A; geçer = p < ALPHA ve B lehine. İkincil (karar vermez): Gemini top-3, 4B top-1 ve
    top-3. Bilgi: A ↔ A2 gürültü tabanı, B ↔ P1 daraltma top-1. Vaka kimliği çıktıya girmez."""
    from aiops_rca.cases import P2E_MAIN_N, load_labels

    runs = P2E_RUNS if runs is None else runs
    missing = [k for k, (d, _) in runs.items() if d is None]
    if missing:
        raise SystemExit(f"error: P2E_RUNS not filled yet: {missing}")
    if expected_cases is None:
        expected_cases = set(load_labels(("p2e",), final_test=True))
    if len(expected_cases) != P2E_MAIN_N:
        raise SystemExit(f"error: expected {P2E_MAIN_N} p2e cases, got {len(expected_cases)}")
    dirs = {k: eval_dir / d for k, (d, _) in runs.items()}
    for k, d in dirs.items():
        _p2e_check_run(k, d)
    known = {k: {key: _known(d, key, set_="p2e") for key in ("top1", "top3")} for k, d in dirs.items()}
    for k, v in known.items():
        if set(v["top1"]) != expected_cases:
            raise SystemExit(f"error: P2E_RUNS[{k!r}] case set is not the p2e main block "
                             f"({len(set(v['top1']) & expected_cases)} of {P2E_MAIN_N} shared, {len(v['top1'])} cases)")
    agent = {}
    for k in _P2E_AGENT:
        s = {"label": runs[k][1], **summarize(dirs[k]), "retry": retries(dirs[k])}
        s.pop("cases")
        agent[k] = s
    primary = _p2e_cell(known["gemini_b"]["top1"], known["gemini_a"]["top1"], "B", "A")
    primary["passed"] = primary["p"] < ALPHA and primary["only_left"] > primary["only_right"]
    a, a2 = known["gemini_a"], known["gemini_a2"]
    return {
        "n_cases": P2E_MAIN_N,
        "runs": agent,
        "interrupted": [{"run": d, "cases": n, "reason": why} for d, n, why in P2E_INTERRUPTED],
        "budget_rule": {k: {"budget_endings": s["budget_endings"], "n_cases": s["n_cases"]} for k, s in agent.items()},
        "primary": primary,
        "secondary": {"gemini_top3": _p2e_cell(known["gemini_b"]["top3"], a["top3"], "B", "A"),
                      "qwen_top1": _p2e_cell(known["qwen_b"]["top1"], known["qwen_a"]["top1"], "B", "A"),
                      "qwen_top3": _p2e_cell(known["qwen_b"]["top3"], known["qwen_a"]["top3"], "B", "A")},
        "info": {"noise_floor": {key: sum(a[key][c] != a2[key][c] for c in expected_cases) for key in ("top1", "top3")},
                 "b_vs_p1_narrowed_top1": _p2e_cell(known["gemini_b"]["top1"], known["gemini_p1_narrowed"]["top1"],
                                                    "B", "P1 daraltma")},
        "rows": {k: {"label": runs[k][1], "run": dirs[k].name, **_dev_table(dirs[k], "p2e")} for k in runs}}


def render_p2e(rep: dict) -> str:
    n = rep["n_cases"]
    pr = rep["primary"]
    L = ["# P2e: ajan daraltma tablosuyla başlar (yeni vakalar)", "",
         "Komutla üretilir: `python tools/agent_report.py --report p2e` (kaynak `eval_responses/`'teki P2e koşuları; "
         f"set `p2e`, ana blok {n} vaka, HANDOFF 2026-11-28 P2e kartı). Ölçüt koşudan önce yazıldı ve puanlama kodu "
         "koşulardan önce dondu. Tek değişiklik: B kolunda ajanın ilk mesajı P1 daraltmasının tam girdisini taşır. "
         "Aday testteki sonuçtan türedi; sonuç \"testteki farkın yeni vakalarda tekrarı\" olarak okunur. "
         "Yalnız toplamlar: vaka başına sonuç yok. P2d sonucu değişmez.", "",
         "## Birincil ölçüt (Gemini, top-1, B ↔ A; eşli kesin iki yönlü test, p < 0,05 ve B lehine)", "",
         f"- {_cell(pr, 'B', 'A')}.",
         f"- **Sonuç: {'geçti — araç Gemini ajanını iyileştirdi' if pr['passed'] else 'geçmedi'}.**"
         + ("" if pr["passed"] else " Donmuş P2 ajanı tek ajan satırı kalır; \"geçmedi\" etkisiz demek değildir."), "",
         "## İkincil satırlar (önceden yazılı; karar vermez, çoklu karşılaştırma iddiası yok)", "",
         f"- **Gemini, top-3:** {_cell(rep['secondary']['gemini_top3'], 'B', 'A')}.",
         f"- **qwen3.5-4b, top-1:** {_cell(rep['secondary']['qwen_top1'], 'B', 'A')}.",
         f"- **qwen3.5-4b, top-3:** {_cell(rep['secondary']['qwen_top3'], 'B', 'A')}.", "",
         "## Bilgi satırları (ölçüt değil)", "",
         f"- **Gürültü tabanı (Gemini A ↔ A 2. koşu):** sonucu ayrışan vaka top-1 {rep['info']['noise_floor']['top1']} "
         f"/ {n}, top-3 {rep['info']['noise_floor']['top3']} / {n}.",
         f"- **B ↔ P1 daraltma (Gemini, top-1):** {_cell(rep['info']['b_vs_p1_narrowed_top1'], 'B', 'P1 daraltma')}.",
         "", "## Teknik", "",
         f"- **Teknik kesinti:** {len(rep['interrupted'])}" +
         (" (puanlanmadı; koşu baştan koşuldu): " + "; ".join(f"`{i['run']}`, {i['cases']} vaka, {i['reason']}"
                                                            for i in rep["interrupted"]) if rep["interrupted"] else "")
         + ".",
         "- **Bütçe bitişi:** " + "; ".join(f"{rep['runs'][k]['label']} {v['budget_endings']}/{v['n_cases']}"
                                            for k, v in rep["budget_rule"].items()) + ".",
         "- **Kod:** " + "; ".join(f"{s['label']} `{s['repo_commit'][:7]}`" for s in rep["runs"].values()) +
         "; istem " + ", ".join(sorted({f"`{s['prompt_sha256'][:8]}`" for s in rep["runs"].values()})) + ".", "",
         "## Ajan koşuları", "", _COLS.replace("(iyimser)", "(p2e)") + " Yeniden deneme (istek / bekleme sn) | "
         "Taşıma hatasıyla cevapsız |", "|" + "---|" * 19]
    for s in rep["runs"].values():
        r = s["retry"]
        L.append(_run_row(s["label"], s) + f" {r['requests_retried']} / {r['retry_wait_s']} | "
                                           f"{r['transport_no_answer']} |")
    L += ["", "## Sonuç tablosu", "",
          "| Satır | Koşu | top-1 | top-3 | Şema dışı | Cevapsız | Kanıt geçerli | Brier | Süre toplam (sn) | "
          "Token giriş / çıkış |", "|" + "---|" * 10]
    for r in rep["rows"].values():
        L.append(f"| {r['label']} | `{r['run']}` | {r['top1']} / {r['n']} | {r['top3']} / {r['n']} | "
                 f"{r['schema_invalid']} | {r['no_answer']} | {r['evidence_valid']} | {r['brier']} | "
                 f"{r['duration_s_total']} | {r['tokens_input']} / {r['tokens_output']} |")
    L.append("")
    return "\n".join(L)


# --- P3 ----------------------------------------------------------------------------------------------------------
# HANDOFF 2026-12-02 P3 kartı ve DECISIONS 2026-12-02: kurum kendi sunucusunda daha büyük açık model çalıştırırsa ne
# kazanır. P1 hattı birebir (daraltma seviyesi), test + p2e ana blok = 48 vaka. Ölçüt koşudan önce yazıldı ve bu kodla
# dondu (3. madde); koşulardan sonra yalnız `P3_RUNS` klasörleri ve `P3_INTERRUPTED` yazılır.

P3_PROMPT = "6d05378eba8c386d3e5e32638997a1302dd0de625abd60a160f90396b7f1e3ce"  # P1 istemi (DECISIONS 2026-11-01)
P3_SETS = frozenset({"test", "p2e"})
# Anahtar → (klasörler, etiket); klasörler koşulardan sonra yazılır. Dizüstü 4B iki klasör: P1e'nin resmî test koşusu
# ve P3'te koşulan p2e koşusu.
P3_RUNS: dict[str, tuple[tuple[str, ...] | None, str]] = {
    "kaggle_27b": (("20261202T124203Z-llm",), "qwen3.5-27b, Kaggle T4 × 2"),
    "kaggle_4b": (("20261204T222501Z-llm",), "qwen3.5-4b, Kaggle T4 × 2"),
    "kaggle_9b": (("20261204T234146Z-llm",), "qwen3.5-9b, Kaggle T4 × 2 (bilgi)"),
    "kaggle_35b_a3b": (("20261205T015559Z-llm",), "qwen3.5-35b-a3b, Kaggle T4 × 2 (bilgi)"),
    "laptop_4b": (("20261104T200033Z-llm", "20261202T121414Z-llm"), "qwen3.5-4b, dizüstü CPU (bilgi: platform)"),
    "narrowing": (("20261202T121156Z-narrowing",), "Daraltma referansı (modelsiz)")}
# LLM koşusunun beklenen modeli ve Kaggle'da mı (`--server`, `image` boş) yoksa dizüstünde mi (Docker imajı).
_P3_LLM = {"kaggle_27b": ("qwen3.5-27b", True), "kaggle_4b": ("qwen3.5-4b", True), "kaggle_9b": ("qwen3.5-9b", True),
           "kaggle_35b_a3b": ("qwen3.5-35b-a3b", True), "laptop_4b": ("qwen3.5-4b", False)}
# Teknik kesintiler (puanlanmaz; puanlamadan önce yazılır): (klasör, oynatılan vaka, neden).
P3_INTERRUPTED: list[tuple[str, int, str]] = []
REPORTS["p3"] = {"out": REPO / "results" / "p3"}
_P3_ADD = ("n", "top1", "top3", "schema_invalid", "no_answer", "input_over_budget", "input_empty", "duration_s_total")


def _p3_check_run(key: str, run_dir: Path, llm: dict = _P3_LLM) -> list[str]:
    """Koşu kaydı karta uyuyor mu; uymayan alanlar (boşsa uyuyor). Set yalnız test / p2e. `llm`: anahtar → (model,
    Kaggle mı); eşlemede olmayan anahtar daraltma referansıdır (P3b kendi eşlemesini verir)."""
    run = json.loads((run_dir / "run.json").read_text(encoding="utf-8"))
    s = run.get("settings") or {}
    errs = [] if run["sets"] and set(run["sets"]) <= P3_SETS else [f"sets {run['sets']}"]
    if key not in llm:
        return errs + ([] if run["method"] == "narrowing" else [f"method {run['method']!r}"])
    model, kaggle = llm[key]
    server = s.get("server")
    checks = [("method", run["method"], run["method"] == "llm"), ("model", s.get("model"), s.get("model") == model),
              ("level", s.get("level"), s.get("level") == "narrowed"), ("alias", s.get("alias"), s.get("alias") is False),
              ("prompt_sha256", s.get("prompt_sha256"), s.get("prompt_sha256") == P3_PROMPT)]
    if kaggle:
        checks += [("image", s.get("image"), s.get("image") is None),
                   ("server", server, isinstance(server, dict) and server.get("platform") == "kaggle"
                    and server.get("model") == model)]
    else:
        checks += [("image", s.get("image"), s.get("image") == IMAGE), ("server", server, server is None)]
    return errs + [f"{k} {v!r}" for k, v, ok in checks if not ok]


def _p3_load(key: str, dirs: list[Path], llm: dict = _P3_LLM) -> dict:
    """Bir satırın klasörleri birlikte: vaka → (top1, top3), toplanabilir ölçüler, süreler, GPU, kod."""
    known, table, durations, gpus, commits = {}, dict.fromkeys(_P3_ADD, 0), [], set(), set()
    for d in dirs:
        errs = _p3_check_run(key, d, llm)
        if errs:
            raise SystemExit(f"error: P3_RUNS[{key!r}] ({d.name}) does not match the card: {', '.join(errs)}")
        run = json.loads((d / "run.json").read_text(encoding="utf-8"))
        sc = json.loads((d / "scores.json").read_text(encoding="utf-8"))
        for c in sc["cases"]:
            if c["incident_id"] in known:
                raise SystemExit(f"error: P3_RUNS[{key!r}] case appears twice across its runs")
            known[c["incident_id"]] = (bool(c["top1"]), bool(c["top3"]))
            if c.get("duration_s") is not None:
                durations.append(c["duration_s"])
        for k in _P3_ADD:
            table[k] = round(table[k] + (sc["table"]["all"].get(k) or 0), 3)
        server = (run.get("settings") or {}).get("server")
        gpus |= {g["name"] for g in server["gpus"]} if server else set()
        commits.add(run["repo_commit"][:7])
    speed = {"median_s": round(statistics.median(durations), 1), "mean_s": round(statistics.mean(durations), 1)} \
        if durations else {"median_s": None, "mean_s": None}
    return {"known": known, "table": table, "speed": speed,
            "hardware": " + ".join(sorted(gpus)) if gpus else ("CPU (dizüstü)" if key in llm else "—"),
            "commits": sorted(commits), "runs": [d.name for d in dirs]}


def build_p3(runs: dict | None = None, eval_dir: Path = EVAL, expected_cases: set[str] | None = None) -> dict:
    """P3 raporu. Her satır aynı 48 vakada (`expected_cases`; verilmezse test + p2e ana blok etiketleri) olmalı.
    Birincil: 27B ↔ Kaggle 4B top-1; geçer = p < ALPHA ve 27B lehine. İkincil (karar vermez): 27B ↔ daraltma referansı
    top-1, 27B ↔ Kaggle 4B top-3. Bilgi: 9B ve 35B-A3B satırları, platform (Kaggle 4B ↔ dizüstü 4B ayrışan vaka), hız,
    teknik. Vaka kimliği çıktıya girmez."""
    from aiops_rca.cases import load_labels

    runs = P3_RUNS if runs is None else runs
    missing = [k for k, (d, _) in runs.items() if not d]
    if missing:
        raise SystemExit(f"error: P3_RUNS not filled yet: {missing}")
    if expected_cases is None:
        expected_cases = set(load_labels(tuple(sorted(P3_SETS)), final_test=True))
    if len(expected_cases) != 48:
        raise SystemExit(f"error: expected 48 P3 cases, got {len(expected_cases)}")
    data = {k: _p3_load(k, [eval_dir / d for d in dirs]) for k, (dirs, _) in runs.items()}
    for k, v in data.items():
        if set(v["known"]) != expected_cases:
            raise SystemExit(f"error: P3_RUNS[{k!r}] case set is not the P3 cases "
                             f"({len(set(v['known']) & expected_cases)} of 48 shared, {len(v['known'])} cases)")

    def side(k: str, i: int) -> dict[str, bool]:
        return {c: v[i] for c, v in data[k]["known"].items()}

    primary = _p2e_cell(side("kaggle_27b", 0), side("kaggle_4b", 0), "27B", "4B")
    primary["passed"] = primary["p"] < ALPHA and primary["only_left"] > primary["only_right"]
    k4, l4 = data["kaggle_4b"]["known"], data["laptop_4b"]["known"]
    return {
        "n_cases": 48,
        "interrupted": [{"run": d, "cases": n, "reason": why} for d, n, why in P3_INTERRUPTED],
        "primary": primary,
        "secondary": {"vs_narrowing_top1": _p2e_cell(side("kaggle_27b", 0), side("narrowing", 0), "27B",
                                                     "daraltma referansı"),
                      "vs_4b_top3": _p2e_cell(side("kaggle_27b", 1), side("kaggle_4b", 1), "27B", "4B")},
        "platform": {"top1_differs": sum(k4[c][0] != l4[c][0] for c in expected_cases),
                     "top3_differs": sum(k4[c][1] != l4[c][1] for c in expected_cases)},
        "rows": {k: {"label": runs[k][1], "runs": v["runs"], "commits": v["commits"], "hardware": v["hardware"],
                     **v["table"], **v["speed"]} for k, v in data.items()}}


def render_p3(rep: dict) -> str:
    n = rep["n_cases"]
    pr = rep["primary"]
    pf = rep["platform"]
    verdict = "geçti — 27B, 4B'den daha çok vakada kök nedeni ilk sırada buldu" if pr["passed"] else "geçmedi"
    L = ["# P3: sunucu modeli (daha büyük açık model, kurum GPU'sunda)", "",
         "Komutla üretilir: `python tools/agent_report.py --report p3` (kaynak `eval_responses/`'teki P3 koşuları; "
         f"test + p2e ana blok, {n} vaka; HANDOFF 2026-12-02 P3 kartı, DECISIONS 2026-12-02). Ölçüt koşudan önce "
         "yazıldı ve rapor kodu koşulardan önce dondu. P1 hattı birebir (istem, şema, daraltma girdisi, sıcaklık 0); "
         "değişen yalnız model ve sunucunun yeri. İsabet \"bu boyuttaki açık model\" diye okunur; hız yalnız bilgi "
         "(Kaggle T4). Yalnız toplamlar: vaka başına sonuç yok. P1 ve P2 sonuçları değişmez.", "",
         "## Birincil ölçüt (top-1, 27B ↔ 4B, ikisi de Kaggle; eşli kesin iki yönlü test, p < 0,05 ve 27B lehine)", "",
         f"- {_cell(pr, '27B', '4B')}.",
         f"- **Sonuç: {verdict}.**"
         + ("" if pr["passed"] else " \"Geçmedi\" fark yok demek değildir; bu vaka sayısında ayırt edilemedi."), "",
         "## İkincil satırlar (önceden yazılı; karar vermez, çoklu karşılaştırma iddiası yok)", "",
         f"- **27B ↔ daraltma referansı (modelsiz), top-1:** "
         f"{_cell(rep['secondary']['vs_narrowing_top1'], '27B', 'daraltma referansı')}.",
         f"- **27B ↔ 4B, top-3:** {_cell(rep['secondary']['vs_4b_top3'], '27B', '4B')}.", "",
         "## Bilgi satırları (ölçüt değil)", "",
         "- **9B ve 35B-A3B:** sonuç tablosunda.",
         f"- **Platform etkisi (Kaggle 4B ↔ dizüstü 4B, aynı model dosyası):** sonucu ayrışan vaka top-1 "
         f"{pf['top1_differs']} / {n}, top-3 {pf['top3_differs']} / {n}.",
         "- **Hız:** vaka başına ortanca / ortalama süre sonuç tablosunda; donanım satırında.", "",
         "## Teknik", "",
         f"- **Teknik kesinti:** {len(rep['interrupted'])}" +
         (" (puanlanmadı; koşu baştan koşuldu): " + "; ".join(f"`{i['run']}`, {i['cases']} vaka, {i['reason']}"
                                                            for i in rep["interrupted"]) if rep["interrupted"] else "")
         + ".",
         "- **Kod:** " + "; ".join(f"{r['label']} " + ", ".join(f"`{c}`" for c in r["commits"])
                                   for r in rep["rows"].values()) + f"; istem `{P3_PROMPT[:8]}`.", "",
         "## Sonuç tablosu", "",
         "| Satır | Koşu | Donanım | top-1 | top-3 | Şema dışı | Cevapsız | Bütçe aşımı | Boş girdi | "
         "sn / vaka (ortanca / ortalama) | Süre toplam (sn) |", "|" + "---|" * 11]
    for r in rep["rows"].values():
        L.append(f"| {r['label']} | " + ", ".join(f"`{x}`" for x in r["runs"]) + f" | {r['hardware']} | "
                 f"{r['top1']} / {r['n']} | {r['top3']} / {r['n']} | {r['schema_invalid']} | {r['no_answer']} | "
                 f"{r['input_over_budget']} | {r['input_empty']} | {r['median_s']} / {r['mean_s']} | "
                 f"{r['duration_s_total']} |")
    L.append("")
    return "\n".join(L)


# --- P3b ---------------------------------------------------------------------------------------------------------
# HANDOFF 2026-12-06 P3b kartı ve DECISIONS 2026-12-06: yeni nesil 27B'ler (Qwen3.6, Qwen3.8) P3 hattında, sonradan ve
# yalnız bilgi için. P3 tasarımı ve sonucu değişmez; 3.5-27B, Kaggle 4B ve daraltma referansı `P3_RUNS`'tan okunur.
# Okumalar koşudan önce yazıldı ve bu kodla dondu (3. madde); koşulardan sonra yalnız `P3B_RUNS` klasörleri ve
# `P3B_INTERRUPTED` yazılır.

P3B_RUNS: dict[str, tuple[tuple[str, ...] | None, str]] = {
    "kaggle_36_27b": (("20261207T085827Z-llm",), "qwen3.6-27b, Kaggle T4 × 2 (bilgi)"),
    "kaggle_38_27b": (("20261207T110712Z-llm",), "qwen3.8-27b (UD-Q4_K_M), Kaggle T4 × 2 (bilgi)")}
_P3B_LLM = {"kaggle_36_27b": ("qwen3.6-27b", True), "kaggle_38_27b": ("qwen3.8-27b", True)}
# Teknik kesintiler (puanlanmaz; puanlamadan önce yazılır): (klasör, oynatılan vaka, neden).
P3B_INTERRUPTED: list[tuple[str, int, str]] = []
REPORTS["p3b"] = {"out": REPO / "results" / "p3b"}


def build_p3b(runs: dict | None = None, eval_dir: Path = EVAL, expected_cases: set[str] | None = None) -> dict:
    """P3b raporu. `runs`: beş satır (`P3B_RUNS`'ın ikisi + `P3_RUNS`'tan `kaggle_27b`, `kaggle_4b`, `narrowing`); hepsi
    aynı 48 vakada. Dört top-1 okuması (bilgi, karar vermez): 3.6 ↔ 3.5, 3.8 ↔ 3.5, 3.6 ↔ daraltma referansı,
    3.8 ↔ daraltma referansı; eşli kesin iki yönlü test, p ve yön. Bilgi: top-3, şema dışı, cevapsız, `length` (çıktı
    sınırında kesilen cevap), süre. Vaka kimliği çıktıya girmez."""
    from aiops_rca.cases import load_labels

    if runs is None:
        runs = {**P3B_RUNS, **{k: P3_RUNS[k] for k in ("kaggle_27b", "kaggle_4b", "narrowing")}}
    missing = [k for k, (d, _) in runs.items() if not d]
    if missing:
        raise SystemExit(f"error: P3B_RUNS not filled yet: {missing}")
    if expected_cases is None:
        expected_cases = set(load_labels(tuple(sorted(P3_SETS)), final_test=True))
    if len(expected_cases) != 48:
        raise SystemExit(f"error: expected 48 P3b cases, got {len(expected_cases)}")
    llm = {**_P3_LLM, **_P3B_LLM}
    data = {}
    for k, (dirs, _) in runs.items():
        try:
            data[k] = _p3_load(k, [eval_dir / d for d in dirs], llm)
        except SystemExit as e:  # P3b'nin kendi satırları hatada kendi adıyla anılır
            raise SystemExit(str(e).replace("P3_RUNS[", "P3B_RUNS[") if k in _P3B_LLM else str(e)) from None
        data[k]["length"] = sum(r.get("finish_reason") == "length" for d in dirs
                                for r in _jsonl(eval_dir / d / "responses.jsonl")) if k in llm else None
    for k, v in data.items():
        if set(v["known"]) != expected_cases:
            raise SystemExit(f"error: P3b row {k!r} case set is not the P3 cases "
                             f"({len(set(v['known']) & expected_cases)} of 48 shared, {len(v['known'])} cases)")

    def top1(k: str) -> dict[str, bool]:
        return {c: v[0] for c, v in data[k]["known"].items()}

    readings = [{"left_name": a, "right_name": b, **_p2e_cell(top1(ka), top1(kb), a, b)}
                for ka, a, kb, b in (("kaggle_36_27b", "3.6-27B", "kaggle_27b", "3.5-27B"),
                                     ("kaggle_38_27b", "3.8-27B", "kaggle_27b", "3.5-27B"),
                                     ("kaggle_36_27b", "3.6-27B", "narrowing", "daraltma referansı"),
                                     ("kaggle_38_27b", "3.8-27B", "narrowing", "daraltma referansı"))]
    return {
        "n_cases": 48,
        "interrupted": [{"run": d, "cases": n, "reason": why} for d, n, why in P3B_INTERRUPTED],
        "readings": readings,
        "rows": {k: {"label": runs[k][1], "runs": v["runs"], "commits": v["commits"], "hardware": v["hardware"],
                     **v["table"], "length": v["length"], **v["speed"]} for k, v in data.items()}}


def render_p3b(rep: dict) -> str:
    n = rep["n_cases"]
    miss = n - rep["rows"]["kaggle_27b"]["top1"]
    L = ["# P3b: yeni nesil 27B (Qwen3.6, Qwen3.8; bilgi satırları)", "",
         "Komutla üretilir: `python tools/agent_report.py --report p3b` (kaynak `eval_responses/`'teki P3b koşuları ve "
         f"P3'ün 3.5-27B, Kaggle 4B, daraltma referansı koşuları; test + p2e ana blok, {n} vaka; HANDOFF 2026-12-06 "
         "P3b kartı, DECISIONS 2026-12-06). Satırlar P3'ten sonra, yalnız bilgi için eklendi; P3'ün tasarımı ve sonucu "
         "(`results/p3.md`) değişmez. Hat P3 ile birebir; değişen yalnız model dosyası. Okumalar koşudan önce yazıldı "
         "ve rapor kodu koşulardan önce dondu. Yalnız toplamlar: vaka başına sonuç yok.", "",
         "## Okumalar (top-1; eşli kesin iki yönlü test; bilgi, karar vermez, çoklu karşılaştırma iddiası yok)", ""]
    L += [f"- **{r['left_name']} ↔ {r['right_name']}:** {_cell(r, r['left_name'], r['right_name'])}."
          for r in rep["readings"]]
    L += ["",
          f"Tavan (önceden yazılı): 3.5-27B {n} vakanın {miss} tanesinde kök nedeni ilk sırada bulamadı. "
          "Yeni bir modelin ayırt edilebilir biçimde iyi çıkması için en az 6–0 ya da 8–1 gerekir. \"Ayırt edilemedi\" \"aynı\" demek "
          "değildir.", "",
          "## Sınırlamalar (önceden yazılı)", "",
          "- 3.8 dosyası UD-Q4_K_M; nicemleme tarifi 3.5 / 3.6'dan farklı.",
          "- Aynı 48 vaka yeniden kullanılıyor (P3'te de okundu).",
          "- Her model tek koşu.",
          "- P3'ten farklı günde koşuldu; Kaggle ortamı her koşunun `server.json`'unda kayıtlı.", "",
          "## Teknik", "",
          f"- **Teknik kesinti:** {len(rep['interrupted'])}" +
          (" (puanlanmadı; koşu baştan koşuldu): " + "; ".join(f"`{i['run']}`, {i['cases']} vaka, {i['reason']}"
                                                             for i in rep["interrupted"]) if rep["interrupted"] else "")
          + ".",
          "- **Kod:** " + "; ".join(f"{r['label']} " + ", ".join(f"`{c}`" for c in r["commits"])
                                    for r in rep["rows"].values()) + f"; istem `{P3_PROMPT[:8]}`.",
          "- **Kesilen (`length`):** çıktı sınırında (800 token) kesilen cevap; biçim etkisini isabetten ayırmak için "
          "(bilgi).", "",
          "## Sonuç tablosu", "",
          "| Satır | Koşu | Donanım | top-1 | top-3 | Şema dışı | Cevapsız | Kesilen (`length`) | Bütçe aşımı | "
          "Boş girdi | sn / vaka (ortanca / ortalama) | Süre toplam (sn) |", "|" + "---|" * 12]
    for r in rep["rows"].values():
        L.append(f"| {r['label']} | " + ", ".join(f"`{x}`" for x in r["runs"]) + f" | {r['hardware']} | "
                 f"{r['top1']} / {r['n']} | {r['top3']} / {r['n']} | {r['schema_invalid']} | {r['no_answer']} | "
                 f"{'—' if r['length'] is None else r['length']} | {r['input_over_budget']} | {r['input_empty']} | "
                 f"{r['median_s']} / {r['mean_s']} | {r['duration_s_total']} |")
    L.append("")
    return "\n".join(L)


def main(argv: list[str]) -> int:
    name = argv[argv.index("--report") + 1] if "--report" in argv else "p2b"
    if name not in REPORTS:
        print(f"unknown report {name!r}; one of {sorted(REPORTS)}")
        return 2
    OUT = REPORTS[name]["out"]
    builders = {"p2b": (build, render), "p2c0": (build_p2c0, render_p2c0), "p2c_dev": (build_p2c_dev, render_p2c_dev),
                "p2d": (build_p2d, render_p2d), "p2e": (build_p2e, render_p2e), "p3": (build_p3, render_p3),
                "p3b": (build_p3b, render_p3b)}
    rep = builders[name][0]()
    text_json = json.dumps(rep, ensure_ascii=False, indent=1) + "\n"
    text_md = builders[name][1](rep)
    if "--check" in argv:
        same = (OUT.with_suffix(".json").read_text(encoding="utf-8") == text_json
                and OUT.with_suffix(".md").read_text(encoding="utf-8") == text_md)
        print("same" if same else "different")
        return 0 if same else 1
    OUT.with_suffix(".json").write_text(text_json, encoding="utf-8")
    OUT.with_suffix(".md").write_text(text_md, encoding="utf-8")
    print(f"-> {OUT.with_suffix('.md')}" + (f"; 4B {rep['rule_4b']}" if "rule_4b" in rep else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
