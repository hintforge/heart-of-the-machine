"""Tests for save_watcher.py: run it as a player would, on generated fixture saves.

    python -m pytest extract_tools/test_save_watcher.py

Set HOTM_REAL_SAVE to a COPY of a real save to also run the reader on it.
"""
from __future__ import annotations

import gzip
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import save_fixtures as fx  # noqa: E402

READER = HERE.parent / "save_watcher.py"


@pytest.fixture
def world(tmp_path):
    game = fx.make_game_dir(tmp_path / "game")
    guide = fx.make_corpus(tmp_path / "guide")
    saves = tmp_path / "saves"
    saves.mkdir()
    return {"game": game, "guide": guide, "saves": saves, "tmp": tmp_path}


def run(world, *args, save_dir=None):
    env = dict(os.environ, HOTM_GAME_DIR=str(world["game"]), PYTHONIOENCODING="utf-8")
    env["HOTM_SAVE_DIR"] = str(save_dir or world["saves"])
    p = subprocess.run([sys.executable, str(READER), "--guide", str(world["guide"]), *args],
                       capture_output=True, text=True, encoding="utf-8", env=env, timeout=120)
    return p.returncode, p.stdout, p.stderr


def one_object(out: str) -> dict:
    lines = [l for l in out.splitlines() if l.strip()]
    assert len(lines) == 1, out
    return json.loads(lines[0])


def test_reads_fields_and_marks_them_candidate(world):
    save = fx.make_save(world["saves"] / "Autosave Neoterisk Turn 16.save",
                        [("FixAlpha", True), ("FixUnknown", False)])
    code, out, err = run(world, "--file", str(save))
    assert code == 0, err
    o = one_object(out)
    assert set(o) == {"save", "file_mtime_utc", "game_version", "fields", "withheld", "errors"}
    assert o["save"] == "Autosave Neoterisk Turn 16"
    assert o["game_version"] == "2.010"
    got = {(f["name"], f["value"]) for f in o["fields"]}
    assert ("chapter", "Chapter One") in got
    assert ("city", "Neoterisk") in got
    assert ("active_project", fx.SAFE_PROJECT) in got
    assert ("investigation", "Examine Water Purification") in got
    assert all(f["status"] in ("candidate", "confirmed") for f in o["fields"])
    assert o["errors"] == []


def test_newest_save_is_found_without_file(world):
    fx.make_save(world["saves"] / "Autosave Neoterisk Turn 3.save", [("FixAlpha", True)])
    code, out, _ = run(world)
    assert code == 0
    assert one_object(out)["save"] == "Autosave Neoterisk Turn 3"


def test_story_name_in_field_is_withheld_at_default_dials(world):
    save = fx.make_save(world["saves"] / "Autosave Neoterisk Turn 20.save", [("FixSecret", True)])
    code, out, _ = run(world, "--file", str(save))
    assert code == 0
    o = one_object(out)
    proj = [f for f in o["fields"] if f["name"] == "active_project"]
    assert proj and proj[0]["value"] == "withheld" and proj[0]["shown"] is False
    assert proj[0]["tier"] == "story"
    assert fx.STORY_NAME not in out
    assert o["withheld"] >= 1


def test_story_name_shows_at_top_dials(world):
    save = fx.make_save(world["saves"] / "Autosave Neoterisk Turn 20.save", [("FixSecret", True)])
    code, out, _ = run(world, "--file", str(save), "--enemy", "3", "--puzzle", "3")
    assert code == 0
    assert ("active_project", fx.STORY_NAME) in {(f["name"], f["value"]) for f in one_object(out)["fields"]}


def test_name_missing_from_corpus_is_withheld(world):
    save = fx.make_save(world["saves"] / "Autosave Neoterisk Turn 21.save", [("FixUnknown", True)])
    _, out, _ = run(world, "--file", str(save), "--enemy", "3", "--puzzle", "3")
    proj = [f for f in one_object(out)["fields"] if f["name"] == "active_project"]
    assert proj[0]["value"] == "withheld" and proj[0]["tier"] is None


@pytest.mark.parametrize("stem", [fx.STORY_NAME, f"Before {fx.STORY_NAME} fight", f"{fx.STORY_WORD} run"])
def test_save_named_after_story_name_is_withheld(world, stem):
    save = fx.make_save(world["saves"] / f"{stem}.save", [("FixAlpha", True)])
    _, out, _ = run(world, "--file", str(save))
    o = one_object(out)
    assert o["save"] == "withheld"
    assert fx.STORY_NAME not in out and fx.STORY_WORD not in out


@pytest.mark.parametrize("stem", [
    fx.STORY_NAME.lower(), fx.STORY_NAME.upper(), f"my {fx.STORY_NAME.lower()} run",
    fx.STORY_WORD.lower(), f"the {fx.STORY_WORD.upper()} wrath",
])
def test_save_name_gate_ignores_letter_case(world, stem):
    save = fx.make_save(world["saves"] / f"{stem}.save", [("FixAlpha", True)])
    _, out, _ = run(world, "--file", str(save))
    assert one_object(out)["save"] == "withheld"
    assert stem.lower() not in out.lower()


@pytest.mark.parametrize("stem", [fx.STORY_NAME.lower(), fx.STORY_NAME.upper()])
def test_error_line_gate_ignores_letter_case(world, stem):
    bad = world["saves"] / f"{stem}.save"
    bad.write_bytes(b"not gzip")
    code, out, err = run(world, "--file", str(bad))
    assert code == 1 and "withheld" in out
    assert stem.lower() not in (out + err).lower()


def test_plain_english_name_is_not_withheld(world):
    save = fx.make_save(world["saves"] / "my throne run.save", [("FixAlpha", True)])
    _, out, _ = run(world, "--file", str(save))
    assert one_object(out)["save"] == "my throne run"


def test_save_name_shows_at_top_dials(world):
    save = fx.make_save(world["saves"] / f"{fx.STORY_NAME}.save", [("FixAlpha", True)])
    _, out, _ = run(world, "--file", str(save), "--enemy", "3", "--puzzle", "3")
    assert one_object(out)["save"] == fx.STORY_NAME


def test_not_gzip_prints_one_line_and_exits_1(world):
    bad = world["saves"] / "Broken.save"
    bad.write_bytes(b"this is not a save file")
    code, out, err = run(world, "--file", str(bad))
    assert code == 1
    assert len([l for l in (out + err).splitlines() if l.strip()]) == 1
    assert "Traceback" not in out + err


def test_gzip_but_not_a_save_prints_one_line_and_exits_1(world):
    bad = world["saves"] / "Odd.save"
    bad.write_bytes(gzip.compress(b"\xff" * 64))
    code, out, err = run(world, "--file", str(bad))
    assert code == 1
    assert len([l for l in (out + err).splitlines() if l.strip()]) == 1
    assert "Traceback" not in out + err


def test_error_line_built_from_story_name_is_withheld(world):
    bad = world["saves"] / f"{fx.STORY_NAME}.save"
    bad.write_bytes(b"not gzip")
    code, out, err = run(world, "--file", str(bad))
    assert code == 1
    assert "withheld" in out
    assert fx.STORY_NAME not in out + err and "Sunken" not in out + err


def test_no_saves_prints_one_line_and_exits_0(world):
    empty = world["tmp"] / "empty"
    empty.mkdir()
    code, out, err = run(world, save_dir=empty)
    assert code == 0
    assert len([l for l in (out + err).splitlines() if l.strip()]) == 1
    assert "Traceback" not in out + err


def test_save_file_is_not_changed(world):
    save = fx.make_save(world["saves"] / "Autosave Neoterisk Turn 5.save", [("FixAlpha", True)])
    before = hashlib.sha256(save.read_bytes()).hexdigest()
    mtime = save.stat().st_mtime
    run(world, "--file", str(save))
    assert hashlib.sha256(save.read_bytes()).hexdigest() == before
    assert save.stat().st_mtime == mtime


@pytest.mark.skipif(not os.environ.get("HOTM_REAL_SAVE"), reason="set HOTM_REAL_SAVE to a copy of a real save")
def test_real_save_copy():
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    env.pop("HOTM_GAME_DIR", None)
    p = subprocess.run([sys.executable, str(READER), "--file", os.environ["HOTM_REAL_SAVE"]],
                       capture_output=True, text=True, encoding="utf-8", env=env, timeout=120)
    assert p.returncode == 0, p.stdout + p.stderr
    o = one_object(p.stdout)
    assert o["fields"], o
    assert all(f["status"] in ("candidate", "confirmed") for f in o["fields"])
