# Heart of the Machine -- Cohort groups, deals and missions

**status:** research-integrated
**last_reconciled:** 2026-12-24

The cohort groups, the 13 deals with their costs and benefits, and the missions and city events. Local source: the cohort, deal, mission and event tables.

## NPC cohorts, deals, missions and events

220 cohorts in 36 groups; the largest are Gang (54), Federated Corporation (18), Space Nations (14), Militant Rebels (14), Exo Corps (11), Vorsiber Atomic B (11), Law Firm (9) and PMC (7). No cohort has a standing number; how one turns on you is in `mechanics.md` (the paragraphs on cohort anger).
_source: GameData/Configuration/1_NPCCohort/NPCCohorts_Criminal.xml, GameData/Configuration/1_NPCCohort/NPCCohorts_Corporations.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: mechanic_ [Single source -- verify · class:datamining]

13 deals (NPCDeal_Ch1 and NPCDeal_Ch2): each names a related cohort, a maximum level (5 in the rows read), a cost or income per turn, and a benefit; deals are started by project outcomes (`deal_to_start_N`) or events.
_source: GameData/Configuration/1_NPCDeal/NPCDeal_Ch1.xml, GameData/Configuration/1_NPCDeal/NPCDeal_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: mechanic_ [Single source -- verify · class:datamining]

3 missions (for example the Chapter Two Oerl AGI researchers mission).
_source: GameData/Configuration/1_NPCMission/NPCMissions_Ch2.xml, GameData/Configuration/1_NPCMission/NPCMissions_Ch0AndCh1.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: mechanic_ [Single source -- verify · class:datamining]

514 city events in event files such as Contemplation, MinorOpportunities, NEV, PressurePoints, Shortcuts and StreetSense; their `gate_by_city` minimum chapters are 0 (about 230), 1 (about 40), 2 (about 120), 3 (6) and 99 (2, never reached).
_source: GameData/Configuration/1_NPCEvent/NPCEvents_Contemplation_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: mechanic_ [Single source -- verify · class:datamining]

### Deal table

| deal (id) | cohort | max level | cost per turn (base +per level) | benefit | how it starts | stage | tier |
|---|---|---|---|---|---|---|---|
| Greens For The Underclass (`Ch1_Underclass_Greens`) | Sheltered Humans | 5 | 5000 Hydroponic Greens (+3000/level) | +20 ActorArgumentAttackPower per level (base 50) for Souldroids | project "Securing Food" outcome Greens; project "Securing Food" outcome Both; project "Open Pantry" outcome Greens | Chapter One | none |
| Meat For The Underclass (`Ch1_Underclass_Meat`) | Sheltered Humans | 5 | 3700 Vat-Grown Meat (+1900/level) | +15 ActorHP per level (base 15) for CombatAndroids | project "Securing Food" outcome Meat; project "Securing Food" outcome Both; project "Open Pantry" outcome Meat | Chapter One | none |
| Canned Protein For The Underclass (`Ch1_Underclass_CannedProtein`) | Sheltered Humans | 5 | 7000 Canned Protein (+6000/level) | +20 UnitIntimidation per level (base 50) for CombatAndroids | project "Securing Food" outcome Cannery; project "Open Pantry" outcome Cannery | Chapter One | none |
| Some Water For The Underclass (`Ch1_Underclass_SomeWater`) | Sheltered Humans | 5 | 4200 Filtered Water (+3700/level) | +1 ActorMoveRange per level (base 3) for CombatAndroids | project "Securing Water" outcome Some; project "Water Supplier" outcome Some | Chapter One | none |
| More Water For The Underclass (`Ch1_Underclass_MoreWater`) | Sheltered Humans | 5 | 8900 Filtered Water (+5200/level) | +1 AttackRange per level (base 2) for CombatAndroids | project "Securing Water" outcome More; project "Water Supplier" outcome More | Chapter One | none |
| Meals For Fugitives (`Ch2_AGI_Meals`) | Fugitive AGI Researchers | 1 | 180 Filtered Water (+10/level), 260 Hydroponic Greens (+10/level), 140 Vat-Grown Meat (+10/level) | +6 ActorPower per level (base 15) for Dynadroids | project "Help The AGI Researchers" outcome Sole | Chapter Two | progression |
| Vitamin Water For The Nomad Families (`Ch1_NomadFamilies_VitaminWater`) | Nomad Families | 5 | 8900 Vitamin Water (+5200/level) | +5 ActorEngineeringSkill per level (base 10) for Souldroids | project "Vitamin Water For Nomads" outcome Sole | Chapter Two | progression |
| Donuts By Danver (`Ch2_Military_Donuts`) | Danver Donuts | 5 | 39 Wealth (+31/level) / income 50000 Donuts By Danver (+41000/level) | +10 UnitStrength per level (base 20) for Oxdroids | event "Military Donut Shop" (min chapter 0) | Chapter Two | progression |
| Donuts By Hudson (`Ch2_SecForce_Donuts`) | Hudson Donuts | 5 | 38 Wealth (+31/level) / income 50000 Donuts By Hudson (+40000/level) | +10 UnitStrength per level (base 20) for Oxdroids | event "SecForce Donut Shop" (min chapter 0) | Chapter Two | progression |
| Cult Paper (`Ch2_EleusinianDailyNecessities`) | Eleusinian Mysteries | 16 | 500 Wealth (+2000/level) / income 50000 Daily Necessities (+100000/level) | + per level (base) for | event "Cult Paper" (min chapter 2) | Chapter Two | progression |
| Anthroneuroweave For Rebels (`Ch2_RebelAnthroneuroweave`) | Vox Populi | 5 | 2997 Anthroneuroweave (+1000/level) | +5 UnitCognition per level (base 10) for Souldroids | project "Rebel Anthroneuroweave" outcome Sole | Chapter Two | progression |
| BrainPals For Sale (`Ch2_SyndicateBrainPals`) | Exotic Importers | 5 | 2997 BrainPal (+1000/level) / income 239760 Wealth (+80000/level) | +40 UnitHackingSkill per level (base 50) for Souldroids | project "Ship BrainPals" outcome Sole | Chapter Two | progression |
| Meals For Fugitives (`Ch2_SpaceNationFugitives_Meals`) | Space Nation Fugitives | 1 | 966 Filtered Water (+10/level), 966 Gristloaf (+100/level) | + per level (base) for | project "Space Nation Fugitives" outcome Sole | Chapter Two | late-game |

_source: GameData/Configuration/1_MachineProject/Projects_Ch1.xml, GameData/Configuration/1_NPCDeal/NPCDeal_Ch1.xml, GameData/Configuration/1_NPCDeal/NPCDeal_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game_ [Single source -- verify · class:datamining]

### Cohort table

| cohort group (id) | cohorts | files | events tied to a cohort in this group | tier |
|---|---|---|---|---|
| Gang | 54: Wolverines, Will Of The People, Freedogs, Syber Mob, Neon Dreamers (+49 more) | NPCCohorts_Criminal.xml | 0 | progression |
| FederatedCorporation | 18: Shuso Corrections, Falsom Detention, Arkor Nexus, Espia Telecom, Tark Defense Systems (+13 more) | NPCCohorts_Corporations.xml | 17 | progression |
| SpaceNations | 14: Space Nation Strike Force, Space Nation Fugitives, Mysterious Signal, STATION, Heron (+9 more) | NPCCohorts_Others.xml | 5 | late-game |
| MilitantRebels | 14: Antico, Featherstone Group, NOAI, Individualists, Utopians (+9 more) | NPCCohorts_Rebels.xml | 8 | progression |
| ExoCorps | 11: Ectothracity, Calgartek, Soto Heavy Industries, Caralla Dynamics, Anahuacom (+6 more) | NPCCohorts_Exocorps.xml | 2 | progression |
| VorsiberAtomic_B | 11: Vorsiber Enforcement, Vorsiber Logistics, Rogue Researchers, Vorsiber AGI Authority, Vorsiber Cryonics (+6 more) | NPCCohorts_Megacorp.xml | 50 | progression |
| LawFirm | 9: Malkovich, Malkovich, and Malkovich, Bronson, Huell, and Forrester, Tort Legal, Howard and Gert, Wilson, Avery, and Quest (+4 more) | NPCCohorts_Others.xml | 0 | progression |
| PrivateMilitaryContractor | 7: Blackloop, Optum Strike, National Group, Industrial Defense Force, Anarcho Securities (+2 more) | NPCCohorts_Others.xml | 2 | progression |
| PlayerMachineForces | 6: Yourself, Your Troops, Converted Troops, Your Automated Workers, Your Hired Criminals (+1 more) | NPCCohorts_Player.xml | 229 | progression |
| Animals | 6: Pets, Feral Animals, Wild Animals, Working Animals, Uplifted Animals (+1 more) | NPCCohorts_Player.xml | 0 | progression |
| ScientistClass | 6: Researchers, Clinicians, Lawyers, Professors, Engineers (+1 more) | NPCCohorts_SocialClasses.xml | 0 | progression |
| CriminalSyndicate | 5: Exotic Importers, Golden Pyramid, Crimson Cloud, Danver Donuts, Hudson Donuts | NPCCohorts_Criminal.xml | 3 | progression |
| Underclass | 5: Sheltered Humans, Homo Grandien, Homeless, Prisoners, Terrified Citizens | NPCCohorts_Player.xml; NPCCohorts_SocialClasses.xml | 0 | progression |
| WorkingClass | 5: Office Workers, Creatives, Merchandisers, Assistants, Lower Suburbanite | NPCCohorts_SocialClasses.xml | 3 | progression |
| UneducatedClass | 5: Skilled Trades, Apprentice Trades, Menial Laborers, Indignant Citizens, Lower-Class Rioters | NPCCohorts_SocialClasses.xml | 2 | progression |
| MetaphysicalCult | 3: Eleusinian Mysteries, Church Of The Beyond, Prophets Of Insight | NPCCohorts_Cults.xml | 1 | progression |
| OccultCult | 3: Heralds Of The Ascension, Order Of Ruin, Commune Of Night | NPCCohorts_Cults.xml | 0 | progression |
| PoliticalCult | 3: Children Of Gaia, The Marked Paragons, Long Live Death | NPCCohorts_Cults.xml | 0 | progression |
| DeliveryService | 3: Upscale Package Service, Vorsiber Express, RoofDash | NPCCohorts_Others.xml | 0 | progression |
| HumanAllies | 3: The Wormhole Task Force, Your Scientist Friends, Your Citizens | NPCCohorts_Player.xml | 17 | progression |
| PacifistRebels | 3: The Bleeding Eye, Nomad Families, Wastelanders | NPCCohorts_Rebels.xml | 15 | progression |
| Veilism | 3: Veilism Traditional Dogmatists, Veilism Benevolent Order, Veilism Unorthodox Revealers | NPCCohorts_Religions.xml | 0 | progression |
| Nurturism | 3: Humanist Flourishers, Nurturist Exalters, Nurturist Pruners | NPCCohorts_Religions.xml | 3 | progression |
| ManagerialClass | 3: High Administrators, Middle Management, Team Leaders | NPCCohorts_SocialClasses.xml | 0 | progression |
| CultOfPersonality | 2: Dyeni's Chosen, Sect Of The Nine Oaths | NPCCohorts_Cults.xml | 0 | progression |
| OtherSapientMachines | 2: LAKE, Talkie | NPCCohorts_Player.xml | 12 | progression |
| Solarism | 2: Orthodox Hardliner Solarists, Solarism Reformists | NPCCohorts_Religions.xml | 0 | progression |
| Spirology | 2: Moderate Spirologists, Paradoxical Spirologists | NPCCohorts_Religions.xml | 0 | progression |
| OriginalistWorldTemple | 2: Orthodox Originalists, Originalist Extremists | NPCCohorts_Religions.xml | 0 | progression |
| CoalitionOfFreeholdCorps | 1: Siberian Defense League | NPCCohorts_Corporations.xml | 0 | progression |
| VorsiberAtomic | 1: Vorsiber Civic Authority | NPCCohorts_Megacorp.xml | 0 | progression |
| GoleriExpeditionary | 1: Military Noncoms | NPCCohorts_Megacorp.xml | 0 | progression |
| ActivistAllies | 1: Fugitive AGI Researchers | NPCCohorts_Player.xml | 10 | progression |
| LostMachineForces | 1: Disconnected Parts | NPCCohorts_Player.xml | 0 | progression |
| UnknownAllegiance | 1: Lone Robot | NPCCohorts_Player.xml | 0 | progression |
| EspiaTelecom | 1: Middle Management | NPCCohorts_SocialClasses.xml | 0 | progression |

_source: GameData/Configuration/1_NPCCohort/NPCCohorts_Criminal.xml, GameData/Configuration/1_NPCCohort/NPCCohorts_Corporations.xml, GameData/Configuration/1_NPCCohort/NPCCohorts_Others.xml, GameData/Configuration/1_NPCCohort/NPCCohorts_Rebels.xml, GameData/Configuration/1_NPCCohort/NPCCohorts_Exocorps.xml, GameData/Configuration/1_NPCCohort/NPCCohorts_Megacorp.xml, GameData/Configuration/1_NPCCohort/NPCCohorts_Player.xml, GameData/Configuration/1_NPCCohort/NPCCohorts_SocialClasses.xml, GameData/Configuration/1_NPCCohort/NPCCohorts_Cults.xml, GameData/Configuration/1_NPCCohort/NPCCohorts_Religions.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:datamining]
