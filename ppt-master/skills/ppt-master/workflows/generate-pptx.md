---
description: Default Generate PPTX authority for source intake, planning, SVG authoring, quality gates, and native PPTX export.
---

# Generate PPTX Route

> Load only after [`routing.md`](./routing.md) selects Default Generate or its Default Beautify profile. Explicit Quick loads [`quick-generate.md`](./profiles/quick-generate.md) instead.

**Hard rule — runtime paths**: expand every package path from `SKILL_DIR` inside each tool call; never `cd` or rely on CWD.

**Pipeline**: Sources -> Stage 1 -> narrative outline -> visual reference search and permitted core asset trials -> SVG direction review and Stage 2 -> G1 -> global design -> page briefs and asset plans -> validated projections -> page assets -> G2 -> full SVGs -> G3 SVG -> export -> G3 PPTX -> delivery. Load [Design Quality Gates](stages/design-quality-gates.md) in Step 4.

- Page SVG authoring stays with the current main agent ([`executor-base.md`](../references/executor-base.md) §3). Gate checklists are internal: emit at most one compact status line on pass, or only blocking items on failure.
- **SVG page-design boundary**: `svg_output/` is the sole visible slide source ([`shared-standards-core.md`](../references/shared-standards-core.md) §4.0). Export compiles only the route's explicit structure contract (`flat` vs `structured`) and never reads `svg_final/`.
- **Cross-cutting authorities**: [`artifact-ownership.md`](../references/artifact-ownership.md) (fact channels & regeneration) · [`failure-recovery.md`](./governance/failure-recovery.md) (stop/resume) · [`confirm-surface.md`](../references/confirm-surface.md) & [`confirm_ui.md`](../scripts/docs/confirm_ui.md) (confirmation UI & payloads) · [`apply-template-workspace.md`](./stages/apply-template-workspace.md) (template validation/installation).

---

## Workflow

### Step 1: Source Content Processing

🚧 **GATE**: user supplied a topic/goal and any initial material.

| Input | Action |
|---|---|
| PDF / Office / XLSX / PPTX / EPUB / HTML / LaTeX / RST / URL | `python3 ${SKILL_DIR}/scripts/source_to_md.py <file_or_URL_or_dir> [...]` (`-t` only if ambiguous; `-o` only if required) |
| CSV / TSV / wide public dataset | Read plain text directly; slice wide datasets/workbooks with a short read-only Python snippet instead of reading whole |
| Markdown / chat text | Read directly |
| Topic only | Run [`topic-research`](stages/topic-research.md) first; Step 2 imports its pair without expanding facts URLs |

Backend & orientation-review details live in [`conversion.md`](../scripts/docs/conversion.md). After reading all sources, run `topic-research` **only** for factual gaps where the requested outcome would otherwise invent or omit externally verifiable claims (closed corpora stay inside supplied material). Embedded Office **EMF/WMF** vectors land in `images/` as first-class assets — never convert them to PNG (blank browser preview is expected).

---

### Step 2: Project Initialization

🚧 **GATE**: Step 1 complete.

```bash
python3 ${SKILL_DIR}/scripts/project_manager.py init <project_name>
python3 ${SKILL_DIR}/scripts/project_manager.py import-sources <project_path> [<source_files_or_dirs...>] [<research_slug>.md <research_slug>.facts.json]
```

- **Truthful canvas token**: pass `--format <registered_format>` only when an explicit user/source fact fixes an exact registered canvas ([`canvas-formats.md`](../references/canvas-formats.md)); otherwise confirm canvas in Stage 1.
- **Import** — Keep the original sources and Step 1 Markdown sidecars, including both locations when `-o` wrote elsewhere. When `topic-research` runs, append its Markdown and facts JSON to the same import without fetching facts URLs. Read both imported research files fully before planning.
- **Verification** — `import-sources` exits `0` if any input converts. Check `skipped` reasons and treat skipped inputs as absent ([`project.md`](../scripts/docs/project.md)).
- **Workflow log**: `init` creates cold audit log `<project_path>/validation/workflow.log` (tools append automatically; use `workflow_log.py` only for material handoffs/manual recovery; never read during generation).

---

### Step 3: Template Candidate Preparation

Silent internal prep (no UI, question, receipt, or installation; read only frontmatter needed for kind/canvas of an exact supplied root). Candidates follow [`routing.md`](./routing.md) §7 (raw PPTX is source, not a template workspace).

- Resolve surface under [`confirm-surface.md`](../references/confirm-surface.md).
- **UI branch**: embed `template_options` in `recommendations.stage1.json` (`schema_version: 1`, `phase: "template"`, UI `lang`, `explicit_workspace_roots`, `default_mode`: `templates` if explicit template intent or supplied root, else `free_design`; preselect only a sole supplied root). Do not launch yet.
- **Chat / delegated branch**: retain the same candidate boundary in context; create no UI artifact.

---

### Step 4: Strategist Phase (MANDATORY)

After Stage 1 complete the numbered outline in Design 02. Use it to drive Design 03 before direction studies. Apply [research and asset trials](stages/design-quality-gates.md#research-before-art-direction). Use available authorized material now. If source permissions are undecided, test the layout assumption locally and identify the dependency for Stage 2. Validate the approved acquisition path in Step 5. Keep the Stage 1 and Stage 2 boundaries intact.

Before proposing directions, follow the [Default evidence contract](../design/references/default-evidence.md). Check actual reviewer access and rendering support now. Use the recorded direction IDs and renderer sidecars throughout G1, G2 and SVG acceptance.

🚧 **GATE**: Steps 1–3 complete.

**Hard rule — a template never rewrites the goal**: audience, intent, outcome, core message, delivery context, and afterlife come strictly from user request, sources, and project init — never bent by candidate summaries or prototypes. Template facts already in context may inform only recommended canvas and page range.

Initialize the project worksheets once before planning with `python3 "${SKILL_DIR}/design/scripts/init_handoffs.py" "<project_path>"`. Follow the [project record protocol](../design/experts/workflow.md#default-project-records) throughout Steps 4 to 7. Keep the current assignment in `analysis/design/index.md`. Each role writes its result before the next role consumes it. Stage numbers below refer to [design responsibilities](../design/GUIDE.md#design-stages-and-responsibilities) when prefixed with Design.

Load planning core in one batch (plus `analysis/source_profile.json` digests; content comes from `sources/`, never digests — see `artifact-ownership.md` §§1–2):

```
Read ${SKILL_DIR}/references/strategist.md
Read ${SKILL_DIR}/references/plan-core.md
Read ${SKILL_DIR}/references/canvas-formats.md
```

- If `images/` is non-empty, run `python3 ${SKILL_DIR}/scripts/analyze_images.py <project_path>/images` and read `analysis/image_analysis.csv` before planning.
- If confirmed `delivery_context` is recorded/self-running/video or input is a final/literal narration script, load [`video-design.md`](../references/video-design.md) before Stage 2 and roster authoring.

⛔ **BLOCKING — two-stage confirmation** (unless explicitly delegated; only the user confirms — never fabricate receipts or auto-submit):

On either surface, stop for Stage 1 before resolving the direction, then stop for Stage 2 before Spec, G2 prototype or production authoring. Design 04 comparative SVGs are required during Stage 2 selection. A request to create a deck or an instruction about page count does not delegate either decision. Use the [gate evidence checks](stages/design-quality-gates.md#gate-evidence-and-stop-points) and run the `plan` check after G1 before writing Design Spec.

1. **Stage 1 (UI branch)**: write `recommendations.stage1.json` (with `template_options`) without opening candidate specs/prototypes; launch daemon, post the `confirm-surface.md` localized URL + summary handoff, then wait:
   ```bash
   python3 ${SKILL_DIR}/scripts/confirm_ui/server.py <project_path> --daemon
   python3 ${SKILL_DIR}/scripts/confirm_ui/server.py <project_path> --wait-only --wait-stage stage1
   ```
   **Hard rule — Stage 1 is intermediate**: exit `0` means continue immediately (never end turn). Read `result.json` + `template_selection.json` once.
2. **Template installation**: for `templates`, run [`apply-template-workspace.md`](./stages/apply-template-workspace.md) on every confirmed root, then load [`strategist-template.md`](../references/strategist-template.md); for `free_design`, skip.
3. **Stage 2 capability batch** — If installation changed `images/`, refresh the image analysis before recommendations. Load the following together before constructing all three directions under [`strategist.md`](../references/strategist.md) §d (the last three are read-only execution-capability vocabularies per `strategist.md` §1 Authority chain).
   Load [`strategist-enterprise.md`](../references/strategist-enterprise.md). Complete [research stages 1–3](stages/design-quality-gates.md#research-before-art-direction) with the handoff A role prompts and separate recorded outcomes before composing Stage-2 directions. Consolidate Design 01 to 03 into the three research sections of `analysis/strategist-review.md`. Use Design 04 for the alternatives, then record the Stage 2 selection and G1 in that same report before handing off to Design 05. Carry the research and selected direction into handoff B.
   ```
   Read ${SKILL_DIR}/references/strategist-image.md
   Read ${SKILL_DIR}/references/modes/_index.md
   Read ${SKILL_DIR}/references/visual-styles/_index.md
   Read ${SKILL_DIR}/references/image-renderings/_index.md
   Read ${SKILL_DIR}/templates/icons/README.md
   Read ${SKILL_DIR}/templates/charts/chart-vocabulary.md
   Read ${SKILL_DIR}/templates/tables/table-vocabulary.md
   Read ${SKILL_DIR}/references/image-layout-patterns.md
   Read ${SKILL_DIR}/references/preset-shape-vocabulary.md
   Read ${SKILL_DIR}/references/executor-structure.md
   ```
4. **Visual selection before submission**. Execute [Design 04](../design/references/page-design.md#direction-review) on all surfaces. Keep Stage 1 intact while iterating. Publish the final three matching candidates to the confirmation form only after visual selection. Set the selected index to the approved sample.
5. **Stage 2 wait & shutdown**: write `recommendations.stage2.json` (`stage: "stage2"`, `selection_sha256` from server receipt) without modifying Stage 1, wait, read final `result.json` **once** (`stage: final`, `status: confirmed`), then always shut down:
   ```bash
   python3 ${SKILL_DIR}/scripts/confirm_ui/server.py <project_path> --wait-only
   python3 ${SKILL_DIR}/scripts/confirm_ui/server.py <project_path> --shutdown
   ```
   On UI→chat switch or launch failure, follow `confirm-surface.md` §1. Chat/delegated branches preserve the exact same Stage-1 → install → Stage-2 state without UI files.

After submission compare the final choice and visual overrides with the reviewed samples. Follow [direction review](../design/references/page-design.md#direction-review) for any mismatch before G1.

**Production outcomes** — Resolve Speaker Notes, Custom Animations, and Narration Audio from the latest explicit instruction, then final Stage-2 proactive values, then defaults `true / true / false`. Retain raw fields as evidence. Record effective outcomes and provenance only in `design_spec.md` §I, never in the lock.

⛔ **BLOCKING — narration dependency** — If narration is on and the user explicitly disabled notes, stop before writing either row. Ask one question in the user's language — disable narration too, or keep the notes required for narration? Wait for the answer. If narration is on and notes are off only by default or proactive choice, enable notes and record `Narration Audio dependency` as their provenance.

⛔ **GATE — final confirmation → Design Spec → optional refine → lock**

1. Pass the [G1 Art Direction Gate](stages/design-quality-gates.md#g1-art-direction-gate) on the selected Stage 2 direction.
2. Apply [global direction and page planning](../design/references/page-design.md#global-direction-and-page-planning) in handoff B. Read `${SKILL_DIR}/templates/design_spec_reference.md` before writing the global sections. For V3 write global sections only. Follow the [split plan contract](../design/references/page-design.md#split-plan-contract) for outline, worksheet fields and the post-asset role pass. This overrides legacy instructions to store slide blocks in the global document. Never reopen `result.json`.
   - If §VI uses bundled icons, search concepts first via `icon_sync.py search <term> --library <lib>` (`plan-core.md` §6.3), then sync the curated pool in one batch with `python3 ${SKILL_DIR}/scripts/icon_sync.py <project_path> <lib/name> [...]`. Retry misses via `icon_sync.py search` within the chosen library until clean.
3. Audit field by field against retained confirmation (**Gate 1**).
4. If `refine_spec: true`, run [`refine-spec`](stages/refine-spec.md) and wait for explicit chat approval before locking. Recheck G1 when refinement changes the direction.
5. Read `${SKILL_DIR}/templates/spec_lock_reference.md`, write `spec_lock.md` once from the approved Design Spec + context, verify lock fidelity (**Gate 2**), and run `python3 ${SKILL_DIR}/scripts/project_manager.py validate <project_path>`.
6. After Gate 2, write any [`video-design.md`](../references/video-design.md) §3 pre-SVG narration (supplied final/literal script verbatim, or Default self-authored recorded/self-running narration) to `notes/total.md` once before Generate Step 5. Split only in Step 7.1.

- **Confirmation 💡 notes** (in user's language): always offer opt-in Design Spec review (`refine_spec`, default OFF); add a split-mode handoff note (`resume-execute`) only when `split` is selected or the session is genuinely heavy.

---

### Step 5: Complete page designs and prepare their assets

Revisit the claim and the approved deck tone before fulfilling the inventory. Keep page geometry open until actual content and media have been inspected together. If a decisive comparison, example or result has no adequate representation, reopen the affected 05/06 plan even when all listed jobs are complete. Reconcile the projections and repeat affected checks before dispatch. Reuse verified trial files with provenance and permission. Apply [page release](../design/references/page-design.md#page-release) to supplied and generated material alike.

Complete [release.json for each page](../design/references/default-evidence.md#page-release) alongside 05 and 06. Recheck it after handoff C. Include the final asset choices, page risk coverage and criteria for comparing rendered content with the worksheets.

Read each page design and its planned jobs. Group matching acquisition jobs across pages and use the approved inventory including unplaced parents. Keep one canonical asset per shared job. Search by subject and judge against each page brief. With no outstanding jobs proceed directly to page release.

🚧 **GATE**: `design_spec.md` and `spec_lock.md` exist and pass Gate 2. **Acquisition only**: §VIII has any `ai`, `web`, `slice`, or pending `Derived from` row, or `reference_fidelity.required: true` (skip only when the approved design has no required image job). If supplied/extracted assets already fulfill every job and no derivative is pending, skip acquisition and continue. If a required job lacks a usable supplied asset, search only when `web` is included in the confirmed Stage-2 `image_usage`; otherwise use another confirmed route or record the dependency as blocked. Never infer permission to use external imagery from a visual style, an asset gap, or search availability.

For product introductions and image-led references, load [`reference-fidelity.md`](../references/reference-fidelity.md) before acquisition. Follow the lead-medium and source order confirmed in the design; prioritize official/user imagery, then use the confirmed AI-illustration fallback when appropriate. A required lead visual must resolve before G2. `placeholder` may support wireframe exploration but cannot be the final visual asset. If the permitted paths fail, pause and ask the user for an asset or approval to change the visual medium. Do not silently continue with vector-only artwork.

Read `${SKILL_DIR}/references/image-base.md` plus only the triggered modules:

| Row type | Reference | Command / Rule |
|---|---|---|
| `ai` | `image-generator.md` | Resolve path under §7 (§I wins over `IMAGE_BACKEND`), write `images/image_prompts.json`, run `image_gen.py --render-md images/image_prompts.json`, then execute (`--manifest` for Path A, host tool for Path B, stop for `manual`) |
| `web` | [`image-searcher.md`](../references/image-searcher.md) | `image_search.py` (`--batch images/image_queries.json` for ≥2 rows). With vision, pass `--save-candidates` + `query_variants` and run [`web-image-review`](stages/web-image-review.md) before `--promote` (fetch one [`topic-research`](stages/topic-research.md) `source_url` package only after normal search exhausts). Without vision, metadata-ranked best-only or `Needs-Manual` |
| `slice` | `image-generator.md` §4.3 | After parent sheet is `Generated`: `slice_images.py <sheet>.png --grid RxC --names ... --trim --alpha --strict-alpha` (add `--bg KEY_HEX` for chroma-key) |
| Derivative | `image-generator.md` §4.4 (layers only) | After canonical source is terminal: `image_treat.py` (`--brightness`/`--contrast`/`--desaturate`/`--grayscale`/`--duotone`/`--blur`/`--fit`) or §4.4 registered layers |

🚧 **Exhausted-automation GATE**: `auto` tries Path A then Path B and never silently drops to Offline Manual. If automation stays unavailable after retry, ask the user whether to retry, generate manually (`Needs-Manual`), or repair the direction. For image-led work, web exhaustion must try the confirmed AI fallback when permitted before a medium change is considered. A required lead visual marked `Needs-Manual`, `Pending`, or `placeholder` blocks G2 and export until the user supplies an asset or approves a changed direction.

Verify every §VIII row is terminal (no `Pending`, `Failed`, or `Needs-Selection`), then run `python3 ${SKILL_DIR}/scripts/analyze_images.py <project_path>/images`. Complete [page release](../design/references/page-design.md#page-release) even when no acquisition ran. Auto-proceed to Step 6 — stop here **only** when `generation_mode: split` (print a localized handoff naming `projects/<project_name>` and [`resume-execute`](stages/resume-execute.md)).

---

### Step 6: Executor Phase

Apply the built-in [`role-runtime`](../design/references/role-runtime.md) sequence for Design 06 asset review and 07 to 08 prototypes first. After G2 use Design 09 at the existing production checkpoints and 10 for rendering. Role prompts supplement the current main agent's Executor responsibilities and never delegate SVG page authoring.

Use [page release](../design/references/page-design.md#page-release) for every prototype, production slide and revision. Begin handoff C from the Enterprise Strategist extension loaded in Step 4 with actual-asset review. Resolve material-dependent decisions with Strategist through the prototype cycle below.

🚧 **GATE**: Steps 4 and 5 complete, including page release for image-free slides. Run the [prepare check](stages/design-quality-gates.md#default-decision-evidence) before any prototype.

Load the full 20-file Executor reference bundle ([`executor-base.md`](../references/executor-base.md)) + exact locked mode/style files (+ `executor-structured.md` only when `pptx_structure.mode: structured`, and any resolved Chart/Table catalog entry via `executor-visualization.md`) in **one batch** before P01 (in a continuous session with intact context, `preset-shape-vocabulary.md`, `image-layout-patterns.md`, and `executor-structure.md` are already loaded from Step 4.3; fresh, split, or compacted sessions load all 20; never reopen indexes or read unselected siblings):

```
Read ${SKILL_DIR}/references/executor-base.md
Read ${SKILL_DIR}/references/shared-standards-core.md
Read ${SKILL_DIR}/references/semantic-svg.md
Read ${SKILL_DIR}/references/preset-shape-vocabulary.md
Read ${SKILL_DIR}/references/native-shape-authoring.md
Read ${SKILL_DIR}/references/svg-effects.md
Read ${SKILL_DIR}/references/native-data-interface.md
Read ${SKILL_DIR}/references/executor-image.md
Read ${SKILL_DIR}/references/svg-image-embedding.md
Read ${SKILL_DIR}/references/executor-web-image.md
Read ${SKILL_DIR}/references/image-layout-patterns.md
Read ${SKILL_DIR}/references/image-layout-spec.md
Read ${SKILL_DIR}/references/executor-chart.md
Read ${SKILL_DIR}/references/executor-table.md
Read ${SKILL_DIR}/references/executor-visualization.md
Read ${SKILL_DIR}/references/executor-structure.md
Read ${SKILL_DIR}/references/topology-assembly.md
Read ${SKILL_DIR}/references/native-formula.md
Read ${SKILL_DIR}/references/native-hyperlinks.md
Read ${SKILL_DIR}/references/executor-notes.md
Read ${SKILL_DIR}/references/modes/<locked-id>.md          # preset or each mode_references id
Read ${SKILL_DIR}/references/visual-styles/<locked-id>.md  # preset or each visual_style_references id
```

- **Context & roster discipline**: reuse retained spec/lock while context is intact; on fresh/compacted context reload once (`failure-recovery.md`). Re-read `spec_lock.md` once silently after P05, P10, P15, … when more pages follow. §IX is the exact ordered roster (count/order invariant without upstream repair within Stage-1 range). Trust latest `analysis/image_analysis.csv`.
- **Calibration & Live Preview (Mandatory before P01)**:
  1. Run `python3 ${SKILL_DIR}/scripts/text_measure.py calibrate <project_path> --outline` (writes `validation/text_calibration.json`; estimate all later pages from this table — no per-page measuring, never trim copy to satisfy an estimate).
  2. Start live preview (unless forbidden by run instructions) and keep it running through Step 7 without waiting:
     ```bash
     python3 ${SKILL_DIR}/scripts/svg_editor/server.py <project_path> --live --daemon
     ```
  3. Post one compact Design Parameter Confirmation (objective, canvas, body size, palette HEX, font plan, calibration table, and preview URL or failure/disabled note).
- **G2 Prototype Gate (before production)**: execute the [prototype stage](stages/design-quality-gates.md#g2-prototype-gate) after loading the Executor bundle and calibrating typography. Finish handoff C, refresh the prepare digest for any revised inputs and pass the `production` evidence check before authoring the production roster, including decks that skip the early static checker.
- **Complete creation**: follow [Full Creation and Delivery](stages/design-quality-gates.md#full-creation-and-delivery) after G2. Route any further asset preparation through Step 5 before authoring the affected pages.
- **Authoring & Cadence (Mandatory)**: hand-write `svg_output/` pages in order (structured routes start from each page's locked prototype SVG per `executor-structured.md`; flat routes follow `executor-base.md` + `semantic-svg.md`). Follow `P01–P05 → early gate (skip if ≤6 pages) → remaining pages → final gate`. Every checker call must follow a gate point or one consolidated repair pass — never run per-page or on individual fixes.
- **Early gate (rosters ≥7 pages, after P05 before P06)** — If any page uses inline `data-pptx-preset` shorthands (`native-shape-authoring.md` §1), run `python3 ${SKILL_DIR}/scripts/preset_shape_svg.py expand <project_path>` first, then:
  ```bash
  python3 ${SKILL_DIR}/scripts/svg_quality_checker.py <project_path> --canonical-authoring --stage early --json
  ```
  Emit one diagnostic line `gate-signal: method=<rule or none> | page-local=<count> | not-exercised=<list>`: resolve repeated/method-level issues (or recalibrate missing roles) before P06; fix page-local bugs in one consolidated pass.
- **Final Quality Gate (after all SVGs exist, before notes)** — Run `python3 ${SKILL_DIR}/scripts/preset_shape_svg.py expand <project_path>` first if any page uses inline `data-pptx-preset` shorthands, then:
  ```bash
  python3 ${SKILL_DIR}/scripts/svg_quality_checker.py <project_path> --canonical-authoring --stage final --json
  ```
  `--json` writes `validation/svg_quality_report.json` (required by export); stdout stays the compact summary (never `cat` the JSON on success; extract only `categories.blocking.issues` if truncated). Ensure every `Native-ready` `=yes` object has its marker/JSON (and stamped `data-pptx-fallback-sha256` for SVG-first). Apply the `[CARRIERS]` review in `executor-base.md` §3. Consolidate fixes and re-verify once.
- **Checks before the G3 SVG review**:
  - **Built-in editorial audit**: run `python3 ${SKILL_DIR}/design/scripts/editorial.py audit <project_path>` and resolve blocking plan/content/source-to-SVG consistency findings.
  - **Charts**: if data charts exist, run [`verify-charts`](stages/verify-charts.md).
  - **Additional atomic SVG review (opt-in only)**: run [`visual-review`](stages/visual-review.md) only on explicit user request.
  - If these checks lead to SVG changes, refresh the final checker and editorial audit on the consolidated repair before visual acceptance.
- **G3 SVG checkpoint**: execute [`design-svg-review`](stages/design-svg-review.md) and resolve its findings before notes or export.
- **Conditional late stages (before Step 7)**:
  - **Speaker Notes**: if §I Speaker Notes is enabled, follow [`executor-notes.md`](../references/executor-notes.md) to validate frozen `notes/total.md` or author it from final SVGs.
  - **Motion**: if `animations.json` exists, explicit per-slide/object motion was requested, or §I Custom Animations is enabled, run [`customize-animations`](stages/customize-animations.md) after notes; for deck-wide flags only, load [`animations.md`](../references/animations.md); otherwise keep `fade` / `none`. Sound follows `animations.md` §2.2 after motion is final.

---

### Step 7: Post-processing & Export

🚧 **GATE**: final checker and editorial audit pass, G3 SVG acceptance is current for every page, `notes/total.md` is ready if enabled, and conditional gates have passed. Refresh SVG acceptance if a late stage changes reviewed pages or assets.

🚧 **Image readiness GATE**: if any required §VIII row is `Needs-Manual`, pause and list exact missing files. Once supplied, return to handoff C and revalidate the affected G2 and G3 evidence before export.

**Hard rule — strict serial commands**: run one command per step; enter the next only after exit 0 and success criterion holds.

#### Step 7.1 — Split Speaker Notes (only when enabled)

```bash
python3 ${SKILL_DIR}/scripts/total_md_split.py <project_path>
```

Success: per-slide files in `notes/` cover every slide. Skip to 7.2 if disabled.

#### Step 7.2 — Self-Contained SVG Preview

```bash
python3 ${SKILL_DIR}/scripts/finalize_svg.py <project_path>
```

Success: `svg_final/` populated (absence never blocks 7.3).

#### Step 7.3 — Export Native PPTX

```bash
python3 ${SKILL_DIR}/scripts/svg_to_pptx.py <project_path> --require-design-gates
python3 ${SKILL_DIR}/scripts/svg_to_pptx.py <project_path> --require-design-gates --no-notes
```

Conditional flags:
- `--native-charts-and-tables`: explicit editable Chart/Table delivery or structured `chart`/`table` placeholder slot (formulas are always native).
- `--image-sizing display`: when final checker reports oversized images.
- `--reflow-text` / `--no-merge`: only on explicit requests for PowerPoint paragraph reflow or one shape per visual line (no multiline slots).
- Motion: `animations.json` auto-loads; deck-wide flags per `animations.md`; explicit object-motion disable → `-a none`; explicit all-motion disable → `--no-animations`.
- `--conversion-trace <path>`: opt-in only.

**Success**: exit 0, `exports/<project_name>_<timestamp>.pptx` and `validation/<project_name>_<timestamp>.report.json` (`passed` or `passed-with-warnings`). Read the compact `[POSTFLIGHT]` receipt and retain the actual artifact path and material warnings for Step 7.4. If §I Narration Audio is enabled, run [`generate-audio`](stages/generate-audio.md) first.

#### Step 7.4 — G3 PPTX Proof and Delivery Acceptance

Before posting a deliverable, pass the [`delivery` evidence check](stages/design-quality-gates.md#gate-evidence-and-stop-points) with the exact PPTX path and complete editorial finish.

Apply the [G3 artifact checkpoint](stages/design-quality-gates.md#g3-visual-quality-gate) to the current PPTX PDF/PNG proof. Follow [`role-runtime`](../design/references/role-runtime.md) Design 11 for artifact review, 12 for disposition and any rechecks, and 13 before finish. After successful finish and delivery evidence checks, record the exact accepted version and receipts in 13 and close the index.

Use the final PPTX path returned by export (or narration if enabled). Run `python3 ${SKILL_DIR}/design/scripts/editorial.py proof <project_path> <actual_pptx_path>`, inspect the resulting PNGs for font substitution, clipping, image/crop changes, layering, missing content, readability and other export/runtime differences, and complete `validation/editorial/review.json` per [`design/references/run.md`](../design/references/run.md). When a problem reflects an SVG/design defect, route it to its owner, repair, rerun the final SVG checker and mandatory Design-to-SVG acceptance, then export and repeat proof. When it is caused by conversion/rendering, fix that layer and repeat proof. `review.json` is the final visual delivery record; `analysis/svg-design-review.md` remains the pre-export implementation record. Run `python3 ${SKILL_DIR}/design/scripts/editorial.py finish <project_path>` before final delivery. Record unavailable render/review capabilities explicitly; never label unverified visuals as accepted.

### Revision Round (Delivered Project)

Reopen the affected project handoffs under the [revision protocol](../design/experts/workflow.md#default-project-records). Synchronize the editorial plan with changed content. Use the [quality gate rules](stages/design-quality-gates.md) to reopen affected design decisions. Repeat the final SVG checker, editorial audit and G3 SVG checkpoint for changed pages or assets before re-export. Complete Step 7.4 on the newly exported artifact.

Stay in this route; act at the owning layer without restarting planning. Wording/content edits update the owning 05/06 fields, outline if affected, SVG, `notes/total.md`, and any repeating page. Adding/dropping/moving slides renumbers files, footers, TOC, outline, page folders, `page_rhythm`/`page_visualizations`, `animations.json`, `notes/total.md`, hyperlinks, and Morph `from` links, and clears stale per-slide `notes/` and `svg_final/` before rerunning. Deck-wide color/font swaps run [`update_spec.py`](../scripts/docs/update_spec.md) (report generated images baked with old accents instead of regenerating unprompted). Rerun final checker, `animation_config.py validate`, Step 7.1 (if notes changed), 7.2, and 7.3.
