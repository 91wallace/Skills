"""Discover independent skill packages from immediate repository directories."""
from dataclasses import dataclass
from pathlib import Path
import re
try:
    import yaml
except ModuleNotFoundError as exc:
    raise SystemExit('PyYAML required: run this Python with -m pip install -r scripts/requirements-dev.txt') from exc

ROOT = Path(__file__).resolve().parents[1]
NAME_PATTERN = re.compile(r'[a-z0-9]+(?:-[a-z0-9]+)*\Z')
VERSION_PATTERN = re.compile(r'(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)(?:-[0-9A-Za-z.-]+)?\Z')


class UniqueLoader(yaml.SafeLoader):
    pass


def unique_mapping(loader, node, deep=False):
    mapping = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if not isinstance(key, str):
            raise ValueError('YAML mapping keys must be strings')
        if key in mapping:
            raise ValueError(f'Duplicate YAML key: {key}')
        mapping[key] = loader.construct_object(value_node, deep=deep)
    return mapping


UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, unique_mapping)


def parse_skill(path):
    raw = path.read_text(encoding='utf-8')
    match = re.fullmatch(r'---\r?\n(.*?)\r?\n---\r?\n(.+)', raw, re.S)
    if not match:
        raise ValueError(f'{path}: missing frontmatter or body')
    try:
        meta = yaml.load(match[1], Loader=UniqueLoader)
    except yaml.YAMLError as exc:
        raise ValueError(f'{path}: invalid YAML: {exc}') from exc
    if not isinstance(meta, dict):
        raise ValueError(f'{path}: frontmatter must be a mapping')
    name = meta.get('name')
    if not isinstance(name, str) or not NAME_PATTERN.fullmatch(name) or len(name) > 64:
        raise ValueError(f'{path}: invalid skill name')
    allowed = {'name', 'description', 'license', 'compatibility', 'metadata', 'allowed-tools'}
    if set(meta) - allowed:
        raise ValueError(f'{path}: unsupported frontmatter fields')
    for field, maximum in (('description', 1024), ('compatibility', 500)):
        value = meta.get(field, '')
        if (field == 'description' or field in meta) and (not isinstance(value, str) or not 1 <= len(value.strip()) <= maximum):
            raise ValueError(f'{path}: invalid {field}')
    for field in ('license', 'allowed-tools'):
        if field in meta and not isinstance(meta[field], str):
            raise ValueError(f'{path}: {field} must be a string')
    metadata = meta.get('metadata', {})
    if not isinstance(metadata, dict) or any(not isinstance(k, str) or not isinstance(v, str) for k, v in metadata.items()):
        raise ValueError(f'{path}: metadata must map strings to strings')
    version = metadata.get('version', '')
    if not VERSION_PATTERN.fullmatch(version):
        raise ValueError(f'{path}: metadata.version must be a semantic version string')
    # Human-facing monorepo folders may use title case; deployed folders must equal name.
    if path.parent.name.casefold() != name:
        raise ValueError(f'{path}: source folder must match name ignoring case')
    if len(match[2].splitlines()) > 500:
        raise ValueError(f'{path}: entrypoint exceeds recommended 500 lines')
    return meta


@dataclass(frozen=True)
class Skill:
    name: str
    source: Path
    version: str
    description: str


def discover(root=ROOT):
    result = {}
    for path in sorted(root.iterdir()):
        if path.is_symlink() or path.name.startswith('.') or not path.is_dir() or not (path / 'SKILL.md').is_file():
            continue
        meta = parse_skill(path / 'SKILL.md')
        name = meta['name']
        if name in result:
            raise ValueError(f'Duplicate skill name: {name}')
        result[name] = Skill(name, path.resolve(), meta['metadata']['version'], meta['description'])
    if not result:
        raise ValueError('No skill packages found: expected <Skill-Folder>/SKILL.md')
    return result
