**Interface:** 2026.11.23-02.04_spec_alphalisk-headerv1.md (Last known at file-time, leaf dominant, root truth)
**Author:** /mnt/c/Users/{username}/source/repos/deadlock_reactive_utility_bot_docs
**Created:** 2026.12.09-01.25
**Updated:** 2026.12.09-03.36
**Purpose:** Collect all twelve documentation figures, showing available originals or pre-color versions followed by the current drawings for review.
**Audience:** The attending developer.
**PII Exposure:** 0
**Machine Exposure:** 1 (scrubbed author root)

```tags
RM.doc.kind: chapter
RM.lifecycle.stage: draft
RM.prov.author: n1 (Claude), with n3 (Codex), at the attending developer's direction
RM.prov.grounding: Preserved pre-refresh artwork, the pre-color Alphalisk cut, current chapter figures and the current diagrams folder
```

# N0 — Original and current diagrams

All twelve figures used in the documentation are collected here. Where an original drawing or pre-color version is available, it appears first, followed by the current version. The Alphalisk figures and the developer’s meta flow follow the existing comparisons below. Original drawings are preserved in `diagrams-original/`.

## fig.4 — Process containment and game interfaces

Used in [D03](D03_how_our_code_reaches_the_game.md).

**Original**

[![Original: fig.4 — Process containment and game interfaces](diagrams-original/historical-run183-containment-interfaces.svg)](diagrams-original/historical-run183-containment-interfaces.svg)

**Current**

[![Current: fig.4 — Process containment and game interfaces](diagrams/historical-run183-containment-interfaces.svg)](diagrams/historical-run183-containment-interfaces.svg)

## fig.5 — Perception and diagnostic inputs

Used in [D04](D04_perception_reactive_utility_and_meta.md).

**Original**

[![Original: fig.5 — Perception and diagnostic inputs](diagrams-original/perception-inputs.svg)](diagrams-original/perception-inputs.svg)

**Current**

[![Current: fig.5 — Perception and diagnostic inputs](diagrams/perception-inputs.svg)](diagrams/perception-inputs.svg)

## fig.7 — The reactive utility decision cycle

Used in [D04](D04_perception_reactive_utility_and_meta.md).

**Original**

[![Original: fig.7 — The reactive utility decision cycle](diagrams-original/reactive-utility-selection-cycle.svg)](diagrams-original/reactive-utility-selection-cycle.svg)

**Current**

[![Current: fig.7 — The reactive utility decision cycle](diagrams/reactive-utility-selection-cycle.svg)](diagrams/reactive-utility-selection-cycle.svg)

## fig.8 — Native aim and reconstruction paths

Used in [D05](D05_aim_controller.md).

**Original**

[![Original: fig.8 — Native aim and reconstruction paths](diagrams-original/native-bridge-and-reconstruction.svg)](diagrams-original/native-bridge-and-reconstruction.svg)

**Current**

[![Current: fig.8 — Native aim and reconstruction paths](diagrams/native-bridge-and-reconstruction.svg)](diagrams/native-bridge-and-reconstruction.svg)

## fig.9 — Historical movement controllers

Used in [D06](D06_movement_controller.md).

**Original**

[![Original: fig.9 — Historical movement controllers](diagrams-original/historical-movement-paths.svg)](diagrams-original/historical-movement-paths.svg)

**Current**

[![Current: fig.9 — Historical movement controllers](diagrams/historical-movement-paths.svg)](diagrams/historical-movement-paths.svg)

## fig.10 — Modular responsibilities (A1)

Used in [A1](A1_reuse_philosophy.md).

**Original**

[![Original: Appendix A1 — Reuse philosophy](diagrams-original/intended-modular-architecture.svg)](diagrams-original/intended-modular-architecture.svg)

**Current**

[![Current: Appendix A1 — Reuse philosophy](diagrams/intended-modular-architecture.svg)](diagrams/intended-modular-architecture.svg)

## fig.11 — Reconstruction evidence (A2)

Used in [A2](A2_decompilation.md).

**Original**

[![Original: Appendix A2 — Decompilation](diagrams-original/reconstruction-evidence-stages.svg)](diagrams-original/reconstruction-evidence-stages.svg)

**Current**

[![Current: Appendix A2 — Decompilation](diagrams/reconstruction-evidence-stages.svg)](diagrams/reconstruction-evidence-stages.svg)

## fig.12 — Valve brain tasks and execution (A3)

Used in [A3](A3_valve_brain.md).

**Original**

[![Original: Appendix A3 — Valve’s brain and the replica](diagrams-original/valve-brain-task-cycle.svg)](diagrams-original/valve-brain-task-cycle.svg)

**Current**

[![Current: Appendix A3 — Valve’s brain and the replica](diagrams/valve-brain-task-cycle.svg)](diagrams/valve-brain-task-cycle.svg)

## fig.1 — The Deadlock bot workspace

Used in [D02](D02_alphalisk_and_fab.md#fig-1).

**Original supplied workspace map**

[![Original supplied workspace map](diagrams/historical-workspace-team-map.png)](diagrams/historical-workspace-team-map.png)

**Current**

[![Current: fig.1 — The Deadlock bot workspace](diagrams/historical-workspace-team-map.svg)](diagrams/historical-workspace-team-map.svg)

## fig.2 — Alphalisk ideation, approval and development

Used in [D02](D02_alphalisk_and_fab.md#fig-2).

**Before the container-color pass — same approved flow and layout**

[![Before container colors: fig.2 — Alphalisk ideation, approval and development](diagrams-original/alphalisk-flow-before-container-colors.svg)](diagrams-original/alphalisk-flow-before-container-colors.svg)

**Current**

[![Current: fig.2 — Alphalisk ideation, approval and development](diagrams/alphalisk-flow-cut-12.svg)](diagrams/alphalisk-flow-cut-12.svg)

## fig.3 — The bot development and testing loop

Used in [D02](D02_alphalisk_and_fab.md#fig-3).

**Original**

[![Original: fig.3 — The bot development and testing loop](diagrams-original/bot-behavior-refinement-flow.svg)](diagrams-original/bot-behavior-refinement-flow.svg)

**Current**

[![Current: fig.3 — The bot development and testing loop](diagrams/bot-behavior-refinement-flow.svg)](diagrams/bot-behavior-refinement-flow.svg)

## fig.6 — The developer’s starting meta flow

Used in [D04](D04_perception_reactive_utility_and_meta.md#fig-6). This is the current outline from that chapter.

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
