"""Check public files, paired docs and local links; optionally reachable history.

Heuristic checks complement contextual review. No file contents are printed on
failure. This is not a general-purpose secret detector or a security guarantee.
"""
import argparse
import ipaddress
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
EXCLUDED = {'.git', 'node_modules', '.pnpm-store', '__pycache__', 'dist', 'cache'}
PATTERNS = {
    'private key': r'-----BEGIN (?:OPENSSH |RSA |EC |DSA )?PRIVATE KEY-----',
    'GitHub credential': r'\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{30,})\b',
    'AWS access key': r'\b(?:AKIA|ASIA)[A-Z0-9]{16}\b',
    'SSH identity': r'\bssh-(?:ed25519|rsa)\s+[A-Za-z0-9+/]{30,}',
    'host fingerprint': r'SHA256:[A-Za-z0-9+/]{40,}',
    'personal Windows path': r'[A-Za-z]:[\\/]Users[\\/][^\s"\']+',
    'personal Linux path': r'/home/' + r'(?!example(?:/|\b))[^\s/"\']+',
    'DDNS inventory': r'\b[a-z0-9-]+\.(?:duckdns\.org|no-ip\.org)\b',
    'hardware address': r'\b(?:[0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}\b',
    'credential URL': r'https?://[^\s/@:]+:[^\s/@]+@',
}


def sensitive(text):
    hits = [name for name, pattern in PATTERNS.items() if re.search(pattern, text)]
    allowed = [ipaddress.ip_network(cidr) for cidr in
               ('127.0.0.0/8', '192.0.2.0/24', '198.51.100.0/24', '203.0.113.0/24')]
    for value in re.findall(r'(?<![\w.])(?:\d{1,3}\.){3}\d{1,3}(?![\w.])', text):
        try:
            address = ipaddress.ip_address(value)
        except ValueError:
            continue
        if str(address) != '0.0.0.0' and not any(address in net for net in allowed):
            hits.append('non-documentation IPv4')
    return sorted(set(hits))


def git(*args):
    return subprocess.check_output(['git', '-C', str(ROOT), *args])


def check(history=False):
    errors = []
    files = [p for p in ROOT.rglob('*') if p.is_file() and not EXCLUDED.intersection(p.relative_to(ROOT).parts)]
    for path in files:
        relative = path.relative_to(ROOT).as_posix()
        if path.suffix in {'.pem', '.key', '.dump', '.backup', '.pub'} or path.name.startswith('.env'):
            errors.append(f'{relative}: prohibited file type')
        data = path.read_bytes()
        if b'\0' in data:
            errors.append(f'{relative}: binary file needs explicit review')
            continue
        content = data.decode('utf-8')
        errors.extend(f'{relative}: {hit}' for hit in sensitive(content))
        if path.suffix != '.md':
            continue
        for link in re.findall(r'\]\(([^)\s]+)(?:\s+"[^"]*")?\)', content):
            if re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:', link) or link.startswith('#'):
                continue
            target = unquote(link.split('#', 1)[0]).split('?', 1)[0]
            resolved = (path.parent / target).resolve()
            if not resolved.is_relative_to(ROOT) or not resolved.exists():
                errors.append(f'{relative}: missing or escaping local link {target}')
    for lang, other in (('es', 'en'), ('en', 'es')):
        for path in (ROOT / 'docs' / lang).rglob('*.md'):
            if not (ROOT / 'docs' / other / path.relative_to(ROOT / 'docs' / lang)).is_file():
                errors.append(f'{path.name}: missing {other} counterpart')
    if history:
        repository = Path(git('rev-parse', '--show-toplevel').decode().strip()).resolve()
        if repository != ROOT:
            raise SystemExit('History scan requires an independent repository at the public root')
        objects = git('rev-list', '--objects', '--all').decode().splitlines()
        for line in objects:
            oid = line.split(' ', 1)[0]
            kind = git('cat-file', '-t', oid).decode().strip()
            if kind in ('blob', 'commit', 'tag'):
                content = git('cat-file', '-p', oid).decode('utf-8', errors='replace')
                errors.extend(f'history {oid[:12]}: {hit}' for hit in sensitive(content))
    if errors:
        raise SystemExit('\n'.join(errors))
    print(f'PASS: {len(files)} public files, local links, paired docs, sensitive patterns'
          + ('; reachable history scanned' if history else ''))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--history', action='store_true')
    check(parser.parse_args().history)
