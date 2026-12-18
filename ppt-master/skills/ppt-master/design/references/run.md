# V3.0 Execution and Acceptance

E is the design directory under the skill root; M is its parent skill root; P is the project directory. Expand them to absolute paths when invoking tools. Load installed Style specifications and stage references through M/scripts/style_resources.py. Use free-design when no style is selected. The executing agent maintains intermediate records; the user only needs to describe the task.

## Minimum Complete Plan

First write direction in P/analysis/editorial.json and run brief. After confirming the design direction, prepare only the assets required by its page briefs and permitted source plan; then complete pages and run plan. The fictional data below demonstrates the format only.

```json
{
  "direction":{
    "style_id":"free-design",
    "audience":"Manufacturing division general manager",
    "decision":"Whether to extend the Line 2 pilot to Line 3",
    "setting":"Meeting projection, with a separate copy for later reading",
    "boundary":"The pilot table covers only Line 2; electricity costs and Line 3 benefits are unknown",
    "reference":"Retain the architectural direction of reference B1. Here the face is on the left, so place text on the right",
    "concept":"The operator and the electricity reduction jointly explain the pilot's actual change",
    "alternative":"A full-page trend chart lacks a time series; text over a panoramic image would obscure the subject",
    "system":"Follow specification §§III–V: cool environment, white reading surface, numbers first; distinguish the Line 3 plan in words"
  },
  "pages":[{
    "question":"How much electricity did Line 2 save at the same output?",
    "claim":"Line 2 electricity use fell 12% over comparable periods",
    "layout":"Site scene on the left, year-over-year evidence on the right",
    "composition":"The site scene extends into comparative evidence, with the subject supporting the reduction",
    "visual_center":"The upper-right reduction and left-side operator form a continuous reading path",
    "basis":"The operator is left; the light right wall accommodates the main metric, with baseline data aligned nearby",
    "alternative":"A title over a full-width image would cover the operator; a separate sidebar would cut off the machine",
    "path":"Operator → reduction → baseline and current values → pilot boundary",
    "blocks":[["down 12%","Core change","Pilot table row 2, calculated as (100−88)/100"],["1 million kWh","Baseline","Pilot table, 2024"],["0.88 million kWh","Current","Pilot table, 2025"],["Line 2","Scope","Pilot record"],["same output","Comparison basis","Pilot record"]],
    "visuals":{"workshop.jpg":["Show the Line 2 site; this does not prove Line 3 progress",[0.03,0.15,0.35,0.60]]},
    "art":{
      "new":"120,000 kWh less at the same output, limited to Line 2",
      "focus":"Upper-right reduction, with the operator on the left",
      "hierarchy":"Enlarge the reduction independently; align baseline and current values on a shared baseline",
      "connection":"The machine's horizontal line extends toward the comparison numbers; the wall supports the text",
      "photo":"Clear human silhouette and bright right wall; the alternative machine close-up lacks site context",
      "metric":{"value":"down 12%","object":"Line 2","scope":"same output"},
      "pilot":true,
      "comparison":"A's panoramic overlay covers the operator's face; B preserves the operator and complete machine, with down 12% legible on the right wall"
    }
  }]
}
```

- direction.reference may state an industry rationale or brand guideline when no external reference exists. brief does not depend on images. Every slide, including covers, needs art.new, focus, hierarchy and connection; explain image-free slides through whitespace, grouping or shared baselines.
- Each blocks item contains a continuous key phrase that will appear on the slide, its information task, and a traceable source or calculation. Retain fact-changing qualifiers such as "about", "planned" or "up to" in the phrase. Anchors must be detectable in SVG, native PPTX text and exported PDF. Validate native chart values separately through M's chart workflow; use an adjacent conclusion as the text anchor if appropriate. Personally verify sources.
- visuals maps each image filename to [image task, normalized original-image subject box in left/top/right/bottom order]. Protect the principal subject, working end and important marks. Inspect each occurrence separately for repeated images, multiple focal subjects, nonrectangular crops or compound transforms. Use {} without images. With images, fill art.photo. When replacing an image, fill the page-level retired field, for example ["old.jpg","a distinctive phrase identifying the old image's author"], and check sources, notes and captions. Do not shrink the protection box retrospectively to match a crop merely to pass checks.
- On a main-metric slide, fill art.metric. Include qualifiers and units in value and put it in blocks. object and scope must be phrases visible in the slide body. If the value is inside a chart, retain an editable interpretation. Omit metric when there is no main metric and explain priority in hierarchy. For consecutive comparisons intentionally sharing a scale, fill repeat_reason on the relevant pages. Architecture slides use page-level diagram:true and art.relation for actual relationships and directions. High-risk prototype slides use art.pilot:true; art.comparison records real prototype differences and tradeoffs. Never pretend to inspect ungenerated prototypes.

## Execution Order

```bash
python3 "$E/scripts/editorial.py" brief "$P"
python3 "$E/scripts/editorial.py" plan "$P"
python3 "$E/scripts/editorial.py" audit "$P"
# After M's final SVG checks, notes and native export
python3 "$E/scripts/editorial.py" proof "$P" "$P/exports/report.pptx"
# Replace or repeat the previous proof with this for complex layers, mixed numeric typography or disputed clarity
python3 "$E/scripts/editorial.py" proof "$P" "$P/exports/report.pptx" --detail
# After inspecting final renders, resolving issues and recording findings
python3 "$E/scripts/editorial.py" finish "$P"
```

For legacy projects, append --legacy to plan / audit / proof for diagnosis. Use a project copy to avoid overwriting existing acceptance records. For migration, complete direction and art, remove the flag and perform full verification. V3 finish cannot accept old records. New projects must use the complete workflow.

## Review Exported PPTX Renders

Use `analysis/svg-design-review.md` as the accepted visual baseline for the [G3 PPTX checkpoint](../../workflows/stages/design-quality-gates.md#g3-visual-quality-gate). For each PPTX slide, compare its proof with the corresponding accepted SVG render. Record preserved design relationships and any new defects in the existing proof fields. Reuse the pre-export design judgment when the artifact preserves it.

Outputs live in P/validation/editorial. overview.jpg shows deck rhythm. pairNN.png provides reference comparisons at roughly 1000 pixels per slide, with at most two slides per group. Both require montage. pNN.png is 1920 pixels wide, or 3840 with --detail, preserving aspect ratio. For default 16:9, these correspond to 1080p and 2160p. Follow the current manifest in proof.json to avoid stale images. Compare reference and output at the same visible width. Inspect subjects and glyphs on every slide; examine complex edges at 100%. Never judge sharpness from a deck thumbnail alone. Higher resolution cannot restore detail missing from the source.

- FIX indicates file or data problems requiring repair. REVIEW indicates signals requiring verification; a signal may be a justified exception. Repeated composition, type-size ratios, main-metric prominence, icon stroke width, suspected placeholders, separated values/units, line-box overlap, boundaries and raster enlargement are heuristic judgments. BURIED flags a metric close to body size or embedded in a long sentence; it is not an absolute type-size requirement. UNIT may reflect intentional separate text boxes. RASTER may come from transparency effects. Compare layer coordinates with the actual detail render before deciding.
- The checker sparsely samples only simple image frames, rectangular overlays and ordinary linear gradients. It cannot recognize faces, verify facts, measure artistic quality or detect all image/text obstruction, optical offsets, color contrast or editability. Read sources to distinguish authentic photography from contextual imagery. Native object counts do not establish actual editability.
- If shrinking text still leaves an isolated character, inspect its text box. Rebreak by phrase, or separate the main value and unit into native text objects within the same semantic group and align them optically. Reexport and inspect PDF and PNG. Never delete units, approximations or data scope. See CJK repair below for missing Chinese glyphs.
- Repair causes first, then recheck adjacent slides, similar instances and previously repaired defects. After source changes, rerun the affected checks in Generate Steps 6–7, including G3 SVG acceptance for changed renders. After an export-only repair, repeat proof against the accepted baseline. If only review comments changed, rerun finish.

Manually author review.json in the same directory. Take digest from the current proof's 12-character digest. In slide order, record seen, takeaway, decision and result. Use keep for retained designs; use fixed after repair and supply before and after. Map each signal individually to the 1-based warnings in proof.json; use {} when no signals exist. Each dimension needs a verifiable observation, or an explanation of why it does not apply. Example:

```json
{
  "digest":"REPLACE_WITH_CURRENT_DIGEST",
  "sequence":"The slide is self-contained; pilot scope immediately follows the reduction",
  "weakest":"The original machine highlight diverted attention from the reduction",
  "dimensions":{
    "art":"The subject and pilot site belong to the same scene",
    "photo":"The face is intact; machine highlights no longer interfere with text",
    "message":"The reduction is the first focal point, with evidence below",
    "space":"Right-side whitespace accommodates two comparison lines",
    "type":"Value, percent sign and qualifier share a visual baseline",
    "brand":"Cool color emphasizes data; secondary information is dark gray",
    "data":"Recalculated 12% from the pilot table; no extrapolation to Line 3",
    "sequence":"The slide moves from site context to comparable data",
    "render":"No isolated characters at full HD; native numbers are selectable"
  },
  "pages":[{"seen":"The down 12% on the right wall does not overlap the left-side face","takeaway":"Line 2 used 120,000 kWh less at the same output","result":"fixed","decision":"Retain the connection between site context and comparable values","before":"Numbers overlapped machine reflections","after":"The right wall now provides a stable text background"}],
  "signals":{},
  "open_issues":[]
}
```

List unresolved issues in open_issues and clear them only after repair. finish checks file digests, evidence, observation coverage and unresolved items; it cannot determine whether written comments are true. If tools or verification capabilities are actually missing, state the specific gap and complete the deliverable portion. Do not transfer internal paperwork to the user.

### Visual Review Is a Stop Condition

The review record is not a checklist. For every page, `seen` must describe an observation from the rendered image, while these three fields must be concrete and page-specific:

```json
{
  "reviewer": "name or team",
  "review_mode": "rendered PNG at 1920px plus 3840px detail",
  "independent_review": true,
  "pages": [{
    "visual_center": "the operator's gaze and the live WorkBuddy screen share the same diagonal",
    "content_visual_connection": "the scheduled task appears on the screen and leads to the reported outcome",
    "distinct_from_neighbors": "an immersive interface-led frame with a different reading path from its neighbors"
  }]
}
```

Use the three fields to describe what survived export or what changed. If the proof reveals a design defect missed during the SVG review, record it in `open_issues` and route it back to the owning stage under G3. Use `keep` after inspecting the current proof at full size. Name the reviewer, record whether the review was independent, and follow [role-runtime.md](role-runtime.md) for Default's finish requirements.

## Repairing Missing Chinese Glyphs

proof also compares character-frequency differences between native Chinese text on each PPTX slide and the PDF. For a CJK signal, first visually verify missing glyphs. Overlapping or hidden text, PDF extraction order and symbol mapping can also affect extraction. Run the commands below only for a newly created, single-font Chinese presentation when the specified theme font is installed and +mn / +mj aliases are confirmed to render incorrectly. Preserve the original; the destination filename must be unused. Prefer the installed font specified by the current design. For multiple fonts, brand templates or layout-preservation work, repair each font family at the source; do not perform a global replacement.

```bash
python3 "$E/scripts/cjk.py" "$P/exports/report.pptx" "$P/exports/report-cjk.pptx" --family "Noto Sans CJK SC"
python3 "$E/scripts/editorial.py" proof "$P" "$P/exports/report-cjk.pptx"
```

Continue review using the successfully reverified copy. If glyphs remain missing or signals are false positives, investigate against per-slide renders and original text, stating what cannot be automatically verified. Do not modify user-provided source files.
