"""Check the recorded evidence for the Generate PPTX design gates."""

import argparse
from project_management.page_plan import OUTLINE, ROLES, global_only, outline_text, read_plan, split_plan
import hashlib
import json
import math
import re
import xml.etree.ElementTree as ET
from urllib.parse import unquote
from pathlib import Path

from PIL import Image


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def project_file(project, relative):
    path = (project / relative).resolve()
    if not path.is_relative_to(project) or not path.is_file():
        raise ValueError(f"Missing or non-project evidence file: {relative}")
    return path


def current(project, item):
    path = project_file(project, item["path"])
    if digest(path) != item["sha256"]:
        raise ValueError(f"Stale evidence: {item['path']}")
    return path


def rows(project, evidence, stem, expected=None):
    seen = set()
    renders = set()
    for row in evidence:
        source = current(project, row["source"])
        if source in seen or (stem and not source.is_relative_to(project / stem)):
            raise ValueError(f"Unexpected or duplicate reviewed source: {source}")
        seen.add(source)
        if row["status"] != "pass" or not row["observation"].strip():
            raise ValueError(f"Visual acceptance is incomplete: {source}")
        render = current(project, row["render"])
        if render in renders:
            raise ValueError(f"Duplicate render: {render}")
        renders.add(render)
        with Image.open(render) as image:
            if image.format != "PNG":
                raise ValueError(f"Expected a PNG proof: {render}")
            extrema = image.convert("RGB").getextrema()
            if all(high - low < 3 for low, high in extrema):
                raise ValueError(f"Blank render: {render}")
    if not seen or (expected is not None and seen != expected):
        raise ValueError("Visual review does not cover the required source files")

    return renders


def svg_root(path):
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError as error:
        raise ValueError(f"Invalid SVG {path}: {error}") from error
    if root.tag.split("}")[-1] != "svg":
        raise ValueError(f"Expected SVG: {path}")
    return root


def meaningful(value):
    return (isinstance(value, str) and value.strip().lower() not in
            {"", "-", "?", "x", "ok", "todo", "tbd", "pending", "...", "placeholder", "\u5f85\u5b9a", "\u5f85\u8865\u5145"})


def render_inputs(project, source):
    assets = referenced_assets(project, source)
    return {"svg": digest(source), "assets": {
        path.relative_to(project).as_posix(): digest(path) for path in assets}}


def verify_render(project, row, canvas=None):
    source = current(project, row["source"])
    render = current(project, row["render"])
    stamp = json.loads(project_file(project, render.with_suffix(".render.json")).read_text(encoding="utf-8"))
    base = project / "analysis/prototypes"
    if not source.is_relative_to(base):
        base = project
    expected = render_inputs(base, source)
    if (any(stamp.get(k) != v for k, v in expected.items())
            or stamp.get("png") != digest(render) or not stamp.get("renderer")
            or not stamp.get("version") or not stamp.get("rendered_at")):
        raise ValueError(f"{source}: stale render, rerun visual_review.py")
    root = svg_root(source)
    box = [float(x) for x in root.get("viewBox", "").replace(",", " ").split()]
    if len(box) != 4 or not any(n.tag.split("}")[-1] in {
            "text", "image", "path", "use", "rect", "circle", "ellipse", "line",
            "polygon", "polyline"} for n in root.iter()):
        raise ValueError(f"{source}: empty SVG or missing viewBox")
    size = tuple(math.ceil(x) for x in box[2:])
    with Image.open(render) as image:
        if image.size != size or (canvas and size != canvas):
            raise ValueError(f"{source}: wrong preview or canvas dimensions")
    return size


def direction(project, receipt):
    confirmation = receipt["confirmation"]
    proof = json.loads(current(project, confirmation["evidence"]).read_text(encoding="utf-8-sig"))
    choice = receipt["g1"]["direction"]
    if confirmation["surface"] == "ui" and proof.get("direction_adjusted") is not False:
        raise ValueError("Confirm current UI settings or use fresh chat approval")
    if proof.get("selected_direction") != choice["id"] or proof.get("direction_adjusted"):
        raise ValueError("G1 needs the confirmed direction ID or fresh chat approval after adjustments")
    if confirmation["surface"] != "ui" and (
            confirmation["stage2"] != choice["id"] or proof.get("status") != "confirmed"):
        raise ValueError("Chat or delegation must confirm the selected ID")
    approval = json.loads(current(project, confirmation["approval"]).read_text(encoding="utf-8-sig"))
    if (approval["selected_direction"] != choice["id"]
            or approval["confirmation_sha256"] != digest(current(project, confirmation["evidence"]))
            or approval["svg_sha256"] != choice["source"]["sha256"]
            or approval["png_sha256"] != choice["render"]["sha256"]
            or not meaningful(approval["user_evidence"])):
        raise ValueError("Approved sample version does not match the final decision")
    candidates = receipt["g1"]["candidates"]
    if len(candidates) != 3 or len({c["id"] for c in candidates}) != 3 or len({
            c["render"]["sha256"] for c in candidates}) != 3:
        raise ValueError("G1 needs three distinct art direction studies")
    if choice["id"] not in {c["id"] for c in candidates}:
        raise ValueError("G1 selection is outside the reviewed candidates")
    canvas = None
    for item in candidates:
        path = current(project, item["source"])
        if (path.parent.parent != project / "analysis/design/04"
                or not re.fullmatch(r"r[0-9]+", path.parent.name)
                or path.suffix != ".svg" or path.stem != item["id"]
                or current(project, item["render"]) != path.with_suffix(".png")
                or referenced_assets(project, path)):
            raise ValueError(f"Invalid self-contained direction sample: {path}")
        if item["id"] == choice["id"] and (item["source"] != choice["source"]
                                           or item["render"] != choice["render"]):
            raise ValueError("Selected sample differs from candidate")
        canvas = verify_render(project, item, canvas)
    rows(project, [dict(c, status="pass") for c in candidates], "analysis/design/04")
    if (not meaningful(choice["decision"]) or not meaningful(choice["observation"])
            or choice["confirmation_sha256"] != confirmation["evidence"]["sha256"]):
        raise ValueError("G1 needs the approved candidate, matching preview and confirmation")
    return current(project, choice["source"]), canvas


def worksheet(path, page, direction_hash):
    text = path.read_text(encoding="utf-8-sig")
    lines = text.splitlines()
    header = text.split("## ", 1)[0].splitlines()
    if (not text.startswith(f"# {page} - ")
            or [line for line in header if line.startswith("Status:")] != ["Status: ready"]
            or [line for line in header if line.startswith("Direction:")] != [f"Direction: {direction_hash}"]):
        raise ValueError(f"{page}: incomplete or outdated worksheet {path.name}")
    template = Path(__file__).resolve().parents[1] / "design/templates/pages" / path.name
    original = template.read_text(encoding="utf-8").splitlines()
    for heading in (line for line in original if line.startswith("## ")):
        if lines.count(heading) != 1:
            raise ValueError(f"{path}: expected one {heading}")
        body = []
        for line in lines[lines.index(heading) + 1:]:
            if line.startswith("## "):
                break
            if line.strip() and line not in original:
                body.append(line.strip())
        if not any(meaningful(cell) for line in body for cell in line.split("|")):
            raise ValueError(f"{path}: empty {heading}")
        columns = {"## Content": 4, "## Typography and color": 5}.get(heading)
        if columns:
            data = [[cell.strip() for cell in re.split(r"(?<!\\)\|", line.strip("|"))]
                    for line in body if line.startswith("|")]
            if not data or any(len(row) != columns or not all(meaningful(x) for x in row)
                               for row in data):
                raise ValueError(f"{path}: incomplete table for {heading}")
            if columns == 5:
                for role, family, style, colors, purpose in data:
                    size = re.search(r"(\d+(?:\.\d+)?)\s*(px|pt)\b", style)
                    if (not size or float(size[1]) <= 0
                            or not re.search(r"\b(?:[1-9]00|normal|regular|bold)\b", style, re.I)
                            or not re.fullmatch(r"#[\da-fA-F]{6}\s*/\s*#[\da-fA-F]{6}", colors)
                            or len(set(colors.upper().replace(" ", "").split("/"))) != 2):
                        raise ValueError(f"{page}: invalid size, weight or foreground/background for {role}")
    return lines


def page_release(project, path, assets, files):
    record = json.loads(path.read_text(encoding="utf-8-sig"))
    files.add(path)
    if visual_marker(project) in (2, 3):
        basis = record.get("composition_basis")
        for field in ("content", "observation", "decision"):
            if not isinstance(basis, dict) or not meaningful(basis.get(field)):
                raise ValueError(f"{path}: missing composition_basis.{field}")
    dependencies = {current(project, dep) for dep in record["dependencies"]}
    expected = {project / f"analysis/design/{stage:02d}/handoff.md" for stage in (2, 3, 4)}
    if not expected <= dependencies:
        raise ValueError(f"{path}: bind narrative, research and direction handoffs")
    files.update(dependencies)
    for key in ("content", "composition", "typography_color", "asset_fit"):
        if not meaningful(record["checks"].get(key)):
            raise ValueError(f"{path}: missing acceptance criterion for {key}")
    risks = record["risks"]
    if not isinstance(risks, list) or not risks or not all(meaningful(r) for r in risks):
        raise ValueError(f"{path}: identify at least the main communication job for G2")
    if not assets and not meaningful(record.get("image_free_reason")):
        raise ValueError(f"{path}: explain the asset-free treatment")
    roles = {}
    for item in record["assets"]:
        file = current(project, item)
        role = item["usage"]
        if role not in {"required", "optional", "source"} or file in roles:
            raise ValueError(f"{file}: invalid or duplicate asset role")
        roles[file] = role
        if not all(meaningful(item.get(k)) for k in ("purpose", "provenance", "rights")):
            raise ValueError(f"{file}: record purpose, provenance and usage conditions")
        if role == "source":
            continue
        if item.get("status") != "pass" or not meaningful(item.get("inspection")):
            raise ValueError(f"{file}: inspect actual asset at presentation size")
        if file.suffix.lower() == ".svg":
            svg_root(file)
            continue
        for key in ("crop", "detail", "color", "authenticity"):
            if not meaningful(item.get(key)):
                raise ValueError(f"{file}: missing {key} inspection")
        with Image.open(file) as image:
            image.load()
            w, h = image.size
        left, top, right, bottom = item["crop_px"]
        width, height = item["display_px"]
        if not (0 <= left < right <= w and 0 <= top < bottom <= h and width > 0 and height > 0):
            raise ValueError(f"{file}: invalid crop or display size")
        if (right-left < width or bottom-top < height) and not meaningful(item.get("resolution_exception")):
            raise ValueError(f"{file}: insufficient crop detail, record actual-size review or replace")
    if set(roles) != assets:
        raise ValueError(f"{path}: asset records must match Assets exactly")
    return {"allowed": {f for f in roles if roles[f] != "source"},
            "required": {f for f in roles if roles[f] == "required"}, "risks": set(risks)}


def validate_usage(page, used, plan):
    unexpected = used - plan["allowed"]
    missing = plan["required"] - used
    if unexpected or missing:
        raise ValueError(f"{page}: missing required {missing}, unexpected {unexpected}")


def page_inputs(project, receipt, sample):
    files = {sample, current(project, receipt["g1"]["direction"]["render"])}
    direction_hash = digest(sample)
    spec = project_file(project, "design_spec.md")
    lock = project_file(project, "spec_lock.md")
    files.update([spec, lock, project_file(project, "analysis/editorial.json")])
    for stage in range(1, 7):
        handoff = project_file(project, f"analysis/design/{stage:02d}/handoff.md")
        if not handoff.read_text(encoding="utf-8-sig").strip():
            raise ValueError(f"Empty handoff: {handoff}")
        files.add(handoff)
    if not lock.read_text(encoding="utf-8-sig").strip():
        raise ValueError("Empty execution lock")
    if split_plan(project):
        files.add(project_file(project, OUTLINE))
        global_only(spec.read_text(encoding="utf-8-sig"))
    ids = re.findall(r"^#{3,6}[ \t]+Slide[ \t]+([0-9]+)\b", read_plan(spec), re.M)
    if not ids or list(map(int, ids)) != list(range(1, len(ids) + 1)):
        raise ValueError("Expected a numbered Design Spec roster starting at Slide 01")
    assets = {}
    for number in range(1, len(ids) + 1):
        page = f"P{number:02d}"
        base = Path("analysis/design/pages") / page
        brief = project_file(project, base / "05-brief.md")
        design = project_file(project, base / "06-design.md")
        files.update([brief, design])
        worksheet(brief, page, direction_hash)
        lines = worksheet(design, page, direction_hash)
        if [line for line in lines if line.startswith("Brief:")] != [f"Brief: {digest(brief)}"]:
            raise ValueError(f"{page}: design does not match current brief")
        declarations = [line[8:] for line in lines if line.startswith("Assets: ")]
        if len(declarations) != 1:
            raise ValueError(f"{page}: declare Assets once")
        names = json.loads(declarations[0])
        if not isinstance(names, list) or not all(isinstance(name, str) and name for name in names):
            raise ValueError(f"{page}: expected an array of asset paths")
        assets[page] = {project_file(project, name) for name in names}
        if split_plan(project):
            roles = ROLES + (("commercial-photographer",) if any(name.startswith("images/") for name in names) else ())
            for role in roles:
                notes = [line.partition(":")[2].strip() for line in lines if line.startswith(role + ":")]
                if len(notes) != 1 or not meaningful(notes[0]):
                    raise ValueError(f"{page}: missing or duplicate post-asset decision for {role}")
        for asset in assets[page]:
            if asset.stat().st_size == 0 or asset.relative_to(project).parts[0] not in {"images", "icons"}:
                raise ValueError(f"{page}: invalid asset {asset}")
        files.update(assets[page])
        assets[page] = page_release(project, project_file(project, base / "release.json"),
                                    assets[page], files)
    fidelity = receipt.get("reference_fidelity") or {}
    if fidelity.get("required"):
        leads = {current(project, entry) for entry in fidelity["asset_files"]}
        if not leads <= set().union(*(a["required"] for a in assets.values())):
            raise ValueError("Each approved lead image must be required on a consuming slide")
    manifest = {str(path.relative_to(project).as_posix()): digest(path) for path in files}
    payload = json.dumps([receipt["g1"]["direction"], receipt["confirmation"], fidelity, manifest], sort_keys=True)
    return hashlib.sha256(payload.encode()).hexdigest(), assets


def referenced_assets(project, source):
    paths = set()
    for node in svg_root(source).iter():
        icon = node.get("data-icon")
        if icon:
            paths.add(project_file(project, f"icons/{icon}.svg"))
        if node.tag.split("}")[-1] in {"image", "use", "feImage"}:
            href = node.get("href") or node.get("{http://www.w3.org/1999/xlink}href")
            if href and not href.startswith(("#", "data:")):
                paths.add(project_file(project, source.parent / unquote(href.split("#")[0])))
    return paths


def check_reference_fidelity(project, receipt):
    fidelity = receipt.get("reference_fidelity")
    if not fidelity or not fidelity.get("required"):
        return
    if fidelity.get("status") != "pass":
        raise ValueError(f"reference fidelity is {fidelity.get('status', 'missing')}")
    medium = fidelity.get("lead_visual_medium")
    if medium not in {"official-image", "user-image", "ai-illustration"}:
        raise ValueError("image-led work cannot use vector-only or placeholder lead visuals")
    if not fidelity.get("observation", "").strip():
        raise ValueError("reference fidelity needs a concrete observation")
    current(project, fidelity["review"])
    assets = fidelity.get("asset_files") or []
    if not assets:
        raise ValueError("reference fidelity requires at least one reviewed lead asset")
    for item in assets:
        current(project, item)


VISUAL_FIELDS = {
    "g1": ("benchmark", "core_trial", "tradeoff"),
    "g2": ("first_read", "proof_fit", "alternative"),
    "svg": ("sequence", "weakest_point"),
    "pptx": ("audience_result", "fidelity"),
}


def visual_marker(project):
    marker = project / "validation/visual-review.version"
    if not marker.exists():
        return None
    value = marker.read_text(encoding="utf-8").strip()
    if value not in {"1", "2", "3"}:
        raise ValueError("Unsupported visual review marker")
    return int(value)


def check_visual_reviews(project, receipt, phase):
    """Check observation coverage, leaving visual judgment to the reviewer."""
    marker = visual_marker(project)
    if marker is None and "visual_review_version" not in receipt:
        return  # Pre-contract project.
    version = receipt.get("visual_review_version", marker)
    if type(version) is not int or version != (marker or 1):
        raise ValueError("Unsupported visual_review_version")
    if version == 3:
        if not receipt["g1"].get("outline_file") or current(project, receipt["g1"]["outline_file"]) != project / OUTLINE:
            raise ValueError("G1 requires analysis/design/02/outline.md")
        outline_text(project)
    last = {"plan": "g1", "prepare": "g1", "production": "g2",
            "export": "svg", "delivery": "pptx"}[phase]
    for stage, fields in VISUAL_FIELDS.items():
        review = receipt[stage].get("visual_review")
        if stage == "g1" and version in (2, 3):
            fields += ("outline", "reference_learning", "deck_tone")
        for field in fields:
            if not isinstance(review, dict) or not meaningful(review.get(field)):
                raise ValueError(f"{stage}.visual_review.{field}: supply an observed design judgment")
        if stage == last:
            break


def check(project, phase, quick=False, svg_files=(), deck=None):
    project = project.resolve()
    receipt = json.loads(project_file(project, "validation/design-gates.json").read_text(encoding="utf-8"))
    if receipt["profile"] != ("quick" if quick else "default"):
        raise ValueError("The design receipt does not match the active profile")
    if not quick:
        if receipt.get("reviewer", {}).get("mode") not in {"independent-agent", "human"} or not meaningful(
                receipt["reviewer"].get("access")):
            raise ValueError("Arrange an accessible independent reviewer before production")
    if phase != "plan":
        check_reference_fidelity(project, receipt)
    elif (receipt.get("reference_fidelity") or {}).get("required"):
        if not receipt["reference_fidelity"].get("plan", "").strip():
            raise ValueError("G1 requires lead asset intent, allowed sources and fallback")
    if not quick:
        confirmation = receipt["confirmation"]
        record = current(project, confirmation["evidence"])
        if confirmation["surface"] == "ui":
            if record != project / "confirm_ui/result.json":
                raise ValueError("Use the server's final confirmation result")
            result = json.loads(record.read_text(encoding="utf-8"))
            selection = json.loads(project_file(project, "confirm_ui/template_selection.json").read_text(encoding="utf-8"))
            if (result.get("stage"), result.get("status")) != ("final", "confirmed") or (
                not selection.get("selection_sha256")
                or result.get("selection_sha256") != selection["selection_sha256"]
            ):
                raise ValueError("Both UI confirmation stages must be current")
        elif confirmation["surface"] not in {"chat", "delegated"} or not all(
            confirmation[key].strip() for key in ("stage1", "stage2", "user_evidence")
        ):
            raise ValueError("Record both decisions and the explicit chat confirmation or delegation")
        sample, canvas = direction(project, receipt)
        if type(receipt["reference_fidelity"]["required"]) is not bool:
            raise ValueError("Set reference_fidelity.required explicitly")
    for gate in ("g1",) if phase in {"plan", "prepare"} else ("g1", "g2"):
        entry = receipt[gate]
        if entry["status"] != "pass":
            raise ValueError(f"{gate.upper()} is {entry['status']}")
        current(project, entry["review"])
    if not quick:
        check_visual_reviews(project, receipt, phase)
    if phase == "plan":
        return
    if not quick:
        version, assets = page_inputs(project, receipt, sample)
        if phase == "prepare":
            print(f"design_sha256={version}")
            return
        if receipt["g2"]["design_sha256"] != version:
            raise ValueError("Design inputs changed since G2. Review affected pages again.")
    rows(project, receipt["g2"]["pages"], "analysis/prototypes/svg_output")
    if not quick:
        covered = set()
        for row in receipt["g2"]["pages"]:
            page = row["slide_id"]
            if page not in assets:
                raise ValueError(f"Unknown prototype slide: {page}")
            verify_render(project, row, canvas)
            if not meaningful(row["observation"]):
                raise ValueError(f"{page}: missing prototype observation")
            if not isinstance(row["risks"], list):
                raise ValueError(f"{page}: expected a list of planned risks")
            tested = set(row["risks"])
            if not tested or not tested <= assets[page]["risks"]:
                raise ValueError(f"{page}: prototype must test planned risks")
            covered.update(tested)
            used = set()
            for path in referenced_assets(project, current(project, row["source"])):
                base = project / "analysis/prototypes"
                canonical = project / path.relative_to(base) if path.is_relative_to(base) else path
                used.add(canonical)
                if canonical not in assets[page]["allowed"] or digest(path) != digest(canonical):
                    raise ValueError(f"{page}: prototype asset differs from page design: {path}")
            validate_usage(page, used, assets[page])
        missing = set().union(*(a["risks"] for a in assets.values())) - covered
        if missing:
            raise ValueError(f"G2 missing prototype risks: {sorted(missing)}")
    if phase == "production":
        return
    g3 = receipt["svg"]
    if g3["status"] != "pass":
        raise ValueError(f"G3 SVG is {g3['status']}")
    current(project, g3["review"])
    inputs = {current(project, item) for item in g3["inputs"]}
    if not quick and not {project / "design_spec.md", project / "spec_lock.md"} <= inputs:
        raise ValueError("G3 must bind the current Design Spec and lock")
    expected = {path.resolve() for path in svg_files}
    if not quick and (len(expected) != len(assets) or g3["design_sha256"] != version):
        raise ValueError("G3 roster or design version differs from G2")
    from slide_roster import sort_slide_paths
    ordered = sort_slide_paths(expected)
    if not quick:
        roster = {f"P{n:02d}": path for n, path in enumerate(ordered, 1)}
        for row in g3["pages"]:
            verify_render(project, row, canvas)
            if current(project, row["source"]) != roster.get(row["slide_id"]):
                raise ValueError("G3 slide ID does not match the production roster")
            for key in ("content", "typography_color", "composition", "asset_fit"):
                if not meaningful(row["checks"].get(key)):
                    raise ValueError(f"G3 missing worksheet comparison: {key}")
    for number, source in enumerate(ordered, 1):
        used = referenced_assets(project, source)
        page = f"P{number:02d}"
        if not quick:
            validate_usage(page, used, assets[page])
        if not used <= inputs:
            raise ValueError(f"{source.name}: missing G3 asset evidence {used - inputs}")
    svg_renders = rows(project, g3["pages"], "svg_output", expected)
    if phase == "delivery":
        final = receipt["pptx"]
        if final["status"] != "pass" or current(project, final["deck"]) != deck.resolve():
            raise ValueError("G3 PPTX proof does not approve this delivery file")
        current(project, final["review"])
        if svg_renders & rows(project, final["pages"], "svg_output", expected):
            raise ValueError("PPTX proof must use separate renders from the delivered deck")
        if not quick:
            proof = json.loads(project_file(project, "validation/editorial/proof.json").read_text(encoding="utf-8"))
            if Path(proof["deck"]).resolve() != deck.resolve() or proof["deck_sha256"] != digest(deck):
                raise ValueError("Editorial proof belongs to a different delivery version")
            by_source = {current(project, row["source"]): current(project, row["render"]) for row in final["pages"]}
            for number, source in enumerate(ordered, 1):
                render = by_source[source]
                name = f"p{number:02d}.png"
                if render != project / "validation/editorial" / name or digest(render) != proof["png"][name]:
                    raise ValueError(f"Wrong PPTX proof for {source.name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("plan", "prepare", "production", "export", "delivery"))
    parser.add_argument("project", type=Path)
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--deck", type=Path)
    args = parser.parse_args()
    if args.quick and args.phase == "prepare":
        parser.error("prepare is for Default only")
    if args.phase == "delivery" and args.deck is None:
        parser.error("delivery requires --deck")
    from slide_roster import discover_slide_svgs
    try:
        slides = discover_slide_svgs(args.project / "svg_output") if args.phase in {"export", "delivery"} else ()
        check(args.project, args.phase, args.quick, slides, args.deck)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        parser.exit(1, f"Design gate blocked: {exc}\n")
    print(f"Design gate evidence verified: {args.phase}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
