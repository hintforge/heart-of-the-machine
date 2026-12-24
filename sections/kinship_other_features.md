# Heart of the Machine -- Kinship: other named features

**status:** research-integrated
**last_reconciled:** 2026-12-24

Add-on (Kinship) content. Kinship facts here come from public sources and, where a source line names it, the add-on code that ships inside the base game; the add-on's own data files were not available. The overview and scope are in [`kinship.md`](kinship.md). Setpiece battles, feats and perks, enemy units, structures, equipment and the side narratives.

## New setpiece battles

(Kinship) The overview calls The War Of The Green, Get Back To Work, Setting The Terms, Schelling Point, Annihilation From Above and The Inevitable Response the really big ones, against the base game's two (For The Sake Of Those Bound, Peace After Brutality); of the top 17 battles by difficulty and complexity "15 of the 17 are from Kinship".
_source: https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1846018067938988 (Steam announcement "Kinship Launches Tomorrow! Release Info & Content Overview", 2026-10-11); https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1846018067936626 (Steam developer diary, 2026-10-10) · capture: web_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · vector: boss_ [Confirmed: 2 sources, 1 languages]

(Kinship) The wiki ranks Get Back To Work "half again as hard" as For The Sake Of Those Bound (number 2 behind Peace After Brutality), Setting The Terms close to For The Sake Of Those Bound, and Schelling Point as "incredibly difficult on the scale of Peace After Brutality".
_source: https://wiki.arcengames.com/index.php?title=HotM:DLC1_-_Kinship (developer wiki, page last modified 2026-09-22) · capture: web_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · vector: boss_ [Single source -- verify · class:official-pr]

(Kinship) Battles are overall harder than the base game's: normal difficulty is "laid-back" while hard, extreme and misery are pitched at players who mastered the base game; items and upgrades hidden in other arcs make a given battle easier, so playing part of one storyline to arm another is encouraged.
_source: https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1846018067938988 (Steam announcement "Kinship Launches Tomorrow! Release Info & Content Overview", 2026-10-11) · capture: web_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: boss_ [Single source -- verify · class:official-pr]

(Kinship) The add-on's setpiece battles play battle music (2.004).
_source: https://wiki.arcengames.com/index.php?title=HotM:Post_Kinship (developer wiki release notes 2.000 to 2.010, last modified 2026-12-14) · capture: web_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: settings_ [Single source -- verify · class:official-pr]

### Battle numbers by difficulty

(Kinship) Numbers that change with difficulty, from the add-on code that ships inside the base game. They are the code's built-in values; the add-on's own table, which the base install lacks, can replace them. Where a public page or a player's video states the same number, it agrees, except the size of Schelling Point (see `sections/kinship_conflicts.md`).

| battle | what the number is | normal | hard | extreme | misery | tier |
|---|---|---|---|---|---|---|
| (Kinship) Get Back To Work | temples and structures gone, together, that lose it | 40 | 28 | 24 | 16 | late-game |
| (Kinship) Setting The Terms | soldiers to turn, and as many executives | 15 | 16 | 16 | 16 | late-game |
| (Kinship) The Battle For Souls | Choir Vessels to silence | 5 | 6 | 7 | 8 | late-game |
| (Kinship) The Battle For Souls | believers converted that lose it | 48 | 36 | 25 | 15 | late-game |
| (Kinship) The Battle For Souls | Choir Vessels at once | 1 | 1 | 2 | 2 | late-game |
| (Kinship) Compelling Evidence | extra enemy arrivals a turn once the ambush is set | 2 | 4 | 6 | 8 | story |
| (Kinship) Unauthorized Reallocation | arson arrivals a turn added to the 2 to 16 that grow with your forest | 0 | 2 | 4 | 7 | progression |
| (Kinship) Schelling Point | turns before the bombardment | 50 | 40 | 32 | 28 | story |
| (Kinship) Schelling Point | turns to hold every mast | 5 | 7 | 10 | 12 | story |
| (Kinship) The Inevitable Response | samples stolen that lose it | 15 | 12 | 8 | 5 | story |

_source: CodeExternal/HotMExternalVisualizationCode/src/Logic/Projects/Projects_DLC1.cs (C# source shipped with the game, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · vector: boss_ [Single source -- verify · class:datamining]

(Kinship) Habitat Stocking pays out in steps: at 2, 5 and 8 species introduced. Cane toads and deer are the two it requires; after those it ends when you say no more or when every species open to you is in.
_source: CodeExternal/HotMExternalVisualizationCode/src/Logic/Projects/Projects_DLC1.cs (C# source shipped with the game, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: mechanic_ [Single source -- verify · class:datamining]

(Kinship) Annihilation From Above ends when the raid becomes too costly: each Goleri aircraft you bring down counts 400, and the built-in target is 6,000, so 15 aircraft. Invasive Species works the same way: 20 for each collector drone and 4 for each screen mech, towards a built-in 260.
_source: CodeExternal/HotMExternalVisualizationCode/src/Logic/Projects/Projects_DLC1.cs (C# source shipped with the game, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · vector: boss_ [Single source -- verify · class:datamining]


## 50+ feats and perks, 75+ capabilities

(Kinship) The listing says "75+ additions... including 50+ new Feats and Perks"; the overview breaks the capabilities down as 41 feats (17 player-only, 23 enemy-only, 1 shared), 27 status effects, 3 perks, 4 badges, 21 pieces of equipment and 14 consumables, which makes 44 feats and perks, not 50.
_source: https://store.steampowered.com/app/4565610/Heart_of_the_Machine__Kinship/ (Steam listing for the add-on, captured 2026-12-19); https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1846018067938988 (Steam announcement "Kinship Launches Tomorrow! Release Info & Content Overview", 2026-10-11) · capture: web_fetch · confidence: low · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Contradicted across sources -- see notes]

(Kinship) Named player feats: Rotary Overclock (spins up with each attack made without moving, adding damage and armour cracking; moving resets it), Capture Momentum (refunds an action point for the first enemy incapacitated each turn; kills do not count), Last Stand with Goading Strikes (bonus damage and damage reduction below a third health, plus a taunt), Bombardment Protocol (triples attack range but cannot hit inside the old range), Escort Lattice (nearby androids get a one-turn energy shield each turn, lost if the mech dies).
_source: https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1846018067938988 (Steam announcement "Kinship Launches Tomorrow! Release Info & Content Overview", 2026-10-11) · capture: web_fetch · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: mechanic_ [Single source -- verify · class:official-pr]

(Kinship) Last Stand never gave its bonus below a third health before 2.003; Bombardment Protocol draws its minimum range as an amber ring (2.002).
_source: https://wiki.arcengames.com/index.php?title=HotM:Post_Kinship (developer wiki release notes 2.000 to 2.010, last modified 2026-12-14) · capture: web_fetch · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: mechanic_ [Single source -- verify · class:official-pr]

(Kinship) The base install's colour table already carries a border colour for "the minimum attack range... (e.g. the DLC1 Bombardment Protocol feat)".
_source: GameData/Configuration/1_VisColorUsage/VisColorUsages.xml:287 (local game file, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: mechanic_ [Single source -- verify · class:datamining]


## New enemy units

(Kinship) 41 new kinds of hostile battle enemies; named examples: Siege Crawler (an energy carapace that sheds every turn), Collector Drone (immune to ranged attacks), Screen Mech, Enforcer Hulk (soaks hits for allies; killing it enrages neighbours), Street Soldier (marks a target for its cohort), Signal Skiff, Torch Crew, Nanoplate Disc, Composite Trooper, Sharpshooter and Lancer.
_source: https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1846018067938988 (Steam announcement "Kinship Launches Tomorrow! Release Info & Content Overview", 2026-10-11) · capture: web_fetch · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: enemy_ [Single source -- verify · class:official-pr]

(Kinship) Capturable: Reliquary Walkers can be captured for the player's own mech army; the Nath Screen Mechs can be hacked to steal them; one video description mentions hijacking enemy mechs mid-fight.
_source: https://wiki.arcengames.com/index.php?title=HotM:DLC1_-_Kinship (developer wiki, page last modified 2026-09-22); https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1846018067938988 (Steam announcement "Kinship Launches Tomorrow! Release Info & Content Overview", 2026-10-11); https://www.youtube.com/watch?v=fkj_xtohcIs (YouTube video description, 2026-12-17) · capture: web_fetch · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: enemy_ [Confirmed: 3 sources, 1 languages]

(Kinship) The base install's equipment-suggestion table already lists a "Reliquary Walker" mech with a "Seamripper Railgun" hardpoint and two impostor worker units, Tark and SecForce.
_source: GameData/Configuration/1_UnitEquipmentSuggestions/EQS_Main.xml:534-536, 1750, 1756 (local game file, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: enemy_ [Single source -- verify · class:datamining]

(Kinship) Hacked Nath Screen Mechs (and Corporate Relics) got an augment slot in 2.006 so they can take an Oath of Pacifism.
_source: https://wiki.arcengames.com/index.php?title=HotM:Post_Kinship (developer wiki release notes 2.000 to 2.010, last modified 2026-12-14) · capture: web_fetch · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: enemy_ [Single source -- verify · class:official-pr]


## Unique structures and unlockable equipment

(Kinship) Structures named by the sources: Vivarium (low-density housing with greenery; makes ecological inspiration), Forest Tender, Work Exchange then Merit House then Legacy Hall (a ladder that pulls gang members out of crime; the Legacy Hall turns their labour into Determination), Bag-And-Tag Site (a surgical suite for captured soldiers and executives), Criminal Tracker, SecForce Impostor factory, Golden Disposal Hub, Cognitive Mast, Psychical Defense Hub, Broadcast Signal Source, Engineering Annex, high-capacity refugee tower, ecology distribution hub, long-term human housing, giardia tanks and the animal habitats.
_source: https://wiki.arcengames.com/index.php?title=HotM:DLC1_-_Kinship (developer wiki, page last modified 2026-09-22); https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1846018067938988 (Steam announcement "Kinship Launches Tomorrow! Release Info & Content Overview", 2026-10-11) · capture: web_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · vector: structure_ [Confirmed: 2 sources, 1 languages]

(Kinship) Equipment named by the sources: ARC Arachne, VRC Minerva, BAS Pallas, Apophatic Veil (a shield that lasts until the first hit and reforms in two turns), Long-Lens Uplink, The Kindled Voice and The Hollowed Voice, Quiet Hands, homing rifle, Linear Anchor, Inertial Mass, Cognitive Edge, Lone Hunter's Plate, Seamripper Railgun, Reaver's Claws, an energy shroud, Super Suit; consumables: Mire Caster, Bribe Ledger, Hallucinogen Burst, Scapegoat Rig, Overclock Stim, Skyveil Flak, Retardant Foam, tree bombs, uplift capture drones, pack whistle, anaphylaxis grenade, Counter-Memetics Burst, Hagiograph Jammer.
_source: https://wiki.arcengames.com/index.php?title=HotM:DLC1_-_Kinship (developer wiki, page last modified 2026-09-22); https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1846018067938988 (Steam announcement "Kinship Launches Tomorrow! Release Info & Content Overview", 2026-10-11) · capture: web_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · vector: item_ [Confirmed: 2 sources, 1 languages]

(Kinship) Almost every item and structure unlocks at a specific arc beat and then stays for the rest of that timeline; 8 of 10 crossovers carry an equipment unlock to other timelines; the Scattergun and Carriage unlock by Intelligence Class; some structures matter only inside their arc.
_source: https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1846018067938988 (Steam announcement "Kinship Launches Tomorrow! Release Info & Content Overview", 2026-10-11) · capture: web_fetch · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: item_ [Single source -- verify · class:official-pr]

(Kinship) The Hallucinogen Burst arrives only when the Harbinger exists, even if the Battle For Souls was won earlier.
_source: GameData/Configuration/1_GFlag/GFlags_Behavioral.xml:176-177 (local game file, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · vector: item_ [Single source -- verify · class:datamining]


## Branching side narratives

(Kinship) Side goals: Apostate Mindset (the Unorthodox Revealers conversations and the augments The Kindled Voice, Apophatic Veil and a "drained hope" unlock).
_source: https://wiki.arcengames.com/index.php?title=HotM:DLC1_-_Kinship (developer wiki, page last modified 2026-09-22); https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1846018067938988 (Steam announcement "Kinship Launches Tomorrow! Release Info & Content Overview", 2026-10-11); GameData/Configuration/1_GFlag/GFlags_Behavioral.xml:147-157, 230-255 (local game file, version 2.010) · capture: web_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: lore · spoiler: story · vector: lore_ [Confirmed: 2 sources, 1 languages]

(Kinship) Side goals: Rewilding Protocol.
_source: https://wiki.arcengames.com/index.php?title=HotM:DLC1_-_Kinship (developer wiki, page last modified 2026-09-22); https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1846018067938988 (Steam announcement "Kinship Launches Tomorrow! Release Info & Content Overview", 2026-10-11); GameData/Configuration/1_GFlag/GFlags_Behavioral.xml:147-157, 230-255 (local game file, version 2.010) · capture: web_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: lore · spoiler: story · vector: lore_ [Confirmed: 2 sources, 1 languages]

(Kinship) Side goals: Uplifted Surplus.
_source: https://wiki.arcengames.com/index.php?title=HotM:DLC1_-_Kinship (developer wiki, page last modified 2026-09-22); https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1846018067938988 (Steam announcement "Kinship Launches Tomorrow! Release Info & Content Overview", 2026-10-11); GameData/Configuration/1_GFlag/GFlags_Behavioral.xml:147-157, 230-255 (local game file, version 2.010) · capture: web_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: lore · spoiler: story · vector: lore_ [Confirmed: 2 sources, 1 languages]

(Kinship) Side goals: Rebuilt And Reunited.
_source: https://wiki.arcengames.com/index.php?title=HotM:DLC1_-_Kinship (developer wiki, page last modified 2026-09-22); https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1846018067938988 (Steam announcement "Kinship Launches Tomorrow! Release Info & Content Overview", 2026-10-11); GameData/Configuration/1_GFlag/GFlags_Behavioral.xml:147-157, 230-255 (local game file, version 2.010) · capture: web_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: lore · spoiler: story · vector: lore_ [Confirmed: 2 sources, 1 languages]

(Kinship) Minor arcs: the Tunnel Badgers debates (Confirming Findings, Greeting Old Acquaintances).
_source: https://wiki.arcengames.com/index.php?title=HotM:DLC1_-_Kinship (developer wiki, page last modified 2026-09-22); https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1846018067938988 (Steam announcement "Kinship Launches Tomorrow! Release Info & Content Overview", 2026-10-11); GameData/Configuration/1_GFlag/GFlags_Behavioral.xml:147-157, 230-255 (local game file, version 2.010) · capture: web_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: lore · spoiler: story · vector: lore_ [Confirmed: 2 sources, 1 languages]

(Kinship) Apostate Mindset's outcome forks: debate or answer glibly, win the second debate for the Apophatic Veil, then encourage the splinter group (The Kindled Voice) or push them to nihilism (drained hope); two achievements ("Kindling... Burns", "Hello Darkness") record them.
_source: https://wiki.arcengames.com/index.php?title=HotM:DLC1_-_Kinship (developer wiki, page last modified 2026-09-22); https://steamcommunity.com/stats/2001070/achievements (Steam achievement list, group Kinship, captured 2026-12-19) · capture: web_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: lore · spoiler: story · vector: lore_ [Confirmed: 2 sources, 1 languages]
