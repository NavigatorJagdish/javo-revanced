# Public source and private owner data

The Javo repository stays public. Published licensed source can be read, cloned and
redistributed under its applicable licenses. Public visibility cannot provide
copy prevention. Keep copyright and attribution notices with corresponding source;
do not represent a fork or modified APK as an official Javo release.

## Material that stays private

- APK signing keys, passwords, access tokens, cookies, OAuth refresh tokens and
  service-account credentials.
- Original briefs and reference uploads, owner notes, private account/device data,
  raw support logs and machine configuration.
- Recovery archives and unpublished business or automation credentials.

Keep owner material under the ignored `private/`, `inputs/`, `tools/` or `backups/`
directories, or outside this checkout. Ignoring a path does not remove files that
were already committed and is not encryption or an access-control mechanism.
Use private storage with appropriate access controls for backup and signing keys.
Never put secrets in website JavaScript: every delivered asset is public.

## Material that remains available

Corresponding Manager/Core source, Javo modifications, build scripts, dependency
and license notices, approved artwork, installation instructions, release hashes
and sanitized verification summaries remain public. See [licensing](LICENSING.md).
An APK signature or checksum is public verification data, not a private signing key.

## Automatic checks

The `Public source privacy checks` workflow checks tracked file paths and selected
credential formats on pushes and pull requests, without printing matched values.
The source packager also filters private paths and refuses selected credential
markers before creating a distributable archive. These checks are conservative
and limited; they do not prove the absence of all secrets or certify app security.
Run them before publishing:

```sh
python infrastructure/scripts/audit-public-source.py
python -m unittest discover -s tests -p 'test_public_source_policy.py' -v
python -m unittest discover -s tests -p 'test_source_package.py' -v
```

## Review on 2026-11-24

The reviewed main revision was `351120fb10057dd6c5b3410d1b62a1e3e2db4e16`.
Main's tracked paths contained none of the five historical original-input files.
Those five files remain reachable from ten older release tags and Git history.
Two unmasked commit email identities occur in 57 commits. No email values or
original inputs are reproduced in this report. The existing alpha.13/alpha.14 and
Core javo.6 source ZIPs use private-input filtering; older alpha.1-alpha.8 uploaded
source ZIP assets had previously been withdrawn. Automatic GitHub tag archives
are a separate history exposure and remain unresolved.

A redacted Gitleaks 8.30.1 history scan returned 29 candidate findings, including
inherited upstream API-key-like constants, public certificate/hash records and
source expressions. This is not 29 confirmed leaked owner credentials. No owner
signing key or GitHub/AWS credential was identified by the selected-format checks.
Provider-side credential validity and GitHub private security-alert state have not
been established by that local scan.

History cleanup requires a separately reviewed rewrite of affected branches/tags
and masked owner commit identities. That changes commit hashes and release tag
targets, so preserve source/build provenance and a private recovery backup first.
It does not erase existing downloads, clones, forks, cached commit URLs or other
people's copies. Rotate any genuinely exposed credential; GitHub Support may be
needed for residual sensitive-data references. This review does not claim that
historical exposure has already been removed.

Reference: [GitHub sensitive-data removal guidance](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository).
