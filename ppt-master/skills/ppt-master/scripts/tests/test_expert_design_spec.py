"""Expert visual contracts retain old spec compatibility and per-page boundaries."""
import sys
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1]
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from project_specs import SCHEMA_DIR, validate_markdown_text
from project_management.spec_blocks import split_spec_blocks, replace_spec_block

SCHEMA = SCHEMA_DIR / 'design_spec.schema.json'


def spec(expert=True):
    profile = '| Visual Design Contract | expert-design/v1 |' if expert else ''
    text = f'''<!-- ppt-master-schema: design-spec/v1 -->
# Example - Design Spec
## I. Project Information
| Page Count | 2 |
{profile}
## II. Canvas Specification
1280 x 720
## III. Visual Theme
### Approved Art Direction
An interface-led demonstration, approved in task-02.
### Brand and Visual Language
Project-selected identity; no official brand is claimed.
## IV. Typography System
### Editorial Treatment
Keep each number and its unit together.
## V. Layout Principles
### Visual System and Rhythm
First show the interface, then the mechanism.
### Design Decision Register
VD-01: art-director; reference; interface-led; task-02; both pages.
## VI. Icon Usage Specification
No bundled icons.
## VIII. Image Resource List
### Image Direction and Application
No external photography; native diagrams explain the mechanism.
## IX. Content Outline
'''
    for number in (1, 2):
        text += f'''#### Slide {number:02} - Page {number}
- **Audience move**: Understand the mechanism.
- **Relationships**: input links to output
- **Title**: Page {number}
- **Core message**: This page explains the mechanism.
- **Content**: Input, processing and output.
- **Visual focus**: The result of processing.
- **Reading path**: Input, processing, output.
- **Evidence mapping**: Mechanism labels match the supplied specification.
- **Composition**: A dominant result linked to its inputs.
- **Visual treatment**: Semantic color distinguishes inputs and outputs.
- **Asset application**: No external asset needed; editable diagram.
- **Design rationale**: A diagram explains relationships better than a photo.
- **Design constraints (binding)**: Preserve the user-confirmed result label.
- **Visual acceptance**: Input and output can be identified at display size.
- **Decision refs**: VD-01; task-02.
'''
    return text + '## X. Speaker Notes Requirements\n- **Generation**: disabled\n'


class ExpertDesignSpecTests(unittest.TestCase):
    def test_complete_expert_contract_validates(self):
        self.assertEqual(validate_markdown_text(spec(), SCHEMA), [])

    def test_missing_field_is_reported_on_its_own_page(self):
        text = spec().replace('- **Visual focus**: The result of processing.\n', '', 1)
        errors = validate_markdown_text(text, SCHEMA)
        self.assertTrue(any("Slide 01" in e and "Visual focus" in e for e in errors), errors)
        self.assertFalse(any("Slide 02" in e for e in errors), errors)

    def test_blank_and_unresolved_fields_fail(self):
        for value in ('', 'TBD', '待定'):
            with self.subTest(value=value):
                text = spec().replace('**Reading path**: Input, processing, output.',
                                      '**Reading path**: ' + value, 1)
                self.assertTrue(any('non-empty' in e and 'Reading path' in e
                                    for e in validate_markdown_text(text, SCHEMA)))

    def test_missing_global_direction_fails(self):
        text = spec().replace('### Approved Art Direction', '### Other direction')
        self.assertTrue(any('Approved Art Direction' in e
                            for e in validate_markdown_text(text, SCHEMA)))

    def test_legacy_spec_has_no_new_requirements(self):
        text = spec(False)
        text = '\n'.join(line for line in text.splitlines()
                         if not line.startswith('- **Visual ') and
                         not line.startswith('- **Design ') and
                         not line.startswith('- **Asset application') and
                         not line.startswith('- **Reading path') and
                         not line.startswith('- **Evidence mapping') and
                         not line.startswith('- **Decision refs'))
        self.assertEqual(validate_markdown_text(text, SCHEMA), [])

    def test_visual_fields_survive_lossless_page_partition(self):
        text = spec()
        layout = split_spec_blocks(text)
        self.assertEqual(layout.preamble + ''.join(text[b.start:b.end] for b in layout.blocks), text)
        page = next(b for b in layout.blocks if b.key == 'slide:01')
        body = text[page.start:page.end]
        self.assertIn('Design constraints (binding)', body)
        self.assertIn('Decision refs', body)
        self.assertNotIn('Slide 02', body)

    def test_page_edit_preserves_other_pages_and_visual_contract(self):
        text = spec()
        page = next(b for b in split_spec_blocks(text).blocks if b.key == 'slide:01')
        replacement = text[page.start:page.end].replace('**Title**: Page 1', '**Title**: Revised page')
        edited = replace_spec_block(text, 'slide:01', replacement)
        self.assertEqual(edited[:page.start], text[:page.start])
        self.assertTrue(edited.endswith(text[page.end:]))
        self.assertIn('**Design constraints (binding)**: Preserve the user-confirmed result label.', edited)
        self.assertEqual(validate_markdown_text(edited, SCHEMA), [])

    def test_section_order_still_enforced(self):
        text = spec().replace('## IV. Typography System', '## V. Layout Principles', 1)
        self.assertTrue(validate_markdown_text(text, SCHEMA))


if __name__ == '__main__':
    unittest.main()
