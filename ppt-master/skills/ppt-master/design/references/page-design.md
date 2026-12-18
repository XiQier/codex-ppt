# Default page design

## Split plan contract

For Default projects marked validation/visual-review.version 3, use these sources throughout planning, refinement, execution and repair. Existing projects keep their original storage. References to section IX anywhere in legacy guidance describe a virtual view assembled by the tools. Never persist it in the global file.

- Design 02 owns analysis/design/02/outline.md. Use headings "### Part 1: Name" and "#### Slide 01 - Title" in consecutive order with the audience question, takeaway, evidence and transition below each. Record narrative only. G1 binds the file hash.
- design_spec.md carries global direction, shared resources and production constraints. Omit section IX entirely. Keep sections I through VIII as applicable and X. Use shared inventories as indexes. Keep page-specific crop, composition, copy and specialist reasoning in the worksheets. Keep spec_lock.md schema-compatible.
- At handoff B put exactly one delimited field block in each worksheet using the template field syntax below. The tools combine the outline headings, 05 fields and 06 fields in memory for schema, context, validation, and export. Follow templates/design_spec_reference.md for the existing field names, depth, required extensions, hyperlinks, native and motion declarations. Include each field once. Do not put headings inside the delimiters. Use actual copy in 05. Reference it by row elsewhere. In 06 describe pending fit tests and alternatives until actual assets arrive. Use the section IX slide vocabulary even though the section itself is absent from disk.

Example delimiters in 05 (extend for the active contract):

    <!-- page-fields -->
    - **Audience move**: Understand the observed trend
    - **Relationships**: Actual against target
    - **Title**: Change by quarter
    - **Core message**: Growth slowed in Q4
    - **Content**: Q3 +8%, Q4 +3%
    <!-- /page-fields -->

Use the same delimiters in 06 for Composition, visual treatment, asset use, tradeoffs, constraints, acceptance and applicable production fields. The review surface edits global settings only. Show page changes from the worksheets during refine and revalidate the assembled plan.

## Direction review

Choose a representative ID from the completed narrative outline because it tests the central claim and a difficult visual relationship. Apply different learned principles to the same real content in the three studies. Annotate each preview in the handoff with source insight, intended mood, reading strategy and tradeoff. Check transfer to another role if uncertain. After selection list shared tone separately from sample-specific choices in 04. Carry forward voice, contrast, hierarchy, imagery character and rhythm. Leave coordinates, crops, text breaks, scale of individual objects, panel counts and background geometry to each page unless explicitly bound. A different local composition within tone needs no new direction vote.

Vary the mechanism that conveys the claim across the three studies, such as direct evidence, a relational explanation or a typographic argument. Compare subject scale, reading order and evidence placement. Palette swaps alone do not test distinct approaches. Respect fixed layouts and use only permitted variation. Apply the [G1 benchmark](../../workflows/stages/design-quality-gates.md#g1-art-direction-gate) before recommending a winner.

After research and before Stage 2 submission, the art director selects the same representative, content-rich beat for all three directions. The main agent authors one self-contained SVG per candidate at the agreed canvas size under analysis/design/04/rNN/<candidate-id>.svg. Use real copy and evidence, representative type, palette, composition and image treatment. Use available permitted imagery, embed local dependencies and label any conceptual study. Exclude scripts, external loads and production paths.

Render and inspect each SVG. Show all three comparable PNG previews in chat with links to the SVGs, candidate IDs, strengths and tradeoffs. Log paths, versions and feedback in 04/handoff.md. Offer selection, specific changes or rejection of all. Wait for an actual choice unless direction selection was explicitly delegated. In delegated mode record the basis for selection and show the chosen sample.

On rejection preserve prior rounds, revise the affected concepts, render again and repeat until accepted. Keep unchanged candidates linked to their actual versions. Match the final sample to the Stage 2 candidate ID and settings. If the form changes visual decisions, show the updated SVG for approval in chat before G1. Use the existing chat confirmation path for corrections, retaining the actual confirmation evidence. Never edit server receipts. G1 requires an accepted SVG version and selection evidence. These studies cannot count as G2 evidence.

## Global direction and page planning

In existing 05 sections state the viewer's starting question, the takeaway and what must be visible to support it. In 06 choose the medium by relationship (change, structure, sequence, contrast or emphasis), focal subject, first-to-last reading path and a fallback for the highest risk. Consider real outputs, native diagrams, charts, deliberate type and photography equally. Item count alone cannot justify a grid. Plan adjacent pages together so emphasis follows the narrative. A text-only decision can be sufficient when the words carry the proof.

Keep one Spec and lock. Preserve user bindings, evidence qualifications and confirmed direction through all revisions. Mark material-dependent framing and placement provisional in 06 until inspected. Resolve asset fit at Step 5 and verify realization at G2. When a projection changes, synchronize affected consumers and repeat existing validation before reuse. Never relax an explicit crop, brand or source constraint.

After G1 the director records the approved sample, concept, palette, typography hierarchy, spacing, image language, rhythm, constraints and permitted variation in the global sections of design_spec.md. These govern every page. Preserve the selected SVG as the visual reference. Keep the single schema-compatible spec_lock.md for the validated projection once the roster and inventory exist.

Run `python3 "${SKILL_DIR}/design/scripts/init_pages.py" "<project_path>" <confirmed_count>` using the resolved exact roster. In analysis/design/pages/Pnn/ complete both worksheets for every slide, including covers. Link them by slide ID in the 05 and 06 handoffs. Templates alone are pending.

1. Design 05 uses 02 narrative, 03 reference findings and 04 approved direction to fill 05-brief.md. Resolve exact copy and evidence, structure and visual intent before passing the page to 06.
2. Design 06 combines those sources, the brief and specialist system decisions in 06-design.md. Specify page-level treatments and jobs first. Inspect supplied assets. Plan permitted search for uncovered needs and select candidates by the documented photographic and composition criteria. Mark missing files pending. Keep geometry open unless binding.
3. The coordinator reconciles the outline, shared resource indexes and editorial plan against the current page records. Retain required fields at both depths. Resolve mismatches at the owning page before validation. Propagate approved refinement changes to the affected worksheets before locking. If the visual direction changes, repeat direction review and G1.

## Versioned page records

Apply the [Default evidence contract](default-evidence.md) at every checkpoint. The coordinator initializes release.json alongside the worksheets and validates dependencies before accepting a page.

Use the exact English headings and labels in both templates. Fill each section with project-specific content, including at least one complete table row for Content and Typography and color. Use meaningful explanations for inapplicable items. Keep each slide's ID in its title. For existing projects add missing fields to existing worksheets without overwriting decisions.

- Set Direction on both pages to the full SHA-256 of the approved SVG. After completing 05 set Status to ready and put its final file SHA-256 in Brief on 06.
- Set Assets to a single-line JSON array of project-relative files, including each shared source, derivative, picture and icon used on this page. Use [] with an explanation in the asset section when no file is needed. Set Status to ready after inspection and reconciliation. Use pending while work remains.
- Keep accepted worksheets stable during production. Record implementation evidence, deviations and proof in the stage 09 to 12 reports. For a changed decision reopen the relevant worksheet, update the Spec and lock projections and repeat affected approvals and reviews before recording new hashes.

## Page release

### SVG-ready design depth (required for every P01–Pnn worksheet)

The 05/06 handoff is a production contract, not a mood summary. A page may not be marked `ready` while its visual decisions still depend on the SVG author inferring placement, hierarchy, text treatment, image fit, or acceptance. Separate the jobs: 05 fixes message, exact copy, evidence, semantic relationships and reading order; 06 translates those decisions into a renderable page specification.

In 06, include the following page-specific records. Give values or explicitly mark a value `provisional` with the unresolved dependency and the decision owner; never substitute phrases such as “large title”, “right-side image”, “premium glass”, or “keep balanced” for executable instructions.

1. **Composition map** — canvas and units; margins/safe areas; named regions with x/y/w/h; focal point and reading path; z-order; permitted overlaps; text exclusion zones; open whitespace. Coordinates may be target values with a stated ± tolerance. If exact coordinates depend on an uninspected asset, state the measured property that will determine them and the G2 comparison.
2. **Copy and typography map** — every visible string verbatim; one row per text frame with ID, role, x/y/w/h, baseline or top anchor, font family/fallback, size with unit, weight, tracking, leading, fill, alignment, explicit line breaks, and overflow rule. State whether pt or SVG px is authoritative and the conversion used. Include mixed CJK/Latin width fit, not only nominal font sizes.
3. **Asset specification** — exact project-relative file, provenance, actual dimensions/aspect, intended role, focal/protected region, display bounds, fit/crop/alignment, alpha/background behavior, text exclusion, light/color treatment and factual qualification. Record measured source-to-frame ratio consequences. If the file is unavailable, name the fallback and keep status pending.
4. **Paint and form specification** — semantic color map with exact HEX and element usage; gradient stops/direction/opacity; material geometry, orientation, light direction, highlight/reflection/shadow treatment and foreground/background order. For AI artwork, link the inspected image and identify which details must remain visible.
5. **SVG handoff** — stable element/group IDs, editability expectations, image paths, drawing order, text baselines and clipping behavior. This is a semantic mapping, not code syntax or a request to flatten the slide.
6. **Prototype acceptance** — checkable statements at the target canvas: hierarchy/read sequence, region occupancy, text fit, asset visibility, protected-area clearance, contrast, crop, and optical balance. For visual weight, state what is compared (area, luminance, saturation, detail density) and the acceptable observation; G2 must compare an actual render against it.

Use the real copy and the real selected asset when calculating fit. Inspect one complete 1280×720 (or project canvas) render before setting 06 to `ready`. If any acceptance check fails, revise the owning decision and re-render; do not silently compensate with unplanned font shrinking, crop changes or extra decoration.

### Joint composition after acquisition

For every V3 page, including covers and text-only pages, open the current 05 copy, real data, inspected final media and shared tone together. Handoff B records intent and resource jobs only. Handoff C runs the following disciplines on that same input before setting ready. Record each exact role ID once at the start of its own line under Content and composition in 06, followed by a colon and a concrete observation and decision. These are design responsibilities, not claims of separate agents. Keep this record outside the page-fields block.

| Role ID | Decision from the current page |
| --- | --- |
| visual-communication | Choose first focus, supporting evidence and reading path. |
| information-visualizer | Identify the actual semantic relationship, scale or grouping. For a simple statement explain the hierarchy without a chart. |
| commercial-photographer | For every images/ asset inspect actual bounds, protected evidence, light, crop and usable space. Skip only without image files. |
| ui-ux-systems | Test actual line lengths and media proportions against spacing, alignment, safe regions and reading distance. |
| editorial-typography | Set breaks, emphasis, type scale, contrast and label proximity using the final wording. |
| graphic-designer | Compose subject, background, whitespace and supporting marks around the observed focal region. |
| brand-designer | Check the page against approved tone and adjacent slides. Identify shared cues and justified local variation. |
| presentation-designer | Resolve conflicts, choose the arrangement and state what the rendered prototype must prove. |

Feed typography overflow back to layout, lost evidence back to the crop or structure, and weak hierarchy back to visual communication. Repeat affected decisions on revised copy or media. Bind current 05, 06 and release assets before prepare. At G2 verify these decisions on actual renders.

Compose from actual content and material before marking each page ready. In 06 inspect the complete copy at intended type size and the selected source at canvas scale. Locate the subject bounds, gaze or movement, important details, quiet regions, contrast and protected areas as applicable. For charts, tables and code locate the decisive comparison, label lengths and required context. For type-led pages use emphasis and real line lengths. Choose the focal scale and position first, then arrange supporting evidence, background and text to follow the reading path. Keep the original framing for evidence that cannot be cropped.

Compare plausible placements when fit is uncertain. For example, a subject facing left with quiet space on the left may support adjacent type. If the same area holds evidence, reserve it and move the text outside. At prototype size check whether an arbitrary replacement would lose a useful relationship. Keep a simple frame when fidelity or comparison benefits. Check shared tone separately from placement.

For version 2 record `composition_basis` in each release.json. Supply `content` (actual claim or copy constraint), `observation` (concrete property of the adopted media or native content), and `decision` (how that property changed placement, scale or reading order). Refresh these with affected assets or copy. At G2 compare these predictions to the actual render and revise when the intended relationship is missing.

Inspect the actual page-sized crop in context. Ask what the asset proves without its caption, then check that labels preserve identity and limits. For a missing result revisit the evidence source, for an irrelevant subject replace the asset, for poor fit change framing or composition, and for systematic conflicts return to direction review. Record the choice and observed effect in existing asset and release fields. A fully populated inventory alone cannot establish readiness.

Generate Step 5 completes Design 06. Write each acquired or supplied file path, version, source reference and observed crop fit back to every consuming page. Inspect actual detail, subject integrity, lighting, text space and color fit. Adjust the page treatment or return unsuitable files for replacement. Reconcile the inventory, lock projection and editorial plan. Mark a page ready only when its two worksheets are complete, required assets exist and the approved constraints agree. Record blocked jobs and owners. Recheck readiness after handoff C.

Before drawing each prototype or production SVG read that page's current 05 and 06 files and referenced assets. Apply the approved global direction and page decisions together. Resolve conflicts upstream before drawing. Record G2 changes in affected worksheets and projections before production. Compare each rendered slide to its worksheet and approved direction during G3. Record deviations and route defects through 12.

On revision or resume check versions and page identity. Reconcile moved slides by narrative identity, update links and archive superseded rounds before reusing IDs. Rebuild missing records from verified evidence at the owning stage. A changed shared asset reopens every consuming page.
