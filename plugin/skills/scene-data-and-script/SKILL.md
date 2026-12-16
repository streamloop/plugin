---
name: scene-data-and-script
description: "Feeds a Streamloop scene: data tables from URLs, sheets, files or typed rows, formulas, live bindings, operator controls, the show script (schedules, reactions to data, feeds and buttons), and media sources such as RTMP/SRT feeds, IP cameras, files, playlists, music beds and fallbacks. Use for \"show the score\", \"import this sheet\", \"every 10 minutes\", \"add a button\", \"when the feed drops\", \"where does OBS stream to\" on a Streamloop scene."
---
# Scene data and script

Read the matching `types/*` and `source/<kind>` before writing. Layout and publishing: building-scenes. Confirmation rules: the streamloop skill.

For a graphic driven by these rows, follow the visual workflow in building-scenes, including the shared data design guides. For a table-only edit, check the rows directly.

## Tables

- Fetched JSON: set the table without `pick`, read the shape in the answer, then `merge` a `pick` until the rows are right. Fetches run from Streamloop's servers, so CORS doesn't matter.
- A private Google Sheet: the error names a service account. Ask the operator to share the sheet with it (Viewer), then set again.
- Private sources and API keys are configured by the operator in Studio, never through chat or tool arguments.
- Bind existing columns directly, formatting in the binding. Write a formula only for a new shape (filter, sort, page, join). Formulas can't use `Date`, `JSON`, network or randomness; handle an empty result before reading row 0.
- A live reading (weather, prices, scores from a feed) goes on air with the time it was observed, so viewers can tell stale data. Use the row's observation time (NOAA METAR: `obsTime`, Unix seconds, UTC), not report or receipt time, and check it against the row before publishing.
- When data is missing, hide the layer or show the last value with its time. Never put notes to the operator ("playlist is empty") in a frame; put them in your answer.

## Controls and script

- Most controls need no script. Declare `control/<id>` and bind `controls.<id>` in the frame. Write a handler only for a button or a value that changes state.
- `script/state.ts` holds the `State` type, with a doc comment on each field. Set it before `script/show.ts`, and give new fields a value in `onStart`; a running show takes them from there.
- Each handler kind exists once: add a trigger and a branch to the existing one. Edit with one `merge` text edit per call.
- Only schedules are declared, in `triggers`. Cron has six fields, seconds first. There is no sleep: "two minutes of news at the top of the hour" is two triggers. For "30 s after going live", tick often and compare `show.now` with `show.liveSince`.
- IDs in handlers are bare (`goFrame("live")`, `e.source === "cam"`).

## Media sources

- A feed returns to `waiting` when the encoder disconnects normally; `down` is a fault. Branch on `status !== "live"`, not on `down`.
- A designed "back soon" card is a frame branch: `{sources.cam.status === "live" ? <Video source="cam" …/> : <Stack …>…</Stack>}`. A source `fallback` only gives a plain slate.
- Keep the literal `<Video source="…">` in the frame even while a fallback branch shows: a status expression alone doesn't start the feed. A take waits up to 5 s for sources unless the frame was cued (`goFrame(id, { prepare: true })`).
- Stream keys and camera addresses or passwords are created by the operator in the source's settings in Studio; you never see them. Guest browser cameras (`camera`) aren't available yet: guests publish to an rtmp or srt source.
- A scene playlist source is created only in Studio. Then `source/playlist/<id>` names its `pl_…`, and `playlist_patch` fills it from `upload_list`.
- `duck` lowers a music bed only under camera sources, which Streamloop doesn't offer yet, so give a bed under a feed a low `volume`. The same file source in two frames keeps playing across the cut.
