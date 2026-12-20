# Heart of the Machine -- Machine projects, deals, contacts and unlocks

**status:** research-integrated
**last_reconciled:** 2026-12-19

Campaign projects, deals with NPC cohorts, key contacts, unlocks and research domains. Local source: the project, deal, unlock and research tables. Role: overview by family. The deal table is in [cohorts_and_deals.md](../factions/cohorts_and_deals.md), the project and research-domain tables in [projects.md](projects.md), and the unlock rows in [unlocks.md](unlocks.md); kept as separate entry points on purpose.

## NPC cohorts and deals

Deals (13): five Chapter One deals and eight Chapter Two deals. Every deal, with its cost, benefit and what starts it, is a row of the deal table in [cohorts_and_deals.md](../factions/cohorts_and_deals.md), which is the one place they are listed.
_source: GameData/Configuration/1_NPCCohort/*.xml (10 files), 1_NPCCohortGroup/NPCCohortGroups.xml, 1_NPCDeal/NPCDeal_Ch1.xml and NPCDeal_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: item_ [Single source -- verify · class:datamining]

## Key contacts and dialog

Blackloop Wetwork Expert: killing him is achievement No Hesitation; calling in the insta-kill hit on a squad is Call The Expert.
_source: GameData/Configuration/Achievement/Achievements.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: item · entity: blackloop_wetwork_expert · entity-status: convertible · entity-hidden: yes · achievement: CALL_THE_EXPERT, NO_HESITATION · achievement-hidden: no, no · trigger_type: discovery, discovery_ [Single source -- verify · class:datamining]
> see npcs/blackloop_wetwork_expert.md for full summary

Achievement Intelligence Network Spared records two normally-killed contacts saved by an ally from another timeline.
_source: GameData/Configuration/Achievement/Achievements.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · vector: missable · entity: black_market_tradesman, black_market_assistant · entity-status: convertible · entity-hidden: yes · achievement: INTELLIGENCE_NETWORK_SPARED · achievement-hidden: no · trigger_type: discovery_ [Single source -- verify · class:datamining]
> see npcs/black_market_tradesman.md for full summary
> see npcs/black_market_assistant.md for full summary

Achievement Nurturism Schism Prevented records an ally from another timeline brokering peace between Nurturism sects.
_source: GameData/Configuration/Achievement/Achievements.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · vector: missable · entity: nurturism · entity-hidden: yes · achievement: NURTURISM_SCHISM_PREVENTED · achievement-hidden: no · trigger_type: discovery_ [Single source -- verify · class:datamining]
> see factions/nurturism.md for full summary

Dialog choices matter beyond the scene: the vigilante conversations feed three story achievements (Maximum Apathy, The Hated Foe, Born From A Wish) and the goal Advocate Encounter.
_source: GameData/Configuration/Achievement/Achievements.xml (local game files, version 2.010); GameData/Configuration/1_CityTimelineDoomType/CityTimelineDoomTypes.xml, 1_CityTimelineStartType/CityTimelineStartTypes.xml, 1_CityTimelineCrossover/CityTimelineCrossovers.xml and CityTimelineCrossovers_Ch2.xml, 1_TimelineGoal/TimelineGoals_L1.xml, _L2.xml, _L3.xml, _Side.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · vector: missable · achievement: BORN_FROM_A_WISH, MAXIMUM_APATHY, THE_HATED_FOE · achievement-hidden: no, no, no · trigger_type: branch, branch, branch_ [Single source -- verify · class:datamining]

## Machine projects

First tier (Chapter One) projects with their cohort: Start An Empire, Initial Construction, Weapons And Armor, Grand Theft Aero, Command Mode, Neuroweave Factories, Securing Food (Sheltered Humans), Open Pantry, Securing Water, Water Supplier (Homeless), Take Down A Cruiser, Steal Prismatic Tungsten, Scandium Acquisition, Looting Scandium, Novel Aircraft, Improved Apartments, Building A Better Brain, Flying Factories, Flexible Airspace, Securing Alumina, Exponential Power Growth.
_source: GameData/Configuration/1_MachineProject/Projects_Ch0.xml, Projects_Ch1.xml, Projects_Ch1Alt.xml, Projects_Ch2.xml, Projects_Crossovers_Ch2.xml, Projects_PostApoc_Ch2.xml, Projects_T3s.xml, 1_MachineProjectCollection/MachineProjectCollections.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: structure_ [Single source -- verify · class:datamining]

Every project has an owner cohort: most are "Yourself", the rest tie to groups such as Homeless, Sheltered Humans, LostGen, Wastelanders, Fugitive AGI Researchers, Oerl Integrated, Military Noncoms.
_source: GameData/Configuration/1_MachineProject/Projects_Ch0.xml, Projects_Ch1.xml, Projects_Ch1Alt.xml, Projects_Ch2.xml, Projects_Crossovers_Ch2.xml, Projects_PostApoc_Ch2.xml, Projects_T3s.xml, 1_MachineProjectCollection/MachineProjectCollections.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: structure_ [Single source -- verify · class:datamining]

Intelligence Class projects are the chapter gates: "Reach Intelligence Class 3" (two variants) and "Reach Intelligence Class 4".
_source: GameData/Configuration/1_MachineProject/Projects_Ch0.xml, Projects_Ch1.xml, Projects_Ch1Alt.xml, Projects_Ch2.xml, Projects_Crossovers_Ch2.xml, Projects_PostApoc_Ch2.xml, Projects_T3s.xml, 1_MachineProjectCollection/MachineProjectCollections.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: nav_ [Single source -- verify · class:datamining]

Files and sizes: Projects_Ch0 12, Projects_Ch1 31, Projects_Ch1Alt 14, Projects_Ch2 105, Projects_Crossovers_Ch2 1, Projects_PostApoc_Ch2 17, Projects_T3s 19 (total 199).
_source: GameData/Configuration/1_MachineProject/Projects_Ch0.xml, Projects_Ch1.xml, Projects_Ch1Alt.xml, Projects_Ch2.xml, Projects_Crossovers_Ch2.xml, Projects_PostApoc_Ch2.xml, Projects_T3s.xml, 1_MachineProjectCollection/MachineProjectCollections.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: structure_ [Single source -- verify · class:datamining]

Collections: All, Prologue, Chapter One, Chapter Two, From Pressure Points, All Later Chapters, Post-Apocalyptic, Crossover, Tier 3 Goals, and one further collection for add-on content.
_source: GameData/Configuration/1_MachineProject/Projects_Ch0.xml, Projects_Ch1.xml, Projects_Ch1Alt.xml, Projects_Ch2.xml, Projects_Crossovers_Ch2.xml, Projects_PostApoc_Ch2.xml, Projects_T3s.xml, 1_MachineProjectCollection/MachineProjectCollections.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: structure_ [Single source -- verify · class:datamining]

Chapter Two lines: a business line ("Design Commercial VR Pods", "Test Commercial VR Pods", "VR Pod Revisions", "Grand Opening", "Influencer Marketing", "Company Growth", "Company Plateau"), a cult line ("Spread The Word", "Build A Temple Of Minds"), a cyberocracy line ("Found A Cybercratic Haven", "Secure Your Cybercratic Haven"), and an apocalypse-only file ("Survive This Apocalypse", "Probe The Titan", "Hack The Titan", "Fungal Computing").
_source: GameData/Configuration/1_MachineProject/Projects_Ch0.xml, Projects_Ch1.xml, Projects_Ch1Alt.xml, Projects_Ch2.xml, Projects_Crossovers_Ch2.xml, Projects_PostApoc_Ch2.xml, Projects_T3s.xml, 1_MachineProjectCollection/MachineProjectCollections.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: structure_ [Single source -- verify · class:datamining]

## Unlocks and research domains

Unlock files and counts: Abilities 11, Androids 20, Androids Ch2 5, Concepts 31, Concepts Ch2 3, Consumables 22, Consumables Ch2 22, Equipment 109, Jobs 57, Jobs Ch2 120, Jobs PostApoc Ch2 16, Mechs 8, Mechs Ch2 6, Resources 13, Resources Ch2 7, Structures 4, Vehicles 12.
_source: GameData/Configuration/1_Unlock/*.xml (17 files), 1_ResearchDomain/ResearchDomains.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: structure_ [Single source -- verify · class:datamining]

Example chain: the unlock "Network Expansion" gates the Network Range Extender job; "Mission Handler", "Old-School Phreaker" and "Invasive Procedures" sit in the abilities unlock file.
_source: GameData/Configuration/1_Unlock/*.xml (17 files), 1_ResearchDomain/ResearchDomains.xml (local game files, version 2.010); GameData/Configuration/1_MachineJob/*.xml (22 files), 1_MachineStructureType/StructureTypes.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: item_ [Single source -- verify · class:datamining]

Research domains (12): each is a row of the research-domain table in [projects.md](projects.md), which is the one place they are listed.
_source: GameData/Configuration/1_Unlock/*.xml (17 files), 1_ResearchDomain/ResearchDomains.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: structure_ [Single source -- verify · class:datamining]

Fresh designs: "Inventing Novel Androids/Vehicles" entries mark your first non-human-derived classes; the unlock file has reverse-engineered mech unlocks for the Machinist, Panther, Diplomat and Convicter designs.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010); GameData/Configuration/1_Unlock/*.xml (17 files), 1_ResearchDomain/ResearchDomains.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: item_ [Single source -- verify · class:datamining]

Unlock chains for specific equipment pieces beyond the first link are not stated in the tables, so most equipment unlocks carry [unlock-chain incomplete -- source unknown].
_source: GameData/Configuration/1_Unlock/*.xml (17 files), 1_ResearchDomain/ResearchDomains.xml (local game files, version 2.010) · capture: manual_paste · confidence: low · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: item_

Dialog and flag gates: Android and Resource unlocks wait on dialog completions such as Ch1_AGIResearcherWarning3, Ch1_AGIResearcherComputronium3 and Ch1_ShelteredDailyNeeds2; a Vehicles unlock waits on the city flag HasEstablishedShellCompany, a Structures unlock on HasFiguredOutConstruction, eight Chapter Two job unlocks on VorsiberCededThingsToCyberocracy.
_source: GameData/Configuration/1_Unlock/*.xml (17 files), 1_ResearchDomain/ResearchDomains.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: nav_ [Single source -- verify · class:datamining]
