---
name: running-loops
description: "Runs a Streamloop 24/7 video loop: importing and uploading media, editing playlists and play order, schedules, readiness, saved destinations and YouTube broadcast settings. Use for Streamloop imports, playlists, schedules, go-live checks, destinations, multistreaming and live changes to a running loop."
---
# Running loops

A loop plays its video playlist (and optional audio playlist) to its linked destinations, now or on a schedule, and spends credits while it runs. Confirmation rules: the streamloop skill.

- A "can it go live" question needs only `stream_preflight_check` and an explanation of each issue; change nothing.
- Check `upload_list` and the target playlist before importing again.
- Direct upload: PUT parts in order, then `upload_complete`. Keep signed URLs out of messages; without a secure way to send the file, have the user upload in the Streamloop library.
- Start every `playlist_patch` with the `/version` test so a concurrent edit is refused; on `CONFLICT`, read again and rebuild the patch.
- Rule-based order ("a jingle every 5 songs"): `custom_order_create` with the `playlistId`. A `MESSAGE` status is a question for the user.
- A schedule's UTC offset is fixed, so after a daylight-saving change the window moves an hour in the user's day: name the shifted local time (a `-05:00` 9 pm start runs at 10 pm once clocks go forward). Read `scheduledUTC` back in the user's time.
- RTMP destinations are added privately in the dashboard (**Add destination**). Never take a key in chat; if one was pasted, recommend rotating it.
- YouTube: confirm the channel with the user before creating the destination. Changing `runBackupStream` while live changes YouTube delivery: confirm first.
