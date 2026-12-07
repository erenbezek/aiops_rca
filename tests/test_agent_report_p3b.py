"""`tools/agent_report.py --report p3b` (P3b 3. madde; HANDOFF 2026-12-06 P3b kartı): sahte koşularla dört top-1
okuması (3.6 / 3.8 ↔ 3.5-27B ve ↔ daraltma referansı; bilgi, karar vermez), koşu kayıtlarının P3b eşlemesiyle
denetimi (P3'ün eşlemesi yeni anahtarları daraltma sayardı), 48 vaka, `length` sayısı, yalnız toplamlar; boş
`P3B_RUNS` ile rapor üretilmez. Gerçek test / p2e cevabı kullanılmaz."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import agent_report as ar  # noqa: E402
from aiops_rca.llm_client import IMAGE  # noqa: E402

CASES = [f"inc-{i + 900:08x}" for i in range(48)]
SET_OF = {c: ("test" if i < 18 else "p2e") for i, c in enumerate(CASES)}


def _write(d: Path, top1, top3=None, method="llm", model="qwen3.6-27b", level="narrowed", alias=False,
           prompt=ar.P3_PROMPT, sets=None, server_model=None, drop_server=False, image=None, length=0, cases=CASES):
    top3 = top3 or top1
    d.mkdir(parents=True)
    sets = sets or sorted({SET_OF[c] for c in cases})
    s = {}
    if method == "llm":
        s = {"model": model, "level": level, "alias": alias, "prompt_sha256": prompt, "image": image}
        if not drop_server:
            s["server"] = {"url": "http://127.0.0.1:8081", "platform": "kaggle", "model": server_model or model,
                           "gpus": [{"name": "Tesla T4"}, {"name": "Tesla T4"}]}
    (d / "run.json").write_text(json.dumps({"method": method, "settings": s, "repo_commit": "c" * 40,
                                            "sets": list(sets)}))
    rows = [{"incident_id": c, "set": SET_OF[c], "top1": top1(CASES.index(c)), "top3": top3(CASES.index(c)),
             "duration_s": 20.0 + i % 3} for i, c in enumerate(cases)]
    tab = {"n": len(rows), "top1": sum(r["top1"] for r in rows), "top3": sum(r["top3"] for r in rows),
           "schema_invalid": 0, "no_answer": 0, "input_over_budget": 0, "input_empty": 0,
           "duration_s_total": float(sum(r["duration_s"] for r in rows))}
    (d / "scores.json").write_text(json.dumps({"table": {"all": tab}, "cases": rows}))
    fin = ["length" if i < length else "stop" for i in range(len(cases))] if method == "llm" else [None] * len(cases)
    (d / "responses.jsonl").write_text("".join(json.dumps({"incident_id": c, "finish_reason": f}) + "\n"
                                               for c, f in zip(cases, fin)))


def world(tmp_path, top1_36=lambda i: i < 41, top1_38=lambda i: i < 39, **over):
    """Varsayılan: 3.5-27B 39, 3.6 41 (yalnız 3.6 2), 3.8 39 (aynı), daraltma 31, Kaggle 4B 24; 3.8'de 2 `length`."""
    ev = tmp_path / "eval_responses"
    spec = {"k36": dict(top1=top1_36),
            "k38": dict(top1=top1_38, model="qwen3.8-27b", length=2),
            "k35": dict(top1=lambda i: i < 39, model="qwen3.5-27b"),
            "k4": dict(top1=lambda i: i < 24, top3=lambda i: i < 38, model="qwen3.5-4b"),
            "nar": dict(top1=lambda i: i < 31, method="narrowing")}
    for k, kw in spec.items():
        _write(ev / k, **{**kw, **over.get(k, {})})
    runs = {"kaggle_36_27b": (("k36",), "3.6"), "kaggle_38_27b": (("k38",), "3.8"), "kaggle_27b": (("k35",), "3.5"),
            "kaggle_4b": (("k4",), "4B"), "narrowing": (("nar",), "daraltma")}
    return {"runs": runs, "eval_dir": ev, "expected_cases": set(CASES)}


def test_build_p3b_readings_and_rows(tmp_path):
    rep = ar.build_p3b(**world(tmp_path))
    r = rep["readings"]
    assert [(x["left_name"], x["right_name"]) for x in r] == [
        ("3.6-27B", "3.5-27B"), ("3.8-27B", "3.5-27B"), ("3.6-27B", "daraltma referansı"),
        ("3.8-27B", "daraltma referansı")]
    assert [(x["left"], x["right"], x["only_left"], x["only_right"]) for x in r] == [
        (41, 39, 2, 0), (39, 39, 0, 0), (41, 31, 10, 0), (39, 31, 8, 0)]
    assert [x["reading"] for x in r] == ["ayırt edilemedi", "ayırt edilemedi", "fark: 3.6-27B lehine",
                                         "fark: 3.8-27B lehine"]
    rows = rep["rows"]
    assert set(rows) == {"kaggle_36_27b", "kaggle_38_27b", "kaggle_27b", "kaggle_4b", "narrowing"}
    assert all(x["n"] == 48 for x in rows.values())
    assert [rows[k]["length"] for k in ("kaggle_36_27b", "kaggle_38_27b", "narrowing")] == [0, 2, None]
    assert rows["kaggle_38_27b"]["hardware"] == "Tesla T4" and rows["narrowing"]["hardware"] == "—"
    md = ar.render_p3b(rep)
    assert "48 vakanın 9 tanesinde" in md and "UD-Q4_K_M" in md and "| 41 / 48 |" in md
    assert "geçti" not in md and "Sonuç:" not in md  # bilgi satırları karar vermez


@pytest.mark.parametrize("big, only_left, only_right, reading", [
    (lambda i: i < 39 or i in (40, 41, 42, 43, 44, 45), 6, 0, "fark: 3.6-27B lehine"),   # 6–0: p 0,031
    (lambda i: i < 39 or i in (40, 41, 42, 43, 44), 5, 0, "ayırt edilemedi"),            # 5–0: p 0,063
    (lambda i: 1 <= i < 39 or i in range(40, 48), 8, 1, "fark: 3.6-27B lehine"),         # 8–1: p 0,039
    (lambda i: 1 <= i < 39 or i in range(40, 47), 7, 1, "ayırt edilemedi"),              # 7–1: p 0,070
])
def test_ceiling_thresholds(tmp_path, big, only_left, only_right, reading):
    x = ar.build_p3b(**world(tmp_path, top1_36=big))["readings"][0]
    assert (x["only_left"], x["only_right"], x["reading"]) == (only_left, only_right, reading)


def test_p3b_has_no_case_ids(tmp_path):
    rep = ar.build_p3b(**world(tmp_path))
    text = json.dumps(rep, ensure_ascii=False) + ar.render_p3b(rep)
    assert "inc-" not in text


@pytest.mark.parametrize("folder, over, key, msg", [
    ("k36", {"model": "qwen3.5-27b", "server_model": "qwen3.6-27b"}, "P3B_RUNS\\['kaggle_36_27b'\\]", "model"),
    ("k38", {"model": "qwen3.6-27b", "server_model": "qwen3.8-27b"}, "P3B_RUNS\\['kaggle_38_27b'\\]", "model"),
    ("k36", {"image": IMAGE}, "P3B_RUNS\\['kaggle_36_27b'\\]", "image"),
    ("k38", {"drop_server": True}, "P3B_RUNS\\['kaggle_38_27b'\\]", "server"),
    ("k38", {"server_model": "qwen3.6-27b"}, "P3B_RUNS\\['kaggle_38_27b'\\]", "server"),
    ("k36", {"method": "narrowing"}, "P3B_RUNS\\['kaggle_36_27b'\\]", "method"),
    ("k36", {"level": "summary"}, "P3B_RUNS\\['kaggle_36_27b'\\]", "level"),
    ("k38", {"alias": True}, "P3B_RUNS\\['kaggle_38_27b'\\]", "alias"),
    ("k36", {"prompt": "0" * 64}, "P3B_RUNS\\['kaggle_36_27b'\\]", "prompt_sha256"),
    ("k38", {"sets": ("test", "p2e", "dev")}, "P3B_RUNS\\['kaggle_38_27b'\\]", "sets"),
    ("k35", {"model": "qwen3.6-27b", "server_model": "qwen3.5-27b"}, "P3_RUNS\\['kaggle_27b'\\]", "model"),
    ("nar", {"method": "rule"}, "P3_RUNS\\['narrowing'\\]", "method"),
])
def test_run_must_match_card(tmp_path, folder, over, key, msg):
    """Hata yalnız beklenen alanda: iletide `alan değer` biçimi aranır (`server` değerinin repr'indeki `'model'`
    sayılmaz)."""
    with pytest.raises(SystemExit, match=f"{key}.*card: (.*, )?{msg} "):
        ar.build_p3b(**world(tmp_path, **{folder: over}))


def test_case_set_must_be_the_48(tmp_path):
    w = world(tmp_path, k38={"cases": CASES[:47]})
    with pytest.raises(SystemExit, match="kaggle_38_27b.*case set"):
        ar.build_p3b(**w)
    w = world(tmp_path / "b")
    with pytest.raises(SystemExit, match="expected 48"):
        ar.build_p3b(**{**w, "expected_cases": set(CASES[:47])})


def test_p3b_default_rows_come_from_p3(monkeypatch):
    """Varsayılan satırlar: `P3B_RUNS`'ın ikisi + `P3_RUNS`'tan 3.5-27B, Kaggle 4B, daraltma (klasör aynı)."""
    seen = {}

    def fake_load(k, dirs, llm):
        seen[k] = ([d.name for d in dirs], llm)
        raise SystemExit("stop")
    monkeypatch.setattr(ar, "P3B_RUNS", {k: (("x" + k,), n) for k, (_, n) in ar.P3B_RUNS.items()})
    monkeypatch.setattr(ar, "_p3_load", fake_load)
    with pytest.raises(SystemExit):
        ar.build_p3b(expected_cases=set(CASES))
    assert list(seen) == ["kaggle_36_27b"] and seen["kaggle_36_27b"][1] == {**ar._P3_LLM, **ar._P3B_LLM}
    assert {k: ar.P3_RUNS[k][0] for k in ("kaggle_27b", "kaggle_4b", "narrowing")} == {
        "kaggle_27b": ("20261202T124203Z-llm",), "kaggle_4b": ("20261204T222501Z-llm",),
        "narrowing": ("20261202T121156Z-narrowing",)}


def test_p3b_report_reproduces():
    """5. madde: `P3B_RUNS` iki koşuyla dolu ve klasörler `eval_responses/`'te, teknik kesinti yok; `results/p3b.*`
    repodaki kayıtlardan bayt aynı yeniden üretilir."""
    assert all(ds and all((ar.EVAL / d / "scores.json").exists() for d in ds) for ds, _ in ar.P3B_RUNS.values())
    assert ar.P3B_INTERRUPTED == []
    assert ar.main(["--report", "p3b", "--check"]) == 0


def test_p3b_requires_runs(monkeypatch):
    """Boş `P3B_RUNS` ile rapor üretilmez."""
    monkeypatch.setattr(ar, "P3B_RUNS", {k: (None, n) for k, (_, n) in ar.P3B_RUNS.items()})
    with pytest.raises(SystemExit, match="P3B_RUNS not filled"):
        ar.main(["--report", "p3b", "--check"])
