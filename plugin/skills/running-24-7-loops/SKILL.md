---
name: running-24-7-loops
description: "Manage a Streamloop video loop, its media library, playlists, play order, schedule and readiness. Use for Streamloop imports, uploads, troubleshooting and live changes. Standalone file editing and subtitles are outside this workflow."
---
# Running 24/7 loops

A **stream** (`stream_…`) loops its **video playlist**, with an optional **audio playlist** under it, to its **destinations**, now or on a schedule. It spends the workspace's credits while it runs.

## Set up a stream or edit an existing one

For an existing stream, look it up by name with `stream_list`, then get the exact video or audio playlist ID from `stream_get`. A readiness question needs only `stream_preflight_check { streamId }` and an explanation of the returned issues. Leave the stream unchanged. For edits, use only media the user has permission to import and broadcast. Respect provider terms and access controls. Never ask for private links, credentials or bypasses.

1. For a new loop, `stream_create { name, kind: "pre_recorded" }` returns `id`, `videoPlaylistId` and `audioPlaylistId`. Set quality and frame rate with `stream_update { id, quality: "q_1080p", framerate: "f_30", streamDuration: 0 }`. Zero duration runs until stopped.
2. Look for an existing copy with `upload_list { name?, type? }` and check the target playlist before importing again. Media preparation can use workspace credits.
   - **Public URL**. Call `upload_import_from_url { url }` for an authorized file or supported page. Use `maxHeight` if requested. Some video pages accept `startSeconds` and `endSeconds`. Direct links import the whole file. Poll `upload_get_import_job_state { id }` for `ready` or a failure. URL imports finish automatically.
   - **Local file**. If the client has a secure way to transfer the file, request `upload_get_upload_url { name, type, mimeType, fileSize }` with its exact byte count. PUT the file to `uploadUrl` with the matching Content-Type. For multipart uploads, PUT contiguous parts in order using `partSize` and the remaining bytes for the final part. Keep signed URLs out of messages, logs and documents. When secure transfer is unavailable, have the user upload through the Streamloop library and find the result with `upload_list`.
   - **Finish a direct upload**. After all PUTs call `upload_complete { id }`. If still `awaiting_upload`, verify the declared size and individual PUTs before retrying. Incomplete or mismatched multipart files stay pending. Oversized completed objects can be rejected and deleted. While processing, use read-only `upload_get_import_job_state`. Stop on failure and explain the reported reason.
3. Fill the playlist: `playlist_patch { playlistId, patch }`, a JSON Patch over the document `playlist_get { id }` answers (`version`, `items: [{ id, objectId, name, duration }]`). One operation per change:
   - add: `{ op: "add", path: "/items/-", value: { objectId: "obj_…" } }` (end) or `/items/<index>`;
   - remove: `{ op: "remove", path: "/items/<index>" }`;
   - reorder: `{ op: "move", from: "/items/<index>", path: "/items/<index>" }`;
   - swap media in place: `{ op: "replace", path: "/items/<index>", value: { objectId } }`;
   - guard: `{ op: "test", path: "/version", value: <version from playlist_get> }` first refuses the patch if someone edited the playlist since you read it.
   Always put the version check first. Operations apply in sequence as one atomic patch. Read back the playlist and verify the intended order. On `CONFLICT`, read it again before preparing a new patch.
4. A destination: skill streaming-to-destinations, then `stream_add_output { streamId, destinationId }`.
5. `stream_preflight_check { streamId }` lists every blocking issue with its fix (no destination, empty playlist, media still being analyzed, missing YouTube settings, not enough credits). Only after explicit confirmation, use `stream_start { streamId }` or schedule a broadcast. A refused start is `STREAM_NOT_READY` with the same issues. An accepted one is live within about a minute: `stream_get` shows `state` (`preparing`, `activating`, then `active`).

## Schedules (the rules that bite)
`stream_schedule { streamId, startAt, endAt? | durationSeconds?, repeat?, days?, restartGapSeconds? }` replaces any schedule the stream had.
- Every time carries the user's UTC offset: `2026-09-22T21:00:00-04:00`, never a bare local time (it is refused). The answer restates the window in UTC (`scheduledUTC`): read it back to the user in their own time.
- `repeat`: `none`; `daily` / `weekly` (the same session again, which needs `endAt` under 24 h after `startAt`; weekly `days` are the UTC weekdays of the start, so a Monday 9 pm Eastern start is a Tuesday in UTC); `restart` (run `durationSeconds`, at least 600, stop, wait `restartGapSeconds`, start again until stopped: "restart every 12 hours with a 30 s break" is `durationSeconds: 43200, restartGapSeconds: 30`).
- The offset is fixed, not a time zone: when the user's clocks change for daylight saving, the window moves an hour in their day. Say so.
- A schedule is refused like a start when the stream isn't ready. `stream_cancel_schedule { streamId }` removes it; a running session keeps going.

## Changing a live stream
A running stream keeps the playlist it started with. `playlist_patch` with `live: true` puts the edited playlist on air without stopping (new media may be prepared first). If the answer is `PARTIAL_FAILURE` (the edit was saved, the switch failed), don't send the patch again: send only `[{ op: "test", path: "/version", value: <its version> }]` with `live: true`. Check each tool before changing a live stream. Smart order changes can affect live playback even without a playlist patch.

## Play order

Check `playlist_get` and the parent stream before replacing an order. Applying, removing or revising a Smart order can affect live playback. Confirm the affected playlists and any live changes first. For sequential or shuffle playback, use `playlist_set_playing_order { playlistId, mode }` directly. Reuse an existing rule when it fits.

1. For a new Smart order such as “a jingle every five songs”, check `custom_order_list`. For a revision, read `custom_order_list { id }` and compare `playlistsCount` to the returned playlists. Review all affected streams. If only some are listed, explain the full count and review the rest in Streamloop before changing the shared rule.
2. Before **each** creation, revision or clarification, check `account_get.customOrderCreditsPerTurn`. Tell the user the current charge in workspace credits. Explain that an AI provider via OpenRouter receives the rule instructions, time zone and any relevant playlist item IDs, names, types and durations. Revisions can include the order's history and details from an assigned playlist. Get explicit approval for that turn before calling the tool. A question about price, sharing or how to write a rule needs no write.
3. Use `custom_order_create { name, intent, playlistId? }` only for an approved new rule. Pass a playlist ID only when the rule needs item details and the user approves sharing them. Omit it for general rules. Use `custom_order_refine { id, message }` for an approved revision. Send only the instruction needed. Never include private data unrelated to this order.
4. Check `status`. For `PENDING` or an uncertain result, check `custom_order_list` before considering a retry. For `MESSAGE` ask the question, then confirm the next charge. For `INVALID` or `FAILED` explain what happened. Avoid automatic paid retries. For `READY` check `playlistsUpdated` and `warnings` after a revision. Verify changes and flag any playlists still using old rules.
5. Creating a rule leaves it unapplied. Once approved, use `playlist_set_playing_order { playlistId, mode: "custom", customOrderId }` to apply it. Check `picks`, `warnings` and the resulting playlist.

## Finding, stopping, reusing
- `stream_list { status?, name? }` (`active`, `scheduled`, `inactive`), `stream_get { id }`.
- `stream_stop { streamId }` ends a run; nothing is deleted. A repeating schedule starts it again at its next window unless `cancelSchedule: true`.
- `stream_create_copy { id, name? }` copies settings, playlists, order, destinations and YouTube settings (not the schedule). `playlist_copy` fills an empty playlist from another.
- `stream_remove { id }` deletes a stopped stream with its playlists (media stays); `upload_remove { id }` deletes media no playlist uses.

## When it won't start, or stopped
`stream_preflight_check` before a start; afterwards `stream_get`: a failing or failed stream has `problem` with the `reason` and what to do. If credits are insufficient, `account_get` shows the balance and usage. Explain the limitation without offering a purchase. Errors carry a code (`STREAM_LIVE`, `IN_USE`, `CONFLICT`): act on it.

## Before acting

Confirm the stream, destinations, timing and credit use before a start, stop, schedule, cancellation or `live: true` edit. Explain the effect and obtain approval before removing or overwriting content. If the user only wants to prepare a draft, keep it off air and unscheduled.
