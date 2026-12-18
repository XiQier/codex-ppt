# Reference Fidelity and Image-First Policy

Use this reference when the user supplies a visual reference, requests a product or brand introduction, or the selected direction depends on photography, product imagery, facility imagery, or a photo-led commercial composition.

## 1. Classify the Reference Before Designing

Record whether the reference is primarily:

- **Image-led commercial**: photography or product imagery carries the main visual subject, while diagrams and icons support it.
- **Illustration-led**: generated or authored illustration carries the main subject.
- **Diagram-led**: relationships and structure are the main subject and images are optional evidence.
- **Layout-only**: the reference supplies spacing or hierarchy, not a required visual medium.

For product, company, facility, manufacturing, hardware, or brand introductions, an image-led reference is presumed binding for the lead-visual medium unless the user explicitly approves a diagram-led alternative.

## 2. Acquisition Order for Image-Led Work

Use this order for every required lead visual:

1. Official product, brand, facility, solution, or documentation imagery.
2. User-supplied imagery or an approved local asset.
3. AI-generated illustration or scene, clearly recorded as conceptual and never presented as an authentic product photograph.
4. Pause and ask the user for an asset or explicit approval to change the medium.

Do not silently replace a required image with a vector shape, icon, empty panel, or generic diagram after an official-image search fails. A diagram may explain a relationship, but it cannot replace the lead subject of a photo-led reference without a recorded decision and renewed confirmation.

## 3. AI Illustration Boundaries

AI illustration is an allowed fallback when official or user imagery cannot be acquired. The prompt must describe the subject, scene, lighting, focal zone, quiet text zone, crop, and slide role. It must exclude invented logos, fake product labels, readable model numbers, and unverified trademarks. It must state that the result is a conceptual illustration when it depicts a real product family without an exact supplied asset. Titles, claims, data, and source notes remain native SVG text.

An AI illustration may express product context, hardware form, facility scale, or a deployment scene. It must not be presented as an official Huawei product photograph or as proof of a specific model's appearance.

## 4. Required Gate Evidence

Follow [gate timing](../workflows/stages/design-quality-gates.md#default-decision-evidence) for planning and actual inspection. Retain the plan field when adding the following actual evidence in `validation/design-gates.json`:

```json
{
  "reference_fidelity": {
    "required": true,
    "status": "pass",
    "reference_type": "image-led commercial",
    "lead_visual_medium": "official-image | user-image | ai-illustration",
    "asset_files": [],
    "review": {"path": "analysis/reference-fidelity-review.md", "sha256": "..."},
    "observation": "The lead visual carries the subject at presentation size and preserves the reference's image/text relationship."
  }
}
```

`lead_visual_medium: vector-only` is not acceptable when `required` is true. `placeholder` is exploratory evidence only and cannot satisfy export or delivery. A changed asset medium invalidates the affected G1, G2, and G3 decisions.

## 5. Review Questions

The reviewer must compare the rendered deck with the reference and answer:

- Does the same visual medium carry the main subject?
- Does the image perform an explanatory or brand-recognition job rather than decorate the page?
- Is the image/text relationship preserved, including quiet zones, overlap, scale, and visual depth?
- Does the deck still look like a product or brand introduction instead of a technical diagram briefing?
- If AI imagery is used, is the conceptual status visible in the source or speaker notes without weakening the main message?
