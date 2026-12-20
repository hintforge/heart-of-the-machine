# Heart of the Machine -- Architecture manifest

**status:** research-integrated
**last_reconciled:** 2026-12-20

This guide has no `nav/` folder: Heart of the Machine is a city-scale strategy game with an in-game map, not a chain of zones, so the manifest lives here at the corpus root (see `docs/corpus-format.md` §3).

## Hintforge manifest

```
corpus-core-version: 6
game-version: "2.010 (Steam build 27398239)"
game-version-platform: "PC / Steam"
game-version-as-of: 2026-12-19
vector-extensions: puzzles, npcs, factions, endings
```

## Vector extensions

- `puzzles/` -- discrete puzzle-like challenges (hacking scenarios, debates, investigations) with hint ladders, indexed by `puzzles/index.md`
- `npcs/` -- named individual NPCs (any `entity-status`: hostile, friendly, convertible, party, neutral), indexed by `npcs/index.md`
- `factions/` -- group entities the player has a relationship with (corporations, cults, rebels, religions, social classes), indexed by `factions/index.md`
- `endings/` -- multiple-endings files indexed by `endings/index.md`; add-on endings live in `endings/kinship.md`, marked as add-on content

## Notes

- Localization-mechanism class: `map-system` (the player locates themselves by city district and timeline on the in-game map).
- Game-type signal: `procedural` (handcrafted plus procedurally generated city content, several parallel city timelines).
- Add-on content (Kinship) is marked per the marking rule stated in `sections/kinship.md`; `limitations.md` records that it was researched from public sources only.

## Architecture summary

Game-type label: procedural. Confirmed against the prior: each city timeline is a newly generated city, and the city mixes handcrafted and procedurally generated parts.
_source: https://pcgamer.com/games/strategy/heart-of-the-machine-review (PC Gamer review, 2026-03); https://www.gamepressure.com/games/heart-of-the-machine/z06a45 (gamepressure database page); GameData/Configuration/1_CityTimelineDoomType/CityTimelineDoomTypes.xml, 1_CityTimelineStartType/CityTimelineStartTypes.xml, 1_CityTimelineCrossover/CityTimelineCrossovers.xml and CityTimelineCrossovers_Ch2.xml, 1_TimelineGoal/TimelineGoals_L1.xml, _L2.xml, _L3.xml, _Side.xml (local game files, version 2.010) · capture: web_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Confirmed: 3 sources, 1 languages]

Localization-mechanism class: map-system. The player works on one in-game city map and locates themselves by district and timeline; no zone/travel table exists in the data folder listing.
_source: GameData/Configuration/ folder listing of table directories (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: nav_ [Single source -- verify · class:datamining]

The handbook states the city is disorienting and that the player always has guidance for missions out into the city.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: nav_ [Single source -- verify · class:datamining]

Chapter / area / mission list: six meta chapters in the data: id 0 Prologue, 1 Chapter One, 2 Chapter Two, 3 Chapter Three, 4 Chapter Four, 5 Chapter Five.
_source: GameData/Configuration/1_MetaChapter/MetaChapters.xml, 1_MetaResourceType/MetaResourceTypes.xml, 1_ResourceType/ResourceTypes.xml, ResourceTypes_Ch2.xml, StrategicResources.xml, StrategicResources_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: structure_ [Single source -- verify · class:datamining]

Alias set: "tutorial" for Prologue plus Chapter One in the developer FAQ (Early Access, 2025).
_source: https://steamcommunity.com/app/2001070/discussions/0/596265829152104456 (Steam developer FAQ, posted 2025-02-03, edited 2025-02-10) · capture: web_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: structure_ [Single source -- verify · class:official-pr]

Zone list: no zone structure to route through. The game has one city map made of 15 district types, which are map terrain categories rather than areas the player travels between: City Center, Secondary Civic Hub, Decrepit Part Of Town, Slum, Suburban, Industrial District, Commercial District, City Ward (id BasicDistrict), Military Base, Nuclear Silo, Nuclear Power Plant, Scientific Research, Comm Station, Spaceport, Ancient Ruins.
_source: GameData/Configuration/1_DistrictType/DistrictTypes.xml, 1_BuildingType/BuildingTypes.xml, 1_ExplorationSiteType/ExplorationSiteTypes_Early.xml and ExplorationSiteTypes_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: nav_ [Single source -- verify · class:datamining]

Chapter to zone mapping: not defined by the game. No table ties a chapter to a district.
_source: GameData/Configuration/ folder listing of table directories (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: structure_ [Single source -- verify · class:datamining]

Zone graph: none defined. The folder listing of the data tables holds no table named for zones, travel, waypoints or regions except `PathingRegionType`, `MajorLocationAggregationType` and `1_LocationActionType`, which are not opened here.
_source: GameData/Configuration/ folder listing of table directories (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: structure_ [Single source -- verify · class:datamining]

Source-language set: developer language English; shipped languages English, French, German, Spanish (Spain), Japanese, Simplified Chinese, Traditional Chinese, Korean, Brazilian Portuguese.
_source: https://steamdeckhq.com/game-reviews/heart-of-the-machine-early-access/ (Steam Deck HQ review) · capture: web_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:editorial-en]

Achievement stub count: 285 achievement entries parsed from the game's data file.
_source: GameData/Configuration/Achievement/Achievements.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:datamining]

Every entry carries an Epic set id and Epic XP, so this list is the game-defined list that both stores draw on. The Steam stats page lists 385 entries: these 285 base names (all present, none missing) plus 100 add-on entries, covered with the add-on content; it marks none hidden.
_source: GameData/Configuration/Achievement/Achievements.xml (local game files, version 2.010); https://steamcommunity.com/stats/2001070/achievements (Steam global achievements page) · capture: web_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 1 languages]

weapons: present. 138 equipment definitions in 11 files: android armor 10, android general augments 15, android specific augments 6, android weapons 57, mech armor 14, mech general augments 8, mech specific augments 1, mech weapons 0 (file empty), vehicle armor 5, vehicle general augments 7, vehicle weapons 15.
_source: GameData/Configuration/1_MachineUnitType/*.xml, 1_MachineVehicleType/MV_Vehicles.xml, 1_UnitEquipmentType/EQ_*.xml, 1_UnitEquipmentCollection/EQ_Colls.xml, 1_UnitEquipmentSuggestions/EQS_Main.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:datamining]

cartridges / ammo: No separate ammo type, but armor-piercing ammunition exists as consumables ("Small Caliber Armor-Piercing Rounds", "Large Bore Armor-Piercing Rounds") and as an android augment.
_source: GameData/Configuration/1_ResourceConsumable/ResourceConsumable_Basics.xml and Consumables_Ch2.xml (local game files, version 2.010); GameData/Configuration/1_MachineUnitType/*.xml, 1_MachineVehicleType/MV_Vehicles.xml, 1_UnitEquipmentType/EQ_*.xml, 1_UnitEquipmentCollection/EQ_Colls.xml, 1_UnitEquipmentSuggestions/EQS_Main.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:datamining]

consumables: present. 50 consumable items.
_source: GameData/Configuration/1_ResourceConsumable/ResourceConsumable_Basics.xml and Consumables_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:datamining]

crafting_materials: present. 181 resource types in the resource tables ResourceTypes (56) and ResourceTypes_Ch2 (76) plus strategic resources 19 and 30.
_source: GameData/Configuration/1_MetaChapter/MetaChapters.xml, 1_MetaResourceType/MetaResourceTypes.xml, 1_ResourceType/ResourceTypes.xml, ResourceTypes_Ch2.xml, StrategicResources.xml, StrategicResources_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:datamining]

abilities: present. Counts 39 abilities, 21 perks, 29 feats, 41 statuses.
_source: GameData/Configuration/1_AbilityType/*.xml, 1_ActorPerk/ActorPerk_General.xml, 1_ActorFeat/ActorFeats_General.xml, 1_ActorStatus/AStatuses_Basic.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:datamining]

upgrades: present. 199 machine projects (226 nested outcomes sit inside them), 466 unlocks, 12 research domains.
_source: GameData/Configuration/1_MachineProject/Projects_Ch0.xml, Projects_Ch1.xml, Projects_Ch1Alt.xml, Projects_Ch2.xml, Projects_Crossovers_Ch2.xml, Projects_PostApoc_Ch2.xml, Projects_T3s.xml, 1_MachineProjectCollection/MachineProjectCollections.xml (local game files, version 2.010); GameData/Configuration/1_Unlock/*.xml (17 files), 1_ResearchDomain/ResearchDomains.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:datamining]

support_items: present. 126 structure types and 247 building types with 306 variants.
_source: GameData/Configuration/1_MachineJob/*.xml (22 files), 1_MachineStructureType/StructureTypes.xml (local game files, version 2.010); GameData/Configuration/1_DistrictType/DistrictTypes.xml, 1_BuildingType/BuildingTypes.xml, 1_ExplorationSiteType/ExplorationSiteTypes_Early.xml and ExplorationSiteTypes_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:datamining]

builds: present. 34 unit types and 12 vehicle types.
_source: GameData/Configuration/1_MachineUnitType/*.xml, 1_MachineVehicleType/MV_Vehicles.xml, 1_UnitEquipmentType/EQ_*.xml, 1_UnitEquipmentCollection/EQ_Colls.xml, 1_UnitEquipmentSuggestions/EQS_Main.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:datamining]

## Add-on content

The Kinship add-on (released 2026-10-12) is covered separately and marked as add-on content; one base-game data table already carries a collection named "DLC1: Kinship".
_source: GameData/Configuration/1_MachineProject/Projects_Ch0.xml, Projects_Ch1.xml, Projects_Ch1Alt.xml, Projects_Ch2.xml, Projects_Crossovers_Ch2.xml, Projects_PostApoc_Ch2.xml, Projects_T3s.xml, 1_MachineProjectCollection/MachineProjectCollections.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:datamining]

## Optional content registry

| item | parent | unlock / access | window | status | tier |
|---|---|---|---|---|---|
| 15 exploration sites (Early file: Labor At The Reactor, Labor Amongst The Minerals, Casual Nanotech Lab Work, Munitions Depot Worker, Airport Warehouse Worker, Rummage Through SecForce Station, Tinker With Solar Panels, Lounge Around Barracks, Steal Crowd Control Tech; Chapter Two file: Chatting With PMC Guards, Friendly Neighborhood Farmhand, Examine High-Tension Cabling, Observe Brain Stimulation Experiments, Watch Human Fighting Sports, Appropriate Exoskeletons) | the city map | unlock: not stated | always available once the chapter file applies | [unlock-chain incomplete -- source unknown] | progression |
| 26 investigation types (8 Chapter One, 18 Chapter Two) | districts and buildings | Chapter file; styles named in puzzles/investigations.md | per investigation | [unlock-chain incomplete -- source unknown] | progression |
| 5 territory control flags | resource sites | build-menu flag, one of each type | always available | see the territory control section of mechanics.md | none |
| 28 timeline goals (goal files: Tier 1 file 14, Tier 2 file 3, Tier 3 file 2, side file 9 of which Interstellar Incident is tier 2) | per timeline | Tier 2 needs a Tier 1 goal, Tier 3 needs a Tier 2 goal | per timeline | see the city timelines section of mechanics.md | story |

_source: GameData/Configuration/1_ExplorationSiteType/ExplorationSiteTypes_Early.xml and ExplorationSiteTypes_Ch2.xml, 1_InvestigationType/InvestigationTypes.xml, 1_TerritoryControlType/TerritoryControlTypes.xml, 1_TimelineGoal/TimelineGoals_L1.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story_ [Single source -- verify · class:datamining]
