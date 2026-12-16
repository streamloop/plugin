---
name: building-scenes
description: "Builds, lays out, animates, previews, publishes or rolls back a Streamloop scene: frames, layers, lower thirds, tickers, components, custom web layers and live control. Use for any visual or structural work on a Streamloop scene stream, matching a reference picture, or changing what a running scene shows. Data tables, scripts and media feeds: scene-data-and-script."
---
# Building scenes

A scene (`scn_…`) is frames (one on air at a time) plus sources, components, controls and a script. You edit a **draft** that Studio users may have open: each edit appears to them, and a publish includes their concurrent edits. Viewers see nothing until `scene_publish`. Confirmation rules: the streamloop skill.

## Visual design

For a small edit, preserve the existing design; the rest applies to a new graphic, a redesign or a screenshot match.

A viewer joins mid-sentence with the sound off. Give them, in one glance, the question, the current answer, the evidence and where it came from. A short prompt is enough direction; default to one complete still for a 1920 × 1080 screen. A requested brand, format or reference picture overrides everything below.

### Type

- Set `fontFamily` explicitly on every Text, Number and Clock, including repeated rows, small units and the footer. An implicit family renders inconsistently.
- Pick the voice from the brief. Editorial, elegant, cultural, literary, feature or documentary: set the headline, lead figure or name in Newsreader 400, with Figtree for everything around it. Sports, transit, schedules and dense tables: Figtree 400/500/600/700 throughout. Avoid synthetic weights.
- In a web layer, a family name alone downloads nothing: import `https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700&family=Newsreader:wght@400&display=swap` in its CSS.
- Starting sizes at HD: headline 68–82, lead figure 220–270, outcome or row labels 30–38, metadata 24. Side margins about 96.

### Numbers

- Right-align a numeric column with a fixed box: `<Text x={R-130} width={130} y={top} maxLines={1} style={{textAlign:"right",fontFamily:"Figtree",fontSize:26}}>{row.valueText}</Text>`. Text has no `w`. Use one right edge R for every value, rail end and date in that column.
- A smaller unit sits on the digits' baseline. Newsreader 400 with lineHeight 1 puts digit bottoms near y + 0.74 × fontSize, so a unit in the same family moves down by 0.74 × the size difference. Nest it at about 40 % of the digit size, a few pixels after the digits; place it from the digit count, not a fixed three-digit slot.
- Rank on raw values, then round. Show a positive value below 1 % as `<1%`; zero stays zero. Budget room for the largest possible value (100 %, three digits).
- Every number in the brief appears exactly as given. Totals, bar lengths, emphasis and captions derive from the same rows, so they can't disagree when the data changes.

### Form

Choose the form from the relationship, not a big number by default: a scoreline for two rivals on equal footing, a time column for schedules, a bar chart from zero for comparisons, a real time axis for a trend, a whole with labelled parts only when the denominator is known, signed bars around zero for gains and losses. Build around one takeaway that stays true if the next update reverses it, and don't repeat the headline's conclusion in a caption.

- Zero has zero length. Label marks directly; skip legends, badges, recap panels, fake status dots and duplicate figures.
- One ground, one primary ink, one supporting ink, a quiet rail and one accent with a stable meaning. Pair any status colour with words. Increase is not automatically good.
- A source line where a source is given, with the observation time, never a running clock. Keep URLs and API paths off screen.
- Title-safe margins, nothing clipped, no overlaps. A lower third or bug leaves the rest of the frame transparent.
- Data that is missing or stale: keep the last value with its time, or hide the layer. Never a wall of dashes, and never a note to the operator on air.

### Matching a reference picture

Rebuild from an empty frame at one scale (a crop scales by design width ÷ visible width on both axes; never stretch it). Copy margins, baselines, right edges, rule weights, colours and faces; disclose a substituted font. Keep text and data marks editable: no screenshot background, no baked values. Compare the settled render against the reference once (`compare` overlays it at 50 %), fix what differs and stop. Ignore browser chrome and cursors.

### Odds boards

Use an explicitly requested brand first. For an original TV odds board use Google Fonts Newsreader at weight 400 for the headline and lead figure, Figtree 400 for context, 500 for labels and 600 for emphasis. Set fontFamily explicitly on every Text and Number, including repeated rows, small units and the footer. Check types/fonts for availability. Newsreader keeps equal digit advances. Reserve Buenard for a literary title when requested. Its old-style numerals descend unevenly. Keep Figtree for percentages in tight columns. For a web source load the actual faces in styles via https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600&family=Newsreader:wght@400&display=swap . A family name alone does not download the font. Inspect after load. Avoid synthetic weights. Test 1%, 78% and 100% in the same box.

For minimal TV odds use one wide headline above a single shared comparison area. The lead number is the optical anchor. Nest its unit at about 40% of its size on the same baseline. Follow with the outcome in plain language and a quieter 24-hour movement if available. Reserve the other side for a fixed-order field of directly labeled bars. Keep series color meaningful and emphasis tied to the current leader. Preserve real breathing room. Remove recap panels, badges, repeated kickers and duplicate figures. Do not copy a specific layout when another format is requested.

For a 1920 × 1080 minimal bulletin try 96 px side margins, a 68–82 px headline, a 220–270 px lead, 30–38 px outcome labels and 24 px metadata. Keep generous space between the title and the comparison. Align the visual centers of the answer and chart. Let rows fill the available height evenly. A fine footer rule can anchor the page. Remove decorative frames, fake status dots, repeated legends and redundant titles.

### Odds board measurements

These measurements apply to a five-outcome odds graphic only; scale them to the brief.

For minimal TV odds use a two-line chart row. Put label and right-aligned value at the same y and size, then a full-width rail 40px below them. Never squeeze the rail between texts. Use a short question, opposing top metadata, a warm coral accent on charcoal and one fine source rule. For Newsreader 400 lineHeight 1, use Text for both digits and unit. At HD a strong starting pair is 256px digits at y=432 and a 102px % at y=546 (measured ink bottom y+0.74×size). Put outcome at y=662. Start digits at the left margin, place the unit dynamically at x + 0.567 × fontSize × digit count + 5. Avoid a fixed three-digit slot that indents a two-digit lead. Keep 5 rails about 950px wide on 76px centers. Scale to the brief and defer to a supplied image.
For minimal TV odds at 1920×1080 use this optical grid unless the brief or image differs. For a screenshot scale its anchors first. Match visible ink, not CSS boxes. In native Newsreader 400 with lineHeight 1, a 31-character mixed-case question typically spans 13.8 em and ink starts about 0.03 em below y. For a 1050 px headline whose ink starts at 150 use size 76, y=148. Do not rely on tracking to shrink it. For Figtree on the outcome use 36 at y=660. Right-align period and observation date over the end of the plot. A 24px Figtree row label uses about 18px of cap height. Use an unboxed top line, a single quiet source rule at 970, and one warm coral highlight on charcoal. For a clear favorite keep whole points in the lead and rows, show positive subpercent values as <1%, and draw the raw fraction × rail width without a constant offset. Rank before rounding. Derive label, accent, unit x and daily change from the same winner. When daily change is missing omit it. For native binary JSON strings validate the full two-item array with anchored regex for Yes/No or No/Yes and both prices, select by side, reject out-of-range values. No split on quotes.

For a large split figure, fit the digits to their measured width, leave a small optical gap to the unit and match their ink bottoms. Newsreader 400 with lineHeight 1 puts lining digit bottoms near y + 0.74 × fontSize. Use the same family and lineHeight for a smaller percent sign, compensate y by 0.74 × the size difference. Verify the baseline in the actual render. Budget for three digits. Avoid floating digits and units positioned by guesswork.

Center the plot on the lead block including its caption. With five outcomes start the first label near y=414, its rail at 454, and repeat every 76px. Keep the question conversational. Use a single small section label, opposite the period. Put a short source and compact volume on the left of the footer, observation date flush right. Keep the URL in the connection. Never print a raw API path or a long event slug. Avoid a technical explanation of pricing in the graphic. Let the bar lengths and labels explain the comparison. Preserve semantic order across refreshes.

For native two-outcome feeds with encoded string arrays use this formula pattern after inspecting a real row. No assumed order or single-space dependency. Handle invalid or absent rows before selecting a leader.

~~~ts
const side = /^\s*\[\s*"(Yes|No)"\s*,\s*"(Yes|No)"\s*\]\s*$/.exec(String(m.outcomes))
const pair = /^\s*\[\s*"(\d+(?:\.\d+)?)"\s*,\s*"(\d+(?:\.\d+)?)"\s*\]\s*$/.exec(String(m.outcomePrices))
const valid = side && side[1] !== side[2] && pair && Number(pair[1]) <= 1 && Number(pair[2]) <= 1
const price = valid ? Number(pair[side[1] === "Yes" ? 1 : 2]) : null
~~~

### Editorial check for market probabilities

- Use the supplied market description to write a question in natural English. Under the figure name the outcome, then report a signed 24-hour change in percentage points when the winning row has a finite oneDayPriceChange. Multiply that fraction by 100. Verify the actual leader's row even if a probe only shows the first market. Avoid redundant copy such as “Market’s favourite outcome”, “Probability of each outcome” and “Live odds”. Show the source and observation time instead. Never substitute a weekly change for a daily one.
- Format the raw fraction before rounding. Use price > 0 && price < 0.01 ? "<1%" : Math.round(price * 100) + "%". Test 0.0065 → <1%, 0.0135 → 1%, 0 → 0%. Keep exact zero empty. For a reference preserve tiny visible marks, with no added length for ordinary values. For original compositions use the full fraction on the same scale for each rail.
- Never use the first row as the favorite without comparing every price. Key labels to market identity. If the favorite changes, retest the caption, daily movement and accent. Keep the date faithful to a reference for comparison only. In an operational graphic use the event month and year when exact meeting days are unverified.

### Ownership

One source per observation, one calculation that produces every displayed string and length, and the frame only binds them. Controls hold operator choices. Editing an existing graphic keeps its styling, ids and controls, and changes one region at a time.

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
