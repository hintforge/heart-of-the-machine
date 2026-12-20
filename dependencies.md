# Dependencies -- Heart of the Machine
<!-- hintforge · stitch pass · last run: 2026-12-20 -->
<!-- Every stitch run re-audits ALL existing edges + adds new ones. The per-edge convergence audit (open each cited source, verify the specific value) applies to every row in this file on every run, not just new candidates. A game patch, DLC, or new ingestion phase can change facts that existing edges cite -- only a full re-audit catches that. See `stitch_and_zipper.md` Phase B "Re-run scope: always full." Inconsistencies (cited source contradicts edge text) land in the `## Corpus inconsistencies` section; the edge row stays in place. -->

## Cross-system edges

| Edge ID | System A | System B | Dependency description | Confidence | tier | Source files |
|---------|----------|----------|------------------------|------------|------|--------------|
| DEP-001 | Intelligence Class | Chapter One | Reaching Intelligence Class 3 (the project "Reach Intelligence Class 3", which exists in two variants) ends Chapter One; the chapter counter moves to Two when the first VR scene is opened afterwards. | high | none | sections/chapter_one.md, sections/progression.md, mechanics.md, items/projects.md |
| DEP-002 | Intelligence Class | Chapter Two | Reaching Intelligence Class 4 (the project "Reach Intelligence Class 4") ends Chapter Two; from Class 4 up the timeline mechanic opens. | high | progression | sections/chapter_two.md, sections/progression.md, mechanics.md, items/projects.md |
| DEP-003 | Chapter Two | Structure types | When the chapter counter reaches Two the Freestanding Construction unlock is granted on its own, and the structure types that list it as their unlock (117 rows of the structure table) stay locked until then. | high | progression | sections/progression.md, items/unlocks_other.md, items/structures.md, items/upgrades.md |
| DEP-004 | Chapter Five | Daring Shop purchases | Ziggurats cannot be built on before Chapter 5, which is the only place where some Daring Shop purchases become free (after a per-purchase number of purchases). | high | late-game | sections/timelines.md, items/unlocks_other.md |

### Optional cluster links

Each independently testable relationship gets its own DEP row and audit. A genuinely indivisible relationship stays one row. When several rows describe facets of one cluster, the Cross-system edges table may add `Related DEP(s)` after Source files; list only DEP IDs that exist in this file. The default six-column table remains valid, and existing guides require no migration. A shared name alone does not justify a relationship.

## PoNR / lockout edges

| Edge ID | Trigger | Locked out | Notes | tier | Source files |
|---------|---------|------------|-------|------|--------------|
| PON-001 | (Kinship) The third, defiant answer to the religious question ("not theologically safe") | The religious second and third goals of the Religion storyline | The other two answers keep the second goal open. | story | sections/kinship_storylines.md, sections/kinship.md, endings/kinship.md |
| PON-002 | (Kinship) Starting a third-tier goal | The other ending scenarios in that timeline | First- and second-tier goals can all be done first, in any mix. | late-game | endings/kinship.md, sections/missables.md |

## Missable / sequencing dependencies

| Edge ID | Action | Window | Consequence | tier | Source files |
|---------|--------|--------|-------------|------|--------------|
| SEQ-001 | Keep the character "Tech 4000" alive | Prologue for Original Body; Chapter One for Preserved Body | Dying earlier closes the window for that achievement. | progression | sections/missables.md, sections/prologue.md, achievements.md |
| SEQ-002 | (Kinship) Engage the Geneticist Exalter | Before the fourth doom of the first doom set (Religious Schism, turn 400); the Fracturing doom set avoids that death | The Ecology storyline and animal uplift need the character alive; later it may die. | progression | sections/kinship_storylines.md, sections/missables.md, sections/timelines.md, sections/story_notes.md, mechanics.md |

## Stitch run log

| Date | Scope | Edges written | Edges proposed (pending) | Inconsistencies surfaced | Model |
|------|-------|---------------|--------------------------|--------------------------|-------|
| 2026-12-20 | full | 8 | 0 | 2 (resolved in 5b) | AI agent |

<!-- Inconsistencies surfaced: count from the per-edge convergence audit (stitch_and_zipper.md Phase B). Counts must be derived by reading this file, not recalled. A non-zero count requires an explicit chat call-out and, in the Corpus inconsistencies section below, either at least one populated row (inconsistencies still open) or, when every one was resolved in stitch step 5b and its row removed, the cell written as `N (resolved in 5b)`. -->

## Corpus inconsistencies

Stitch's per-edge convergence audit (see [`stitch_and_zipper.md`](https://github.com/hintforge/builder/blob/main/stitch_and_zipper.md) Phase B) populates this section when a candidate edge's cited sources contradict each other. Each row records the contradiction; resolving it is the user's call (or a follow-up doctor / ingestion run). Edges blocked on an unresolved entry are NOT written to the tables above until the inconsistency is closed.

| Detected | Files | Conflicting values | Suspected authoritative source | Status |
|----------|-------|--------------------|--------------------------------|--------|

<!-- Status vocabulary: open (just surfaced) | resolved (user picked authoritative value + corrected the other file) | accepted (user accepted both -- rare; usually means the claim is genuinely ambiguous in-game). When status flips to resolved, the next stitch run can re-evaluate the edge. -->
