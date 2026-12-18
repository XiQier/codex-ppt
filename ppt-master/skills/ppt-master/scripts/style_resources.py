#!/usr/bin/env python3
"""PPT Master - Portable Style Resources.

Validate optional Style support files and locate installed stage references.
Usage: python scripts/style_resources.py <project> --id <style-id> --stage planning
Examples: python scripts/style_resources.py projects/demo --id enterprise --stage review
Dependencies: standard library only.
"""
import argparse
import json
import re
from pathlib import Path

SUPPORT_DIRS = ('references', 'examples', 'assets')


def style_resource_files(root: Path, style_id: str) -> dict[str, Path]:
    """Map portable resource keys to safe files, for library or project roots."""
    if not isinstance(style_id, str) or not re.fullmatch(r'\w[\w.-]*', style_id):
        raise ValueError(f'Invalid style ID: {style_id!r}')
    installed = root / 'templates' / 'style-resources' / style_id
    base = installed if installed.is_dir() else root
    if not base.resolve().is_relative_to(root.resolve()):
        raise ValueError(f'Style resources escape their workspace: {base}')
    result = {}
    for name in SUPPORT_DIRS:
        directory = base / name
        if not directory.exists():
            continue
        if not directory.is_dir() or directory.is_symlink():
            raise ValueError(f'Style support directory must be a real directory: {directory}')
        for path in sorted(directory.rglob('*')):
            if path.is_symlink() or not path.resolve().is_relative_to(base.resolve()):
                raise ValueError(f'Style support path escapes its workspace: {path}')
            if path.is_file():
                result[path.relative_to(base).as_posix()] = path
    return result


def installed_style(project: Path, style_id: str, stage: str = 'all') -> dict:
    """Resolve one selected project Style; never fall back to the source library."""
    specs = sorted((project / 'templates').glob('design_spec.style.*.md'))
    if style_id == 'free-design':
        if specs:
            raise ValueError('free-design conflicts with an installed Style spec')
        return {'style_id': style_id, 'spec': None, 'references': [], 'examples': [], 'assets': []}
    if not isinstance(style_id, str) or not re.fullmatch(r'\w[\w.-]*', style_id):
        raise ValueError(f'Invalid style ID: {style_id!r}')
    spec = project / 'templates' / f'design_spec.style.{style_id}.md'
    if len(specs) != 1 or specs[0] != spec:
        raise ValueError(f'Style {style_id!r} must match the single installed Style spec')
    content = spec.read_text(encoding='utf-8-sig')
    parts = content.split('---', 2)
    content = parts[1] if len(parts) == 3 and not parts[0].strip() else ''
    if not re.search(r'^kind:\s*[\'\"]?style[\'\"]?\s*$', content, re.M) or not re.search(
            rf'^style_id:\s*[\'\"]?{re.escape(style_id)}[\'\"]?\s*$', content, re.M):
        raise ValueError(f'Installed Style metadata does not match {style_id!r}')
    files = style_resource_files(project, style_id) if (
        project / 'templates' / 'style-resources' / style_id).is_dir() else {}
    refs = [(key, path) for key, path in files.items() if key.startswith('references/')]
    if stage == 'planning':
        refs = [(key, path) for key, path in refs if key.endswith('/direction.md')]
    elif stage == 'composition':
        refs = [(key, path) for key, path in refs if key.endswith(('/direction.md', '/design.md'))]
    return {
        'style_id': style_id, 'spec': str(spec.resolve()),
        'references': [str(path.resolve()) for _, path in refs],
        'examples': [str(path.resolve()) for key, path in files.items() if key.startswith('examples/')],
        'assets': [str(path.resolve()) for key, path in files.items() if key.startswith('assets/')],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project', type=Path)
    parser.add_argument('--id', required=True)
    parser.add_argument('--stage', choices=['planning', 'composition', 'review', 'all'], default='all')
    args = parser.parse_args()
    try:
        print(json.dumps(installed_style(args.project.resolve(), args.id, args.stage), ensure_ascii=True, indent=2))
    except (ValueError, OSError) as exc:
        parser.exit(1, f'STYLE {exc}\n')


if __name__ == '__main__':
    main()
