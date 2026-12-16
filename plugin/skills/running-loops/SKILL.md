---
name: running-loops
description: "Runs a Streamloop 24/7 video loop: importing and uploading media, editing playlists and play order, schedules, readiness, saved destinations and YouTube broadcast settings. Use for Streamloop imports, playlists, schedules, go-live checks, destinations, multistreaming and live changes to a running loop."
---
# Running loops

A loop plays its video playlist (and optional audio playlist) to up to five saved destinations, now or on a schedule, and spends credits while it runs. Confirmation rules: the streamloop skill.

## Readiness and starting

A "can it go live" question needs only `stream_preflight_check` and an explanation of each issue; change nothing.

## Media and playlists

- Check `upload_list` and the target playlist before importing again.
- Direct upload: declare the exact byte count, PUT parts in order, then `upload_complete`. Keep signed URLs out of messages. Without a secure transfer, have the user upload in the Streamloop library.
- `playlist_patch` takes JSON Patch over `playlist_get`. Put `{ op: "test", path: "/version", value }` first so a concurrent edit is refused. On `CONFLICT`, read again and rebuild the patch.
- A running stream keeps the playlist it started with; `live: true` swaps the edit onto air.
- Rule-based order ("a jingle every 5 songs"): `custom_order_create` with the `playlistId`. A `MESSAGE` status is a question for the user.

## Schedules

Times carry the user's UTC offset; read `scheduledUTC` back in the user's time. The offset is fixed, so after a daylight-saving change the window moves an hour in their day: name the exact shifted local time (a `-05:00` 9 pm start runs at 10 pm once clocks go forward). Weekly `days` are UTC weekdays of the start.

## Destinations

- RTMP destinations are added privately in the dashboard (**Add destination**). Never take a key in chat; if one was pasted, recommend rotating it.
- YouTube: confirm the channel with the user before creating the destination.
- Add, enable or unlink outputs on a stopped stream. While live, `stream_toggle_output` can take one of several outputs off air.
- Ask for `madeForKids` rather than guess. Changing `runBackupStream` while live changes YouTube delivery: confirm first.
