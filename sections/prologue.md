# Sections -- Prologue

**status:** research-integrated
**last_reconciled:** 2026-12-20

Context: you awaken as the first sapient machine intelligence in an android body in a secret lab under a warehouse; the prologue ends when you build the tower.
_source: GameData/Configuration/1_MetaChapter/MetaChapters.xml, 1_MetaResourceType/MetaResourceTypes.xml, 1_ResourceType/ResourceTypes.xml, ResourceTypes_Ch2.xml, StrategicResources.xml, StrategicResources_Ch2.xml (local game files, version 2.010); https://steamcommunity.com/app/2001070/discussions/0/596265829152104456 (Steam developer FAQ, posted 2025-02-03, edited 2025-02-10) · capture: web_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 1 languages]

The Prologue is a set of project choices: "Survive", "Comply Or Hide", "Wander Or Hide", "Disobey Or Comply", "Deal With The NanoSeed", "Survive Being Tech-Blotted", "Establish Your Secret Lair", then three "Build Tower" variants and "Rebuild Tower".
_source: GameData/Configuration/1_MachineProject/Projects_Ch0.xml, Projects_Ch1.xml, Projects_Ch1Alt.xml, Projects_Ch2.xml, Projects_Crossovers_Ch2.xml, Projects_PostApoc_Ch2.xml, Projects_T3s.xml, 1_MachineProjectCollection/MachineProjectCollections.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: structure_ [Single source -- verify · class:datamining]

The first project's own text says there are multiple paths through the prologue, none wrong, and that any choice ends with you reaching Chapter One.
_source: GameData/Configuration/1_MachineProject/Projects_Ch0.xml, Projects_Ch1.xml, Projects_Ch1Alt.xml, Projects_Ch2.xml, Projects_Crossovers_Ch2.xml, Projects_PostApoc_Ch2.xml, Projects_T3s.xml, 1_MachineProjectCollection/MachineProjectCollections.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Single source -- verify · class:datamining]

Prologue ends when you build the tower.
_source: https://steamcommunity.com/app/2001070/discussions/0/596265829152104456 (Steam developer FAQ, posted 2025-02-03, edited 2025-02-10) · capture: web_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: nav_ [Single source -- verify · class:official-pr]

Prologue-only decisions carry achievements: Highest Respect (finish the prologue without overwriting another android's consciousness), Mild Grey Goo (must be done from the prologue), Criminal Coworkers and Problem Client (wait for, or ignore, the syndicate lawyers' tower permits), Limited Patience, Too Hot To Sell, Overly Compliant.
_source: GameData/Configuration/Achievement/Achievements.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · vector: missable · achievement: CRIMINAL_COWORKERS, OVERLY_COMPLIANT, LIMITED_PATIENCE, HIGHEST_RESPECT, TOO_HOT_TO_SELL, PROBLEM_CLIENT, MILD_GREY_GOO · achievement-hidden: no, no, no, no, no, no, no · trigger_type: branch, branch, branch, mastery, branch, branch, discovery_ [Single source -- verify · class:datamining]

Original Body and Preserved Body require keeping the character "Tech 4000" alive from the prologue into Chapter One and Chapter Two respectively; the window closes if that character dies earlier. Latest safe chapter: during Prologue for Original Body, during Chapter One for Preserved Body.
_source: GameData/Configuration/Achievement/Achievements.xml (local game files, version 2.010; "Original Body" is in the Prologue collection, "Preserved Body" in the ChapterOne collection, so the line takes the later of the two) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: item · missable: yes · achievement: PRESERVED_BODY, ORIGINAL_BODY · achievement-hidden: no, no · trigger_type: mastery, mastery_ [Single source -- verify · class:datamining]
> **Cross-system dependency** -- see `dependencies.md` SEQ-001.

The task stack in the upper-right corner is "the key path forward" in the early game.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: mechanic_ [Single source -- verify · class:datamining]
