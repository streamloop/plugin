---
name: building-scenes
description: "Builds, lays out, animates, previews, publishes or rolls back a Streamloop scene: frames, layers, lower thirds, tickers, components, custom web layers and live control. Use for any visual or structural work on a Streamloop scene stream, matching a reference picture, or changing what a running scene shows. Data tables, scripts and media feeds: scene-data-and-script."
---
# Building scenes

A scene (`scn_…`) is frames (one on air at a time) plus sources, components, controls and a script. You edit a **draft** that Studio users may have open: each edit appears to them, and a publish includes their concurrent edits. Viewers see nothing until `scene_publish`. Confirmation rules: the streamloop skill.

## Visual design

Start with the relationship the viewer needs to see with the sound off. Use the brief's format, brand and language. Default to a single frame. Preserve the surrounding design on a small edit.

### Art direction

Choose the first thing a viewer should remember, then design the whole frame around it. Decide which element owns the space before writing JSX. Let the subject set the mood through type, proportion and colour. For a minimal news brief, frame the story with a prominent editorial headline in sentence case. Write it for a human viewer. Keep it concise and give it room before wrapping. Avoid stacking a kicker, title and subtitle that all say the same thing.

- For a comparison with a clear leader, a decisive result or a standout change, compose two distinct reads. First a freestanding display of the result, several times the label size, with its subject. Then the supporting comparison. A highlighted row alone is insufficient. Give it a short, closely attached explanation in plain language. Group the supporting evidence into a quieter, tighter block on the same canvas. Let the blocks balance through negative space. Never bury the answer in a row or give a generic title more weight.
- When the relationship itself is the story, let the plot, route, interval or paired comparison fill the stage. Give peers equal visual weight. A tie has no favourite. A sequence needs a reading direction. Keep overlays local to the requested area.
- Make hierarchy visible at thumbnail size. Use one uninterrupted ground, ink with strong contrast, legible secondary text and one purposeful accent unless the content demands more. Echo the accent between the key fact and the corresponding mark. Keep the data marks substantial enough to survive downscaling. Reserve hairlines for separators. Label marks directly. Pair status colour with words.
- Use a shared margin and align neighbouring groups by their optical centres or baselines. Leave a clear band of air around the headline. Group a figure with its meaning, leaving at least a label’s cap height clear of neighbouring ink. Give the supporting graphic enough room to read on its own. Remove boilerplate, how-to-read copy, repeated units and redundant subtitles. Keep attribution quiet. Use only dates grounded in source data. Reserve muted ink for nonessential context. Give comparison labels clear contrast and emphasize the selected mark’s label too.

Use the single workflow preview to check the silhouette and small type. If the main fact disappears at a glance, simplify the competing detail. If one side feels stranded, move the related blocks together.

### Measurement

- Use one coordinate system per comparison. Length starts at zero. Signed lengths share a zero. For positions or intervals map actual values to one axis, label its limits and units, and place equal differences equal distances apart. Distinguish an unknown observation from a measured zero. Break the line across unknowns. A point is not an interval. Mark a missing observation at its own position. Only shade or report a duration when both boundaries of the event are known. Surrounding observations do not establish those boundaries.
- Label the marks directly. Reserve space for the longest label and extreme values before allocating the plot. For dense material simplify the copy and remove decoration first. Keep each line of copy responsible for a distinct fact. Omit a caption if the marks already say it.

### Type

Set fontFamily explicitly, including repeated rows, units and sources. For editorial graphics pair Newsreader 400 at display scale with Figtree for supporting text and figures. For sport or technical content a strong sans display may suit better. Honour a supplied face first. Web layers import https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700&family=Newsreader:wght@400&display=swap in CSS.

Choose sizes for the viewing distance. Scale display type to the available space. At 1920×1080 aim for 36–44 px labels and 28–32 px context. Give essential text strong light–dark contrast (aim for 4.5:1 or better). Give peer values matching sizes and baselines. Keep text title-safe. Give numeric columns a shared right edge with numeric Text width, maxLines={1} and textAlign:"right". For a display figure, reduce the visual weight of its unit or suffix. If the width is predictable, set the unit around half size and align the ink bottoms. For split Newsreader 400 at lineHeight 1, offset the smaller run down by 0.74 times the size difference. If digit widths are uncertain, keep the unit in the same run.

### Evidence and updates

Keep the supplied precision when it distinguishes observations. Compare, calculate and position from raw values, then round for display. Keep units consistent. Show a part of a whole only with a known denominator. Use the actual decision rule. Avoid implying that bigger is better.

When data can change, keep the headline neutral or bind its claim. Derive a single summary from the same rows as the comparison and bind its value and subject together. Check that the story still holds after a ranking reversal. Bind changing facts to stable row IDs and handle a new leader, missing rows and ties. Keep a compact source line with observation time when supplied. Include a verified trend or scale cue when it helps interpret a changing figure. Hide stale values or identify their time. Keep operator notes off air.

For market odds inspect the returned sides and prices together. Decode JSON-encoded arrays when needed. Select the requested side by name, validate the pair and range, and handle absent values before ranking. On whole-percent odds boards show positive probabilities below one percent as <1%. Keep zero empty on the scale. Show change only for a verified window in percentage points. Keep categories stable when prices move.

### Reference pictures

Match the reference over house style. Map the intact dimension with one scale, infer the crop and ignore viewer controls. Preserve optical widths, baselines, whitespace, rules and colour. Rebuild editable text and marks, disclose font substitutions and keep changing values bound. Use the workflow's one preview for the comparison. Fix visible discrepancies and stop.

## Workflow

1. `stream_get` gives a scene stream's `sceneId`; null means a video loop, which can't become a scene.
2. `types/*` and `element/<Type>` describe every prop, binding, helper and example for this scene; trust them over memory. Guard each `scene_set` with `basedOnVersionId`.
3. Check each frame once with `scene_get { as: "image" }`; fix the reported `issues` (cut-off text, title-safe, overlaps) and stop. Report only what the picture and its `drawn`/`notDrawn` lists show: a branch that isn't on screen in the preview (a fallback card while the feed is live) is unverified, so say so.
4. Publish only when asked. There is no dry run: compare the draft with `state: "published"` and say what will change.
5. Show the result with `scene_preview` and the Studio link, keeping its `#frame/…` fragment.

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
- Text has no `background`: put a Rect or Stack behind it. Text is one line unless it has `width`.
- An image URL in `src` is imported into the scene on set; the code then names the `uploads/…` file.
- Broadcast conventions at 1920×1080: title-safe 96 px left/right, 54 px top/bottom. Lower third at y ≈ 800–980, name 48–64 px bold. A crawl is a row Stack holding `<Ticker w="fill">`, never one long Text. Text over video sits on a panel. From a reference picture, scale it onto the frame first (1280×720 → ×1.5).

## Motion

Keep motion for what changes. Entrances 300–600 ms, exits 150–250 ms. The frame's own entrance is its `transition` field beside `code`; staggered layer entrances are the frame's `motion` field.

## Components and web pages

Default to a component (`component/<Name>`): the scene's own elements, cheap and crisp on air. Its TSX has no imports, no `if`/`for`/`switch` and no `Math.*` or methods like `toFixed` (`number(v, "0")` rounds). `prop="name"` on an element makes that prop click-editable. Add one to an existing frame with a `merge` text edit on `</Frame>`, not a rewrite.

Use a web page (`source/web/<id>`, shown by a Video layer with `props`) only for rich CSS, SVG, charts, canvas or complex choreography, or when the user asks for HTML/React. It costs a browser on air. Imports: `react` and `motion/react` only, with no chart library. Write Tailwind class names in full; a class built at run time isn't generated. Fill the layer's box with `h-full w-full`. Two layers showing one web source share the first layer's props, so different props need another source.
