# Google Drive: getting the letter and putting the translation back

Tested 2026-11-29 with the `workspace-mcp` Google Workspace MCP server (tools `get_drive_file_download_url`,
`create_drive_file`), running remotely behind an MCP gateway, on a file in a Shared Drive.

## Download

| Route | Works when | Notes |
|---|---|---|
| MCP `get_drive_file_download_url` | the MCP server runs on the same machine as the agent | Over HTTP it returns a temporary URL on the **server's** host (e.g. `http://localhost:8000/attachments/<uuid>`). When the server is remote, that URL is unreachable from the agent's machine |
| `rclone backend copyid <remote>: <file_id> <dir>/` | an rclone Drive remote is configured (for a Shared Drive: a remote with that `team_drive`) | Fetches by file ID, keeps the original filename. The route that worked on 2026-11-29 |
| MCP `get_drive_file_content` | always | Text only (server-side pypdf). Last resort: no page images, RTL order not guaranteed |

Set the preferred route in config: `drive.download` = `"mcp"` or `"rclone"`, plus `drive.rclone_remote`.

## Upload next to the original

Find the original's parent folder ID (from the file's metadata, or the folder the user named) and create the new
file there with `create_drive_file(file_name=<original stem>-en.pdf, folder_id=<parent>, mime_type="application/pdf", ...)`.
Shared Drive folders work with the folder ID alone.

Ways to hand over the bytes, best first:

1. **`fileUrl`**: the Drive server fetches an `https://` URL. Put the PDF at a short-lived URL first: any presigned
   S3/R2/MinIO GET URL works (expiring object, 1 hour link). Configure the command in `drive.stage_command`; it must
   print JSON with a `url` field (and optionally a `cleanup` command to run after the upload). Delete the object once
   Drive has it.
2. **`base64_content`** (+ `content_mime_type`, `base64_sha256`): no staging needed, but the whole file passes through
   the agent's context (a 50 KB PDF is ~67 KB of base64). Fine for one small letter, not for batches.
3. **`rclone copyto <file> "<remote>:<name>" --drive-root-folder-id <folder_id>`**: if rclone has write access.

`file://` URLs are refused when the server is remote. Tell the user, in one line, before staging: the file leaves
their machine for the staging bucket.

## Verify

Download the uploaded file again (rclone `copyid` or the MCP) and compare SHA-256 with the local PDF. A
"Successfully created" reply only says Drive made a file, not that it holds the right bytes.
