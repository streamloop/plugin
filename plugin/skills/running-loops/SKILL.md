---
name: running-loops
description: "Runs a Streamloop 24/7 video loop: importing and uploading media, editing playlists and play order, schedules, readiness, saved destinations and YouTube broadcast settings. Use for Streamloop imports, playlists, schedules, go-live checks, destinations, multistreaming and live changes to a running loop."
---
# Running loops

A loop plays its video playlist (and optional audio playlist) to its linked destinations, now or on a schedule, and spends credits while it runs. Confirmation rules: the streamloop skill.

- For readiness, identify the stream and run `stream_preflight_check`. Explain each current blocker and how to resolve it. A linked YouTube destination may still need a title or audience selection. Leave the stream unchanged.
- Check `upload_list` and the target playlist before importing again.
- For attached audio or video, follow the streamloop attachment steps. Verify the ready file matches the playlist kind, then add its `id` as `objectId`. Read back the playlist and check the position and count. Images belong in scenes or thumbnails.
- Direct upload: PUT parts in order, then `upload_complete`. Keep signed URLs out of messages; without a secure way to send the file, have the user upload in the Streamloop library.
- Start every `playlist_patch` with the `/version` test so a concurrent edit is refused; on `CONFLICT`, read again and rebuild the patch.
- Rule-based order ("a jingle every 5 songs"): `custom_order_create` with the `playlistId`. A `MESSAGE` status is a question for the user.
- Use the user’s explicit time zone or offset first. When no zone is given, check `settings_read` and confirm the date, local time, named zone and UTC offset before scheduling. Clarify a missing or repeated hour at a daylight saving transition. A schedule uses a fixed UTC offset, so a 9 pm start at `-05:00` runs at 10 pm once clocks go forward. Read `scheduledUTC` back in the user’s time.
- YouTube: confirm the channel with the user before creating the destination. Changing `runBackupStream` while live changes YouTube delivery: confirm first.
