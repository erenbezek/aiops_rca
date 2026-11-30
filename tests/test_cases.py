"""Vaka erişimi (HANDOFF 2026-10-30 P1a kartı "Bitti sayılır: Erişim"): `test` bayraksız okunamaz, `heldout` hiç
okunamaz, yöntemin gördüğü `Case` etiket alanı taşımaz. Sahte etiketlerle (gerçek `incidents/` okunmaz)."""
import dataclasses
import json
from datetime import datetime, timezone

import pytest

from aiops_rca import cases


def label(iid: str, set_: str, valid: bool = True) -> dict:
    return {"incident_id": iid, "set": set_, "valid": valid,
            "answer": {"injection_start": "2026-10-29T03:07:44Z", "root_cause_service": "payment",
                       "propagation_path": [["payment", "checkout"]]}}


@pytest.fixture
def incidents(tmp_path):
    d = tmp_path / "incidents"
    d.mkdir()
    for lab in (label("inc-p1", "pilot"), label("inc-d1", "dev"), label("inc-d2", "dev", valid=False),
                label("inc-t1", "test"), label("inc-h1", "heldout")):
        (d / f"{lab['incident_id']}.json").write_text(json.dumps(lab))
    return d


def test_default_sets_are_valid_pilot_and_dev(incidents, tmp_path):
    got = cases.load_cases(incidents=incidents, snapshots=tmp_path / "snap")
    assert [c.incident_id for c in got] == ["inc-d1", "inc-p1"]
    assert got[0].view == tmp_path / "snap" / "inc-d1"
    assert got[0].alarm_ns == 1793243264 * 10**9


def test_test_set_needs_final_test_flag(incidents):
    with pytest.raises(PermissionError):
        cases.load_cases(("test",), incidents=incidents)
    with pytest.raises(PermissionError):
        cases.load_labels(("dev", "test"), incidents=incidents)
    assert [c.incident_id for c in cases.load_cases(("test",), final_test=True, incidents=incidents)] == ["inc-t1"]


def p2e_label(iid: str, start_s: int, valid: bool = True) -> dict:
    d = label(iid, "p2e", valid)
    d["run"] = {"times": {"start": datetime.fromtimestamp(start_s, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}}
    return d


def write_p2e(incidents, n: int, invalid: tuple[int, ...] = (), reverse_names: bool = False) -> list[str]:
    """`n` sahte `p2e` etiketi; i. vaka i. sırada üretilmiş. `reverse_names`: dosya adı sırası üretim sırasının tersi.
    Üretim sırasıyla kimlik listesi döner."""
    ids = []
    for i in range(n):
        iid = f"inc-e{(n - i) if reverse_names else (i + 1):02d}"
        (incidents / f"{iid}.json").write_text(json.dumps(p2e_label(iid, 1_800_000_000 + 3600 * i, i not in invalid)))
        ids.append(iid)
    return ids


def test_p2e_set_needs_final_test_flag(incidents):
    """`p2e` `test` gibi korunur (planlama 2026-11-28): `run` (`load_cases`) ve `score` (`load_labels`) bayraksız reddeder."""
    ids = write_p2e(incidents, cases.P2E_MAIN_N)
    with pytest.raises(PermissionError, match="p2e"):
        cases.load_cases(("p2e",), incidents=incidents)
    with pytest.raises(PermissionError, match="p2e"):
        cases.load_labels(("dev", "p2e"), incidents=incidents)
    assert [c.incident_id for c in cases.load_cases(("p2e",), final_test=True, incidents=incidents)] == sorted(ids)
    assert cases.load_labels(("p2e",), final_test=True, incidents=incidents)[ids[0]]["set"] == "p2e"
    assert [c.incident_id for c in cases.load_cases(incidents=incidents)] == ["inc-d1", "inc-p1"]  # varsayılan aynı


def test_p2e_main_block_is_first_30_by_production_order(incidents):
    """Ana blok (HANDOFF 2026-11-28 liste düzeltmesi, 4. kural): 34 geçerliden üretim sırasıyla ilk 30; `run` ve `score`
    aynı 30'u görür, öteki setler değişmez."""
    ids = write_p2e(incidents, 34)
    got = [c.incident_id for c in cases.load_cases(("p2e",), final_test=True, incidents=incidents)]
    assert got == sorted(ids[:30])
    assert set(cases.load_labels(("p2e", "dev", "pilot"), final_test=True, incidents=incidents)) == \
        set(ids[:30]) | {"inc-d1", "inc-p1"}
    assert [c.incident_id for c in cases.load_cases(("test",), final_test=True, incidents=incidents)] == ["inc-t1"]


def test_p2e_main_block_follows_start_time_not_file_name(incidents):
    ids = write_p2e(incidents, 34, reverse_names=True)
    assert set(cases.load_labels(("p2e",), final_test=True, incidents=incidents)) == set(ids[:30])


def test_p2e_invalid_main_case_replaced_by_first_spare(incidents):
    ids = write_p2e(incidents, 34, invalid=(5,))
    want = set(ids[:30]) - {ids[5]} | {ids[30]}
    assert {c.incident_id for c in cases.load_cases(("p2e",), final_test=True, incidents=incidents)} == want


def test_p2e_fewer_than_30_valid_is_an_error(incidents):
    write_p2e(incidents, 30, invalid=(0,))
    with pytest.raises(ValueError, match="29 valid"):
        cases.load_cases(("p2e",), final_test=True, incidents=incidents)
    with pytest.raises(ValueError, match="29 valid"):
        cases.load_labels(("p2e",), final_test=True, incidents=incidents)


@pytest.mark.parametrize("final_test", [False, True])
def test_heldout_never_read(incidents, final_test):
    with pytest.raises(PermissionError):
        cases.load_cases(("heldout",), final_test=final_test, incidents=incidents)
    with pytest.raises(PermissionError):
        cases.load_labels(("test", "heldout"), final_test=final_test, incidents=incidents)


def test_unknown_set_is_an_error(incidents):
    with pytest.raises(ValueError):
        cases.load_cases(("Dev",), incidents=incidents)


def test_case_carries_no_label_fields():
    # Yöntem yalnız kimliği, görünümü ve alarm anını alır (kart 1. madde).
    assert [f.name for f in dataclasses.fields(cases.Case)] == ["incident_id", "view", "alarm_ns"]


def test_labels_for_scoring_only(incidents):
    got = cases.load_labels(incidents=incidents)
    assert got == {"inc-d1": {"set": "dev", "root_cause_service": "payment", "propagation_path": [["payment", "checkout"]]},
                   "inc-p1": {"set": "pilot", "root_cause_service": "payment",
                              "propagation_path": [["payment", "checkout"]]}}
