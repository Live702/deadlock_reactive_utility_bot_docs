**Interface:** 2026.11.23-02.04_spec_alphalisk-headerv1.md (Last known at file-time, leaf dominant, root truth)
**Author:** /mnt/c/Users/{username}/source/repos/deadlock_reactive_utility_bot_docs
**Created:** 2026.12.09-15.04.46
**Updated:** 2026.12.09-15.04.46
**Purpose:** Collect every current documentation figure in one place for visual review.
**Audience:** The attending developer.
**PII Exposure:** 0
**Machine Exposure:** 1 (scrubbed author root)

```tags
RM.doc.kind: chapter
RM.lifecycle.stage: maintained
RM.prov.author: n3 (Codex), at the attending developer’s direction
RM.prov.grounding: Current figures in the documentation chapters and appendices
```

# N02 — All current diagrams


## fig.1 — The Deadlock bot workspace

**Original — before this color pass**

[![fig.1 — The Deadlock bot workspace](diagrams-original/historical-workspace-team-map-before-palette-review.svg)](diagrams-original/historical-workspace-team-map-before-palette-review.svg)

**Revised**

[![fig.1 — The Deadlock bot workspace](diagrams/historical-workspace-team-map.svg)](diagrams/historical-workspace-team-map.svg)

**Optional — role labels fitted to their cards**

[![fig.1 — Workspace with fitted role labels](diagrams/historical-workspace-team-map-label-fit-review.svg)](diagrams/historical-workspace-team-map-label-fit-review.svg)


## fig.2 — Alphalisk ideation, approval and development

[![fig.2 — Alphalisk ideation, approval and development](diagrams/alphalisk-flow-cut-12.svg)](diagrams/alphalisk-flow-cut-12.svg)


## fig.3 — The bot development and testing loop

**Original — before this color pass**

[![fig.3 — The bot development and testing loop](diagrams-original/bot-behavior-refinement-flow-before-palette-review.svg)](diagrams-original/bot-behavior-refinement-flow-before-palette-review.svg)

**Revised**

[![fig.3 — The bot development and testing loop](diagrams/bot-behavior-refinement-flow.svg)](diagrams/bot-behavior-refinement-flow.svg)


## fig.4 — Process containment and game interfaces

[![fig.4 — Process containment and game interfaces](diagrams/historical-run183-containment-interfaces.svg)](diagrams/historical-run183-containment-interfaces.svg)


## fig.5 — Perception and diagnostic inputs

**Original — before this color pass**

[![fig.5 — Perception and diagnostic inputs](diagrams-original/perception-inputs-before-palette-review.svg)](diagrams-original/perception-inputs-before-palette-review.svg)

**Revised**

[![fig.5 — Perception and diagnostic inputs](diagrams/perception-inputs.svg)](diagrams/perception-inputs.svg)


## fig.6 — The developer’s starting meta flow

```
Which phase am I in?
├─ two Walkers have fallen, or any T3 is at half health or lower → ENDING
├─ my lane is won or lost, the other lanes are roaming, or another Walker needs me → ROAMING
└─ otherwise → LANING

Where is safe?
├─ behind my wave, or near my teammates → SAFE
└─ near strong or unseen enemies → DANGEROUS

What do I do? (every moment: list my options, score them, do the best one)
├─ ALWAYS
│  ├─ get out of danger (low health, tower fire, Walker slam)
│  ├─ catch my wave if it is safe ← my default
│  ├─ take and deny souls
│  ├─ fight an enemy I can beat
│  ├─ hit the tower while my wave tanks it
│  └─ buy the next item, once my souls reach its cost (from 800)
├─ FROM 2 MINUTES
│  └─ take my side camp (the camp next to my lane)
├─ FROM 5 MINUTES
│  └─ take the rune
├─ ROAMING adds
│  ├─ catch other lanes' waves (still beats camps)
│  ├─ farm the other safe camps
│  ├─ take sinners, if my health is above what they would deal
│  ├─ defend a threatened Walker ← top priority
│  ├─ gank a lane
│  ├─ join useful fights
│  ├─ run the Urn
│  └─ split push
└─ ENDING adds
   ├─ mid boss
   ├─ push to the base, shrines and Patron
   └─ defend our base
```


## fig.7 — The reactive utility decision cycle

**Original — before this color pass**

[![fig.7 — The reactive utility decision cycle](diagrams-original/reactive-utility-selection-cycle-before-palette-review.svg)](diagrams-original/reactive-utility-selection-cycle-before-palette-review.svg)

**Revised**

[![fig.7 — The reactive utility decision cycle](diagrams/reactive-utility-selection-cycle.svg)](diagrams/reactive-utility-selection-cycle.svg)


## fig.8 — Native aim and reconstruction paths

[![fig.8 — Native aim and reconstruction paths](diagrams/native-bridge-and-reconstruction.svg)](diagrams/native-bridge-and-reconstruction.svg)


## fig.9 — Historical movement controllers

[![fig.9 — Historical movement controllers](diagrams/historical-movement-paths.svg)](diagrams/historical-movement-paths.svg)


## fig.10 — Modular responsibilities

[![fig.10 — Modular responsibilities](diagrams/intended-modular-architecture.svg)](diagrams/intended-modular-architecture.svg)


## fig.11 — Reconstruction evidence

**Original — before this color pass**

[![fig.11 — Reconstruction evidence](diagrams-original/reconstruction-evidence-stages-before-palette-review.svg)](diagrams-original/reconstruction-evidence-stages-before-palette-review.svg)

**Revised**

[![fig.11 — Reconstruction evidence](diagrams/reconstruction-evidence-stages.svg)](diagrams/reconstruction-evidence-stages.svg)


## fig.12 — Valve brain tasks and execution

**Original — before this color pass**

[![fig.12 — Valve brain tasks and execution](diagrams-original/valve-brain-task-cycle-before-palette-review.svg)](diagrams-original/valve-brain-task-cycle-before-palette-review.svg)

**Revised**

[![fig.12 — Valve brain tasks and execution](diagrams/valve-brain-task-cycle.svg)](diagrams/valve-brain-task-cycle.svg)
