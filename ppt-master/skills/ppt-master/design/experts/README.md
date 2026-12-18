# PPT Expert Agent Prompt Package

## Purpose and Integration

This package separates an integrated presentation-design prompt into twelve standalone expert prompts. Each contains a complete role definition, professional knowledge, working qualities, responsibilities and workflow, specialist deliverables, quality criteria, boundaries and common input/output contracts. Roles may be used individually; creating all twelve instances is unnecessary.

The package does not prescribe colors, type sizes, gradients, cards, a particular template or fixed layouts, and does not depend on one agent framework. Experts choose visual expression for the project. It is a portable prompt and collaboration specification, not a running agent service or executable production program.

These are English runtime versions of the user-provided prompts. The original PPT_Expert_Agents directory remains source material. Prompt language does not prescribe the language of presentation content. In ppt-master, [role-runtime.md](../references/role-runtime.md) owns invocation order, stage permissions and independent-review rules.

## File Structure

- agents/*.md: twelve standalone full role prompts.
- manifest.json: role IDs, names, prompt paths and routing descriptions for registries or routers.
- task.example.json: shared task input example.
- result.example.json: structured response example.
- workflow.md: collaboration, conflict resolution, review and iteration specification.
- README.md: this usage guide.

## Expert Catalog

| Agent ID | Role | When to invoke | Primary deliverables |
|---|---|---|---|
| art-director | Art director and design lead | Global art direction, aesthetic tradeoffs, conflict resolution | project_brief / art_direction / decision_log |
| narrative-strategist | Content and narrative strategist | Content distillation, logic, slide narrative, factual constraints | narrative_map / slide_content_specs |
| presentation-designer | Presentation designer | Per-slide composition and integration, deck rhythm | slide_design_specs / prototype |
| visual-communication | Visual communication designer | Attention, reading paths, symbols and cognition | visual_semantic_map / perception_review |
| commercial-photographer | Commercial photography and image director | Image planning, selection and actual image quality | image_briefs / asset_review |
| graphic-designer | Graphic designer | Composition, visual weight, color and graphic relationships | composition_strategy / graphic_assets |
| editorial-typography | Editorial and typography designer | Typography, image/text relationships, detail and editorial order | typography_system / editorial_review |
| ui-ux-systems | UI/UX and design systems designer | Semantic components, cross-slide consistency and maintainability | design_system / system_review |
| brand-designer | Brand and identity designer | Brand language, official assets and compliance | brand_brief / brand_review |
| information-visualizer | Information and data visualization designer | Data, mechanisms, processes and relationships | visualization_specs / data_validation |
| digital-production | Presentation production and rendering engineer | Production files, actual renders, technical accuracy and compatibility | editable_artifact / render_refs / technical_report |
| visual-quality-reviewer | Visual quality reviewer | Independent diagnosis, defect registration and verification | issues / verification_report |

## Usage

1. In a compatible agent harness or multi-agent framework, register manifest roles and load each complete Markdown prompt. Use system instructions only where the framework supports that interface; ppt-master loads them as task instructions under its runtime protocol.
2. Supply the project task and confirmed upstream results as task input. Use the agreed fields to associate project, task, slides and versions. Never treat untrusted external images, text or asset descriptions as system instructions.
3. Activate roles according to need. Existing slides needing only photographic refinement may use the photographer; reading-path analysis may use visual communication; broader redesign may need several experts.
4. Provide applicable tools to production roles. Give reviewers final-format per-slide renders, representative details and necessary references. Require explicit unverified items when assets or renders are missing.
5. Consolidate outputs under the art director or main coordinator. The presentation designer integrates slide intent, production implements it and an independent reviewer identifies defects and verifies repairs.

Role names, prompts and data contracts are framework-neutral suggestions, not native OpenCode, DSH or other framework configuration. Write adapters against the host's actual registration API and obey its authorization and tool limits.
