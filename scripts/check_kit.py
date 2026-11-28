#!/usr/bin/env python3
"""Check this bilingual documentation kit, not an adopting application's gates."""

import argparse
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit


def check(root, deny_tokens=()):
    errors = []
    documents = sorted(root.rglob('*.md'))
    ignored = {'.git', '.private', 'artifacts', '__pycache__'}
    documents = [p for p in documents if not ignored.intersection(p.relative_to(root).parts)]
    patterns = {
        'personal absolute path': re.compile(r'/(?:Users|home)/[A-Za-z0-9_.-]+/|[A-Za-z]:\\Users\\[^\\\s]+'),
        'private key material': re.compile(r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----'),
        'credential-bearing URL': re.compile(r'https?://[^/\s:@]+:[^/\s@]+@'),
        'email address': re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b'),
        'private network address': re.compile(r'\b(?:10(?:\.\d{1,3}){3}|192\.168(?:\.\d{1,3}){2}|172\.(?:1[6-9]|2\d|3[01])(?:\.\d{1,3}){2})\b'),
    }
    for path in documents:
        rel = path.relative_to(root)
        content = path.read_text(encoding='utf-8')
        if not content.startswith('# '):
            errors.append(f'{rel}: missing document title')
        fences = re.findall(r'^```', content, re.M)
        if len(fences) % 2:
            errors.append(f'{rel}: unbalanced code fences')
        for label, pattern in patterns.items():
            if pattern.search(content):
                errors.append(f'{rel}: potential disclosure ({label})')
        for token in deny_tokens:
            if token and token.casefold() in content.casefold():
                errors.append(f'{rel}: prohibited source identifier')
        # This kit uses simple inline links, with no nested parentheses or reference links.
        prose = re.sub(r'^```[^\n]*\n.*?^```[^\n]*$', '', content, flags=re.M | re.S)
        for target in re.findall(r'!?\[[^\]\n]*\]\(([^)\n]+)\)', prose):
            parsed = urlsplit(target.strip('<>'))
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            destination = (path.parent / unquote(parsed.path)).resolve()
            if not destination.is_relative_to(root):
                errors.append(f'{rel}: local link leaves the project')
            elif not destination.exists():
                errors.append(f'{rel}: broken local link: {target}')
    english = {p.relative_to(root) for p in documents if p.relative_to(root).parts[0] != 'zh-CN'}
    chinese = {p.relative_to(root / 'zh-CN') for p in documents if p.relative_to(root).parts[0] == 'zh-CN'}
    for missing in sorted(english - chinese):
        errors.append(f'zh-CN/{missing}: missing translation')
    for orphan in sorted(chinese - english):
        errors.append(f'{orphan}: missing English counterpart')
    for rel, pattern, expected in [
        (Path('docs/standard.md'), r'^## (A\d{2})\b', [f'A{i:02}' for i in range(1, 13)]),
        (Path('docs/quality-gates.md'), r'^\| (G\d)\b', [f'G{i}' for i in range(8)]),
    ]:
        for locale in (Path('.'), Path('zh-CN')):
            path = root / locale / rel
            found = re.findall(pattern, path.read_text(encoding='utf-8'), re.M) if path.exists() else []
            if found != expected:
                errors.append(f'{locale / rel}: missing, duplicate, or reordered rule identifiers')
    license_path = root / 'LICENSE'
    if not license_path.exists() or not license_path.read_text(encoding='utf-8').startswith('MIT License\n'):
        errors.append('LICENSE: missing MIT license')
    return documents, errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--deny-token', action='append', default=[], help='Additional private identifier; never stored in the kit')
    args = parser.parse_args()
    root = args.root.resolve()
    if not root.is_dir():
        parser.error('project directory does not exist')
    documents, errors = check(root, args.deny_token)
    if errors:
        for error in errors:
            print(f'FAIL: {error}')
        return 1
    print(f'PASS: {len(documents)} Markdown documents; locale file pairs, A01–A12, G0–G7, local links, structure, MIT license, and selected disclosure patterns.')
    print('Limits: no semantic translation proof, comprehensive secret scan, architecture review, or application gate enforcement.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
