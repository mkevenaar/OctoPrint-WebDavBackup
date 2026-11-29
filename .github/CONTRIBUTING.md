# Contributing to OctoPrint-WebDavBackup

Thank you for helping improve OctoPrint-WebDavBackup. Bug reports, documentation fixes,
tests, and code changes are welcome.

## Before you start

- Search the existing issues before opening a new one.
- Use the issue forms and include the requested OctoPrint, plugin, and Python
  versions.
- Discuss substantial behavior changes in an issue before investing in an
  implementation.
- Report security vulnerabilities privately as described in
  [SECURITY.md](SECURITY.md).
- Never include a WebDAV password, app password, API key, or other secret in an issue, log,
  screenshot, commit, or pull request.

## Development setup

Create a virtual environment with `python -m venv .venv` and activate it using
the command for your operating system. Then install an OctoPrint version and
the plugin's test dependencies:

```shell
python -m pip install --upgrade pip
python -m pip install "OctoPrint==2.0.2"
python -m pip install -e ".[test]"
```

Run the test suite:

```shell
python -m pytest
python -m pip check
```

To validate the distributable packages:

```shell
python -m pip install build twine
python -m build
python -m twine check dist/*
```

CI tests OctoPrint 1.11.7 on Python 3.8 and OctoPrint 2.0.2 on Python 3.9,
3.13, and 3.14. Python 3.8 and 3.9 use Ubuntu 24.04; Python 3.13 and 3.14 use
Ubuntu 26.04. Tests use the installed OctoPrint APIs and mock WebDAV requests,
so a WebDAV server or printer is not required.

## Making changes

1. Fork the repository and create a focused branch from `develop`.
2. Follow the existing Python and template conventions.
3. Add or update tests for behavior changes.
4. Update documentation when configuration, compatibility, or privacy behavior
   changes.
5. Run the tests and `git diff --check` before submitting your work.

Keep commits focused and write an imperative summary, for example:
`Handle nonlocal file storage events`.

## Pull requests

Open pull requests against `develop`. Explain the problem and solution, link any
related issue, and list the verification you performed. The CI workflow must
pass before a change is merged.

By participating in this project, you agree to follow the
[Code of Conduct](CODE_OF_CONDUCT.md).

## Releases

1. Set `__plugin_version__` in `octoprint_webdavbackup/__init__.py` to the next
   release version, update `CHANGELOG.md`, and commit the changes. Packaging
   reads this same version value.
2. Create the matching GitHub milestone and assign the relevant issues and pull
   requests so GitReleaseManager can generate release notes.
3. Push a `release/<version>` branch. CI must pass, and the release workflow
   checks that the plugin version matches GitVersion's `majorMinorPatch` output.
4. The workflow validates the source and wheel builds, then publishes the
   repository ZIP from that exact commit with GitReleaseManager.
