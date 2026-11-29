# Privacy Policy

OctoPrint-WebDavBackup uploads files directly from your OctoPrint installation to the WebDAV server configured by the OctoPrint administrator, such as a Nextcloud instance.

The plugin transfers the following data:

- Backup archives whenever OctoPrint creates a backup while the plugin is enabled
- Completed timelapse videos, enabled by default, and timelapse snapshots when separately enabled
- Newly added local files matching the configured filters, such as G-code or STL files, when uploading other files is enabled

Uploads include file contents, filenames, and destination paths. Backup archives may contain sensitive configuration, credentials, or other personal data, depending on their contents and exclusions. The plugin does not redact file contents or add file encryption before uploading them.

The WebDAV server address, username, password, and upload settings are stored in the local OctoPrint configuration. The password is stored in plain text and is used to authenticate requests to the configured server. Use an app-specific password where supported and protect access to your OctoPrint configuration and backups.

Transport encryption depends on the configured server URL. Use HTTPS to encrypt transfers in transit. Server certificate verification is enabled by default but can be disabled in the plugin settings.

The WebDAV server operator receives the uploaded data and can observe connection information, such as the source IP address. Access to uploaded files and their retention depend on the server's configuration and the operator's policies. The plugin does not operate an intermediary service or collect analytics. Uploaded files go to the configured WebDAV server.

OctoPrint's update tools contact GitHub to check for and download plugin releases. Installing dependencies may also contact Python package indexes. These requests are separate from WebDAV uploads.

OctoPrint logs may include local file paths, filenames, the configured server address, remote paths, and error details. Review and redact sensitive information before sharing logs in support requests.

Administrators can stop all uploads by disabling or uninstalling the plugin. Disabling optional timelapse or other-file uploads does not stop backup uploads. Disabling or uninstalling the plugin does not delete files already uploaded to the WebDAV server; manage those files on the server. If "Remove after upload" is enabled, the plugin deletes local backup archives and timelapse videos after successful upload. It does not delete local snapshots or other uploaded files through that option.
