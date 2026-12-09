# Installer Security Model — V3.2.0 Maintenance Line

This document defines what the built-in Python installer protects, what its tests prove, and what remains outside its security boundary.

## Protected assets

- Files and directories inside the source repository.
- Existing Agent Skills files at the selected project or global install roots.
- Existing user content that must not be overwritten without `--force`.
- Existing backup files created by previous forced installations.

## Threat model

The installer treats repository contents, pre-existing destination trees, and filesystem entries as potentially hostile. It must not follow symlinks supplied inside the source tree or destination path, write outside the selected trusted root, silently replace an existing backup, or leave a partially replaced set of files after an ordinary caught installation error.

The installer is not a privilege boundary against another process running as the same operating-system user. A hostile process with equivalent filesystem permissions may race path validation and filesystem mutation.

## Enforced controls

1. **Source containment:** required skill files and support directories must be regular, non-symlinked paths. Nested support-tree symlinks and non-regular entries are rejected.
2. **Destination containment:** every existing component between the selected trusted root and the destination is checked. Symlinks and non-directory parent components are rejected.
3. **Preflight-before-write:** all source and destination entries are checked before the first destination is created or changed.
4. **No implicit overwrite:** conflicts fail unless `--force` is explicit.
5. **Unique backups:** forced replacements create exclusive, uniquely suffixed timestamped backups; existing backups are never overwritten.
6. **Atomic file replacement:** each file is written to a temporary file in its destination directory and replaced with an atomic rename.
7. **Exception rollback:** the installer journals touched destinations and restores backups or removes newly created files if a caught installation failure occurs.
8. **Dry-run isolation:** dry-run returns the plan without creating destination directories or files.

## Adversarial test coverage

The installer test suite covers:
- Source file symlink rejection.
- Destination-root and nested-destination symlink rejection.
- Non-directory install-root rejection.
- Preflight conflict behavior across multiple agent roots.
- Unique backup creation on repeated forced installs.
- Injected write failure during a forced install and restoration of all touched files.
- First-install and multi-target planning behavior.
- Dry-run non-mutation.

The UI linter regression suite separately covers nested-function returns and yields, nested `for`/`while`/`repeat` breaks, outer-loop breaks, yields inside outer-loop conditionals, and tween/connection cleanup ownership constrained to the owning function while permitting nested cleanup closures.

## Explicit limitations

- **Power loss / process termination:** exception rollback cannot run if the process is killed, the machine loses power, or the filesystem becomes unavailable. There is no durable cross-directory transaction journal or automatic crash-recovery command.
- **Same-user TOCTOU:** validation and writes are separate filesystem operations. A hostile process with the same user permissions may race a path after validation. Use a trusted, non-shared project directory.
- **Filesystem semantics:** atomic replacement and metadata preservation depend on the host filesystem and operating system. CI must exercise the supported platforms.
- **Runtime agent behavior:** installer tests do not prove that every AI agent discovers or interprets the installed skill correctly.
- **Roblox Studio runtime:** no installer or static-linter test proves live Studio MCP binding, correct PlaceId targeting, UI rendering, multiplayer behavior, or game performance.

## Operational requirements

- Prefer the official Skills CLI for broad agent discovery; use the Python installer when its explicit native target mapping is needed.
- Run `--dry-run` before a broad `--target all` installation.
- Never use `--force` against an untrusted or shared destination tree.
- Keep backups until the installed agent has been restarted and the expected five skill IDs and reference files have been verified.
- Treat a failed rollback report as a blocking incident. Do not retry with `--force` until the destination and backups have been inspected.
