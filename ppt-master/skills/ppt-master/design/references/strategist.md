# Strategist Integration

This file defines the built-in design module's handoffs within ppt-master Default Generate. The current main agent switches professional perspectives sequentially while retaining one factual and design context. Naming a role does not mean an independent subagent has been started.

## Entry Point and Authority

Before executing these handoffs, read the entire [role runtime protocol](role-runtime.md). Following its Section 2, load the corresponding complete role prompts one at a time before each stage in A, finalization in B and asset review in C, then perform the handoffs. Stage descriptions define tasks; specialist prompts come from experts/agents/. Role names in this file cannot replace those prompts.

E is the parent design directory; P is the absolute path to the current project. Follow the active Default Generate route in the skill root SKILL.md. Discover styles only through the formal templates/styles/styles_index.json and templates/local/styles/styles_index.json catalogs, and install them after the existing Stage 1 template confirmation. Do not scan a separate style directory, choose enterprise implicitly or substitute styles during Stage 2. Record style_id as free-design for free design.

First read E/references/run.md. When a Style is installed, run the skill root's scripts/style_resources.py P --id ACTUAL_ID --stage planning and read the returned project-local style specification and stage references. Use --stage composition for asset/composition work and --stage review for review. Inspect returned examples as needed; do not bulk-load every style. For a single-file style without supporting references, use its core specification and the shared role protocol. Free design loads no style files. Use the [design quality gates](../../workflows/stages/design-quality-gates.md) checkpoints to record direction, prototype and final visual acceptance as each is verified.

## A. Developing the Proposal: After Stage 1, Before Stage 2 Recommendations

Carry the benchmark, decisive trial and uncertainty from research into the direction comparison. Keep composition references separate from authorized production assets. Reuse the existing handoffs and record which page role could invalidate the leading concept.

Execute design stages 1–3 using [Research Before Art Direction](../../workflows/stages/design-quality-gates.md#research-before-art-direction) and the corresponding expert prompts. Review the three outputs before starting stage 4. Compare the candidate directions across reading entry points, asset needs, lighting, type hierarchy, color roles and whole-deck rhythm. Retain the tradeoffs and run [direction review](page-design.md#direction-review) before submitting the alternatives.

Following run.md, create direction, including style_id, in analysis/editorial.json and run brief. Mark slides awaiting images or actual layout trials as pending asset review; do not claim plan or visual review has passed.

## B. Design Spec Finalization Handoff

For V3 follow the [split plan contract](page-design.md#split-plan-contract). All per-slide destinations below refer to the virtual section IX owned by 05 and 06. Keep the global file free of slide blocks. In handoff C complete [joint composition](page-design.md#joint-composition-after-acquisition) before reconciling shared indexes.

After G1 follow [global direction and page planning](page-design.md#global-direction-and-page-planning). Start the global sections first and complete the same specification from the individual page files. Material-dependent decisions remain pending through Step 5 inspection.

Execute design stages 5 and 6 using [Visual System and Asset Strategy](../../workflows/stages/design-quality-gates.md#visual-system-and-asset-strategy). For every page, carry its narrative job and evidence from handoff A into a visual brief that states the intended focal point, reading path, composition logic, visual medium, asset job and observable acceptance conditions. Compare materially different compositions where they reduce a real communication or production risk; keep the page distinct from its neighbors while preserving the deck's visual rhythm.

Define the shared visual system and the per-page asset plan together. Inspect supplied and extracted assets first. When a page needs imagery and no supplied asset can do the job, derive a targeted acquisition row from the approved visual brief. Use only source types confirmed in Stage 2; propose `web` only when that source is permitted, and keep image-free treatment when no image job is needed. Do not search broadly for decorative imagery or let search results redirect the concept. Record planned acquisition in §VIII and the corresponding page purpose and image/text relationship in §IX. Complete the resource decision even when the adopted inventory is empty. Actual acquisition is conditional and runs in Generate Step 5 after the Design Spec and lock are validated.

Enable its `expert-design/v1` extension: add the Visual Design Contract marker in §I and retain headings I–X and existing fields. The [Design Spec format](../../templates/design_spec_reference.md#expert-visual-design-profile) alone defines complete fields, constraint strength and validation rules. The following table maps specialist results to their destinations. Do not reduce the entire approved design to one Composition sentence, or merely link role logs and force the Executor to infer the plan.

| Specialist decision | Destination |
|---|---|
| Final art direction, brand language, selection rationale and confirmation evidence | Approved Art Direction and Brand and Visual Language in §III; color values remain in the original table |
| Font and size anchors, CJK/numeric typography and caption relationships | Original table and Editorial Treatment in §IV |
| System component variants, deck rhythm and final cross-role decisions | Visual System and Rhythm and Design Decision Register in §V |
| Photography requirements, asset meaning, protected regions, crop relationships and actual image-selection rationale | Original asset table and Image Direction and Application in §VIII |
| Per-slide content, relationships, focus, reading order, evidence connection, composition, visual treatment, asset use, alternative tradeoffs, constraints, acceptance and decision IDs | Original fields and expert extension fields in §IX |
| Sources, speaker elaboration and qualifiers | §X and the corresponding slide's Content |

This integration requires Composition on every slide, even at brief depth. Keep Composition a broad Reference; mark it binding only when explicitly required by the user, template or resource. Keep style_id, stage logs and all composition drafts in analysis; preserve the selected design and key rejected-alternative tradeoffs in the Design Spec. Project spec_lock from the confirmed Design Spec using upstream syntax only; add no undefined fields.

analysis preserves role work and all drafts; the Design Spec preserves the complete adopted design, key tradeoffs and evidence references. Place explicitly user-approved visual properties in per-slide Design constraints (binding), or register global binding decisions with confirmation sources. Do not drop them merely because the Executor normally has compositional freedom. Mark properties not checked against actual assets as pending verification; never fabricate completed trials.

The art director checks every slide's facts, claim-to-visual connection, adjacent-slide differences and alternative rationale. Resolve factual or confirmation conflicts first. editorial.json is an auxiliary review record; if it conflicts with design_spec, correct the auxiliary record so the Executor receives one consistent slide contract.

## C. Asset Review and Prototype Handoff: After Step 5, Before Production

Review the actual assets acquired for the approved plan. Verify subject protection boxes, safe text regions, reading direction and the connection between imagery and text. Use the [G2 prototype stage](../../workflows/stages/design-quality-gates.md#g2-prototype-gate) for representative pages and high-risk comparisons. For each high-risk composition comparison, inspect two rendered candidates and record the reason for the selected option.

Complete the per-slide editorial.json fields, including composition, visual_center, basis, alternative, visuals and art, then run plan. If assets cannot support an approved claim, return to the Strategist to correct the source or design. Reconfirm changes to approved decisions through the upstream workflow. Synchronize §VIII, §IX and the valid lock projection before handing off to the Executor. Add new styles only through formal Style workspaces and reuse this handoff.

Update each affected 06-design.md first. Synchronize actual image choices, protection boxes, prototype evidence references and the final selection into the Design Spec's asset and per-slide visual fields. Reconcile each selected asset's canonical file path and crop policy in §VIII, §IX, the lock, source inventory and editorial plan. Then run project_manager.py validate and recheck the affected confirmation and lock projections. Verify that each adopted decision has a destination in the Design Spec and corresponds to an actual source or rendered observation before passing G2.

Design stages 9–13 cover production, rendered review, iteration and delivery. Finalizing the Design Spec is a planning handoff, not evidence of final visual acceptance.
