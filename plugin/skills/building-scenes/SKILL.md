---
name: building-scenes
description: "Builds, lays out, animates, previews, publishes or rolls back a Streamloop scene: frames, layers, lower thirds, tickers, components, custom web layers and live control. Use for any visual or structural work on a Streamloop scene stream, matching a reference picture, or changing what a running scene shows. Data tables, scripts and media feeds: scene-data-and-script."
---
# Building scenes

A scene (`scn_…`) is frames (one on air at a time) plus sources, components, controls and a script. You edit a **draft** that Studio users may have open: each edit appears to them, and a publish includes their concurrent edits. Viewers see nothing until `scene_publish`. Confirmation rules: the streamloop skill.

## Visual work

For new graphics or a redesign, read [typography](typography.md) and [brief](brief.md). To reproduce a screenshot use [match](match.md) instead of the original brief. For a data graphic, even from a URL alone, read [designing data](designing-data.md), [design defaults](design-defaults.md) and [one writer](one-writer.md) together before composing. If asked for both workflows, keep their frames independent and finish the original before inspecting the reference. For a small edit preserve the surrounding design.

## Workflow

1. `stream_get` gives a scene stream's `sceneId` (null means a video loop, which can't become a scene). New: `stream_create { kind: "scene" }`.
2. Read before writing: `scene_get { paths: ["types/frame", "frame/<id>"] }`. `types/*` and `element/<Type>` describe every prop, binding, helper and example for this scene; trust them over memory.
3. Write with `scene_set`. Guard edits with `basedOnVersionId` set to the path's `revision` from your last read or write. The integer publication `revision` can't guard an edit.
4. Check each frame once with `scene_get { path: "frame/<id>", as: "image" }`; fix the reported `issues` (cut-off text, title-safe, overlaps) and stop. Report only what the picture and its `drawn`/`notDrawn` lists show: a branch that isn't on screen in the preview (a fallback card while the feed is live) is unverified, so say so. Use `at` (ms) to see a moment of motion.
5. Publish only when asked. Check `scene_list_revisions` first. With no revisions, verify the draft and its streams before the first `scene_publish`. Otherwise compare with `state: "published"` and confirm the changes, including any concurrent edits.
6. Show the result with `scene_preview` and the Studio link, keeping its `#frame/…` fragment. After publishing, request `state: "published"` and verify the stream status with `stream_get`.

## After publishing

- After `scene_rollback_to_revision`, fix the draft's bad edits before the next publish.
- `scene_control_live` is the operator's Live panel: viewers see it at once.
- A value that changes often belongs in a table or control, not in republished code.

## Errors

A refused write changes nothing; fix every entry in `errors`, including ones "already in the draft". `CONFLICT`: read again and redo the change on what is there. `EDIT_NO_MATCH`: copy `old` from the stored code. `STALE_PUBLISH`: a newer publication exists, compare and ask before replacing it.

## Composing a frame

- A frame is the whole picture. An "overlay on the camera" means the feed is in the same frame, as `background={{ type: "video", source }}` or a Video layer underneath.
- Decide structure before coordinates. A Stack flows its children and ignores their x/y, so wrapping existing layers in one re-flows them. A Group or a fragment `<>…</>` keeps x/y.
- No right or bottom props: anchor with arithmetic (`x = 1920 - 96 - w`) or a full-frame Stack with `justify`/`align="end"`.
- Frame backgrounds take literal values only. For a token colour, put a full-frame Rect first.
- Text has no `background`: put a Rect or Stack behind it. Text is one line unless it has `width`; give growing text `width` and `maxLines`.
- An image URL in `src` is imported into the scene on set; the code then names the `uploads/…` file.
- Broadcast conventions at 1920×1080: title-safe 96 px left/right, 54 px top/bottom. Lower third at y ≈ 800–980, name 48–64 px bold. A crawl is a row Stack holding `<Ticker w="fill">`, never one long Text. Text over video sits on a panel. From a reference picture, scale it onto the frame first (1280×720 → ×1.5).
- Worked layouts (split screen, card wall, crawl, corner bug): [layouts.md](layouts.md).

## Motion

Keep motion for what changes. Entrances 300–600 ms, exits 150–250 ms. `change: "countUp"` works only on a Number. The frame's own entrance is its `transition` field beside `code`; staggered layer entrances are the frame's `motion` field.

## Components and web pages

Default to a component (`component/<Name>`): the scene's own elements, cheap and crisp on air. Its TSX has no imports, no `if`/`for`/`switch` and no `Math.*` or methods like `toFixed` (`number(v, "0")` rounds). `prop="name"` on an element makes that prop click-editable. Add one to an existing frame with a `merge` text edit on `</Frame>`, not a rewrite.

Use a web page (`source/web/<id>`, shown by a Video layer with `props`) only for rich CSS, SVG, charts, canvas or complex choreography, or when the user asks for HTML/React. It costs a browser on air. Imports: `react` and `motion/react` only, with no chart library. Write Tailwind class names in full; a class built at run time isn't generated. The page is exactly the layer's box with a transparent background, so fill it with `h-full w-full`. Two layers showing one web source share the first layer's props, so different props need another source.
