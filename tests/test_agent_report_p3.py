"""`tools/agent_report.py --report p3` (P3 3. madde; HANDOFF 2026-12-02 P3 kartı): sahte koşularla birincil ölçüt
(27B ↔ Kaggle 4B top-1, p < 0,05 ve 27B lehine), ikincil ve bilgi satırları, koşu kayıtlarının karta göre denetimi
(Kaggle'da `server`, dizüstünde Docker imajı), 48 vaka (test 18 + p2e 30; dizüstü 4B iki klasörde), yalnız toplamlar;
boş `P3_RUNS` ile rapor üretilmez. Gerçek test / p2e cevabı kullanılmaz."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import agent_report as ar  # noqa: E402
from aiops_rca.llm_client import IMAGE  # noqa: E402

CASES = [f"inc-{i + 700:08x}" for i in range(48)]
SET_OF = {c: ("test" if i < 18 else "p2e") for i, c in enumerate(CASES)}


def _write(d: Path, known: dict[str, tuple[bool, bool]], method="llm", model="qwen3.5-27b", kaggle=True,
           level="narrowed", alias=False, prompt=ar.P3_PROMPT, sets=None, server_model=None, drop_server=False,
           image=None):
    d.mkdir(parents=True)
    sets = sets or sorted({SET_OF[c] for c in known})
    s = {}
    if method == "llm":
        s = {"model": model, "level": level, "alias": alias, "prompt_sha256": prompt,
             "image": image if image is not None else (None if kaggle else IMAGE)}
        if kaggle and not drop_server:
            s["server"] = {"url": "http://127.0.0.1:8081", "platform": "kaggle", "model": server_model or model,
                           "gpus": [{"name": "Tesla T4"}, {"name": "Tesla T4"}]}
    (d / "run.json").write_text(json.dumps({"method": method, "settings": s, "repo_commit": "c" * 40,
                                            "sets": list(sets)}))
    cases = [{"incident_id": c, "set": SET_OF[c], "top1": t1, "top3": t3, "duration_s": 2.0 + i % 3}
             for i, (c, (t1, t3)) in enumerate(known.items())]
    tab = {"n": len(known), "top1": sum(v[0] for v in known.values()), "top3": sum(v[1] for v in known.values()),
           "schema_invalid": 0, "no_answer": 0, "input_over_budget": 0, "input_empty": 0,
           "duration_s_total": float(sum(c["duration_s"] for c in cases))}
    (d / "scores.json").write_text(json.dumps({"table": {"all": tab}, "cases": cases}))


def _known(t1, t3=None, cases=CASES):
    t3 = t3 or t1
    return {k: (t1(CASES.index(k)), t3(CASES.index(k))) for k in cases}


def world(tmp_path, top1_27b=lambda i: i < 16, top1_4b=lambda i: i < 10, **over):
    """Varsayılan: 27B 16, Kaggle 4B 10 → yalnız 27B 6, yalnız 4B 0 (geçer). Dizüstü 4B iki klasör (test, p2e).
    `over`: klasör adı → `_write` ek argümanları."""
    ev = tmp_path / "eval_responses"
    spec = {"k27": dict(known=_known(top1_27b, lambda i: i < 30)),
            "k4": dict(known=_known(top1_4b, lambda i: i < 25), model="qwen3.5-4b"),
            "k9": dict(known=_known(lambda i: i < 12), model="qwen3.5-9b"),
            "k35": dict(known=_known(lambda i: i < 14), model="qwen3.5-35b-a3b"),
            "lap_test": dict(known=_known(lambda i: 1 <= i < 10, lambda i: i < 25, CASES[:18]), model="qwen3.5-4b",
                             kaggle=False),
            "lap_p2e": dict(known=_known(lambda i: i < 10, lambda i: i < 26, CASES[18:]), model="qwen3.5-4b",
                            kaggle=False),
            "nar": dict(known=_known(lambda i: i < 13), method="narrowing")}
    for k, kw in spec.items():
        _write(ev / k, **{**kw, **over.get(k, {})})
    runs = {"kaggle_27b": (("k27",), "27B"), "kaggle_4b": (("k4",), "4B"), "kaggle_9b": (("k9",), "9B"),
            "kaggle_35b_a3b": (("k35",), "35B-A3B"), "laptop_4b": (("lap_test", "lap_p2e"), "dizüstü 4B"),
            "narrowing": (("nar",), "daraltma")}
    assert set(runs) == set(ar.P3_RUNS)
    return {"runs": runs, "eval_dir": ev, "expected_cases": set(CASES)}


def test_build_p3_primary_passes_and_rows(tmp_path):
    rep = ar.build_p3(**world(tmp_path))
    pr = rep["primary"]
    assert rep["n_cases"] == 48 and pr["n"] == 48
    assert (pr["left"], pr["right"], pr["only_left"], pr["only_right"]) == (16, 10, 6, 0)
    assert pr["p"] == 0.0312 and pr["passed"] is True and pr["reading"] == "fark: 27B lehine"
    s = rep["secondary"]
    assert (s["vs_narrowing_top1"]["left"], s["vs_narrowing_top1"]["right"]) == (16, 13)
    assert (s["vs_4b_top3"]["only_left"], s["vs_4b_top3"]["only_right"]) == (5, 0)
    assert rep["platform"] == {"top1_differs": 1, "top3_differs": 1}  # vaka 0 top-1; vaka 25 top-3 (p2e tarafı)
    rows = rep["rows"]
    assert set(rows) == set(ar.P3_RUNS) and all(r["n"] == 48 for r in rows.values())
    assert rows["laptop_4b"]["runs"] == ["lap_test", "lap_p2e"] and rows["laptop_4b"]["top1"] == 9
    assert rows["kaggle_27b"]["hardware"] == "Tesla T4" and rows["laptop_4b"]["hardware"] == "CPU (dizüstü)"
    assert rows["narrowing"]["hardware"] == "—" and rows["kaggle_9b"]["median_s"] == 3.0
    md = ar.render_p3(rep)
    assert "**Sonuç: geçti" in md and "48 vaka" in md and "| 16 / 48 |" in md and "`lap_test`, `lap_p2e`" in md


@pytest.mark.parametrize("big, small, passed", [
    (lambda i: i < 16, lambda i: i < 10, True),            # 6–0: p 0,031
    (lambda i: i < 15, lambda i: i < 10, False),           # 5–0: p 0,063
    (lambda i: i < 10, lambda i: i < 16, False),           # 0–6: anlamlı ama 4B lehine
    (lambda i: 1 <= i < 18, lambda i: i < 10, True),       # 8–1: p 0,039
    (lambda i: 1 <= i < 17, lambda i: i < 10, False),      # 7–1: p 0,070
])
def test_primary_threshold_and_direction(tmp_path, big, small, passed):
    rep = ar.build_p3(**world(tmp_path, top1_27b=big, top1_4b=small))
    assert rep["primary"]["passed"] is passed
    assert ("**Sonuç: geçti" in ar.render_p3(rep)) is passed


def test_p3_has_no_case_ids(tmp_path):
    rep = ar.build_p3(**world(tmp_path))
    text = json.dumps(rep, ensure_ascii=False) + ar.render_p3(rep)
    assert "inc-" not in text and not [c for c in CASES if c in text]


@pytest.mark.parametrize("folder, over, key, msg", [
    ("k27", {"level": "summary"}, "kaggle_27b", "level"),
    ("k4", {"model": "qwen3.5-9b"}, "kaggle_4b", "model"),
    ("k27", {"drop_server": True}, "kaggle_27b", "server"),
    ("k27", {"server_model": "qwen3.5-4b"}, "kaggle_27b", "server"),
    ("k9", {"image": IMAGE}, "kaggle_9b", "image"),
    ("lap_test", {"kaggle": True}, "laptop_4b", "image"),
    ("k35", {"alias": True}, "kaggle_35b_a3b", "alias"),
    ("k4", {"prompt": "0" * 64}, "kaggle_4b", "prompt_sha256"),
    ("k27", {"sets": ("test", "p2e", "dev")}, "kaggle_27b", "sets"),
    ("nar", {"method": "rule"}, "narrowing", "method"),
])
def test_run_must_match_card(tmp_path, folder, over, key, msg):
    with pytest.raises(SystemExit, match=f"{key}.*{msg}"):
        ar.build_p3(**world(tmp_path, **{folder: over}))


def test_case_set_must_be_the_48(tmp_path):
    w = world(tmp_path, k35={"known": _known(lambda i: True, cases=CASES[:47])})
    with pytest.raises(SystemExit, match="kaggle_35b_a3b.*case set"):
        ar.build_p3(**w)
    w = world(tmp_path / "b", lap_p2e={"known": _known(lambda i: True, cases=CASES[17:])})  # vaka 17 iki klasörde
    with pytest.raises(SystemExit, match="laptop_4b.*twice"):
        ar.build_p3(**w)
    w = world(tmp_path / "c")
    with pytest.raises(SystemExit, match="expected 48"):
        ar.build_p3(**{**w, "expected_cases": set(CASES[:47])})
    with pytest.raises(SystemExit, match="case set"):
        ar.build_p3(**{**w, "expected_cases": set(CASES[1:]) | {"inc-other"}})


def test_p3_report_reproduces():
    """5. madde: `P3_RUNS` altı satırla dolu ve klasörler `eval_responses/`'te, teknik kesinti yok; `results/p3.*`
    repodaki kayıtlardan bayt aynı yeniden üretilir."""
    assert all(ds and all((ar.EVAL / d / "scores.json").exists() for d in ds) for ds, _ in ar.P3_RUNS.values())
    assert ar.P3_INTERRUPTED == []
    assert ar.main(["--report", "p3", "--check"]) == 0


def test_p3_requires_runs(monkeypatch):
    """Boş `P3_RUNS` ile rapor üretilmez."""
    monkeypatch.setattr(ar, "P3_RUNS", {k: (None, n) for k, (_, n) in ar.P3_RUNS.items()})
    with pytest.raises(SystemExit, match="P3_RUNS not filled"):
        ar.main(["--report", "p3", "--check"])
