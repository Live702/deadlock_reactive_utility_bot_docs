**Interface:** 2026.11.23-02.04_spec_alphalisk-headerv1.md (Last known at file-time, leaf dominant, root truth)
**Author:** /mnt/c/Users/{username}/source/context/2026.11.24-18.08_deadlock-bot-mod-v1
**Created:** 2026.12.03-21.49
**Updated:** 2026.12.09-04.30
**Purpose:** Regenerate and inspect the documentation’s Occult Industrial SVG diagrams.
**Audience:** The attending developer’s LLM.
**PII Exposure:** 0
**Machine Exposure:** 1 (scrubbed author root)

```tags
RM.doc.kind: program
RM.lifecycle.stage: maintained
RM.prov.author: n3 (Codex)
RM.prov.grounding: The supplied visual style guide, preserved vector sources and the checked portable SVG renderer
```

# Diagram maintenance

The diagrams use the Occult Industrial helper under `.super/reference/` and the shared palette in `diagrams/design-tokens.json`.

From the documentation repository root, regenerate the code-native SVG assets with Python 3:

```sh
python3 .super/diagram-tools/render_diagrams.py
```

The renderer uses only Python’s standard library and the preserved vector sources beside it. It performs no downloads, game operations or external writes. It overwrites the diagram assets and updates the D02 team-map image link. Commit any intentional manual diagram changes before regeneration.

The `source` folder preserves the pre-refresh artwork and original team-map vector for provenance and repeatable layout work. Those are historical sources, not the current reader-facing diagrams. The original supplied PNG is also retained in `diagrams/`.

After a change, open the affected diagrams and chapters in the viewer. Check text inside cards, arrow direction and visibility, labels, image links, full-size reading and page navigation. Preserve the distinction between demonstrated behavior, intended responsibilities and partial comparison evidence.

## Targeted N0 review updates (9 December 2026)

The current review updates only N0 lines 31, 55, 79 and 91. The dedicated renderer preserves the original interface graph, removes unnecessary routing, restores controller-group explanations and separates Movement from Aim:

```sh
python3 .super/diagram-tools/redraft_reviewed_figures.py
```

Read `.super/reference/2026.12.09-01.43_helper_diagram-design-from-d02-review.md` before further diagram work. Prior assets for this cut are preserved in `.super/pre2026.12.09-02.04-diagram-review/`. The original artwork remains in `diagrams-original/`. D02 and the diagrams marked keep are outside this renderer's scope.

The older broad renderer above predates this review and can overwrite its changes. Use the targeted renderer for these four assets; inspect its output in the viewer before delivery.

## Container backgrounds

USER requested a stronger color pass for every diagram with containing frames. The Alphalisk flow, Diagnostics panel, aim comparison, movement comparison and Execution Adapters use the same palette-based approach as the approved containment figure. The flat diagrams and the approved fig.4 shading stay unchanged.

```sh
python3 .super/diagram-tools/shade_containment_groups.py
```

The targeted redraw script runs this surface pass automatically. Run it after invoking other diagram generators, including the Alphalisk generator. It is idempotent: repeating the pass does not stack tint layers. Wording, geometry and connectors stay fixed; the pass also adjusts Alphalisk's small-label colors for contrast.

The pre-pass assets and renderer are preserved in `.super/pre2026.12.09-02.49-container-color-pass/` for comparison or reset. The original `diagrams-original/` collection remains untouched.

### Alphalisk column identity

USER’s follow-up replaces the Alphalisk flow’s three full-height lane panels with consistent card and heading colors: USER gold, Instances teal, Records violet. Phase-group shadings remain independent. The same surface-pass command applies this rule and removes regenerated lane panels without changing the text, arrows or card positions. The preceding cut is preserved in `.super/pre2026.12.09-04.27-alphalisk-role-colors/`.

The Alphalisk surface pass also creates centered 30 px column titles and separate 15 px subtitles. It reserves 48 px of additional heading space once, moving the flow as one unit and extending the canvas equally; local card geometry and connectors stay fixed.

USER approved the refined diagram set on 9 December 2026. All eleven current SVGs and the fig.6 outline are in their original chapter locations. After the final review fixes, USER approved removing N0. Its saved source is in `.super/pre2026.12.09-14.57.14-n0-final-approval`. The eleven SVGs and fig.6 outline are verified in their original chapter locations; current portal navigation skips N0.

N02 was a temporary palette-review gallery, using the same SVG assets as the chapters. USER has now retired it for final review in the chapter locations. Per USER’s instruction, make a local Git commit after each completed set of documentation changes.

### Minimal semantic palette pass

The surface pass now also applies `CARD_PALETTES` to the six figures selected during N02 review: workspace, bot development loop, perception/diagnostics, reactive utility cycle, reconstruction evidence, and Valve brain tasks. It changes surface fills, family borders, existing badges and accent stripes only. The other reviewed figures retain their previous treatment. The evidence cylinder keeps its shape and receives the evidence-family tint. Repeating the pass is stable.

Before-pass copies are `diagrams-original/*-before-palette-review.svg`. They and the workspace label-fit candidate are preserved but are no longer shown in the current-only N02 gallery. The candidate is generated from the colored current SVG and reduces only five role headings from 16 px to 14 px; the chapter continues to use the color-only version.

### Floating item references

`python3 .super/diagram-tools/add_diagram_item_references.py` adds a removable `diagram-item-references` layer to all current SVG figures and their N02 comparison variants, leaving existing content untouched. Alphalisk retains its existing labels. The surface-pass command calls this automatically after making the optional workspace candidate. Keep per-item placement exceptions in `POSITIONS`, so arrows and group titles never cross a new label. Containers use `grp.` labels; standalone record items have addresses without being turned into cards. Explanatory group text, including the Run 184 boundary note, belongs to its group and has no separate item reference.

The viewer adds CSS-generated gutter references to the fig.6 plain-text outline in D04. Copy still returns the original tree, without the gutter labels. The retired N02 copy used the same outline and SVG assets.

All `GROUPS` markers use one placement: x at the group's left edge, baseline 10 px above its top edge. This matches Alphalisk. CLOSED SOURCE remains inside the native-host group. The managed-assemblies frame starts at y=390 and its first card at y=455 to reserve a clear marker/header gutter below the managed-heap description; connector paths stay fixed. Workspace labels live on the outer canvas with a coordinate transform so the nested viewport does not clip the top label. `POSITIONS` keeps voice-note and policy-perception item references clear of existing captions. USER requested a final check before the next push; these corrections are committed locally.

All twelve current figures are now reviewed in their chapter locations. Fig.1 is **Instance map** and fig.2 is **Alphalisk workflow** in their SVGs, captions, Contents, naming metadata and generators. The final N02 source is preserved at `.super/pre2026.12.09-16.23.18-final-chapter-review/N02_all_current_diagrams.md`; its portal route, Contents entry and navigation entry are removed. Keep these revisions local until USER’s final check authorizes pushing.
