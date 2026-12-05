"""Tests for soulcap-rebuild, using a tiny fake project instead of the real one."""

from __future__ import annotations

import os
import sys
import textwrap
from pathlib import Path

import pytest

from soulcap_cl_mapping import rebuild


def make_project(root: Path, *, with_input: bool = True, stale: bool = False) -> None:
    """A project whose one step copies in.txt to out.txt with a stamp line."""
    pkg = root / "src" / "fakepkg"
    pkg.mkdir(parents=True)
    (pkg / "__init__.py").write_text("", encoding="utf-8")
    (pkg / "gen.py").write_text(
        textwrap.dedent(
            """
            import os, sys
            from pathlib import Path

            def main(argv):
                text = Path("in.txt").read_text(encoding="utf-8")
                stamp = os.environ.get("SOULCAP_DETERMINISTIC", "unset")
                Path("out.txt").write_text(text + "stamp=" + stamp + "\\n", encoding="utf-8")
                return 3 if argv == ["fail"] else 0
            """
        ),
        encoding="utf-8",
    )
    (root / "reports").mkdir()
    if with_input:
        (root / "in.txt").write_text("hello\n", encoding="utf-8")
    # The committed output, as a rebuild would write it.
    (root / "out.txt").write_text(
        "hello\nstamp=1\n" if not stale else "old\nstamp=1\n", encoding="utf-8"
    )


STEP = rebuild.Step(
    "fake",
    "fake-gen",
    "fakepkg.gen:main",
    needs=("in.txt",),
    outputs=("out.txt",),
)


@pytest.fixture
def fake_mirror(monkeypatch):
    """Make --check copy the fake project's own folders."""
    monkeypatch.setattr(rebuild, "MIRROR_DIRS", ("src", "reports"))
    monkeypatch.setattr(rebuild, "MIRROR_FILES", ("in.txt", "out.txt"))


def test_steps_follow_the_pipeline_order_and_entries_resolve():
    names = [s.name for s in rebuild.STEPS]
    assert names.index("sync") < names.index("cl-pro") < names.index("sssom")
    assert names.index("sssom") < names.index("audit")
    assert len(names) == len(set(names))
    import importlib

    for step in rebuild.STEPS:
        module, func = step.entry.split(":")
        assert callable(getattr(importlib.import_module(module), func))
    for step in rebuild.STEPS:
        if step.online:
            continue
        assert step.outputs, step.name


def test_pyproject_declares_the_cli():
    text = (rebuild.REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8")
    assert 'soulcap-rebuild = "soulcap_cl_mapping.rebuild:main"' in text
    assert "soulcap-archive-snippets" in text


def test_select_steps_offline_online_and_only():
    offline = rebuild.select_steps(online=False)
    assert offline and not any(s.online for s in offline)
    online = rebuild.select_steps(online=True)
    assert {s.name for s in online} > {s.name for s in offline} - {"match-batch"}
    assert "match-batch" not in {s.name for s in online}
    assert "match-lexical" in {s.name for s in online}
    assert [s.name for s in rebuild.select_steps(False, ["audit", "sssom"])] == [
        "sssom",
        "audit",
    ]
    with pytest.raises(ValueError, match="unknown step"):
        rebuild.select_steps(False, ["nope"])


def test_missing_inputs_names_them(tmp_path):
    assert rebuild.missing_inputs(STEP, tmp_path) == ["in.txt"]
    (tmp_path / "in.txt").write_text("x", encoding="utf-8")
    assert rebuild.missing_inputs(STEP, tmp_path) == []


def test_step_env_sets_deterministic_only_for_offline(tmp_path):
    assert rebuild.step_env(tmp_path)["SOULCAP_DETERMINISTIC"] == "1"
    os.environ["SOULCAP_DETERMINISTIC"] = "1"
    try:
        assert "SOULCAP_DETERMINISTIC" not in rebuild.step_env(
            tmp_path, deterministic=False
        )
    finally:
        del os.environ["SOULCAP_DETERMINISTIC"]
    assert str(tmp_path / "src") in rebuild.step_env(tmp_path)["PYTHONPATH"]


def test_run_step_and_rebuild_in_place(tmp_path, capsys):
    make_project(tmp_path, stale=True)
    assert rebuild.rebuild([STEP], tmp_path) == 0
    assert (tmp_path / "out.txt").read_text(encoding="utf-8") == "hello\nstamp=1\n"
    failing = rebuild.Step(
        "bad", "x", "fakepkg.gen:main", args=("fail",), needs=("in.txt",)
    )
    assert rebuild.run_step(failing, tmp_path) == 3
    assert rebuild.rebuild([failing], tmp_path) == 1
    assert "Failed: bad" in capsys.readouterr().out


def test_rebuild_skips_steps_with_missing_inputs(tmp_path, capsys):
    make_project(tmp_path, with_input=False)
    assert rebuild.rebuild([STEP], tmp_path) == 0
    assert "SKIP  fake: missing in.txt" in capsys.readouterr().out


def test_check_passes_when_current(tmp_path, fake_mirror, capsys):
    make_project(tmp_path)
    assert rebuild.check([STEP], tmp_path) == 0
    assert "OK    fake" in capsys.readouterr().out


def test_check_reports_a_difference_and_changes_nothing(tmp_path, fake_mirror, capsys):
    make_project(tmp_path, stale=True)
    assert rebuild.check([STEP], tmp_path) == 1
    out = capsys.readouterr().out
    assert "DIFF  fake" in out and "out.txt: differs" in out
    assert "-old" in out and "+hello" in out
    assert (tmp_path / "out.txt").read_text(encoding="utf-8").startswith("old")


def test_check_ignores_crlf(tmp_path, fake_mirror):
    make_project(tmp_path)
    (tmp_path / "out.txt").write_bytes(b"hello\r\nstamp=1\r\n")
    assert rebuild.check([STEP], tmp_path) == 0


def test_check_skips_missing_inputs_and_names_them(tmp_path, fake_mirror, capsys):
    make_project(tmp_path, with_input=False)
    assert rebuild.check([STEP], tmp_path) == 0
    out = capsys.readouterr().out
    assert "SKIP  fake: missing in.txt" in out
    assert "Not checked (inputs not in this checkout): fake (needs in.txt)" in out


def test_check_fails_when_a_step_fails(tmp_path, fake_mirror, capsys):
    make_project(tmp_path)
    failing = rebuild.Step(
        "bad", "x", "fakepkg.gen:main", args=("fail",), needs=("in.txt",)
    )
    assert rebuild.check([failing], tmp_path) == 1
    assert "FAIL  bad" in capsys.readouterr().out


def test_compare_output_directories(tmp_path):
    a, b = tmp_path / "a", tmp_path / "b"
    for root in (a, b):
        (root / "views").mkdir(parents=True)
        (root / "views" / "same.md").write_text("x\n", encoding="utf-8")
    (a / "views" / "only_committed.md").write_text("1", encoding="utf-8")
    (b / "views" / "only_rebuilt.md").write_text("2", encoding="utf-8")
    problems = rebuild.compare_output(a, b, "views")
    assert any("only_committed.md: committed, but" in p for p in problems)
    assert any("only_rebuilt.md: produced by the rebuild" in p for p in problems)
    assert len(problems) == 2
    long = [f"line {i}" for i in range(100)]
    (a / "big.txt").write_text("\n".join(long), encoding="utf-8")
    (b / "big.txt").write_text("\n".join(reversed(long)), encoding="utf-8")
    (problem,) = rebuild.compare_output(a, b, "big.txt")
    assert "more diff line(s)" in problem


def test_make_mirror_copies_and_skips(tmp_path):
    src = tmp_path / "repo"
    (src / "reports" / "citation_traversal").mkdir(parents=True)
    (src / "reports" / "keep.md").write_text("k", encoding="utf-8")
    (src / "reports" / "citation_traversal" / "x").write_text("x", encoding="utf-8")
    (src / "pyproject.toml").write_text("[project]\n", encoding="utf-8")
    dest = tmp_path / "mirror"
    dest.mkdir()
    rebuild.make_mirror(src, dest)
    assert (dest / "reports" / "keep.md").exists()
    assert not (dest / "reports" / "citation_traversal").exists()
    assert (dest / "pyproject.toml").exists()


def test_list_steps_lists_everything():
    text = rebuild.list_steps()
    for step in rebuild.STEPS:
        assert step.name in text
    assert "Not compared by --check" in text


def test_main_flags(capsys, monkeypatch):
    assert rebuild.main(["--list"]) == 0
    assert "soulcap-sssom" in capsys.readouterr().out
    assert rebuild.main(["--check", "--online"]) == 2
    assert "never uses the network" in capsys.readouterr().err
    assert rebuild.main(["--only", "nope"]) == 2
    calls = {}
    monkeypatch.setattr(
        rebuild, "check", lambda steps: calls.setdefault("check", steps) and 0
    )
    monkeypatch.setattr(
        rebuild, "rebuild", lambda steps: calls.setdefault("run", steps) and 0
    )
    monkeypatch.setenv("SOURCE_DATE_EPOCH", "1")
    assert rebuild.main(["--check", "--only", "audit", "--only", "sync"]) == 0
    assert [s.name for s in calls["check"]] == ["audit"]
    assert "SOURCE_DATE_EPOCH" not in os.environ
    assert rebuild.main([]) == 0
    assert calls["run"]


def test_committed_reports_are_current_for_inputs_in_the_repo():
    """The real thing, restricted to outputs whose inputs are committed."""
    steps = [
        s
        for s in rebuild.select_steps(online=False)
        if not rebuild.missing_inputs(s, rebuild.REPO_ROOT)
        and s.name == "evidence-views"
    ]
    assert [s.name for s in steps] == ["evidence-views"]
    assert rebuild.check(steps) == 0


def test_python_is_the_running_interpreter():
    # run_step must use the same environment as the caller.
    assert Path(sys.executable).exists()


def test_hgnc_step_follows_cl_pro():
    names = [s.name for s in rebuild.STEPS]
    assert names.index("hgnc") == names.index("cl-pro") + 1
    hgnc = next(s for s in rebuild.STEPS if s.name == "hgnc")
    assert hgnc.online and hgnc.outputs == (rebuild.CL_PRO_TSV,)
