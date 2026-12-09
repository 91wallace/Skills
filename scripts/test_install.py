"""Isolated tests: no real agent configuration is changed."""
import importlib.util
import json
import os
import shutil
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).with_name('install.py')
spec = importlib.util.spec_from_file_location('installer', SCRIPT)
installer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)


class InstallTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name).resolve()
        self.home = self.root / 'home'
        self.home.mkdir()
        self.env = dict(os.environ)
        for key in ('XDG_CONFIG_HOME', 'CLAUDE_CONFIG_DIR', 'HERMES_HOME', 'OPENCODE_CONFIG_DIR', 'OPENCODE_CONFIG'):
            self.env.pop(key, None)

    def tearDown(self):
        self.temp.cleanup()

    def run_install(self, *args, ok=True):
        run = subprocess.run([sys.executable, str(SCRIPT), *args, '--home', str(self.home)],
                             env=self.env, capture_output=True, text=True)
        self.assertEqual(run.returncode == 0, ok, run.stdout + run.stderr)
        return run

    def test_all_copy_lifecycle_and_dedup(self):
        other = self.home / '.agents/skills/other/SKILL.md'
        other.parent.mkdir(parents=True)
        other.write_text('keep')
        for action in ('install', 'install', 'update'):
            self.run_install(action, '--agent', 'all', '--copy')
        self.assertFalse((self.home / '.config/opencode/skills/frontend-motion').exists())
        for root in ('.agents/skills', '.gemini/config/skills', '.claude/skills', '.hermes/skills'):
            self.assertEqual(installer.digest(self.home / root / 'frontend-motion'), installer.digest(installer.discover()['frontend-motion'].source))
        self.run_install('uninstall', '--agent', 'all')
        self.run_install('uninstall', '--agent', 'all')
        self.assertEqual(other.read_text(), 'keep')

    def test_foreign_and_modified_preserved(self):
        dest = self.home / '.agents/skills/frontend-motion'
        dest.mkdir(parents=True)
        (dest / 'notes').write_text('private')
        self.run_install('install', '--agent', 'codex', ok=False)
        self.assertEqual((dest / 'notes').read_text(), 'private')
        (dest / 'notes').unlink()
        dest.rmdir()
        self.run_install('install', '--agent', 'codex', '--copy')
        (dest / 'SKILL.md').write_text('user changes')
        for action in ('update', 'uninstall'):
            self.run_install(action, '--agent', 'codex', ok=False)
        self.assertEqual((dest / 'SKILL.md').read_text(), 'user changes')

    def test_project_and_spaces(self):
        project = self.root / 'project with spaces'
        self.run_install('install', '--project', str(project), '--copy')
        self.assertTrue((project / '.agents/skills/frontend-motion/SKILL.md').is_file())
        self.assertTrue((project / '.claude/skills/frontend-motion/SKILL.md').is_file())
        self.assertFalse((project / '.hermes/skills/frontend-motion').exists())
        self.assertFalse((project / '.opencode/skills/frontend-motion').exists())
        self.run_install('uninstall', '--project', str(project))

    def test_custom_target_dry_run_and_fallback(self):
        target = self.root / 'custom profile'
        args = ['--agent', 'codex', '--target', 'codex=' + str(target)]
        self.run_install('install', *args, '--dry-run')
        self.assertFalse(target.exists())
        with patch.dict(os.environ, self.env, clear=True), patch.object(Path, 'symlink_to', side_effect=OSError('not supported')):
            installer.main(['install', *args, '--home', str(self.home)])
        self.assertTrue((target / 'frontend-motion' / installer.MARKER).exists())
        self.run_install('uninstall', *args)

    def test_symlink_or_platform_copy(self):
        self.run_install('install', '--agent', 'codex')
        dest = self.home / '.agents/skills/frontend-motion'
        self.assertEqual(installer.digest(dest), installer.digest(installer.discover()['frontend-motion'].source))
        self.run_install('update', '--agent', 'codex')
        self.run_install('uninstall', '--agent', 'codex')
        self.assertTrue(installer.discover()['frontend-motion'].source.joinpath('SKILL.md').exists())

    def test_copy_sync_removes_stale_files(self):
        self.run_install('install', '--agent', 'codex', '--copy')
        dest = self.home / '.agents/skills/frontend-motion'
        (dest / 'old.md').write_text('old upstream')
        marker = dest / installer.MARKER
        marker.write_text(json.dumps({'skill': 'frontend-motion', 'files': installer.digest(dest)}))
        self.run_install('update', '--agent', 'codex', '--copy')
        self.assertFalse((dest / 'old.md').exists())

    def test_profiles_and_existing_alternate(self):
        self.env['CLAUDE_CONFIG_DIR'] = str(self.root / 'claude profile')
        self.env['HERMES_HOME'] = str(self.root / 'hermes profile')
        self.env['OPENCODE_CONFIG_DIR'] = str(self.root / 'open profile')
        for agent, root in [('claude', 'claude profile'), ('hermes', 'hermes profile'), ('opencode', 'open profile')]:
            self.run_install('install', '--agent', agent, '--copy')
            self.assertTrue((self.root / root / 'skills/frontend-motion/SKILL.md').exists())
            self.run_install('uninstall', '--agent', agent)
        alt = self.home / '.gemini/antigravity/skills'
        self.run_install('install', '--agent', 'antigravity', '--target', f'antigravity={alt}', '--copy')
        self.run_install('update', '--agent', 'antigravity')
        self.assertFalse((self.home / '.gemini/config/skills/frontend-motion').exists())
        self.run_install('uninstall', '--agent', 'antigravity')

    def test_configured_external_roots_and_duplicate_guard(self):
        profile = self.home / '.hermes'
        profile.mkdir()
        external = self.root / 'external'
        (profile / 'config.yaml').write_text('skills:\n  external_dirs:\n    - ' + external.as_posix() + '\n')
        self.run_install('install', '--agent', 'hermes', '--target', f'hermes={external}', '--copy')
        self.run_install('update', '--agent', 'hermes')
        self.assertFalse((profile / 'skills/frontend-motion').exists())
        self.run_install('uninstall', '--agent', 'hermes')
        self.run_install('install', '--agent', 'codex', '--copy')
        self.run_install('install', '--agent', 'opencode', '--target', f'opencode={self.home / ".config/opencode/skills"}', '--copy')
        (self.home / '.config/opencode/skills/frontend-motion/SKILL.md').write_text('different skill')
        self.run_install('update', '--agent', 'opencode', ok=False)

    def test_wrappers_lifecycle(self):
        bash = shutil.which('bash')
        git_bash = Path(os.environ.get('ProgramFiles', 'C:/Program Files')) / 'Git/bin/bash.exe'
        if not bash and git_bash.is_file():
            bash = str(git_bash)
        pwsh = shutil.which('pwsh')
        wrappers = []
        if bash:
            wrappers.append([bash, str(SCRIPT.with_suffix('.sh'))])
        if pwsh:
            wrappers.append([pwsh, '-NoProfile', '-File', str(SCRIPT.with_suffix('.ps1'))])
        if not wrappers:
            self.skipTest('No shell wrapper runtime available')
        for wrapper in wrappers:
            for action in ('install', 'update', 'uninstall'):
                run = subprocess.run([*wrapper, action, '--agent', 'codex', '--home', str(self.home), '--copy'],
                                     env=self.env, capture_output=True, text=True)
                self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
            self.assertFalse((self.home / '.agents/skills/frontend-motion').exists())

    def test_auto_discovery_selective_and_all_skills(self):
        # Additional package exists only inside the test's temporary directory.
        from skills import discover
        source_root = self.root / 'collection'
        for folder, name, version in [('Alpha', 'alpha', '1.0.0'), ('Beta', 'beta', '2.0.0')]:
            source = source_root / folder
            source.mkdir(parents=True)
            (source / 'SKILL.md').write_text(f'---\nname: {name}\ndescription: Test only\nmetadata:\n  version: "{version}"\n---\nTest fixture.\n')
        catalog = discover(source_root)
        with patch.dict(os.environ, self.env, clear=True), patch.object(installer, 'discover', return_value=catalog):
            base = ['--agent', 'codex', '--copy', '--home', str(self.home)]
            installer.main(['install', '--skill', 'alpha', *base])
            self.assertFalse((self.home / '.agents/skills/beta').exists())
            installer.main(['install', '--skill', 'all', *base])
            self.assertTrue((self.home / '.agents/skills/beta/SKILL.md').exists())
            installer.main(['uninstall', '--skill', 'alpha', *base])
            self.assertTrue((self.home / '.agents/skills/beta/SKILL.md').exists())
            # A modified selected skill blocks the entire plan before any new write.
            (self.home / '.agents/skills/beta/SKILL.md').write_text('edited')
            with self.assertRaisesRegex(ValueError, 'modified'):
                installer.main(['install', '--skill', 'all', *base])
            self.assertFalse((self.home / '.agents/skills/alpha').exists())

    def test_legacy_copy_manifest_migration(self):
        self.run_install('install', '--agent', 'codex', '--skill', 'frontend-motion', '--copy')
        dest = self.home / '.agents/skills/frontend-motion'
        marker = dest / installer.MARKER
        data = json.loads(marker.read_text())
        data['files'] = {k.replace('/', '\\'): v for k, v in data['files'].items()}
        (dest / installer.LEGACY_MARKER).write_text(json.dumps(data))
        marker.unlink()
        self.run_install('update', '--agent', 'codex', '--skill', 'Frontend-Motion', '--copy')
        self.run_install('uninstall', '--agent', 'codex', '--skill', 'frontend-motion')


if __name__ == '__main__':
    unittest.main()
