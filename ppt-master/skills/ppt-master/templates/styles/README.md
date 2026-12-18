# Style Workspaces

**Style = a roster-free reusable communication method plus coordinated design defaults**: argument flow, page-role vocabulary, evidence and data-expression discipline, visual-system defaults, image/icon direction, and review focus. It owns no current-project communication contract, brand identity, page geometry, SVG prototypes, or application contract, and does not replace the mode or visual-style catalogs. The shared kind and workspace model lives in the parent [`README.md`](../README.md).

## Axis Separation

`kind: style` (a portable workspace of method and non-binding defaults), final Stage-2 `mode` (the deck's confirmed narrative skeleton), final Stage-2 `visual_style` (the deck's confirmed composition and texture lock), and internal `template_reuse_scope: style` (a flat export plan reusing no structure) are separate contracts. Style-only and Style + Brand produce a flat plan; a Style beside a Layout or Deck may use structured reuse — `kind: style` never forces the reuse scope when another workspace supplies structure.

## Selection, Precedence, and Installation

Selection and installation follow [`routing.md`](../../workflows/routing.md) §7 and [`apply-template-workspace`](../../workflows/stages/apply-template-workspace.md); a consulting label or visual description is a brief and never activates a workspace.

| Decision | Precedence |
|---|---|
| Current contract, mode, visual style, palette, typography, images, icons | Latest explicit user instruction and confirmed project values |
| Exact identity values | Brand, then Deck; both override overlapping Style fallbacks |
| Reusable method and evidence discipline | Style, where compatible with the current contract |
| Reusable structure | Layout, otherwise Deck; Style never supplies structure |
| Recurring application context | Deck, subordinate to the Stage-1 contract |
| Page titling: a Style's page-message discipline against a mode's title tendency | The authored §IX titles and any explicit user or Style titling rule; the locked mode shapes voice and register only ([`executor-base.md`](../../references/executor-base.md) §2.2) |

Style fallbacks seed the Stage-2 solution when a decision is open; they are not identity truth and never bypass confirmation. Surface a material Style/Deck conflict rather than weakening either.

## `design_spec.md` Contract

Frontmatter: `style_id`, `kind: style`, `summary`, `keywords` (three to five) only. Required body sections: I Style Overview (name, best fit, intent, provenance); II Communication Method (argument flow, page-message discipline, claim treatment, optional mode seed); III Page Role Vocabulary (roles with jobs, evidence obligations, non-geometric tendencies); IV Evidence & Data Expression; V Visual System Defaults (composition, density, decoration, color behavior, typography character, optional visual-style seed and `Fallback Color Scheme` / `Fallback Typography` subsections — lower-priority defaults, never identity); VI Image & Icon Direction (rendering, usage, framing, icon treatment without asset selection); VII Review Focus (checks used only after the user activates visual review, containing exactly one non-localized `<!-- visual-review-trigger: explicit-user-only -->` marker). A preset seed resolves to a real catalog ID; a custom seed carries behavior prose and lists only the catalog references it uses (`Mode References`, `Visual Style References`, `Image Rendering References`).

**Forbidden — identity, structure, or application ownership**: no `primary_color`, color provenance, Logo, Voice & Tone, Icon Style, canvas fields, page count/types, `replication_mode`, `native_structure_mode`, or placeholder fields; no Template Overview, Signature Design Elements, Page Roster, SVG filenames, Master/Layout identities, slot geometry, fixed sequences, or application audience/outcome rules; no current-project audience, objective, outcome, core message, delivery context, afterlife, outline, page assignments, icon inventory, or image list.

## Workspace and Creation

A Style workspace requires `<template_workspace>/templates/design_spec.md` as its sole metadata and core-spec entry. Optional root `references/`, `examples/`, and `assets/` directories hold detailed methods, annotated visual references and supporting resources. Single-file Styles remain valid. Do not create a second STYLE.md, a page roster, Master/Layout geometry, or empty `images/`, `icons/`, `exports/`. Enter [`create-template.md`](../../workflows/create-template.md), which dispatches to [`create-style.md`](../../workflows/create-template/create-style.md); validate with `svg_quality_checker.py --template-mode`.

### Support-file installation and loading

`apply_template.py` copies Style support files into `<project>/templates/style-resources/<style_id>/`, preserving their `references/`, `examples/`, and `assets/` paths. These files are included in selection snapshots, collision preflight, atomic installation and installation receipts. They are never structural roster files and never copied automatically into the project's images/icons inventory. Project-to-project reuse carries the same resources.

Run `python3 ${SKILL_DIR}/scripts/style_resources.py <project> --id <style_id> --stage planning|composition|review|all` to obtain the installed spec and support paths. Planning reads the core spec plus optional references/direction.md; composition adds references/design.md; review can consult all relevant references and selected examples. Roles read returned files in full when selected, not just the returned paths. Examples are visual research, not mandatory prototypes or proof of current-project facts. Promote an asset into the project resource plan only after explicit selection and source review.

Style discovery uses only the existing built-in/local indexes or an explicit workspace root. Free design records `free-design` and loads no implicit Style. Optional support files add no frontmatter fields or second registry. Scaffold guidance is in `templates/scaffolds/style/`.

Official `templates/styles/<id>/` workspaces use tracked [`styles_index.json`](./styles_index.json), mapping `style_id → { summary, keywords }`. Library creation defaults to Git-ignored `templates/local/styles/<id>/`; `register_template.py <id> --kind style` writes the local `styles_index.json`. Reserve `--builtin` for official maintenance; see [`template-tools.md`](../../scripts/docs/template-tools.md#register_templatepy).
