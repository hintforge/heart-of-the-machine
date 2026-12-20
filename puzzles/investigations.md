# Heart of the Machine -- Investigations

**status:** research-integrated
**last_reconciled:** 2026-12-19

How it works: an investigation is a site-based job; each type has a style that offers different ways to carry it out (sneak in with stealth units versus send a hacker). Local tables: 26 types (8 in Chapter One, 18 in Chapter Two) and the style texts.
_source: GameData/Configuration/1_InvestigationType/InvestigationTypes.xml and InvestigationTypes_Ch2.xml, 1_InvestigationStyle/InvestigationStyles.xml and InvestigationStyles_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:datamining]

Chapter One types: Examine Water Purification, Take Samples From Bovine Carcass, Take Samples From Fields, Take Samples From Factories, Find Factory With Daily Necessities, Find Warehouse With Furniture, Find Warehouse With Scandium, Secure Mech Pilot Software.
_source: GameData/Configuration/1_InvestigationType/InvestigationTypes.xml and InvestigationTypes_Ch2.xml, 1_InvestigationStyle/InvestigationStyles.xml and InvestigationStyles_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: structure_ [Single source -- verify · class:datamining]

Sampling takes time: bovine meat needs cells from specific parts of a cow; fields need samples from at least two kinds of crop; factories must be observed to build your own consumer products.
_source: GameData/Configuration/1_InvestigationType/InvestigationTypes.xml and InvestigationTypes_Ch2.xml, 1_InvestigationStyle/InvestigationStyles.xml and InvestigationStyles_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Single source -- verify · class:datamining]

Hospital infiltrations share one style, "Infiltrate Hospital": umbilicals from the childbirth ward, cadavers in the morgue, uterine replicators, and TPN stores, each feeding a Wastelander or lab project.
_source: GameData/Configuration/1_InvestigationType/InvestigationTypes.xml and InvestigationTypes_Ch2.xml, 1_InvestigationStyle/InvestigationStyles.xml and InvestigationStyles_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: item_ [Single source -- verify · class:datamining]

Other Chapter Two types: AGI Oerl Rescue, Lost Kids Heist ("The Prison Heist"), Liquid Metal Further Prison Breaks ("Another Prison Break"), Yinshi Umbilicals, Nath TPN, Examine Other Small Businesses, Meet With NCOs, Steal Corporate Records, Atca Bank Records, Search For Tower Bombers, Covert Inoculation Hacking, Steal Chemical Weapons, Water Purification Plant, Biomulch From Farms.
_source: GameData/Configuration/1_InvestigationType/InvestigationTypes.xml and InvestigationTypes_Ch2.xml, 1_InvestigationStyle/InvestigationStyles.xml and InvestigationStyles_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: structure_ [Single source -- verify · class:datamining]

Investigation styles for Chapter One match territory control: Daily Necessities factory, Furniture warehouse, Scandium warehouse, Water Purification Plant and Farm Biomulch each reappear as a territory control flag.
_source: GameData/Configuration/1_InvestigationType/InvestigationTypes.xml and InvestigationTypes_Ch2.xml, 1_InvestigationStyle/InvestigationStyles.xml and InvestigationStyles_Ch2.xml (local game files, version 2.010); GameData/Configuration/1_TerritoryControlType/TerritoryControlTypes.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: structure_ [Single source -- verify · class:datamining]

Handbook: blocked-by-clearance is a safety that stops units entering areas where they could be shot; switch the unit to Combat stance to override.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Single source -- verify · class:datamining]

Fighters, not only hackers: enemy hackers in stealth missions trigger alarms; killing an unaware suspicious hacker sets off an alarm and your infiltrator takes the damage, while in open combat missions hackers are only another enemy.
_source: https://steamcommunity.com/app/2001070/discussions/0/596265829152104456 (Steam developer FAQ, posted 2025-02-03, edited 2025-02-10); GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: web_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: enemy_ [Confirmed: 2 sources, 1 languages]

Exploration sites (15) are a sibling system: Labor At The Reactor, Labor Amongst The Minerals, Casual Nanotech Lab Work, Munitions Depot Worker, Airport Warehouse Worker, and others, unlock conditions are not stated in the table [unlock-chain incomplete -- source unknown].
_source: GameData/Configuration/1_DistrictType/DistrictTypes.xml, 1_BuildingType/BuildingTypes.xml, 1_ExplorationSiteType/ExplorationSiteTypes_Early.xml and ExplorationSiteTypes_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: low · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: structure_
