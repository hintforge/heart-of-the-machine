# Heart of the Machine: a Hintforge companion

A spoiler-controlled hint guide for Heart of the Machine, for any AI agent that can read files on your computer. It answers from this guide's files, not from memory, and only as far as the spoiler level you set.

**Hints only. You set the dial.** Two dials, one for enemies and one for puzzles, decide what the guide may tell you, and nothing above them is volunteered. At the starting dials most of what it shows is the spoiler-free layer: how the systems work and how things unlock, not what happens in the story. Raise both dials together, one step at a time (the guide tags each fact the same on both), to see more.

![Status card](assets/readme-status-card.png)

**Scope.** It covers the base game, version 2.010, plus the Kinship add-on, where every add-on line is marked "(Kinship)" and sits behind the spoiler dials. The add-on was researched from public sources and was not checked against its own game files. The save reader's fields (chapter, city, open projects, investigation) are confirmed against the game on screen, for game version 2.010.

## Use it

1. Install the [Hintforge reader](https://github.com/hintforge/reader) skill on your AI runtime.
2. Put this folder in your workspace and open a session in it.
3. Tell your agent to activate `hintforge-reader` (on Claude Code, `/hintforge-reader`), then ask, for example, "where was I?" or "what does this unlock do?"

The reader is live when it greets you in the guide's voice and asks you to set your spoiler dials before it answers anything substantive. If you get a plain answer instead, it did not load: activate it again and re-ask.

## What is inside

Mechanics, items, chapters and sections, factions, NPCs, puzzles (hacking, debates, investigations), endings, and an entry for every achievement. Each claim carries its source and its own spoiler tier. `limitations.md` lists what is thin or missing, including that the hacking file has 14 sourced claims and no puzzle walkthroughs, and that the guide is built mostly from the game's own data tables, with few outside sources to cross-check. `sources/` holds the numbered reference lists behind the research.

`save_watcher.py` reads your newest save, read-only, and reports the position and state it finds, with names above your dials withheld. Reading a save can still reveal where you are in the story to the agent, though the guide's answers stay within your dials. Its tests are in `extract_tools/` (`python -m pytest extract_tools/test_save_watcher.py`).

This is an unofficial fan guide. See [DISCLAIMER.md](DISCLAIMER.md) for the license and ownership notes. It is built with the [Hintforge builder](https://github.com/hintforge/builder).
