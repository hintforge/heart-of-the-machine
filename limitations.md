# Heart of the Machine -- Limitations & Blocked Sources

Sources that look useful but could not be read, plus the parts of the game this guide does not cover yet. URLs are kept so a player or another contributor can open them in a real browser. Everything here was last checked 2026-12-19.

## How to read this file
- Each entry: topic, URL, block type, what was gained, best alternative that was read.
- Per-topic files also note their own gaps; this file is the catch-all.
- The numbers and names in this guide come mostly from the game's own data tables (version 2.010). Where a claim rests on a single table and no outside source, it carries a "Single source" label.

## Block types
- **paywall** -- content gated behind a subscription or article limit
- **cloudflare** -- Cloudflare bot challenge / 403 / 503 from the fetch tool
- **video-only** -- YouTube or other video where the answer is shown visually; no readable text equivalent
- **age-gate** -- content blocked behind age verification
- **cookie-wall** -- popup or consent flow that broke the fetch
- **search-snippet-only** -- search engine returned a snippet but the page itself wasn't reachable
- **dead-link** -- URL was in another source but no longer resolves
- **robots-restriction** -- the research tool reports a robots access restriction
- **terms-restriction** -- a stated retrieval restriction was reported; the actual evidence is preserved
- **javascript-dependent** -- useful content requires page execution the available tool did not perform
- **login-required** -- a signed-in session is required
- **access-not-checked** -- no content/access check was performed; never call this robots-blocked

## Companion tools

For every useful map, tracker, database or completion tool supplied, recalled or found:

- Name and URL if verified (otherwise mark unknown/unverified)
- Apparent coverage, evidence for it, and uncertainty; unread coverage is not confirmed game data
- Reason not read, access-check result, policy evidence if available, and check date
- How a person could use it, best readable alternative, and wider-spoiler warning where relevant

- None verified as of 2026-12-19. One combined search ("Heart of the Machine Arcen Games interactive map collectible tracker") found no map or collectible tracker for this game. Game8 lists an "interactive map" only as a members feature of its own site (see the Game8 entry below); whether it covers this game is unverified. This is one search, not a full discovery.
- The game has no collectible set with fixed locations, so there is no location inventory to build.
- The game's own wiki is linked from the main menu (`MainMenu_Wiki` in `GameData/Configuration/0_Language/Lng_Common.xml`). The wiki at https://wiki.arcengames.com/index.php?title=Heart_of_the_Machine returned HTTP 403 (see the Arcen entry below).
- Kinship add-on (checked 2026-12-19): none found. Searches for a Kinship tracker, planner, map, save editor or save reader returned only unrelated anthropology and genealogy tools. Within this scope the add-on has no enumerable collectible with fixed locations; its countable sets are the 100 achievements, the 15 goals, the 8 stockable species and the 21 raccoon reports. The Game8 members-only map named above was not checked again.

## Entries

### Arcen Games forum and wiki
- Source: https://forums.arcengames.com/heart-of-the-machine/ and https://wiki.arcengames.com/index.php?title=Heart_of_the_Machine
- Block type: cloudflare for plain fetches (HTTP 403 on 2026-12-19); a local browser fetch later read the wiki's `HotM:` pages (see "Developer wiki pages" below). The forum is an archive with no board for this game (404 for the board address; the front page shows posts up to 2021 and a pointer to Discord). The wiki's main page `Heart_of_the_Machine` exists but is empty; the content sits under the `HotM:` prefix.
- Why it matters: likely the richest community source for mechanics.
- What was gained: the wiki pages listed below; nothing from the forum.
- Best alternative: the game's own data tables and in-game handbook, which every mechanics claim here cites.

### Reddit (r/HeartOfTheMachine)
- Source: https://www.reddit.com/r/HeartOfTheMachine/
- Block type: login-required (the reader tool returned unavailable for the search and subreddit listing; old.reddit.com showed a login page and reddit.com search showed a network-security block; not retried, not bypassed)
- Why it matters: player-reported tactics and corrections.
- What was gained: nothing.
- Best alternative: Steam discussion threads, including the developer FAQ.

### Game8 article and interactive map
- Source: https://game8.co/articles/games/heart-of-the-machine
- Block type: login-required (HTTP 200, but the saved page is a membership-benefits page; the members-only map was not bypassed)
- Apparent coverage: possibly an interactive map; location inventory incomplete.
- Best alternative: none read. A member could open it in a browser.

### Epic launch interview and two reviews
- Sources: https://store.epicgames.com/news/heart-of-the-machine-launch-interview-artificial-general-intelligence-4x-rpg, https://report.wand.com/reviews/heart-of-the-machine-review, https://tryhardguides.com/heart-of-the-machine-early-access-review/
- Block type: cloudflare (HTTP 403; not bypassed)
- Best alternative: the PC Gamer and Steam Deck HQ reviews and the Steam developer FAQ, which were read.

### Russian-language beginner guide
- Source: https://rutab.net/b/games/2026/03/07/serdce-mashiny-polnyy-gayd-dlya-nachinayuschih-po-igrovomu-processu-interfeysu-i-boyu.html
- Block type: javascript-dependent (HTTP 200 but an empty shell with no article text)
- Best alternative: none in Russian; searches in Chinese and German returned only English pages, which means nothing non-English was found, not that none exists.

### Pages saved or listed but not read in full
- The PC Gamer preview ("Crusader Kings for speculative sci-fi nerds"), the GamingOnLinux reader comments, and the Steam discussion boards beyond the three threads read.
- The gamepressure.com database page was read; it is a description page with no guide content.

### Video walkthroughs
- Source: YouTube walkthroughs such as "Your First 50 Turns".
- Block type: video-only (no video tool was used; nothing was transcribed). No Steam community guide was found in search.

### Kinship add-on -- game files not available
- Source: https://store.steampowered.com/app/4565610 and the public pages named in each Kinship claim's source line
- Block type: access-not-checked (the add-on is not installed on the build machine; `Expansions/` is empty)
- Why it matters: Kinship (released 2026-10-12) adds story, endings, enemy units and feats. Its names and numbers cannot be checked against the game's own files.
- What was gained: the add-on is covered from public sources and marked as add-on content in `sections/kinship.md` and its `kinship_*` files, `endings/kinship.md` and the Kinship entries of `achievements.md`. Kinship was researched from public sources and none of it was checked against Kinship's own game files.
- Independence: the store listing, the Steam posts, the developer wiki and the developer diary are all by the developer, and the press pages repeat the release text. No Kinship fact has two independent authors, only two publications, and no independent review or player guide of the add-on was found in English, German or Chinese searches.
- Base-install notes: a Kinship line that cites a file under `GameData/Configuration/` describes the base install's own note about the add-on (internal prefix `DLC1_`), not the add-on's content files. Names found only in those notes are marked as such, and `sections/kinship_conflicts.md` lists where they disagree with the public pages.
- Best alternative: press and editorial coverage and community pages, marked as add-on content.

### Kinship add-on -- how the pages were fetched
- The store listing was read through a local browser fetch. The developer wiki's add-on pages hide their spoiler text behind a click, so their raw wikitext was fetched with a plain command-line HTTP GET (browser user agent); so were the Steam announcements (through the Steam news API), the platform achievement list (twice, the second time for the recount), the press pages (Worthplaying, CoGConnected, RPGamer), the Japanese editorial page (GameWith) and the YouTube pages.
- The capture value on those claims is `web_fetch`, the template value for a generic HTTP GET of a page address. A plain request returns no verdict like the browser fetch does, so a challenge page could pass as content; each saved page was read and held the text the claims rest on.
- Video speech was not obtained: the caption address in each video page returned an empty body, so only titles and descriptions were read.

### Kinship add-on -- pages not read
- Reddit (r/HeartOfTheMachine): block type login-required and cloudflare. Every route was tried once on 2026-12-19: the reader tool returned unavailable, the browser fetch got a network-security block on search and a login page on the older site and its `.json` form, and the archive route refused the connection. Nothing from Reddit is used.
- Games Press (https://www.gamespress.com/heart-of-the-machine-kinship-dlc-out-now, its German copy and the release-date announcement): block type login-required; only the first paragraph is public. Not bypassed.
- Epic Games Store page (https://store.epicgames.com/p/heart-of-the-machine-kinship-b140e1): HTTP 403. The GOG page was not fetched; the Steam listing carries the same text.
- Japanese editorial gamer.ne.jp (https://www.gamer.ne.jp/news/202610130025/): block type cloudflare. Not bypassed.
- Steam discussion threads for the add-on: only the front page was saved; no thread was opened. The wiki redirects `HotM:DLC1 - Apex Protocol` and `HotM:DLC1 - Terminus Protocol` to a page that was not read. The listing's "View the manual" link was not followed.
- Four player videos about the add-on were found (titles and descriptions read, speech not): https://www.youtube.com/watch?v=ihWQWh6TIwg, https://www.youtube.com/watch?v=oUk05ERsMOg, https://www.youtube.com/watch?v=anRVSAH5T18 and https://www.youtube.com/watch?v=fkj_xtohcIs. The first two are the likeliest to show the spider mech and the Religion storyline in play.

### Kinship add-on -- not covered
- The giant spider mech's resource price and build time: no source gives one; the gates (an engineering skill requirement and an eligible single-cell military base) are covered.
- Each of the 41 new enemy units, 14 consumables, 21 equipment pieces and 41 feats: only the examples the developer names are recorded; no statistic was read from any public page.
- Where each animal species is stocked, and which genetics labs host them: the wiki says only "a genetics lab" [location inventory incomplete].
- Per-battle numbers at hard, extreme and misery: the wiki gives some for normal only.
- Any independent review or player guide of the add-on, and the add-on's Reddit threads, Steam discussion threads and Steam reviews.
- The wiki's add-on pages predate launch; later patches changed some numbers (see `sections/kinship_conflicts.md`), so a number taken only from the wiki should be read as pre-launch.

### Add-on content in the base-game data
- Two small places in the base-game tables mention the add-on: one equipment suggestion names an add-on unit, and one unlock-related table carries an add-on collection. Both are left to the add-on coverage and are not described in the base-game files. The base install also holds internal notes and flags that name Kinship (29 files under `GameData/Configuration/`); the add-on files cite the lines they used, and those notes are the developer's own comments, not the add-on's content.

### Achievement hidden flags and completion rates
- Source: the game's local `Achievements.xml` and https://steamcommunity.com/stats/2001070/achievements
- Result: the Steam stats page (read 2026-12-19) lists 385 achievements and marks none hidden, so every achievement is treated as visible. 285 are base-game entries and the other 100 belong to the add-on; all 385 are written in `achievements.md`, the add-on ones under the headings that begin "Kinship".
- For 11 add-on achievements the sources give only the platform's own text, so the trigger in the entry is inferred from it and the entry's notes say so.
- The local file carries no global completion percentage.
- Many achievement names are story spoilers even though Steam shows them openly, so each entry is gated by its own spoiler tier.

### Developer wiki pages (progression and unlocks)
- Read through a local browser fetch on 2026-12-19 (English): `HotM:The_Structure_Of_The_Chapters`, `HotM:Intelligence_Classes`, `HotM:Frequently_Asked_Questions`, `HotM:Game_Difficulty`, `HotM:Chapter_1`, `HotM:Units`, `HotM:Tree_Structure_Of_Chapter_Two` (marked outdated on the wiki itself), `HotM:Research` (defers to the in-game Machine Handbook) and `Special:AllPages` (page list only).
- Release-note pages, only their opening parts were read for claims: `HotM:Moving_To_Chapter_Two` (359,352 characters) and `HotM:Tiering_Up` (217,727) were saved only as far as the fetch tool's 200,000-character cap, so the last 159,352 and 17,727 characters are not saved; `HotM:The_Third_Tier` (162,608) was saved in full. The tail of the first two was not read, and the third's saved text has not been read through for claims.
- The third-party walkthrough page could not be saved again (connection refused on 2026-12-19).
- Listed on the wiki but not opened: `HotM:Machine_Handbook` and its translations (`/de`, `/es`, `/fr`, `/ja`, `/ko`, `/pt-br`, `/zh-hans`, `/zh-hant`), `HotM:How_To_Find_Major_Secrets`, `HotM:Background_Conflicts`, `HotM:Why_Is_Pre-Chapter-Two_So_Different?`, `HotM:Post_Kinship`, `HotM:The_Road_To_Kinship`, `HotM:Mechs`, `HotM:Vehicles`, `HotM:How_To_Improve_Engineering`, `HotM:Internal_Robotics`. The Machine Handbook translations are the most likely place for a non-English source.
- A third-party walkthrough site (pixelnitro.com) described mechanics that the game's tables do not contain and was discarded as unreliable.

### Reddit threads (progression)
- Not read: the thread "A flowchart of goals as of Update 8" (2025-02-24, by a community member), the pinned Key Resources post (links to a Hacking Guide, Beginner's Guide, Engineering Guide and Aggro/Alarms/Awareness guide) and the patch-note posts. [Reddit source unreachable -- canonical URL: https://www.reddit.com/r/HeartOfTheMachine/]
- Access check: the front page loaded through a local browser fetch (titles only); the search page was blocked by a network challenge; the thread pages were not opened and the older-site, `.json` and archive routes were not tried for the flowchart thread. All are on the list of pages to save by hand.

### Non-English sources and video
- Checked, nothing non-English was reached for the progression topics: one Japanese-language search found nothing on this game, and the wiki's Machine Handbook translations were listed but not opened. This is a gap, not proof that none exists.
- No video walkthrough was found for the progression topics, and no video segment was transcribed.

### Where the wiki and the game files disagree
- World War 4 is listed among the Tier 1 goals on the wiki's Game Difficulty page (last modified 2026-01-30, before the 1.0 release), while the goal table holds it as a Tier 2 goal that advances the chapter counter. The guide follows the table, the later and more specific source, and carries the contradiction label on that claim.
- The chapter counter also advances from the final-doom alternate events and when a second timeline exists; the wiki's chapter page states neither. These come from the game's code and tables only.
- The wiki's FAQ chapter rule ("Chapter N ends when you reach Intelligence Class N+2") has exceptions in the code: Chapter Two advances when the VR scene opens, Chapter Three on seeing the End of Time or having two timelines, and the step from the Prologue is the tower.

### How the unlock, project, structure, job and cohort tables were made
- These tables are a one-off extract from the game's data files and shipped code at version 2.010 (Steam build 27398239), read on 2026-12-19. The extract script was not kept, so the tables are not regenerated by a command; to check or refresh them, re-read the named files (each table's source line lists them) after a game update.
- Where no source states how something is granted, the row says `unlock: unknown` and names the gap (five unlock rows, each marked `unlock: unknown` in the `items/unlocks*.md` tables), instead of guessing from the name.
- The earlier draft's "ungated things" lists were not kept: most of the equipment, consumables, abilities and jobs they called ungated are granted by an unlock row. A job's own "hidden before an unlock" setting is an extra visibility lock; the normal lock is the unlock row.

### Progression content not covered
- Unit and equipment statistics (damage, armor, hit points): the tables carry them; this guide lists only how things unlock.
- Cohort attitude and standing thresholds, deal-level effects beyond the table columns, and per-event result detail (the logic is in game code that was not traced).
- The text of the Chapter One alternate-path decisions beyond what the project table shows; the Prologue branch rules (they live in game code that was not traced).
- Which victories show the banner that advances the counter to Chapter Five (the code loops up to Chapter Five; the call chain to the tier check was not traced).
- The save-file format and any save reader are not part of the progression tables.
- Intelligence Class 8 and above: only the Neural Expansion thresholds are given; the add-on rewards on Classes 8 and 9 are in `sections/kinship_storylines.md`.

## What is thin or not covered

- Single-source datamining: most of what the guide says about unlocks and research domains, territory control and city timelines and dooms rests on the game's data tables alone, with no outside source to cross-check. Families in the base-game overview (`mechanics.md` and the `items/` and `sections/` files that carry them): unlocks and research domains, territory control, and city timelines and dooms. Nothing outside the game's own files and shipped code supports these three, and most of the overview rests on those files alone.
- What a player on the default dials sees: the dials start at enemy 0 and puzzle 1, a line shows only when both dials cover it, and in this guide every claim's enemy tier equals its puzzle tier. So at the defaults only the spoiler-free facts (tier none) show, and the rest wait for the enemy dial to be raised, even though the game has almost no combat. Raising the enemy dial one step at a time is the way to see more; the puzzle dial alone changes nothing here.
- Hacking is thinly covered: the guide has about six sourced claims on it, and no puzzle walkthroughs are included.
- Per-achievement community strategy beyond the data file's own trigger text (video sources were unreachable).
- Equipment stat values, per-cohort standing mechanics, and the unlock chains the tables do not state (marked `unlock: unknown` or `[unlock-chain incomplete -- source unknown]` where relevant).
- Build recommendations from community consensus: no outside build guide was reached, so the builds in `items/builds.md` are derived from the tables.
- Controls and keybinding recommendations beyond the handbook entries; accessibility rebinds.
- How each NPC cohort's attitude is computed.

## Always-blocked categories

- Anything that depends on a player's own save or profile (current chapter, resources, standing) cannot come from research; the guide records only what the game defines.
- Procedurally generated city content differs per profile; this guide covers the fixed rules and the handcrafted content, not any one run's layout.
