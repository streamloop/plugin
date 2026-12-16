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

## Smart order

Use `playlist_set_playing_order` directly for sequential or shuffle. Check the playlist and its stream first. Applying, removing or revising a rule can change live playback. Confirm the affected playlists and live changes before acting.

1. Check `custom_order_list` for an existing rule. For revisions, read it by `id` and check every assigned stream. If `playlistsCount` exceeds the list, report the gap and wait for a full review in Streamloop.
2. Before **each** creation, revision or clarification, check `account_get.customOrderCreditsPerTurn` and quote the charge. An AI provider via OpenRouter receives instructions, time zone and any relevant playlist item IDs, names, types and durations. Revisions can include the order's history and details from an assigned playlist. Get explicit approval for the charge and sharing.
3. Use `custom_order_create` for a new rule. Include `playlistId` only when needed and approved. Use `custom_order_refine` for a revision. Send only the requested instruction.
4. Check `status`. For `MESSAGE` relay the question. For `INVALID` or `FAILED` explain the issue. For `PENDING` or an uncertain result, read the order again. Never retry a paid request automatically.
5. For `READY` compare the saved rules with the request. After a revision, check `playlistsUpdated` and `warnings`. Creation leaves a rule unapplied. Once approved, apply it with `playlist_set_playing_order` in `custom` mode and verify `picks` and `warnings`.

## Schedules

Times carry the user's UTC offset; read `scheduledUTC` back in the user's time. The offset is fixed, so after a daylight-saving change the window moves an hour in their day: name the exact shifted local time (a `-05:00` 9 pm start runs at 10 pm once clocks go forward). Weekly `days` are UTC weekdays of the start.

## Destinations

- RTMP destinations are added privately in the dashboard (**Add destination**). Never take a key in chat; if one was pasted, recommend rotating it.
- YouTube: confirm the channel with the user before creating the destination.
- Add, enable or unlink outputs on a stopped stream. While live, `stream_toggle_output` can take one of several outputs off air.
- Ask for `madeForKids` rather than guess. Changing `runBackupStream` while live changes YouTube delivery: confirm first.
