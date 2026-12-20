"""Heart of the Machine save watcher.

Reads a Heart of the Machine save READ-ONLY and prints one JSON object with a
short, spoiler-gated summary: the game version, the chapter, the city, the
projects that are open on your checklist and any open investigations.

How the save is read:
  - A `.save` file is gzip. Inside is the game's own bit-packed format: a 4-byte
    footer offset, a stream of fields, and a footer that holds the field names
    and the game ids those fields point to.
  - A field is printed only when two signals agree: its value matches a game id
    or name in the game's own data files (GameData/Configuration), AND its place
    in the save matches the game's shipped serialize code. Everything else in the
    save is never printed.

Spoiler gate: every name this prints (each field value, the save name, every
error line) is looked up in this guide's corpus. A name prints only when the
corpus shows it at or below the dials you pass (--enemy N --puzzle N, defaults 0
and 1); otherwise it prints as "withheld". A name the corpus never mentions also
prints as "withheld". A save name that contains any corpus name above your dials
prints as "withheld" whole.

Every field is marked "confirmed" (checked against the game screen) or
"candidate" (not yet checked); see FIELD_STATUS below.

Usage:
    python save_watcher.py                       # newest save
    python save_watcher.py --file "<path>.save"  # one save
    python save_watcher.py --enemy 1 --puzzle 2  # wider dials
    python save_watcher.py --all                 # every save, one JSON object per line
    python save_watcher.py --snapshot            # also write save_state/latest.json

Saves folder: HOTM_SAVE_DIR if set, else <Steam library>/steamapps/common/
HeartOfTheMachine/PlayerData/Saves, found through Steam's libraryfolders.vdf.
Game data folder: HOTM_GAME_DIR if set, else worked out from the saves folder or
the Steam libraries.

The save also holds a play-time counter; it is not printed (save play-time
counters are often not real play time).
"""
from __future__ import annotations

import argparse
import gzip
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

# === CONFIGURE PER GAME ===

GAME_FOLDER = "HeartOfTheMachine"
SAVE_GLOB = "*.save"            # sidecars (.autosave, .checkpoint, .timeline, .backup) are not saves
EXCLUDE: set[str] = set()
GUIDE_ROOT = Path(__file__).resolve().parent
SNAPSHOT_DIR = GUIDE_ROOT / "save_state"

# Field status: "candidate" (read from saves, meaning not yet checked on screen)
# or "confirmed" (checked against the game screen). Chapter, city, open
# projects and investigation were compared with the running game on 2026-12-20
# (version 2.010) and matched.
FIELD_STATUS = {
    "chapter": "confirmed",
    "city": "confirmed",
    "active_project": "confirmed",
    "investigation": "confirmed",
}

TIER_WORDS = {"none": 0, "progression": 1, "late-game": 2, "story": 3}
TIER_NAMES = {v: k for k, v in TIER_WORDS.items()}
SKIP_DIRS = {".git", ".claude", "research_inbox", "research_briefs", "archive",
             "extract_tools", "save_state", "sources", "__pycache__"}


class SaveReadError(Exception):
    """A save that cannot be read; the message must not contain names."""


# ---------------------------------------------------------------- save format

# Character table of the game's 7-bit "condensed" strings (ArcenUniversal.dll,
# ArcenFileSerializer.SupportedCharList, 106 entries).
CHARS = ("?207_SixthUEeralzonDmGupTgAIMFcCHRsvdwkybPOWNLZ498f-315jVBJK6q \u2019Y\u00fc\u00f6<=#>:/.,%!'"
         "\u00e4X\u00dfQ@$^&*()[]{}+\\|\"\u201c\u201d\u2018`\u00b4~\n\r;")
# Collapsing int: a 4-bit size code, then this many value bits (WriteCollapsingInt).
COLL_BITS = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 31]
# Integer field codes (ArcenIntegerSerializationLookup): code -> (value bits, sign).
INT_BITS: dict[int, tuple[int, int]] = {}
for _i in range(32):
    INT_BITS[39 + _i] = (_i + 1, 1)
    INT_BITS[2 + _i] = (_i + 1, -1)
for _pos, _neg, _bits in ((71, 34, 40), (72, 35, 46), (73, 36, 50), (74, 37, 54), (75, 38, 63)):
    INT_BITS[_pos] = (_bits, 1)
    INT_BITS[_neg] = (_bits, -1)
# Codes followed by N unnamed numbers (points, vectors, min-max pairs, rotations).
NAMELESS_INTS = {82: 2, 83: 2, 113: 2, 79: 2, 77: 3, 80: 3, 81: 4,
                 106: 1, 107: 1, 108: 1, 109: 2, 110: 2, 111: 2, 112: 3}
FOOTER_FIELD_NAME, FOOTER_CONDENSED, FOOTER_UNICODE = 97, 98, 99
START_OBJECT, END_OBJECT, LIST_START, LIST_END, DICT_START, DICT_END = 90, 92, 93, 94, 95, 96


class Bits:
    """Reads the save's bit stream: least significant bit first."""

    def __init__(self, data: bytes, start_bit: int = 0):
        self.d = bytes(data) + b"\x00" * 16
        self.pos = start_bit
        self.total = len(data) * 8

    def read(self, k: int) -> int:
        i, sh = self.pos >> 3, self.pos & 7
        v = (int.from_bytes(self.d[i:i + ((sh + k + 7) >> 3)], "little") >> sh) & ((1 << k) - 1)
        self.pos += k
        return v

    def coll(self) -> int:
        return self.read(COLL_BITS[self.read(4)])


def read_footer(data: bytes):
    fidx = int.from_bytes(data[:4], "little")
    if fidx < 4 or fidx > len(data):
        raise SaveReadError("not a Heart of the Machine save")
    b = Bits(data, fidx * 8)
    names: dict[int, str] = {}
    cond: dict[int, str] = {}
    uni: dict[int, str] = {}
    while b.pos + 7 <= b.total:
        code = b.read(7)
        if code in (FOOTER_FIELD_NAME, FOOTER_CONDENSED):
            idx, ln = b.coll(), b.coll()
            s = "".join(CHARS[c] if (c := b.read(7)) < len(CHARS) else "?" for _ in range(ln))
            (names if code == FOOTER_FIELD_NAME else cond)[idx] = s
        elif code == FOOTER_UNICODE:
            idx, ln = b.coll(), b.coll()
            uni[idx] = "".join(chr(b.read(16)) for _ in range(ln))
        else:
            break
    if not names:
        raise SaveReadError("not a Heart of the Machine save")
    return fidx, names, cond, uni


def walk(data: bytes, stop_after: str | None = None):
    """Yield (object path, field name, value) for each named field, in save order.

    Stops at the end of the field stream, at the end of the top-level object named
    `stop_after`, or at a field type this reader does not know (then yields one
    ("", "__partial__", None) item so the caller can say the read was partial).
    """
    fidx, names, cond, uni = read_footer(data)
    end = fidx * 8
    b = Bits(data, 32)
    stack: list[str] = []

    def payload(code):
        if code in (0, 114):
            return None
        if code == 1:
            return bool(b.read(1))
        if code in INT_BITS:
            bits, sign = INT_BITS[code]
            return sign * b.read(bits)
        if code == 84:
            return chr(b.read(16))
        if code == 85:
            c = b.read(7)
            return CHARS[c] if c < len(CHARS) else "?"
        if code == 86:
            return "".join(chr(b.read(16)) for _ in range(b.coll()))
        if code == 87:
            return "".join(CHARS[c] if (c := b.read(7)) < len(CHARS) else "?" for _ in range(b.coll()))
        if code == 88:
            return uni.get(b.coll())
        if code == 89:
            return cond.get(b.coll())
        if code in NAMELESS_INTS:
            return [payload(b.read(7)) for _ in range(NAMELESS_INTS[code])]
        if code == 115:
            b.read(8 * b.coll())
            return None
        raise KeyError(code)

    try:
        while b.pos + 7 <= end:
            code = b.read(7)
            if code == 100 and end - b.pos < 16:      # padding before the footer
                return
            name = names.get(b.coll(), "?")
            if code == START_OBJECT:
                stack.append(name)
                continue
            if code == END_OBJECT:
                if stack:
                    stack.pop()
                if stop_after and not stack and name == stop_after:
                    return
                continue
            if code == LIST_START:
                b.read(7)
                items = []
                while (c2 := b.read(7)) != LIST_END:
                    items.append(payload(c2))
                yield "/".join(stack), name, items
                continue
            if code == DICT_START:
                b.read(7)
                b.read(7)
                items = []
                while (c2 := b.read(7)) != DICT_END:
                    k = payload(c2)
                    items.append((k, payload(b.read(7))))
                yield "/".join(stack), name, items
                continue
            yield "/".join(stack), name, payload(code)
    except (KeyError, IndexError):
        yield "", "__partial__", None


def read_state(path: Path) -> dict:
    """The raw values the kept fields are built from (ids, not display names)."""
    try:
        raw = path.read_bytes()
    except OSError:
        raise SaveReadError("could not open the file")
    try:
        data = gzip.decompress(raw)
    except (OSError, EOFError, gzip.BadGzipFile):
        raise SaveReadError("not a Heart of the Machine save (not gzip)")
    if len(data) < 8:
        raise SaveReadError("not a Heart of the Machine save")

    state = {"game_version_id": None, "chapter_id": None, "current_city_id": None,
             "cities": [], "projects": [], "investigations": [], "partial": False}
    cur_city: dict | None = None
    cur_proj: dict | None = None
    for path_, name, value in walk(data, stop_after="SimCommon"):
        if name == "__partial__":
            state["partial"] = True
            break
        if path_ == "" and name == "GameVersion":
            state["game_version_id"] = value
        elif path_ == "SimMetagame" and name == "CurrentChapter":
            state["chapter_id"] = value
        elif path_ == "SimMetagame/MetaCity":
            if name == "CityID":
                cur_city = {"id": value, "name": None}
                state["cities"].append(cur_city)
            elif name == "Name" and cur_city is not None:
                cur_city["name"] = value
        elif path_ == "SimCommon" and name == "CurrentCity":
            state["current_city_id"] = value
        elif path_ == "SimCommon/MachineProject":
            if name == "Type":
                cur_proj = {"id": value, "active": False, "hidden": False}
                state["projects"].append(cur_proj)
            elif cur_proj is not None and name == "IsActive":
                cur_proj["active"] = bool(value)
            elif cur_proj is not None and name == "ShouldBeHiddenFromChecklist":
                cur_proj["hidden"] = bool(value)
        elif path_ == "SimCommon/Investigation" and name == "Type":
            state["investigations"].append(value)
    return state


# ---------------------------------------------------------------- game data

def _xml_rows(folder: Path, tag: str):
    rows = []
    if not folder.is_dir():
        return rows
    for f in sorted(folder.glob("*.xml")):
        try:
            root = ET.parse(f).getroot()
        except (ET.ParseError, OSError):
            continue
        rows.extend(root.iter(tag))
    return rows


class GameData:
    """Ids and English names from the game's own GameData/Configuration files."""

    def __init__(self, game_dir: Path | None):
        self.ok = False
        self.versions: dict[str, str] = {}
        self.chapters: dict[str, str] = {}
        self.projects: dict[str, str] = {}
        self.investigations: dict[str, str] = {}
        self.city_names: set[str] = set()
        self.coined: set[str] = set()
        if game_dir is None:
            return
        cfg = game_dir / "GameData" / "Configuration"
        if not cfg.is_dir():
            return
        try:
            self.coined = {w.strip().lower() for w in
                           (cfg / "_spellingDictionary.txt").read_text(encoding="utf-8", errors="replace").splitlines()
                           if w.strip()}
        except OSError:
            pass
        for r in _xml_rows(cfg / "0_GameVersion", "game_version"):
            if r.get("id"):
                self.versions[r.get("id")] = f"{r.get('major_version', '')}.{r.get('minor_version', '')}"
        for r in _xml_rows(cfg / "1_MetaChapter", "meta_chapter"):
            if r.get("id") and r.get("display_name"):
                self.chapters[r.get("id")] = r.get("display_name")
        for r in _xml_rows(cfg / "1_MachineProject", "project"):
            if r.get("id") and r.get("display_name"):
                self.projects[r.get("id")] = r.get("display_name")
        styles = {r.get("id"): r.get("display_name") for r in _xml_rows(cfg / "1_InvestigationStyle", "investigation_style")}
        for r in _xml_rows(cfg / "1_InvestigationType", "investigation_type"):
            if r.get("id") and styles.get(r.get("style")):
                self.investigations[r.get("id")] = styles[r.get("style")]
        for r in _xml_rows(cfg / "0_Language", "lang"):
            if "CityName" in (r.get("id") or "") and r.get("text"):
                self.city_names.add(r.get("text"))
        self.ok = bool(self.chapters and self.projects)


# ---------------------------------------------------------------- corpus tiers

_TIER_E = re.compile(r"enemy-tier:\**\s*(\d)")
_TIER_P = re.compile(r"puzzle-tier:\**\s*(\d)")
_SPOILER = re.compile(r"spoiler:\**\s*(none|progression|late-game|story)\b", re.I)


def _meta_tier(text: str):
    e, p, s = _TIER_E.search(text), _TIER_P.search(text), _SPOILER.search(text)
    if e and p:
        return int(e.group(1)), int(p.group(1))
    if s:
        t = TIER_WORDS[s.group(1).lower()]
        return t, t
    return None


_QUOTED = re.compile(r'"([^"\n]{2,80})"|\u201c([^\u201d\n]{2,80})\u201d|\*\*([^*\n]{2,80})\*\*')
_PARENS = re.compile(r"\([^()]*\)|`[^`]*`")
# Two or more capitalized words in a row ("the Steel World ending"): a name in prose.
_TITLE_RUN = re.compile(r"\b[A-Z][\w'\u2019-]*(?: [A-Z][\w'\u2019-]*)+")


class Corpus:
    """Tagged corpus lines and their tiers (enemy, puzzle).

    A line is tagged when it is a table row with a `tier` cell, a claim line
    followed by its `_source:` line carrying enemy-tier/puzzle-tier or spoiler,
    or an entry heading whose `- **enemy-tier:**` / `- **puzzle-tier:**` bullets
    sit under it. Untagged lines are ignored: they are no evidence that a name
    is cleared.

    Name units (for gating save and file names): table cells, quoted and bold
    text, and entry headings inside tagged content.
    """

    def __init__(self, root: Path):
        self.lines: list[tuple[str, tuple[int, int]]] = []
        self.units: dict[str, list[tuple[int, int]]] = {}
        for f in sorted(root.rglob("*.md")):
            rel = f.relative_to(root).parts
            if any(p in SKIP_DIRS for p in rel[:-1]) or f.name in ("save_schema.md", "CHECKPOINT.md"):
                continue
            try:
                text = f.read_text(encoding="utf-8").splitlines()
            except (OSError, UnicodeDecodeError):
                continue
            self._index(text)

    def _unit(self, name: str, t):
        name = " ".join(_PARENS.sub(" ", name).replace("*", " ").split()).strip(" .,:;-")
        if len(name) >= 2 and any(ch.isalpha() for ch in name):
            self.units.setdefault(name, []).append(t)

    def _tagged(self, s: str, t, cells: list[str] | None = None):
        self.lines.append((s, t))
        for m in _QUOTED.finditer(s):
            self._unit(next(g for g in m.groups() if g), t)
        for m in _TITLE_RUN.finditer(s):
            self._unit(m.group(0), t)
        for c in cells or []:
            for piece in c.split(";"):
                self._unit(piece, t)

    def _index(self, lines: list[str]):
        header: list[str] | None = None
        for i, line in enumerate(lines):
            s = line.strip()
            if s.startswith("|"):
                raw = [c.strip() for c in s.strip("|").split("|")]
                cells = [c.lower() for c in raw]
                if header is None:
                    header = cells
                    continue
                if all(set(c) <= set("-: ") for c in cells):
                    continue
                if "tier" in header:
                    col = header.index("tier")
                    if col < len(cells):
                        word = (cells[col].split() or [""])[0]
                        if word in TIER_WORDS:
                            t = TIER_WORDS[word]
                            self._tagged(s, (t, t), [c for k, c in enumerate(raw) if k != col])
                continue
            header = None
            if not s or s.startswith("_source:"):
                continue
            if s.startswith("#"):
                e = p = None
                for j in range(i + 1, min(i + 40, len(lines))):
                    nj = lines[j].strip()
                    if nj.startswith("#"):
                        break
                    me, mp = _TIER_E.search(nj), _TIER_P.search(nj)
                    if nj.startswith("- **enemy-tier") and me:
                        e = int(me.group(1))
                    if nj.startswith("- **puzzle-tier") and mp:
                        p = int(mp.group(1))
                if e is not None and p is not None:
                    title = s.lstrip("#").strip()
                    self._tagged(title, (e, p))
                    self._unit(title, (e, p))
                continue
            nxt = next((lines[j].strip() for j in range(i + 1, min(i + 3, len(lines))) if lines[j].strip()), "")
            if nxt.startswith("_source:"):
                t = _meta_tier(nxt)
                if t:
                    self._tagged(s, t)

    def name_tier(self, run: str, coined: set[str] = frozenset()):
        """Tier of a word run from a save or file name, when it is a corpus name:
        a name unit, or a single word from the game's own list of coined words
        (GameData/Configuration/_spellingDictionary.txt) that a tagged line uses."""
        if run in self.units:
            return min(self.units[run], key=lambda t: (max(t), t))
        key = run.casefold()
        if " " in run:
            # Multi-word runs match whatever the case; one plain English word never does.
            hits = [t for n, ts in self.units.items() if " " in n and n.casefold() == key for t in ts]
            if hits:
                return min(hits, key=lambda t: (max(t), t))
        elif key in coined:
            return self.tier(run)
        return None

    def tier(self, name: str, game_id: str | None = None):
        """(enemy, puzzle) for a name, or None when the corpus does not tag it.

        The entity's own table row (its game id in backticks) wins; otherwise the
        lowest tier among tagged lines naming it (the corpus already shows the name
        to a reader at that tier)."""
        if not name or not name.strip():
            return None
        if game_id:
            tick = f"`{game_id}`"
            rows = [t for line, t in self.lines if tick in line]
            if rows:
                return min(rows, key=lambda t: (max(t), t))
        pat = re.compile(r"(?<![\w])" + re.escape(name.strip()) + r"(?![\w])", re.IGNORECASE)
        hits = [t for line, t in self.lines if pat.search(line)]
        if not hits:
            return None
        return min(hits, key=lambda t: (max(t), t))


class Gate:
    def __init__(self, corpus: Corpus, enemy: int, puzzle: int, coined: set[str] = frozenset()):
        self.c, self.enemy, self.puzzle, self.coined = corpus, enemy, puzzle, coined

    def visible(self, t) -> bool:
        return t is not None and t[0] <= self.enemy and t[1] <= self.puzzle

    def text(self, s: str) -> str:
        """A save name or file name: withheld whole when any word run in it is a
        corpus name tagged above the dials."""
        words = [w.strip(".,:;!?()[]'\"") for w in s.replace("_", " ").split()]
        words = [w for w in words if w]
        for n in range(1, min(8, len(words)) + 1):
            for i in range(len(words) - n + 1):
                t = self.c.name_tier(" ".join(words[i:i + n]), self.coined)
                if t is not None and not self.visible(t):
                    return "withheld"
        return s

    def file(self, path: Path) -> str:
        """A file name for an error line: gated on its name without the extension."""
        return "withheld" if self.text(path.stem) == "withheld" else path.name


def tier_word(t) -> str | None:
    return None if t is None else TIER_NAMES.get(max(t))


# ---------------------------------------------------------------- locating saves

def _steam_roots() -> list[Path]:
    roots = []
    home = Path.home()
    for cand in (Path(os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")) / "Steam",
                 Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / "Steam",
                 home / ".steam" / "steam", home / ".local" / "share" / "Steam",
                 home / "Library" / "Application Support" / "Steam"):
        vdf = cand / "steamapps" / "libraryfolders.vdf"
        if vdf.is_file():
            try:
                text = vdf.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            for m in re.finditer(r'"path"\s+"([^"]+)"', text):
                roots.append(Path(m.group(1).replace("\\\\", "\\")))
            roots.append(cand)
    seen, out = set(), []
    for r in roots:
        if str(r).lower() not in seen:
            seen.add(str(r).lower())
            out.append(r)
    return out


def find_game_dir(near: Path | None = None) -> Path | None:
    env = os.environ.get("HOTM_GAME_DIR")
    if env:
        return Path(env)
    if near is not None:
        for p in [near] + list(near.parents):
            if (p / "GameData" / "Configuration").is_dir():
                return p
    for lib in _steam_roots():
        g = lib / "steamapps" / "common" / GAME_FOLDER
        if (g / "GameData" / "Configuration").is_dir():
            return g
    return None


def find_save_dir() -> Path | None:
    env = os.environ.get("HOTM_SAVE_DIR")
    if env:
        return Path(env)
    for lib in _steam_roots():
        d = lib / "steamapps" / "common" / GAME_FOLDER / "PlayerData" / "Saves"
        if d.is_dir():
            return d
    return None


def list_saves(save_dir: Path) -> list[Path]:
    if not save_dir.is_dir():
        return []
    return [p for p in save_dir.rglob(SAVE_GLOB) if p.is_file() and p.name not in EXCLUDE]


def find_latest_save(save_dir: Path) -> Path | None:
    saves = list_saves(save_dir)
    return max(saves, key=lambda p: p.stat().st_mtime) if saves else None


# ---------------------------------------------------------------- summary

def summarize(path: Path, gate: Gate, game: GameData) -> dict:
    """The JSON summary for one save. Raises SaveReadError on an unreadable save."""
    state = read_state(path)
    mtime = datetime.fromtimestamp(path.stat().st_mtime, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    out = {"save": gate.text(path.stem), "file_mtime_utc": mtime, "game_version": None,
           "fields": [], "withheld": 0, "errors": []}
    if not game.ok:
        out["errors"].append("game data files not found, so no field could be checked; set HOTM_GAME_DIR")
    else:
        out["game_version"] = game.versions.get(state["game_version_id"] or "")

        def add(field: str, display: str | None, game_id: str | None):
            if not display:        # no match in the game's data: not printed (two-signal rule)
                return
            t = gate.c.tier(display, game_id)
            shown = gate.visible(t)
            out["fields"].append({"name": field, "value": display if shown else "withheld",
                                  "status": FIELD_STATUS[field], "tier": tier_word(t), "shown": shown})

        cid = state["chapter_id"]
        add("chapter", game.chapters.get(cid) if cid is not None else None, None)
        city = next((c for c in state["cities"] if c["id"] == state["current_city_id"]), None)
        if city and city["name"] in game.city_names:
            add("city", city["name"], None)
        for p in state["projects"]:
            if p["active"] and not p["hidden"]:
                add("active_project", game.projects.get(p["id"] or ""), p["id"])
        for inv in state["investigations"]:
            add("investigation", game.investigations.get(inv or ""), inv)
    if state["partial"]:
        out["errors"].append("part of this save could not be read, so some fields may be missing")
    out["withheld"] = sum(1 for f in out["fields"] if not f["shown"]) + (1 if out["save"] == "withheld" else 0)
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Spoiler-gated summary of a Heart of the Machine save (read-only).")
    ap.add_argument("--file", help="read this save instead of the newest one")
    ap.add_argument("--all", action="store_true", help="every save, one JSON object per line")
    ap.add_argument("--enemy", type=int, default=0, help="enemy spoiler dial (default 0)")
    ap.add_argument("--puzzle", type=int, default=1, help="puzzle spoiler dial (default 1)")
    ap.add_argument("--guide", default=str(GUIDE_ROOT), help="guide folder whose corpus sets the tiers")
    ap.add_argument("--snapshot", action="store_true", help="also write save_state/latest.json in the guide")
    args = ap.parse_args(argv)

    gate = Gate(Corpus(Path(args.guide)), args.enemy, args.puzzle)

    if args.file:
        targets = [Path(args.file)]
        if not targets[0].is_file():
            print(f'save_watcher: no save file at "{gate.file(targets[0])}"')
            return 1
        save_dir = None
    else:
        save_dir = find_save_dir()
        if save_dir is None:
            print("save_watcher: no Heart of the Machine saves folder found; set HOTM_SAVE_DIR")
            return 0
        if args.all:
            targets = sorted(list_saves(save_dir), key=lambda p: p.stat().st_mtime)
        else:
            latest = find_latest_save(save_dir)
            targets = [latest] if latest else []
        if not targets:
            print("save_watcher: no saves found yet")
            return 0

    game = GameData(find_game_dir(targets[0].resolve().parent if save_dir is None else save_dir))
    gate.coined = game.coined
    code = 0
    for path in targets:
        try:
            summary = summarize(path, gate, game)
        except SaveReadError as e:
            print(f'save_watcher: could not read "{gate.file(path)}": {e}')
            code = 1
            continue
        except Exception:  # fail closed: never a traceback, never a guess
            print(f'save_watcher: could not read "{gate.file(path)}": unexpected format')
            code = 1
            continue
        line = json.dumps(summary, ensure_ascii=False)
        print(line)
        if args.snapshot and not args.all:
            SNAPSHOT_DIR.mkdir(parents=True, exist_ok=True)
            (SNAPSHOT_DIR / "latest.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    return code


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    sys.exit(main())
