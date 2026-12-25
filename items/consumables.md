# Heart of the Machine -- Consumables

**status:** research-integrated
**last_reconciled:** 2026-12-25

Single-use items used through the Use Consumable Item ability. Local source: the consumable tables of the game data.

## Consumables

Cost example: Small Caliber Armor-Piercing Rounds cost 1 Mental Energy, 2 Prismatic Tungsten and 3000 Elemental Slurry; the effect stacks on one unit, and the game advises applying a maximum stack to a single unit.
_source: GameData/Configuration/1_ResourceConsumable/ResourceConsumable_Basics.xml and Consumables_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: build_ [Single source -- verify · class:datamining]

Prior-assumption correction: although no separate ammo type exists, armor-piercing rounds are the answer to armor plating, and the 2025 Steam demo feedback says three stacked shots for 3 AP felt too expensive.
_source: GameData/Configuration/1_ResourceConsumable/ResourceConsumable_Basics.xml and Consumables_Ch2.xml (local game files, version 2.010); https://steamcommunity.com/app/2001070/discussions/2/596265234378814559 (Steam demo feedback thread, 2025-01-27, developer reply) · capture: web_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: build_ [Confirmed: 2 sources, 1 languages]

Basic file: Small Caliber Armor-Piercing Rounds, Large Bore Armor-Piercing Rounds, Hackamajig, Microbuilder Cloud, Extraction Drone, Engine Drill, Weaponized Spiders, Weaponized Bees, Decrowner Drones, Toxic Cloud, Remote Demolish, Heavy Metal Injection, ID Scrub, Call In A Hit, Protection Order, Designate Coordinated Attack, Look In The Box, Throw The NanoSeed (four sizes), Stealth NanoSeed, NanoSeed Shard, Baurcorp Micro-Nuke, Vorsiber Mini-Nuke.
_source: GameData/Configuration/1_ResourceConsumable/ResourceConsumable_Basics.xml and Consumables_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: item_ [Single source -- verify · class:datamining]

Extracting versus destroying a transport ("Gained From Extraction" and "Gained When You Defeat" on its tooltip): extraction is one use of the Extraction Drone (1 Mental Energy, 1 Drone Frame) on an enemy vehicle, through Use Consumable Item on a drone-launcher vehicle (the Delivery Craft is one; androids cannot launch it). The launcher's Drone Quality must be at least the target's Drone Resistance (Delivery Craft 230; Large Economic Transport 60 to 80). It pays at once, works once per vehicle, and does not destroy the target; when the status ends the target's health is multiplied by 0.7. Destroying it afterwards still pays the defeat reward, which needs physical damage from your side or, for this transport, incapacitation. The drone counts as an attack.
_source: GameData/Configuration/1_ResourceConsumable/ResourceConsumable_Basics.xml, 1_NPCUnitType/NPC_Civilians.xml, 1_MachineVehicleType/MV_Vehicles.xml, 1_ActorBadge/ActorBadges_General.xml, CodeMain/HotMCore/src/Logic/Tables/NPCs/NPCUnits/NPCUnitType.cs, EC_ItemDirectUse.cs (local game files, version 2.010, read 2026-12-21; not tested in play) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: item_ [Single source -- verify · class:datamining]

Extraction yield: where the payout lands in the tooltip range depends on the launcher's Engineering Skill. The position is half of (Engineering / 500): 0 is the bottom of the range, and Engineering 1,000 reaches the top. Below 500 a small random swing applies and the payout stays under the midpoint; above 500 it goes past the midpoint, so a stronger launcher or engineering upgrades keep raising it. For the Large Economic Transport (tooltip 5001 to 6440 Wealth) a Delivery Craft (Engineering 130) gets about 5,150 to 5,225, and Engineering 680 gets about 5,980. Defeat pays a random 2002 to 3330 Wealth.
_source: NPCUnitType.cs (OnHalfExtraction_FromTurnThread), 1_GMathInt/GMathInts_Basic.xml, 1_NPCUnitType/NPC_Civilians.xml, 1_MachineVehicleType/MV_Vehicles.xml, 1_UpgradeInt/IUP_DirectUnits.xml, IntRange in ArcenUniversal.dll (local game files, version 2.010, read 2026-12-21; not tested in play) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: item_ [Single source -- verify · class:datamining]

Extraction Drone availability: it is not unlocked in Chapter One. The only grant in the data and shipped code is the automatic "Enemy Excavation" unlock at Chapter Two. The Chapter One project "Scandium Acquisition" lists the drone as a suggested item but does not grant it, and it does not need it: its goal is only to hold enough scandium.
_source: GameData/Configuration/1_Unlock/Unlock_Consumables.xml, 1_MachineProject/Projects_Ch1.xml, CodeExternal Projects_ChapterOne.cs (Ch1_MIN_Scandium), and one local save read 2026-12-21 (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: item_ [Single source -- verify · class:datamining]

The badge consumables Sprinter, Wizard, Wall and Intimidating Shadow create hero unit badges.
_source: GameData/Configuration/1_ResourceConsumable/ResourceConsumable_Basics.xml and Consumables_Ch2.xml (local game files, version 2.010); GameData/Configuration/Achievement/Achievements.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: build_ [Single source -- verify · class:datamining]

Unlock chains: 22 plus 22 consumables unlocks; for example "NanoSeed Ready For Use" appears four times for different NanoSeed sizes, and "Covert Inoculation", "Humane Trap", "Wealth Trap", "Poverty Trap" are Chapter Two entries.
_source: GameData/Configuration/1_Unlock/*.xml (17 files), 1_ResearchDomain/ResearchDomains.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: item_ [Single source -- verify · class:datamining]

Chapter Two file: Animate Office Equipment, Fresh Identity, Skystreak Armor-Piercing Missiles, capture drones (Animal, High-Class, Working-Class, Slum Rescue, Torment), Saber Bees, Sprinter, Wizard, Wall, Intimidating Shadow, Monster Bait, Corrosive Network Packets, Weaponized Panic, Weaponized Vice, Anti-Aklitoxin Injector Drone, Launch M.NEAT Warheads, Legacy Hacking Package, Ground-Penetrating Missile, Novichok-17 Rocket, Engulf.
_source: GameData/Configuration/1_ResourceConsumable/ResourceConsumable_Basics.xml and Consumables_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: item_ [Single source -- verify · class:datamining]

### A late use for the Legacy Hacking Package

A Legacy Hacking Package can take over a space nations battleship while it is in the atmosphere. Only Souldroids can use it, for 1 Mental Energy a time. Each use adds half of that unit's hacking skill to a counter on the ship; when the counter reaches 512 the ship is yours as the Captured Battleship. You also get two vehicle capacity upgrades, and the ship becomes the new seat of your mind: if it dies, so do you. It works once; the package disappears afterwards, because the space nations fix their androids.
_source: GameData/Configuration/1_ResourceConsumable/Consumables_Ch2.xml, 1_ActorStatus/AStatuses_Basic.xml, 1_MachineVehicleType/MV_Vehicles.xml; CodeExternal EC_ItemDirectUse.cs (local game files, version 2.010, read 2026-12-25; not tested in play) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · vector: item_ [Single source -- verify · class:datamining]

Hard-won knowledge: Oxygen Bomb needs a bunker of liquid oxygen detonated beside an enemy.
_source: GameData/Configuration/Achievement/Achievements.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: build · achievement: OXYGEN_BOMB · achievement-hidden: no · trigger_type: discovery_ [Single source -- verify · class:datamining]

Hard-won knowledge: Kill It With Fire needs the flamethrower against giant spiders.
_source: GameData/Configuration/Achievement/Achievements.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · vector: build · achievement: KILL_IT_WITH_FIRE · achievement-hidden: no · trigger_type: threshold_ [Single source -- verify · class:datamining]
