# Heart of the Machine -- City timelines and meta chapters

**status:** research-integrated
**last_reconciled:** 2026-12-20

Start types, goals, doom clocks and crossovers for a city timeline, and the meta chapters and meta resources above them. Local source: the timeline, goal, doom, crossover and meta tables.

## City timelines: start types, goals, dooms and crossovers

Five start types exist (Fresh Profile as hidden default, Normal, Replay Prologue, Go All The Way Back, Go Back To Chapter 1). The three replay types block later-chapter unlocks and crossovers until Chapter Two is re-reached.
_source: GameData/Configuration/1_CityTimelineStartType/CityTimelineStartTypes.xml (local game files, version 2.010); CodeExternal/HotMExternalVisualizationCode/src/Logic/TimelineStarts/TimelineStarts_Basic.cs (C# source shipped with the game, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: mechanic_ [Single source -- verify · class:datamining]

28 goals with 121 paths: Tier 1 (14), Tier 2 (3, plus the Interstellar Incident side goal marked tier 2), Tier 3 (2) and side goals. Each goal has a main path and variants (No Murders, Hard Mode, Extreme Mode, Misery Mode and goal-specific ones). Main paths pay 50 Aetagest; the extra paths pay Daring 1, 2, 3, 9 or 15 and Misery 1.
_source: GameData/Configuration/1_TimelineGoal/TimelineGoals_L2.xml, GameData/Configuration/1_TimelineGoal/TimelineGoals_L1.xml, GameData/Configuration/1_TimelineGoal/TimelineGoals_L3.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: mechanic_ [Single source -- verify · class:datamining]

Goals are advanced by contemplation events that carry `primary_path_for_goals`, `one_path_to_goals`, `can_alter_goals` or `ends_goals`; most of those events need minimum chapter 2.
_source: GameData/Configuration/1_NPCEvent/Contemplation_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: mechanic_ [Single source -- verify · class:datamining]

Two doom sets in the base game: Vorsiber's Wrath (10 events, turns 100 to 1000) and International Scrutiny (10 events, irregular turns 10 to 545). The final doom is not a game over; the timeline continues as a post-apocalypse.
_source: GameData/Configuration/1_CityTimelineDoomType/CityTimelineDoomTypes.xml (local game files, version 2.010); CodeExternal/HotMExternalVisualizationCode/src/Logic/Dooms/VorsiberWrathHelper.cs (C# source shipped with the game, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: mechanic_ [Single source -- verify · class:datamining]

(Kinship) The add-on adds a third doom set; see `kinship_doom_set.md`.
_source: https://store.steampowered.com/app/4565610/Heart_of_the_Machine__Kinship/ (Steam listing for the add-on, captured 2026-12-19) · capture: web_fetch · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: mechanic_ [Single source -- verify · class:official-pr]

The wiki states that dooms begin from Chapter Two every 100 turns and that Hard and Extreme shorten the clock (500 and 300 turns), which matches the table.
_source: GameData/Configuration/1_CityTimelineDoomType/CityTimelineDoomTypes.xml (local game files, version 2.010); https://wiki.arcengames.com/index.php?title=HotM:Game_Difficulty (Arcen developer wiki, Game Difficulty page last modified 2026-01-30 (before the 1.0 release of 2026-03-06), captured 2026-12-19) · capture: web_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: mechanic_ [Confirmed: 2 sources, 1 languages]

Crossovers (34 rows, 7 in the base file and 27 in the Chapter Two file): a good crossover is sent from one timeline to another and grants an unlock; a harmful one sets a city flag in the receiving timeline. They are only processed from effective Chapter Three.
_source: GameData/Configuration/1_CityTimelineCrossover/CityTimelineCrossovers.xml, GameData/Configuration/1_CityTimelineCrossover/CityTimelineCrossovers_Ch2.xml (local game files, version 2.010); CodeMain/HotMCore/src/Logic/Sim/SimMetagame.cs (C# source shipped with the game, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: mechanic_ [Single source -- verify · class:datamining]

### Goal table

| goal (id) | goal tier | main paths | other paths | rewards (main path) | events that start or route it | tier |
|---|---|---|---|---|---|---|
| Nexus Of Torment Vessels (`NexusOfTormentVessels`) | 1 | Primary Goal | No Murders | 50 Aetagest | ends goals: 1 events; primary path for goals: 1 events | progression |
| Willing Rejection Of Reality (`WillingRejectionOfReality`) | 1 | Primary Goal | No Nicotine, No Murders | 50 Aetagest | can alter goals: 4 events; ends goals: 1 events; primary path for goals: 1 events | progression |
| Uplifted Minority (`UpliftedMinority`) | 1 | Unexpected Guests | Dogs, Cats | 50 Aetagest | can alter goals: 1 events; primary path for goals: 3 events | progression |
| Budding Cybercrat (`BuddingCybercrat`) | 1 | Ephemeral Haven | No Murders | 50 Aetagest | ends goals: 2 events; primary path for goals: 3 events | progression |
| Altered Growth (`AlteredGrowth`) | 1 | Homo Grandien, Homo Obscurus | No Murders | 50 Aetagest | primary path for goals: 1 events | progression |
| Post-Apocalyptic Titan (`PostApocalypticTitan`) | 1 (blocked before final doom) | Primary Goal | No Murders | 200 Aetagest, 8 Daring | primary path for goals: 4 events | late-game |
| Lower Level Of Survival (`LowerLevelOfSurvival`) | 1 | Burrower | No Murders, No Kills | 5 Daring | primary path for goals: 2 events | late-game |
| Bionic Dues (`BionicDues`) | 1 | War Cult | Cult Of Danver, Extra Sprinkles, No Murders | 50 Aetagest | primary path for goals: 2 events | progression |
| Is It Justice? (`IsItJustice`) | 1 | Stopped The Kids, Aided The Kids | - | 50 Aetagest | can alter goals: 2 events; ends goals: 3 events; one path to goals: 4 events; primary path for goals: 7 events | progression |
| Escape The City (`EscapeTheCity`) | 1 | At Least One Mimic Escaped | No Murders | 25 Aetagest | ends goals: 1 events; primary path for goals: 6 events | progression |
| Endless War Raptors (`EndlessWarRaptors`) | 1 | Over 4000 | - | 100 Aetagest | ends goals: 1 events; primary path for goals: 10 events | story |
| The Great And Terrible Protector (`TheGreatAndTerribleProtector`) | 1 | 1 Million Saved From The Slums | Without Nervous Breakdown, Without Deaths From Exposure, No Murders | 25 Aetagest | ends goals: 1 events; one path to goals: 2 events; primary path for goals: 1 events | story |
| Bionic Secret (`BionicSecret`) | 1 | Rebel Alliance, Toys For The Elite | No Murders | 50 Aetagest | primary path for goals: 2 events | story |
| Advocate Encounter (`AdvocateEncounter`) | 1 | Earned Some Respect, Earned New Mortal Enemies | - | 25 Aetagest | primary path for goals: 2 events | progression |
| World War 4 (`WorldWar4`) | 2 | Averted The Apocalypse | - | 12 Daring | ends goals: 2 events; primary path for goals: 9 events | late-game |
| For The Sake Of Those Bound (`ForTheSakeOfThoseBound`) | 2 | For Liquid Metal's Sake, Tricked The Kids | No Murders, 25+ Gruel Shipments Injected | 12 Daring | can alter goals: 2 events; ends goals: 2 events; primary path for goals: 7 events | late-game |
| Civil Spycraft (`CivilSpycraft`) | 2 | Use Espia Telecom As Your Puppet, Use Vericorp As Your Puppet | Let Your Puppets Keep Their Jobs, Experience An Unwanted Obsession | 12 Daring | ends goals: 2 events; primary path for goals: 9 events | late-game |
| Peace After Brutality (`PeaceAfterBrutality`) | 3 | The Vorsiber Problem, Throne Of Dust (ending PAB) | - | 15 Daring | primary path for goals: 1 events | story |
| Cybercratic Ambitions (`CybercraticAmbitions`) | 3 | Nástrǫnd, Tartarus, Fólkvangr, Stellar Backwash (ending CCA) | No Murders, No Kills | 15 Daring | can alter goals: 10 events; ends goals: 2 events; primary path for goals: 17 events | story |
| Slice Of Inferno (`SliceOfInferno`) | side | Via Reactor Tampering, Two In One Timeline | - | 1 Daring, 50 Aetagest | none flagged in event rows | progression |
| Military Invasion (`MilitaryInvasion`) | side | Invasion By UIH, Invasion By Dagekon | - | 1 Daring | ends goals: 1 events; primary path for goals: 6 events | progression |
| Collapse A Criminal Syndicate (`CollapseACriminalSyndicate`) | side | Betray Exotic Importers | - | 2 Daring | one path to goals: 1 events; primary path for goals: 1 events | progression |
| Collapse A Federated Corporation (`CollapseAFederatedCorporation`) | side | Frame Atca Retail, Disgrace Falsom Detention | - | 2 Daring | one path to goals: 1 events; primary path for goals: 3 events | progression |
| Cause A Civil War (`CauseACivilWar`) | side | Everyone's A Billionaire | - | 3 Daring, 100 Aetagest | one path to goals: 1 events; primary path for goals: 3 events | progression |
| Dark Underbelly (`DarkUnderbelly`) | side | The Executive Tomb | - | 2 Daring | can alter goals: 1 events; primary path for goals: 2 events | progression |
| End A Civil War (`EndACivilWar`) | side | Asked Vorsiber For Help, Taunted Vorsiber Into Fixing It, Solved It On Your Own | - | 3 Daring | none flagged in event rows | progression |
| Pressuring The City (`PressuringTheCity`) | side | 10+, 20+, 30+ | - | 2 Daring, 50 Aetagest | none flagged in event rows | progression |
| Interstellar Incident (`InterstellarIncident`) | 2 | Spaceport Bombed, Tricked Again | - | 12 Daring, 100 Aetagest | none flagged in event rows | late-game |

_source: GameData/Configuration/1_TimelineGoal/TimelineGoals_L2.xml, GameData/Configuration/1_TimelineGoal/TimelineGoals_L1.xml, GameData/Configuration/1_TimelineGoal/TimelineGoals_L3.xml, GameData/Configuration/1_TimelineGoal/TimelineGoals_Side.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story_ [Single source -- verify · class:datamining]

### Doom table

| doom set | step | doom | normal turn | Hard subtraction | Extreme subtraction | alternate resolutions (prevent) | tier |
|---|---|---|---|---|---|---|---|
| Vorsiber's Wrath | 1 | Deaths In The Black Market | 100 | 50 | 70 | Crackdown On The Black Market | progression |
| Vorsiber's Wrath | 2 | Famine | 200 | 100 | 140 | Prevented Famine | progression |
| Vorsiber's Wrath | 3 | Prisoner Drive | 300 | 150 | 210 | Scared Away Prison Mechs; No Prisons To Fill; No Prisons To Fill; Distracted The Prison Companies | progression |
| Vorsiber's Wrath | 4 | Religious Schism | 400 | 200 | 280 | Religious Differences Set Aside | progression |
| Vorsiber's Wrath | 5 | Space Nation Invasion | 500 | 250 | 350 | Space Nations Redirected | late-game |
| Vorsiber's Wrath | 6 | Vorsiber Assassinations | 600 | 300 | 420 | Assassinations Averted | late-game |
| Vorsiber's Wrath | 7 | Vehicular Cyberattack | 700 | 350 | 490 | none listed | late-game |
| Vorsiber's Wrath | 8 | Cultist Sabotage | 800 | 400 | 560 | Cultists Turned Inward | late-game |
| Vorsiber's Wrath | 9 | Religious Sites Eliminated | 900 | 450 | 630 | Deep Calm | late-game |
| Vorsiber's Wrath | 10 | Nuclear Delivery | 1000 | 500 | 700 | It's Over; The Agreement | late-game |
| International Scrutiny | 1 | Wave Of Spies | 10 | 5 | 6 | none listed | late-game |
| International Scrutiny | 2 | City Center Bombing Campaign | 140 | 56 | 84 | Bombing Campaign Redirected | late-game |
| International Scrutiny | 3 | Firewall Probes | 190 | 76 | 114 | Firewall Probes Redirected | late-game |
| International Scrutiny | 4 | Mech Invasion | 240 | 96 | 144 | Mech Invasion Canceled; Get It Off Me!! | late-game |
| International Scrutiny | 5 | Infrastructure Strikes | 320 | 128 | 192 | Infrastructure Strikes Redirected | late-game |
| International Scrutiny | 6 | Android Erasure | 368 | 147 | 221 | none listed | late-game |
| International Scrutiny | 7 | Black Market Opportunists | 435 | 174 | 261 | none listed | late-game |
| International Scrutiny | 8 | Deaths In The Black Market | 510 | 204 | 306 | Crackdown On The Black Market | late-game |
| International Scrutiny | 9 | Joint Invasion | 515 | 206 | 309 | none listed | late-game |
| International Scrutiny | 10 | Nuclear Delivery | 545 | 218 | 327 | It's Over; The Agreement | late-game |

_source: GameData/Configuration/1_CityTimelineDoomType/CityTimelineDoomTypes.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game_ [Single source -- verify · class:datamining]

### Crossover table

| crossover (id) | effect on the receiving timeline | unlock(s) granted | how it is sent | tier |
|---|---|---|---|---|
| Apiary (`Apiary`) | beneficial | Beekeeping | event "Exalters" (min chapter 0) | progression |
| Keanu (`Keanu`) | beneficial | Fast Fist | event "Fast Fist" (min chapter 0) | progression |
| Weaponized Spiders (`WeaponizedSpiders`) | beneficial | Deep Phobia | event "Spiders Again" (min chapter 0) | progression |
| Weaponized Bees (`WeaponizedBees`) | beneficial | Modified Organism | event "Exalters" (min chapter 0) | progression |
| Wild Zinnia (`WildZinnia`) | beneficial | Flowers For Robots | event "An Unexpected Gift" (min chapter 0) | progression |
| Intimidating Grenades (`IntimidatingGrenades`) | beneficial | Fragmented Mission, Sound And Fury | event "An Unexpected Gift" (min chapter 0) | progression |
| Relumine (`Relumine`) | beneficial | Relighter | event "Crime In Your Housing" (min chapter 0); event "Thoughts About Crime" (min chapter 0) | progression |
| Bridge With LAKE (`BridgeWithLAKE`) | beneficial; sets city flag CrossoverBridgeWithLAKE | none (flag or effect only) | no table row sends it (gap: may be sent from game code) | progression |
| Homo Grandien (`HomoGrandien`) | beneficial; sets city flag CrossoverWithHomoGrandien | none (flag or effect only) | project "Homo Grandien" outcome Sole | progression |
| Homo Obscurus (`HomoObscurus`) | beneficial; sets city flag CrossoverWithHomoObscurus | none (flag or effect only) | project "Homo Obscurus" outcome Sole | progression |
| Carver (`Carver`) | beneficial | Nightmare Fuel | project "Searching For Friends" outcome street_sense_item | late-game |
| Exator (`Exator`) | beneficial | Ironic Blade | project "Searching For Friends" outcome street_sense_item | late-game |
| Harbinger (`Harbinger`) | beneficial | Terror Tactics | project "Searching For Friends" outcome street_sense_item | late-game |
| Animate Office Equipment (`AnimateOfficeEquipment`) | beneficial | Necromancer | event "Time To See About Those Printers" (min chapter 2) | progression |
| Fresh Identity (`FreshIdentity`) | beneficial | Crime Scene Cleaner | project "Solve The Identity Problem" outcome Sole | progression |
| Officer Codex (`OfficerCodex`) | beneficial | Officer Codex | no table row sends it (gap: may be sent from game code) | progression |
| Purple Murnong (`PurpleMurnong`) | beneficial | What Once Was Yellow | project "Vitamin Water For Nomads" outcome Sole | progression |
| Statistical Inference (`StatisticalInference`) | beneficial | Statistical Inference | event "Quantum Statistics" (min chapter 2) | progression |
| Liquid Metal Woodsman (`LiquidMetalWoodsman`) | harmful; sets city flag LiquidMetalWoodsman | none (flag or effect only) | no table row sends it (gap: may be sent from game code) | progression |
| Experimental Monsters Are Loose (`ExperimentalMonstersAreLoose`) | harmful | They're Made Of Meat | no table row sends it (gap: may be sent from game code) | progression |
| War Raptors Are Loose (`WarRaptorsAreLoose`) | harmful; sets city flag WarRaptorsAreLooseFromOtherTimeline | none (flag or effect only) | no table row sends it (gap: may be sent from game code) | progression |
| A Vague Sense That Heron Exists (`AVagueSenseThatHeronExists`) | beneficial; sets city flag AVagueSenseThatHeronExists | none (flag or effect only) | event "Call Me Heron" (min chapter 0); event "You Already Know Me By Name?" (min chapter 0) | progression |
| World War 4 (`WorldWar4`) | harmful | none (flag or effect only) | no table row sends it (gap: may be sent from game code) | late-game |
| Sapient Cats (`SapientCats`) | harmful; sets city flag SapientCatsFromOtherTimeline | none (flag or effect only) | no table row sends it (gap: may be sent from game code) | progression |
| Sapient Dogs (`SapientDogs`) | harmful; sets city flag SapientDogsFromOtherTimeline | none (flag or effect only) | no table row sends it (gap: may be sent from game code) | progression |
| Post-Apocalypse (`PostApocalypse`) | harmful; sets city flag IsAdjacentToAnyPostApocalypse | none (flag or effect only) | no table row sends it (gap: may be sent from game code) | late-game |
| The Inoculation Air Battle (`TheInoculationAirBattle`) | beneficial | Overclocked Railgun, Slag Grenade, Overtuned Railgun | project "Covert Inoculation" outcome Sole | progression |
| Liquid Metal Prison-Breacher (`LiquidMetalPrisonBreacher`) | beneficial | Laced Metals | event "Mission Report" (min chapter 0) | progression |
| Predator Prison-Breacher (`PredatorPrisonBreacher`) | beneficial | Decoy Shot | event "Please Form An Orderly Queue!" (min chapter 0) | progression |
| Sledge Prison-Breacher (`SledgePrisonBreacher`) | beneficial | Spread The Love | event "Sledge Stands Triumphant" (min chapter 0) | progression |
| Fungal Affinity (`FungalAffinity`) | beneficial, hidden | none (flag or effect only) | no table row sends it (gap: may be sent from game code) | late-game |
| Tricked By Sedgesinax (`TrickedBySedgesinax`) | harmful, hidden | none (flag or effect only) | no table row sends it (gap: may be sent from game code) | story |
| Said Too Much To A Robot Dog (`SaidTooMuchToARobotDog`) | beneficial, hidden | none (flag or effect only) | event "Calgartek Agent In The Black Market" (min chapter 2) | late-game |
| Knowledge Of Wastelander Treason (`KnowledgeOfWastelanderTreason`) | harmful, hidden; sets city flag KnowledgeOfWastelanderTreason | none (flag or effect only) | event "They Look Relieved" (min chapter 0) | late-game |

_source: GameData/Configuration/1_CityTimelineCrossover/CityTimelineCrossovers.xml, GameData/Configuration/1_CityTimelineCrossover/CityTimelineCrossovers_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game_ [Single source -- verify · class:datamining]

## Meta chapters and meta resources

Six `MetaChapter` rows (ids 0 to 5): Prologue; Chapter One "Tactics"; Chapter Two "Strategy"; Chapter Three "Freedom"; Chapter Four "Knowledge"; Chapter Five "Postgame".
_source: GameData/Configuration/1_MetaChapter/MetaChapters.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Single source -- verify · class:datamining]

Three meta resources: Aetagest (at least 100 is needed to call a new timeline in the End of Time; earned at goal states), Daring (extra-challenging goal paths; shared across timelines; spent in the virtual-world Daring Shop), Misery (Misery Mode goals; lets older timelines be deleted).
_source: GameData/Configuration/DaringPurchase/DaringPurchases.xml, GameData/Configuration/1_MetaResourceType/MetaResourceTypes.xml (local game files, version 2.010); https://wiki.arcengames.com/index.php?title=HotM:The_Structure_Of_The_Chapters (Arcen developer wiki, page last modified 2026-01-30 (before the 1.0 release of 2026-03-06), captured 2026-12-19) · capture: web_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: mechanic_ [Confirmed: 2 sources, 1 languages]

Some Daring Shop purchases become free on Ziggurats; Ziggurats cannot be built on before Chapter 5 (`0_Language/Lng_Actions.xml` line 690).
_source: GameData/Configuration/DaringPurchase/DaringPurchases.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: mechanic_ [Single source -- verify · class:datamining]
> **Cross-system dependency** -- see `dependencies.md` DEP-004.

20 Daring Shop purchases grant about 38 unlock attributes; `times_to_do_before_free_on_ziggurat` names how many times a purchase must be made before a Ziggurat gives it free.
_source: GameData/Configuration/DaringPurchase/DaringPurchases.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: mechanic_ [Single source -- verify · class:datamining]

81 meta flags; story-relevant ones include `HasUnlockedTheEndOfTime`, `HasEverCompletedWorldWar4`, `HasEverStartedAShellCompany`, `HasEverCreatedATormentNexus`, `HasEverUnlockedMachinist`, `HasEverUnlockedPanther`, `HasEverUnlockedDiplomat`, `HasEverUnlockedConvicterMech` and `HasRevealedPortalsInTheEndOfTime`; many others are interface-tour and animal-report markers. 239 meta statistics exist.
_source: GameData/Configuration/1_MetaFlag/MetaFlags_Basics.xml, GameData/Configuration/1_MetaFlag/MetaFlags_Ch0AndCh1.xml, GameData/Configuration/1_MetaStatistic/MetaStatistics_Basic.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: mechanic_ [Single source -- verify · class:datamining]

Intelligence Class is shared by every timeline and computed from cumulative neural expansion across timelines, clamped from 1 to 17.
_source: CodeExternal/HotMExternal0CommonCode/src/Helpers/NeuralExpansionLogic.cs (C# source shipped with the game, version 2.010); https://wiki.arcengames.com/index.php?title=HotM:Intelligence_Classes (Arcen developer wiki, Intelligence Classes page last modified 2026-10-19, captured 2026-12-19) · capture: web_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: mechanic_ [Confirmed: 2 sources, 1 languages]

The wiki Intelligence Classes page also lists Class 8 and later rewards that belong to the paid add-on; this file records none of them (the rewards on Classes 8 and 9 are in `kinship_storylines.md`).
_source: https://wiki.arcengames.com/index.php?title=HotM:Intelligence_Classes (Arcen developer wiki, Intelligence Classes page last modified 2026-10-19, captured 2026-12-19) · capture: web_fetch · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: mechanic_ [Single source -- verify · class:official-pr]

## Ziggurat timelines

Beneficial crossovers also reach Ziggurat timelines. Ziggurats cannot be built on before Chapter 5 (`0_Language/Lng_Actions.xml` line 690), and the meta flag `HasEverBuiltOnAZiggurat` records that one was built.
_source: GameData/Configuration/1_CityTimelineCrossover/CityTimelineCrossovers.xml, GameData/Configuration/1_CityTimelineCrossover/CityTimelineCrossovers_Ch2.xml, GameData/Configuration/1_MetaFlag/MetaFlags_Basics.xml, GameData/Configuration/1_MetaFlag/MetaFlags_Ch0AndCh1.xml (local game files, version 2.010); GameData/Configuration/0_Language/Lng_Actions.xml (local game file, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: mechanic_ [Single source -- verify · class:datamining]
