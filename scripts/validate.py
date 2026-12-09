#!/usr/bin/env python3
"""Validate Agent Skills metadata, references, repository and optional HTTP links."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import re
import sys
from urllib.parse import unquote
from urllib.request import Request, urlopen
import yaml

ROOT = Path(__file__).resolve().parents[1]


def validate(root=ROOT):
    required = ['skills/frontend-motion/SKILL.md',
                *['skills/frontend-motion/references/' + p + '.md' for p in ('sources', 'animation-patterns', 'performance')],
                'scripts/install.sh', 'scripts/install.ps1', 'scripts/install.py',
                'scripts/validate.py', '.github/workflows/validate.yml',
                'README.md', 'README.pt-BR.md', 'LICENSE', '.gitignore']
    errors = [f'Missing {p}' for p in required if not (root / p).is_file()]
    skill = root / required[0]
    if not skill.exists():
        return errors
    raw = skill.read_text(encoding='utf-8')
    match = re.match(r'\A---\r?\n(.*?)\r?\n---\r?\n(.+)', raw, re.S)
    if not match:
        return errors + ['Missing YAML frontmatter or body']
    try:
        meta = yaml.safe_load(match[1])
    except yaml.YAMLError as exc:
        return errors + [f'Invalid YAML: {exc}']
    if not isinstance(meta, dict):
        return errors + ['Frontmatter must be a mapping']
    allowed = {'name', 'description', 'license', 'compatibility', 'metadata', 'allowed-tools'}
    if set(meta) - allowed:
        errors.append('Unsupported frontmatter fields')
    name = meta.get('name', '')
    if not isinstance(name, str) or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name) or len(name) > 64 or name != skill.parent.name:
        errors.append('Invalid name or folder mismatch')
    for field, maximum in [('description', 1024), ('compatibility', 500)]:
        value = meta.get(field, '')
        if (field == 'description' or field in meta) and (not isinstance(value, str) or not 1 <= len(value.strip()) <= maximum):
            errors.append(f'Invalid {field}')
    for field in ('license', 'allowed-tools'):
        if field in meta and not isinstance(meta[field], str):
            errors.append(f'{field} must be a string')
    if 'metadata' in meta and (not isinstance(meta['metadata'], dict) or
       any(not isinstance(k, str) or not isinstance(v, str) for k, v in meta['metadata'].items())):
        errors.append('metadata must map strings to strings')
    if len(match[2].splitlines()) > 500:
        errors.append('Entrypoint exceeds recommended 500 lines')
    for path in root.rglob('*.md'):
        if '.git' in path.parts:
            continue
        content = path.read_text(encoding='utf-8')
        for target in re.findall(r'\]\(([^)]+)\)', content):
            if target.startswith(('https://', 'http://', '#', 'mailto:')):
                continue
            target = unquote(target.split('#')[0])
            resolved = (path.parent / target).resolve()
            if not resolved.is_relative_to(root.resolve()) or not resolved.exists():
                errors.append(f'{path.relative_to(root)}: broken/escaping reference {target}')
    return errors


def check_url(url):
    try:
        endpoint = url[:-4] if url.startswith('https://github.com/') and url.endswith('.git') else url
        with urlopen(Request(endpoint, headers={'User-Agent': 'frontend-motion-link-check/1.0'}), timeout=25) as response:
            return url, response.status, None
    except Exception as exc:
        return url, None, str(exc)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--links', action='store_true', help='Check HTTP links; remote failures reported separately')
    parser.add_argument('--strict-links', action='store_true', help='Fail on HTTP errors as well')
    args = parser.parse_args()
    errors = validate()
    for error in errors:
        print('FAIL:', error)
    if errors:
        return 1
    print('PASS: Agent Skills YAML, structure and local references')
    if args.links or args.strict_links:
        urls = sorted({u.rstrip('.,;') for p in ROOT.rglob('*.md') if '.git' not in p.parts
                       for u in re.findall(r'https?://[^\s<>`)\]"\']+', p.read_text(encoding='utf-8'))})
        with ThreadPoolExecutor(max_workers=8) as executor:
            results = list(executor.map(check_url, urls))
        for url, status, error in results:
            print(f'{"WARN" if error else "PASS"}: {url}: {error or status}')
        if args.strict_links and any(error for _, _, error in results):
            return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
