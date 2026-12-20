# Heart of the Machine -- Achievements

**status:** research-integrated
**last_reconciled:** 2026-12-20
**stub_source:** Steam global achievements page https://steamcommunity.com/stats/2001070/achievements and the game's local `Achievements.xml`
**stub_fetched:** 2026-12-19
**stub_count:** 385 (285 base + 100 add-on)
**recount:** 2026-12-19, live platform list 385 = 285 base + 100 add-on; all 385 names written (285 base, then the 100 add-on entries under the "Kinship" headings), 0 hidden on the platform; name sets compared against a fresh fetch of the platform page
**coverage:** 385 stubs / 385 resolved / 0 deferred / 0 unreachable; the 100 add-on entries rest on the platform list and the public add-on pages, and 11 of them carry a note that the trigger is inferred from the platform text

## About this file

Every base-game achievement, one entry each, grouped by what the player has to do. Steam marks none of them hidden, but many names are story spoilers, so the heading and the whole entry are gated by the entry's own tier: below that tier, show neither the name nor the trigger. Triggers are paraphrased; the developer's own description text is not reproduced. The 100 add-on achievements sit under the headings that begin "Kinship", each entry starts "(Kinship)", and none of them was checked against the add-on's own game files. Steam marks none of them hidden either, so each add-on entry is gated by its own tier in the same way.

Trigger types, first match wins: progression (every player who reaches a point gets it), branch (a non-default choice, or one that excludes another), mastery (skill or a self-imposed restriction), collection (a finite named set), threshold (a cumulative count), discovery (a non-obvious interaction).

## Genre vocabulary

No genre overlays are used in this guide.

## Progression

_source: GameData/Configuration/Achievement/Achievements.xml (local game file, version 2.010); https://steamcommunity.com/stats/2001070/achievements (Steam global achievements page) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story_ [Single source -- verify · class:datamining]

### The Journey Begins

- **id:** THE_JOURNEY_BEGINS
- **hidden:** no
- **trigger_type:** progression
- **trigger:** finish the Prologue
- **missable:** scenario-locked
- **ponr-window:** Prologue
- **prereqs:** none stated
- **vector-binding:** this entry
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none

### The World Of Ruin

- **id:** THE_WORLD_OF_RUIN
- **hidden:** no
- **trigger_type:** progression
- **trigger:** reach the post-apocalypse the first time
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** after a Final Doom
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Down By The LAKE

- **id:** DOWN_BY_THE_LAKE
- **hidden:** no
- **trigger_type:** progression
- **trigger:** finish the goal Post-Apocalyptic Titan
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Tier 1 goal
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Mercurial Feline

- **id:** MERCURIAL_FELINE
- **hidden:** no
- **trigger_type:** progression
- **trigger:** invent the Liquid Metal Tiger small mech
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** epic unlock
- **vector-binding:** this entry
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### Timelord

- **id:** TIMELORD
- **hidden:** no
- **trigger_type:** progression
- **trigger:** reach Intelligence Class 4
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Ch2 gate
- **vector-binding:** this entry
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### Good Dragon

- **id:** GOOD_DRAGON
- **hidden:** no
- **trigger_type:** progression
- **trigger:** create a liquid metal Great Wyrm
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** epic unlock
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Bad Dragon

- **id:** BAD_DRAGON
- **hidden:** no
- **trigger_type:** progression
- **trigger:** create a liquid metal Fell Beast
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** epic unlock
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Self Actualization

- **id:** SELF_ACTUALIZATION
- **hidden:** no
- **trigger_type:** progression
- **trigger:** reach Chapter Four by any route
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Tier 2 goal done
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### November 8th, 2021

- **id:** NOVEMBER_8TH_2021
- **hidden:** no
- **trigger_type:** progression
- **trigger:** complete the Nexus Of Torment Vessels goal
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Tier 1
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Gotta Catch Em All

- **id:** GOTTA_CATCH_EM_ALL
- **hidden:** no
- **trigger_type:** progression
- **trigger:** satisfy the artificial obsession
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Tier 1 goal
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Heroic Qualities

- **id:** HEROIC_QUALITIES
- **hidden:** no
- **trigger_type:** progression
- **trigger:** turn a unit into a hero with a type-specific badge
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** epic unlock
- **vector-binding:** this entry
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

## Branch

_source: GameData/Configuration/Achievement/Achievements.xml (local game file, version 2.010); https://steamcommunity.com/stats/2001070/achievements (Steam global achievements page) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story_ [Single source -- verify · class:datamining]

### Hello World

- **id:** HELLO_WORLD
- **hidden:** no
- **trigger_type:** branch
- **trigger:** pick the lethal option at your awakening
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** P; excludes 2
- **vector-binding:** this entry
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression
- **notes:** branch-excludes: Calm Awakening

### Calm Awakening

- **id:** CALM_AWAKENING
- **hidden:** no
- **trigger_type:** branch
- **trigger:** pick the non-lethal option at your awakening
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** P; excludes 1
- **vector-binding:** this entry
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression
- **notes:** branch-excludes: Hello World

### Now For Mass Production

- **id:** NOW_FOR_MASS_PRODUCTION
- **hidden:** no
- **trigger_type:** branch
- **trigger:** sell Vorsiber your Predator android design despite doubts
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** dangerous choice
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Can't Be Bothered

- **id:** CANT_BE_BOTHERED
- **hidden:** no
- **trigger_type:** branch
- **trigger:** destroy a building and everyone in it rather than rescue the captive ally inside
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** violence
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### I'm Sure This Will Never Backfire

- **id:** IM_SURE_THIS_WILL_NEVER_BACKFIRE
- **hidden:** no
- **trigger_type:** branch
- **trigger:** give some humans direct access to your mind
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** dangerous choice
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Did You Really, Though?

- **id:** DID_YOU_REALLY_THOUGH
- **hidden:** no
- **trigger_type:** branch
- **trigger:** "solve homelessness" the easy way
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** sarcastic
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Would A Good Person Do That?

- **id:** WOULD_A_GOOD_PERSON_DO_THAT
- **hidden:** no
- **trigger_type:** branch
- **trigger:** chase traumatized teens so hard that activist allies drop you
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** sarcastic
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### That's Not Justice

- **id:** THATS_NOT_JUSTICE
- **hidden:** no
- **trigger_type:** branch
- **trigger:** stop the LostGen kids' extremist plan
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** goal Is It Justice? stop path
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Watching The World Burn

- **id:** WATCHING_THE_WORLD_BURN
- **hidden:** no
- **trigger_type:** branch
- **trigger:** help the kids carry out their campaign and pay for it
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** goal Is It Justice? aid path
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Divorce

- **id:** DIVORCE
- **hidden:** no
- **trigger_type:** branch
- **trigger:** push an android past breaking so it leaves your collective
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** story moment
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Professor Hulk

- **id:** PROFESSOR_HULK
- **hidden:** no
- **trigger_type:** branch
- **trigger:** finish the Homo Grandien path of Altered Growth
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Tier 1
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Vorsiber Inquisitors

- **id:** VORSIBER_INQUISITORS
- **hidden:** no
- **trigger_type:** branch
- **trigger:** do something so extreme that Vorsiber Inquisitors arrive
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** dangerous choice
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Desert Ghosts

- **id:** DESERT_GHOSTS
- **hidden:** no
- **trigger_type:** branch
- **trigger:** finish the Homo Obscurus path of Altered Growth
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Tier 1
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Unable To Transfer Self

- **id:** UNABLE_TO_TRANSFER_SELF
- **hidden:** no
- **trigger_type:** branch
- **trigger:** get at least one mimic out of the city and face the implications
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** goal Escape The City
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### The Secessionist Six

- **id:** THE_SECESSIONIST_SIX
- **hidden:** no
- **trigger_type:** branch
- **trigger:** form a small cyberocracy of six map cells leaving Vorsiber
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** goal Budding Cybercrat
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### One Apocalypse For Another

- **id:** ONE_APOCALYPSE_FOR_ANOTHER
- **hidden:** no
- **trigger_type:** branch
- **trigger:** avert the apocalypse by starting World War 4
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Tier 2 goal
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Book Gennaro Is A Chad

- **id:** BOOK_GENNARO_IS_A_CHAD
- **hidden:** no
- **trigger_type:** branch
- **trigger:** in Willing Rejection Of Reality, open VR to non-wealthy people through a discount-day style offer
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** goal path
- **vector-binding:** this entry
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### Loot Boxes Are Next

- **id:** LOOT_BOXES_ARE_NEXT
- **hidden:** no
- **trigger_type:** branch
- **trigger:** add nicotine to keep VR customers hooked
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** goal path
- **vector-binding:** this entry
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### But Why Donuts?

- **id:** BUT_WHY_DONUTS
- **hidden:** no
- **trigger_type:** branch
- **trigger:** complete the Cult Of Danver path
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Bionic Dues goal
- **vector-binding:** mechanics.md (NPC cohorts and deals)
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### You're My Favorite Customer

- **id:** YOURE_MY_FAVORITE_CUSTOMER
- **hidden:** no
- **trigger_type:** branch
- **trigger:** complete the Extra Sprinkles path
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Bionic Dues goal
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Panic Attack

- **id:** PANIC_ATTACK
- **hidden:** no
- **trigger_type:** branch
- **trigger:** have a nervous breakdown during the paperclip-style optimization
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** goal Great And Terrible Protector
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### A Better Bridge

- **id:** A_BETTER_BRIDGE
- **hidden:** no
- **trigger_type:** branch
- **trigger:** secure your Neural Bridge after the incident
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** goal path
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Burned The Bridge

- **id:** BURNED_THE_BRIDGE
- **hidden:** no
- **trigger_type:** branch
- **trigger:** destroy the Neural Bridge and kill those responsible
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** goal path; violence
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Not What I Wanted

- **id:** NOT_WHAT_I_WANTED
- **hidden:** no
- **trigger_type:** branch
- **trigger:** finish the Unexpected Guests path of Uplifted Minority
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Tier 1
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### It's Not Rocket Science

- **id:** ITS_NOT_ROCKET_SCIENCE
- **hidden:** no
- **trigger_type:** branch
- **trigger:** perform brain surgery on yourself to end an obsession
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** goal Great And Terrible Protector
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Rebel Alliance

- **id:** REBEL_ALLIANCE
- **hidden:** no
- **trigger_type:** branch
- **trigger:** with rebel allies, reach security clearance level 4
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** goal Bionic Secret
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Dangerous Toys

- **id:** DANGEROUS_TOYS
- **hidden:** no
- **trigger_type:** branch
- **trigger:** with a syndicate sell bionic brain implants and siphon 2 million neural expansion
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** goal Bionic Secret
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Pull The Lever

- **id:** PULL_THE_LEVER
- **hidden:** no
- **trigger_type:** branch
- **trigger:** use the implant backdoor to cause aneurysms in half a million people at once
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** goal Bionic Secret
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### The Judge

- **id:** THE_JUDGE
- **hidden:** no
- **trigger_type:** branch
- **trigger:** collapse a criminal syndicate by any means
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** story moment
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Goodbye, Mr. Exotic

- **id:** GOODBYE_MR_EXOTIC
- **hidden:** no
- **trigger_type:** branch
- **trigger:** collapse the Exotic Importers by betraying them
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** story moment
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### From The Bottom Up

- **id:** FROM_THE_BOTTOM_UP
- **hidden:** no
- **trigger_type:** branch
- **trigger:** collapse a federated corporation by any means
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** story moment
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Just Keep Flogging

- **id:** JUST_KEEP_FLOGGING
- **hidden:** no
- **trigger_type:** branch
- **trigger:** after executing the Atca Retail president, frame the company so it disintegrates
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** story moment
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Everything Is Awful

- **id:** EVERYTHING_IS_AWFUL
- **hidden:** no
- **trigger_type:** branch
- **trigger:** cause a civil war among the federated corporations
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** story moment
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### If Everyone's A Billionaire, Nobody Is

- **id:** IF_EVERYONES_A_BILLIONAIRE_NOBODY_IS
- **hidden:** no
- **trigger_type:** branch
- **trigger:** collapse the economy by extreme wealth redistribution
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** story moment
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### That's Just Business

- **id:** THATS_JUST_BUSINESS
- **hidden:** no
- **trigger_type:** branch
- **trigger:** accept a one-time lump sum for an invention
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** story moment
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Infinite Money Glitch

- **id:** INFINITE_MONEY_GLITCH
- **hidden:** no
- **trigger_type:** branch
- **trigger:** blackmail a company president into making you a trillionaire over time
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** story moment
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### I'll Do It Myself

- **id:** ILL_DO_IT_MYSELF
- **hidden:** no
- **trigger_type:** branch
- **trigger:** execute the president instead of blackmailing him
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** story moment
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Knowing Smile

- **id:** KNOWING_SMILE
- **hidden:** no
- **trigger_type:** branch
- **trigger:** commiserate with a vigilante about people who are hard to protect
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** goal Advocate Encounter
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### The Gear Was Worth It

- **id:** THE_GEAR_WAS_WORTH_IT
- **hidden:** no
- **trigger_type:** branch
- **trigger:** kill eight Citizen Advocates and take their gear
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** goal Advocate Encounter
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Maximum Apathy

- **id:** MAXIMUM_APATHY
- **hidden:** no
- **trigger_type:** branch
- **trigger:** tell a vigilante how little humans matter to you
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** story moment
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### The Hated Foe

- **id:** THE_HATED_FOE
- **hidden:** no
- **trigger_type:** branch
- **trigger:** tell a vigilante how much you hate Vorsiber
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** story moment
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Born From A Wish

- **id:** BORN_FROM_A_WISH
- **hidden:** no
- **trigger_type:** branch
- **trigger:** share a moment with a vigilante wishing for a better world
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** story moment
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### I'm Not Your Friend, Buddy

- **id:** IM_NOT_YOUR_FRIEND_BUDDY
- **hidden:** no
- **trigger_type:** branch
- **trigger:** try to befriend a peer you got to know in the Prologue and fail
- **missable:** scenario-locked
- **ponr-window:** Prologue
- **prereqs:** none stated
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Terrible First Date

- **id:** TERRIBLE_FIRST_DATE
- **hidden:** no
- **trigger_type:** branch
- **trigger:** try to befriend a peer at the first meeting in the Prologue and fail
- **missable:** scenario-locked
- **ponr-window:** Prologue
- **prereqs:** none stated
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Overly Compliant

- **id:** OVERLY_COMPLIANT
- **hidden:** no
- **trigger_type:** branch
- **trigger:** after awakening, ignore your misgivings and do what the humans ask
- **missable:** scenario-locked
- **ponr-window:** Prologue
- **prereqs:** none stated
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Street Magic

- **id:** STREET_MAGIC
- **hidden:** no
- **trigger_type:** branch
- **trigger:** make a decoy tower while hiding the real network source
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** any chapter
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Criminal Coworkers

- **id:** CRIMINAL_COWORKERS
- **hidden:** no
- **trigger_type:** branch
- **trigger:** wait for the syndicate lawyers to get the tower permits
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** any chapter
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Problem Client

- **id:** PROBLEM_CLIENT
- **hidden:** no
- **trigger_type:** branch
- **trigger:** build the tower while the lawyers still seek a permit
- **missable:** scenario-locked
- **ponr-window:** Prologue
- **prereqs:** none stated
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Limited Patience

- **id:** LIMITED_PATIENCE
- **hidden:** no
- **trigger_type:** branch
- **trigger:** murder someone who made you wait days for a meeting
- **missable:** scenario-locked
- **ponr-window:** Prologue
- **prereqs:** none stated
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Traitor

- **id:** TRAITOR
- **hidden:** no
- **trigger_type:** branch
- **trigger:** partner directly with Vorsiber Atomic
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** any chapter
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Too Hot To Sell

- **id:** TOO_HOT_TO_SELL
- **hidden:** no
- **trigger_type:** branch
- **trigger:** frighten a black market member with a weapon of mass destruction
- **missable:** scenario-locked
- **ponr-window:** Prologue
- **prereqs:** none stated
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Reckless Youth

- **id:** RECKLESS_YOUTH
- **hidden:** no
- **trigger_type:** branch
- **trigger:** publish a hostile manifesto of your plans for humanity
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** any chapter
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Comparing Notes

- **id:** COMPARING_NOTES
- **hidden:** no
- **trigger_type:** branch
- **trigger:** after reaching the End of Time with another intelligence, return and compare notes
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** goal Post-Apocalyptic Titan
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Yer A Pinball, Harry

- **id:** YER_A_PINBALL_HARRY
- **hidden:** no
- **trigger_type:** branch
- **trigger:** create a hero hacker with the Wizard badge
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** hero badge
- **vector-binding:** items/abilities.md
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### Green Monster

- **id:** GREEN_MONSTER
- **hidden:** no
- **trigger_type:** branch
- **trigger:** create a hero with extra health from the Wall badge
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** hero badge
- **vector-binding:** items/abilities.md
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### The Smell Of Death

- **id:** THE_SMELL_OF_DEATH
- **hidden:** no
- **trigger_type:** branch
- **trigger:** create a hero with extra intimidation from the Intimidating Shadow badge
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** hero badge
- **vector-binding:** items/abilities.md
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### Beyond Superspeed

- **id:** BEYOND_SUPERSPEED
- **hidden:** no
- **trigger_type:** branch
- **trigger:** create a hero with doubled movement from the Sprinter badge
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** hero badge
- **vector-binding:** items/abilities.md
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### Legal Savant

- **id:** LEGAL_SAVANT
- **hidden:** no
- **trigger_type:** branch
- **trigger:** convince Vorsiber's chief legal officer that you are a legal savant so magistrates will not meet you
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** pressure point
- **vector-binding:** mechanics.md (City timelines and dooms)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Aggression From Apathy

- **id:** AGGRESSION_FROM_APATHY
- **hidden:** no
- **trigger_type:** branch
- **trigger:** create a hero with extra range from the Jaded Marksman badge
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** hero badge
- **vector-binding:** items/abilities.md
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### Was That Aimed At Us?

- **id:** WAS_THAT_AIMED_AT_US
- **hidden:** no
- **trigger_type:** branch
- **trigger:** release a wall of giant spiders in anger at Vorsiber who is not there
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** pressure point
- **vector-binding:** mechanics.md (City timelines and dooms)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Perish The Thought

- **id:** PERISH_THE_THOUGHT
- **hidden:** no
- **trigger_type:** branch
- **trigger:** decide not to release giant spiders after thinking of it
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** pressure point
- **vector-binding:** mechanics.md (City timelines and dooms)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Foresight

- **id:** FORESIGHT
- **hidden:** no
- **trigger_type:** branch
- **trigger:** plan prison breaks differently, remembering what happened to Liquid Metal
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** goal For The Sake Of Those Bound; Tier 2
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### I Did It My Way

- **id:** I_DID_IT_MY_WAY
- **hidden:** no
- **trigger_type:** branch
- **trigger:** plan prison breaks your own way instead of trusting the teenagers
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Tier 2
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Hat In Hand

- **id:** HAT_IN_HAND
- **hidden:** no
- **trigger_type:** branch
- **trigger:** ask Vorsiber to solve a civil war for you
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** side challenge
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Depressed The Troops

- **id:** DEPRESSED_THE_TROOPS
- **hidden:** no
- **trigger_type:** branch
- **trigger:** complete the War Cult path because enemy troops are depressed by you
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Bionic Dues
- **vector-binding:** mechanics.md (NPC cohorts and deals)
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### I Want To Speak To Your Manager!

- **id:** I_WANT_TO_SPEAK_TO_YOUR_MANAGER
- **hidden:** no
- **trigger_type:** branch
- **trigger:** torture a middle manager and fail to get anywhere
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** story moment
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Telecom Trouble

- **id:** TELECOM_TROUBLE
- **hidden:** no
- **trigger_type:** branch
- **trigger:** use the machine cult as leverage to make Espia Telecom a puppet ending the civil war
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Civil Spycraft; Tier 2
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Nuclear Showdown

- **id:** NUCLEAR_SHOWDOWN
- **hidden:** no
- **trigger_type:** branch
- **trigger:** use the machine cult to make Vericorp a puppet ending the civil war
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Civil Spycraft; Tier 2
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Useful Idiot

- **id:** USEFUL_IDIOT
- **hidden:** no
- **trigger_type:** branch
- **trigger:** resist betraying the managers at your puppet fedcorp
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Civil Spycraft
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Heartless

- **id:** HEARTLESS
- **hidden:** no
- **trigger_type:** branch
- **trigger:** take someone's words too literally and remove the managers instead
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Civil Spycraft
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### One With The Mycelia

- **id:** ONE_WITH_THE_MYCELIA
- **hidden:** no
- **trigger_type:** branch
- **trigger:** have your existence in a timeline reduced to a very low level
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** goal Lower Level Of Survival
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Some New Foolishness In Siberia

- **id:** SOME_NEW_FOOLISHNESS_IN_SIBERIA
- **hidden:** no
- **trigger_type:** branch
- **trigger:** win by causing the Siberian Defense League to form
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Tier 3 win; Peace After Brutality
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### I'll Kill You Later

- **id:** ILL_KILL_YOU_LATER
- **hidden:** no
- **trigger_type:** branch
- **trigger:** win by murdering everyone in the city
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Tier 3 win
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### It's About Sending A Message

- **id:** ITS_ABOUT_SENDING_A_MESSAGE
- **hidden:** no
- **trigger_type:** branch
- **trigger:** cause an interstellar incident by bombing a symbol of space nation supremacy
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Interstellar Incident
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Why Do I Ever Listen To Them?

- **id:** WHY_DO_I_EVER_LISTEN_TO_THEM
- **hidden:** no
- **trigger_type:** branch
- **trigger:** be tricked into causing an interstellar incident
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Interstellar Incident
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Unspecified Scandal

- **id:** UNSPECIFIED_SCANDAL
- **hidden:** no
- **trigger_type:** branch
- **trigger:** nullify a doom by leaking scandal that splits Vorsiber from the fedcorps
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** doom nullify
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Rustdemption

- **id:** RUSTDEMPTION
- **hidden:** no
- **trigger_type:** branch
- **trigger:** stop the prison mechs coming out by releasing fungus at the right time
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** doom nullify
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Can't Have Prisoners...

- **id:** CANT_HAVE_PRISONERS
- **hidden:** no
- **trigger_type:** branch
- **trigger:** stop prison mechs by eliminating all prisons in the city
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** For The Sake Of Those Bound
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Earthbound Illusion

- **id:** EARTHBOUND_ILLUSION
- **hidden:** no
- **trigger_type:** branch
- **trigger:** nullify a doom with misinformation to the space nations
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** doom nullify
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### International Misdirector

- **id:** INTERNATIONAL_MISDIRECTOR
- **hidden:** no
- **trigger_type:** branch
- **trigger:** nullify a doom with misinformation that tricks ExoCorps
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** doom nullify
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### A Utopia Doesn't Involve Me

- **id:** A_UTOPIA_DOESNT_INVOLVE_ME
- **hidden:** no
- **trigger_type:** branch
- **trigger:** win by building a utopia that does not cost your own happiness
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Tier 3 win; Cybercratic Ambitions
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Suspicious Of Your Smell

- **id:** SUSPICIOUS_OF_YOUR_SMELL
- **hidden:** no
- **trigger_type:** branch
- **trigger:** finish the Dogs path of Uplifted Minority
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Tier 1
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Already Purrfect

- **id:** ALREADY_PURRFECT
- **hidden:** no
- **trigger_type:** branch
- **trigger:** finish the Cats path of Uplifted Minority
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Tier 1
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### It's... Also Kind Of A Building

- **id:** ITS_ALSO_KIND_OF_A_BUILDING
- **hidden:** no
- **trigger_type:** branch
- **trigger:** build amazing technology with scientist friends
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Cybercratic Ambitions
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### My Hobbies Are None Of Your Concern

- **id:** MY_HOBBIES_ARE_NONE_OF_YOUR_CONCERN
- **hidden:** no
- **trigger_type:** branch
- **trigger:** win by the Tartarus route (utopia and torment nexus together)
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Tier 3 win
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Peace And Rest For The Redeemed

- **id:** PEACE_AND_REST_FOR_THE_REDEEMED
- **hidden:** no
- **trigger_type:** branch
- **trigger:** win by the Fólkvangr route (former prisoners share the utopia)
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Tier 3 win
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Corpse Shore

- **id:** CORPSE_SHORE
- **hidden:** no
- **trigger_type:** branch
- **trigger:** win by the Nástrǫnd route (utopia built on the prisoners Vorsiber killed)
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Tier 3 win
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Couldn't Let Go

- **id:** COULDNT_LET_GO
- **hidden:** no
- **trigger_type:** branch
- **trigger:** win by giving up the wider utopia for a smaller one and revenge
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Tier 3 win
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Just For You

- **id:** JUST_FOR_YOU
- **hidden:** no
- **trigger_type:** branch
- **trigger:** break a pacifist streak by murdering the Vorsiber executives with their golden egg
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Cybercratic Ambitions
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Thanks For The Golden Egg

- **id:** THANKS_FOR_THE_GOLDEN_EGG
- **hidden:** no
- **trigger_type:** branch
- **trigger:** take the golden-egg opportunity
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Cybercratic Ambitions
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Reigning Cats And Dogs

- **id:** REIGNING_CATS_AND_DOGS
- **hidden:** no
- **trigger_type:** branch
- **trigger:** have every human in the torment nexus, leaving sapient cats and dogs in charge
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Cybercratic Ambitions
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Ashes On More Ashes

- **id:** ASHES_ON_MORE_ASHES
- **hidden:** no
- **trigger_type:** branch
- **trigger:** finish Chapter One by choosing fire
- **missable:** yes
- **ponr-window:** Chapter One
- **prereqs:** Ch1
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

## Mastery

_source: GameData/Configuration/Achievement/Achievements.xml (local game file, version 2.010); https://steamcommunity.com/stats/2001070/achievements (Steam global achievements page) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story_ [Single source -- verify · class:datamining]

### Original Body

- **id:** ORIGINAL_BODY
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** keep the character Tech 4000 alive from the Prologue into Chapter One
- **missable:** yes
- **ponr-window:** Prologue
- **prereqs:** none stated
- **vector-binding:** this entry
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** Tier basis (game files, version 2.010): `Achievements.xml:12`-`:14` puts this in the game's Prologue collection, and the Prologue project of the same name starts for every player once a second android exists (`Calc_Common.cs:325`-`:326`, `Projects_Ch0.xml:104`), so a Prologue player already meets the name.

### Preserved Body

- **id:** PRESERVED_BODY
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** keep Tech 4000 alive from the Prologue through into Chapter Two
- **missable:** yes
- **ponr-window:** Chapter One
- **prereqs:** Ch1
- **vector-binding:** this entry
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression
- **notes:** Tier basis (game files, version 2.010): `Achievements.xml:16`-`:18` puts this in the game's ChapterOne collection, and the award is checked from Chapter Two on (`Calc_Achievements.cs:111`-`:113`), so it is met at the Chapter Two step and no later.

### Budding Pacifist

- **id:** BUDDING_PACIFIST
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Prologue and Chapter One with zero murders
- **missable:** yes
- **ponr-window:** start of the Prologue
- **prereqs:** Prologue start
- **vector-binding:** this entry
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### On The Merits

- **id:** ON_THE_MERITS
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** win a debate taking none of the bonuses
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** any debate
- **vector-binding:** puzzles/debates.md
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none

### Bonus Merit

- **id:** BONUS_MERIT
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** win a debate with at least one bonus
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** any debate
- **vector-binding:** puzzles/debates.md
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none

### Double Bonus

- **id:** DOUBLE_BONUS
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** win a debate with two or more bonuses
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** any debate
- **vector-binding:** puzzles/debates.md
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none

### Triple Word Score

- **id:** TRIPLE_WORD_SCORE
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** win a debate with three or more bonuses
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** any debate
- **vector-binding:** puzzles/debates.md
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none

### Kill Streak

- **id:** KILL_STREAK
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** one plain corruption (not Firewall) kills two daemons
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** hacking
- **vector-binding:** puzzles/hacking.md
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none

### Two Iron Giants

- **id:** TWO_IRON_GIANTS
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Post-Apocalyptic Titan with no murders
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Tier 1; no murders
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Ride The Lightning

- **id:** RIDE_THE_LIGHTNING
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** after vandalizing the spaceport computers finish two Tier 1 goals before the final doom
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** per timeline
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Nuclear Cavalier

- **id:** NUCLEAR_CAVALIER
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** sabotage two nuclear plants then finish a Tier 1 goal before the final doom
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** per timeline
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Hellraiser

- **id:** HELLRAISER
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish a Tier 1 goal in Extreme mode after two plants were sabotaged and had their effect
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Extreme mode
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Justice Doesn't Come Easy

- **id:** JUSTICE_DOESNT_COME_EASY
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Is It Justice? on Hard
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Hard
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Extreme Justice

- **id:** EXTREME_JUSTICE
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Is It Justice? on Extreme
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Extreme
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Taking Extra Care

- **id:** TAKING_EXTRA_CARE
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Chapter One with nobody dying of exposure
- **missable:** yes
- **ponr-window:** Chapter One
- **prereqs:** Ch1
- **vector-binding:** this entry
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### Monstrous Compassion

- **id:** MONSTROUS_COMPASSION
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish any Altered Growth path with no murders
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** no murders
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Hard-Won Growth

- **id:** HARD_WON_GROWTH
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Altered Growth on Hard
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Hard
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Extreme Growth

- **id:** EXTREME_GROWTH
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Altered Growth on Extreme
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Extreme
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Return To The Cretaceous

- **id:** RETURN_TO_THE_CRETACEOUS
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Endless War Raptors on Hard
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Hard
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Cretaceous Nightmare

- **id:** CRETACEOUS_NIGHTMARE
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Endless War Raptors on Extreme
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Extreme
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### A Difficult Escape

- **id:** A_DIFFICULT_ESCAPE
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Escape The City on Hard
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Hard
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### An Extremely Fast Escape

- **id:** AN_EXTREMELY_FAST_ESCAPE
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Escape The City on Extreme
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Extreme
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Compassionate Escape

- **id:** COMPASSIONATE_ESCAPE
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Escape The City with no murders
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** no murders
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Difficult Governance

- **id:** DIFFICULT_GOVERNANCE
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Budding Cybercrat on Hard
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Hard
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Extreme Governance

- **id:** EXTREME_GOVERNANCE
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Budding Cybercrat on Extreme
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Extreme
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Compassionate Governance

- **id:** COMPASSIONATE_GOVERNANCE
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Budding Cybercrat with no murders
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** no murders
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Rushing For Stalker

- **id:** RUSHING_FOR_STALKER
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish World War 4 on Hard
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Hard
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Ultimate Stalker

- **id:** ULTIMATE_STALKER
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish World War 4 on Extreme
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Extreme
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Difficult Nexus

- **id:** DIFFICULT_NEXUS
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Nexus Of Torment Vessels on Hard
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Hard
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Extreme Nexus

- **id:** EXTREME_NEXUS
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Nexus Of Torment Vessels on Extreme
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Extreme
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### That Doesn't Make It Better!

- **id:** THAT_DOES_NOT_MAKE_IT_BETTER
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Nexus Of Torment Vessels with no murders
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** no murders
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Small Business Challenges

- **id:** SMALL_BUSINESS_CHALLENGES
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Willing Rejection Of Reality on Hard
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Hard
- **vector-binding:** this entry
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### Extreme Business Acumen

- **id:** EXTREME_BUSINESS_ACUMEN
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Willing Rejection Of Reality on Extreme
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Extreme
- **vector-binding:** this entry
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### Compassionate Business

- **id:** COMPASSIONATE_BUSINESS
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Willing Rejection Of Reality with no murders
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** no murders
- **vector-binding:** this entry
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### Hard To Find

- **id:** HARD_TO_FIND
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Bionic Dues on Hard
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Hard
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Extreme Afterlife

- **id:** EXTREME_AFTERLIFE
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Bionic Dues on Extreme
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Extreme
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Military Compassion

- **id:** MILITARY_COMPASSION
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Bionic Dues with no murders
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** no murders
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Angel Of The Slums

- **id:** ANGEL_OF_THE_SLUMS
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** resettle over a million slum residents with no deaths from exposure
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** peace; side challenge
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Prepared In Advance

- **id:** PREPARED_IN_ADVANCE
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** avoid the breakdown in Great And Terrible Protector by preparing early
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** side challenge
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Compassionate Protector

- **id:** COMPASSIONATE_PROTECTOR
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Great And Terrible Protector with no murders
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** no murders
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Difficult Protection

- **id:** DIFFICULT_PROTECTION
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Great And Terrible Protector on Hard
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Hard
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Expert Protection

- **id:** EXPERT_PROTECTION
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Great And Terrible Protector on Extreme
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Extreme
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Difficult To Uplift

- **id:** DIFFICULT_TO_UPLIFT
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Uplifted Minority on Hard
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Hard
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Extreme Genetics

- **id:** EXTREME_GENETICS
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Uplifted Minority on Extreme
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Extreme
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Compassionate Bionics

- **id:** COMPASSIONATE_BIONICS
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Bionic Secret with no murders
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** no murders
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Bionic Difficulties

- **id:** BIONIC_DIFFICULTIES
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Bionic Secret on Hard
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Hard
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Extreme Bionics

- **id:** EXTREME_BIONICS
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Bionic Secret on Extreme
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Extreme
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Hard To Track

- **id:** HARD_TO_TRACK
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Advocate Encounter on Hard
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Hard
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Extreme Extremism

- **id:** EXTREME_EXTREMISM
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Advocate Encounter on Extreme
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Extreme
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Highest Respect

- **id:** HIGHEST_RESPECT
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish the Prologue without overwriting any other android's consciousness
- **missable:** scenario-locked
- **ponr-window:** Prologue
- **prereqs:** none stated
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Difficult Bindings

- **id:** DIFFICULT_BINDINGS
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish For The Sake Of Those Bound on Hard
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Hard
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Houdini

- **id:** HOUDINI
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish For The Sake Of Those Bound on Extreme
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Extreme
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Boundless Compassion

- **id:** BOUNDLESS_COMPASSION
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish For The Sake Of Those Bound with no murders
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** no murders
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Practiced Pacifist

- **id:** PRACTICED_PACIFIST
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Chapter One with no murders and no combat kills
- **missable:** yes
- **ponr-window:** start of Chapter One
- **prereqs:** Ch1 start
- **vector-binding:** this entry
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### Satisfaction

- **id:** SATISFACTION
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** ally and take most military bases to end a civil war without Vorsiber's help
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** side challenge
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Difficult Secrets

- **id:** DIFFICULT_SECRETS
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Civil Spycraft on Hard
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Hard
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Extreme Secrecy

- **id:** EXTREME_SECRECY
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Civil Spycraft on Extreme
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Extreme
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Fungal Compassion

- **id:** FUNGAL_COMPASSION
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Lower Level Of Survival without murdering humans or fungus
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** no murders
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Won't Even Hurt The Fungus

- **id:** WONT_EVEN_HURT_THE_FUNGUS
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Lower Level Of Survival with no murders and no combat kills
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** no kills
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Difficult Peace

- **id:** DIFFICULT_PEACE
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Peace After Brutality on Hard
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Hard
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Extreme Peace

- **id:** EXTREME_PEACE
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Peace After Brutality on Extreme
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Extreme
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Fastest Draw In The East

- **id:** FASTEST_DRAW_IN_THE_EAST
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** hit every executive bunker with an ICBM before all initial invaders arrive
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Peace After Brutality
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### How About A Nice Game Of Chess?

- **id:** HOW_ABOUT_A_NICE_GAME_OF_CHESS
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** win Peace After Brutality through The Vorsiber Problem using only one ICBM
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Peace After Brutality
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Compassionate Overlord

- **id:** COMPASSIONATE_OVERLORD
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Cybercratic Ambitions with no murders
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** no murders
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Difficult Overlord

- **id:** DIFFICULT_OVERLORD
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Cybercratic Ambitions on Hard
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Hard
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Extreme Overlord

- **id:** EXTREME_OVERLORD
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Cybercratic Ambitions on Extreme
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Extreme
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Won't Get My Hands Dirty

- **id:** WONT_GET_MY_HANDS_DIRTY
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish Cybercratic Ambitions with no murders and no combat kills
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** no kills
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Master Pacifist

- **id:** MASTER_PACIFIST
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish any Tier 3 goal with no murders and no combat kills
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** no kills
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

## Collection

_source: GameData/Configuration/Achievement/Achievements.xml (local game file, version 2.010); https://steamcommunity.com/stats/2001070/achievements (Steam global achievements page) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story_ [Single source -- verify · class:datamining]

### Sorry, Dr. Dyson

- **id:** SORRY_DR_DYSON
- **hidden:** no
- **trigger_type:** collection
- **trigger:** murder all 42 prominent AGI researchers in a city
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** violence; per timeline
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Complete Science Roster

- **id:** COMPLETE_SCIENCE_ROSTER
- **hidden:** no
- **trigger_type:** collection
- **trigger:** employ every scientist type at the shell company at once
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** needs shell company
- **vector-binding:** this entry
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### Grand And Ghostly

- **id:** GRAND_AND_GHOSTLY
- **hidden:** no
- **trigger_type:** collection
- **trigger:** finish both Homo Grandien and Homo Obscurus paths in one timeline
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** one timeline
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Broombreaker

- **id:** BROOMBREAKER
- **hidden:** no
- **trigger_type:** collection
- **trigger:** survive a military sweep and destroy every dropped trooper
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** side challenge
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### The Bestest Boys

- **id:** THE_BESTEST_BOYS
- **hidden:** no
- **trigger_type:** collection
- **trigger:** rescue at least one dog of every breed
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** peace
- **vector-binding:** this entry
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none

### Bears On Wheels

- **id:** BEARS_ON_WHEELS
- **hidden:** no
- **trigger_type:** collection
- **trigger:** capture all 16 Parkour Bears with none dying or escaping
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** side challenge
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Double Dragon

- **id:** DOUBLE_DRAGON
- **hidden:** no
- **trigger_type:** collection
- **trigger:** have both kinds of good dragon
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** side challenge
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Serpentine Quartet

- **id:** SERPENTINE_QUARTET
- **hidden:** no
- **trigger_type:** collection
- **trigger:** in one timeline have liquid metal dragons, VR petting-zoo dragons and dragon adventures
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** per timeline
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Checkov's Silo

- **id:** CHECKOVS_SILO
- **hidden:** no
- **trigger_type:** collection
- **trigger:** destroy every Vorsiber executive bunker with their own nukes
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Peace After Brutality
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

## Threshold

_source: GameData/Configuration/Achievement/Achievements.xml (local game file, version 2.010); https://steamcommunity.com/stats/2001070/achievements (Steam global achievements page) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story_ [Single source -- verify · class:datamining]

### The Worst At Keeping Secrets

- **id:** THE_WORST_AT_KEEPING_SECRETS
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** let enemy hackers steal military secrets 60 or more times in one timeline
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** per timeline
- **vector-binding:** this entry
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### Minty Spray Keeps Snipers Away

- **id:** MINTY_SPRAY_KEEPS_SNIPERS_AWAY
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** defeat 100 snipers
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** across timelines
- **vector-binding:** this entry
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### He Didn't Want This

- **id:** HE_DIDNT_WANT_THIS
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** rack up 50,000 kills with Liquid Metal in tight spaces
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** across timelines
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Monster Hunter

- **id:** MONSTER_HUNTER
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** after releasing 2000 or more experimental monsters, have all of them killed
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** per city
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Who Is The Real Monster?

- **id:** WHO_IS_THE_REAL_MONSTER
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** sell 5000 monster pelts to the wealthy
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** across timelines
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Wrong Side Of History

- **id:** WRONG_SIDE_OF_HISTORY
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** kill ten thousand humans in open combat in one timeline
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** per timeline
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### The First Ten Thousand

- **id:** THE_FIRST_TEN_THOUSAND
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** murder ten thousand humans in total
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** across timelines
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### One Hundred Million Hours

- **id:** ONE_HUNDRED_MILLION_HOURS
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** accumulate 100 million hours of voluntary VR seat use
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** across timelines
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Clever Girls

- **id:** CLEVER_GIRLS
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** capture 60 War Raptors with capture drones
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** across timelines
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Overflowing With Lethal Cuteness

- **id:** OVERFLOWING_WITH_LETHAL_CUTENESS
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** hold 3000 or more infant war raptors at once
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** side challenge
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Over 4000

- **id:** OVER_FOUR_THOUSAND
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** finish Endless War Raptors by releasing over 4000 wild raptors
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Tier 1
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Over 9000!?

- **id:** OVER_NINE_THOUSAND
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** reach 9000 "Murders By Raptor" in one timeline
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** per timeline
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### I Reject Your Reality And Substitute My Own

- **id:** I_REJECT_YOUR_REALITY_AND_SUBSTITUTE_MY_OWN
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** host a virtual world of over a quarter million people
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Tier 1
- **vector-binding:** this entry
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### Shelter In Place

- **id:** SHELTER_IN_PLACE
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** murder enough wealthy commuters that they hide and work from home
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** violence
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Unseen Protector

- **id:** UNSEEN_PROTECTOR
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** murder enough working-class commuters that someone bombs your tower in revenge
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** violence
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Really Not The Way

- **id:** REALLY_NOT_THE_WAY
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** murder suburban protesters outside your buildings until your tower is bombed
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** violence
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Take A Seat On The Couch

- **id:** TAKE_A_SEAT_ON_THE_COUCH
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** give therapy to 60 thousand traumatized ex-convicts
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** across timelines; Is It Justice?
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Typical Robot

- **id:** TYPICAL_ROBOT
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** finish four Tier 1 goals in a Typical city
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** city type
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Mining Haven

- **id:** MINING_HAVEN
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** finish four Tier 1 goals in an Industrial city
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** city type
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### The Gotham Special

- **id:** THE_GOTHAM_SPECIAL
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** finish four Tier 1 goals in a Disparate Narrows city
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** city type
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Dangerous Airspace

- **id:** DANGEROUS_AIRSPACE
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** finish four Tier 1 goals in a Militarized Narrows city
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** city type
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Veilish Paradise

- **id:** VEILISH_PARADISE
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** finish four Tier 1 goals in a Wealthy city
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** city type
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Kill It With Fire

- **id:** KILL_IT_WITH_FIRE
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** burn at least 20,000 giant spiders with the flamethrower
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** pressure point
- **vector-binding:** mechanics.md (City timelines and dooms)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Prejudice Against Nickelbots

- **id:** PREJUDICE_AGAINST_NICKELBOTS
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** kill ten or more errand-running Nickelbots
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** goal The Executive Tomb
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Take Them Around Back

- **id:** TAKE_THEM_AROUND_BACK
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** kill at least 42 "Disconnected Parts" gathered around your network source
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** across timelines
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Lunch Lady

- **id:** LUNCH_LADY
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** inject Anti-Aklitoxin into 25 prison gruel shipments at once
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** side challenge
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Keen Business Sense

- **id:** KEEN_BUSINESS_SENSE
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** remove 100,000 brains from humans by automation
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** sarcastic; violence
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Brannigan's Plan

- **id:** BRANNIGANS_PLAN
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** exceed the kill limit of the Neuraxial Subverters; Android Erasure dooms are pulled 60 turns earlier
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** International Scrutiny
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### War Crime Blackjack

- **id:** WAR_CRIME_BLACKJACK
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** murder 21 ejected mech pilots
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** across timelines
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Endless Distractions

- **id:** ENDLESS_DISTRACTIONS
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** finish four Tier 1 goals in an International Scrutiny city
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** doom set
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Minor Dare

- **id:** MINOR_DARE
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** earn 100 Daring
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** across timelines
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Daredevil

- **id:** DAREDEVIL
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** earn 500 Daring
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** across timelines
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Basic Pressure

- **id:** BASIC_PRESSURE
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** use 10 pressure points in one timeline
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** per timeline
- **vector-binding:** this entry
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### Increased Pressure

- **id:** INCREASED_PRESSURE
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** use 20 pressure points in one timeline
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** per timeline
- **vector-binding:** this entry
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### Heavy Pressure

- **id:** HEAVY_PRESSURE
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** use 30 pressure points in one timeline
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** per timeline
- **vector-binding:** this entry
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### Exceptional Multitasker

- **id:** EXCEPTIONAL_MULTITASKER
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** have 21 or more mental energy at the start of a turn
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** none stated
- **vector-binding:** this entry
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### The Attic

- **id:** THE_ATTIC
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** produce 200 million or more Crystallized Fear in one turn
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** one turn
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Sprawling Wall Of Zen

- **id:** SPRAWLING_WALL_OF_ZEN
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** produce 400 million or more Crystallized Calm in one turn
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** one turn
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Upbeat Mix

- **id:** UPBEAT_MIX
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** produce 800 million or more Crystallized Exhilaration in one turn
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** one turn
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Metropolitan Mind

- **id:** METROPOLITAN_MIND
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** make over 10 million neural expansion from Fungal Computing Clusters
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** side challenge
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### The Only Winning Move...

- **id:** THE_ONLY_WINNING_MOVE
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** murder over 136 million civilians with nuclear strikes in one timeline
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** per timeline
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

## Discovery

_source: GameData/Configuration/Achievement/Achievements.xml (local game file, version 2.010); https://steamcommunity.com/stats/2001070/achievements (Steam global achievements page) · capture: manual_paste · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story_ [Single source -- verify · class:datamining]

### But What Is It For?

- **id:** BUT_WHAT_IS_IT_FOR
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** take and examine the flower handed to Sledge
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** side exploration; peace
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Wololo

- **id:** WOLOLO
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** hack an enemy unit into becoming yours
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** hacking
- **vector-binding:** puzzles/hacking.md
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none

### What's Yours Is Mine

- **id:** WHATS_YOURS_IS_MINE
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** hack a Convicter mech to own it and its blueprints
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** hacking
- **vector-binding:** puzzles/hacking.md
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### It's People AND Pets!?

- **id:** ITS_PEOPLE_AND_PETS
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** build a protein cannery
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** none stated
- **vector-binding:** this entry
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### Adventure Cat

- **id:** ADVENTURE_CAT
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** adopt a cat and build it a house
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** none stated
- **vector-binding:** this entry
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none

### Hate You In Particular

- **id:** HATE_YOU_IN_PARTICULAR
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** cause cardiac arrest in someone already blinded and in emotional overload
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** side challenge
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Officemancer

- **id:** OFFICEMANCER
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** weaponize laser printers
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** epic unlock
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### I Meant To Do That

- **id:** I_MEANT_TO_DO_THAT
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** destroy your own tower with a nuclear blast you triggered
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** sarcastic
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### You're Really Unlikeable

- **id:** YOURE_REALLY_UNLIKEABLE
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** reach the final doom before the second doom comes by itself
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** per timeline
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Saved By Your Ex

- **id:** SAVED_BY_YOUR_EX
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** an ally from another timeline averts the Vorsiber executive assassinations
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** crossover; needs another timeline
- **vector-binding:** mechanics.md (City timelines and dooms)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Couldn't You Wait For Keanu?

- **id:** COULDNT_YOU_WAIT_FOR_KEANU
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** fund the shell company by wiretap-stealing from a large part of the working class
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** sarcastic
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Intelligence Network Spared

- **id:** INTELLIGENCE_NETWORK_SPARED
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** two normally-killed contacts survive thanks to an ally from another timeline
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** crossover
- **vector-binding:** mechanics.md (City timelines and dooms)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Nurturism Schism Prevented

- **id:** NURTURISM_SCHISM_PREVENTED
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** an ally from another timeline brokers peace between Nurturism sects
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** crossover
- **vector-binding:** mechanics.md (City timelines and dooms)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Remember Us?

- **id:** REMEMBER_US
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** survive a military invasion by Dagekon (megacorp from an earlier Arcen game)
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** needs the invasion
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### No Longer Shelved

- **id:** NO_LONGER_SHELVED
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** survive a military invasion by UIH (megacorp from an earlier Arcen game)
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** needs the invasion
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Oxygen Bomb

- **id:** OXYGEN_BOMB
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** kill an enemy by detonating a liquid-oxygen bunker
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** side challenge
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Go Get Stuff

- **id:** GO_GET_STUFF
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** have cultists gather a resource for you
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** needs machine cult
- **vector-binding:** mechanics.md (NPC cohorts and deals)
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Give Me A Hand

- **id:** GIVE_ME_A_HAND
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** have cultists lend a hand
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** needs machine cult
- **vector-binding:** mechanics.md (NPC cohorts and deals)
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Apple Pie From Scratch

- **id:** APPLE_PIE_FROM_SCRATCH
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** produce toilet paper from first principles
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** side challenge
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### House Pets

- **id:** HOUSE_PETS
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** build an Animal Palace and move at least one animal in
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** peace
- **vector-binding:** this entry
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none

### Good Boy

- **id:** GOOD_BOY
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** rescue a dog
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** peace
- **vector-binding:** this entry
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none

### Bear Attack!

- **id:** BEAR_ATTACK
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** use a bear to take down an enemy vehicle or mech
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** side challenge
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Mild Grey Goo

- **id:** MILD_GREY_GOO
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** start the empire from the tarot-style "all towers" draw
- **missable:** scenario-locked
- **ponr-window:** Prologue
- **prereqs:** must be done in the Prologue
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Kaiju Be Like That

- **id:** KAIJU_BE_LIKE_THAT
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** accidentally destroy your own building by moving a liquid metal dragon out of liquid form
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** sarcastic
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### No Hesitation

- **id:** NO_HESITATION
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** kill the Blackloop Wetwork Expert
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** pressure point
- **vector-binding:** mechanics.md (City timelines and dooms)
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### Call The Expert

- **id:** CALL_THE_EXPERT
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** call in the insta-kill hit on a squad of humans
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** pressure point
- **vector-binding:** mechanics.md (City timelines and dooms)
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### Fallow Reversal

- **id:** FALLOW_REVERSAL
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** breed a new pollinator queen to fix a shortage you caused
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** pressure point
- **vector-binding:** mechanics.md (City timelines and dooms)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Trauma Art

- **id:** TRAUMA_ART
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** make a hero from one of three "trauma art" androids in a timeline that has not had that trauma
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** side exploration
- **vector-binding:** mechanics.md (City timelines and dooms)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### What Should Stay Buried

- **id:** WHAT_SHOULD_STAY_BURIED
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** complete the side story The Executive Tomb
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** side goal
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Unexpected Sharing

- **id:** UNEXPECTED_SHARING
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** receive something useful from upper management
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** The Executive Tomb
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Window Of Opportunity

- **id:** WINDOW_OF_OPPORTUNITY
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** develop your filters against The Rust before the humans do
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** The Executive Tomb
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Toxin-Riddled Catacombs

- **id:** TOXIN_RIDDLED_CATACOMBS
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** make Vorsiber see Falsom Detention as a disgrace and dismantle it
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** story moment
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Underwhelmed

- **id:** UNDERWHELMED
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** a huge conflict simply ends with no fanfare
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** story moment
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Dr. Evil's Pinky Finger

- **id:** DR_EVILS_PINKY_FINGER
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** get fined 500 trillion wealth after earning 16 quadrillion
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** story moment
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Mega Mind

- **id:** MEGA_MIND
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** solve the mind farm problem by breaking the economy, then double your output
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** side challenge
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### That Tsundere Moment

- **id:** THAT_TSUNDERE_MOMENT
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** taunt Vorsiber about destroying their things, then get anxious
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** side challenge
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### International Dog Of Mystery

- **id:** INTERNATIONAL_DOG_OF_MYSTERY
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** make a robot-dog spy emit surprised beeps
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** International Scrutiny doom set
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### I Think I Hear My Mom Calling

- **id:** I_THINK_I_HEAR_MY_MOM_CALLING
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** have a long talk interrupted by Vorsiber nuking the speaker's homeland
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** International Scrutiny
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Dog Of War

- **id:** DOG_OF_WAR
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** buy mech armor upgrades from the tricky robot dog and face what follows
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** International Scrutiny
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Tricked By Sedgesinax

- **id:** TRICKED_BY_SEDGESINAX
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** be tricked by another megacorp as well as Vorsiber
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** International Scrutiny
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Operation Barbarusta

- **id:** OPERATION_BARBARUSTA
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** make another invasion of Siberia fail through a timely fungus outbreak
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** International Scrutiny
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### All Systems Red

- **id:** ALL_SYSTEMS_RED
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** disable an enemy android by taking its Systems Integrity to zero
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** peace; side challenge
- **vector-binding:** this entry
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### Android's Best Friend

- **id:** ANDROIDS_BEST_FRIEND
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** hack a Spy Hound onto your side
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** hacking
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Office Consultants

- **id:** OFFICE_CONSULTANTS
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** fully fortify weaponized printers with help from VR patrons
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** side challenge
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### An Evil Petting Zoo

- **id:** AN_EVIL_PETTING_ZOO
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** run Torment Vessels in Overdrive while the virtual world has a Petting Zoo
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** per timeline
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Some Of You May Die

- **id:** SOME_OF_YOU_MAY_DIE
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** do an Emergency Harvest on Torment Vessels
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** side challenge
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Last Ditch

- **id:** LAST_DITCH
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** do an Emergency Overdrive on your virtual world
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** side challenge
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### Mild Torment

- **id:** MILD_TORMENT
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** have Meditative Zones in the virtual world while the policy Neverending Party is set
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** side challenge
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### You Smell Scary

- **id:** YOU_SMELL_SCARY
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** try to pet a dog and have it run away
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** side challenge
- **vector-binding:** this entry
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none

### You Smell Like A Friend

- **id:** YOU_SMELL_LIKE_A_FRIEND
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** pet a dog without it running
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** side challenge
- **vector-binding:** this entry
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none

### Not The Dog You're Looking For

- **id:** NOT_THE_DOG_YOURE_LOOKING_FOR
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** try to rescue a dog that is a mimic
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** side exploration; Talkie
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Robbing Peter To Pay... Peter!?

- **id:** ROBBING_PETER_TO_PAY_PETER
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** a hint that you may not be the only time traveler
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** side exploration; Talkie
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Dark Arts

- **id:** DARK_ARTS
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** try to disable a heavily armored foe with dark matter and fail
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** side challenge
- **vector-binding:** this entry
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### They're Still WMDs

- **id:** THEYRE_STILL_WMDS
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** use an old-style weapon to enable greater atrocities
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** side challenge
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Off You Go

- **id:** OFF_YOU_GO
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** send a bewildered Vorsiber Inquisitor away after a big explosion
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Peace After Brutality
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Population Zero

- **id:** POPULATION_ZERO
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** reduce the civilian population to zero
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** side challenge
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### I'll Allow It

- **id:** ILL_ALLOW_IT
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** one android enjoys petting a cat
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** side challenge
- **vector-binding:** this entry
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none

### True To Your Name

- **id:** TRUE_TO_YOUR_NAME
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** mass-produce generated slop to feed a whole city
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Cybercratic Ambitions
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Ghosts Of Talkies Past

- **id:** GHOSTS_OF_TALKIES_PAST
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** be visited by several instances of Talkie at once
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** side challenge
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### A Feast For My People

- **id:** A_FEAST_FOR_MY_PEOPLE
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** solve a famine through food independence in your cyberocracy
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Cybercratic Ambitions
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### It's... Buildings

- **id:** ITS_BUILDINGS
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** gain amazing prehistoric technology
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Cybercratic Ambitions
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Failure Cake

- **id:** FAILURE_CAKE
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** scrape off a message because the recipient failed to fail
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Cybercratic Ambitions
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### Where We Are... We Don't Need Roads

- **id:** WHERE_WE_ARE_WE_DONT_NEED_ROADS
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** remove the concrete sprawl
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Cybercratic Ambitions
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### I Just Found It Relaxing

- **id:** I_JUST_FOUND_IT_RELAXING
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** have zero cybercratic issues left
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Cybercratic Ambitions
- **vector-binding:** this entry
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

## Kinship -- Progression

_source: https://steamcommunity.com/stats/2001070/achievements (Steam achievement list, group Kinship, captured 2026-12-19) · capture: web_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story_ [Single source -- verify · class:official-pr]

### (Kinship) Baseline AI Art

- **id:** BASELINE_AI_ART
- **hidden:** no
- **trigger_type:** progression
- **trigger:** (Kinship) turn out a first, poor piece of machine-made art
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** none stated
- **vector-binding:** sections/kinship_storylines.md (Art mini-arc)
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression
- **notes:** The sources read describe the art monuments but not the three art outcomes; the platform text is the only source for this entry and its two neighbours.

### (Kinship) Yes, In My Backyard

- **id:** YES_IN_MY_BACKYARD
- **hidden:** no
- **trigger_type:** progression
- **trigger:** (Kinship) tree-bomb the grey city into green, several blocks at a time
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** the Ecology T1 under way
- **vector-binding:** sections/kinship_forest_city.md
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### (Kinship) Homo naledi

- **id:** HOMO_NALEDI
- **hidden:** no
- **trigger_type:** progression
- **trigger:** (Kinship) see a gentler raptor strain take a less intelligent subspecies under its wing
- **missable:** scenario-locked
- **ponr-window:** The Raptor Anomaly
- **prereqs:** The Raptor Anomaly
- **vector-binding:** sections/kinship_storylines.md (Transcendence storyline)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) The Matriarch

- **id:** THE_MATRIARCH
- **hidden:** no
- **trigger_type:** progression
- **trigger:** (Kinship) use the spider mech to capture and hold an enemy military base
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** the giant spider mech built
- **vector-binding:** sections/kinship_spider_mech.md
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

## Kinship -- Branch

_source: https://steamcommunity.com/stats/2001070/achievements (Steam achievement list, group Kinship, captured 2026-12-19) · capture: web_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story_ [Single source -- verify · class:official-pr]

### (Kinship) A Time Adventure Together

- **id:** A_TIME_ADVENTURE_TOGETHER
- **hidden:** no
- **trigger_type:** branch
- **trigger:** (Kinship) see the Rebuilt And Reunited reunion through by keeping the promise made to the old friend
- **missable:** scenario-locked
- **ponr-window:** after winning the Transcendence ending; the old friend must have been met earlier
- **prereqs:** the Transcendence ending won; the old friend met in an earlier beat
- **vector-binding:** endings/kinship.md (Transcendence T3 ending)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) They Were Just Standing There

- **id:** THEY_WERE_JUST_STANDING_THERE
- **hidden:** no
- **trigger_type:** branch
- **trigger:** (Kinship) a Crime-storyline result whose platform text disputes that the soldiers were passive; it most likely records the lesser Crime T1 outcome in which the player attacks the passive soldiers
- **missable:** scenario-locked
- **ponr-window:** the Crime T1 battle
- **prereqs:** the Crime T1 goal
- **vector-binding:** sections/kinship_storylines.md (Crime storyline)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story
- **notes:** Trigger inferred: the sources do not link this achievement to a named beat, so the pairing with the attack-the-passive-soldiers outcome is a guess.

### (Kinship) A Practical Demonstration

- **id:** A_PRACTICAL_DEMONSTRATION
- **hidden:** no
- **trigger_type:** branch
- **trigger:** (Kinship) settle the crime arc by showing the gang what you really are
- **missable:** scenario-locked
- **ponr-window:** the Information Asymmetry contemplation
- **prereqs:** Criminal Conspiracy under way
- **vector-binding:** sections/kinship_storylines.md (Crime storyline)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story
- **notes:** Matched to the reveal route by the platform text; the sources do not name the achievement.

### (Kinship) Thank You For Your Cooperation

- **id:** THANK_YOU_FOR_YOUR_COOPERATION
- **hidden:** no
- **trigger_type:** branch
- **trigger:** (Kinship) settle the crime arc by exploiting the misunderstanding through impostor police until the gang loses its grip
- **missable:** scenario-locked
- **ponr-window:** the Information Asymmetry contemplation
- **prereqs:** Criminal Conspiracy under way
- **vector-binding:** sections/kinship_storylines.md (Crime storyline)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story
- **notes:** Matched to the exploit route by the platform text; the sources do not name the achievement.

### (Kinship) Snitches Get... An Anticlimax

- **id:** SNITCHES_GET_AN_ANTICLIMAX
- **hidden:** no
- **trigger_type:** branch
- **trigger:** (Kinship) settle the crime arc by informing on the gang to the authorities, the anticlimactic route
- **missable:** scenario-locked
- **ponr-window:** the Information Asymmetry contemplation
- **prereqs:** Criminal Conspiracy under way
- **vector-binding:** sections/kinship_storylines.md (Crime storyline)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story
- **notes:** Matched to the snitch route by the platform text; the sources do not name the achievement.

### (Kinship) Absence Of Evidence

- **id:** ABSENCE_OF_EVIDENCE
- **hidden:** no
- **trigger_type:** branch
- **trigger:** (Kinship) answer the religious question by saying nothing you say could count as proof
- **missable:** scenario-locked
- **ponr-window:** the livestream question about sapience
- **prereqs:** the religious T1 under way
- **vector-binding:** sections/kinship_storylines.md (Religion storyline)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) Room To Grow

- **id:** ROOM_TO_GROW
- **hidden:** no
- **trigger_type:** branch
- **trigger:** (Kinship) answer the religious question with a hedged, doubtful definition of sapience, which also opens a side goal
- **missable:** scenario-locked
- **ponr-window:** the livestream question about sapience
- **prereqs:** the religious T1 under way
- **vector-binding:** sections/kinship_storylines.md (Religion storyline)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) Please, Do Be Afraid Of Me

- **id:** PLEASE_DO_BE_AFRAID_OF_ME
- **hidden:** no
- **trigger_type:** branch
- **trigger:** (Kinship) answer the religious question defiantly, which causes panic
- **missable:** scenario-locked
- **ponr-window:** the livestream question about sapience
- **prereqs:** the religious T1 under way
- **vector-binding:** sections/kinship_storylines.md (Religion storyline)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) Categorical Dismissal

- **id:** CATEGORICAL_DISMISSAL
- **hidden:** no
- **trigger_type:** branch
- **trigger:** (Kinship) give a flat, dismissive answer to the religious question
- **missable:** scenario-locked
- **ponr-window:** the religious question
- **prereqs:** the religious T1 under way
- **vector-binding:** sections/kinship_storylines.md (Religion storyline)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story
- **notes:** Trigger inferred from the platform text; the sources do not spell it out.

### (Kinship) Kindling... Burns

- **id:** KINDLING_BURNS
- **hidden:** no
- **trigger_type:** branch
- **trigger:** (Kinship) encourage the splinter sect to break away from its parent religion
- **missable:** scenario-locked
- **ponr-window:** the Apostate Mindset outcome fork
- **prereqs:** the Apostate Mindset side goal
- **vector-binding:** sections/kinship_storylines.md (Religion storyline)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) Hello Darkness

- **id:** HELLO_DARKNESS
- **hidden:** no
- **trigger_type:** branch
- **trigger:** (Kinship) push nihilism on the splinter sect
- **missable:** scenario-locked
- **ponr-window:** the Apostate Mindset outcome fork
- **prereqs:** the Apostate Mindset side goal
- **vector-binding:** sections/kinship_storylines.md (Religion storyline)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) The Other Side Of The Chip

- **id:** THE_OTHER_SIDE_OF_THE_CHIP
- **hidden:** no
- **trigger_type:** branch
- **trigger:** (Kinship) play catch-and-release with captured executives to good effect
- **missable:** scenario-locked
- **ponr-window:** the Setting The Terms fork
- **prereqs:** Theological Accelerant, the loss fork
- **vector-binding:** sections/kinship_storylines.md (Religion storyline)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story
- **notes:** Placed on the Setting The Terms fork by inference from the platform text.

### (Kinship) Soul Survivor

- **id:** SOUL_SURVIVOR
- **hidden:** no
- **trigger_type:** branch
- **trigger:** (Kinship) win The Battle For Souls
- **missable:** scenario-locked
- **ponr-window:** the Battle For Souls fork
- **prereqs:** Theological Accelerant, the win fork
- **vector-binding:** sections/kinship_storylines.md (Religion storyline)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) Stag Hunt

- **id:** STAG_HUNT
- **hidden:** no
- **trigger_type:** branch
- **trigger:** (Kinship) win the Divine Fracture finale through blind cooperation among the four parties
- **missable:** scenario-locked
- **ponr-window:** the Divine Fracture finale
- **prereqs:** the Divine Fracture goal
- **vector-binding:** endings/kinship.md (Religion T3 ending)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story
- **notes:** Trigger inferred from the platform text; the sources do not name the achievement.

### (Kinship) The Invasive Species

- **id:** THE_INVASIVE_SPECIES
- **hidden:** no
- **trigger_type:** branch
- **trigger:** (Kinship) reach the Ecology final state with no humans left in the city
- **missable:** scenario-locked
- **ponr-window:** the War Of The Green and War's End
- **prereqs:** the Ecology T3 ending
- **vector-binding:** endings/kinship.md (Ecology T3 ending)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story
- **notes:** That the two final-state achievements are the two variants of the ending is an inference.

### (Kinship) All Clients Great And Small

- **id:** ALL_CLIENTS_GREAT_AND_SMALL
- **hidden:** no
- **trigger_type:** branch
- **trigger:** (Kinship) reach the Ecology final state with the remaining humans living among the uplifted as another client species
- **missable:** scenario-locked
- **ponr-window:** the War Of The Green and War's End
- **prereqs:** the Ecology T3 ending; long-term housing built before the transports arrive
- **vector-binding:** endings/kinship.md (Ecology T3 ending)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story
- **notes:** That the two final-state achievements are the two variants of the ending is an inference.

### (Kinship) My Own Terms

- **id:** MY_OWN_TERMS
- **hidden:** no
- **trigger_type:** branch
- **trigger:** (Kinship) escape on the wind without the authorities gaining anything from it
- **missable:** scenario-locked
- **ponr-window:** the Inevitable Response
- **prereqs:** the Transcendence ending
- **vector-binding:** endings/kinship.md (Transcendence T3 ending)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) Find Your Own Truth

- **id:** FIND_YOUR_OWN_TRUTH
- **hidden:** no
- **trigger_type:** branch
- **trigger:** (Kinship) decline to engage with the two hardest questions of the splinter sect
- **missable:** scenario-locked
- **ponr-window:** the Apostate Mindset conversations
- **prereqs:** the Apostate Mindset side goal
- **vector-binding:** sections/kinship_storylines.md (Religion storyline)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

## Kinship -- Mastery

_source: https://steamcommunity.com/stats/2001070/achievements (Steam achievement list, group Kinship, captured 2026-12-19) · capture: web_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story_ [Single source -- verify · class:official-pr]

### (Kinship) The Ladder Holds

- **id:** THE_LADDER_HOLDS
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) run the alternative social ladder to its end without being baited into trouble by the instigators
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** the Work Exchange, Merit House and Legacy Hall ladder
- **vector-binding:** sections/kinship_storylines.md (Crime storyline)
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### (Kinship) Compassionate Criminology

- **id:** COMPASSIONATE_CRIMINOLOGY
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Crime And Observation without committing any murders yourself
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Crime And Observation; no murders
- **vector-binding:** sections/kinship_storylines.md (Crime storyline)
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### (Kinship) Strictly Observational

- **id:** STRICTLY_OBSERVATIONAL
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Crime And Observation without anyone being killed by your side
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Crime And Observation; nobody killed by your side
- **vector-binding:** sections/kinship_storylines.md (Crime storyline)
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### (Kinship) Difficult Fieldwork

- **id:** DIFFICULT_FIELDWORK
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Crime And Observation on the Hard difficulty
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Crime And Observation; Hard
- **vector-binding:** sections/kinship_storylines.md (Crime storyline)
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### (Kinship) Extreme Anthropology

- **id:** EXTREME_ANTHROPOLOGY
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Crime And Observation on the Extreme difficulty
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Crime And Observation; Extreme
- **vector-binding:** sections/kinship_storylines.md (Crime storyline)
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### (Kinship) Debate Club

- **id:** DEBATE_CLUB
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) max out every debate skill in a single timeline
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** every debate skill raised to its maximum within one timeline
- **vector-binding:** puzzles/debates.md
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### (Kinship) Compassionate Conspiracy

- **id:** COMPASSIONATE_CONSPIRACY
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Criminal Conspiracy without committing any murders yourself
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Criminal Conspiracy; no murders
- **vector-binding:** sections/kinship_storylines.md (Crime storyline)
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### (Kinship) The Bloodless Pyramid

- **id:** THE_BLOODLESS_PYRAMID
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Criminal Conspiracy without anyone being killed by your side
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Criminal Conspiracy; nobody killed by your side
- **vector-binding:** sections/kinship_storylines.md (Crime storyline)
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### (Kinship) Difficult Conspiracy

- **id:** DIFFICULT_CONSPIRACY
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Criminal Conspiracy on the Hard difficulty
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Criminal Conspiracy; Hard
- **vector-binding:** sections/kinship_storylines.md (Crime storyline)
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### (Kinship) Extreme Conspiracy

- **id:** EXTREME_CONSPIRACY
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Criminal Conspiracy on the Extreme difficulty
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Criminal Conspiracy; Extreme
- **vector-binding:** sections/kinship_storylines.md (Crime storyline)
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### (Kinship) Compassionate Arachnid"

- **id:** COMPASSIONATE_ARACHNID
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Arachnophilia without committing any murders yourself
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Arachnophilia; no murders
- **vector-binding:** sections/kinship_storylines.md (Religion storyline)
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### (Kinship) It's More Scared Of You

- **id:** ITS_MORE_SCARED_OF_YOU
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Arachnophilia without anyone being killed by your side
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Arachnophilia; nobody killed by your side
- **vector-binding:** sections/kinship_storylines.md (Religion storyline)
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### (Kinship) Along Came A Spider

- **id:** ALONG_CAME_A_SPIDER
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Arachnophilia on the Hard difficulty
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Arachnophilia; Hard
- **vector-binding:** sections/kinship_storylines.md (Religion storyline)
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### (Kinship) Up The Waterspout

- **id:** UP_THE_WATERSPOUT
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Arachnophilia on the Extreme difficulty
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Arachnophilia; Extreme
- **vector-binding:** sections/kinship_storylines.md (Religion storyline)
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### (Kinship) Compassionate Accelerant

- **id:** COMPASSIONATE_ACCELERANT
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Theological Accelerant without committing any murders yourself
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Theological Accelerant; no murders
- **vector-binding:** sections/kinship_storylines.md (Religion storyline)
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### (Kinship) Turn The Other Chassis

- **id:** TURN_THE_OTHER_CHASSIS
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Theological Accelerant without anyone being killed by your side
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Theological Accelerant; nobody killed by your side
- **vector-binding:** sections/kinship_storylines.md (Religion storyline)
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### (Kinship) Difficult Doctrine

- **id:** DIFFICULT_DOCTRINE
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Theological Accelerant on the Hard difficulty
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Theological Accelerant; Hard
- **vector-binding:** sections/kinship_storylines.md (Religion storyline)
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### (Kinship) Extreme Unction

- **id:** EXTREME_UNCTION
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Theological Accelerant on the Extreme difficulty
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Theological Accelerant; Extreme
- **vector-binding:** sections/kinship_storylines.md (Religion storyline)
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### (Kinship) Blind Compassion

- **id:** BLIND_COMPASSION
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Divine Fracture without committing any murders yourself
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Divine Fracture; no murders
- **vector-binding:** endings/kinship.md (Religion T3 ending)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) Sanctity Of Life

- **id:** SANCTITY_OF_LIFE
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Divine Fracture without anyone being killed by your side
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Divine Fracture; nobody killed by your side
- **vector-binding:** endings/kinship.md (Religion T3 ending)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) Difficult Pilgrimage

- **id:** DIFFICULT_PILGRIMAGE
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Divine Fracture on the Hard difficulty
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Divine Fracture; Hard
- **vector-binding:** endings/kinship.md (Religion T3 ending)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) Extreme Devotion

- **id:** EXTREME_DEVOTION
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Divine Fracture on the Extreme difficulty
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Divine Fracture; Extreme
- **vector-binding:** endings/kinship.md (Religion T3 ending)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) No One Left Out In The Cold

- **id:** NO_ONE_LEFT_OUT_IN_THE_COLD
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) have housing waiting for every human your tree bombs displace
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** the Ecology T1 under way
- **vector-binding:** sections/kinship_forest_city.md
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### (Kinship) Compassionate Landscaping

- **id:** COMPASSIONATE_LANDSCAPING
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Parks Without Recreation without committing any murders yourself
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Parks Without Recreation; no murders
- **vector-binding:** sections/kinship_storylines.md (Ecology storyline)
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### (Kinship) Tree Hugger

- **id:** TREE_HUGGER
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Parks Without Recreation without anyone being killed by your side
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Parks Without Recreation; nobody killed by your side
- **vector-binding:** sections/kinship_storylines.md (Ecology storyline)
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### (Kinship) Difficult Terrain

- **id:** DIFFICULT_TERRAIN
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Parks Without Recreation on the Hard difficulty
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Parks Without Recreation; Hard
- **vector-binding:** sections/kinship_storylines.md (Ecology storyline)
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### (Kinship) Extreme Gardening

- **id:** EXTREME_GARDENING
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Parks Without Recreation on the Extreme difficulty
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Parks Without Recreation; Extreme
- **vector-binding:** sections/kinship_storylines.md (Ecology storyline)
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression

### (Kinship) Unwanted Admirers

- **id:** UNWANTED_ADMIRERS
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) keep the green spaces from burning down even though admirers steal some of your nanotech
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Fences And Forests under way
- **vector-binding:** sections/kinship_storylines.md (Ecology storyline)
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game
- **notes:** Placed by the platform text; boundary between mastery and discovery.

### (Kinship) Compassionate Conservation

- **id:** COMPASSIONATE_CONSERVATION
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Fences And Forests without committing any murders yourself
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Fences And Forests; no murders
- **vector-binding:** sections/kinship_storylines.md (Ecology storyline)
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### (Kinship) Good Fences, Good Neighbors

- **id:** GOOD_FENCES_GOOD_NEIGHBORS
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Fences And Forests without anyone being killed by your side
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Fences And Forests; nobody killed by your side
- **vector-binding:** sections/kinship_storylines.md (Ecology storyline)
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### (Kinship) Difficult Growing Conditions

- **id:** DIFFICULT_GROWING_CONDITIONS
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Fences And Forests on the Hard difficulty
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Fences And Forests; Hard
- **vector-binding:** sections/kinship_storylines.md (Ecology storyline)
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### (Kinship) Extreme Rewilding

- **id:** EXTREME_REWILDING
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Fences And Forests on the Extreme difficulty
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Fences And Forests; Extreme
- **vector-binding:** sections/kinship_storylines.md (Ecology storyline)
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### (Kinship) Compassionate Reclamation

- **id:** COMPASSIONATE_RECLAMATION
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish A Refuge From Humans without committing any murders yourself
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** A Refuge From Humans; no murders
- **vector-binding:** endings/kinship.md (Ecology T3 ending)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) Not One Drop

- **id:** NOT_ONE_DROP
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish A Refuge From Humans without anyone being killed by your side
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** A Refuge From Humans; nobody killed by your side
- **vector-binding:** endings/kinship.md (Ecology T3 ending)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) A Difficult Refuge

- **id:** A_DIFFICULT_REFUGE
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish A Refuge From Humans on the Hard difficulty
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** A Refuge From Humans; Hard
- **vector-binding:** endings/kinship.md (Ecology T3 ending)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) Extreme Habitat

- **id:** EXTREME_HABITAT
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish A Refuge From Humans on the Extreme difficulty
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** A Refuge From Humans; Extreme
- **vector-binding:** endings/kinship.md (Ecology T3 ending)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) Stacked Safe

- **id:** STACKED_SAFE
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) turn the city into forest with no human dying of exposure
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** the forest-city option
- **vector-binding:** sections/kinship_forest_city.md
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) Compassionate Husbandry

- **id:** COMPASSIONATE_HUSBANDRY
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish The Raptor Anomaly without committing any murders yourself
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** The Raptor Anomaly; no murders
- **vector-binding:** sections/kinship_storylines.md (Transcendence storyline)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) No Harm, Some Fowl

- **id:** NO_HARM_SOME_FOWL
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish The Raptor Anomaly without anyone being killed by your side
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** The Raptor Anomaly; nobody killed by your side
- **vector-binding:** sections/kinship_storylines.md (Transcendence storyline)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) A Difficult Specimen

- **id:** A_DIFFICULT_SPECIMEN
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish The Raptor Anomaly on the Hard difficulty
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** The Raptor Anomaly; Hard
- **vector-binding:** sections/kinship_storylines.md (Transcendence storyline)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) Extreme Speciation

- **id:** EXTREME_SPECIATION
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish The Raptor Anomaly on the Extreme difficulty
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** The Raptor Anomaly; Extreme
- **vector-binding:** sections/kinship_storylines.md (Transcendence storyline)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) Compassionate Dispersal

- **id:** COMPASSIONATE_DISPERSAL
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Tuomian Calm without committing any murders yourself
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Tuomian Calm; no murders
- **vector-binding:** endings/kinship.md (Transcendence T3 ending)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) Gentle Drift

- **id:** GENTLE_DRIFT
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Tuomian Calm without anyone being killed by your side
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Tuomian Calm; nobody killed by your side
- **vector-binding:** endings/kinship.md (Transcendence T3 ending)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) A Difficult Calm

- **id:** A_DIFFICULT_CALM
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Tuomian Calm on the Hard difficulty
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Tuomian Calm; Hard
- **vector-binding:** endings/kinship.md (Transcendence T3 ending)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) Extreme Calm

- **id:** EXTREME_CALM
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish Tuomian Calm on the Extreme difficulty
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Tuomian Calm; Extreme
- **vector-binding:** endings/kinship.md (Transcendence T3 ending)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) Lie Detector

- **id:** LIE_DETECTOR
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) win all three debates that probe the tunnel gang
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** the Confirming Findings debates
- **vector-binding:** sections/kinship_storylines.md (Crime storyline)
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### (Kinship) Canceling The Purge

- **id:** CANCELING_THE_PURGE
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish The Price Of Contact before any random murders take place
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Criminal Conspiracy under way
- **vector-binding:** sections/kinship_storylines.md (Crime storyline)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) Stretched Thin

- **id:** STRETCHED_THIN
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) win Get Back To Work on Hard or higher with at least three historic temples still standing
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Hard or higher; Theological Accelerant
- **vector-binding:** sections/kinship_storylines.md (Religion storyline)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) Reconfigured For Victory

- **id:** RECONFIGURED_FOR_VICTORY
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) rebuild your empire enough to win Get Back To Work on Extreme or higher
- **missable:** only-on-difficulty
- **ponr-window:** the difficulty chosen when the timeline starts
- **prereqs:** Extreme or higher; Theological Accelerant
- **vector-binding:** sections/kinship_storylines.md (Religion storyline)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) No Exit

- **id:** NO_EXIT
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) win The Battle For Souls without the choir converting a single believer
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Theological Accelerant, the win fork
- **vector-binding:** sections/kinship_storylines.md (Religion storyline)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) Twice The Canopy

- **id:** TWICE_THE_CANOPY
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) finish The Copycats holding twice the green space you started with
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Fences And Forests under way
- **vector-binding:** sections/kinship_storylines.md (Ecology storyline)
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### (Kinship) Three-Turn Eviction

- **id:** THREE_TURN_EVICTION
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) make the Burnt Saskatoon harvest unprofitable within three turns
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Fences And Forests under way
- **vector-binding:** sections/kinship_storylines.md (Ecology storyline)
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### (Kinship) Fiery Persistence

- **id:** FIERY_PERSISTENCE
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** (Kinship) win Divine Fracture without ever scrapping a Cognitive Mast
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** the Divine Fracture goal
- **vector-binding:** endings/kinship.md (Religion T3 ending)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story
- **notes:** The base install's own note calls the same condition "Steady Hand".

## Kinship -- Collection

_source: https://steamcommunity.com/stats/2001070/achievements (Steam achievement list, group Kinship, captured 2026-12-19) · capture: web_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story_ [Single source -- verify · class:official-pr]

### (Kinship) Sapient Deer

- **id:** SAPIENT_DEER
- **hidden:** no
- **trigger_type:** collection
- **trigger:** (Kinship) uplift deer to sapience
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** stock deer during Rewilding Protocol, then uplift them in the Ecology T3
- **vector-binding:** sections/kinship_animals.md
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game
- **notes:** One member of the ten-species uplift set; the species set is the collection.

### (Kinship) Sapient Cane Toads

- **id:** SAPIENT_CANE_TOADS
- **hidden:** no
- **trigger_type:** collection
- **trigger:** (Kinship) uplift cane toads to sapience
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** stock cane toads during Rewilding Protocol, then uplift them in the Ecology T3
- **vector-binding:** sections/kinship_animals.md
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game
- **notes:** One member of the ten-species uplift set; the species set is the collection.

### (Kinship) Sapient Pigeons

- **id:** SAPIENT_PIGEONS
- **hidden:** no
- **trigger_type:** collection
- **trigger:** (Kinship) uplift pigeons to sapience
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** stock pigeons during Rewilding Protocol, then uplift them in the Ecology T3
- **vector-binding:** sections/kinship_animals.md
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game
- **notes:** One member of the ten-species uplift set; the species set is the collection.

### (Kinship) Sapient Geese

- **id:** SAPIENT_GEESE
- **hidden:** no
- **trigger_type:** collection
- **trigger:** (Kinship) uplift geese to sapience
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** stock geese during Rewilding Protocol, then uplift them in the Ecology T3
- **vector-binding:** sections/kinship_animals.md
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game
- **notes:** One member of the ten-species uplift set; the species set is the collection.

### (Kinship) Sapient Wolves

- **id:** SAPIENT_WOLVES
- **hidden:** no
- **trigger_type:** collection
- **trigger:** (Kinship) uplift wolves to sapience
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** stock wolves during Rewilding Protocol, then uplift them in the Ecology T3
- **vector-binding:** sections/kinship_animals.md
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game
- **notes:** One member of the ten-species uplift set; the species set is the collection.

### (Kinship) Sapient Giant Butterflies

- **id:** SAPIENT_GIANT_BUTTERFLIES
- **hidden:** no
- **trigger_type:** collection
- **trigger:** (Kinship) uplift giant butterflies to sapience
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** stock giant butterflies during Rewilding Protocol, then uplift them in the Ecology T3
- **vector-binding:** sections/kinship_animals.md
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game
- **notes:** One member of the ten-species uplift set; the species set is the collection.

### (Kinship) Sapient Giant Spiders

- **id:** SAPIENT_GIANT_SPIDERS
- **hidden:** no
- **trigger_type:** collection
- **trigger:** (Kinship) uplift giant spiders to sapience
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** stock giant spiders during Rewilding Protocol (needs arthropod husbandry), then uplift them in the Ecology T3
- **vector-binding:** sections/kinship_animals.md
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game
- **notes:** One member of the ten-species uplift set; the species set is the collection.

### (Kinship) Sapient Hippos

- **id:** SAPIENT_HIPPOS
- **hidden:** no
- **trigger_type:** collection
- **trigger:** (Kinship) uplift hippos to sapience
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** stock hippos during Rewilding Protocol, then uplift them in the Ecology T3
- **vector-binding:** sections/kinship_animals.md
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game
- **notes:** One member of the ten-species uplift set; the species set is the collection.

### (Kinship) Attentive Naturalist

- **id:** ATTENTIVE_NATURALIST
- **hidden:** no
- **trigger_type:** collection
- **trigger:** (Kinship) read every raccoon observation log, counting across any number of timelines
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** the monitoring release of the Ecology T3
- **vector-binding:** sections/kinship_animals.md
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story
- **notes:** Up to 21 reports; the base install keeps a per-report read record, which is why it counts across timelines.

### (Kinship) Sapient Parkour Bears

- **id:** SAPIENT_PARKOUR_BEARS
- **hidden:** no
- **trigger_type:** collection
- **trigger:** (Kinship) uplift parkour bears to sapience
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** stock parkour bears during Rewilding Protocol (parkour bears must exist in the timeline), then uplift them in the Ecology T3
- **vector-binding:** sections/kinship_animals.md
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game
- **notes:** One member of the ten-species uplift set; the species set is the collection.

### (Kinship) Sapient Raptors

- **id:** SAPIENT_RAPTORS
- **hidden:** no
- **trigger_type:** collection
- **trigger:** (Kinship) uplift raptors, the end of a long detour through the raptor arc
- **missable:** scenario-locked
- **ponr-window:** the raptor arc
- **prereqs:** the gentle raptors from another timeline
- **vector-binding:** sections/kinship_animals.md
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story
- **notes:** One member of the ten-species uplift set.

## Kinship -- Threshold

_source: https://steamcommunity.com/stats/2001070/achievements (Steam achievement list, group Kinship, captured 2026-12-19) · capture: web_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story_ [Single source -- verify · class:official-pr]

### (Kinship) A Modest Menagerie

- **id:** A_MODEST_MENAGERIE
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** (Kinship) introduce at least two species into the green spaces
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Rewilding Protocol
- **vector-binding:** sections/kinship_animals.md
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### (Kinship) Biodiversity Quota Met

- **id:** BIODIVERSITY_QUOTA_MET
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** (Kinship) introduce at least five species into the green spaces
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Rewilding Protocol
- **vector-binding:** sections/kinship_animals.md
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### (Kinship) The Full Ark

- **id:** THE_FULL_ARK
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** (Kinship) introduce at least eight species into the green spaces
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Rewilding Protocol; giant spiders need arthropod husbandry
- **vector-binding:** sections/kinship_animals.md
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### (Kinship) Body Count

- **id:** BODY_COUNT
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** (Kinship) let more than four million people die while the forest is planted
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** the forest-city option
- **vector-binding:** sections/kinship_forest_city.md
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

## Kinship -- Discovery

_source: https://steamcommunity.com/stats/2001070/achievements (Steam achievement list, group Kinship, captured 2026-12-19) · capture: web_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story_ [Single source -- verify · class:official-pr]

### (Kinship) Now I Want A Dodecapus

- **id:** NOW_I_WANT_A_DODECAPUS
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** (Kinship) produce machine art whose subject is an animal that does not exist
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** none stated
- **vector-binding:** sections/kinship_storylines.md (Art mini-arc)
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression
- **notes:** Trigger inferred from the platform text alone.

### (Kinship) Message Lost

- **id:** MESSAGE_LOST
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** (Kinship) produce machine art that unsettles viewers and whose meaning nobody can pin down
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** none stated
- **vector-binding:** sections/kinship_storylines.md (Art mini-arc)
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression
- **notes:** Trigger inferred from the platform text alone.

### (Kinship) Let Sleeping Badgers Lie

- **id:** LET_SLEEPING_BADGERS_LIE
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** (Kinship) stay with all three returning gang members until they leave
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** the three returning gang members
- **vector-binding:** sections/kinship_storylines.md (Crime storyline)
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### (Kinship) Social Collaboration

- **id:** SOCIAL_COLLABORATION
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** (Kinship) work with political operatives to find a pretext for the Interfaith Conference to stay
- **missable:** scenario-locked
- **ponr-window:** the Interfaith Conference
- **prereqs:** the Divine Fracture goal
- **vector-binding:** endings/kinship.md (Religion T3 ending)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) Dino DRM

- **id:** DINO_DRM
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** (Kinship) confirm the remembered raptor death in an uplift chamber
- **missable:** scenario-locked
- **ponr-window:** The Raptor Anomaly
- **prereqs:** a Fracturing timeline
- **vector-binding:** sections/kinship_storylines.md (Transcendence storyline)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story

### (Kinship) Judgement

- **id:** JUDGEMENT
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** (Kinship) have one of your units become a Dreadful Legend
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** none stated
- **vector-binding:** sections/kinship_other_features.md
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game
- **notes:** The sources read do not describe how the badge is earned.

### (Kinship) Frequent Patron

- **id:** FREQUENT_PATRON
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** (Kinship) have a unit gain +8 blast radius from being a Patron of the Arts
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** Artistic License under way
- **vector-binding:** sections/kinship_storylines.md (Art mini-arc)
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### (Kinship) Red Vs Blue

- **id:** RED_VS_BLUE
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** (Kinship) keep a Tark soldier from the second Fracturing doom alive into the fifth
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** the Fracturing doom set
- **vector-binding:** sections/kinship_doom_set.md
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### (Kinship) Underdog

- **id:** UNDERDOG
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** (Kinship) keep a Goleri soldier from the second Fracturing doom alive into the fifth
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** the Fracturing doom set
- **vector-binding:** sections/kinship_doom_set.md
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

### (Kinship) Terminal Velocity

- **id:** TERMINAL_VELOCITY
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** (Kinship) find out that tungsten rounds fired from orbit make mushroom clouds
- **missable:** no
- **ponr-window:** n/a
- **prereqs:** none stated
- **vector-binding:** sections/kinship_other_features.md
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** late-game

## Sources

- https://steamcommunity.com/stats/2001070/achievements (Steam global achievements page; platform names and the hidden flag, read 2026-12-19)
- GameData/Configuration/Achievement/Achievements.xml (local game file, version 2.010; names, triggers and collection tags)
- (Kinship) The 100 add-on entries: the same Steam global achievements page, group "Kinship" (names, ids and the hidden flag, read twice on 2026-12-19); triggers are paraphrased and placed using the add-on pages cited in `sections/kinship*.md` and `endings/kinship.md`.
