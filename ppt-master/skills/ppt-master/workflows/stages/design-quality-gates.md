# Design Quality Gates

Apply all thirteen [design stages](../../design/GUIDE.md#design-stages-and-responsibilities) and G1, G2 and G3 in Generate PPTX, including one-slide and Quick projects. The selected runtime owns their timing. Stages can share a record or work session. Each stage still has an identifiable outcome. Default Step 4 Gate 1 and Gate 2 verify confirmation and lock fidelity. Use the existing confirmation path when a repair changes a user-confirmed decision.

Use the existing role sequence in [role-runtime.md](../../design/references/role-runtime.md) for Default. In Quick, the main agent carries the same design responsibilities using the active plan. For preservation profiles, judge proposed changes within the source contract. In Image to PPTX, the source frame fixes the art direction. G1 verifies the reconstruction intent and boundaries, and G2 verifies a representative recomposition under the profile's fidelity rules. Slides with a shared fidelity or density challenge can use the same representative test.

For each gate, record the reviewer, scope, current artifact versions, checked conditions, evidence and decision (`pass`, `revision_required` or `blocked`). Use the record locations below. A changed input invalidates the affected decision. Reuse verified evidence for unaffected pages or systems. Missing rendering or inspection capability leaves the affected gate blocked. Record the missing capability and the unverified scope.

## Research Before Art Direction

Complete these three outcomes before constructing art-direction candidates. In Default, use separately headed entries in `analysis/strategist-review.md` and the expert role handoffs. In Quick, use short entries in `analysis/design-quality-gates.md` and retain working decisions in context. Report a compact milestone showing the narrative and reference findings, with the record path, before presenting the direction.

1. **Project Discovery / Design Brief.** Identify the audience's prior knowledge, communication outcome, use and viewing conditions, subject and factual boundaries, brand, supplied materials, deliverable and production constraints. Distinguish requirements, preferences, delegated choices and unresolved inputs.
2. **Content Strategy & Narrative Architecture / Narrative Plan.** Establish the main claim, audience takeaway or action, evidence with sources and qualifiers, information priority, and the sequence of beats and page jobs. For one slide, describe its internal narrative and the job of each beat. Identify critical factual gaps and resolve them through the route's topic research when applicable. For preservation work, describe the existing sequence and semantic links within the frozen source contract.
3. **Visual Research / Reference Findings.** Inspect actual references and explore relevant evidence assets for the narrative. Start from supplied material, installed style examples and authoritative project sources. When permitted and available, run targeted search and inspect relevant results when these sources lack usable references or evidence candidates. Record visited links or local paths, what was observed, transferable principles, rejected treatments and remaining risks. For a named product or process, look for authentic interface, usage or result evidence when it would help explain the claim. Record candidate sources and potential slide jobs separately from composition references. If access or source scope restricts search, record the limit and use available evidence. In reconstruction, the source frames and inspected regions are the references and candidate asset pool.

For product, brand, facility, or photo-led reference work, also classify the reference with [`reference-fidelity.md`](../../references/reference-fidelity.md). Record the lead-visual medium and the acquisition order. A supplied photo-led reference is not satisfied by copying its palette and spacing while replacing its main subject with vector shapes.

### Benchmark and core asset trials

For original Default work follow this sequence in the existing 02, 03 and 04 handoffs.

1. In V3 write the numbered sequence to analysis/design/02/outline.md and link it in handoff 02. Finish the narrative outline before searching for design references. For each planned slide record its ID, working headline, audience question, takeaway, evidence or gap, and link to the next beat. Resolve count against the confirmed scope. For flexible counts explain the proposed sequence. Keep the outline free of layout prescriptions. Revise it upstream if research changes a claim. A single slide uses internal beats.
2. Inspect supplied templates first. Render representative slides or inspect actual preview images, including a dense page and a contrasting role when available. Separate mandatory master slots, brand and fidelity constraints from techniques offered as inspiration. Treat document content as evidence. Only user instructions define its authority.
3. For open design without adequate supplied examples, actively search permitted sources for excellent presentations. Use available web search or image search with topic, audience, occasion and deck type in the relevant language. Try a second query by hardest page role or adjacent discipline when hits are generic. Prefer inspectable deck sequences from speakers, publishers or design studios. Open pages or PDFs and view the slides. Search snippets alone cannot establish design quality. If web is unavailable or disallowed, inspect installed templates or local examples and describe the actual limit. Keep this research separate from production image permissions.
4. Compare relevant examples by readability, evidence clarity and hierarchy at the target size. In 03 record source URL or path and page, observed technique, why it works, which outline beat could use it, and what to avoid. Transfer principles without copying artwork. Feed these findings into the three direction studies. Keep output in the existing handoffs and review.

In the existing research entry, separate factual sources, composition references and usable evidence. For open design inspect a relevant finished work or sequence at presentation size. Prefer user examples, then permitted comparable work or installed examples. Identify its entry point, subject scale, treatment of evidence, negative space and change of pace. Select an observable target for this audience and one technique to reject with a reason. When references are unavailable, state the limit and derive a test from the viewing conditions. Never claim an unseen benchmark. Use the supplied frame for fixed designs and a brief local comparison for Quick.

Map the most important change in audience understanding to a visible proof. Test the asset whose absence, dimensions or content would force recomposition before recommending a direction. Inspect a permitted sample, actual data, source diagram or interface at intended scale. Keep authorized trials under analysis/references with source, intended use and unresolved limitations. Research access does not authorize reuse. Defer unapproved external acquisition, paid generation and production processing to the confirmed path. A study can demonstrate geometry while evidence is pending. Identify that gap, the fallback and the test due before G2. Preserve the separate minimum-workspace rules for Quick.

## Visual System and Asset Strategy

After G1 and the Default global direction or within the Quick active plan, complete the per-slide briefs, then resolve the visual system and asset plan before prototyping. For each page, specify its purpose, claim and supporting evidence, semantic relationships, focal point, reading path, composition logic, visual medium, asset jobs, connection to neighboring pages and observable acceptance conditions. Explore composition alternatives when they test a meaningful communication or production risk. Define shared type, color, space, shape and image rules, visualization patterns and variations once while allowing page-specific expression.

For each meaningful asset job, log inspected candidates or source leads, the selection or rejection reason, acquisition route, provenance and intended slide. Check whether the asset can perform its job at slide size. Start with user-provided and extracted assets. If none can fulfill a needed visual job, derive a targeted search from the approved page brief within the permitted sources (Default Stage 2 or Quick active plan); do not search for generic decoration or allow results to redefine the concept. In Default, keep reference/evidence research in Handoff A distinct from production asset acquisition in Generate Step 5. For image-led work, resolve the lead medium and source order in the direction, prioritize official or user imagery, and use AI illustration as the documented fallback when permitted. A required lead visual stays blocked when its approved acquisition paths are unavailable. A no-image direction is valid only when the brief is genuinely diagram-led or the user explicitly approves the change of medium. Page count and tool convenience do not justify dropping an evidence job.

## Full Creation and Delivery

Default completes page assets before prepare. After G2, reopen changed jobs before authoring affected slides. Quick verifies its remaining jobs before authoring. Reuse prepared assets when they fulfill the validated plan. Return new or changed acquisition needs to the route's resource preparation step and reopen affected G2 evidence. Build each page around its own claim and visual brief. Then produce the full SVG renders and the delivery-format proof through G3.

Report the milestones in the user's language. Include the selected direction and G1 decision, the asset decision with sources or reason for no images, the prototype and rendered evidence with G2 decision, and the reviewed delivery version with G3 decision. Stage 12 records the review and repair disposition, including when no material defects were found. Stage 13 confirms the exact deliverable, required content and editability, verified environment and any remaining limits before reporting delivery.

## Gate Evidence and Stop Points

Before choosing a production direction, verify access to a working SVG renderer, a PPTX renderer, and a tool that can inspect their images. Check actual renderer availability. For the browser route, verify both Playwright and Chromium. For Default PPTX proof, verify `soffice` is visible to the proof process and PyMuPDF imports. On Windows, if LibreOffice is installed outside PATH, make its program directory visible to that process. Use the supported alternative renderer for SVG where necessary. Report an unavailable capability and stop at the affected gate. Keep any intermediate artifact marked as unaccepted.

At each checkpoint write the current evidence into `validation/design-gates.json`. Paths are project-relative and `sha256` is the full SHA-256 of the referenced file. Capture hashes from the reviewed versions. Use these entries as they become available:

| Key | Required contents |
|---|---|
| `profile` | `default` or `quick` |
| `confirmation` (Default) | `surface` is `ui`, `chat` or `delegated`. `evidence` is a file reference. For UI use `confirm_ui/result.json`. For chat or delegation use the confirmation record and give `stage1`, `stage2` and `user_evidence` as strings with the decisions and the actual user messages. |
| `g1` | `status` and `review` file reference |
| `g2` | `status`, `review` file reference and `pages` of accepted prototype evidence |
| `svg` | `status`, `review` file reference, `inputs` array of file references for the current plan and referenced assets, and `pages` covering the current SVG roster. In Default include Design Spec and lock in `inputs`. |
| `pptx` | `status`, `deck` file reference, `review` file reference and `pages` mapping each production SVG to a PNG rendered from the exact delivery PPTX |

A file reference is `{"path":"relative/file","sha256":"full hash"}`. Each item in `pages` contains `source` and `render` file references, `status`, and a concrete `observation` from the inspected render. Keep rejected candidates and repair history in review records. Record `blocked` when evidence cannot be obtained and `revision_required` when evidence shows an unmet condition. Write `pass` after inspecting the evidence and closing material defects.

Run `python3 "${SKILL_DIR}/scripts/design_gate.py" <phase> <project_path>` with `--quick` for Quick. Use `plan` after confirmation and G1, `production` after G2, and `delivery --deck <actual_pptx_path>` after reviewing the exported artifact. Export with `--require-design-gates` for Generate. A failed command blocks progression. The checker verifies evidence integrity and coverage. The reviewer judges communication and visual quality. Default additionally runs the editorial finish check.

## Default decision evidence

New Default workspaces carry `validation/visual-review.version` containing `3`. V3 follows the [split plan contract](../../design/references/page-design.md#split-plan-contract). At G1 include `g1.outline_file` with path and SHA-256 of analysis/design/02/outline.md. Refresh after any narrative revision. Versions 2 and 3 also require g1.visual_review fields `outline` (sequence and representative slide ID), `reference_learning` (inspected source, observed technique and transfer, or documented limitation and local test), and `deck_tone` (shared principles and page freedoms). Complete the [page release](../../design/references/page-design.md#page-release) composition evidence before prepare. Version 1 retains the table below. Keep this marker. In each existing receipt entry below include a `visual_review` object. Each field is a concise, specific observation in the working language. Use the existing hashed review for details. Update the current decision once per revision and keep earlier rounds distinct. Legacy workspaces without the marker may adopt the complete contract by setting `visual_review_version` to integer 1 at receipt root. Quick retains its compact record.

| Receipt entry | Required visual_review fields |
| --- | --- |
| g1 | `benchmark` observed target or local test, `core_trial` decisive evidence and feasibility, `tradeoff` why the direction fits |
| g2 | `first_read` actual reading order, `proof_fit` what the viewer can verify, `alternative` treatment considered and disposition |
| svg | `sequence` focus and transitions, `weakest_point` weakest passage and disposition |
| pptx | `audience_result` observable takeaway in final renders, `fidelity` comparison to approved artwork |

Example inside g2: `"visual_review":{"first_read":"P03: the input dominates.","proof_fit":"The trace is a labeled schematic. The linked demonstration supplies the actual result.","alternative":"An unlabeled overlay suggested measured data and was rejected."}` The checker validates completeness only. The reviewer owns the decision and must withhold pass for unresolved material defects.

The [Default evidence contract](../../design/references/default-evidence.md) adds required reviewer, confirmation, candidate, release, render, prototype coverage and page comparison fields to the common records above. The direction example below is only the selected entry. Apply the contract on resume as well.

In validation/design-gates.json place a direction object in g1. Use the accepted candidate ID as the basename of its SVG and PNG under analysis/design/04/rNN/. Store the actual approval or delegation in the linked confirmation and review records. Use full file hashes for the following example fields.

~~~~json
{
  "id": "direction-B",
  "source": {"path": "analysis/design/04/r02/direction-B.svg", "sha256": "<svg>"},
  "render": {"path": "analysis/design/04/r02/direction-B.png", "sha256": "<png>"},
  "confirmation_sha256": "<confirmation.evidence.sha256>",
  "decision": "<selection or delegation evidence and scope>",
  "observation": "<what was observed in this render>"
}
~~~~

At plan, image-led projects record reference_fidelity.required and a nonempty plan describing subject, allowed sources and fallback. Complete [actual reference evidence](../../references/reference-fidelity.md) by prepare. Quick uses its active plan and supplies actual evidence at production.

After [page release](../../design/references/page-design.md#versioned-page-records) run python3 "${SKILL_DIR}/scripts/design_gate.py" prepare "<project_path>". This reads the confirmed direction, numbered roster, Spec, lock, both worksheets per slide and every declared file. Resolve incomplete pages before drafting prototypes. Record the emitted design_sha256 in g2 only after reviewing those inputs and the prototypes. Each Default prototype row needs slide_id such as P01. Compare mirrored prototype assets to the original files. Repeat prepare after handoff C changes, review affected scopes and bind the final digest.

At SVG acceptance record that same design_sha256 in svg and include every referenced file, including icons, in inputs. Changed versions invalidate acceptance. Reopen affected decisions and regenerate the relevant proof before updating receipts. Use roster order for sorted production SVG filenames. At delivery bind each page to its separate PPTX proof. Default uses validation/editorial/pNN.png from the current editorial proof.json, including deck_sha256. Regenerate old proofs and recover missing decisions from real evidence before resuming.

## G1 Art Direction Gate

Compare the strongest candidate with the observed target independently of its rank. Test whether its reading path can support the opening, decisive evidence and densest role where they differ. If a shared study cannot resolve a material risk, trial the leading direction on that contrasting role before recommending it. Keep the same three candidate IDs. If all miss the target, revise the weak premise and render again. Document tradeoffs within any fixed user choice.

Verify the three separate research outcomes above. Record an Art Direction Brief with the chosen concept, visual language, candidate tradeoffs and quality targets, then evaluate it against G1. In Default verify the selected Stage 2 solution against the [accepted SVG and selection evidence](../../design/references/page-design.md#direction-review) before writing the global Design Spec. In Quick, evaluate the resolved direction before resource preparation. Identify:

- Audience, delivery setting, communication goal, content boundaries and brand requirements.
- A project-specific concept and how it makes the central claim, evidence or action easier to understand. Describe what the audience should notice, how text, imagery and graphics work together, and how the deck changes pace across page roles.
- Why the chosen approach fits better than the credible alternatives considered. Reference research should explain the conditions that make examples work and which conditions apply here.
- Feasible asset and production paths, key assumptions, and design risks to exercise at G2. Scope unavailable assets as pending and state the fallback. Translate the riskiest intentions into observable prototype criteria.
- Evidence jobs supported by the research. A direction proposing no images must account for relevant evidence candidates and demonstrate how the key claims will remain verifiable.
- For an image-led product or brand introduction, the direction must name the lead image medium, official-image search path, AI illustration fallback, and the stop condition. A vector-only lead subject is not a passing fallback unless the user explicitly approves it.
- A recognizable lead visual tied to the actual subject or claim. Explain what makes it specific to this presentation, how it directs attention, and which repeated elements are permitted to support it. When real interface evidence is unavailable, label a concept illustration as such and define the relationship it depicts.

Pass when the chosen direction addresses the goal, has a coherent visual logic, respects facts and confirmed constraints, and can be attempted with the available production path. Vague style adjectives and interchangeable concepts require more research or a revised art direction. Record the decision and evidence in `analysis/strategist-review.md` in Default or `analysis/design-quality-gates.md` in Quick. Retain the adopted decision in the Design Spec or Quick active plan.

## G2 Prototype Gate

Read actual prototypes without the worksheets first. Name the first object noticed and what the viewer can infer from the displayed evidence. Then compare with the intended takeaway and benchmark. Challenge the weakest page with a concrete alternative (e.g. direct comparison versus a list). Render the alternative if the decision is material and uncertain. A correct caption can still leave the decisive result invisible. Repair that gap or explicitly narrow the claim and explain any unavoidable limit. Check the opening, key proof and highest-risk density across the sample where applicable.

After the per-page briefs, design system and prepared assets are available, select the smallest set of representative slides that covers the main communication jobs and design risks. A single slide can cover several risks. Include distinct jobs when one page cannot test them, such as an interface-led opening and a dense capability diagram. For a high-risk composition that requires alternative exploration, render both candidates at the same size and explain the selection.

The main agent authors representative pages using actual copy, resolved lead assets, fonts and the target canvas. In Default, finish asset inspection and load the Executor authoring references before drafting prototypes. Use the planned structure and native authoring methods. Check the result at presentation size. Evaluate whether the artwork realizes the direction, leads attention through the intended claims and evidence, preserves meaningful image regions, and supports the required density, typography and visual relationships. For image-led work, the prototype must use the actual official/user image or the actual AI illustration, not a placeholder or vector substitute. Verify the design system across the selected roles, including the hardest applicable rendering constraint. A G2 pass requires inspected renders of representative design work and a reference-fidelity observation.

For browser rendering, stage candidate SVGs in an isolated project at `<project_path>/analysis/prototypes/svg_output/` with the referenced prepared files mirrored into sibling `images/` and `icons/` at their same relative paths. Preserve candidate-to-slide mapping and keep candidate revisions distinct. Start the isolated project server with `python3 "${SKILL_DIR}/scripts/svg_editor/server.py" "<prototype_project_path>" --live --daemon --no-browser`. Run `python3 "${SKILL_DIR}/scripts/visual_review.py" "<prototype_project_path>"` and inspect current successful, nonblank PNGs. Stop the isolated server with the same server script and `--shutdown` when finished. Where browser preview is unavailable or disallowed, use an available local renderer that resolves the actual resources and fonts, and record the renderer and its limits. Keep trial assets and reports out of the production roster.

Record the slide IDs, candidate SVG/PNG paths and versions, risks covered, what was observed, deficiencies and selected treatment in `analysis/prototype-review.md`. Pass only when the rendered prototypes demonstrate that the design can meet the page objectives and the shared system can support the covered roles. Use the G3 routing guide below to resolve causes, then re-render and inspect the repaired candidates. In Default, finish handoff C and validate the synchronized Design Spec, lock and editorial plan before completing G2. In Quick, update the active plan. Use approved prototypes as production references, and copy a candidate into the production roster only when it already meets the final page contract.

If production exposes an unrepresented page role with a material new design risk, verify a local prototype before repeating that treatment. Reopen G1 or G2 only for the affected direction, system or risk coverage.

## G3 Visual Quality Gate

Inspect the production sequence as thumbnails and then at viewing size. Identify the strongest emphasis, any repeated layout hiding a change of meaning, and the closing takeaway. Test adjacent transitions and compare the weakest passage to the target. At delivery repeat this check on actual deck renders and verify what survives projection or independent reading. For one page follow its internal reading order. Separate technical fidelity from communication success. Reopen material misses even with clean geometry. For each repair compare old and new observations, retain the better version and stop once the objective is met. Escalate a repeated unresolved cause to its owning stage instead of repeating the same edit.

Use two checkpoints within G3:

1. Before export, use [design-svg-review.md](design-svg-review.md) to judge the full SVG roster at deck, slide, detail and intended viewing scales. This checkpoint owns the design-quality decision and its repair loop.
2. After export, compare the delivered PPTX render with the accepted SVG baseline. Check conversion changes and verify the required content, package and editability. Default uses Step 7.4 and `validation/editorial/review.json`. Quick follows its export step and adds the artifact findings to `analysis/design-quality-gates.md`. Carry forward accepted design observations and record how they are preserved in the actual output.

For image-led references, G3 must explicitly compare the rendered page against the reference's visual medium and image/text relationship. A deck that is technically clean but replaced the reference's main photo/product subject with vector-only artwork fails G3 until the asset path or user approval is recorded.

If final proof reveals a design issue, update the right upstream decision or SVG and repeat the affected design checks before re-export. For an export-only issue with the accepted SVG unchanged, repair conversion and repeat artifact proof. G3 passes after the current versions are verified and material defects are fixed and rechecked. Attribute compatibility and editability claims to the environment and checks actually exercised.

Record each material defect with its page or deck scope, location, render evidence, impact, severity, cause or hypothesis, owner, repair objective and recheck condition. Return fact and narrative defects to stage 1 or 2, reference defects to stage 3, concept defects to stage 4 and G1, visual-strategy defects to stage 5, and asset or system defects to stage 6. Return local artwork defects to stage 7 or 9 and conversion or rendering defects to stage 10 or the prototype renderer. Revalidate affected prototypes through G2 and repaired production through G3. Reinspect affected neighbors and shared instances after rendering the repair.
