# Heart of the Machine -- Structures, jobs, districts and territory control

**status:** research-integrated
**last_reconciled:** 2026-12-20

What you can build, what each job does, the city's districts and buildings, and territory control flags. Local source: the job, structure, district, building and territory tables. Role: overview by family. The full structure and job tables are in [structures.md](structures.md) and [jobs.md](jobs.md); kept as separate entry points on purpose.

## Jobs and structures

A job record states its host structure, cost, install time and unlock gate. Example: Coprocessor needs a Hidden Room, 3 MindAnnex internal robots, 4000 Microbuilders, installs in 4 turns and is locked until the unlock "Energized Mind".
_source: GameData/Configuration/1_MachineJob/*.xml (22 files), 1_MachineStructureType/StructureTypes.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: item_ [Single source -- verify · class:datamining]

Job classes in the data: Networking, Gathering, Mining, Refinery, Mainframe, Computing, Factory, Electrical, Hydrology, Nutrition, Housing, AnimalHusbandry, Military, Maintenance, HumanWorksite, SimpleStorage, VolatileStorage.
_source: GameData/Configuration/1_MachineJob/*.xml (22 files), 1_MachineStructureType/StructureTypes.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: structure_ [Single source -- verify · class:datamining]

Common jobs: computing: Coprocessor.
_source: GameData/Configuration/1_MachineJob/*.xml (22 files), 1_MachineStructureType/StructureTypes.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: item_ [Single source -- verify · class:datamining]

More common jobs (gates in `items/jobs.md`; Mycomulcher is held here at the tier of its structure row, `items/structures.md`): Network Range Extender, Point-To-Point Microwave, Slurry Spiders, Slurry Mine, Microbuilder Mini-Fab to Industrial Microbuilder Fab, Mycomulcher; computing: Computronium Refinery, Tower Mainframe, VR Cradle Factory, VR Cafe.
_source: GameData/Configuration/1_MachineJob/*.xml (22 files), 1_MachineStructureType/StructureTypes.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: item_ [Single source -- verify · class:datamining]

Structure types (126) include Massive, Large and Medium Structure, Bunker, Relay, Long Distance Relay, Machine Android Tower, Machine Cabinet, Machine Lab, Machine Kiosk, Machine Digsite, False Bamboo/Pine/Maple (disguise), Hidden Room, Hollowed-Out Building, Network Tower and Secondary Tower.
_source: GameData/Configuration/1_MachineJob/*.xml (22 files), 1_MachineStructureType/StructureTypes.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: structure_ [Single source -- verify · class:datamining]

Food and water: Well And Cistern, Well And Filter, Compact Water Filter, Water Filtration Tower, Bovine Replicator, Protein Vat, Hydroponic Tower, plus Chapter Two Murnong Patch, TPN Refinery, Meal Kit Assembler, Meal Distribution Storefront.
_source: GameData/Configuration/1_MachineJob/*.xml (22 files), 1_MachineStructureType/StructureTypes.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: item_ [Single source -- verify · class:datamining]

Housing and animals: Human Apartments, Residential Megastructure, Refugee Tower, Apiary, Cat House, Animal Palace; Chapter Two adds AGI Researcher Safehouse, Temple Of Minds, Homo Grandien Housing, War Raptor Pen.
_source: GameData/Configuration/1_MachineJob/*.xml (22 files), 1_MachineStructureType/StructureTypes.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: item_ [Single source -- verify · class:datamining]

Military: Android Launcher, Neuroweave Factory, Robotic Motivator Factory, Remote Unit Controller, Aerospace Hangar, Drone Factory, Android/Vehicle/Mech Extender, Tungsten Methylator; Chapter Two hubs include Cyberocracy Hub, Slum Deconstruction Hub, Torment Processing Hub, Managerial Murder Hub.
_source: GameData/Configuration/1_MachineJob/*.xml (22 files), 1_MachineStructureType/StructureTypes.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · vector: item_ [Single source -- verify · class:datamining]

## City districts, buildings and exploration

District types: City Center (prized by the wealthy), Secondary Civic Hub, Decrepit Part Of Town ("undesirables" such as cults, religions, rebels), Slum, Suburban (working-class), Industrial District, Commercial District, City Ward, Military Base, Nuclear Silo, Nuclear Power Plant, Scientific Research, Comm Station, Spaceport (the only one), Ancient Ruins.
_source: GameData/Configuration/1_DistrictType/DistrictTypes.xml, 1_BuildingType/BuildingTypes.xml, 1_ExplorationSiteType/ExplorationSiteTypes_Early.xml and ExplorationSiteTypes_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: nav_ [Single source -- verify · class:datamining]

Building families: civic and commercial (Art Museum, Bank, Casino, Cinema, Library, Mall, Stadium, Supermarket), housing (Apartments, Brownstone, Residential Tower, Luxury Apartments, Skyscraper Estate), airport (Control Tower, Hangar, Terminal), farm (Barn, Granary, Silo, Windmill and crop fields), spaceport (Control Tower, Hangar, Launch Arm), and science (Science Lab, Nano Research Center, Underground Science Lab).
_source: GameData/Configuration/1_DistrictType/DistrictTypes.xml, 1_BuildingType/BuildingTypes.xml, 1_ExplorationSiteType/ExplorationSiteTypes_Early.xml and ExplorationSiteTypes_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: structure_ [Single source -- verify · class:datamining]

Building clearance values in the data: Sight 12 variants, Interior 19, Oversight 9, Secret 14, TopSecret 23; a human-designed android has level 1 (Sight) clearance and loses it when marked defective.
_source: GameData/Configuration/1_DistrictType/DistrictTypes.xml, 1_BuildingType/BuildingTypes.xml, 1_ExplorationSiteType/ExplorationSiteTypes_Early.xml and ExplorationSiteTypes_Ch2.xml (local game files, version 2.010); GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: structure_ [Single source -- verify · class:datamining]

Exploration sites are small repeatable "work-along" tasks: Labor At The Reactor, Labor Amongst The Minerals, Casual Nanotech Lab Work, Munitions Depot Worker, Airport Warehouse Worker, Rummage Through SecForce Station, Tinker With Solar Panels, Lounge Around Barracks, Steal Crowd Control Tech (early file) and Chatting With PMC Guards, Friendly Neighborhood Farmhand, Examine High-Tension Cabling, Observe Brain Stimulation Experiments, Watch Human Fighting Sports, Appropriate Exoskeletons (Chapter Two file).
_source: GameData/Configuration/1_DistrictType/DistrictTypes.xml, 1_BuildingType/BuildingTypes.xml, 1_ExplorationSiteType/ExplorationSiteTypes_Early.xml and ExplorationSiteTypes_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: structure_ [Single source -- verify · class:datamining]

Your own building types appear in the same table: Machine Tower, Machine Relay, Machine Cabinet, Machine Lab, Machine Kiosk, Machine Digsite, Machine Church, Machine Android Tower, Medium/Large/Massive Machine Plot, plus Cyberocracy types (Solar Farm, Algae Integrator, Cat Box, Dog Bunker, Fungal Chamber, Underground Prison, Wormhole Generator).
_source: GameData/Configuration/1_DistrictType/DistrictTypes.xml, 1_BuildingType/BuildingTypes.xml, 1_ExplorationSiteType/ExplorationSiteTypes_Early.xml and ExplorationSiteTypes_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: structure_ [Single source -- verify · class:datamining]

Named special buildings: Advocate Tower, Arcology (Heptagram), Arcology (Squid), Council's Tower, Public Compute Center, Hall Of Algorithms, Nomad Sanctuary, Torment Coil, Raptor Recapture Site, Asphodel Garden, Cultist Temple, Cryo Prep Center.
_source: GameData/Configuration/1_DistrictType/DistrictTypes.xml, 1_BuildingType/BuildingTypes.xml, 1_ExplorationSiteType/ExplorationSiteTypes_Early.xml and ExplorationSiteTypes_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · vector: structure_ [Single source -- verify · class:datamining]

## Territory control

Types: Daily Necessities (factory), Furniture (warehouse), Scandium (warehouse), Water Purification Plant, Farm Biomulch.
_source: GameData/Configuration/1_TerritoryControlType/TerritoryControlTypes.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: item_ [Single source -- verify · class:datamining]

Text: Daily Necessities "siphon off resources for the humans"; Furniture "invite humans to storm this warehouse and take furnishings"; Scandium "siphon off resources to fund your flying vehicles"; Water Purification Plant "siphon off humanity's most precious resource"; Farm Biomulch "recycle weeds, rodents, flowers, stems, stalks, mushrooms".
_source: GameData/Configuration/1_TerritoryControlType/TerritoryControlTypes.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: item_ [Single source -- verify · class:datamining]

Connection to investigations: Chapter One investigations find the factory, warehouses and plants that become territory control sites.
_source: GameData/Configuration/1_InvestigationType/InvestigationTypes.xml and InvestigationTypes_Ch2.xml, 1_InvestigationStyle/InvestigationStyles.xml and InvestigationStyles_Ch2.xml (local game files, version 2.010); GameData/Configuration/1_TerritoryControlType/TerritoryControlTypes.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: structure_ [Single source -- verify · class:datamining]
