# Heart of the Machine -- Settings

**status:** research-integrated
**last_reconciled:** 2026-12-20

Difficulty, playtime, saves and platform notes. The exact menu tab names are not confirmed, so settings are grouped by topic and not by in-game menu tab.

## Saves and demo carry-over

The Early Access demo covered the Prologue and Chapter One and ended at the start of Chapter Two; demo saves carried over to the full game by copying the player-data folder (not checked against the current version (2.010)).
_source: https://steamcommunity.com/app/2001070/discussions/0/596265829152104456 (Steam developer FAQ, posted 2025-02-03, edited 2025-02-10); https://steamcommunity.com/app/2001070/discussions/2/596265234378814559 (Steam demo feedback thread, 2025-01-27, developer reply) · capture: web_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: settings_ [Confirmed: 2 sources, 1 languages]

Early Access demo saves awarded achievements retroactively when moved to the full game (not checked against the current version (2.010)).
_source: https://steamcommunity.com/app/2001070/discussions/2/596265234378814559 (Steam demo feedback thread, 2025-01-27, developer reply) · capture: web_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: settings_ [Single source -- verify · class:official-pr]

## Platform, graphics and accessibility

Reviewers call the city design functional but light on fine detail, with cars and flyers moving along roads and fortified military sections.
_source: https://steamdeckhq.com/game-reviews/heart-of-the-machine-early-access/ (Steam Deck HQ review) · capture: web_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: settings_ [Single source -- verify · class:editorial-en]

The game's engine is Unity with a Proton build recommended over the native Linux build per a commenter; a Steam Deck preset exists.
_source: https://www.gamingonlinux.com/2025/02/heart-of-the-machine-is-deep-fascinating-and-engrossing-to-play-as-a-sentient-ai/ (GamingOnLinux article and comments, 2025-02-05) · capture: web_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: settings_ [Single source -- verify · class:forum]

The game ships controller support only as a default profile; full support was not complete at release, and the settings menu holds many graphics and accessibility options (colorblind high-visibility colors, larger hitboxes).
_source: https://steamdeckhq.com/game-reviews/heart-of-the-machine-early-access/ (Steam Deck HQ review) · capture: web_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: settings_ [Single source -- verify · class:editorial-en]

## Difficulty and playtime

Playtime: the main game takes about 20 hours rushed on normal, 30-40 hours chasing achievements, and 50+ with Hard and Extreme (developer, Early Access).
_source: https://steamcommunity.com/app/2001070/discussions/0/596265829152104456 (Steam developer FAQ, posted 2025-02-03, edited 2025-02-10) · capture: web_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: settings_ [Single source -- verify · class:official-pr]

Difficulty (developer, Early Access, not checked against the current version (2.010)): default mode "gives you so much time that it's basically infinite-feeling"; Hard and Extreme add meaningful time pressure.
_source: https://steamcommunity.com/app/2001070/discussions/2/596265234378814559 (Steam demo feedback thread, 2025-01-27, developer reply) · capture: web_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: settings_ [Single source -- verify · class:official-pr]

Harder modes pull dooms earlier: for event 1 of the default set the offsets are standard 100, hard minus 50, extreme minus 70, misery minus 75.
_source: GameData/Configuration/1_CityTimelineDoomType/CityTimelineDoomTypes.xml, 1_CityTimelineStartType/CityTimelineStartTypes.xml, 1_CityTimelineCrossover/CityTimelineCrossovers.xml and CityTimelineCrossovers_Ch2.xml, 1_TimelineGoal/TimelineGoals_L1.xml, _L2.xml, _L3.xml, _Side.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: settings_ [Single source -- verify · class:datamining]

## Interface and handbook

Hidden flag: the data file has no hidden or secret attribute on any entry; its attributes are id, api_key, display_name, description, vfx_and_sound, api_b_part, collections, epic_achievement_set, epic_xp. The Steam page's own data sets "hidden":false on all 385 entries, so no achievement is hidden on Steam.
_source: GameData/Configuration/Achievement/Achievements.xml (local game files, version 2.010); https://steamcommunity.com/stats/2001070/achievements (Steam global achievements page) · capture: web_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: settings_ [Confirmed: 2 sources, 1 languages]

Some entries auto-unlock and are marked read when Chapter One is skipped.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: settings_ [Single source -- verify · class:datamining]

The handbook is long; two reviewers say the in-game codex helps but reading all tooltips is required.
_source: https://steamdeckhq.com/game-reviews/heart-of-the-machine-early-access/ (Steam Deck HQ review); https://www.gamingonlinux.com/2025/02/heart-of-the-machine-is-deep-fascinating-and-engrossing-to-play-as-a-sentient-ai/ (GamingOnLinux article and comments, 2025-02-05) · capture: web_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: settings_ [Confirmed: 2 sources, 1 languages]

A reviewer found the UI sometimes unable to identify problems after a few hundred turns, with resource tracking becoming a chore.
_source: https://pcgamer.com/games/strategy/heart-of-the-machine-review (PC Gamer review, 2026-03) · capture: web_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: settings_ [Single source -- verify · class:editorial-en]
