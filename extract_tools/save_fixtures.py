"""Test fixtures for save_watcher.py: a writer for the game's save format, a tiny
game-data folder and a tiny tagged corpus. All names are made up for the tests,
so no test file carries a real spoiler.

The writer mirrors the game's serializer (ArcenUniversal.dll ArcenFileSerializer,
format notes in save_schema.md): bits least significant first, a 4-byte footer
offset, 7-bit field codes, collapsing ints for name and string indexes, and a
footer holding the field names and string tables.
"""
from __future__ import annotations

import gzip
from pathlib import Path

CHARS = ("?207_SixthUEeralzonDmGupTgAIMFcCHRsvdwkybPOWNLZ498f-315jVBJK6q \u2019Y\u00fc\u00f6<=#>:/.,%!'"
         "\u00e4X\u00dfQ@$^&*()[]{}+\\|\"\u201c\u201d\u2018`\u00b4~\n\r;")
COLL_BITS = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 31]

STORY_NAME = "Sunken Throne"        # tagged `story` in the fixture corpus
STORY_WORD = "Zorbulax"             # a coined word, tagged `story`
SAFE_PROJECT = "Fixture Project Alpha"


class Writer:
    def __init__(self):
        self.bits: list[int] = [0] * 32       # footer offset goes here
        self.names: dict[str, int] = {}
        self.cond: dict[str, int] = {}
        self.uni: dict[str, int] = {}

    def put(self, value: int, k: int):
        for i in range(k):
            self.bits.append((value >> i) & 1)

    def coll(self, value: int):
        code = next(i for i, b in enumerate(COLL_BITS) if value < (1 << b))
        self.put(code, 4)
        self.put(value, COLL_BITS[code])

    def marker(self, code: int, name: str | None):
        self.put(code, 7)
        if name is not None:
            self.coll(self.names.setdefault(name, len(self.names)))

    def int_(self, name, v):
        if v == 0:
            return self.marker(0, name)
        bits = max(1, abs(v).bit_length())
        self.marker((39 if v > 0 else 2) + bits - 1, name)
        self.put(abs(v), bits)

    def bool_(self, name, v):
        self.marker(1, name)
        self.put(1 if v else 0, 1)

    def cref(self, name, s):
        self.marker(89, name)
        self.coll(self.cond.setdefault(s, len(self.cond)))

    def uref(self, name, s):
        self.marker(88, name)
        self.coll(self.uni.setdefault(s, len(self.uni)))

    def ustr(self, name, s):
        self.marker(86, name)
        self.coll(len(s))
        for ch in s:
            self.put(ord(ch), 16)

    def start(self, name):
        self.marker(90, name)

    def end(self, name):
        self.marker(92, name)

    def dict_bool(self, name, items):
        self.marker(95, name)
        self.put(86, 7)
        self.put(1, 7)
        for k, v in items:
            self.put(86, 7)
            self.coll(len(k))
            for ch in k:
                self.put(ord(ch), 16)
            self.put(1, 7)
            self.put(1 if v else 0, 1)
        self.put(96, 7)

    def finish(self) -> bytes:
        body_bytes = (len(self.bits) + 7) // 8
        footer_at = body_bytes + 1
        self.bits += [0] * (footer_at * 8 - len(self.bits))
        for i in range(32):
            self.bits[i] = (footer_at >> i) & 1
        for code, table in ((97, self.names), (98, self.cond)):
            for s, idx in table.items():
                self.put(code, 7)
                self.coll(idx)
                self.coll(len(s))
                for ch in s:
                    self.put(CHARS.index(ch), 7)
        for s, idx in self.uni.items():
            self.put(99, 7)
            self.coll(idx)
            self.coll(len(s))
            for ch in s:
                self.put(ord(ch), 16)
        self.bits += [0] * (-len(self.bits) % 8)
        out = bytearray()
        for i in range(0, len(self.bits), 8):
            out.append(sum(b << j for j, b in enumerate(self.bits[i:i + 8])))
        return bytes(out)


def make_save(path: Path, projects: list[tuple[str, bool]], chapter: str = "1",
              city: str = "Neoterisk", investigation: str | None = "FixInvestigation") -> Path:
    """A gzip save laid out like the real one: districts, root version, SimMetagame, SimCommon."""
    w = Writer()
    w.start("District")
    w.int_("DistrictID", 1)
    w.ustr("Name", "District 29")
    w.end("District")
    w.cref("GameVersion", "2_010_Hotfix")
    w.start("SimMetagame")
    w.cref("CurrentChapter", chapter)
    w.ustr("ProfileName", "Tester")
    w.start("MetaCity")
    w.int_("CityID", 2)
    w.uref("Name", city)
    w.int_("Turn", 16)
    w.end("MetaCity")
    w.end("SimMetagame")
    w.start("SimCommon")
    w.int_("CurrentCity", 2)
    w.int_("CurrentRandSeed", -5)
    w.dict_bool("FlagStates", [("HasFinishedInitializing", True)])
    for pid, active in projects:
        w.start("MachineProject")
        w.cref("Type", pid)
        w.bool_("IsActive", active)
        w.bool_("ShouldBeHiddenFromChecklist", False)
        w.end("MachineProject")
    if investigation:
        w.start("Investigation")
        w.cref("Type", investigation)
        w.end("Investigation")
    w.end("SimCommon")
    path.write_bytes(gzip.compress(w.finish()))
    return path


GAME_FILES = {
    "0_GameVersion/GameVersions.xml":
        '<root><game_version id="2_010_Hotfix" major_version="2" minor_version="010" sub_version="0"/></root>',
    "1_MetaChapter/MetaChapters.xml":
        '<root><meta_chapter id="0" display_name="Prologue"/><meta_chapter id="1" display_name="Chapter One"/></root>',
    "1_MachineProject/Projects.xml":
        '<root><project id="FixAlpha" display_name="Fixture Project Alpha"/>'
        '<project id="FixSecret" display_name="Sunken Throne"/>'
        '<project id="FixUnknown" display_name="Project Nobody Wrote Up"/></root>',
    "1_InvestigationStyle/Styles.xml":
        '<root><investigation_style id="FixStyle" display_name="Examine Water Purification"/></root>',
    "1_InvestigationType/Types.xml":
        '<root><investigation_type id="FixInvestigation" style="FixStyle"/></root>',
    "0_Language/Lng_Common.xml":
        '<root><lang id="FirstCityName" text="Neoterisk"/></root>',
    "_spellingDictionary.txt": "Neoterisk\nZorbulax\n",
}

CORPUS = {
    "sections/start.md": """# Sections -- Start

**status:** research-integrated

You begin in Neoterisk, in the Prologue, then reach Chapter One.
_source: fixture · enemy-tier: 0 · puzzle-tier: 0 · spoiler: none

Examine Water Purification is an early investigation.
_source: fixture · enemy-tier: 0 · puzzle-tier: 0 · spoiler: none

The ending is reached through Zorbulax.
_source: fixture · enemy-tier: 3 · puzzle-tier: 3 · spoiler: story
""",
    "items/projects.md": """# Items -- Projects

**status:** research-integrated

| project | chapter | tier |
|---|---|---|
| Fixture Project Alpha (`FixAlpha`) | Chapter One | none |
| Sunken Throne (`FixSecret`) | late | story |
""",
}


def make_game_dir(root: Path) -> Path:
    cfg = root / "GameData" / "Configuration"
    for rel, text in GAME_FILES.items():
        p = cfg / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    return root


def make_corpus(root: Path) -> Path:
    for rel, text in CORPUS.items():
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    return root
