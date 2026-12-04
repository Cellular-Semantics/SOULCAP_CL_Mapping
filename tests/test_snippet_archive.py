import json
import tarfile

import pytest

from soulcap_cl_mapping import snippet_archive as sa


@pytest.fixture
def cache(tmp_path):
    root = tmp_path / "citation_traversal"
    (root / "run1" / "cache").mkdir(parents=True)
    (root / "run1" / "cache" / "q1.jsonl").write_text('{"a": 1}\n', encoding="utf-8")
    (root / "run1" / "questions.json").write_text("{}", encoding="utf-8")
    (root / "run2").mkdir()
    (root / "run2" / "report.md").write_text("report", encoding="utf-8")
    return root


def test_build_archive_and_manifest(cache, tmp_path):
    archive, manifest = sa.build_archive(cache, tmp_path / "out", "2026-12-04")
    assert archive.name == "citation_traversal_2026-12-04.tar.gz"
    record = json.loads(manifest.read_text(encoding="utf-8"))
    assert record["file_count"] == 3
    assert [f["path"] for f in record["files"]] == [
        "run1/cache/q1.jsonl",
        "run1/questions.json",
        "run2/report.md",
    ]
    with tarfile.open(archive) as tar:
        assert sorted(tar.getnames()) == [f["path"] for f in record["files"]]
    assert sa.verify_archive(archive, manifest) == []


def test_archive_is_byte_for_byte_repeatable(cache, tmp_path):
    a, _ = sa.build_archive(cache, tmp_path / "one", "2026-12-04")
    b, _ = sa.build_archive(cache, tmp_path / "two", "2026-12-04")
    assert a.read_bytes() == b.read_bytes()


def test_verify_detects_changes(cache, tmp_path):
    archive, manifest = sa.build_archive(cache, tmp_path / "out", "2026-12-04")
    record = json.loads(manifest.read_text(encoding="utf-8"))
    record["files"][0]["sha256"] = "0" * 64
    record["archive_sha256"] = "0" * 64
    manifest.write_text(json.dumps(record), encoding="utf-8")
    problems = sa.verify_archive(archive, manifest)
    assert any("archive hash" in p for p in problems)
    assert any("q1.jsonl" in p for p in problems)


def test_empty_source_is_an_error(tmp_path):
    empty = tmp_path / "empty"
    empty.mkdir()
    with pytest.raises(ValueError, match="nothing to archive"):
        sa.build_archive(empty, tmp_path / "out")


def test_main_build_verify_and_error(cache, tmp_path, capsys):
    out = tmp_path / "out"
    args = ["--source", str(cache), "--out-dir", str(out), "--date", "2026-12-04"]
    assert sa.main(args) == 0
    assert "no release was created" in capsys.readouterr().out
    archive = out / "citation_traversal_2026-12-04.tar.gz"
    manifest = out / "citation_traversal_2026-12-04.manifest.json"
    assert sa.main(["--verify", str(archive), str(manifest)]) == 0
    assert sa.main(["--source", str(tmp_path / "missing"), "--out-dir", str(out)]) == 1
    assert "error:" in capsys.readouterr().err
    record = json.loads(manifest.read_text(encoding="utf-8"))
    record["archive_sha256"] = "1" * 64
    manifest.write_text(json.dumps(record), encoding="utf-8")
    assert sa.main(["--verify", str(archive), str(manifest)]) == 1
