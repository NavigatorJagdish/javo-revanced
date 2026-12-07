"""Reject private paths and high-confidence secret markers without printing values."""
import argparse
import json
from pathlib import Path
import subprocess
import zipfile
from public_source_policy import private_path_reason, secret_markers

def inspect_entries(entries):
    findings = []
    count = 0
    for name, read in entries:
        count += 1
        reasons = []
        if reason := private_path_reason(name):
            reasons.append(reason)
        reasons.extend(secret_markers(read()))
        if reasons:
            findings.append({'path': name, 'categories': reasons})
    return {'filesChecked': count, 'findings': findings,
            'scope': 'Private publication paths and selected credential formats; not exhaustive secret detection or app security certification.'}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', type=Path)
    parser.add_argument('--report', type=Path)
    args = parser.parse_args()
    if args.archive:
        with zipfile.ZipFile(args.archive) as archive:
            report = inspect_entries((info.filename, lambda i=info: archive.read(i))
                for info in archive.infolist() if not info.is_dir())
    else:
        root = Path(__file__).resolve().parents[2]
        raw = subprocess.check_output(['git', 'ls-files', '-z'], cwd=root)
        if not raw:
            raise RuntimeError('No tracked files found; refusing an empty publication audit')
        names = raw.decode('utf-8').rstrip('\0').split('\0') if raw else []
        report = inspect_entries((name, (root/name).read_bytes) for name in names)
    encoded = json.dumps(report, indent=2) + '\n'
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(encoded, encoding='utf-8')
    print(encoded, end='')
    return int(bool(report['findings']))

if __name__ == '__main__':
    raise SystemExit(main())

