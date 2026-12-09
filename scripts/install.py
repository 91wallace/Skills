#!/usr/bin/env python3
"""Shared, agent-independent installation engine; shell wrappers only locate Python."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sys
import tempfile
from skills import ROOT, discover

MARKER = '.agent-skills-install.json'
LEGACY_MARKER = '.frontend-motion-install.json'
AGENTS = ('codex', 'antigravity', 'claude', 'opencode', 'hermes')


def expand(value):
    return Path(os.path.expandvars(os.path.expanduser(str(value)))).absolute()


def digest(folder):
    result = {}
    for current, dirs, files in os.walk(folder):
        dirs[:] = sorted(d for d in dirs if d not in {'node_modules', '__pycache__', '.git', 'dist', '.venv', 'test-results'})
        for item in [*dirs, *files]:
            if (Path(current) / item).is_symlink():
                raise ValueError(f'Unexpected nested link: {Path(current) / item}')
        for filename in sorted(files):
            path = Path(current) / filename
            if filename not in (MARKER, LEGACY_MARKER):
                result[path.relative_to(folder).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    return result


def read_jsonc(path):
    # Preserve comment-looking sequences inside JSON strings (URLs in particular).
    raw = path.read_text(encoding='utf-8-sig')
    raw = re.sub(r'("(?:\\.|[^"\\])*"|//[^\n]*|/\*[\s\S]*?\*/)',
                 lambda m: m[0] if m[0].startswith('"') else '', raw)
    raw = re.sub(r',\s*([}\]])', r'\1', raw)
    return json.loads(raw)


def candidates(agent, home, project):
    """Only documented discovery roots; never rewrite agent configuration."""
    if project:
        roots = {
            'codex': ['.agents/skills'], 'antigravity': ['.agents/skills'],
            'claude': ['.claude/skills'],
            'opencode': ['.opencode/skills', '.agents/skills', '.claude/skills'],
            'hermes': ['.hermes/skills', '.agents/skills'],
        }
        return [project / p for p in roots[agent]]
    xdg = expand(os.environ.get('XDG_CONFIG_HOME', str(home / '.config')))
    claude = expand(os.environ.get('CLAUDE_CONFIG_DIR', str(home / '.claude')))
    hermes = expand(os.environ.get('HERMES_HOME', str(home / '.hermes')))
    roots = {
        'codex': [home / '.agents/skills'],
        'antigravity': [home / p for p in (
            '.gemini/config/skills', '.gemini/antigravity-cli/skills',
            '.gemini/skills', '.gemini/antigravity/skills')],
        'claude': [claude / 'skills'],
        'opencode': [expand(os.environ.get('OPENCODE_CONFIG_DIR', str(xdg / 'opencode'))) / 'skills',
                     home / '.agents/skills', home / '.claude/skills'],
        'hermes': [hermes / 'skills'],
    }[agent]
    if agent == 'opencode':
        config_dir = roots[0].parent
        configs = [config_dir / 'opencode.json', config_dir / 'opencode.jsonc']
        if os.environ.get('OPENCODE_CONFIG'):
            configs.insert(0, expand(os.environ['OPENCODE_CONFIG']))
        for config in configs:
            if config.is_file():
                data = read_jsonc(config)
                skills = data.get('skills', [])
                # Current array form and older paths object are both recognized.
                paths = skills.get('paths', []) if isinstance(skills, dict) else skills
                for item in paths:
                    item = item.get('path', '') if isinstance(item, dict) else item
                    if isinstance(item, str) and item and not re.match(r'https?://', item):
                        p = expand(item) if Path(item).is_absolute() or item.startswith('~') else config.parent / item
                        roots.append(p.absolute())
    if agent == 'hermes' and (hermes / 'config.yaml').is_file():
        try:
            import yaml
        except ImportError as exc:
            raise ValueError('PyYAML required to inspect existing Hermes config: pip install PyYAML') from exc
        settings = yaml.safe_load((hermes / 'config.yaml').read_text(encoding='utf-8')) or {}
        skills = settings.get('skills', {}) or {}
        if skills.get('create_dir'):
            roots.append(expand(skills['create_dir']))
        roots.extend(expand(p) for p in skills.get('external_dirs', []))
    return list(dict.fromkeys(roots))


def managed_state(dest, skill):
    if dest.is_symlink():
        return 'link' if dest.resolve() == skill.source else 'foreign'
    if not dest.exists():
        return 'absent'
    marker = dest / MARKER
    if not marker.is_file():
        marker = dest / LEGACY_MARKER
    if not marker.is_file():
        return 'foreign'
    data = json.loads(marker.read_text(encoding='utf-8'))
    if data.get('skill') != skill.name:
        return 'foreign'
    old_files = {k.replace('\\', '/'): v for k, v in data.get('files', {}).items()}
    if digest(dest) != old_files:
        return 'modified'
    return 'copy'


def remove_owned(dest, state, skill):
    # Restrict recursive removal to a validated, owned leaf; never follow links.
    if dest.name != skill.name or state not in ('link', 'copy'):
        raise ValueError(f'Refusing removal: {dest}')
    if state == 'link':
        dest.unlink()
    else:
        if dest.is_symlink():
            raise ValueError(f'Changed destination: {dest}')
        shutil.rmtree(dest)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('install', 'update', 'uninstall', 'status', 'list'), nargs='?', default='install')
    parser.add_argument('--skill', action='append', default=[], help='Skill name, source folder, or all (default); repeat to select several')
    parser.add_argument('--agent', action='append', choices=(*AGENTS, 'all'), default=[])
    parser.add_argument('--project', type=expand, help='Project root; otherwise global scope')
    parser.add_argument('--home', type=expand, default=Path.home(), help='Home override for portable installs/tests')
    parser.add_argument('--target', action='append', default=[], metavar='AGENT=SKILLS_ROOT', help='Explicit discovery root for a custom profile')
    parser.add_argument('--copy', action='store_true', help='Force synchronizable copy instead of symlink')
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args(argv)
    catalog = discover()
    if args.action == 'list':
        for skill in catalog.values():
            print(f'{skill.name}\t{skill.version}\t{skill.source.name}')
        return 0
    selected = []
    for name in args.skill or ['all']:
        if name == 'all':
            selected = list(catalog.values())
            break
        skill = catalog.get(name.casefold())
        if skill is None:
            parser.error(f'Unknown skill {name!r}; run install.py list')
        if skill not in selected:
            selected.append(skill)
    agents = list(AGENTS) if not args.agent or 'all' in args.agent else list(dict.fromkeys(args.agent))
    overrides = {}
    for target in args.target:
        key, sep, value = target.partition('=')
        if key not in AGENTS or not sep or not value:
            parser.error('--target must be AGENT=SKILLS_ROOT')
        overrides[key] = expand(value)
    planned = []
    for skill in selected:
        for agent in agents:
            roots = [overrides[agent]] if agent in overrides else candidates(agent, args.home, args.project)
            existing = [root / skill.name for root in roots if os.path.lexists(root / skill.name)]
            if len(existing) > 1 and len({json.dumps(digest(p), sort_keys=True) for p in existing}) > 1:
                raise ValueError(f'Divergent {agent} installations found: {existing}; choose --target explicitly')
            shared = next((p for p, s in planned if s == skill and p.parent in roots), None)
            dest = existing[0] if existing else shared or roots[0] / skill.name
            if dest.absolute().is_relative_to(skill.source) or skill.source.is_relative_to(dest.absolute()) or dest.resolve() == skill.source and not dest.is_symlink():
                raise ValueError('Destination cannot be the canonical source')
            print(f'{agent}/{skill.name}: {dest}')
            if (dest, skill) not in planned:
                planned.append((dest, skill))
    # Preflight every destination before performing any mutation.
    states = [(p, s, managed_state(p, s)) for p, s in planned]
    for dest, skill, state in states:
        if state in ('foreign', 'modified') and args.action not in ('status',):
            raise ValueError(f'Preserving {state} installation: {dest}; back it up or use another --target')
    for dest, skill, state in states:
        print(f'{args.action}: {state}: {dest}')
        if args.dry_run or args.action == 'status':
            continue
        if args.action == 'uninstall':
            if state != 'absent':
                remove_owned(dest, state, skill)
            continue
        if state == 'link' or state == 'copy' and digest(dest) == digest(skill.source):
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        staged = Path(tempfile.mkdtemp(prefix=f'.{skill.name}-', dir=dest.parent))
        try:
            payload = staged / skill.name
            if not args.copy:
                try:
                    payload.symlink_to(skill.source, target_is_directory=True)
                except OSError:
                    print('Symlink unavailable; using synchronized copy')
            if not payload.is_symlink():
                shutil.copytree(skill.source, payload, ignore=shutil.ignore_patterns('node_modules', '__pycache__', '.git', 'dist', '.venv', 'test-results'))
                (payload / MARKER).write_text(json.dumps({'skill': skill.name, 'version': skill.version, 'files': digest(payload)}, indent=2), encoding='utf-8')
            backup = staged / 'previous'
            if state != 'absent':
                dest.rename(backup)
            try:
                payload.rename(dest)
            except OSError:
                if os.path.lexists(backup):
                    backup.rename(dest)
                raise
        finally:
            shutil.rmtree(staged)
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (ValueError, OSError, json.JSONDecodeError) as error:
        print(f'Error: {error}', file=sys.stderr)
        sys.exit(1)
