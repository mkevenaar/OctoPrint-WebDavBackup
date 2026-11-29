# WebDAV Backup

[![Version](https://img.shields.io/badge/dynamic/json.svg?color=brightgreen&label=version&url=https://api.github.com/repos/mkevenaar/OctoPrint-WebDavBackup/releases&query=$[0].name)]()
[![Released](https://img.shields.io/badge/dynamic/json.svg?color=brightgreen&label=released&url=https://api.github.com/repos/mkevenaar/OctoPrint-WebDavBackup/releases&query=$[0].published_at)]()
![GitHub Releases (by Release)](https://img.shields.io/github/downloads/mkevenaar/OctoPrint-WebDavBackup/latest/total.svg)


This plugin will automatically upload a backup upon completion to your WebDAV storage, like Nextcloud.

See the [changelog](CHANGELOG.md) for release notes and upgrade information.

## Maintenance and credits

This plugin is now maintained by [Maurice Kevenaar (@mkevenaar)](https://github.com/mkevenaar) in [this repository](https://github.com/mkevenaar/OctoPrint-WebDavBackup).

WebDAV Backup was originally created and maintained by [Erik de Keijzer (@edekeijzer)](https://github.com/edekeijzer). Thank you, Erik, for creating this plugin and making it available to the OctoPrint community. This project continues his work from the [original repository](https://github.com/edekeijzer/OctoPrint-WebDavBackup), after he stepped down from maintenance.

The plugin remains available under the [MIT license](LICENSE), with the original copyright notice preserved.

## Prerequisites

### OctoPrint 1.5.0
OctoPrint 1.5.0 or later is required because of event support in the backup plugin. Both OctoPrint 1.x and 2.x are supported. CI checks OctoPrint 1.11.7 and 2.0.2.

### WebDAV storage
You need a working WebDAV storage solution, such as Nextcloud, to upload your backups to.

### Python 3
This plugin requires Python 3.8 or later. OctoPrint 2.0.2 requires Python 3.9 or later.

### libxml2-dev and libxslt1-dev (Raspberry Pi)
If pip needs to build _lxml_ from source, you will need the libxml2 and libxslt1 development packages. On Debian based operating systems, including Raspberry Pi OS, install them with _apt-get install libxml2-dev libxslt1-dev_. These packages are unnecessary when pip can use a pre-built wheel.

## Setup

Install via the bundled [Plugin Manager](https://docs.octoprint.org/en/master/bundledplugins/pluginmanager.html)
or manually using this URL:

    https://github.com/mkevenaar/OctoPrint-WebDavBackup/archive/main.zip

To switch an existing installation from the original repository, reinstall the plugin using this URL once. Subsequent update checks will use the maintained repository.

## Development

Packaging is configured in `pyproject.toml` and supports isolated builds without OctoPrint installed in the build environment. The plugin version is defined in `octoprint_webdavbackup/__init__.py` as `__plugin_version__`.

See [CONTRIBUTING.md](.github/CONTRIBUTING.md) for development setup, tests, packaging checks, and the release process.

## To-Do

- [X] ~~Develop this plugin~~
- [X] ~~Customizable filenames~~
- [X] ~~Create folders per year and/or month~~
- [ ] Improve error handling, display messages in UI
- [ ] Implement a connection test button

## Get Help

If you experience issues with this plugin or need assistance, please use the [issue tracker](https://github.com/mkevenaar/OctoPrint-WebDavBackup/issues).
