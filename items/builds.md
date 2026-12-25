# Heart of the Machine -- Builds

**status:** research-integrated
**last_reconciled:** 2026-12-20

Unit designs and playstyles, grouped by game system. Where no community source exists, a design is derived from the game tables and marked as such.

## Designs for Hacking

Achievements tied to hacking: Wololo (turn an enemy unit into yours) and Kill Streak (two daemons in one plain corruption, not Firewall).
_source: GameData/Configuration/Achievement/Achievements.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: build · achievement: KILL_STREAK, WOLOLO · achievement-hidden: no, no · trigger_type: mastery, discovery_ [Single source -- verify · class:datamining]

Hacking can remove armor at a cost, which the demo feedback poster used against armor-heavy enemies; the developer replied (Early Access, not checked against the current version (2.010)) that armor plating is an arms race and Chapter Two on gives other tools.
_source: https://steamcommunity.com/app/2001070/discussions/2/596265234378814559 (Steam demo feedback thread, 2025-01-27, developer reply) · capture: web_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: build_ [Single source -- verify · class:official-pr]

Achievement tied to hacking: What's Yours Is Mine (hack a Convicter mech to own it and get blueprints).
_source: GameData/Configuration/Achievement/Achievements.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: build · achievement: WHATS_YOURS_IS_MINE · achievement-hidden: no · trigger_type: discovery_ [Single source -- verify · class:datamining]

Achievement tied to hacking: Dark Arts (fail to disable an armored foe with dark matter).
_source: GameData/Configuration/Achievement/Achievements.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: build · achievement: DARK_ARTS · achievement-hidden: no · trigger_type: discovery_ [Single source -- verify · class:datamining]

Achievement tied to hacking: Android's Best Friend (hack a Spy Hound).
_source: GameData/Configuration/Achievement/Achievements.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · vector: build · achievement: ANDROIDS_BEST_FRIEND · achievement-hidden: no · trigger_type: discovery_ [Single source -- verify · class:datamining]

## Designs for Debates

Target groups and the two categories each is weak to: Corpo (Abuse, Lie), Criminal (Logic, Threat), Religious Believer (Emotional Appeal, Truth), Rebel (Lie, Abuse), Cultist (Logic, Truth), Low Society (Threat, Truth), High Society (Emotional Appeal, Logic), Military (Abuse, Emotional Appeal), SecForce (Threat, Lie), Lawyer (Emotional Appeal, Lie), Scientist (Logic, Threat), Outsider (Abuse, Truth).
_source: GameData/Configuration/1_NPCDebateScenarioType/NPCDebateScenarioTypes.xml, 1_NPCDebateAction/NPCDebateActions.xml, 1_NPCDebateReward/NPCDebateRewards.xml, 1_NPCDebateTargetGroup/NPCDebateTargetGroups.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: build_ [Single source -- verify · class:datamining]

Category membership of each action (which of Abuse, Lie, Logic, Threat, Emotional Appeal, Truth an action belongs to) is not shown in the action table fields; the descriptions suggest it (for example Falsify Statistics is a lie, Reveal Evidence a truth) but that is inference.
_source: GameData/Configuration/1_NPCDebateAction/NPCDebateActions.xml (local game file, version 2.010; inference from the action descriptions) · capture: derived · confidence: low · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: build_ [Hypothesis -- unverified]

## Designs for Investigations

Handbook: when you infiltrate a building, send an agile unit; it sneaks past interior enemies while enemy hackers spawn outside.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: build_ [Single source -- verify · class:datamining]

Chapter Two styles come in pairs: "Sneak In" (stealth units; you may have to do some hacking) versus "Send A Hacker" (a hacker unit; you do not hack yourself but should expect enemy hackers) for the Espia and corporate-records jobs.
_source: GameData/Configuration/1_InvestigationType/InvestigationTypes.xml and InvestigationTypes_Ch2.xml, 1_InvestigationStyle/InvestigationStyles.xml and InvestigationStyles_Ch2.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: build_ [Single source -- verify · class:datamining]

## Designs for Machine projects

Project "Stack Armor-Piercing Rounds x3" is a Chapter One project; a demo player found stacking three armor-piercing shots for three AP too costly.
_source: GameData/Configuration/1_MachineProject/Projects_Ch0.xml, Projects_Ch1.xml, Projects_Ch1Alt.xml, Projects_Ch2.xml, Projects_Crossovers_Ch2.xml, Projects_PostApoc_Ch2.xml, Projects_T3s.xml, 1_MachineProjectCollection/MachineProjectCollections.xml (local game files, version 2.010); https://steamcommunity.com/app/2001070/discussions/2/596265234378814559 (Steam demo feedback thread, 2025-01-27, developer reply) · capture: web_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: build_ [Confirmed: 2 sources, 1 languages]

Engineering skill route: choose the engineering-leaning options when helping the AGI researchers (two of four options), build the "Organometallic Form", or reach the "Gadolinium Mesosilicate" contemplation by the "Is It Justice" route with the Wastelanders; two augment slots with CPUs add up to 120.
_source: https://lastwordongaming.com/?p=14725 (Last Word on Gaming, Engineering guide); GameData/Configuration/1_MachineProject/Projects_Ch0.xml, Projects_Ch1.xml, Projects_Ch1Alt.xml, Projects_Ch2.xml, Projects_Crossovers_Ch2.xml, Projects_PostApoc_Ch2.xml, Projects_T3s.xml, 1_MachineProjectCollection/MachineProjectCollections.xml (local game files, version 2.010) · capture: web_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: build_ [Confirmed: 2 sources, 1 languages]

## Designs for Jobs and structures

Many jobs have a "Stealth" twin for building without drawing human attention.
_source: GameData/Configuration/1_MachineJob/*.xml (22 files), 1_MachineStructureType/StructureTypes.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: build_ [Single source -- verify · class:datamining]

Deterrence: units not invisible deter attacks on structures and flags within their attack range; formula uses attack, health and intimidation; build flags close together.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: build_ [Single source -- verify · class:datamining]

A demo player disliked using bulk guard units as pure deterrence.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010); https://steamcommunity.com/app/2001070/discussions/2/596265234378814559 (Steam demo feedback thread, 2025-01-27, developer reply) · capture: web_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: build_ [Confirmed: 2 sources, 1 languages]

## Designs for Units and vehicles

Early vehicles, developer advice for a dispersed counterattack: the Bastion is "really ideal" and the Cutter "will also work". The Cutter has 190 attack power and 5 action points, so one Cutter can reach a group and hit it hard without spending mental energy on reload or recharge. The Bastion has 230 attack power, 5 action points, 4 android pods, and firing hatches (androids do 90% of their damage from it; 75% from a Delivery Craft). The Troopship is for full attack power with Hot Drop (units leave it with no mental energy or action point cost).
_source: https://steamcommunity.com/app/2001070/discussions/0/591785225582824715/ (Steam gameplay thread, developer reply, posted 2025-10-15, read 2026-12-20) · capture: web_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: build_ [Single source -- verify · class:developer-forum]

No source found that ranks the Vehicular Development upgrade picks (Combat or Support Vehicle Drone Quality, Hull Strength, Armor Plating, Power, Engineering). Searched 2026-12-20: Steam gameplay threads, the Arcen wiki patch notes and the Arcen bug tracker. Per-pick sizes are in the game files (`IUP_DirectUnits.xml`, 2.010): Combat Hull Strength +70 (cap 350), Combat Drone Quality +50 (cap 250), Combat Power +35 (cap 350), Combat Armor Plating +14 (cap 70), Support Hull Strength +40 (cap 200), Support Drone Quality +80 (cap 400), Support Power +50 (cap 250), Support Engineering +30 (cap 300), Support Armor Plating +10 (cap 50). What the Power stat does in combat is not confirmed.
_source: GameData/Configuration/1_UpgradeInt/IUP_DirectUnits.xml, 1_MachineVehicleType/MV_Vehicles.xml, 1_UpgradeRewardGroup/UpgradeRewardGroups.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: build_ [Single source -- verify · class:datamining]

Android archetypes: agility (Dynadroids), strength (Oxdroids), intelligence (Souldroids), infiltration (Infildroids), plus less combat-focused androids.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: build_ [Single source -- verify · class:datamining]

Same-class androids share the same equipment and abilities; renaming or scrapping is per unit.
_source: https://steamcommunity.com/app/2001070/discussions/0/596265829152104456 (Steam developer FAQ, posted 2025-02-03, edited 2025-02-10); GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: web_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: build_ [Confirmed: 2 sources, 1 languages]

Equipment is fired all at once on an attack; equipment slots are primary weapons, secondary weapons, armor and augments.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: build_ [Single source -- verify · class:datamining]

Builds, by design type: ability-focused (an Intelligence-archetype android with Hack Unit and Probe Exotic Comms), equipment-focused (a Strength-archetype android with armor-piercing weapons and heavy armor), hybrid (a Technician or Raven with two Additional CPU augments for engineering plus a stun weapon, since Technicians stun with all attacks); these designs are derived from the game tables, not from a community guide.
_source: GameData/Configuration/1_MachineUnitType/*.xml, 1_UnitEquipmentType/EQ_*.xml and 1_UnitEquipmentSuggestions/EQS_Main.xml (local game files, version 2.010; designs derived by the guide, not from a community source) · capture: derived · confidence: low · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: build_ [Hypothesis -- unverified]

The Technician and Raven start with higher base Engineering and two augment slots; each Additional CPU gives +60 Engineering (up to +120).
_source: https://lastwordongaming.com/?p=14725 (Last Word on Gaming, Engineering guide) · capture: web_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: build_ [Single source -- verify · class:editorial-en]

## Designs for City timelines and dooms

Achievements for nullifying dooms: Unspecified Scandal, Earthbound Illusion, International Misdirector, Rustdemption (fungus stops prison mechs), Can't Have Prisoners... (clear all prisons).
_source: GameData/Configuration/Achievement/Achievements.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · vector: build · achievement: INTERNATIONAL_MISDIRECTOR, CANT_HAVE_PRISONERS, UNSPECIFIED_SCANDAL, EARTHBOUND_ILLUSION, RUSTDEMPTION · achievement-hidden: no, no, no, no, no · trigger_type: branch, branch, branch, branch, branch_ [Single source -- verify · class:datamining]

## Designs for Achievements

Mode ladder pattern: each Tier 1 goal pays achievements for hard mode and extreme mode, and many for no murders; Daring points rise 1, 3, 9, 15 for no-murder, hard, extreme, misery paths.
_source: GameData/Configuration/Achievement/Achievements.xml (local game files, version 2.010); GameData/Configuration/1_CityTimelineDoomType/CityTimelineDoomTypes.xml, 1_CityTimelineStartType/CityTimelineStartTypes.xml, 1_CityTimelineCrossover/CityTimelineCrossovers.xml and CityTimelineCrossovers_Ch2.xml, 1_TimelineGoal/TimelineGoals_L1.xml, _L2.xml, _L3.xml, _Side.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game · vector: build_ [Single source -- verify · class:datamining]

## Designs for Territory control

Handbook placement hint: build flags close together so deterrence covers both.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · vector: build_ [Single source -- verify · class:datamining]

## Designs for In-game handbook

Worker androids are tied to the buildings that spawn them and have no direct link to your consciousness; bulk androids are minions you add after the first ones.
_source: GameData/Configuration/1_MachineHandbookEntry/MachineHandbookEntries.xml (local game files, version 2.010) · capture: manual_paste · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · vector: build_ [Single source -- verify · class:datamining]
