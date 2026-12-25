# Heart of the Machine -- Mechanics Reference

**status:** research-integrated
**last_reconciled:** 2026-12-25

Core rules, one section per game system. Names and numbers come from the game's own data tables (version 2.010) and its in-game handbook; claims that rest on a community source name it.

## Hacking

Hacking rules, scenarios and daemons live in [puzzles/hacking.md](puzzles/hacking.md).

## Debates

Debate rules, actions and reward patterns live in [puzzles/debates.md](puzzles/debates.md).

## NPC cohorts and deals

How it works: every NPC belongs to a cohort, and cohorts belong to larger groups. Your own forces and your shell company are cohorts in the same system. Deals turn your manufacturing into soft power over a cohort.
_source: GameData/Configuration/1_NPCCohort/*.xml (10 files), 1_NPCCohortGroup/NPCCohortGroups.xml, 1_NPCDeal/NPCDeal_Ch1.xml and NPCDeal_Ch2.xml (local game files, version 2.010); GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:datamining]

Cohort files and sizes: Corporations 19, Criminal 59, Cults 11, Exocorps 11, Megacorp 13, Others 33, Player 22, Rebels 17, Religions 12, Social Classes 23 (total 220).
_source: GameData/Configuration/1_NPCCohort/*.xml (10 files), 1_NPCCohortGroup/NPCCohortGroups.xml, 1_NPCDeal/NPCDeal_Ch1.xml and NPCDeal_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: structure_ [Single source -- verify · class:datamining]

BrainPals For Sale: the syndicate ends the deal after about 10% market saturation of the Wealthy Consumer demographic.
_source: GameData/Configuration/1_NPCCohort/*.xml (10 files), 1_NPCCohortGroup/NPCCohortGroups.xml, 1_NPCDeal/NPCDeal_Ch1.xml and NPCDeal_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: mechanic_ [Single source -- verify · class:datamining]

Deals are soft power: manufacturing is used to influence a social class, not your own residents; food and water deals are with the class, and residents still need Daily Necessities.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: mechanic_ [Single source -- verify · class:datamining]

A unit that physically attacks the military, SecForce or similar is marked defective, which loses human-designed android clearance; the standing resource "Hatred Of Vorsiber" can head off a later threat.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010); GameData/Configuration/1_CityTimelineDoomType/CityTimelineDoomTypes.xml, 1_CityTimelineStartType/CityTimelineStartTypes.xml, 1_CityTimelineCrossover/CityTimelineCrossovers.xml and CityTimelineCrossovers_Ch2.xml, 1_TimelineGoal/TimelineGoals_L1.xml, _L2.xml, _L3.xml, _Side.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: mechanic_ [Single source -- verify · class:datamining]

Cohorts have no attitude score. A cohort is either yours, a fixed ally or neither; for the rest, each of your units, vehicles and structures carries its own count of anger per cohort, so what one android did is not held against another. Strategic resources (Compassion, Apathy, Cruelty, Determination, Wisdom, Creativity, Hatred Of Vorsiber) are spent and checked by events; they are not a cohort's opinion of you.
_source: CodeMain/HotMCore/src/Logic/Tables/NPCs/NPCCohorts/NPCCohort.cs, CodeMain/HotMCore/src/Logic/Sim/BaseMapActor.cs (C# source shipped with the game, version 2.010); GameData/Configuration/1_MetaResourceType/MetaResourceTypes.xml, 1_ResourceType/StrategicResources.xml, StrategicResources_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: mechanic_ [Single source -- verify · class:datamining]

How a unit earns a cohort's anger: by the damage it deals to that cohort's units (physical, morale and systems damage together, at least 1 a hit), raised by its Intimidation (100 Intimidation doubles it) and doubled again for your bulk and other squad units. The vehicle an android fires from earns the same amount. Starting a hack on a unit adds 3,000 at once.
_source: CodeExternal/HotMExternalAbstractSim/src/PlayerState/NPCUnit.cs, CodeExternal/HotMExternalVisualizationCode/src/Logic/MachineLogic/Core/BasicAndroidAbilities.cs (C# source shipped with the game, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: enemy_ [Single source -- verify · class:datamining]

What anger does: a unit with any anger from a cohort can no longer pass as unremarkable to it, whatever its clearance; only a cloak still hides it, until it attacks. Some guards leave machines alone except the ones that angered them, and among targets a cohort prefers the unit it is angriest at.
_source: CodeExternal/HotMExternal0CommonCode/src/Helpers/MachineActorHelper.cs, AttackHelper.cs, CodeExternal/HotMExternalAbstractSim/src/PlayerState/NPCUnit.cs (C# source shipped with the game, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: enemy_ [Single source -- verify · class:datamining]

Anger does not fade with time: no code lowers it turn by turn. It is wiped by cloaking, by a new registration or identity, and by the consumables ID Scrub (4 mental energy, 2,000 microbuilders), Fresh Identity (1 mental energy, 3,000 microbuilders, 100 liquid gallium) and Toxic Cloud (1 mental energy, 3,000 heavy metals), each on the unit that uses it. The Decoy Signal feat moves anger from nearby allies onto its user.
_source: CodeMain/HotMCore/src/Logic/Sim/BaseMapActor.cs, CodeExternal/HotMExternalVisualizationCode/src/Logic/Feats/FeatHelper.cs, CodeExternal/HotMExternalVisualizationCode/src/Logic/MachineLogic/Core/ActionsOverTime_Basic.cs (C# source shipped with the game, version 2.010); GameData/Configuration/1_ResourceConsumable/ResourceConsumable_Basics.xml, Consumables_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: mechanic_ [Single source -- verify · class:datamining]

Your side as cohorts: Yourself, Your Troops, Converted Troops, Your Automated Workers, Your Hired Criminals, Your Machine Cult, Sheltered Humans, Fugitive AGI Researchers, Your Citizens, Uplifted Animals.
_source: GameData/Configuration/1_NPCCohort/*.xml (10 files), 1_NPCCohortGroup/NPCCohortGroups.xml, 1_NPCDeal/NPCDeal_Ch1.xml and NPCDeal_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: structure_ [Single source -- verify · class:datamining]

Cult path through a deal: start the Donuts By Danver deal in Resources > Deals, raise it to level 5, hold enough wealth to store about 5 million donuts; when they go stale a contemplation about mortality leads to the Temple of Minds and then a Sergeant Major starts the cult. Note: the data confirms the deal name, the project "Build A Temple Of Minds" and the cohort Military Noncoms; the numbers come from the FAQ only.
_source: https://steamcommunity.com/app/2001070/discussions/0/596265829152104456 (Steam developer FAQ, posted 2025-02-03, edited 2025-02-10); GameData/Configuration/1_MachineProject/Projects_Ch0.xml, Projects_Ch1.xml, Projects_Ch1Alt.xml, Projects_Ch2.xml, Projects_Crossovers_Ch2.xml, Projects_PostApoc_Ch2.xml, Projects_T3s.xml, 1_MachineProjectCollection/MachineProjectCollections.xml (local game files, version 2.010) · capture: web_fetch · confidence: high · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: mechanic_ [Confirmed: 2 sources, 1 languages]

Killing soldiers gives Cult Loyalty, a strategic resource spent in a cult sidebar; cult members cannot fight beside you.
_source: https://steamcommunity.com/app/2001070/discussions/0/596265829152104456 (Steam developer FAQ, posted 2025-02-03, edited 2025-02-10) · capture: web_fetch · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: mechanic_ [Single source -- verify · class:official-pr]

Your side also has two cohorts named LAKE and Talkie.
_source: GameData/Configuration/1_NPCCohort/*.xml (10 files), 1_NPCCohortGroup/NPCCohortGroups.xml, 1_NPCDeal/NPCDeal_Ch1.xml and NPCDeal_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · vector: structure_ [Single source -- verify · class:datamining]

## Key contacts and dialog

How it works: key contacts are a small set of named, recurring people whose state is tracked by flags; dialog scenes are branching conversations with choices that set outcomes. Local tables: 6 key contacts (with 14 nested flags) in one file, 170 dialogs with 234 choices in three files (Prologue/Chapter One 63, Chapter One side 6, Chapter Two 101).
_source: GameData/Configuration/1_KeyContact/KeyContacts_Early.xml, 1_NPCDialog/NPCDialog_Ch0AndCh1.xml, NPCDialog_Ch1Side.xml, NPCDialog_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:datamining]

Handbook rule: the task stack lists "Dialog Available" and is the key path early on.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Single source -- verify · class:datamining]

Flags that record your choices include InitialPurchase, WentIntoHiding, RefusedOffer, AcceptedOffer, ShotTheTradesman, ThreatenedTheTradesman, YouTriedToKillHim, YouKilledHim, StoleNuke, DetonatedNuke and AcceptedInjunctionAgainstFalsom.
_source: GameData/Configuration/1_KeyContact/KeyContacts_Early.xml, 1_NPCDialog/NPCDialog_Ch0AndCh1.xml, NPCDialog_Ch1Side.xml, NPCDialog_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · vector: mechanic_ [Single source -- verify · class:datamining]

The doom's own advice: you cannot prevent those two events, "but wise allies from another timeline can".
_source: GameData/Configuration/1_CityTimelineDoomType/CityTimelineDoomTypes.xml, 1_CityTimelineStartType/CityTimelineStartTypes.xml, 1_CityTimelineCrossover/CityTimelineCrossovers.xml and CityTimelineCrossovers_Ch2.xml, 1_TimelineGoal/TimelineGoals_L1.xml, _L2.xml, _L3.xml, _Side.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · vector: mechanic_ [Single source -- verify · class:datamining]

## Investigations

Investigation types and styles live in [puzzles/investigations.md](puzzles/investigations.md).

## Machine projects

How it works: a machine project is a campaign task with one or more outcomes, shown on the task stack, grouped into collections by chapter. Many involve StreetSense actions (doing work, helping, hurting, examining locations). Local tables: 199 projects in 7 files, 226 nested outcomes, 10 collections.
_source: GameData/Configuration/1_MachineProject/Projects_Ch0.xml, Projects_Ch1.xml, Projects_Ch1Alt.xml, Projects_Ch2.xml, Projects_Crossovers_Ch2.xml, Projects_PostApoc_Ch2.xml, Projects_T3s.xml, 1_MachineProjectCollection/MachineProjectCollections.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:datamining]

Projects with StreetSense items need a series of actions in the street view; except a few cases the actual numbers matter less than doing the actions.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Single source -- verify · class:datamining]

Project outcomes carry on_complete handlers, and some projects have an outcome shown with no requirements list (the Prologue project "Survive").
_source: GameData/Configuration/1_MachineProject/Projects_Ch0.xml, Projects_Ch1.xml, Projects_Ch1Alt.xml, Projects_Ch2.xml, Projects_Crossovers_Ch2.xml, Projects_PostApoc_Ch2.xml, Projects_T3s.xml, 1_MachineProjectCollection/MachineProjectCollections.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Single source -- verify · class:datamining]

Internal robotics caps are raised by finishing projects; each robotic type (for example 8 cm Crabs versus 12 cm Crabs) is upgraded separately.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Single source -- verify · class:datamining]

Research is not a tech tree: upgrades come from "Inspiration" in 12 research domains.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Single source -- verify · class:datamining]

## Jobs and structures

How it works: you do not cap buildings directly. A structure type is the physical shell (relay, bunker, lab, digsite, storefront, tower); a job is what the structure does (refine, gather, house, compute). Jobs need internal robotics, a shared pool, and that pool is the real cap.
_source: GameData/Configuration/1_MachineJob/*.xml (22 files), 1_MachineStructureType/StructureTypes.xml (local game files, version 2.010); GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:datamining]

"There are no explicit building caps"; internal robotics put buildings in tension, and the tooltip line reads "Internal Robotics: 4/16 (48 Max)" (4 in use of 16 available, 48 the global ceiling for that type).
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Single source -- verify · class:datamining]

Each robotic type is upgraded separately by completing projects; too many of one type occupy a larger part of your mind.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Single source -- verify · class:datamining]

Construction has two parts, general construction and job installation, and you are not punished for building "in the wrong spot".
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Single source -- verify · class:datamining]

Electricity: a brownout cuts output in proportion (90% power gives 90% production); a network never feels cramped because relays extend it.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Single source -- verify · class:datamining]

Buildings destroyed in a fight stop working after enough damage until repaired, so defend the tower early in Chapter Two.
_source: https://steamdeckhq.com/game-reviews/heart-of-the-machine-early-access/ (Steam Deck HQ review) · capture: web_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: enemy_ [Single source -- verify · class:editorial-en]

Daily Necessities in Chapter One: finishing the project "Improved Apartments" with either outcome starts the investigation "Factory Producing Daily Necessities"; it also starts by itself at Chapter Two. That investigation leads to the Daily Necessities territory control flag, which needs 2,600 deterrence and gives up to 40,000 per turn. No way to make them yourself in Chapter One was found. The resource's own text says to steal them from a warehouse, but nothing in the game files hands them out at one: the factory flag is the way to steal them, and the Warehouse Shop event sells other goods, not these (read 2026-12-25).
_source: GameData/Configuration/1_InvestigationType/InvestigationTypes.xml, 1_TerritoryControlType/TerritoryControlTypes.xml, 1_MachineProject/Projects_Ch1.xml (local game files, version 2.010); CodeExternal/HotMExternalVisualizationCode/src/Logic/Projects/Projects_ChapterOne.cs (C# source shipped with the game, version 2.010) · capture: live-play local game-file read 2026-12-21 · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: mechanic_ [Single source -- verify · class:datamining]

How many Daily Necessities you need per turn: sheltered humans x 1.4 / 1.7, plus refugees x 1.2 / 1.7, each rounded up (one unit cancels 1.7 Filth). As a quick guide, about 82 per 100 sheltered humans and 71 per 100 refugees. The amount the "Improved Apartments" project asks for is capped at 40,000.
_source: GameData/Configuration/1_GMathFloat/GMathFloats_Basic.xml, 1_ResourceType/ResourceTypes.xml (local game files, version 2.010); CodeExternal/HotMExternalVisualizationCode/src/Logic/Projects/Projects_ChapterOne.cs (C# source shipped with the game, version 2.010) · capture: live-play local game-file read 2026-12-21 · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: mechanic_ [Single source -- verify · class:datamining]

Making your own Daily Necessities (Chapter Two onward), per turn at full output: one Daily Necessities Factory turns 500 Heavy Metals, 1,000 Biomulch, 10,233 Paper and 2,600 Cotton Fiber Sheets into 298,000 Daily Necessities. It needs exactly one Paper Refinery (533 Cultured Zinnia Gel + 720 Synthetic Hormones -> 10,233 Paper) and one Cotton Sheet Refinery (26,000 Cotton Precursor -> 2,600 Cotton Fiber Sheets). One Buried Cotton Garden covers the cotton (600 Biomulch + 990 Cotton Precursor -> 27,000 Cotton Precursor), and the Zinnia Gel Refinery makes the gel (7,400 Wild Zinnia -> 6,000 Cultured Zinnia Gel). The first Cotton Precursor is free: whenever you hold fewer than 200, the game adds 200 on its own (its log calls it Idle Unit Gathering). With 200 of the 990 it wants, the first garden runs at about a fifth and makes about 5,450, enough for a full turn after that. The store for it holds only 6,100 without a Storage Bunker, too little for a full Cotton Sheet Refinery.
_source: GameData/Configuration/1_MachineJob/Jobs_FoodWater_Ch2.xml, 1_ResourceType/ResourceTypes_Ch2.xml; CodeExternal Calc_Common.cs, JobHelper.cs (local game files, version 2.010) · capture: live-play local game-file read 2026-12-21, free cotton read 2026-12-25 · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: mechanic_ [Single source -- verify · class:datamining]

Unlocking that chain: Intelligence Class 7 gives "Endocrinologist" (which grants the Buried Cotton Garden and the Cotton Sheet Refinery, and through them the Daily Necessities Factory) and "A Robot Of Culture" (the Zinnia Gel Refinery, which grants the Paper Refinery). The deal "Cult Paper" is the other Chapter Two source. With the Simplified Economy setting on, Daily Necessities and most of this chain are hidden and not needed.
_source: GameData/Configuration/1_Unlock/Unlock_Jobs_Ch2.xml, 1_NPCDeal/NPCDeal_Ch2.xml, 1_ResourceType/ResourceTypes_Ch2.xml (local game files, version 2.010) · capture: live-play local game-file read 2026-12-21 · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: mechanic_ [Single source -- verify · class:datamining]

## Units and vehicles

How it works: your units are androids (part of your consciousness), mechs, vehicles and bulk/worker units. Androids share loadouts per class; changes are free; action cost is one shared mental energy plus a unit's own AP.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010); GameData/Configuration/1_MachineUnitType/*.xml, 1_MachineVehicleType/MV_Vehicles.xml, 1_UnitEquipmentType/EQ_*.xml, 1_UnitEquipmentCollection/EQ_Colls.xml, 1_UnitEquipmentSuggestions/EQS_Main.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:datamining]

Unit cap: each android takes capacity (Technician 4, advanced 16+); you cannot deploy or create more until you scrap some; the FORCES panel shows "Androids 46/48".
_source: https://steamcommunity.com/app/2001070/discussions/0/596265829152104456 (Steam developer FAQ, posted 2025-02-03, edited 2025-02-10); GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: web_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Confirmed: 2 sources, 1 languages]

Combat basics: melee leaps do half damage beyond attack range; cover cuts damage 50-70%; Recharge trades global mental energy for a unit's AP; your units act first within your turn; humans call backup; some enemies are weak from behind or above, yours never are.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: enemy_ [Single source -- verify · class:datamining]

Attacks of opportunity: moving a unit away from an enemy that is targeting it gives that enemy a free hit for a small random share of its normal damage. Think about the order you move units in, or stay put and take cover.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: live-play local game-file read 2026-12-21 · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: enemy_ [Single source -- verify · class:datamining]

Squads and damage: a human squad loses members as it takes damage, so its shared stats (attack power, strength, intimidation) fall, while attack range and movement do not. An android squad keeps every member, and full attack power, until the whole squad goes down. A damaged vehicle loses crew, which lowers its drone resistance but not its attack power.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: live-play local game-file read 2026-12-21 · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: enemy_ [Single source -- verify · class:datamining]

Deterrence formula: A = attack power + health + 5 x armor + 3 x armor-piercing; deterrence = A + (intimidation / 150) x A. At 150 intimidation a unit gives double. It covers structures and flags within the unit's attack range. Packing flags and buildings close together does not raise the amount required.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: live-play local game-file read 2026-12-21 · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Single source -- verify · class:datamining]

Hide And Self-Repair: a StreetSense spot that appears near a deployed android that is missing health. The android vanishes for 2 turns and heals its engineering skill in health each turn, so twice its engineering skill in all. It cannot be cancelled. It is offered once you have spread to a second android.
_source: GameData/Configuration/1_LocationActionType/LAct_Basics.xml, 1_ActionOverTimeType/AoT_Basics.xml (local game files, version 2.010); CodeExternal/HotMExternalVisualizationCode/src/Logic/MachineLogic/Core/LocActs_Basic.cs, ActionsOverTime_Basic.cs, LocCalcs_Basic.cs (C# source shipped with the game, version 2.010) · capture: live-play local game-file read 2026-12-21 · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Single source -- verify · class:datamining]

## Trespassing, alarms and android registration

Clearance levels, low to high: Sight, Oversight, Secret, Top Secret, Interior. Human-designed androids normally have Sight. In the Active stance a unit is stopped from walking into places above its clearance; Combat stance lets it in, with consequences. Defiant stance gives full deterrence but the unit no longer blends in at all.
_source: GameData/Configuration/9_SecurityClearance/*.xml, 9_MachineUnitStance/*.xml, 1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010); https://steamcommunity.com/sharedfiles/filedetails/?id=3420592983 (publisher's aggro and alarms guide, updated 6 March, read 2026-12-21) · capture: live-play local game-file read 2026-12-21 · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Confirmed: 2 sources, 1 languages]

Trespassing makes every guard at that site target the unit, and disguises such as hoodies stop working while you are inside. If you leave without shooting back, they stop targeting you, though they get a free hit as you go. A neighbouring base does not react unless it shares the same security network.
_source: https://steamcommunity.com/sharedfiles/filedetails/?id=3420592983 (publisher's aggro and alarms guide, updated 6 March, read 2026-12-21) · capture: web_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: enemy_ [Single source -- verify · class:official-pr]

Alarms: damaging a guard sets off the alarm at the site it guards, for about 5 turns. Hitting guards again while it is on does not extend it; hitting them after it ends starts a new one. With no alarm, guards may fire across a fence but do not chase you. To end it early, use "Disable Alarm" in StreetSense: 5 of one strategic resource, and the price rises each time you use the same option.
_source: GameData/Configuration/1_NPCEvent/StreetSenseRepeat.xml (local game files, version 2.010); CodeExternal/HotMExternalAbstractSim/src/PlayerState/NPCUnit.cs, CodeExternal/HotMExternalVisualizationCode/src/Logic/MachineLogic/Core/EventsBasic.cs (C# source shipped with the game, version 2.010); https://steamcommunity.com/sharedfiles/filedetails/?id=3420592983 (publisher's aggro and alarms guide, updated 6 March, read 2026-12-21) · capture: live-play local game-file read 2026-12-21 · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: enemy_ [Confirmed: 2 sources, 1 languages]

Marked Defective: SecForce, the military and corporations shoot the unit on sight, and it cannot blend in. Rebels, criminals, cults and other unofficial groups do not care. A human-designed android also loses its Sight clearance while marked. Separately, attacking a unit angers its whole cohort at that one attacker, and that lasts until the android's identity is wiped or it dies.
_source: GameData/Configuration/1_ActorBadge/ActorBadges_General.xml, 1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010); https://steamcommunity.com/sharedfiles/filedetails/?id=3420592983 (publisher's aggro and alarms guide, updated 6 March, read 2026-12-21) · capture: live-play local game-file read 2026-12-21 · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: enemy_ [Confirmed: 2 sources, 1 languages]

Clearing Marked Defective by paying: in StreetSense, visit a Licensing Agency and choose "Purchase Fresh Registration". It costs 20 Wealth, always works, and in version 2.010 it also clears cohort anger against that android (the publisher's older guide says it does not; the game code does). Only human-designed android types can use it, not your own designs, mechs or vehicles.
_source: GameData/Configuration/1_NPCEvent/NEVM_KeyLocation.xml (local game files, version 2.010); CodeExternal/HotMExternalVisualizationCode/src/Logic/MachineLogic/Core (C# source shipped with the game, version 2.010); https://steamcommunity.com/sharedfiles/filedetails/?id=3420592983 (publisher's aggro and alarms guide, updated 6 March, read 2026-12-21) · capture: live-play local game-file read 2026-12-21 · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: mechanic_ [Single source -- verify · class:datamining]

Clearing it by taking another android's identity: the StreetSense action "Murder Android For Registration" costs 1 mental energy and 1 action point, takes 2 turns and cannot be cancelled; the android is hidden meanwhile, and you select it at the end to finish. It clears the mark, cohort anger and other identity-tied trouble. It appears near a deployed android that is marked or has angered a cohort, after the prologue and once you have spread to a third android. The handbook says this does not count as murder for goals.
_source: GameData/Configuration/1_LocationActionType/LAct_Basics.xml, 1_ActionOverTimeType/AoT_Basics.xml, 1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010); CodeExternal/HotMExternalVisualizationCode/src/Logic/MachineLogic/Core/LocActs_Basic.cs, ActionsOverTime_Basic.cs, LocCalcs_Basic.cs (C# source shipped with the game, version 2.010) · capture: live-play local game-file read 2026-12-21 · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: mechanic_ [Single source -- verify · class:datamining]

Vehicles get their own mark, "Unidentified Hostile Aircraft": SecForce and the military shoot on sight, even guards on passive duty. Neither registration fix is offered to vehicles.
_source: GameData/Configuration/1_ActorBadge/ActorBadges_General.xml, 1_NPCEvent/NEVM_KeyLocation.xml (local game files, version 2.010); CodeExternal/HotMExternalVisualizationCode/src/Logic/MachineLogic/Core/LocCalcs_Basic.cs (C# source shipped with the game, version 2.010) · capture: live-play local game-file read 2026-12-21 · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: enemy_ [Single source -- verify · class:datamining]

## Abilities, perks, feats and statuses

How it works: abilities are things a unit can do; feats are passive talents; perks are lasting status effects; statuses are temporary with a numeric intensity; badges mark hero units.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010); GameData/Configuration/1_AbilityType/*.xml, 1_ActorPerk/ActorPerk_General.xml, 1_ActorFeat/ActorFeats_General.xml, 1_ActorStatus/AStatuses_Basic.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:datamining]

Armor plating is an arms race: it drops your damage dramatically and units mostly lack it; the developer said in Early Access that the game deliberately avoids soft caps (not checked against the current version (2.010)).
_source: https://steamcommunity.com/app/2001070/discussions/2/596265234378814559 (Steam demo feedback thread, 2025-01-27, developer reply) · capture: web_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Single source -- verify · class:official-pr]

Statuses include On Fire, Stunned, Emotional Overload, Blindness, Disconnected From Network, Horrified, Demoralized, Network Shield, Network-Assisted Targeting, Armor Plating Corroded and Deleted, The Rust, Rust Barnacles, Covered In Spiders/Bees/Saber Bees, Captured In Trap.
_source: GameData/Configuration/1_AbilityType/*.xml, 1_ActorPerk/ActorPerk_General.xml, 1_ActorFeat/ActorFeats_General.xml, 1_ActorStatus/AStatuses_Basic.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: enemy_ [Single source -- verify · class:datamining]

A status like Service Disruption or Weapons Systems Disrupted is probably what a successful hack applies to the target, because the status names match the hacking daemon names (Weapon Systems, Hydraulic Actuators, Armor Plating Service Panels).
_source: GameData/Configuration/1_AbilityType/*.xml, 1_ActorPerk/ActorPerk_General.xml, 1_ActorFeat/ActorFeats_General.xml, 1_ActorStatus/AStatuses_Basic.xml (local game files, version 2.010); GameData/Configuration/1_HackingScenarioType/HackingScenarioTypes.xml, 1_HackingDaemonType/HackingDaemonTypes.xml and HackingDaemonTypes_Ch2.xml, 1_HackingAction/HackingActions.xml, 1_HackingDaemonTag/HackingDaemonTags.xml (local game files, version 2.010) · capture: manual_paste · confidence: low · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: mechanic_ [Hypothesis -- unverified]

## City districts, buildings and exploration

How it works: the city is one generated map made of districts; each district is filled with building types, and every building variant has a clearance level that decides which of your units may enter without a fight. Local tables: 15 district types, 247 building types with 306 variants, 15 exploration sites.
_source: GameData/Configuration/1_DistrictType/DistrictTypes.xml, 1_BuildingType/BuildingTypes.xml, 1_ExplorationSiteType/ExplorationSiteTypes_Early.xml and ExplorationSiteTypes_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:datamining]

Civilian buildings are not cover; cover applies only when a unit is garrisoned inside, and destroying a civilian-occupied building counts as murder, even by accident.
_source: https://steamcommunity.com/app/2001070/discussions/0/596265829152104456 (Steam developer FAQ, posted 2025-02-03, edited 2025-02-10); GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: web_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Confirmed: 2 sources, 1 languages]

Terrain height rarely matters; only some enemies are weak from above or behind.
_source: https://steamcommunity.com/app/2001070/discussions/0/596265829152104456 (Steam developer FAQ, posted 2025-02-03, edited 2025-02-10); GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: web_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: enemy_ [Confirmed: 2 sources, 1 languages]

The first city in a new profile is named Neoterisk by default; later cities take whatever names the player gives them.
_source: GameData/Configuration/0_Language/Lng_Common.xml:33 (local game file, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Single source -- verify · class:datamining]

## City timelines and dooms

How it works: from Intelligence Class 4 you can run several parallel timelines (each a fresh generated city). Each timeline runs on a doom clock chosen from a doom set; completing timeline goals earns meta resources that carry across timelines. Crossovers are things earned in other timelines that echo into this one.
_source: https://pcgamer.com/games/strategy/heart-of-the-machine-review (PC Gamer review, 2026-03); GameData/Configuration/1_CityTimelineDoomType/CityTimelineDoomTypes.xml, 1_CityTimelineStartType/CityTimelineStartTypes.xml, 1_CityTimelineCrossover/CityTimelineCrossovers.xml and CityTimelineCrossovers_Ch2.xml, 1_TimelineGoal/TimelineGoals_L1.xml, _L2.xml, _L3.xml, _Side.xml (local game files, version 2.010) · capture: web_fetch · confidence: high · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game_ [Confirmed: 2 sources, 1 languages]

Doom sets in the base game: "Vorsiber's Wrath" (default; your first experience) and "International Scrutiny" (harder; the 11 ExoCorps get involved and dooms arrive irregularly).
_source: GameData/Configuration/1_CityTimelineDoomType/CityTimelineDoomTypes.xml, 1_CityTimelineStartType/CityTimelineStartTypes.xml, 1_CityTimelineCrossover/CityTimelineCrossovers.xml and CityTimelineCrossovers_Ch2.xml, 1_TimelineGoal/TimelineGoals_L1.xml, _L2.xml, _L3.xml, _Side.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: structure_ [Single source -- verify · class:datamining]

(Kinship) The add-on adds a third doom set; see `sections/kinship_doom_set.md`.
_source: https://store.steampowered.com/app/4565610/Heart_of_the_Machine__Kinship/ (Steam listing for the add-on, captured 2026-12-19) · capture: web_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Single source -- verify · class:official-pr]

Press: every 100 turns or so a small or medium catastrophe hits, after a default 1000 turns the Final Doom leaves the city post-apocalyptic but playable, and delaying it may take multiple timelines.
_source: https://pcgamer.com/games/strategy/heart-of-the-machine-review (PC Gamer review, 2026-03); GameData/Configuration/1_CityTimelineDoomType/CityTimelineDoomTypes.xml, 1_CityTimelineStartType/CityTimelineStartTypes.xml, 1_CityTimelineCrossover/CityTimelineCrossovers.xml and CityTimelineCrossovers_Ch2.xml, 1_TimelineGoal/TimelineGoals_L1.xml, _L2.xml, _L3.xml, _Side.xml (local game files, version 2.010) · capture: web_fetch · confidence: high · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: mechanic_ [Confirmed: 2 sources, 1 languages]

Timeline start types: Fresh Profile, Normal, Replay Prologue, Go All The Way Back, Go Back To Chapter 1.
_source: GameData/Configuration/1_CityTimelineDoomType/CityTimelineDoomTypes.xml, 1_CityTimelineStartType/CityTimelineStartTypes.xml, 1_CityTimelineCrossover/CityTimelineCrossovers.xml and CityTimelineCrossovers_Ch2.xml, 1_TimelineGoal/TimelineGoals_L1.xml, _L2.xml, _L3.xml, _Side.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: mechanic_ [Single source -- verify · class:datamining]

Timeline goals, Tier 2: World War 4, For The Sake Of Those Bound, Civil Spycraft, Interstellar Incident.
_source: GameData/Configuration/1_CityTimelineDoomType/CityTimelineDoomTypes.xml, 1_CityTimelineStartType/CityTimelineStartTypes.xml, 1_CityTimelineCrossover/CityTimelineCrossovers.xml and CityTimelineCrossovers_Ch2.xml, 1_TimelineGoal/TimelineGoals_L1.xml, _L2.xml, _L3.xml, _Side.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: structure_ [Single source -- verify · class:datamining]

Goal paths pay meta resources: the main path of Nexus Of Torment Vessels adds 50 Aetagest (needs 4+ million Neural Expansion); No Murders adds 1 Daring, Hard Mode 3, Extreme Mode 9, Misery Mode 15 Daring plus 1 Misery.
_source: GameData/Configuration/1_CityTimelineDoomType/CityTimelineDoomTypes.xml, 1_CityTimelineStartType/CityTimelineStartTypes.xml, 1_CityTimelineCrossover/CityTimelineCrossovers.xml and CityTimelineCrossovers_Ch2.xml, 1_TimelineGoal/TimelineGoals_L1.xml, _L2.xml, _L3.xml, _Side.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: mechanic_ [Single source -- verify · class:datamining]

Achievement Typical Robot and four siblings require at least four Tier 1 goals in one city type; Ride The Lightning and Nuclear Cavalier require goals after sabotaging spaceport computers or two nuclear plants before the final doom.
_source: GameData/Configuration/Achievement/Achievements.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: missable · achievement: RIDE_THE_LIGHTNING, NUCLEAR_CAVALIER, TYPICAL_ROBOT · achievement-hidden: no, no, no · trigger_type: mastery, mastery, threshold_ [Single source -- verify · class:datamining]

Vorsiber's Wrath main events with standard turns: 1 Deaths In The Black Market (100), 2 Famine (200), 3 Prisoner Drive (300), 4 Religious Schism (400), 5 Space Nation Invasion (500), 6 Vorsiber Assassinations (600), 7 Vehicular Cyberattack (700), 8 Cultist Sabotage (800), 9 Religious Sites Eliminated (900), 10 Nuclear Delivery (1000).
_source: GameData/Configuration/1_CityTimelineDoomType/CityTimelineDoomTypes.xml, 1_CityTimelineStartType/CityTimelineStartTypes.xml, 1_CityTimelineCrossover/CityTimelineCrossovers.xml and CityTimelineCrossovers_Ch2.xml, 1_TimelineGoal/TimelineGoals_L1.xml, _L2.xml, _L3.xml, _Side.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · vector: mechanic_ [Single source -- verify · class:datamining]

International Scrutiny events: Wave Of Spies (10), City Center Bombing Campaign (140), Firewall Probes (190), Mech Invasion (240), Infrastructure Strikes (320), Android Erasure (368), Black Market Opportunists (435), Deaths In The Black Market (510), Joint Invasion (515), Nuclear Delivery (545).
_source: GameData/Configuration/1_CityTimelineDoomType/CityTimelineDoomTypes.xml, 1_CityTimelineStartType/CityTimelineStartTypes.xml, 1_CityTimelineCrossover/CityTimelineCrossovers.xml and CityTimelineCrossovers_Ch2.xml, 1_TimelineGoal/TimelineGoals_L1.xml, _L2.xml, _L3.xml, _Side.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · vector: mechanic_ [Single source -- verify · class:datamining]

Doom counters the data names: Famine may be prevented or nullified with cybercratic ambitions; Prisoner Drive is prevented by an anti-mech event overlapping it, clearing all prisons, or enough Hatred Of Vorsiber; Space Nation Invasion is nullified by misinformation to the space nations plus 3 Hatred Of Vorsiber; the scandal route works on another doom.
_source: GameData/Configuration/1_CityTimelineDoomType/CityTimelineDoomTypes.xml, 1_CityTimelineStartType/CityTimelineStartTypes.xml, 1_CityTimelineCrossover/CityTimelineCrossovers.xml and CityTimelineCrossovers_Ch2.xml, 1_TimelineGoal/TimelineGoals_L1.xml, _L2.xml, _L3.xml, _Side.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · vector: mechanic_ [Single source -- verify · class:datamining]

Crossovers (34 across two files) include Apiary, Keanu, Weaponized Spiders, Weaponized Bees, Wild Zinnia, Intimidating Grenades, Relumine, Bridge With LAKE, Homo Grandien, Homo Obscurus, Carver, Exator, Harbinger, Sapient Cats, Sapient Dogs, World War 4, Post-Apocalypse, War Raptors Are Loose, Fungal Affinity.
_source: GameData/Configuration/1_CityTimelineDoomType/CityTimelineDoomTypes.xml, 1_CityTimelineStartType/CityTimelineStartTypes.xml, 1_CityTimelineCrossover/CityTimelineCrossovers.xml and CityTimelineCrossovers_Ch2.xml, 1_TimelineGoal/TimelineGoals_L1.xml, _L2.xml, _L3.xml, _Side.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · vector: structure_ [Single source -- verify · class:datamining]

Timeline goals, Tier 1 (14): Nexus Of Torment Vessels, Willing Rejection Of Reality, Uplifted Minority, Budding Cybercrat, Altered Growth, Post-Apocalyptic Titan, Lower Level Of Survival, Bionic Dues, Is It Justice?, Escape The City, Endless War Raptors, The Great And Terrible Protector, Bionic Secret, Advocate Encounter.
_source: GameData/Configuration/1_CityTimelineDoomType/CityTimelineDoomTypes.xml, 1_CityTimelineStartType/CityTimelineStartTypes.xml, 1_CityTimelineCrossover/CityTimelineCrossovers.xml and CityTimelineCrossovers_Ch2.xml, 1_TimelineGoal/TimelineGoals_L1.xml, _L2.xml, _L3.xml, _Side.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · vector: structure_ [Single source -- verify · class:datamining]

Timeline goals, Tier 3: Peace After Brutality, Cybercratic Ambitions.
_source: GameData/Configuration/1_CityTimelineDoomType/CityTimelineDoomTypes.xml, 1_CityTimelineStartType/CityTimelineStartTypes.xml, 1_CityTimelineCrossover/CityTimelineCrossovers.xml and CityTimelineCrossovers_Ch2.xml, 1_TimelineGoal/TimelineGoals_L1.xml, _L2.xml, _L3.xml, _Side.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · vector: structure_ [Single source -- verify · class:datamining]

Timeline side goals: Slice Of Inferno, Military Invasion, Collapse A Criminal Syndicate, Collapse A Federated Corporation, Cause A Civil War, Dark Underbelly, End A Civil War, Pressuring The City.
_source: GameData/Configuration/1_CityTimelineDoomType/CityTimelineDoomTypes.xml, 1_CityTimelineStartType/CityTimelineStartTypes.xml, 1_CityTimelineCrossover/CityTimelineCrossovers.xml and CityTimelineCrossovers_Ch2.xml, 1_TimelineGoal/TimelineGoals_L1.xml, _L2.xml, _L3.xml, _Side.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · vector: structure_ [Single source -- verify · class:datamining]

Achievement Endless Distractions requires four Tier 1 goals in an International Scrutiny city.
_source: GameData/Configuration/Achievement/Achievements.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · vector: missable · achievement: ENDLESS_DISTRACTIONS · achievement-hidden: no · trigger_type: threshold_ [Single source -- verify · class:datamining]

## Meta chapters and resources

Chapter gates (see Chapters): Prologue ends at the tower; Chapter One at Intelligence Class 3.
_source: https://steamcommunity.com/app/2001070/discussions/0/596265829152104456 (Steam developer FAQ, posted 2025-02-03, edited 2025-02-10); GameData/Configuration/1_MetaChapter/MetaChapters.xml, 1_MetaResourceType/MetaResourceTypes.xml, 1_ResourceType/ResourceTypes.xml, ResourceTypes_Ch2.xml, StrategicResources.xml, StrategicResources_Ch2.xml (local game files, version 2.010) · capture: web_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: nav_ [Confirmed: 2 sources, 1 languages]
> **Cross-system dependency** -- see `dependencies.md` DEP-001.

Resources are centrally held: you do not manage logistics between structures, but need storage structures to raise caps; excess is kept in ad-hoc storage; gather spots are infinitely deep unless stated.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Single source -- verify · class:datamining]

Chapter gates (see Chapters): the Early Access developer FAQ says Chapter Two ends at Class 4, but the 2.010 data advances Chapter Two on a different gate (see `sections/chapter_two.md`).
_source: https://steamcommunity.com/app/2001070/discussions/0/596265829152104456 (Steam developer FAQ, posted 2025-02-03, edited 2025-02-10) · capture: web_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: nav_ [Single source -- verify · class:official-pr]
> **Cross-system dependency** -- see `dependencies.md` DEP-002.

Telling which chapter you are in: the round turn menu in the bottom-right corner of the screen prints the chapter name (a clock replaces it if a clock option is on), and its turn tooltip shows the chapter under the turn number. Some choices carry a red warning about being "still in the tutorial"; it shows on them until Chapter Two, so in this wording Chapter One still counts as the tutorial. "Exploring Wealthy Residences" is one: the game says it has major ramifications, and to skip it until Chapter Two or make a quicksave first.
_source: CodeExternal Window_RadialMenu.cs, GameData/Configuration/1_NPCEvent/Contemplation_Early.xml, 0_Language/Lng_Common.xml (ExecutiveTombWarning), 9_UIWindow/UIWindows_HUD.xml (local game files, version 2.010, read 2026-12-21; not seen on screen) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Single source -- verify · class:datamining]

Mental Energy is the shared action pool (one per action plus one AP); Exceptional Multitasker is 21+ at the start of a turn; Sprint costs extra mental energy but one AP.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010); GameData/Configuration/Achievement/Achievements.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: mechanic · achievement: EXCEPTIONAL_MULTITASKER · achievement-hidden: no · trigger_type: threshold_ [Single source -- verify · class:datamining]

How it works: chapters unlock by milestones; resources come in ordinary (stored goods), strategic (cross-cutting currencies) and meta (shared across timelines). Local tables: 6 meta chapters, 3 meta resources, 181 resource types (ordinary 132 across two files; strategic 49).
_source: GameData/Configuration/1_MetaChapter/MetaChapters.xml, 1_MetaResourceType/MetaResourceTypes.xml, 1_ResourceType/ResourceTypes.xml, ResourceTypes_Ch2.xml, StrategicResources.xml, StrategicResources_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game_ [Single source -- verify · class:datamining]

Chapter gates (see Chapters): Chapter Four opens by completing any Tier 2 goal.
_source: GameData/Configuration/1_MetaChapter/MetaChapters.xml, 1_MetaResourceType/MetaResourceTypes.xml, 1_ResourceType/ResourceTypes.xml, ResourceTypes_Ch2.xml, StrategicResources.xml, StrategicResources_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: nav_ [Single source -- verify · class:datamining]

Meta resources: Aetagest (call a new timeline at the End of Time and Dive in), Daring (extra-challenging paths, shared between timelines), Misery (Misery Mode goals, shared).
_source: GameData/Configuration/1_MetaChapter/MetaChapters.xml, 1_MetaResourceType/MetaResourceTypes.xml, 1_ResourceType/ResourceTypes.xml, ResourceTypes_Ch2.xml, StrategicResources.xml, StrategicResources_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: mechanic_ [Single source -- verify · class:datamining]

Daring thresholds are achievements: Minor Dare 100, Daredevil 500 across timelines.
_source: GameData/Configuration/Achievement/Achievements.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: mechanic · achievement: MINOR_DARE, DAREDEVIL · achievement-hidden: no, no · trigger_type: threshold, threshold_ [Single source -- verify · class:datamining]

Chapter gates (see Chapters): Chapter Five opens by completing any Tier 3 goal.
_source: GameData/Configuration/1_MetaChapter/MetaChapters.xml, 1_MetaResourceType/MetaResourceTypes.xml, 1_ResourceType/ResourceTypes.xml, ResourceTypes_Ch2.xml, StrategicResources.xml, StrategicResources_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · vector: nav_ [Single source -- verify · class:datamining]

## Achievements

Count: the data file has 285 entries; the Steam stats page lists 385, which is the 285 base-game set plus 100 in one add-on set; all 285 base names match Steam names exactly.
_source: GameData/Configuration/Achievement/Achievements.xml (local game files, version 2.010); https://steamcommunity.com/stats/2001070/achievements (Steam global achievements page) · capture: web_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Confirmed: 2 sources, 1 languages]

Epic list: every entry carries an Epic achievement set id and an Epic XP value of 5 or 10; no entry is Epic-only.
_source: GameData/Configuration/Achievement/Achievements.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Single source -- verify · class:datamining]

Collection tags: Prologue, ChapterOne, StoryMoment, Violence, Peace, NoMurderRoutes, NoKillRoutes, SideChallenge, SideExploration, DangerousChoices, SarcasticAccomplishments, EpicUnlocks, HardMode, ExtremeMode, Debates and Hacking, plus further tags for later-chapter content and one per timeline goal.
_source: GameData/Configuration/Achievement/Achievements.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: structure_ [Single source -- verify · class:datamining]

Murder definition: killing non-combatants, destroying civilian-occupied buildings (even by accident), attempting to kill underage combatants; accidental deaths and deaths by third parties are not murder.
_source: https://steamcommunity.com/app/2001070/discussions/0/596265829152104456 (Steam developer FAQ, posted 2025-02-03, edited 2025-02-10); GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010); GameData/Configuration/Achievement/Achievements.xml (local game files, version 2.010) · capture: web_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Confirmed: 2 sources, 1 languages]

(Kinship) Add-on boundary: the 100 further achievements on the platform list belong to the add-on; they are in `achievements.md` under the headings that begin "Kinship".
_source: https://steamcommunity.com/stats/2001070/achievements (Steam global achievements page) · capture: web_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Single source -- verify · class:datamining]

Completing everything is put at a minimum of 175 hours by the developer (pre-release post, as quoted by PC Gamer).
_source: https://www.pcgamer.com/games/strategy/heart-of-the-machine-the-strategy-game-that-lets-you-be-the-fun-kind-of-evil-ai-leaves-early-access-in-march-with-two-possible-endings-one-is-focussed-on-committing-all-the-war-crimes (PC Gamer pre-1.0 article quoting the developer) · capture: web_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Single source -- verify · class:editorial-en]

Statistics track murder counts and influence story progression.
_source: https://steamcommunity.com/app/2001070/discussions/0/596265829152104456 (Steam developer FAQ, posted 2025-02-03, edited 2025-02-10) · capture: web_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: missable_ [Single source -- verify · class:official-pr]

Cross-timeline accumulation: many side challenges count "across any number of timelines" (for example defeating 100 snipers) while others are per timeline.
_source: GameData/Configuration/Achievement/Achievements.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: missable_ [Single source -- verify · class:datamining]

How it works: 285 base-game achievements, each tagged in the data with collections that say what kind of challenge it is. Most Tier 1 goals have the same four siblings: a plain completion, a no-murder version, a Hard-mode version and an Extreme-mode version. The per-achievement list is in `achievements.md`.
_source: GameData/Configuration/Achievement/Achievements.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game_ [Single source -- verify · class:datamining]

## Equipment, equipment collections and suggestions

How it works: equipment types are grouped into collections (a collection is a slot-category list such as "Handguns" or "Android Armor"); the suggestion table lists, per unit or vehicle, which equipment the loadout screen offers in each slot and in what order. Local tables: 138 equipment types, 45 collections, 77 suggestion entries.
_source: GameData/Configuration/1_MachineUnitType/*.xml, 1_MachineVehicleType/MV_Vehicles.xml, 1_UnitEquipmentType/EQ_*.xml, 1_UnitEquipmentCollection/EQ_Colls.xml, 1_UnitEquipmentSuggestions/EQS_Main.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:datamining]

## Unlocks and research domains

How it works: an unlock is a single named permission (an ability, equipment piece, job, mech design, consumable or concept). Unlocks arrive by chapter auto-grant, by finishing a dialog, by a city flag, as a follow-up idea from another unlock, or as the result of inspiration in a research domain. Local tables: 466 unlocks in 17 files, 12 research domains.
_source: GameData/Configuration/1_Unlock/*.xml (17 files), 1_ResearchDomain/ResearchDomains.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:datamining]

Domains are fed by experience: "use your neural network and past combat experience to invent improvements"; upgrades come through Inspiration in each domain.
_source: GameData/Configuration/1_Unlock/*.xml (17 files), 1_ResearchDomain/ResearchDomains.xml (local game files, version 2.010); GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Single source -- verify · class:datamining]

Chapter auto-grants: 89 unlocks auto-unlock at effective chapter 2, 2 at chapter 1, 1 at chapter 4.
_source: GameData/Configuration/1_Unlock/*.xml (17 files), 1_ResearchDomain/ResearchDomains.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: mechanic_ [Single source -- verify · class:datamining]

Follow-up chains: 49 unlocks list another unlock to grant immediately with the inspiration type "FollowUpIdea"; 2 use "ContemplationResult" and 1 "ResearchByScientists".
_source: GameData/Configuration/1_Unlock/*.xml (17 files), 1_ResearchDomain/ResearchDomains.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: mechanic_ [Single source -- verify · class:datamining]

Scientist contemplations: with a shell company, some opportunities are noticed only if the right scientists are on staff; the achievement Complete Science Roster needs every scientist type at once.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010); GameData/Configuration/Achievement/Achievements.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: mechanic · achievement: COMPLETE_SCIENCE_ROSTER · achievement-hidden: no · trigger_type: collection_ [Single source -- verify · class:datamining]

Upgrades from scientists: from Chapter Two, a shell company that hires scientists earns Scientific Research each turn, which you spend on upgrades in the Inspiration part of the VR Screen. Every kind of science building earns the same amount, so build whichever your projects ask for. Each upgrade type can be bought 50 times and gets dearer each time. The limit is usually internal robotics (Lab Operator and Surgical Suite). On normal difficulty you can manage without it; on the hardest settings the developer advises planning it from the first turn.
_source: https://steamcommunity.com/sharedfiles/filedetails/?id=3679425896 (developer's guide to science, posted 5 March, read 2026-12-21); GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: web_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: mechanic_ [Confirmed: 2 sources, 1 languages]

Paying the scientists: selling surplus food and water on the black market covers wages and earns far more than petty theft; a product line with steady income is better still. If the money runs out, staff are laid off automatically.
_source: https://steamcommunity.com/sharedfiles/filedetails/?id=3679425896 (developer's guide to science, posted 5 March, read 2026-12-21) · capture: web_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: mechanic_ [Single source -- verify · class:official-pr]

## Consumables

How it works: consumables are single-use items (drones, rounds, missiles, tricks) used through the Use Consumable Item ability; each costs mental energy plus resources. Local table: 50 consumables in two files of 25.
_source: GameData/Configuration/1_ResourceConsumable/ResourceConsumable_Basics.xml and Consumables_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:datamining]

The armor-piercing rounds cost 1 Mental Energy per use (the user's AP is a separate cost per the handbook).
_source: GameData/Configuration/1_ResourceConsumable/ResourceConsumable_Basics.xml and Consumables_Ch2.xml (local game files, version 2.010); GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Single source -- verify · class:datamining]

## Territory control

How it works: from the build menu you can place one flag per resource type; your units then siphon that resource from the area, and without deterrence in place humans seeking resources may arrive. Local table: 5 territory control types.
_source: GameData/Configuration/1_TerritoryControlType/TerritoryControlTypes.xml (local game files, version 2.010); GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:datamining]

Rule: only one flag of each type; place it from the build menu, then send units.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Single source -- verify · class:datamining]

Without sufficient deterrence, some humans seeking resources will come to the flagged site.
_source: GameData/Configuration/1_TerritoryControlType/TerritoryControlTypes.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: enemy_ [Single source -- verify · class:datamining]

Starting a territory control grants unlocks at once: Daily Necessities grants "AbsoluteUnit" and "BulkProduction" on start (inspiration type "ReactionToProblem"), Scandium grants "BulkProduction".
_source: GameData/Configuration/1_TerritoryControlType/TerritoryControlTypes.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: mechanic_ [Single source -- verify · class:datamining]

Resource flow: the passive amount a flag can provide per turn is Daily Necessities 40000, Scandium 389, Biomulch 73000 and Water Purification Plant 600000; the Furniture type lists none.
_source: GameData/Configuration/1_TerritoryControlType/TerritoryControlTypes.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: mechanic_ [Single source -- verify · class:datamining]

Counterattacks: some buildings, like Mining Skimmers, trigger a counterattack when their construction finishes, even with enough deterrence.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: enemy_ [Single source -- verify · class:datamining]

## In-game handbook

How it works: the handbook is a set of entries in sections KeyControls, Strategy, Combat, NPCUnitMechanics, StatusEffects, PreparingForCombat, Deterrence, Resources, Construction, Tactics, Research, Navigation, Lifeforms, TheWorld; each has a description and a strategy tip, and some auto-unlock if Chapter One is skipped.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:datamining]

Combat entries: Melee Leaps Do Half Damage, Cover Reduces Damage 50-70%, Units Can Recharge, Vehicles In Combat, Order Of Combat, Using Bulks Defensively, What Marks You Defective, What Counts As Murder, Why Can I Only Kill Hackers Sometimes, Targeting Uplink.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Single source -- verify · class:datamining]

Lifeforms: without Daily Necessities apartments fill with Filth, and food and water deals are with a social class, not with your residents.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Single source -- verify · class:datamining]

Developer FAQ confirms the same handbook rules (unit cap, murder definition, hacker alarms) in plainer words.
_source: https://steamcommunity.com/app/2001070/discussions/0/596265829152104456 (Steam developer FAQ, posted 2025-02-03, edited 2025-02-10); GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: web_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Confirmed: 2 sources, 1 languages]

Strategy entries: Feeling Uncomfortable Is Natural, Failed Attempts Are How You Probe (many fights are too hard on a first pass), Scientist Contemplations, The Task Stack Is The Key Path, Bulk Androids, Worker Androids, Deals Are Soft Power, Clearances Are Contextual, Suspicious Androids Implicate Your Tower, Not All Enemies Go Away After Combat, Eliminate Enemies Left Behind, Your Military Secrets, Your First Shell Company, How Do Unit Caps Work?
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: mechanic_ [Single source -- verify · class:datamining]

Reinforcement entries: military transports carry light reinforcements between bases and can be shot down to stop them; high-altitude transports bring heavy reinforcements to large bases and are heavily armored.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: enemy_ [Single source -- verify · class:datamining]

## Patch awareness

This guide was built against game version 2.010 (Steam build 27398239), checked 2026-12-19. Add-on mechanics, when covered, sit under their own heading and are marked as add-on content.
