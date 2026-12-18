# Expert Collaboration and Quality Feedback Loop

## 1. Working Modes

- Single expert: for a clearly defined problem, activate only the relevant role and request professional diagnosis and actionable recommendations.
- Design consultation: for an existing presentation, first obtain comparable actual renders and establish its communication goal. Route problems to relevant experts; the art director consolidates their findings.
- Full creation: establish art direction from hard constraints, narrative and brand requirements. Coordinate specialist work and integrate the slides, then render, independently review, repair and verify.
- Expert marketplace: register roles independently. The outer router selects experts by task meaning and problem type instead of activating every role by default. This does not require modifying the model's underlying knowledge.

## 2. Task Dependencies

For full creation in ppt-master, apply the [three quality gates](../../workflows/stages/design-quality-gates.md) at the selected route's checkpoints. Use [role-runtime.md](../references/role-runtime.md) for the integrated Default role sequence.

Use the [13 design stages](../GUIDE.md#design-stages-and-responsibilities) as the project record numbers. Generate Steps and confirmation stages have separate numbering. In Default, open the [project index template](../templates/handoffs/index.md) through its initialized project copy. Quick keeps its existing active plan and gate records.

### Default project records

Let D be P/analysis/design. The coordinator owns D/index.md and D/NN/handoff.md for stages 01 through 13. A worksheet defines the inputs, stage-specific output columns and exit conditions. Empty templates are pending. Use the same structure for one page or many. For large decks link page tables or batches by slide ID from the stage worksheet.

1. Before assigning work, read the index, the relevant upstream handoffs and linked current evidence. Give each role the task context from role-runtime section 3. Copy D/role.md into D/NN/r01/<task_id>/<agent_id>.md, using unique path-safe task IDs and a new round for revisions. Fill the assignment before the role starts. Pass only the designated file and permitted inputs to a separate reviewer. Withhold prior judgments and intent until the first reading is recorded.
2. Each role completes its own result before the next dependent role starts. Include its specialist deliverables from the manifest, observations, decision IDs, issues and acceptance evidence. The coordinator records the result path in the stage worksheet. The next role reads that result and its dependencies even when the stage is still in progress. For blind review defer this read to the second pass. Only the coordinator updates shared records or promotes decisions into official artifacts.
3. At each transition consolidate the stage output, resolve conflicts under section 4 and name the next role, task and acceptance condition. Link existing reports by path, section and version for details. Keep one stable decision ID across the brief, selected treatment, prototype, production and proof. Update the index with scope, owner, round, status and next action. Release each checkpoint separately on ready inputs and applicable gate passes. In 06 the plan releases acquisition and the inspected assets release prototypes. In 11 SVG acceptance releases export and PPTX acceptance releases final verification. Route needs_input, blocked and revision_required to the named owner. A ready role result alone cannot pass a gate.
4. Preserve prior rounds. Append a dated round or checkpoint to the worksheet and mark superseded decisions and affected dependent scopes stale in the index. Use separate entries for planned and acquired assets in 06 and for SVG and PPTX in 10 and 11. Route repairs through 12 to the originating stage and back to review. Reuse unaffected evidence. At 13 link the final delivery receipts.
5. On resume, compare recorded versions with current files and gate evidence. Continue from the earliest affected dependency. Recover older projects from actual reports, including analysis/role-reviews.md when present. Label reconstructed summaries and unknowns. Never infer an approval or independent review from a blank worksheet or a previous chat.

## 3. Shared Context and Ownership

- User requirements, factual content, brand rules and target medium are protected constraints; the model must not override them.
- Assign explicit owners to art direction, narrative, visual systems, slide design and engineering artifacts. Distinguish recommendations from approved decisions.
- Record upstream outputs as short decisions with owner, version, dependencies and applicable slides. Preserve sources for original materials and confirmed facts so experts do not invent separate interpretations.
- Express recommendations as problem, impact, objective and acceptance criteria where possible. The implementing specialist retains freedom to choose an approach within constraints.
- Route by actual scope; manage project-level and slide-level issues separately. Each issue has one responsible role; others advise.

## 4. Disagreement and Decisions

1. Confirm that the disagreement concerns the same facts, slide version, communication context and goal.
2. For facts, required content, official brand rules or authorization, prioritize reliable evidence and user requirements.
3. For aesthetics or design alternatives, the art director compares communication value, reading experience, artistic language, feasibility and maintenance cost. Build candidate prototypes and choose from actual renders when necessary.
4. Ask a concise question when a major irreversible direction requires user choice or critical information is missing. Proceed with reasonable assumptions for ordinary reversible details.
5. Record the decision, evidence and affected slides. Majority voting or averaged scores must not replace the responsible owner's professional judgment.

## 5. Independent Quality Review

- Blocker: serious factual errors, missing essential evidence, files that cannot open, unreadable core text, severe obstruction or similar failures.
- Major: unbalanced focal hierarchy, clearly unsuitable photography, hard-to-understand information relationships, serious cross-slide inconsistency or difficult reading in the target setting.
- Minor: local refinements that do not obstruct the core communication.

Every issue must identify a slide (or global scope), actual evidence, impact, owner and verification conditions. A generation tool's completion claim cannot establish acceptance. Review both art and technology: high-resolution export is not evidence of design refinement, and increased resolution cannot repair poor original imagery.

Delivery gate: required content and facts are complete; every blocker is verified closed; major issues are repaired or their explicit consequences are accepted by the user. Refine minor issues according to project standards. List unchecked items separately and never mark them passed. The integrated host workflow may impose a stricter gate; see role-runtime.md for ppt-master's open_issues requirement.

## 6. Preventing Unproductive Loops

- Return only defects requiring changes and relevant context; do not ask every specialist to regenerate the entire plan.
- Rerender repaired slides and verify them. Add cross-slide checks when the global design system changes.
- If repeated revisions fail, diagnose the cause, change the approach or report capability limits instead of editing indefinitely.
- Record artifact and render versions to avoid judging a new file from an old screenshot.

## 7. Implementation Capabilities

A system prompt cannot grant tool permissions or guarantee senior design expertise. Provide actual capabilities for authorized asset retrieval or generation, image inspection, editable slide production, opening and rendering formats, and locating defects. Configure routing, parallelism permissions, state management and tools through the real host framework. This package supplies role and collaboration contracts only. The integrated runtime protocol governs how ppt-master applies them.
