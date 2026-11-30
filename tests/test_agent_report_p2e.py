"""`tools/agent_report.py --report p2e` (P2e 4. madde; HANDOFF 2026-11-28 P2e kartı): sahte koşularla birincil ölçüt
(Gemini top-1 B ↔ A, p < 0,05 ve B lehine), ikincil ve bilgi satırları, koşu kayıtlarının karta göre denetimi, 30 vaka,
yalnız toplamlar; boş `P2E_RUNS` ile rapor üretilmez. Gerçek `p2e` cevabı kullanılmaz."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import agent_report as ar  # noqa: E402

CASES = [f"inc-{i + 500:08x}" for i in range(30)]
G, Q = ar.P2E_GEMINI, ar.P2E_QWEN


def _write(d: Path, known: dict[str, tuple[bool, bool]], method="agent", model=G, prompt=ar.P2E_PROMPT_A,
           narrowed=False, sets=("p2e",), level=None):
    d.mkdir(parents=True)
    s = {"model": model, "prompt_sha256": prompt}
    if method == "agent":
        s["store"] = "FileStore"
        if narrowed:
            s["narrowed_start"] = True
    else:
        s["level"] = level
    (d / "run.json").write_text(json.dumps({"method": method, "settings": s, "repo_commit": "c" * 40,
                                            "sets": list(sets)}))
    rows, turns, cases = [], [], []
    for cid, (t1, t3) in known.items():
        rows.append({"incident_id": cid, "end_reason": "answer", "schema_valid": True, "n_tool_calls": 1,
                     "n_requests": 2, "tokens": {"input": 10, "output": 2}, "duration_s": 3.0})
        turns += [{"incident_id": cid, "turn": 0, "kind": "action", "input_tokens_local": 100, "dropped": [],
                   "call": "list_services()", "attempts": [{"status": 200}], "error": None},
                  {"incident_id": cid, "turn": 1, "kind": "answer", "input_tokens_local": 200, "dropped": [],
                   "attempts": [{"status": 200}], "error": None}]
        cases.append({"incident_id": cid, "set": "p2e", "top1": t1, "top3": t3})
    tab = {"n": len(known), "top1": sum(v[0] for v in known.values()), "top3": sum(v[1] for v in known.values()),
           "schema_invalid": 0, "no_answer": 0, "evidence_valid": 0, "brier": None, "duration_s_total": 1.0,
           "tokens_input": 1, "tokens_output": 1}
    (d / "scores.json").write_text(json.dumps({"table": {"p2e": tab, "all": tab}, "cases": cases}))
    (d / "responses.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
    (d / "turns.jsonl").write_text("".join(json.dumps(t) + "\n" for t in turns))


def _known(t1, t3=None):
    t3 = t3 or t1
    return {k: (t1(i), t3(i)) for i, k in enumerate(CASES)}


def world(tmp_path, b_top1=lambda i: i < 16, a_top1=lambda i: i < 10, **over):
    """Varsayılan: Gemini B 16, A 10 → yalnız B 6, yalnız A 0 (geçer). `over`: anahtar → `_write` ek argümanları."""
    ev = tmp_path / "eval_responses"
    spec = {"gemini_a": dict(known=_known(a_top1, lambda i: i < 20)),
            "gemini_a2": dict(known=_known(lambda i: 2 <= i < 12, lambda i: i < 21)),
            "gemini_b": dict(known=_known(b_top1, lambda i: i < 22), prompt=ar.P2E_PROMPT_B, narrowed=True),
            "gemini_p1_narrowed": dict(known=_known(lambda i: i < 15), method="llm", prompt="p1", level="narrowed"),
            "qwen_a": dict(known=_known(lambda i: i < 5, lambda i: i < 9), model=Q),
            "qwen_b": dict(known=_known(lambda i: i < 7, lambda i: i < 9), model=Q, prompt=ar.P2E_PROMPT_B,
                           narrowed=True)}
    for k, kw in spec.items():
        _write(ev / k, **{**kw, **over.get(k, {})})
    return {"runs": {k: (k, v) for k, (_, v) in ar.P2E_RUNS.items()}, "eval_dir": ev, "expected_cases": set(CASES)}


def test_build_p2e_primary_passes_and_rows(tmp_path):
    rep = ar.build_p2e(**world(tmp_path))
    pr = rep["primary"]
    assert rep["n_cases"] == 30 and pr["n"] == 30
    assert (pr["left"], pr["right"], pr["only_left"], pr["only_right"]) == (16, 10, 6, 0)
    assert pr["p"] == 0.0312 and pr["passed"] is True and pr["reading"] == "fark: B lehine"
    s = rep["secondary"]
    assert (s["gemini_top3"]["only_left"], s["gemini_top3"]["only_right"]) == (2, 0)
    assert (s["qwen_top1"]["left"], s["qwen_top1"]["right"]) == (7, 5) and s["qwen_top3"]["p"] == 1.0
    assert rep["info"]["noise_floor"] == {"top1": 4, "top3": 1}
    b1 = rep["info"]["b_vs_p1_narrowed_top1"]
    assert (b1["left"], b1["right"], b1["only_left"], b1["only_right"]) == (16, 15, 1, 0)
    assert set(rep["rows"]) == set(ar.P2E_RUNS) and all(r["n"] == 30 for r in rep["rows"].values())
    assert set(rep["runs"]) == set(ar.P2E_RUNS) - {"gemini_p1_narrowed"}
    md = ar.render_p2e(rep)
    assert "**Sonuç: geçti" in md and "ana blok 30 vaka" in md and "| 16 / 30 |" in md


@pytest.mark.parametrize("b, a, passed", [
    (lambda i: i < 16, lambda i: i < 10, True),            # 6–0: p 0,031
    (lambda i: i < 15, lambda i: i < 10, False),           # 5–0: p 0,063
    (lambda i: i < 10, lambda i: i < 16, False),           # 0–6: anlamlı ama A lehine
    (lambda i: 1 <= i < 18, lambda i: i < 10, True),       # 8–1: p 0,039
    (lambda i: 1 <= i < 17, lambda i: i < 10, False),      # 7–1: p 0,070
])
def test_primary_threshold_and_direction(tmp_path, b, a, passed):
    rep = ar.build_p2e(**world(tmp_path, b_top1=b, a_top1=a))
    assert rep["primary"]["passed"] is passed
    assert ("**Sonuç: geçti" in ar.render_p2e(rep)) is passed


def test_p2e_has_no_case_ids(tmp_path):
    rep = ar.build_p2e(**world(tmp_path))
    text = json.dumps(rep, ensure_ascii=False) + ar.render_p2e(rep)
    assert "inc-" not in text and not [c for c in CASES if c in text]


@pytest.mark.parametrize("key, over, msg", [
    ("gemini_b", {"prompt": ar.P2E_PROMPT_A}, "prompt_sha256"),
    ("gemini_a", {"narrowed": True}, "narrowed_start"),
    ("qwen_b", {"model": G}, "model"),
    ("gemini_a2", {"sets": ("p2e", "dev")}, "sets"),
    ("gemini_p1_narrowed", {"level": "raw"}, "level"),
])
def test_run_must_match_card(tmp_path, key, over, msg):
    with pytest.raises(SystemExit, match=f"{key}.*{msg}"):
        ar.build_p2e(**world(tmp_path, **{key: over}))


def test_case_set_must_be_main_block(tmp_path):
    w = world(tmp_path, qwen_a={"known": {k: (True, True) for k in CASES[:29]}})
    with pytest.raises(SystemExit, match="qwen_a.*case set"):
        ar.build_p2e(**w)
    w = world(tmp_path / "b")
    with pytest.raises(SystemExit, match="expected 30"):
        ar.build_p2e(**{**w, "expected_cases": set(CASES[:29])})
    with pytest.raises(SystemExit, match="case set"):
        ar.build_p2e(**{**w, "expected_cases": set(CASES[1:]) | {"inc-other"}})


def test_p2e_report_reproduces():
    """5. madde: `P2E_RUNS` altı koşuyla dolu ve `eval_responses/`'te, bir teknik kesinti kayıtta; `results/p2e.*`
    repodaki kayıtlardan bayt aynı yeniden üretilir."""
    assert all(d and (ar.EVAL / d / "scores.json").exists() for d, _ in ar.P2E_RUNS.values())
    assert [i[1] for i in ar.P2E_INTERRUPTED] == [11]
    assert ar.main(["--report", "p2e", "--check"]) == 0


def test_p2e_requires_runs(monkeypatch):
    """Boş `P2E_RUNS` ile rapor üretilmez."""
    monkeypatch.setattr(ar, "P2E_RUNS", {k: (None, n) for k, (_, n) in ar.P2E_RUNS.items()})
    with pytest.raises(SystemExit, match="P2E_RUNS not filled"):
        ar.main(["--report", "p2e", "--check"])
