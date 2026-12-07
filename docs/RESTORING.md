# Restore the Javo development project

## Public source

Clone the public repository, including its Git history:

```sh
git clone https://github.com/NavigatorJagdish/javo-revanced.git
cd javo-revanced
```

Alternatively download the source ZIP from the release page. A release ZIP is a
snapshot of that release; use the main branch for subsequent maintenance changes.
The source includes the Manager and Core forks, website, branding patches, build
scripts, tests and license notices. Proprietary YouTube APKs are not included.

On Windows, the upstream Android sources contain long paths. Prefer a short
destination and enable long-path handling for this clone:

```powershell
git -c core.longpaths=true clone https://github.com/NavigatorJagdish/javo-revanced.git C:\Javo
```

Follow [BUILDING.md](BUILDING.md) for Android dependencies and builds, and
[INSTALLATION.md](INSTALLATION.md) for installing the published APKs. Android SDKs,
JDKs, Gradle caches, generated builds and emulator disks are downloaded or recreated
as needed. GitHub source storage does not run the app or provide a development VM.

## Private recovery material

Public GitHub source is not a backup of owner signing keys, original project
inputs, account settings or private support records. Recover those separately from
an owner-controlled private backup. Never upload signing material or passwords to
the public repository, public releases, issues or Actions artifacts/caches.

To keep updates compatible with installed APKs, restore the existing signing
identity and verify its certificate fingerprint before signing. A fresh random
key cannot replace an existing app update key. A Windows DPAPI password file
alone may depend on the original Windows user/profile; verify a portable recovery
path before deleting that profile or the only remaining signing backup.

## Before removing a local workspace

1. Confirm the latest intended source revision is on GitHub and can be cloned.
2. Download the private backup again and verify its checksum and contents.
3. Test decryption and signing-key/certificate recovery. Keep the recovery password
   outside the workspace and preferably on a separate device or offline medium.
4. Preserve original private inputs and any unpublished work that cannot be rebuilt.
5. Keep a recovery receipt outside the directory being removed. Only treat local
   caches/SDKs/emulators as disposable when their versions can be recreated.

This guide is a recovery procedure, not a claim that every owner's private file
has already been backed up. Consult the owner's actual backup verification receipt.

