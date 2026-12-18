#!/usr/bin/env python3
"""
PPT Master - Prepare page design worksheets for the approved roster.

Usage:
    python3 design/scripts/init_pages.py PROJECT COUNT
Examples:
    python3 design/scripts/init_pages.py projects/briefing 12
Dependencies:
    Standard library only.
"""

import sys
import argparse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from project_management.page_plan import ROLES, SLIDE, outline_text, split_plan


def prepare_fields(text, name):
    """Add editable field boundaries only for the split plan."""
    if name == "release.json":
        return text
    block = "<!-- page-fields -->\n\n<!-- /page-fields -->\n"
    if name == "05-brief.md":
        return text.replace("## Structure", block + "\n## Structure")
    roles = "\n".join(f"{role}: pending" for role in ROLES)
    instructions = "After inspecting copy and media, replace pending decisions. Add commercial-photographer: for images."
    return text.replace("## Typography and color",
                        f"{block}\n{instructions}\n\n{roles}\n\n## Typography and color")



def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("count", type=int)
    args = parser.parse_args()
    project = args.project.resolve(strict=True)
    design = project / "analysis" / "design"
    if args.count < 1 or not (design / "index.md").is_file():
        parser.error("Initialize project handoffs and supply a positive slide count")
    templates = Path(__file__).resolve().parents[1] / "templates" / "pages"
    pages = design / "pages"
    split = split_plan(project)
    if split and len(SLIDE.findall(outline_text(project))) != args.count:
        parser.error("Page count must match analysis/design/02/outline.md")
    for number in range(1, args.count + 1):
        page = f"P{number:02d}"
        for name in ("05-brief.md", "06-design.md", "release.json"):
            target = pages / page / name
            if not target.resolve().is_relative_to(project):
                parser.error(f"Outside project: {target}")
            target.parent.mkdir(parents=True, exist_ok=True)
            text = (templates / name).read_text(encoding="utf-8")
            if split:
                text = prepare_fields(text, name)
            try:
                with target.open("x", encoding="utf-8") as stream:
                    stream.write(text.replace("{page}", page))
            except FileExistsError:
                if not target.is_file():
                    raise
    print(pages)


if __name__ == "__main__":
    main()
