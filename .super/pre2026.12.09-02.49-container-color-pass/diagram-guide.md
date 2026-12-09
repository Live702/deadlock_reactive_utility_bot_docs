**Interface:** 2026.11.23-02.04_spec_alphalisk-headerv1.md (Last known at file-time, leaf dominant, root truth)
**Author:** /mnt/c/Users/{username}/source/repos/deadlock_reactive_utility_bot_docs
**Created:** 2026.12.09-01.43
**Updated:** 2026.12.09-02.41
**Purpose:** Turn the attending developer's detailed D02 diagram review into reusable rules for modeling, arranging, labeling and validating technical diagrams.
**Audience:** Diagram authors, implementing LLMs and reviewers of this documentation.
**PII Exposure:** 0
**Machine Exposure:** 1 (scrubbed author root)

```tags
RM.doc.kind: helper
RM.lifecycle.stage: review
RM.prov.author: n3 (Codex), consolidating the attending developer's diagramming corrections
RM.prov.grounding: USER's D02 fig.2 review and subsequent corrections in the retained conversation; the preserved diagram cuts; the Occult Industrial visual guide; the hot-sauce documentation tone guide; N2's design-rationale records, treated as analysis rather than USER rulings
RM.prov.scope: Authoring guidance; creating this guide does not authorize changes to existing diagrams
```

# Technical diagram design: lessons from the D02 review

A diagram succeeds when a reader unfamiliar with the system can explain how it works: what the parts are, who acts, what passes between them, where state persists, and what happens next. Its layout should make those relationships easier to understand. Its appearance should make the reader willing and able to study them.

The top-level commander's intent is the human sniff test: nobody looking at the result should think, “Huh, a human did not do that.” The diagram should show deliberate judgment in its relationships, spacing and composition. Attractive colors cannot compensate for an obviously careless route or an awkward layout.

This guide captures the lessons developed while reviewing D02's Alphalisk flow. Use its general rules for other diagrams; use its Alphalisk examples where that subject applies. The [Occult Industrial guide](2026-12-03-21-34_helper_occult-industrial-style-guide.md) supplies the existing palette and component styling. The rules here add the modeling and layout discipline learned afterward.

## 1. Preserve the explanation before improving the appearance

Identify the question the diagram answers and the distinctions its reader needs. An architecture diagram may explain containment, interfaces and execution ownership. A workflow may explain decisions, iteration and approval. Choose a structure that teaches that subject; the three-column Alphalisk arrangement is not a template for every system.

Read the relevant files and inspect the original artwork before redrawing it. Establish which relationships are implemented, intended, historical or observed. Preserve material technical details and distinguish those states wherever their difference affects interpretation. Replacing a detailed interface diagram with attractive generic boxes can destroy its explanation.

Preserve the original's useful complexity. A simpler drawing is an improvement only if it still explains the important relationships. Moving methods and interface descriptions into a numbered lookup table can make a graph less useful by requiring the reader to repeatedly look away from the connection being explained. Keep the necessary relationship detail in the graph; use references for genuinely supplemental detail.

The original artwork is evidence of the explanation that must survive. Compare the original and candidate while reviewing. A changed arrow, removed boundary or shorter label can change the model even when the edit appears cosmetic.

Include diagrams where a reasonable intended reader would materially benefit and the figure fits the document's flow. There is no diagram quota and no requirement to put a diagram first. Each figure should earn its space through comprehension.

## 2. Draw the real process, including its iteration

A list of activities does not necessarily describe a pipeline. Look for repeated refinement, optional investigation, concurrent work, shared resources and user decisions. Expand the subprocess that explains how the system actually operates instead of compressing it into a vague box.

For Alphalisk, discussion is an iterative exchange with the front man, ARCH and the available fleet. The developer can ask questions, consult existing knowledge, supply material, refine the conception and request research. Research and technical spikes are optional activities within that refinement loop; findings return to the conversation. A technical spike is a focused investigation that reduces uncertainty about an implementation.

The knowledge library grows throughout. Conversation records, product vision, requirements, research, learnings and developer-supplied material contribute to it. It is also consulted throughout. It is not a mandatory station that work must pass through once.

When drawing a decision, show what each consequential outcome does. A failed implementation-readiness decision returns to refinement. A research decision can proceed without research. Avoid adding a required MVP, investigation or approval merely because a draft placed it on the main vertical line. An MVP is a first working version; its implementation planning belongs where the actual process plans that work.

For each loop, establish what information or work changes, where that change is retained, and where execution re-enters. Preserve useful context across iterations rather than making every return imply that the entire project restarts.

## 3. Make responsibility visible through placement

Use columns when they explain who acts or where information belongs. In the D02 pattern:

| Column | Main content | Meaning of the smaller text |
|---|---|---|
| 1 — USER | The attending developer's discussion, direction, approval and review | How the developer participates: for example, Codex Phone App (voice), Claude Code terminal or direct testing |
| 2 — Instances | The agents' reasoning, coordination and implementation work | The participating roles and their interaction: for example, `front man & ARCH, ARCH → fleet` |
| 3 — Records | Persistent project knowledge, work records and communication state | The actual record type or subsystem: for example, `research · helper · hints` or `tickets/sprints/` |

An instance is a durable agent conversation with an assigned role. The front man attends to the developer's dialogue while ARCH coordinates ongoing work. Interlace lets ARCH follow that dialogue while work continues. Use role names in the reusable process model; use instance numbers and model identities when the subject is a particular workspace snapshot.

The normal project flow has USER setting outcomes and changing requirements, with ARCH translating them into ticket work. Show that division without implying that USER lacks authority to intervene. Do not move ticket-pool administration into the user column simply to fill space.

Use arrows in the role subtext when they clarify an interaction. For example, `interlace (voice) → ARCH → research servitor` explains how findings reach the discussion more precisely than a bare instance identifier.

## 4. Give persistent records their actual role

A record beside a process step is an output or a source of context, not automatically the next stage of execution. Draw writes and reads according to what actually happens.

In D02, Discuss & Refine produces three distinct outputs: conversation records, learnings & redirections, and product vision & requirements. Those are one-way outputs. The knowledge library's separate input to Ideation is labeled `provides context`. A two-way arrow directly between discussion and a conversation record would blur that distinction.

Developer-supplied materials include source code, other files and imported references as well as Markdown. Distinguish these supplied materials from records developed through the project's own work.

Use real project terminology and only record types supported by the project files. Tests, code, runs and replays are work or evidence, not invented Markdown types. Tickets and sprint records use their own work-tracking format. They still belong in the diagram when they explain where work state persists. Research findings normally produce research or guidance records; a specification is not a generic synonym for every research output.

Place the concise table defining unfamiliar record types before the figure that uses them. Keep figure subtext for the types or subsystem actually represented. A root-level framework type is not evidence that this project uses it. In particular, do not add `env`, `patch`, `log` or another type to a project diagram merely because it exists in a taxonomy.

## 5. Model tasking, work periods and review separately

Tasking follows ideation. In the reviewed Alphalisk flow, USER requests a commander's intent (CI), ARCH drafts or revises it, and USER reviews, edits and approves it before ARCH proceeds with the work. The CI states USER's target goal and intended outcome: where the work must lead.

Define the CI once in its record box. Keep the action boxes sparse: Request a CI; Draft or revise; Review & approve. Repeating its definition in every box makes a simple interaction harder to follow.

A chug is the period for which USER leaves the agents working on their instructions. Its boundary is independent of a sprint's boundary. One chug can span multiple sprints, and a sprint can continue across chugs. A nested sprint flow shows work that can occur during that period; it must not imply a permanent one-to-one relationship or that interrupting a chug closes a sprint.

Agent testing is part of implementation. User review happens when a candidate is ready for the user's judgment; it is not automatically required after every sprint or only after a chug ends. Show overlapping work where applicable: presenting a candidate need not stop other authorized work while USER reviews it.

Give review outcomes a real continuation. In the specified D02 flow, acceptance returns to Ideation when USER chooses the next direction. A rejected implementation can return for correction under the existing CI. Changed requirements return to refinement and the appropriate CI review. An agent's completion claim does not stand in for USER's acceptance.

Draw the actual authorization conditions. A group boundary or the word chug cannot establish whether a go covers a particular sprint. Do not turn an unresolved permission question into a diagrammed rule.

## 6. Build a predominantly vertical reading path

Make the principal progression read from top to bottom. Place each major stage on a distinct row during structural review so its position and ordering are easy to discuss. Empty cells are useful when they keep ownership or sequence clear.

Use side-by-side nodes for a meaningful branch, parallel activity or internal subprocess. The research decision and the investigation it may request can occupy separate subcolumns within the instance column. Multiple boxes may share a row within a coherent group; this is not a universal one-box-per-row restriction.

Arrange related outputs beside their producing step. When three record areas are produced by a discussion, align the first beside that discussion and stack the related outputs in the records column. Move later stages down to make room instead of squeezing the new material into a crowded gap.

Align cross-column peers when they exchange material. Supply Reference Material and Developer-Supplied Materials can share a row and use a straight horizontal connector. A complicated route into the top of the destination adds no explanation there.

Use extra canvas height or narrower neighboring boxes when that gives a return path room to breathe. Solve congestion by arranging the subprocess, not by making every label smaller or adding a staircase of bends.

## 7. Groups describe meaningful scope

Use rounded rectangles as the default for this flow's nodes and enclosing groups. Keep the knowledge library and Command subsystem rectangular, consistent with the rest of the drawing. Introduce another shape only when it explains a meaningful distinction; decorative circles made the library harder to relate to the flow.

A group should say what its contents have in common. Ideation, Tasking, Command, a sprint flow and user review are different scopes. Nested groups explain genuine subprocesses. The chug can span user and agent activity; the ticket/sprint subprocess normally involves agents and work records.

Every process node must have an explicit incoming or outgoing connection to the flow. A terminal branch is appropriate only when the process truly ends there. Being inside a connected group does not explain a disconnected process box.

Distinguish group-level explanation from process nodes. Descriptive text may sit directly inside its owning frame; it need not become an extra box with an invented action. In the movement comparison, near-goal axis scaling and the limits of the input-helper source reading describe HMC, while scheduler dependence describes NVMC. The redraw incorrectly promoted those explanations into floating cards labeled Additional Work in Our Path and Scheduler Dependency. Keep such explanations inside the relevant controller group, or visibly attach an annotation to the specific element it qualifies.

A connection into a group stops at the group boundary unless it actually targets a child process. In the D02 correction, the library's context line turns onto Ideation's centerline and stops at the group's boundary. The line from Front Man & ARCH is a different input with its own alignment into the discussion. Similar color does not make these the same connection.

A merge must explain what it means. HMC and NVMC are alternative configurations that supply the same player-movement interface. Their arrows may converge into a single input-command path; the junction must communicate selection between configurations rather than the simultaneous combination of two active commands. Preserve what the shared command contains: forward/sideways axes and button bits drive ordinary pawn movement.

Keep distinct modules visible. Movement and Aim belong within the Execution Adapters group as separate items, each connected to its input and output. A group heading that names both is insufficient when their independent responsibilities are the point of the figure.

Reserve connector lanes through a group’s header area as well as its body. An incoming line and an internal branch must both clear the title, including the width it may gain under the intended font. Leave generous space rather than relying on a near miss.

Give nested frames visible separation. Their borders should not sit on top of each other or run through child reference labels. Align related group bottoms when they represent the same extent; D02's knowledge-library and tasking groups were explicitly brought to a shared bottom edge.

## 8. Route connectors with the fewest useful turns

Least surprising wins. Use the simple shape or straight arrow unless the more complex choice adds meaning. Establish a visual grammar and apply it consistently: a reader should not have to invent a reason for an exceptional route.

Preserve symmetry where the relationships are equivalent. If the right side of a loop uses a direct vertical connection, use the corresponding direct connection on the left when the geometry permits. Change the arrow's color or line style if its meaning differs; that difference alone does not justify changing its route or direction of entry.

Worked example from the N0 review: stages 1 → 2 → 3 lead into execution adapters and the engine/player input path. Close the cycle with a straight upward arrow from the engine/player input box into the center of Perception. Do not send it under and around the outside to enter Perception's left edge when the centered route is available. The direct return completes the same visual pattern used on the other side of the cycle. A distinct feedback meaning can still be expressed through color or line style.

Start with a straight connector. If endpoints cannot align, use one 90-degree turn wherever possible: across then down, or across then up, as the relationship requires. Do not introduce extra jogs to decorate an otherwise simple route.

A feedback loop may genuinely need more than one bend to get around an intervening process. Use the additional turns required to clear that obstacle. The rule is to eliminate needless turns, not to force a line through a box in pursuit of a one-turn count.

For cross-column relationships, prefer a side exit and a side entry when the layout supports them. For same-column progression, use a stable vertical alignment. In D02, the Front Man & ARCH input was aligned with the left-hand discussion/research path; the independent knowledge-context input used the group's centerline.

| Situation | Routing rule |
|---|---|
| Two inputs enter the same edge | Give them distinct, evenly spaced ports with clearance from the corners. Two ports at roughly one-third and two-thirds of the available edge are a useful starting point. |
| One output genuinely feeds multiple destinations | Use a shared trunk and explicit branches. |
| Independent relationships have similar routes | Give them separate ports and lanes; do not overlap or merge them for convenience. |
| Two lines cross without exchanging anything | Avoid the crossing where possible. If necessary, make the non-joining relationship visually clear. |
| Lines really join | Mark the junction consistently and ensure the relationship permits that merge. |
| A line targets a container | Put its arrowhead on the container boundary, not beyond it. |
| A feedback return approaches a crowded node | Reserve a clear return lane and narrow or move neighboring boxes as needed. |

Give arrows enough visible shaft to read their direction and style. A tiny gap filled almost entirely by an arrowhead is not a useful connector; increase the spacing or reposition the boxes. Avoid needless curves as well as needless right-angle jogs. Use a curve only when it makes a genuine relationship clearer. USER explicitly allowed curves in the dense containment/interface redraw if they are needed to preserve the original explanation. Treat that as permission to solve the real routing problem, not a requirement to curve simple links.

Do not stack distinct arrowheads on one port. Do not run a purple connector over a green one, have an unrelated purple line appear to emerge from a green line, or put unrelated lines on the same segment. A shared branch is appropriate for one producer's actual outputs, not for unrelated reads, writes and control paths.

Keep arrowheads visibly attached to the intended target. Give every routed segment clearance from card interiors, text, figure labels and other group edges. A line that grazes a border can appear joined to it even when the author intended otherwise.

## 9. Explain what each connector carries

Before styling an edge, identify its source, destination and relationship: an instruction, control transfer, work product, record output, context input, observation or feedback. Ask what changes at the receiving end. Avoid a label so broad that the reader cannot tell what passes.

Use a small, consistent set of line styles with meanings that hold throughout the figure. Distinguish direction from payload: two lines that move down the page do not necessarily carry the same kind of thing. Do not invent a semantic definition from an inherited color.

During the D02 review, the meaning of the green `forward work` category was explicitly questioned and held. N2 later identified that the historical colors mixed control, work products and record interactions. That analysis is useful evidence for future review; it is not a USER-approved replacement legend. This guide requires clear, consistent edge meanings without silently recoloring the approved figure or pretending that the held vocabulary was settled.

Put labels beside their own arrow segment with enough room to read them. In a dense interface graph, reserve a labeled horizontal segment rather than moving the caption into unrelated empty space. The reader must be able to associate each caption with one edge without tracing several candidates. A label can be free of text collisions and still be ambiguously placed. Use direct labels such as `provides context`, `review draft` or `CI approved` when they state the relationship. Avoid filling the figure with routine labels that merely repeat a node's title.

## 10. Name figures, nodes and groups consistently

Give every whole-document figure a discoverable caption and Contents reference. Within a complex review figure, give individual nodes addresses based on their row and column rather than the order in which they were created.

For the D02 review convention, `fig.4.2` identifies row 4, column 2 within that flow. A local subcolumn can extend the address, such as `fig.7.2.1`. The containing illustration still has its whole-document caption, fig.2. Keep the scope of an address clear when citing it outside the diagram.

Label enclosing containers separately as `grp.1`, `grp.2` and so on, in visual reading order: top to bottom, left to right within a shared row. A group is not another node in the row/column sequence. Number columns visibly when the addresses depend on them.

Place each node's address outside its top-left corner. Keep it clear of the title and group heading. Developer-Supplied Materials was corrected from a top-right reference label to the same top-left placement as its peers. If the node changes row or column, update the address and any review references to it.

Do not put placement codes such as R08 into the node's explanatory subtext. That subtext belongs to a role, interaction or record subsystem. Check labels against nearby headings after every move: a reference number colliding with the word Ideation is a defect even if all text technically fits inside the SVG.

## 11. Write economical labels with useful detail nearby

A node heading names the thing or action. One or two short lines explain what matters at that step. Smaller text supplies the role, interaction mode, type or subsystem. Spend more lines only when they explain something the reader actually needs.

Use active wording and familiar terms. Prefer roles to cast-specific names in reusable process diagrams. Use `&` in compact labels where it improves legibility; keep prose natural. Define unfamiliar terms and acronyms in the page or figure that relies on them, rather than expecting the reader to remember another chapter.

Apply the hot sauce rule to detail. Keep exact function names, versions, measurements and provenance available in a compact annotation, table or reference when they are useful. Do not force them into every process box. Equally, retain technical identifiers inside an architecture figure when they are necessary to understand a particular interface or execution path.

Avoid resolution waste: choose units and precision that communicate the material point. Preserve exact numbers when the distinction matters. A list of precise run timings or commit identifiers is usually reference material, not a flow label.

Do not claim a literal universal human digit limit. The editorial lesson is to manage the combined attention required to understand one relationship. Simplify the reader's work while preserving the mechanism.

## 12. Keep the legend compact and the styling subordinate

Put the key near the top. Show only the line samples and concise labels needed to decode the drawing. Center the group of samples while preserving comfortable spacing. Remove explanatory paragraphs, color commentary and other material that crowds the key.

Use the existing design tokens for surfaces, borders, type and accent families. Keep dark neutral surfaces dominant, warm readable text and restrained semantic accents. Do not turn all figures into a monochromatic green or blue dashboard. Color supports meaning; labels, arrowheads and line styles also carry it.

Use layered shading to make containment readable. Give major runtime regions distinct muted surfaces, then distinguish their owned subsystems and child cards with clear surface contrast. Preserve an owner’s family across regions: in fig.4 the native and managed Deadworks groups share copper tones, Valve uses steel blue, and our assemblies use brass, within separately shaded native and managed regions. Keep the written names and enclosing boundaries authoritative; color reinforces membership and does not establish OS isolation. Use the existing tokens and restrained transparent tints rather than inventing unrelated colors.

Use consistent rounded boxes, padding and type hierarchy. Essential labels must remain readable at the size shown in the documentation. A full-size SVG link supports closer inspection; it does not excuse an illegible normal view. Increase space or simplify the organization before shrinking essential text.

Avoid decorative ornament and abrupt styling changes during a targeted content correction. Preserve the original technical structure and useful density when applying the palette. The reviewed D02 flow supplies examples of composition and connector discipline; it does not require unrelated interface diagrams to adopt its process layout.

## 13. Iterate in reviewable cuts

Separate a rough semantic/layout cut from final polish. A rapid first candidate can establish whether the author understood the system; expensive styling should not hide a wrong model. State what the candidate is ready to review, and give progress estimates based on the actual remaining work. Judge figures individually. A keep decision is a valid outcome; do not redraw a sound figure to make the change set look comprehensive. During review, cite the page and line number the developer is using rather than substituting a figure name they did not ask for.

Work non-destructively. Keep the previous artwork, make the next candidate identifiable and preserve the source that can reproduce it. Scope edits to the authorized region; an upper section the developer approved should remain stable while a lower section is being rebuilt.

Do not run a broad regeneration command without checking what it overwrites. This repository's older diagram renderer can overwrite assets and update D02 links. Prefer the smallest targeted operation that produces the intended candidate, then inspect the resulting diff.

For this review, D02's diagrams are explicitly to remain unchanged. [N0](../../N0_original_and_current_diagrams.md) is the comparison page for the other figures: original and current drawings are shown together so the developer can explain what was lost or became harder to understand. Preserve that comparison material while incorporating further feedback.

This guide is authoring material, not an extra reader-facing chapter. Its creation does not authorize a redraw or a global style migration.

## 14. Verify the model and the rendered result

Perform both a semantic walk and a visual inspection. Automated checks can find geometry defects, but they cannot decide whether the model teaches the right relationships.

| Check | What the author must establish |
|---|---|
| Scope | The subject, configuration and historical or intended status are clear. |
| Walk-through | A cold reader can follow entry, decisions, outputs, feedback and outcomes. |
| Responsibility | The actor doing each job is visible; user decisions and agent work are correctly assigned. |
| State | Supplied material, retained knowledge, work state and actual evidence have their proper places. |
| Decisions | Material outcomes have destinations; optional work is not drawn as mandatory. |
| Timing | Grouping does not accidentally turn independent work periods into causal stages. |
| Connectivity | Every item participates in a meaningful flow or connected subsystem. |
| Ports and paths | Arrowheads attach correctly; inputs are separate; no path cuts through an unrelated node. |
| Text | No overlaps, clipping, box overflow, label collisions or unreadably small essential text. |
| Hierarchy | Groups have clear scope and visible separation; related alignments are intentional. |
| Key | Samples and labels are compact, centered and consistent with the actual relationships. |
| Addresses | Figure captions, row/column node references and group labels match the current layout. |
| Least surprise | Simple relationships have simple routes; equivalent sides follow the same visual grammar. |
| Human sniff test | The composition looks deliberately arranged: no text over text, gratuitous curves, tiny arrows or overlaid paths. |
| Preservation | Approved areas and material information from the original survive the edit. |
| Delivery | The correct asset is linked, opens at full size and is readable in its chapter. |

Inspect the figure in the actual viewer as well as at full size. Measure rendered text when needed; character-count guesses alone do not establish fit. Check text against other text, headers and reference labels, and check connector segments against unrelated card interiors. Recheck the paths affected by a move, not just the moved box.

Use the current browser anti-pattern rules for browser-based inspection. A render check must not point at or copy the developer's real browser profile, reuse signed-in project profiles or leave personal browser state in the project. Use the approved guest/sync-disabled workflow with a fresh external data directory, loopback control and only the processes you own. Do not launch a browser merely to validate this text guide.

A successful export, a script pass or an agent review is evidence. Completion requires the author to examine whether the figure serves the reader, and USER retains the decision about whether it meets the requested standard.

## 15. A concise authoring sequence

1. Read the source and original artwork; state the reader's question and the distinctions to preserve.
2. Identify actors, decisions, optional work, recurring loops, persistent state and evidence.
3. Arrange the major progression vertically; use columns and groups where they clarify responsibility or scope.
4. Place outputs and reference material near the activity that produces or uses them.
5. Route straight links first, then one-turn links, then only the necessary feedback returns.
6. Add distinct ports, true junctions, meaningful edge labels and the compact top key.
7. Assign current row/column addresses and separate group numbers; keep their labels outside the boxes.
8. Apply the existing visual tokens without losing the original's explanatory detail.
9. Walk the logic, inspect the rendered geometry and compare it with the original and the approved region.
10. Deliver a preserved, identifiable candidate for scoped review; update only what that review authorizes.
