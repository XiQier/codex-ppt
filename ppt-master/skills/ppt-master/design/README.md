# Shared Design Module

This directory maintains the expert workflow, prompts and acceptance capabilities shared by all styles. Style specifications live exclusively in [templates/styles](../templates/styles/README.md); design/styles and STYLE.md are no longer maintained.

- GUIDE.md: shared thirteen-stage overview and project handoffs.
- experts/: English runtime versions of the twelve user-provided role prompts, collaboration rules and input/output examples.
- references/role-runtime.md: per-role loading, input/output and revision protocol.
- references/strategist.md: planning, Design Spec finalization and asset-review handoffs.
- references/run.md: editorial.json, review.json and script usage.
- scripts/: brief / plan / audit / proof / finish and font repair.

To add a style, create a formal workspace following templates/styles/README.md. The scaffold is templates/scaffolds/style/; registration defaults to templates/local/styles/. Ordinary single-file styles remain valid; detailed methods, examples and resources are optional. During execution, consume only the specifications and supporting files installed in the project.

The project Design Spec uses the [expert-design/v1 extension](../templates/design_spec_reference.md#expert-visual-design-profile) to preserve the final approved design. Execution locks retain their existing syntax. In editorial.json, direction.style_id must equal the installed Style ID, or free-design when no Style is selected.

See references/run.md for Python dependencies, fonts, LibreOffice, optional montage and fc-match. The original PPT_Expert_Agents directory is retained as source material; runtime loading uses the English versions in experts/. Documentation language does not determine the language of generated presentations.
