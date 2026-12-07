"""Conservative publication checks. Findings never contain credential values."""
from pathlib import PurePosixPath
import re

PRIVATE_ROOTS = frozenset({'tools', 'inputs', 'private', 'secrets', 'backups',
    'deliverables', 'apks', '.agents', '.codex', '.aws', '.azure', '.gcloud', '.ssh', '.gnupg'})
PRIVATE_NAMES = frozenset({'local.properties', 'key.properties', '.git-credentials',
    '.npmrc', '.pypirc', '.netrc', 'id_rsa', 'id_dsa', 'id_ecdsa', 'id_ed25519',
    'service-account.json', 'service_account.json', 'credentials.json',
    'token.json', 'cookies.txt', 'cookies.sqlite'})
PRIVATE_SUFFIXES = frozenset({'.jks', '.keystore', '.p12', '.pfx', '.pkcs12',
    '.jceks', '.key', '.dpapi'})
MARKERS = (
    ('private-key', re.compile(r'-----BEGIN (?:RSA |EC |DSA |OPENSSH |ENCRYPTED )?PRIVATE KEY-----')),
    ('github-token', re.compile(r'\b(?:gh[pousr]_[A-Za-z0-9]{36,255}|github_pat_[A-Za-z0-9_]{40,255})\b')),
    ('aws-access-key', re.compile(r'\b(?:AKIA|ASIA)[A-Z0-9]{16}\b')),
    ('google-refresh-token', re.compile(r'\b1//[A-Za-z0-9_-]{40,}')),
)

def private_path_reason(name):
    path = PurePosixPath(name.replace('\\', '/'))
    parts = tuple(p.lower() for p in path.parts)
    if path.is_absolute() or '..' in parts:
        return 'unsafe-path'
    if parts and parts[0] in PRIVATE_ROOTS:
        return 'private-root'
    if parts[:2] == ('assets', 'references'):
        return 'original-reference'
    if any(p in {'.aws', '.azure', '.gcloud', '.ssh', '.gnupg'} for p in parts):
        return 'credential-directory'
    if parts and (parts[-1] in PRIVATE_NAMES or parts[-1] == '.env' or parts[-1].startswith('.env.')):
        return 'private-configuration'
    if path.suffix.lower() in PRIVATE_SUFFIXES:
        return 'signing-or-credential-file'
    return None

def secret_markers(data):
    if data.startswith((b'\xff\xfe', b'\xfe\xff')):
        text = data.decode('utf-16', errors='replace')
    else:
        text = data.decode('utf-8', errors='replace')
    return [name for name, pattern in MARKERS if pattern.search(text)]
