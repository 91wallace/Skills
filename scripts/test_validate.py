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
            shutil.copytree(validator.ROOT / 'skills', root / 'skills')
            skill = root / 'skills/frontend-motion/SKILL.md'
            for content, expected in [
                ('---\nname: [\n---\nbody', 'Invalid YAML'),
                ('---\nname: Wrong--Name\ndescription: Fine\n---\nbody', 'Invalid name'),
                ('---\nname: frontend-motion\ndescription: Fine\nmetadata:\n  version: 1\n---\nbody', 'metadata must'),
                ('---\nname: frontend-motion\ndescription: Fine\n---\n[x](../../../outside.md)', 'broken/escaping'),
            ]:
                skill.write_text(content, encoding='utf-8')
                self.assertTrue(any(expected in e for e in validator.validate(root)), expected)


if __name__ == '__main__':
    unittest.main()
