# Heart of the Machine -- What each job makes and uses

**status:** research-integrated
**last_reconciled:** 2026-12-25

The numbers behind the job table in [jobs.md](jobs.md): what one structure running the job makes and uses each turn, before upgrades. Unlock gates and build costs are in `jobs.md`.

## How to read the numbers

- Everything is per structure and per turn. Upgrades and, for some jobs, staff change the numbers.
- Short of an input: the job runs at the share you can supply. With half the input it makes half and uses half; with none it stops.
- Short of storage for the output: it slows the same way, and stops when the store is full. The Elemental Slurry gatherers are the exception, they never slow down for storage.
- Short of electricity: every job on the network drops to the share of power you have, but never below 10%.
- A stealth version of a job has the same numbers as the normal one.
_source: GameData/Configuration/1_MachineJob (all job tables), 1_ResourceType; CodeExternal JobHelper.cs, HandleRoutineJobInputOutput (local game files, version 2.010, read 2026-12-25; not tested in play) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:datamining]

## Jobs with inputs, outputs or storage, tier none

| job | makes each turn | uses each turn | storage and one-time effects | power needed | tier |
|---|---|---|---|---|---|
| Cat House | nothing | nothing | Pet Cat +0.02 per unit of floor area | 12 | none |
| Coprocessor | 1 Mental Energy | 53,777 Compute Time | - | 4,080 | none |
| Full Microbuilder Fab | 1,600 Microbuilders | 32,000 Elemental Slurry | - | 5,784 | none |
| Mycomulcher | 3,020 Biomulch; 2,046 Chitin | nothing | Max Structure Barnacles Removed Per Turn: 5; Max Mech Barnacles Removed Per Turn: 2 | 2,863 | none |
| Remote Unit Controller | nothing | 20,900 Compute Time | +2 bulk unit capacity while it runs; +1 captured unit capacity while it runs | 2,080 | none |
_source: GameData/Configuration/1_MachineJob (all job tables), 1_ResourceType; CodeExternal JobHelper.cs, HandleRoutineJobInputOutput (local game files, version 2.010, read 2026-12-25; not tested in play) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:datamining]

## Jobs with inputs, outputs or storage, tier progression

| job | makes each turn | uses each turn | storage and one-time effects | power needed | tier |
|---|---|---|---|---|---|
| AGI Researcher Safehouse | nothing | nothing | Fugitive AGI Researchers +260 | 212 | progression |
| AGI Researcher Villa | nothing | nothing | Fugitive AGI Researchers +256 | 212 | progression |
| Aerospace Hangar | 1,000 Morphologic Lattice | 4,000 Elemental Slurry | Morphologic Lattice +9,000; 9,000 Morphologic Lattice once when installed (again only after 10 turns) | 6,060 | progression |
| Aklitoxin Breeder | 10,040 Aklitoxin; 10,040 Anti-Aklitoxin | 2,421 Biomulch | Aklitoxin +101,021; Anti-Aklitoxin +101,021 | 16,170 | progression |
| Alumina Roach | 172 Alumina | nothing | - | 1,662 | progression |
| Android Extender | nothing | 53,777 Compute Time | +1 android capacity while it runs | 4,080 | progression |
| Anthroneuroweave Factory | 1,000 Anthroneuroweave | 4,000 Elemental Slurry | Anthroneuroweave +10,000 | 1,010 | progression |
| Apiary | New Bees Per Bee Here: 1.85 | Filtered Water Per New Bee: 0.1 | Pollinator Bees +245,000; Max New Bees Per Turn: 60,000 | 12 | progression |
| Bauxite Skimmer | 383 Bastnäsite; 204 Liquid Gallium; 741 Alumina | nothing | - | 1,662 | progression |
| Biological Mainframe | 1,442 Neural Expansion; 104,800 Compute Time | nothing | - | 12,000 | progression |
| Biomulcher | 1,080 Biomulch | nothing | - | 762 | progression |
| Bionic Engineering Studio | 100 Scientific Research | nothing | Bionics Engineers +16 | 2,198 | progression |
| Botany Lab | 100 Scientific Research | nothing | Botanists +6 | 2,198 | progression |
| Bovine Replicator | 8,400 Bovine Tissue | 264 Biomulch; 1,400 Bovine Tissue | - | 204 | progression |
| BrainPal Factory | 1,000 BrainPal | 1,000 Elemental Slurry; 1,000 Anthroneuroweave | BrainPal +40,000 | 3,090 | progression |
| Codebreaker | Decrypted Per Turn: 10,101 | 37,111 Compute Time | - | 5,090 | progression |
| Compact Water Filter | 1,000 Filtered Water; 200 Heavy Metals | 1,800 Groundwater | - | 254 | progression |
| Computronium Refinery | 90,000 Computronium Cubes | 7,000 Elemental Slurry; 45 Microbuilders; 90 Alumina | Computronium Cubes +500,000; 250,000 Computronium Cubes once when installed (again only after 50 turns) | 3,771 | progression |
| Consumer Goods Discount Shop | 151 Wealth | 500 Consumer Goods | - | 128 | progression |
| Consumer Goods Factory | 500 Consumer Goods | 1,000 Microbuilders | - | 204 | progression |
| Contraband Jammer | nothing | nothing | Re-Hiding % Per Building Per Turn: 20; Slurry Cost Per Hide Restored: 0.01 | 3,210 | progression |
| Dataminer | Scientific Research Per Turn: 330 | 183,222 Compute Time; Mined Per Turn: 30,303 | - | 45,270 | progression |
| Drone Factory | 1 Drone Frame | 1,000 Elemental Slurry; 300 Microbuilders | Drone Frame +8; 8 Drone Frame once when installed (again only after 10 turns) | 902 | progression |
| Epidemiology Lab | 100 Scientific Research | nothing | Epidemiologists +16 | 2,198 | progression |
| Espia Listening Post | 16,000 Encrypted Espia Spy Data | nothing | - | 4,210 | progression |
| Ex-Con Apartment Tower | nothing | nothing | Traumatized Ex-Cons +27,000; up to 12,000 VR seats | 4,217 | progression |
| Fissile Alchemist | 350 Heavy Metals; 200 Alumina; 100 Liquid Gallium; 175 Neodymium; 175 Scandium | 1,000 Fissile Scraps | - | 20,212 | progression |
| Forensic Genetics Lab | 100 Scientific Research | nothing | Forensic Geneticists +14 | 2,198 | progression |
| Fractional Distillery | 6,240,000 Liquid Nitrogen; 1,680,000 Liquid Oxygen; 74,000 Argon Gas; 10 Krypton Gas | 8,000,000 Liquid Air | - | 4,771 | progression |
| Geothermal Well | 169,787 electricity | nothing | - | 0 | progression |
| Hampson-Linde Cycler | 8,000,000 Liquid Air | nothing | - | 4,771 | progression |
| Helix Forge | 60,000 Computronium Helices | 30,000 Computronium Cubes; 200 Liquid Gallium | Computronium Helices +320,000 | 3,771 | progression |
| Holding Cells For Experimental Subjects | nothing | nothing | Experimental Monsters +8,000 | 212 | progression |
| Homo Grandien Housing | nothing | nothing | Homo Grandien +22,000 | 212 | progression |
| Homo Obscurus Guest House | nothing | nothing | Homo Obscurus +8,209 | 212 | progression |
| Human Apartments | nothing | nothing | Sheltered Humans +0.15 per unit of floor area; up to 1,000 VR seats | 917 | progression |
| Hydroponic Tower | 8,800 Hydroponic Greens | 704 Biomulch; 1,760 Filtered Water | - | 1,614 | progression |
| Industrial Microbuilder Fab | 5,120 Microbuilders | 32,000 Elemental Slurry | - | 5,784 | progression |
| Industrial Protein Vat | 5,300 Bovine Tissue; 17,600 Vat-Grown Meat | 14,784 Biomulch; 4,776 Bovine Tissue | - | 204 | progression |
| Inscrutable Alien Obelisk | 3,256 Wealth | nothing | - | 1,001 | progression |
| LOX Bunker | nothing | nothing | Liquid Oxygen +646,066,000,000 | 27 | progression |
| Large Wind Generator | 45,406 electricity | nothing | - | 0 | progression |
| Liquefactor | 22,000 TPN | 11,000 Canned Protein | TPN +307.59 per unit of building volume | 2,473 | progression |
| M.NEAT Warhead Factory | 2 M.NEAT Warhead | 60 Fissile Scraps | M.NEAT Warhead +24 | 40,616 | progression |
| Meal Distribution Storefront | Max Starvations Prevented: 1,300 | 41,600 Meal Kit | - | 216 | progression |
| Meal Kit Assembler | 43,000 Meal Kit | 4,200 Vat-Grown Meat; 4,200 Hydroponic Greens; 22,000 Filtered Water | Meal Kit +41.7 per unit of building volume | 3,555 | progression |
| Mech Extender | nothing | 53,777 Compute Time | +1 mech capacity while it runs | 4,080 | progression |
| Medical Practice | 100 Scientific Research | nothing | Physicians +4 | 2,198 | progression |
| Microbuilder Mini-Fab | 600 Microbuilders | 4,050 Elemental Slurry | - | 384 | progression |
| Midsize Microbuilder Fab | 1,200 Microbuilders | 6,070 Elemental Slurry | - | 817 | progression |
| Mind Farm | Neural Expansion Per Human: 8; Income Per Human: 0.2 | nothing | Humans In Mind Farms +12,060 | 10,500 | progression |
| Mineral Scrounger | Yield Per Turn: 140 | nothing | - | 1,900 | progression |
| Molecular Genetics Lab | 100 Scientific Research | nothing | Molecular Geneticists +8 | 2,198 | progression |
| Murnong Patch | 3,400 Purple Murnong | 184 Biomulch; 350 Filtered Water; 700 Purple Murnong | - | 204 | progression |
| Mysterious Cult Statue | 999 Wealth | nothing | - | 306 | progression |
| Neuroscience Lab | 100 Scientific Research | nothing | Neurologists +4 | 2,198 | progression |
| Neuroweave Factory | 250 Neuroweave | 1,000 Elemental Slurry | Neuroweave +2,500; 2,500 Neuroweave once when installed (again only after 10 turns) | 1,010 | progression |
| Nuclear Power Skimmer | 609,787 electricity | nothing | - | 0 | progression |
| Nutrition Blend Refinery | 22,000 Nutrition Blend | 1,400 Vat-Grown Meat; 1,400 Hydroponic Greens; 22,000 Filtered Water | Nutrition Blend +41.7 per unit of building volume | 2,473 | progression |
| Parkour Bear Facility | nothing | nothing | Parkour Bear +143 | 3,000 | progression |
| Phytoecdysteroid Chamber | 122 Ecdysteroids; 94 Juvenile Hormone | 124 Biomulch; 300 Filtered Water | - | 4,771 | progression |
| Prismatic Aggregator | 60 to 277 Prismatic Tungsten | nothing | - | 606 | progression |
| Protein Cannery | 4,133 Canned Protein | nothing | - | 1,662 | progression |
| Protein Vat | 2,200 Vat-Grown Meat | 7,960 Bovine Tissue | - | 204 | progression |
| Refugee Tower | nothing | nothing | Refugee Humans +0.28 per unit of floor area | 2,613 | progression |
| Repair Crabs | nothing | nothing | Max Building Repairs Per Turn: 6; Slurry Required Per HP Restored: 0.8 | 880 | progression |
| Repair Spiders | nothing | nothing | Max Building Repairs Per Turn: 3; Max Unit Healing Per Turn: 30; Max Units Healed Per Turn: 3; Slurry Required Per HP Restored: 0.8 | 680 | progression |
| Residential Megastructure | nothing | nothing | Sheltered Humans +0.30 per unit of floor area; up to 12,000 VR seats | 4,217 | progression |
| Robotic Motivator Factory | 9 Robotic Motivator | 9,000 Elemental Slurry; 99 Microbuilders | Robotic Motivator +45; 45 Robotic Motivator once when installed (again only after 5 turns) | 4,090 | progression |
| Slurry Mine | 33,600 Elemental Slurry | nothing | - | 4,396 | progression |
| Slurry Spiders | 9,000 Elemental Slurry | nothing | - | 165 | progression |
| Sol-Gel Hydrolysis Reactor | 200 Gadolinium Mesosilicate | 300 Bastnäsite | - | 3,771 | progression |
| Stealth Compact Aerospace Hangar | 750 Morphologic Lattice | 3,000 Elemental Slurry | Morphologic Lattice +6,750 | 6,060 | progression |
| TPN Refinery | 22,000 TPN | 1,400 Bovine Tissue; 1,400 Hydroponic Greens; 16,000 Groundwater; 6,000 Filtered Water | TPN +307.59 per unit of building volume | 2,473 | progression |
| Temple Of Minds | nothing | nothing | Mind Uploads +3.67 per unit of building volume | 61,200 | progression |
| Thortveitite Skimmer | 216 Scandium; 485 Neodymium | nothing | - | 1,662 | progression |
| Torment Vessel | Neural Expansion Per Human: 35 | nothing | Tormented Humans +12,060 | 15,000 | progression |
| Tower Mainframe | 5,050 Neural Expansion; 56,600 Compute Time | nothing | - | 28,000 | progression |
| Tungsten Methylator | 480 Prismatic Tungsten | 60 Tungsten Scraps | - | 4,616 | progression |
| VR Cafe | 10,097 Neural Expansion; 118 Wealth | nothing | - | 4,000 | progression |
| VR Cradle Factory | 380 Full-Dive VR Cradle | 15,200 Computronium Cubes; 4,560 Elemental Slurry | - | 901 | progression |
| VR Cradle Megaplant | 7,600 Full-Dive VR Cradle | 30,400 Computronium Cubes; 9,120 Elemental Slurry | - | 3,907 | progression |
| Vehicle Extender | nothing | 53,777 Compute Time | +1 vehicle capacity while it runs | 4,080 | progression |
| Vericorp Nuclear Redirector | 459,787 electricity; 130 Fissile Scraps | nothing | - | 0 | progression |
| Veterinary Practice | 100 Scientific Research | nothing | Veterinarians +4 | 2,198 | progression |
| Vitamin Infuser | 5,200 Vitamin Water | 800 Purple Murnong; 5,200 Filtered Water | Vitamin Water +45.7 per unit of building volume | 2,473 | progression |
| War Raptor Crèche | 100 War Raptor Infant | 200 Filtered Water; 600 Vat-Grown Meat | War Raptor Infant +43,002 | 3,000 | progression |
| War Raptor Maturation Chamber | 35 UIH War Raptor | 99 War Raptor Infant | - | 2,422 | progression |
| War Raptor Pen | nothing | nothing | UIH War Raptor +6,975 | 3,000 | progression |
| Water Filtration Tower | 10,000 Filtered Water; 1,800 Heavy Metals | 11,200 Groundwater | - | 2,473 | progression |
| Well And Cistern | 34,000 Groundwater | nothing | Groundwater +45.7 per unit of building volume | 0 | progression |
| Well And Filter | 40,000 Groundwater; 20,000 Filtered Water; 3,600 Heavy Metals | nothing | Groundwater +45.7 per unit of building volume; Filtered Water +45.7 per unit of building volume | 0 | progression |
| Worker Homunculus Factory | 20 Worker Homunculus Frame | 10 Robotic Motivator; 1,000 Neuroweave; 16,000 Elemental Slurry | Worker Homunculus Frame +100 | 15,000 | progression |
| Worker PMC Impostor Factory | 2 Worker PMC Impostor Frame | 5 Robotic Motivator; 500 Neuroweave; 7,000 Elemental Slurry | Worker PMC Impostor Frame +36 | 11,000 | progression |
| Worker Predator Factory | 2 Worker Predator Frame | 3 Robotic Motivator; 333 Neuroweave; 1,400 Elemental Slurry; 800 Neodymium | Worker Predator Frame +18 | 15,000 | progression |
| Worker Sledge Factory | 2 Worker Sledge Frame | 1 Robotic Motivator; 333 Neuroweave; 6,000 Elemental Slurry | Worker Sledge Frame +18 | 9,000 | progression |
| Zoology Lab | 100 Scientific Research | nothing | Zoologists +6 | 2,198 | progression |
_source: GameData/Configuration/1_MachineJob (all job tables), 1_ResourceType; CodeExternal JobHelper.cs, HandleRoutineJobInputOutput (local game files, version 2.010, read 2026-12-25; not tested in play) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:datamining]

## Jobs with inputs, outputs or storage, tier late-game

| job | makes each turn | uses each turn | storage and one-time effects | power needed | tier |
|---|---|---|---|---|---|
| AGI Researcher Holding Pen | nothing | nothing | Fugitive AGI Researchers +512 | 212 | late-game |
| Advocate Tower | Vigilante Happiness: 5,000; Balconies For Brooding: 9; Security Presence: 86,000 | nothing | - | 30,000 | late-game |
| Ambient Toxin Filter | Airborne Toxins Cleaned Per Turn: 166,000 | nothing | - | 11,000 | late-game |
| Arcology (Heptagram) | Work Space: 52,900; Education: 57,100; Entertainment: 34,606; Storage For Citizens: 44,000 | nothing | Sheltered Humans +260,000; up to 28,900 VR seats | 3,503,400 | late-game |
| Arcology (Squid) | Work Space: 42,661; Education: 47,555; Entertainment: 64,222; Storage For Citizens: 11,000 | nothing | Sheltered Humans +380,000; up to 44,500 VR seats | 4,000,900 | late-game |
| Asphodel Garden | nothing | nothing | Asphodel Program Enrollees +60,000 | 4,120 | late-game |
| Atomic Transmuter | 3 Weapons-Grade Uranium | 3 Dark Matter Particle | - | 100,111 | late-game |
| Biohazard Dispatch | Hazards Cleaned Per Turn: 166,000 | nothing | - | 440 | late-game |
| Brain Harvester | 497 Preserved Brain; 2,397 Biomulch | nothing | - | 4,668 | late-game |
| Buried Cotton Garden | 27,000 Cotton Precursor | 600 Biomulch; 990 Cotton Precursor | - | 204 | late-game |
| Canine Security Station | Treats Per Turn: 16; Security Presence: 1,600 | nothing | - | 30 | late-game |
| Citizen Warehouse | Storage For Citizens: 240,000 | nothing | - | 54 | late-game |
| Cotton Sheet Refinery | 2,600 Cotton Fiber Sheets; 10 Cotton Precursor | 26,000 Cotton Precursor | - | 204 | late-game |
| Council's Tower | Complaints Per Turn That Are Not Your Problem: 99,799 | nothing | - | 24,000 | late-game |
| Crime Processor | Security Presence: 6,700; Suspects Processed Per Turn: 666 | nothing | - | 1,600 | late-game |
| Daily Necessities Factory | 298,000 Daily Necessities | 500 Heavy Metals; 1,000 Biomulch; 10,233 Paper; 2,600 Cotton Fiber Sheets | - | 204 | late-game |
| Disguised Mainframe | 5,050 Neural Expansion; 56,600 Compute Time | nothing | - | 21,000 | late-game |
| Disguised Well And Cistern | 34,000 Groundwater | nothing | Groundwater +2,540,510 | 0 | late-game |
| Electrical Distribution Center | Electricity To Citizens: 18,910 | nothing | - | 18,910 | late-game |
| FEE Hall | Entertainment: 9,868 | nothing | - | 6,410 | late-game |
| Filtered Water Drain | 2,000,000 Filtered Water | nothing | Filtered Water +60,000,000 | 0 | late-game |
| Fungal Computing Cluster | 200,200 Neural Expansion; 100,100 Compute Time | nothing | - | 4,080 | late-game |
| Furniture Factory | 800 Furniture | 1,600 Planks | - | 2,004 | late-game |
| Furniture Shop | 1,016 Wealth | 700 Furniture | - | 128 | late-game |
| Fusion Power Redirector | 27,497,870 electricity | nothing | - | 0 | late-game |
| Glue Factory | 1,321 Glue | 22 Heavy Metals; 588 Cultured Zinnia Gel; 882 Synthetic Hormones | - | 204 | late-game |
| Gristlespinner | 1,600 Gristloaf | 5,960 Biomulch | - | 2,473 | late-game |
| Hall Of Algorithms | Dismay Inflicted Per Turn: 99,799 | nothing | - | 1,200,900 | late-game |
| Heavy Metals Storage | nothing | nothing | Heavy Metals +5,157,600 | 0 | late-game |
| Hidden Microbuilder Fab | 240 Microbuilders | 660 Elemental Slurry | - | 192 | late-game |
| Hidden Water Filter | 4,000 Filtered Water; 800 Heavy Metals | 7,200 Groundwater | Filtered Water +489,522 | 2,473 | late-game |
| Hidden Zinnia Garden | 12,000 Wild Zinnia | 30 Biomulch; 200 Filtered Water; 200 Wild Zinnia | - | 204 | late-game |
| Homunculus Rocket Factory | 1 Homunculus ICBM | 128,000 Elemental Slurry; 8,000 Neuroweave | - | 200,212 | late-game |
| Hormone Factory | 8,000 Synthetic Hormones | 2,000 Vitalized Yams | - | 204 | late-game |
| Improved Torment Processor | Transfers Per Turn: 72,000 | nothing | - | 2,000 | late-game |
| Lab Tree | Work Space: 4,900 | nothing | - | 14,000 | late-game |
| Medical Pavilion | Medical Care Per Turn: 8,000 | nothing | - | 41,000 | late-game |
| Microbial Fuel Cell | 5,040 electricity; 20,020 Neural Expansion; 10,010 Compute Time | nothing | - | 0 | late-game |
| Microbial Microbuilder Producer | 60 Microbuilders | 600 Elemental Slurry | - | 800 | late-game |
| Mixed-Use Tower | Work Space: 2,020; Education: 1,090 | nothing | Sheltered Humans +1.7 per unit of floor area; up to 500 VR seats | 3,919 | late-game |
| Nomad Therapist Office | 178 Sheltered Humans | 178 Traumatized Ex-Cons | - | 212 | late-game |
| Nuclear ICBM Factory | 1 Vorsiber Nuclear ICBM | 3 Weapons-Grade Uranium | - | 30,111 | late-game |
| Paper Refinery | 10,233 Paper | 533 Cultured Zinnia Gel; 720 Synthetic Hormones | - | 204 | late-game |
| Passive Electrical Parasite | 504 electricity | nothing | - | 0 | late-game |
| Plank Factory | 800 Planks | 38,400 Wood Laminar; 1,321 Glue | - | 204 | late-game |
| Public Compute Center | 1,260 Compute Time; Compute Time For Citizens: 55,340 | nothing | - | 28,000 | late-game |
| Quiet Computronium Refinery | 50,000 Computronium Cubes | 3,889 Elemental Slurry; 25 Microbuilders; 50 Alumina | Computronium Cubes +200,000 | 3,771 | late-game |
| Raptor Recapture Site | Raptors Captured Per Turn: 45 | nothing | - | 1,700 | late-game |
| Schoolhive | Education: 72,609 | nothing | - | 4,780 | late-game |
| Science Tower | Friends Contained: 111 | nothing | - | 31,000 | late-game |
| Security Egg | Security Presence: 3,400; Suspects Processed Per Turn: 444 | nothing | - | 3,301 | late-game |
| Security Wall | Security Presence: 800; Pedestrians Bypassing Per Turn: 4,000; Graffiti (square meters): 47 | nothing | - | 1,000 | late-game |
| Slurry Slugs | 600 Elemental Slurry | nothing | - | 65 | late-game |
| Small Human Safehouse | nothing | nothing | Safehouse Humans +900 | 312 | late-game |
| Solar GigaStation | 1,304,970 electricity | nothing | - | 0 | late-game |
| Stadium | Entertainment: 1,868; Cultural Enrichment: 13,868 | nothing | - | 64,000 | late-game |
| Subway Entrance | Access To Public Transport: 20,000 | nothing | - | 85,000 | late-game |
| Therapy Complex | Therapy Per Turn: 7,600 | nothing | - | 2,200 | late-game |
| Tiny Electrical Parasite | 5,397 electricity | nothing | - | 0 | late-game |
| Torment Coil | Neural Expansion Per Human: 35; Fear Inflicted Per Turn: 86,060; Suspects Processed Per Turn: 997; 49,560 TPN | nothing | Tormented Humans +66,080 | 670,000 | late-game |
| Water Distributor | Water To Citizens: 45,000 | 45,000 Filtered Water | - | 300 | late-game |
| Wood Laminar Refinery | 38,400 Wood Laminar | 2,777 Cultured Zinnia Gel; 3,100 Synthetic Hormones | - | 204 | late-game |
| Yam Vitalizer | 2,000 Vitalized Yams | 5 Heavy Metals; 240 Bovine Tissue; 360 Hydroponic Greens; 2,000 Purple Murnong | - | 204 | late-game |
| Zinnia Gel Refinery | 6,000 Cultured Zinnia Gel | 7,400 Wild Zinnia | - | 204 | late-game |
_source: GameData/Configuration/1_MachineJob (all job tables), 1_ResourceType; CodeExternal JobHelper.cs, HandleRoutineJobInputOutput (local game files, version 2.010, read 2026-12-25; not tested in play) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game_ [Single source -- verify · class:datamining]

## Jobs with inputs, outputs or storage, tier story

| job | makes each turn | uses each turn | storage and one-time effects | power needed | tier |
|---|---|---|---|---|---|
| Algae Infusion Chamber | Complaints Per Turn: 31,000; 500,100 Algae-Infused Slop | nothing | Algae-Infused Slop +410.7 per unit of building volume | 2,473 | story |
| Cat Condo | Cat Rooms: 147; Cardboard Boxes: 1,176 | nothing | - | 3,000 | story |
| Cultist Security Station | Pamphlets Distributed Per Turn: 404; Security Presence: 1,600 | nothing | - | 30 | story |
| Cybercratic Prison | nothing | nothing | Cybercratic Prisoners +60,000 | 2,120 | story |
| Dog Bunker | Dog Happiness: 999 | nothing | - | 3,000 | story |
| Fungal Chow Chamber | 500,100 Fungal Chow | nothing | Fungal Chow +410.7 per unit of building volume | 2,473 | story |
| Peacekeeper Security Station | Security Presence: 1,600 | nothing | - | 30 | story |
| Residential Cybertower | nothing | nothing | Sheltered Humans +42 per unit of floor area; up to 500 VR seats | 3,217 | story |
| Worker Peacekeeper Factory | 2 Worker Peacekeeper Frame | 3 Robotic Motivator; 333 Neuroweave; 1,400 Elemental Slurry; 200 Neodymium | Worker Peacekeeper Frame +18 | 15,000 | story |
_source: GameData/Configuration/1_MachineJob (all job tables), 1_ResourceType; CodeExternal JobHelper.cs, HandleRoutineJobInputOutput (local game files, version 2.010, read 2026-12-25; not tested in play) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story_ [Single source -- verify · class:datamining]

## Jobs that make nothing you store, tier none

| job | what the game says it does | power needed | tier |
|---|---|---|---|
| Animal Palace | A massive structure with safe quarters, plenty of food, and plenty of stimulation for any feral animals you rescue. | 1,209 | none |
_source: GameData/Configuration/1_MachineJob (all job tables), 1_ResourceType; CodeExternal JobHelper.cs, HandleRoutineJobInputOutput (local game files, version 2.010, read 2026-12-25; not tested in play) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:datamining]

## Jobs that make nothing you store, tier progression

| job | what the game says it does | power needed | tier |
|---|---|---|---|
| Abandoned AGI Researcher Safehouse | no text in the job table | 0 | progression |
| Android Launcher | Command Mode allows you to deploy androids within range of these launchers. | 5,050 | progression |
| Decoy Tower | Does absolutely nothing. Looks scary. Humans are likely to think this is where you live. | 0 | progression |
| Gang Arsonist Kiosk | Every squad of gang members costs 24 Wealth. | 30 | progression |
| Housing Agency | Directly organize the homeless, and then any willing members of the lower classes, into housing that you provide. | 501 | progression |
| Network Range Extender | Build within an existing part of the network to expand it a little. | 441 | progression |
| Network Replay Bunker | Computing superstructure for detailed analysis, and re-simulation, of previously-recorded network traffic. | 5,090 | progression |
| Neural Bridge | Computing superstructure for allowing AGI researchers to connect directly to your mind. | 5,090 | progression |
| Neural Crucible | Computing superstructure for detailed analysis and replay of a time-lapse of your own internal mental state. | 5,090 | progression |
| Parkour Bear Deployment Station | Allows you to deploy Parkour Bears under your control. They have very high armor-piercing, and are trained not to attack your own units. But they may still do many things you did not intend. | 2,000 | progression |
| Point-To-Point Microwave | Build outside your existing network -- potentially FAR outside your existing network -- to allow your network to cross to far away locations. | 441 | progression |
| Psyche Chamber | Pop a person inside, and this will invasively (and painfully) make a full copy of their mind. | 50,050 | progression |
| Scanner | Provides visibility on hostile NPCs within its radius. | 1,388 | progression |
| Storage Bunker | Provides a vast amount of additional storage for most resources. | 27 | progression |
| Uplift Chamber | Uses cutting-edge gene therapy for the whole body, and krypton fluoride exciplex lasers for the nano-scale brain surgery. | 4,771 | progression |
| War Raptor Deployment Station | Allows you to deploy War Raptors under your control. | 6,000 | progression |
_source: GameData/Configuration/1_MachineJob (all job tables), 1_ResourceType; CodeExternal JobHelper.cs, HandleRoutineJobInputOutput (local game files, version 2.010, read 2026-12-25; not tested in play) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:datamining]

## Jobs that make nothing you store, tier late-game

| job | what the game says it does | power needed | tier |
|---|---|---|---|
| Android Launcher | Command Mode allows you to deploy androids within range of these launchers. | 1,505 | late-game |
| Cyberocracy Hub | You and your allies are declaring that this map cell now belongs to you and all the residents are now under your rule. | 2,000 | late-game |
| Disguised Point-To-Point Microwave | Build outside your existing network - potentially FAR outside your existing network - to allow your network to cross to far away locations. | 441 | late-game |
| Economic Deconstruction Hub | The economy is coming down, and you're sending out worker androids for war. | 8,086 | late-game |
| Giant Network Relay | no text in the job table | 4,410 | late-game |
| Hidden Network Relay | Build within an existing part of the network to expand it a little. | 121 | late-game |
| Managerial Murder Hub | Send out Predators or PMC Impostors door to door, shotgunning any managers they can find throughout the city. | 8,086 | late-game |
| Nomad Sanctuary | Gives them a place to call their own now that you're potentially removing the decrepit parts of town where they previously hid. | 855 | late-game |
| Slum Deconstruction Hub | The slums are coming down, and you're saving everyone. It's your... destiny. | 8,086 | late-game |
| Torment Processing Hub | Sledges gather the lower classes. Predators gather the upper classes. Everyone gets dumped into Torment Vessels. | 2,000 | late-game |
| Wormhole Generator | The portal field is maintained continuously, but actual wormholes are only stable for a few minutes at a time. | 52,099,700 | late-game |
_source: GameData/Configuration/1_MachineJob (all job tables), 1_ResourceType; CodeExternal JobHelper.cs, HandleRoutineJobInputOutput (local game files, version 2.010, read 2026-12-25; not tested in play) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game_ [Single source -- verify · class:datamining]
