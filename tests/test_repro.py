from datetime import datetime, timezone

from soulcap_cl_mapping import repro


def test_generated_utc_wall_clock_by_default(monkeypatch):
    monkeypatch.delenv("SOURCE_DATE_EPOCH", raising=False)
    monkeypatch.delenv(repro.DETERMINISTIC_ENV, raising=False)
    now = datetime(2026, 1, 2, 3, 4, 5, tzinfo=timezone.utc)
    assert repro.generated_utc(now) == now.isoformat()
    assert repro.generated_date(now) == "2026-01-02"
    assert not repro.is_deterministic()


def test_source_date_epoch_wins(monkeypatch):
    monkeypatch.setenv("SOURCE_DATE_EPOCH", "86400")
    monkeypatch.setenv(repro.DETERMINISTIC_ENV, "1")
    assert repro.generated_utc() == "1970-01-02T00:00:00+00:00"
    assert repro.generated_date() == "1970-01-02"


def test_bad_epoch_is_ignored(monkeypatch):
    monkeypatch.setenv("SOURCE_DATE_EPOCH", "not-a-number")
    monkeypatch.setenv(repro.DETERMINISTIC_ENV, "1")
    assert repro.generated_utc() == repro.DETERMINISTIC_PLACEHOLDER


def test_deterministic_placeholder(monkeypatch):
    monkeypatch.delenv("SOURCE_DATE_EPOCH", raising=False)
    monkeypatch.setenv(repro.DETERMINISTIC_ENV, "1")
    assert repro.is_deterministic()
    assert repro.generated_utc() == repro.DETERMINISTIC_PLACEHOLDER
    assert repro.generated_date() == repro.DETERMINISTIC_PLACEHOLDER
    monkeypatch.setenv(repro.DETERMINISTIC_ENV, "0")
    assert not repro.is_deterministic()


def test_posix_rel(tmp_path):
    inside = tmp_path / "a" / "b.txt"
    inside.parent.mkdir()
    inside.write_text("x")
    assert repro.posix_rel(inside, tmp_path) == "a/b.txt"
    outside = tmp_path.parent / "elsewhere.txt"
    assert repro.posix_rel(outside, tmp_path) == outside.as_posix()
    assert "\\" not in repro.posix_rel(outside, tmp_path)


def test_hashes(tmp_path):
    f = tmp_path / "f"
    f.write_bytes(b"abc")
    expected = "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
    assert repro.sha256_bytes(b"abc") == expected
    assert repro.sha256_text("abc") == expected
    assert repro.sha256_file(f) == expected
