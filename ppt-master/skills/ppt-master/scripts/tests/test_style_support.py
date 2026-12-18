"""Regression coverage for portable Style references and legacy Style installs."""
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1]
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from apply_template import ApplyTemplateError, apply_templates, read_template_install
from style_resources import installed_style, style_resource_files

LIBRARY = SCRIPTS.parent / 'templates'


class StyleSupportTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.project = self.root / 'project'
        (self.project / 'templates').mkdir(parents=True)

    def tearDown(self):
        self.temp.cleanup()

    def install(self, *roots, project=None, validate=True):
        return apply_templates(project or self.project, [str(p) for p in roots], validate=validate)

    def test_enterprise_support_is_installed_and_stage_resolved(self):
        plan = self.install(LIBRARY / 'styles/enterprise')
        paths = installed_style(self.project, 'enterprise', 'planning')
        self.assertEqual(len(paths['references']), 1)
        self.assertTrue(paths['references'][0].endswith('direction.md'))
        composition = installed_style(self.project, 'enterprise', 'composition')
        self.assertEqual(len(composition['references']), 2)
        self.assertTrue(paths['examples'])
        for p in [paths['spec'], *composition['references'], *paths['examples']]:
            self.assertTrue(Path(p).is_relative_to(self.project))
        self.assertFalse((self.project / 'images').exists())
        read_template_install(self.project, plan.root_snapshots, plan.selection_sha256)

    def test_legacy_single_file_style_remains_valid(self):
        self.install(LIBRARY / 'styles/product-launch')
        selected = installed_style(self.project, 'product-launch')
        self.assertEqual(selected['references'], [])
        self.assertEqual(selected['examples'], [])

    def test_resources_reinstall_idempotently(self):
        root = LIBRARY / 'styles/enterprise'
        self.install(root)
        plan = self.install(root)
        self.assertTrue(all(m.status == 'identical' for m in plan.mappings))

    def test_composite_project_reuse_keeps_resources_out_of_roster(self):
        # This checks transport, not target-installed fonts in the bundled Layout.
        self.install(LIBRARY / 'styles/enterprise', LIBRARY / 'layouts/presentation_core', validate=False)
        other = self.root / 'other'
        (other / 'templates').mkdir(parents=True)
        self.install(self.project, project=other, validate=False)
        self.assertEqual(len(installed_style(other, 'enterprise')['references']), 2)
        self.assertTrue(list((other / 'templates').glob('*.svg')))
        self.assertFalse((other / 'templates/references').exists())

    def test_resource_collision_fails_before_spec_write(self):
        conflict = self.project / 'templates/style-resources/enterprise/references/direction.md'
        conflict.parent.mkdir(parents=True)
        conflict.write_text('Existing user material', encoding='utf-8')
        with self.assertRaises(ApplyTemplateError):
            self.install(LIBRARY / 'styles/enterprise')
        self.assertFalse((self.project / 'templates/design_spec.style.enterprise.md').exists())
        self.assertEqual(conflict.read_text(encoding='utf-8'), 'Existing user material')

    def test_support_change_is_detected_by_receipt(self):
        plan = self.install(LIBRARY / 'styles/enterprise')
        file = self.project / 'templates/style-resources/enterprise/references/design.md'
        file.write_text('Changed after review', encoding='utf-8')
        with self.assertRaises(ApplyTemplateError):
            read_template_install(self.project, plan.root_snapshots, plan.selection_sha256)

    def test_free_design_never_loads_an_implicit_style(self):
        self.assertIsNone(installed_style(self.project, 'free-design')['spec'])
        with self.assertRaises(ValueError):
            installed_style(self.project, 'enterprise')
        self.install(LIBRARY / 'styles/product-launch')
        with self.assertRaises(ValueError):
            installed_style(self.project, 'free-design')

    def test_examples_and_assets_travel_without_becoming_project_images(self):
        source = self.root / 'source'
        shutil.copytree(LIBRARY / 'styles/enterprise', source)
        (source / 'assets').mkdir()
        (source / 'assets/example.txt').write_text('Reference only', encoding='utf-8')
        (source / 'examples/reference.svg').write_text(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"/>', encoding='utf-8')
        self.install(source)
        paths = installed_style(self.project, 'enterprise')
        self.assertEqual(len(paths['assets']), 1)
        self.assertFalse((self.project / 'images').exists())

    def test_editorial_plan_accepts_free_design_without_library_fallback(self):
        import json
        import subprocess
        direction = {k: 'Project-specific decision' for k in
                     'audience decision setting boundary reference concept alternative system'.split()}
        direction.update(style_id='free-design', alternative='A distinct alternative')
        page = {k: 'Page-specific explanation' for k in
                'question claim layout composition visual_center path basis alternative'.split()}
        page.update(blocks=[['Claim', 'Main statement', 'Supplied source']], visuals={},
                    art={k: 'A concrete visual decision' for k in 'new focus hierarchy connection'.split()})
        (self.project / 'analysis').mkdir()
        (self.project / 'analysis/editorial.json').write_text(
            json.dumps({'direction': direction, 'pages': [page]}), encoding='utf-8')
        result = subprocess.run([sys.executable, '-B', str(SCRIPTS.parent / 'design/scripts/editorial.py'),
                                 'plan', str(self.project)], capture_output=True, encoding='utf-8')
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_invalid_ids_cannot_escape_workspace(self):
        for style_id in ('../outside', '..', '/absolute'):
            with self.subTest(style_id=style_id), self.assertRaises(ValueError):
                style_resource_files(self.root, style_id)


if __name__ == '__main__':
    unittest.main()
