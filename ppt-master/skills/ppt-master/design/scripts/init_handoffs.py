#!/usr/bin/env python3
"""
PPT Master - Initialize project design handoffs.

Copy missing worksheets while preserving existing project records.

Usage:
    python3 design/scripts/init_handoffs.py <project>

Examples:
    python3 design/scripts/init_handoffs.py projects/briefing

Dependencies:
    Standard library only.
"""

import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    project = parser.parse_args().project.resolve(strict=True)
    source = Path(__file__).resolve().parents[1] / "templates" / "handoffs"
    destination = project / "analysis" / "design"
    files = [Path(f"{number:02d}/handoff.md") for number in range(1, 14)]
    files.extend([Path("role.md"), Path("index.md")])
    for relative in files:
        target = destination / relative
        if not target.resolve().is_relative_to(project):
            parser.error(f"Path outside project: {target}")
        content = (source / relative).read_bytes()
        target.parent.mkdir(parents=True, exist_ok=True)
        try:
            with target.open("xb") as stream:
                stream.write(content)
        except FileExistsError:
            if not target.is_file():
                raise
    print(destination / "index.md")


if __name__ == "__main__":
    main()
