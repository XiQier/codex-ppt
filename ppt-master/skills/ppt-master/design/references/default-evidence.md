# Default evidence contract

Use these fields in validation/design-gates.json in addition to the [common gate records](../../workflows/stages/design-quality-gates.md). Quick retains its existing contract. Keep the original evidence and archive prior rounds. Never create a positive review from an unverified artifact.

## Before G1

Check the renderer and a genuinely independent reviewer before presenting directions. Set reviewer.mode to human or independent-agent and reviewer.access to the actual availability check. If unavailable, report the missing capability at planning. This does not substitute for the independent review at finish. Set reference_fidelity.required explicitly to true or false from research. Image-led work requires the plan at G1 and reviewed lead files by prepare.

Use one g1.candidates array of three objects containing id, source, render and observation. Use unique IDs and PNGs. Keep unchanged candidates at their original round paths. The chosen g1.direction must reuse that candidate's exact id, source and render, adding decision, observation and confirmation_sha256. Show all three to the user. Resolve rejection before continuing.

For UI, submit the actual ID via the final form. A component adjustment, changed decision or old receipt without the ID needs an updated sample and fresh approval in chat. Preserve server receipts. For chat or delegated selection use a JSON evidence file with status "confirmed", selected_direction and unmodified user messages. Keep confirmation.stage1 and confirmation.user_evidence as before. Set confirmation.stage2 to the selected ID. Preserve the basis for any delegation.

Set confirmation.approval to a file reference for the following JSON captured after the final approval. The confirmation hash refers to confirmation.evidence. Never infer consent from a hash.

```json
{
  "selected_direction": "direction-B",
  "confirmation_sha256": "<final evidence digest>",
  "svg_sha256": "<approved SVG digest>",
  "png_sha256": "<approved PNG digest>",
  "user_evidence": "<actual approval or delegation with message reference>"
}
```

## Render evidence

Use the existing project-bound preview server and run `python3 "${SKILL_DIR}/scripts/visual_review.py" "<render_project>" --design-proof` for every Default direction, prototype and production review, including fixes. For G1 stage byte-identical, self-contained SVGs under a separate render project's svg_output. Copy the PNG and matching .render.json from .preview back beside each original candidate. For G2 use analysis/prototypes with mirrored resources. For production use the actual project. Keep each .render.json beside its same-stem PNG. A supported alternative renderer must emit equivalent records during rendering, with svg and png digests, assets mapping render-project-relative paths to digests, renderer, version and rendered_at. Never retrofit stamps to screenshots. Use the same viewBox dimensions throughout. Inspect actual rendering, image loading and font substitution. File hashes detect drift and cannot independently establish authorship. PPTX proof continues to use the delivery renderer.

## Page release

Run init_pages.py again for older projects to add missing files without overwriting worksheets. Complete the [release template](../templates/pages/release.json) per page. Record current full SHA-256 values for the narrative, research and direction handoffs. Add every adopted specialist output and independent visual-system file to dependencies. Keep the numbered handoffs, editorial plan, Spec, lock and worksheets current. If something changes, identify consuming pages, re-evaluate their decisions and proofs, then rerun prepare and record the new aggregate version. Reuse unchanged evidence only after confirming it is unaffected.

Use checks.content, composition, typography_color and asset_fit for observable criteria tied to 05 and 06. Include exact copy and evidence, reading path, focus, type roles, contrast, placement, authenticity and crop. Use English units and numeric weights in the typography table, e.g. 28px 600 and #152032 / #FFFFFF. Escape literal table pipes with a backslash. Give a concrete explanation for inapplicable fields.

List shared communication jobs and distinct design risks as stable strings in risks. Repeat a shared risk ID on every relevant page. Each G2 page row lists the subset tested in risks and a specific observation. The accepted prototypes together must cover their union. A single prototype can cover multiple jobs. Each svg.pages row needs slide_id and checks with the same four keys recording what was actually observed against the worksheet. Return discrepancies to the owning stage before accepting.

Use an empty assets array with image_free_reason for pages without files. Otherwise match 06 Assets exactly. Record one entry per file. Required files must appear in the prototype for that page and its production SVG. Optional files may be omitted. Source files are parents for processing only. Each approved reference lead must be a required file on a consuming page. List icons by real project path including the .svg extension.

```json
{
  "path": "images/product.png",
  "sha256": "<file digest>",
  "usage": "required",
  "purpose": "Show the control panel in operation",
  "provenance": "Client photo 17, image_sources.json",
  "rights": "Client cleared for this presentation",
  "status": "pass",
  "inspection": "All controls legible at projection size",
  "crop_px": [40, 0, 1320, 720],
  "display_px": [960, 540],
  "crop": "All controls visible with text outside the panel",
  "detail": "Labels sharp with no compression halos",
  "color": "Neutral shadows match the preceding page",
  "authenticity": "Client-supplied original photograph"
}
```

The first six fields through rights apply to source files. SVGs additionally require status and inspection. For raster assets record the full example, using left, top, right, bottom pixels of the actual file and target width, height in pixels. Replace inadequate material or document a justified actual-size resolution_exception. Pixel enlargement alone does not improve detail. Keep evidence of the original. Record lead function, subject, perspective, light and fallback in handoff 06. Check variation, brand continuity and repeated layouts across the deck at G3.
