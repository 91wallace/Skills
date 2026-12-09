"""Check malformed skills and escaping/broken references are rejected."""
import importlib.util
from pathlib import Path
import shutil
import tempfile
import unittest

spec = importlib.util.spec_from_file_location('validator', Path(__file__).with_name('validate.py'))
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


class ValidationTests(unittest.TestCase):
    def test_repository(self):
        self.assertEqual(validator.validate(), [])

    def test_bad_yaml_name_metadata_and_reference(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'Frontend-Motion').mkdir()
            skill = root / 'Frontend-Motion/SKILL.md'
            for content, expected in [
                ('---\nname: [\n---\nbody', 'Invalid YAML'),
                ('---\nname: Wrong--Name\ndescription: Fine\n---\nbody', 'invalid skill name'),
                ('---\nname: frontend-motion\ndescription: Fine\nmetadata:\n  version: 1\n---\nbody', 'metadata must'),
                ('---\nname: frontend-motion\ndescription: Fine\nmetadata:\n  version: "1.0.0"\n---\n[x](../../../outside.md)', 'broken/escaping'),
            ]:
                skill.write_text(content, encoding='utf-8')
                self.assertTrue(any(expected.casefold() in e.casefold() for e in validator.validate(root)), expected)

    def test_discovery_duplicate_name_and_deployed_folder(self):
        from skills import discover, parse_skill
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root / 'Frontend-Motion'
            source.mkdir()
            (source / 'SKILL.md').write_text((validator.ROOT / 'Frontend-Motion/SKILL.md').read_text(encoding='utf-8'), encoding='utf-8')
            self.assertEqual(list(discover(root)), ['frontend-motion'])
            deployed = root / 'frontend-motion'
            if not deployed.exists():
                shutil.copytree(source, deployed)
            self.assertEqual(parse_skill(deployed / 'SKILL.md')['name'], deployed.name)
            if not source.samefile(deployed):
                with self.assertRaisesRegex(ValueError, 'Duplicate skill name'):
                    discover(root)

    def test_yaml_duplicate_and_anchor_errors(self):
        from skills import parse_skill
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root / 'frontend-motion'
            source.mkdir()
            skill = source / 'SKILL.md'
            skill.write_text('---\nname: frontend-motion\nname: replaced\ndescription: Fine\n---\nbody')
            with self.assertRaisesRegex(ValueError, 'Duplicate YAML key'):
                parse_skill(skill)
            readme = root / 'README.md'
            readme.write_text('# Title\n\n[broken](#missing)\n')
            self.assertTrue(any('missing anchor' in e for e in validator.validate(root)))


if __name__ == '__main__':
    unittest.main()
