#!/usr/bin/env python3
"""Validate discovered skills, documentation links, assets and repository structure."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET
import yaml
from skills import ROOT, discover

IGNORED = {'.git', 'node_modules', '__pycache__', '.venv', 'dist', 'test-results', 'playwright-report'}


def documents(root):
    import os
    for current, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in IGNORED]
        for name in files:
            if name.endswith('.md'):
                yield Path(current) / name


class LocalImages(HTMLParser):
    def __init__(self):
        super().__init__()
        self.targets = []

    def handle_starttag(self, tag, attrs):
        if tag in ('img', 'source', 'video', 'a'):
            self.targets += [v for k, v in attrs if k in ('src', 'poster', 'href') and v]


def anchors(path):
    content = path.read_text(encoding='utf-8')
    content = re.sub(r'```.*?```', '', content, flags=re.S)
    found = set(re.findall(r'(?:id|name)=["\']([^"\']+)["\']', content))
    counts = {}
    for heading in re.findall(r'^#{1,6}\s+(.+?)\s*#*$', content, flags=re.M):
        slug = re.sub(r'[^\w\- ]', '', heading.lower()).replace(' ', '-')
        count = counts.get(slug, 0)
        found.add(slug if not count else f'{slug}-{count}')
        counts[slug] = count + 1
    return found


def validate(root=ROOT):
    required = ['scripts/install.sh', 'scripts/install.ps1', 'scripts/install.py', 'scripts/skills.py',
                'scripts/validate.py', '.github/workflows/validate.yml', 'README.md', 'README.pt-BR.md', 'LICENSE', '.gitignore']
    errors = [f'Missing {p}' for p in required if not (root / p).is_file()]
    try:
        catalog = discover(root)
        for skill in catalog.values():
            for filename in ('README.md', 'README.pt-BR.md', 'CHANGELOG.md', 'LICENSE'):
                if not (skill.source / filename).is_file():
                    errors.append(f'{skill.name}: missing {filename}')
    except (ValueError, yaml.YAMLError, OSError) as exc:
        errors.append(str(exc))
    for path in documents(root):
        content = path.read_text(encoding='utf-8')
        parser = LocalImages()
        parser.feed(content)
        targets = re.findall(r'\]\(([^)]+)\)', content) + parser.targets
        for target in targets:
            if target.startswith(('https://', 'http://', 'mailto:', 'data:')):
                continue
            parts = urlsplit(target)
            resolved = (path.parent / unquote(parts.path)).resolve() if parts.path else path.resolve()
            boundary = path.parent if path.name == 'SKILL.md' else root
            if not resolved.is_relative_to(boundary.resolve()) or not resolved.exists():
                errors.append(f'{path.relative_to(root)}: broken/escaping reference {target}')
            elif parts.fragment and resolved.suffix == '.md' and unquote(parts.fragment) not in anchors(resolved):
                errors.append(f'{path.relative_to(root)}: missing anchor {target}')
    for path in root.rglob('*.svg'):
        if any(p in IGNORED for p in path.relative_to(root).parts):
            continue
        try:
            tree = ET.parse(path)
            if tree.getroot().tag != '{http://www.w3.org/2000/svg}svg':
                errors.append(f'Invalid SVG root: {path}')
        except ET.ParseError as exc:
            errors.append(f'Invalid SVG {path}: {exc}')
    return errors


def check_url(url):
    try:
        endpoint = url[:-4] if url.startswith('https://github.com/') and url.endswith('.git') else url
        with urlopen(Request(endpoint, headers={'User-Agent': 'agent-skills-link-check/1.0'}), timeout=30) as response:
            return url, response.status, None
    except Exception as exc:
        return url, None, str(exc)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--links', action='store_true')
    parser.add_argument('--strict-links', action='store_true')
    args = parser.parse_args()
    errors = validate()
    for error in errors:
        print('FAIL:', error)
    if errors:
        return 1
    print('PASS: discovered skills, YAML, structure, assets and local references/anchors')
    if args.links or args.strict_links:
        urls = sorted({u.rstrip('.,;') for p in documents(ROOT)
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
