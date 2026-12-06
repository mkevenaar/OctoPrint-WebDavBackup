# Changelog

## 1.1.1 (unreleased)

### Changed

- Align packaging with OctoPrint's plugin template. Use setuptools with a minimal `setup.py` for license metadata on older setuptools versions and a `MANIFEST.in` that includes the settings template in built packages.
- Read the plugin version and description from package metadata and show the privacy policy link in OctoPrint's Plugin Manager.
- Use the host's existing OctoPrint installation by dropping OctoPrint from the package dependencies.

### Maintenance

- Document the `libxslt1.1` runtime dependency for affected `lxml` wheels on Raspberry Pi OS and OctoPi, including how to recover from `ImportError: libxslt.so.1`.
- Show skipped tests, expected failures, and unexpected passes in pytest's short summary.
- Update the package author and MIT copyright notice to reflect Maurice Kevenaar's maintenance.

## 1.1.0

### Changed

- Maintenance continues under Maurice Kevenaar (@mkevenaar), with credit to original author Erik de Keijzer (@edekeijzer).
- Support OctoPrint 2.x while retaining OctoPrint 1.x compatibility. Remove the retired `octoprint.server.user_permission` import.
- Replace legacy `setup.py` packaging with `pyproject.toml` and isolated source and wheel builds.
- Use the maintained repository for installation, update checks, and support. Use `develop` for the development update channel.
- Enable template auto-escaping ahead of OctoPrint's upcoming default change.

### Fixed

- Ignore file-added events from printer and other nonlocal storage, and resolve local files through OctoPrint's file manager.
- Use POSIX paths for WebDAV destinations on all operating systems.
- Correct update-channel configuration, CI runner compatibility for Python 3.8 and 3.9, and the Renovate range strategy.

### Maintenance

- Add regression tests covering backup, timelapse, and filtered local-file uploads, upload failures, and template rendering.
- Add CI for OctoPrint 1.11.7 and 2.0.2, package validation, and release automation using GitTools Actions v5 and GitVersion 7.
- Add contribution, support, security, and privacy documentation.

### Upgrade notes

- Python 3.8 or later is required by the plugin. OctoPrint 2.0.2 requires Python 3.9 or later.
- To switch from the original repository, reinstall once using `https://github.com/mkevenaar/OctoPrint-WebDavBackup/archive/main.zip`. Later updates use the maintained repository.
- The connection-test button present in the original 1.0.0 tag is not available in this release. Connection checks occur when an upload is attempted.
