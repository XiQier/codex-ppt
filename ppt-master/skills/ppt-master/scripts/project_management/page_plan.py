"""Read split Default plans as a transient schema-compatible document."""

import re
from pathlib import Path

OUTLINE = Path("analysis/design/02/outline.md")
ROLES = ("visual-communication", "information-visualizer", "ui-ux-systems",
         "editorial-typography", "graphic-designer", "brand-designer", "presentation-designer")
SLIDE = re.compile(r"^#### Slide (\d+) - (.+)$", re.M)


def split_plan(project):
    marker = project / "validation/visual-review.version"
    return marker.is_file() and marker.read_text(encoding="utf-8").strip() == "3"


def outline_text(project):
    path = project / OUTLINE
    text = path.read_text(encoding="utf-8-sig")
    ids = [int(m[1]) for m in SLIDE.finditer(text)]
    if not ids or ids != list(range(1, len(ids) + 1)):
        raise ValueError(f"{path}: expected consecutive #### Slide 01 - Title headings")
    return text


def worksheets(project, number):
    folder = project / f"analysis/design/pages/P{number:02d}"
    return folder / "05-brief.md", folder / "06-design.md"


def page_fields(path):
    text = path.read_text(encoding="utf-8-sig")
    start, end = "<!-- page-fields -->", "<!-- /page-fields -->"
    fields = text.partition(start)[2].partition(end)[0].strip()
    if (text.count(start) != 1 or text.count(end) != 1 or text.find(end) < text.find(start)
            or not fields or re.search(r"^#{1,6}\s", fields, re.M)):
        raise ValueError(f"{path}: expected one nonempty page-fields block without headings")
    return fields


def global_only(text):
    if re.search(r"^## IX\. Content Outline\b|^#{3,6}\s+Slide\s+\d+", text, re.M):
        raise ValueError("Move slide entries out of design_spec.md into outline.md and the worksheets")
    return text


def project_view(path, text):
    """Join slide fields for existing readers without persisting a second copy."""
    if path.name != "design_spec.md" or not split_plan(path.parent):
        return text
    global_only(text)
    body = ["## IX. Content Outline"]
    for line in outline_text(path.parent).splitlines():
        if line.startswith("### Part "):
            body.append(line)
        match = SLIDE.fullmatch(line)
        if match:
            body.append(line)
            body.extend(page_fields(p) for p in worksheets(path.parent, int(match[1])))
    pos = text.find("## X. ")
    if pos < 0:
        raise ValueError("Missing section X in the global specification")
    return text[:pos] + "\n\n".join(body) + "\n\n" + text[pos:]


def read_plan(path, encoding="utf-8"):
    return project_view(path, path.read_text(encoding=encoding))
