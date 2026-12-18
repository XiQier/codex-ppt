# Design-to-SVG Visual Acceptance

This stage owns the SVG checkpoint of the [G3 Visual Quality Gate](design-quality-gates.md#g3-visual-quality-gate). Run it after the final SVG quality checker and before notes or export. The main agent owns corrections to page SVGs. Judge the current render against the page contract and the quality demonstrated by its applicable prototypes. Reopen affected reviews after changes to an SVG, its referenced assets or its design contract.

## 1. Prepare Current Evidence

Read the project `design_spec.md` §III–V and the complete §IX block for every slide, including the active expert visual-design fields (`Visual focus`, `Reading path`, `Evidence mapping`, `Design constraints (binding)`, `Visual acceptance`, and `Decision refs` where present). Read `spec_lock.md` and the installed Style's project-local Review Focus when applicable. Map §IX slide order to the actual `svg_output/` roster; an ambiguous or missing mapping is a planning defect, not an invitation to guess.

In Quick, use the active direction, source or preservation contract and corresponding page intentions in place of the project Design Spec and lock. In all profiles, read the applicable G2 evidence and compare the rendered roster with the current plan or canonical source.

Run the final `svg_quality_checker.py` first. With the project's existing live-preview server, run `python3 ${SKILL_DIR}/scripts/visual_review.py <project_path>`. If there is no server and preview is permitted, start `python3 "${SKILL_DIR}/scripts/svg_editor/server.py" "<project_path>" --live --daemon --no-browser` for the same project. Use a local renderer with actual assets and fonts if server preview is unavailable or disallowed. Inspect the whole deck at thumbnail scale, each slide at presentation size and material details at full resolution. Use the intended viewing conditions to judge readability and information density. A failed or blank render blocks acceptance for that page.

## 2. Compare Each Page with Its Contract

For every slide, record a page-specific observation for each applicable item. Under the expert visual-design profile, missing `Visual acceptance` or `Evidence mapping` on a page is a planning defect to repair before judging that page. Without that profile, use the available §IX fields and confirmed constraints; do not invent approved design requirements.

| Contract source | What to inspect in the actual PNG |
|---|---|
| Core message, Audience move, Content and Relationships | Can the viewer see the required claim, evidence, qualifiers and the intended relationship? Is an image doing the job the plan assigns it? |
| Composition, visual center, reading path and hierarchy | Where does the eye actually land first and travel next? Does that serve the slide's task? Treat Reference composition as intent to interpret, not exact coordinates. |
| Asset application and image direction | Are the actual subject, crop, protected areas, safe text region and image-to-claim association preserved? A decorative substitute does not satisfy an evidence task. |
| Design constraints (binding), decision refs and lock | Are explicitly approved properties retained? Cite the exact field or decision ID for each deviation. |
| Visual acceptance and Style Review Focus | Are the observable conditions met at final display size? Record a specific unmet condition rather than a generic score. |
| Adjacent slides and deck rhythm | Does this slide contribute a distinct visual and information role? Repeated rectangles, split columns or identical hero silhouettes require a justified comparison or redesign. |
| Visual finish and use | Do typography, photography, graphic detail, whitespace, color and contrast hold up at the intended viewing distance? Check that the artwork gives the reader clear access to the evidence and that any required native content remains suitable for its role. |

In `analysis/svg-design-review.md`, identify the current plan or source version and applicable G2 evidence. For each page include the SVG and render paths and hashes, applicable §IX heading or Quick page reference, decision IDs when present, observed focal point and reading path, claim/evidence/image relationship, binding constraint check, visual acceptance check, neighbor comparison, and outcome (`pass`, `revision_required` or `blocked`). Record locatable observations and findings using the G3 issue fields. Default compares the render with the approved 04 SVG and the current page worksheets. Default follows [role-runtime.md](../../design/references/role-runtime.md) Design 11 and records the disposition in Design 12. Record the actual reviewer and whether the review was independent.

## 3. Repair and Verify

For each slide, check whether the proposed focal object is what actually attracts attention and whether its form expresses something specific about the subject. Inspect page-specific component limits and the deck's shared visual system. When repeated frames, labels, glow or connectors dominate the subject or make unrelated pages look interchangeable, record the observed pattern, affected pages and required redesign in the review.

Any unmet binding constraint, missing claim/evidence, failed Visual acceptance condition, misleading image or weak repeated page silhouette is `revision_required`; do not enter export. Assign the root cause to its owner through `design/references/role-runtime.md`: repair SVG geometry and visual treatment in the Executor; return missing or conflicting content, assets or approved direction to the corresponding planning layer. A change to a confirmed decision follows the existing confirmation path. Update the Design Spec and editorial plan only when an approved plan actually changes; never rewrite acceptance wording merely to make a failed page pass.

After each consolidated repair pass, rerun the route's final SVG checker on the roster, refresh the editorial audit in Default and rerun visual rendering for changed pages and pages affected by shared input changes. Inspect the new renders and affected neighbors. Close an issue when the new render satisfies the cited condition and introduces no regression. Record before/after evidence and repeat until every page has a current `pass`.

Before notes/export, confirm every page in the current SVG roster has a `pass` tied to its latest SVG and PNG, all blocking issues are closed, and the deck-level rhythm check is complete. Supply this acceptance record as the baseline for the [G3 PPTX checkpoint](design-quality-gates.md#g3-visual-quality-gate).
