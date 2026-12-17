---
name: building-scenes
description: "Builds, lays out, animates, previews, publishes or rolls back a Streamloop scene: frames, layers, lower thirds, tickers, components, custom web layers and live control. Use for any visual or structural work on a Streamloop scene stream, matching a reference picture, or changing what a running scene shows. Data tables, scripts and media feeds: scene-data-and-script."
---
# Building scenes

A scene (`scn_…`) is frames (one on air at a time) plus sources, components, controls and a script. You edit a **draft** that Studio users may have open: each edit appears to them, and a publish includes their concurrent edits. Viewers see nothing until `scene_publish`. Confirmation rules: the streamloop skill.

## Visual design

Start with the relationship the viewer needs to see with the sound off. Use only facts supplied or verified. Keep the brief’s format, brand and language. Never invent filler copy, timing, taglines or live status to fill space. Default to a single frame. Preserve the surrounding design on a small edit.

### Art direction

Choose the first thing a viewer should remember, then design the whole frame around it. Decide which element owns the space before writing JSX. Let the subject set the mood through type, proportion and colour. For a minimal news brief, frame the story with a prominent editorial headline in sentence case. Write it for a human viewer. Keep it concise and give it room before wrapping. Avoid stacking a kicker, title and subtitle that all say the same thing.

- For a comparison with a clear leader, a decisive result or a standout change, compose two distinct reads. First a freestanding display of the result, several times the label size, with its subject. Then the supporting comparison. A highlighted row alone is insufficient. Give it a short, closely attached explanation in plain language. Group the supporting evidence into a quieter block on the same canvas. Keep each label close to its mark. For length comparisons with long labels or a narrow plot, place the label and right-aligned value together immediately above their mark. Use a consistent small gap to the mark and a larger gap to the next pair. For a table, preserve shared columns instead. Let the blocks balance through negative space. Never bury the answer in a row or give a generic title more weight.
- When the relationship itself is the story, let the plot, route, interval or paired comparison fill the stage. Give peers equal visual weight. A tie has no favourite. A sequence needs a reading direction. Keep overlays local to the requested area.
- Make hierarchy visible at thumbnail size. Use one uninterrupted ground, ink with strong contrast, legible secondary text and one purposeful accent unless the content demands more. Echo the accent between the key fact and the corresponding mark. Keep the data marks substantial enough to survive downscaling. Reserve hairlines for separators. Label marks directly. Pair status colour with words.
- Use a shared margin and align neighbouring groups by their optical centres or baselines. Leave a clear band of air around the headline. Group a figure with its meaning, leaving at least a label’s cap height clear of neighbouring ink. Give the supporting graphic enough room to read on its own. Remove boilerplate, how-to-read copy, repeated units and redundant subtitles. Keep attribution quiet. Use only dates grounded in source data. Reserve muted ink for nonessential context. Give comparison labels clear contrast and emphasize the selected mark’s label too.

Use the single workflow preview to check the silhouette and small type. If the main fact disappears at a glance, simplify the competing detail. If one side feels stranded, move the related blocks together.

### Measurement

- Use one coordinate system per comparison. Length starts at zero. Signed lengths share a zero. For positions or intervals map actual values to one axis, label its limits and units, and place equal differences equal distances apart. Distinguish an unknown observation from a measured zero. Break the line across unknowns. A point is not an interval. Mark a missing observation at its own position. Only shade or report a duration when both boundaries of the event are known. Surrounding observations do not establish those boundaries.
- Label the marks directly. Reserve space for the longest label and extreme values before allocating the plot. For dense material simplify the copy and remove decoration first. Keep each line of copy responsible for a distinct fact. Omit a caption if the marks already say it.

### Typography and spacing

Design the negative space as carefully as the lettering. For a full screen, establish a shared outer inset. Treat the headline, main composition and source as bands. Give a short headline the full measure so it can breathe on one line. Set display headlines with slightly tight tracking. If using a section label, space its capitals out and let it sit lightly above the headline. Measure the remaining vertical space after the heading and any source. Centre the tallest content block in that space and align its peers to the same centre. Balance the open space above and below the composition. Align a focal number and caption as one group with the middle of the supporting marks. Avoid stranding the caption below the number or leaving the bottom third empty. Balance adjacent blocks by the centres of their visible ink. Do not start a chart beside the headline and leave a hole beneath it. For titles, posters and overlays use the requested form instead.

Set fontFamily and colour explicitly everywhere. In editorial work pair Newsreader 400 for headline and lead numerals with Figtree for labels and prose. Let a sports or technical brief use a strong sans display. Honour a supplied face first. Web layers import https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700&family=Newsreader:wght@400&display=swap in CSS.

- Give display lettering a tight line height (1–1.08). Keep labels at reading weight and use tracking sparingly on short uppercase cues. At 1920×1080 aim for 40–46 px labels and 32–36 px context. Give captions and sources enough contrast to survive a small preview. Shorten secondary copy before shrinking it. Give essential text strong contrast. Leave a small consistent gap within a group, two or three times that between groups. Check the visible ink, including descenders.
- Set a freestanding measurement as a pair of direct children of a row Stack with align="baseline". This applies to compact symbols too, including a percent sign. Keep the digits large and the unit at about 45% of their size, lighter in colour. Use natural widths for changing values. No wrappers, manual offsets or padding between baselines. Keep the number and unit separate in the data too. Substitute the scene’s values and colours in this example:

```jsx
<Stack direction="row" align="baseline" gap={4}>
  <Text style={{fontFamily:"Newsreader",fontWeight:400,fontSize:240,lineHeight:1,color:"#F8F7F2"}}>36</Text>
  <Text style={{fontFamily:"Newsreader",fontWeight:400,fontSize:108,lineHeight:1,color:"#B1B9C4"}}>km</Text>
</Stack>
```

Keep ordinary chart and table values in one run. Right-align numeric Text with numeric width, maxLines={1} and textAlign:"right". Use the same baseline and weight for peers.

### Evidence and updates

Keep the supplied precision when it distinguishes observations. Compare, calculate and position from raw values, then round for display. Keep units consistent. Show a part of a whole only with a known denominator. Use the actual decision rule. Avoid implying that bigger is better.

When data can change, keep the headline neutral or bind its claim. Derive a single summary from the same rows as the comparison and bind its value and subject together. Check that the story still holds after a ranking reversal. Bind changing facts to stable row IDs and handle a new leader, missing rows and ties. Keep a compact source line with observation time when supplied. Include a verified trend or scale cue when it helps interpret a changing figure. Hide stale values or identify their time. Keep operator notes off air.

For market odds inspect the returned sides and prices together. Decode JSON-encoded arrays when needed. Select the requested side by name, validate the pair and range, and handle absent values before ranking. On whole-percent odds boards show positive probabilities below one percent as <1%. Keep zero empty on the scale. Show change only for a verified window in percentage points. Keep categories stable when prices move.

### Reference pictures

Match the reference over house style. Map the intact dimension with one scale, infer the crop and ignore viewer controls. Preserve optical widths, baselines, whitespace, rules and colour. Rebuild editable text and marks, disclose font substitutions and keep changing values bound. Use the workflow's one preview for the comparison. Fix visible discrepancies and stop.

### Attached artwork

When the user wants the actual logo or background in the scene, follow the streamloop attachment steps. Use the ready image ID in `<Image src="obj_…" />` or the frame’s image background. Keep the aspect ratio and transparent areas. Check the image appears in the preview. WebP and GIF imports are stills. For a visual reference alone, follow Reference pictures and leave the library unchanged.

## Workflow

1. Call `stream_get` with `id` from `stream_list`. A null `sceneId` means a video loop. If a creation request matches an existing name, inspect the current scene and show its preview. Ask before making changes or publishing again. Report missing fonts or layers without repairing them until the user agrees.
2. `types/*` and `element/<Type>` describe every prop, binding, helper and example for this scene; trust them over memory. For an existing path, set `basedOnVersionId` in `scene_set` to that exact path’s latest `revision`. Omit it only for a new path.
3. Preview each frame once with `scene_get { as: "image" }`. When building a new scene or making an approved edit, fix clipped text, overlaps and content outside the title-safe area. Use the picture and the `drawn` and `notDrawn` lists to report what you verified. Flag any unseen branches as unverified.
4. **Before publishing**
   - Inspect the same preview for visual hierarchy, typography, alignment and spacing. Keep fixes within the requested edit.
   - When the scene shows changing information, verify that the displayed values and graphics are bound to live sources. Never substitute placeholder data. Follow `scene-data-and-script` to import and refresh sources such as JSON feeds and Google Sheets.
   - Publish only when asked. Check `scene_list_revisions` first. An empty list means this is the first publication. Otherwise compare the draft with `state: "published"` and say what will change.
5. Show the result with `scene_preview` and the Studio link, keeping its `#frame/…` fragment.

## After publishing

- After `scene_rollback_to_revision`, fix the draft's bad edits before the next publish.
- `scene_control_live` is the operator's Live panel: viewers see it at once.
- A value that changes often belongs in a table or control, not in republished code.

## Errors

A refused write changes nothing; fix every entry in `errors`, including ones "already in the draft". `CONFLICT`: read again and redo the change on what is there. `EDIT_NO_MATCH`: copy `old` from the stored code. `STALE_PUBLISH`: a newer publication exists, compare and ask before replacing it.

## Inspect a preview

In compatible chats, **Inspect scene** lets the user select frames and layers or compare revisions. **Use in chat** shares the selection. Keep the scene ID, path, time and revision from that selection. Check the current draft revision before editing and confirm the intended change if it has moved. The inspector is read-only. A comparison uses sample data at the same animation time on both sides. For clients without the inspector, use `scene_list_revisions` and show a `scene_preview` for each requested version using the same frame, time and sample data.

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
