from importlib.metadata import distribution
from pathlib import Path
from unittest.mock import Mock, call

import pytest
from jinja2 import Environment, FileSystemLoader, StrictUndefined
from octoprint.events import Events
from octoprint.filemanager import FileDestinations

import octoprint_webdavbackup as plugin_module


@pytest.fixture
def plugin(monkeypatch):
    instance = plugin_module.WebDavBackupPlugin()
    values = instance.get_settings_defaults()
    values.update(server="https://webdav.example.test", upload_path="/backups")
    instance._settings = Mock(spec=["get"])
    instance._settings.get.side_effect = lambda path: values.get(path[0])
    instance._file_manager = Mock(spec=["path_on_disk"])
    instance._plugin_version = distribution("OctoPrint-WebDavBackup").version
    client = Mock()
    client.check.return_value = True
    client.free.return_value = 1024
    factory = Mock(return_value=client)
    monkeypatch.setattr(plugin_module, "Client", factory)
    return instance, values, client, factory


@pytest.fixture
def backup(tmp_path):
    source = tmp_path / "backup.zip"
    source.write_bytes(b"backup contents")
    return source


def test_backup_upload_moves_temporary_file_before_removing_local_copy(plugin, backup):
    instance, values, client, _ = plugin
    values["remove_after_upload"] = True

    instance.on_event("plugin_backup_backup_created", {"path": str(backup), "name": backup.name})

    client.assert_has_calls([
        call.upload_sync(remote_path="/backups/backup.zip.tmp", local_path=str(backup)),
        call.move(remote_path_from="/backups/backup.zip.tmp", remote_path_to="/backups/backup.zip", overwrite=False),
    ])
    assert not backup.exists()


def test_failed_upload_preserves_local_backup(plugin, backup):
    instance, values, client, _ = plugin
    values["remove_after_upload"] = True
    client.upload_sync.side_effect = RuntimeError("Upload failed")

    instance.on_event("plugin_backup_backup_created", {"path": str(backup), "name": backup.name})

    client.move.assert_not_called()
    assert backup.exists()


def test_unreachable_webdav_preserves_local_backup(plugin, backup):
    instance, values, client, _ = plugin
    values["remove_after_upload"] = True
    client.check.return_value = False

    instance.on_event("plugin_backup_backup_created", {"path": str(backup), "name": backup.name})

    client.upload_sync.assert_not_called()
    assert backup.exists()


def test_insufficient_remote_space_does_not_upload(plugin, backup):
    instance, values, client, _ = plugin
    values["check_space"] = True
    client.free.return_value = 1

    instance.on_event("plugin_backup_backup_created", {"path": str(backup), "name": backup.name})

    client.upload_sync.assert_not_called()
    assert backup.exists()


@pytest.mark.parametrize("storage", ["sdcard", "printer", "remote"])
def test_nonlocal_file_events_are_ignored(plugin, storage):
    instance, values, _, factory = plugin
    values["upload_other"] = True

    instance.on_event(Events.FILE_ADDED, {"storage": storage})

    instance._file_manager.path_on_disk.assert_not_called()
    factory.assert_not_called()


@pytest.mark.parametrize("preserve_path, destination", [
    (False, "/models/model.gcode"),
    (True, "/models/project/model.gcode"),
])
def test_local_file_upload_uses_storage_path_and_preserves_source(plugin, tmp_path, preserve_path, destination):
    instance, values, client, _ = plugin
    source = tmp_path / "model.gcode"
    source.write_text("G28\n", encoding="utf-8")
    instance._file_manager.path_on_disk.return_value = str(source)
    values.update(upload_other=True, upload_other_path="/models", upload_other_full_path=preserve_path, remove_after_upload=True)

    instance.on_event(Events.FILE_ADDED, {
        "storage": FileDestinations.LOCAL,
        "path": "project/model.gcode",
        "name": "model.gcode",
        "type": ["machinecode", "gcode"],
    })

    instance._file_manager.path_on_disk.assert_called_once_with(FileDestinations.LOCAL, "project/model.gcode")
    client.upload_sync.assert_called_once_with(remote_path=destination + ".tmp", local_path=str(source))
    client.move.assert_called_once_with(remote_path_from=destination + ".tmp", remote_path_to=destination, overwrite=True)
    assert source.exists()


def test_filtered_local_file_is_not_uploaded(plugin):
    instance, values, _, factory = plugin
    values["upload_other"] = True

    instance.on_event(Events.FILE_ADDED, {
        "storage": FileDestinations.LOCAL, "path": "notes.txt", "name": "notes.txt",
    })

    instance._file_manager.path_on_disk.assert_not_called()
    factory.assert_not_called()


@pytest.mark.parametrize("event, enabled_setting, payload", [
    (Events.MOVIE_DONE, "upload_timelapse_video", {"movie": "source", "movie_basename": "timelapse.mp4"}),
    (Events.CAPTURE_DONE, "upload_timelapse_snapshots", {"file": "source"}),
])
def test_timelapse_events_upload_to_configured_folder(plugin, tmp_path, event, enabled_setting, payload):
    instance, values, client, _ = plugin
    source = tmp_path / ("snapshot.jpg" if event == Events.CAPTURE_DONE else "timelapse.mp4")
    source.write_bytes(b"timelapse")
    values.update(upload_timelapse_path="/timelapses", remove_after_upload=True)
    values[enabled_setting] = True
    payload = {key: str(source) if value == "source" else value for key, value in payload.items()}

    instance.on_event(event, payload)

    client.upload_sync.assert_called_once_with(remote_path=f"/timelapses/{source.name}.tmp", local_path=str(source))
    assert source.exists() == (event == Events.CAPTURE_DONE)


def test_missing_remote_folders_are_created_from_root(plugin, backup):
    instance, values, client, _ = plugin
    values["upload_path"] = "/backups/nested/"
    client.check.side_effect = lambda path: path == "/"

    instance.on_event("plugin_backup_backup_created", {"path": str(backup), "name": backup.name})

    assert client.mkdir.call_args_list == [call("/backups"), call("/backups/nested/")]
    client.upload_sync.assert_called_once_with(remote_path="/backups/nested/backup.zip.tmp", local_path=str(backup))


def test_settings_template_renders_with_autoescaping(plugin):
    instance, _, _, _ = plugin
    template_directory = Path(plugin_module.__file__).parent / "templates"
    environment = Environment(
        loader=FileSystemLoader(str(template_directory)),
        autoescape=instance.is_template_autoescaped(),
        undefined=StrictUndefined,
    )
    environment.globals["_"] = lambda text: "<script>alert('unsafe')</script>" if text == "Server" else text

    rendered = environment.get_template("webdavbackup_settings.jinja2").render()

    assert "&lt;script&gt;" in rendered
    assert "<script>" not in rendered
    assert 'data-bind="value: settings.plugins.webdavbackup.server"' in rendered


def test_octoprint_entry_point_loads_plugin_and_update_hook():
    package = distribution("OctoPrint-WebDavBackup")
    entry_point = next(entry for entry in package.entry_points if entry.group == "octoprint.plugin" and entry.name == "webdavbackup")
    module = entry_point.load()
    module.__plugin_load__()
    instance = module.__plugin_implementation__
    instance._plugin_version = package.version

    hook = module.__plugin_hooks__["octoprint.plugin.softwareupdate.check_config"]
    release = hook()["webdavbackup"]

    assert isinstance(instance, plugin_module.WebDavBackupPlugin)
    assert release["current"] == package.version
    assert release["pip"].format(target_version="1.0.0") == "https://github.com/mkevenaar/OctoPrint-WebDavBackup/archive/1.0.0.zip"
