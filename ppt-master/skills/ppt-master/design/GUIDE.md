# Shared Expert Design Workflow

This is the style-independent lifecycle for Generate PPTX. The selected route or profile owns execution timing, confirmations and export.

## Design Stages and Responsibilities

| Stage | Outcome | Execution point |
|---|---|---|
| 1. Project discovery | Design brief with objective, audience, context and constraints | Handoff A |
| 2. Content strategy and narrative architecture | Narrative Plan with claims, evidence, qualifiers and page jobs | Handoff A |
| 3. Visual research | Inspected references, candidate evidence assets, opportunities and risks | Handoff A |
| 4. Art direction | Art Direction Brief with concept, visual logic, tradeoffs and feasibility | Stage 2 and G1 |
| 5. Per-slide visual strategy | Page jobs, claims, evidence, composition intent, visual medium, focal points, reading paths and acceptance | Handoff B |
| 6. Visual system and asset strategy | Shared visual language, per-slide resource jobs, source permissions, acquisition plan and protected subject areas | Handoffs B/C; conditional resource acquisition after the plan is locked |
| 7. Representative prototypes | Actual render candidates covering the main design risks | Handoff C |
| 8. Prototype review | Observed quality, selected treatments and revisions | G2 |
| 9. Complete visual design | Verified production assets and individual pages applying the validated system | Resource preparation and Executor after G2 |
| 10. Production and rendering | Complete SVGs, actual renders and exported PPTX | Executor and export |
| 11. Multidisciplinary visual review | Whole-deck, per-slide, detail and viewing-context observations | G3 SVG and PPTX checkpoints |
| 12. Diagnosis and revision | Root causes, targeted repairs and rendered rechecks | Return to the affected stage |
| 13. Final delivery | Accepted version, verified output and declared limits | After G3 |

[Design Quality Gates](../workflows/stages/design-quality-gates.md) owns pass criteria, evidence and re-entry for G1–G3. The selected Generate runtime maps the stages to its own checkpoints. Small projects can combine the work for related stages.

[role-runtime.md](references/role-runtime.md) is the sole owner of full role-prompt loading, role sequence, permissions and independent review rules. See [strategist.md](references/strategist.md) for planning, Design Spec finalization and handoffs; see [run.md](references/run.md) for scripts, record formats and acceptance.

## Project handoffs in Default

Follow [SVG direction selection and page design](references/page-design.md) for Design 04 through production and review.

Use the [stage index](templates/handoffs/index.md) and [role worksheet](templates/handoffs/role.md) through the [project record protocol](experts/workflow.md#default-project-records). Design stage numbers identify responsibilities. Stages 10 and 11 run once for SVG and again for PPTX. Stage 12 can reopen earlier work at any checkpoint.

## Single Source for Styles

Built-in styles live in templates/styles/ and personal styles in templates/local/styles/; discovery uses their respective styles_index.json files. Selection and confirmation follow the existing template route. When no Style is selected, use free design, record free-design and do not apply the enterprise style implicitly.

Within a style workspace, templates/design_spec.md alone owns metadata and core methods. Optional references/, examples/ and assets/ are copied by the installer into the project at templates/style-resources/<id>/. Subsequent roles call the skill's scripts/style_resources.py for the project-local paths relevant to their stage; do not scan another catalog or keep reading library originals.

Examples support research into why a composition works; they are not a prescribed slide order or mandatory page prototypes. Supporting assets enter the project asset inventory only after explicit selection for the current design. Compose Brand identity, Layout structure and Style methods according to template ownership rules.

## Design Quality

Every slide plan must preserve its focal point, the explanatory relationship between content and imagery, and its difference from adjacent slides. Write adopted decisions into the project Design Spec's expert extension, not only role logs. The mandatory [Design-to-SVG review](../workflows/stages/design-svg-review.md) compares each actual render with its page contract before export. Reviewers must verify machine signals; technical success does not establish visual quality. Return system or page defects to the responsible role, repair them and rerender; changing review records alone is insufficient.
