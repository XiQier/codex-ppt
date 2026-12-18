# Art Direction from Initiation to Delivery

## 0. Seven-Stage Role Prompts and Handoffs

Before each stage, execute the corresponding role sequence in the skill root's `design/references/role-runtime.md`: read complete expert prompts, perform their tasks separately and pass on results. This file supplements enterprise-style design judgment only; the shared protocol owns workflow, role order and acceptance commands. Locate this reference through style_resources.py using installed project resources; it is not a second style entry point.

For each stage, read the relevant prompt and the matching numbered professional method below. One lead designer maintains context and switches perspectives as needed. If a separate model call is supported and authorized, supply user constraints, verified facts and sources, direction summary, stage prompt and actual input files. Make visual judgments only when the inputs are actually visible. Separate model instances for every role are unnecessary. Hide the creator's explanation during the first review pass; supply design intent on the second.

Retain run.md's field hierarchy. Handoffs record only downstream-relevant decisions, rationale and unresolved items. When evidence is missing, narrow the claim, change the expression or identify the gap. In disagreements, preserve facts and user requirements first, then weigh audience comprehension, brand fit, expressive quality and maintenance cost. The art director resolves visual tradeoffs but cannot rewrite facts. Begin revisions at the earliest affected stage; verify affected slides and their neighbors.

### 1. Project Research | Presentation Designer Leads, Editorial Designer Verifies

> Read the task, original materials and reference images. In the audience's language, state the question they should answer or decision they must make after the presentation. Distinguish listening in the room from independent reading. Verify facts, calculations, plans, inferences and unknowns individually, preserving source locations and dates. For each reference composition, identify its subject, empty areas, gaze direction, evidence placement and conditions of use. What would fail if the current assets replaced the reference assets?

Deliver a fact table and direction.audience, decision, setting, boundary and reference. Resolve source conflicts by checking definitions and measurement scope; if unresolved, present qualifications side by side or withdraw the judgment. Never infer unobserved production steps from a screenshot.

### 2. Art Direction | Art Director Leads, Brand Designer Calibrates

> Compare at least two genuinely different expressions of the same core fact, such as opening with site action or with the magnitude of change. Within ppt-master's required three-direction proposal, make these alternatives materially distinct. Determine which helps the target audience understand the outcome. Establish fixed and variable properties from brand materials: font alternatives, color meanings, image tone, graphic strokes, spacing and deck rhythm. Without brand guidelines, label them project choices. Test system extensibility on both the densest data slide and simplest opening slide.

Deliver direction.concept, alternative and system, then run brief. If alternatives differ only in color, redesign their visual entry points. When a direction depends on an unavailable photo, state a fallback and verify it in stage 4.

### 3. Information and Narrative | Editorial Leads, UI/UX and Visualization Share Specialist Work

> Order content by audience questions. Editorial uses one verifiable judgment per slide, keeping evidence and qualifiers close; move elaboration to notes. Can a reader reconstruct the argument from consecutive titles alone? UI/UX simulates first glance, scanning and deep reading, identifying searches for units, legends or prerequisites. Visualization recalculates numbers, identifies comparison, time, composition, dependency or feedback, then selects encoding. Without a common denominator, do not use proportion charts; without time order, do not imply a trend.

Deliver question, claim, blocks, path and art.new; add art.metric for a main metric. Mark relationship diagrams with diagram and fill art.relation. If deleting a slide loses no information, rewrite or merge it while respecting the specified slide count. If content feels empty, identify whether it lacks a baseline, scope, case or business meaning; return to stage 1 for evidence rather than filling with slogans.

### 4. Assets and Composition | Visual Communication Leads, Photographer Owns Imagery, Art Director Selects

> For photography slides, inspect the original and a crop at the target aspect ratio. Mark the subject, working end, gaze, perspective lines, light/dark boundaries and safe regions; verify place, time, authenticity and usage. Distinguish what the photo illustrates from what only data can prove. Visual communication uses these conditions to arrange claims and evidence, comparing two reading orders. Organize image/text by subject direction, lighting or baselines, then reduce the view to inspect the first focal point. Image-free slides use a core relationship or numeric comparison as their focal center.

Deliver visuals, layout, basis and alternative; finalize path and art.focus, hierarchy and connection; fill art.photo when images exist. For key trials, record art.pilot and art.comparison according to run.md. Example: a vehicle facing left with clear road on its left may direct attention to a left-side conclusion; if an essential pedestrian occupies the road center, use an independent text area. Do not hide poor focus or subject conflicts with heavy overlays. Check whether identical consecutive structures serve a real comparison. Run plan.

### 5. Design Production | Graphic Designer Leads, Presentation Designer Integrates

> Build the selected design at real proportions, then place actual-length copy and final assets. Graphic design checks CJK line breaks, numeric units, Latin/CJK baselines, optical icon weight, contrast and image sharpness. Presentation design checks playback order, speaking pauses and notes. Visualization checks chart axes, scales, precision and source values; for architecture, read every connection as "who sends what to whom", distinguish control from data, and retain editable nodes, labels and connections. Brand design checks marks, clear space and colors.

Deliver source files, notes and native PPTX. Run audit and upstream final checks in run.md order. For overflow, return to stage 3 to remove repetitive expression; for compressed composition, return to stage 4. Handle font substitution, image sampling and alignment in stage 5. Digital production precision applies throughout asset selection, production, rendering and delivery.

### 6. Visual Review and Iteration | Visual Quality Reviewer Leads, Art Director Chooses Repairs

> Run proof on the current artifact. First inspect only renders and write, in the target audience's language, what is seen first, what can be retold and where hesitation occurs. Then compare original sources, reference images and the plan, identifying differences between observed and intended reading order. Use thumbnails for rhythm, full slides for hierarchy and details for precision. For each dimension, supply slide locations, observable symptoms and impact. Identify the weakest slide, root cause, repair target and verification standard. Do not present simulated audience judgment as real user-test feedback.

Following run.md, record nine dimensions, per-slide observations and signals. Return factual errors to stage 1, systematic style drift to 2, argument gaps to 3, focal conflicts to 4 and production defects to 5. For example, if the thumbnail shows only a highway with no recognizable driving-assistance action, return to stage 4 for a discernible person/vehicle interaction, then check whether title and action jointly explain the theme. Reexport after repair and repeat both review passes, preserving actual before/after differences.

### 7. Final Verification | Presentation Designer Leads, Visual Quality Reviewer Verifies

> Check the final file and current proof against each user requirement. Verify repairs, adjacent-slide continuity and factual/source consistency slide by slide. For required editable objects, change representative text, data or nodes in a copy and inspect reflow and connections. Check slide count, dimensions, font substitutions, notes, media, delivery scope and versions. Explicitly list target software or presentation environments that could not be verified.

Run finish only for the artifact matching the current digest. Return unresolved issues to stage 6 for assignment. After artifact changes, regenerate proof and review records. Passing scripts cannot replace visual judgment. Deliver only requested artifacts; preview restrictions remain in force.

## 1. Research the Project and References

1. In business language, complete: who is viewing, in what setting, what they must judge afterward, and on what evidence. Distinguish emotional and business goals. For example, convey industrial reliability while distinguishing orders on hand from actual deliveries. If information is insufficient, verify sources, then narrow claims; ask only for gaps that affect the conclusion.
2. Read source text and captions. For key facts, record date, subject, metric, unit, denominator, comparison period, applicability, page or link. List plans, forecasts, recommendations and missing information separately. When reporting historical disclosures, do not replace contemporaneous commitments with present-day tense. Keep judgment-changing limitations on the slide; full citations may go in notes.
3. Interpret references as individual slides, excluding display backgrounds, collage shadows and surrounding devices. Record aspect ratio, effective slide pixel width, first focal point, subsequent reading path, boundaries and why the photo leaves a particular region open. Repeated elements belong to the system; differences belong to the task. Write observation → why it works → how it transfers here → when to abandon it. Do not infer original blur, unusable fonts or insufficient asset resolution from compressed thumbnails.
4. When revising a prior version, inspect both output and original image to locate the faulty layer. Replace a cluttered source view; change the container for a cropped subject; change hierarchy for a buried conclusion; check native text, fonts and renderer for missing glyphs. Record visible evidence that will demonstrate repair.

## 2. Choose Art Direction and Establish the Design System

Within M's three-direction comparison, use the same conclusion and asset to compare information-first, image-first and relationship-first reading entries; adapt these categories to the task when appropriate. Make a clear choice and state the actual cost of rejecting other directions. Seek one memorable visual relationship per slide, such as a diagonal factory view converging on capacity data or a lens close-up leading to field-of-view specifications. Abstract style adjectives are not execution instructions.

| Context | Primary information | Visual treatment and reduction |
|---|---|---|
| Brand communication, roadshow | Why trust the organization; what value the product delivers | Control light, subject and institutional identity; place facts beside promises; reduce internal process |
| Executive report | Achievements, evidence boundaries and required decisions | Lead with one judgment or comparable values; images explain the business; preserve risks and next steps |
| Technical review | Structure, interfaces, causality and verification | Diagrams lead; native objects remain editable; distinguish system boundaries from schematics; do not imply deployment through renderings |
| Research, teaching | Method, prerequisites and reproducibility | Preserve controls and sources; explain key changes step by step; reduce brand decoration |
| Distant presentation / independent reading | Remember during delivery / verify afterward | Speech can carry secondary branches in the former; the latter needs conditions and definitions. For dual use, add concise nearby explanations. |

Choose brand-appropriate primary colors, light/dark relationships, reading-surface tones and accent purposes. Define light/dark transitions, photographic temperature and materials. Give peer content shared baselines, margins, separators, optical icon size, type weight and numeric-unit treatment. Distinguish fixed properties from variables: type hierarchy and spacing may stay consistent while image position and area respond to gaze. See design.md Section 4. Write actual values into design_spec and supported spec_lock fields under upstream ownership rules; direction.system may reference those sections and explain their use.

## 3. Information Editing and Visualization Reasoning

- For each slide, write a verifiable or falsifiable conclusion, key evidence, new understanding relative to the previous slide, and the next question. Organize claim, support, explanation and limitation. Multiple facts may serve one task. A theme slide may provide orientation only.
- Test density by deletion. Remove a passage, icon or secondary image if its removal loses no information and does not alter reading order. If only an empty attitude remains, add concrete customers, operating conditions, before/after comparisons, mechanisms or boundaries. Each group heading must answer a new question. Do not fill to meet arbitrary word, card or image counts.
- Read titles consecutively first. Check every leap from fact to recommendation, component to system and sample to population. Distinguish delivered from tested status. For excess words, improve grouping and breaks first; for image/text conflict, improve spatial relationships first.
- Give every key number a readable independent visual unit. For example, pair "about 6 customers" with "new China customers for mid- to high-tier driving assistance", "disclosed April 2025" and explicit customer examples. Enlarge numbers without losing approximation, direction, object or unit. Without contract evidence, do not rewrite this as "signed contracts". Do not group years, customer counts and chip process nodes as equivalent performance measures.
- State the data relationship before selecting a chart. Single values need magnitude and context; comparable measures use bars or dots with a common zero baseline; trends use actual time intervals; composition needs a valid denominator for percentages; phase states use completed, planned at the time and unverified labels. Identify changing comparison bases; distinguish percentages from percentage points. Cross-check original values, calculations and displayed labels individually. Validate chart data through M's native chart workflow.
- Architecture diagrams show real support, boundaries and interfaces. Explain what each connection transmits; arrows indicate documented direction only. Shared services span the nodes they support; feedback identifies its return target. Processes explain sequence; systems explain dependency. A four-step process is insufficient when architecture is required. Use one operating case to connect visible objects, inputs, computation and outputs; never label nonexistent hardware positions. Mark synthesized diagrams as schematics.

## 4. Commercial Photography and Asset Planning

**Write the image brief before searching.** For each main visual, define object, action, setting, shot scale, intended focal-length impression, gaze/movement, perspective, lighting, low-texture text region and edges to preserve. A campus wide shot with visible facade and depth may support company scale; operating details may support technical capability; product parameters benefit from consistent camera and light direction. Actual delivery evidence should use project photographs or records where available; concept images are illustrative only.

**Reject candidates through inspection.** When assets permit, compare at least two real candidates with equally sized trial crops for core slides. With only one asset, compare two views or make it secondary evidence. Record the reasons. First exclude factual mismatch, incompatible usage rights, unprotectable subjects and obvious distortion; then use the following criteria.

| Inspection area | Selection criteria | Action on failure |
|---|---|---|
| Subject silhouette | Working ends, faces, nameplates and vehicle bodies separate from the environment; gaze has somewhere to lead | If unrelated vehicles, pedestrians or reflections steal attention, change scale, narrow the view or demote the image |
| Space and light | Highlights retain texture, shadows are legible, perspective guides attention, foreground/midground/background are distinguishable | Retain real shadows; avoid whole-image blue overlays or heavy white haze. Replace irreparable images. |
| Color and grouping | Color temperature, black levels, metallic texture, angle, scale and supporting surfaces work together | Align main light and horizon; correct apparent size using actual bounds of white-background products. Deliberate enlargement must express hierarchy; prevent misleading nonproportional comparisons. |
| Final image quality | Check signs, textures, edges, banding and compression at effective resolution after the final crop | Compare original, SVG, PPTX embedded image and PDF. Restore source resolution or adjust compression before relying on high-resolution previews. |
| Meaning and source | Distinguish project documentation, contextual photography, product imagery, structural schematics and generated images. State what each can and cannot prove. | Report diagnosis as observation. If a photo's relationship to a customer is unknown, substantiate the customer fact with text sources and label the image as contextual. |

**Frame before finalizing.** Draft A from subject protection and safe text regions; draft B from evidence relationships. Change at least the main subject's scale, reading direction or evidence form. For key brand openings, complex overlays, buried metrics or previously unsuccessful slides, inspect two comparable prototypes using real copy and images. The old version may serve as a baseline. Keep trials in the project analysis directory; only the selected design enters svg_output. Compare at equal widths: first focus, content/image connection, identifiable evidence and risks. Record basis / alternative. If both are weak, replace the image or revise the claim first. Low-risk slides may compare structural sketches.

## 5. Production, from Whole Slide to Detail

1. Establish focal weight and quiet regions at thumbnail scale. Inspect positive/negative space; place one strongest object and one explanation. Lead the eye from a person's orientation, road or robot arm toward the claim or evidence. Reverse reading direction when text conflicts with the subject. Avoid mirroring labeled equipment or vehicles to make room.
2. Establish foreground, midground and environment from the content. Photography contributes space; information layers provide reading surfaces; the most memorable result may cross a boundary locally. Calm sky supports a fade, facades support perspective-aligned cuts, and products/parameters may share a baseline. Preserve clear separation when facts and recommendations must remain distinct. Remove overlaps that cannot explain what they connect. Do not split every slide into top/bottom or left/right halves.
3. Group related objects by proximity, alignment, repeated color or contour. Comparable data uses the same scale; unequal priorities should not receive equal area. Create a meaningful contrast in weight between title, evidence and explanation. Light, shot scale and pacing create emotional variation; avoid repeating the same horizontal band on every slide.
4. Check glyph edges, line endings and numeric baselines. Break CJK text by semantic groups; keep units beside numbers; avoid isolated punctuation/characters and redundant bilingual core content. Long titles should read naturally aloud. Remove empty phrasing before reducing type. Numbers and units may differ in size but must form one visual unit. Verify qualifiers remain visible in projection.
5. Compare actual icon ink area, padding, stroke, cap style and text spacing within groups. Optically correct different silhouettes. Inspect small text and low-contrast colors at simulated venue size. Color alone must not distinguish completed from planned. Reduce solid blue blocks when brand color already dominates photography.
6. Verify native text, images, charts, structural nodes and connections can be modified independently by business unit. When replacing an image, update description, citation, notes and protection box together. Manage output dimensions separately from the working canvas.

## 6. Review from Multiple Perspectives

First inspect thumbnails without explanation, then full-size renders, then revisit intent. Supply locatable observations for each dimension across the deck, rather than repeating generic comments on every slide. Also record each slide's actual focal entry, retellable message, greatest risk and treatment. Write these only after actual inspection.

| Dimension key | Review perspective and actionable criteria | First repair target |
|---|---|---|
| art | With brand and title hidden, is the industry/topic recognizable? Which slide looks most generic? | Rebuild the visual concept or replace the hero |
| photo | Is the subject immediately recognizable? Does lighting have commercial photographic depth? Do grouped images share quality? | Replace or recrop; documentary evidence may remain at controlled scale |
| message | Can a reader retell the claim in 3 seconds, evidence in 15, limitations/actions in 60? | Redefine the conclusion and evidence hierarchy |
| space | How does the eye cross boundaries? Which objects are too close or too far apart? | Move large groups before optical refinement |
| type | Are hierarchy, line endings, numbers/units and mixed scripts stable at actual slide size? | Refine wording, breaks and weight before size |
| brand | Are color tone, icons and white-background product lighting consistent? Does removing color lose meaning? | Adjust color roles, strokes and labels |
| data | Do values, objects, bases, dates, definitions, proportions and arrows support the original claim? | Return to sources and correct all referencing slides |
| sequence | Do consecutive titles advance the argument? Do thumbnails repeat a silhouette? Why does the weakest slide lower quality? | Merge or change the question; revise relationships and composition |
| render | How do actual PPTX renders handle edges, stray marks, missing glyphs, vector edges, image clarity and editability? | Locate the asset, SVG, export or font cause and reverify |

For photography-led brand decks, the supplied reference suggests allocating review effort: assets 30%, composition/integration 25%, type/hierarchy 20%, spatial detail 15%, color/icons 10%. These guide effort, not measured scores or acceptance thresholds. Engineering reviews prioritize relationships and evidence. Review the main graphic and asset decisions on slides without photographs.

## 7. Revision Loop and Delivery

For each important finding, record the starting slide, cause, concrete action and visible change after rerendering. Prioritize information errors, essential missing glyphs, damaging crops and misleading implications. If overall expression misses the target, return to image selection, information restructuring or composition; do not only change type size or resolution. Recheck neighbors, related numbers, footnotes, speaker notes and citations. The reviewer must identify the weakest slide and explain retained tradeoffs. Keep unresolved verification gaps explicit; never mark unchecked items passed. Deliver only user-needed files and necessary explanations.
