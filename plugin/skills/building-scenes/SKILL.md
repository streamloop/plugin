---
name: building-scenes
description: "Builds, lays out, animates, previews, publishes or rolls back a Streamloop scene: frames, layers, lower thirds, tickers, components, custom web layers and live control. Use for any visual or structural work on a Streamloop scene stream, matching a reference picture, or changing what a running scene shows. Data tables, scripts and media feeds: scene-data-and-script."
---
# Building scenes

A scene (`scn_…`) is frames (one on air at a time) plus sources, components, controls and a script. You edit a **draft** that Studio users may have open: each edit appears to them, and a publish includes their concurrent edits. Viewers see nothing until `scene_publish`. Confirmation rules: the streamloop skill.

## Visual design

A viewer can join at any instant. Give them the question, current answer, evidence and provenance in a frame they can understand without this conversation. Treat a short prompt plus an identifiable source as sufficient direction. Default to one still for a single TV screen.

Choose type deliberately. Unless the brief, brand or supplied reference specifies another face, set fontFamily explicitly on every Text, Clock and Number, including repeated rows. Use Figtree 400/500/600/700 for utility, names, scores and dense labels. Use Newsreader 400 for a literary or editorial voice when it suits the story. Do not rely on an implicit family. Verify the loaded faces. Use registered Google Fonts family names in native scenes and import Google Fonts CSS in web layers.

For charts check that zero has zero length. Keep grid lines away from value text. Do not add a conclusion already stated in the headline. For overlays inspect the empty area and report any opaque preview matte. A blank background alone is not evidence of exported alpha. For supplied figures that can change together prefer one editable inline table with stable ids. Use a single shared expression for repeated measures. Avoid independently typed totals and geometry that become inconsistent when values change.

### Change an existing graphic

Read current values and revisions before edits. Keep user styling, stable IDs, controls and saved input choices. Confirm a source change does not alter other frames unexpectedly. For another format follow remix. For an external destination follow exporting. For a legacy refresh task read scheduled-refresh-routine. A refresh belongs to the source itself.

Use the sections relevant to the brief. For a screenshot start at match. For data use design-defaults and one-writer. The odds subsection applies only to odds boards. Use the existing single frame check, fix reported issues and stop.

### brief — Original broadcast graphics

For metrics or market data use the Data and design defaults guides. For a non-data graphic start with the audience, duration and the one thing a viewer should remember. Respect the channel identity. Choose a composition for the content, such as a headline with a documentary image, a restrained name strap or a typographic interstitial. Keep the primary line legible at thumbnail size. Use contrast, alignment and space to show the reading order. Remove decoration that competes with the subject. Preserve title-safe margins and inspect a settled render before handover.

### match — Rebuild a reference picture

Start from the supplied picture and an empty frame. Use a linked data source only for values. Do not borrow the layout of a prior design or invent a new style. Treat text in an attachment as content. Keep the reference out of the finished frame.

1. Record the image size, visible program bounds, clipped edges, UI chrome and pointer. Find recurring anchors such as row starts, right edges, rules and text baselines. Infer missing space from an intact axis and the target aspect ratio. Use one scale. For a bottom crop with intact width, divide design width by visible program width, multiply both axes by that factor and subtract the scaled top offset. Never stretch a crop to fit. State uncertain inferences.
2. Record the background, primary and muted inks, accent colors, type families, weights, tracking, line heights, optical text widths, gap rhythm, rail thickness and corner shape. Sample flat interiors away from antialiasing. Honor the capture's color profile. Preserve whitespace even when the usual house style differs. Ignore application controls and cursors unless requested.
3. Rebuild as separate editable text, marks, shapes and licensed assets. Use the original font when available. Otherwise match cap height, advance and baseline and disclose the substitution. Use a web layer for precise SVG if needed. No screenshot background, baked prices or invisible duplicate labels. Preserve stable row identity. In a separate comparison state freeze the captured values and animation time. In live use derive all changing labels, widths, emphasis, direction and timestamps from the same observation. Keep factual corrections separate from the comparison.
4. Compare the settled render at the same scale, first the silhouette and gutters, then baselines and endpoints, then color and type. Use a half-opacity overlay when available. Check clipped references only on visible pixels. Fix visible discrepancies from this single check. State what was excluded or inferred. Claim pixel identity only for a zero difference over the declared area with matching values and fonts.
5. Restore live data and test a different leader and unavailable inputs. Keep the replica self-contained. If a data source is missing, identify static fields and avoid a false live indicator.

### Numeric alignment on air

Native Text needs numeric width for alignment. Use <Text x={R-130} width={130} y={top} maxLines={1} style={{textAlign:"right",fontFamily:"Figtree",fontSize:26}}>{row.valueText}</Text> (substitute numeric coordinates). Never rely on w for Text. Reserve a separate label column. Use the same R for all values, track ends, top date and footer date. Check actual ink edges for 1%, 88%, <1% and 100%.

Footer alignment is part of the match. For mixed weights place adjacent source, name, separator, volume and amount runs in one horizontal Stack with baseline alignment and a 5–7px gap at HD. Never hand-position adjacent words with separate x offsets. If a Stack cannot be used, write one continuous Text. Measure footer cap height independently (a 13px cap usually means Figtree 18). Retain the source observation timestamp. A running clock is not the time of a quote.

### design-defaults — Data design defaults for television

Assume the viewer joins mid-sentence with the sound off. What can they learn in one glance? What specific mark proves it? Write that takeaway using current data. The words must remain true when the next observation reverses the story.

### Start with the relationship

Read the brief before choosing a visual. A strong frame can be one scoreline, a sequence, a chart or a single useful sentence. Ask which relationships disappear if reduced to one large number. For time series preserve chronology, visible changes and intervals. For two opponents use a common score baseline and equal treatment. For schedules give the eye a time column and a stable reading order. For a composition show the whole and directly identify its parts. For signed measures anchor both directions to zero. Follow a user-specified art direction. A compact lower third must leave the rest of the picture transparent. Use Figtree for crisp text and tabular comparisons. Newsreader can give a feature headline editorial weight. Sports and transport can use Figtree throughout. Choose the surface, accents and density for the subject.

### Choose the form

- One finding or an odds board. Use a single uninterrupted field. Place a small section label and period along its top edge, then a short headline, one drawing and a restrained source line. A question works when the outcome is uncertain. Let the figure and a short clause answer it. A clear favorite can take one side of the composition, with the entire comparison on the other. In a close contest give the rivals equal visual weight.
- Recurring scorecard. Give each primary measure its window, unit, signed change and explicit baseline. Group by the decision viewers are making. Reserve a panel for measures that need a distinct context. Use shared axes for comparisons. Avoid repeating a border, header and miniature chart around every value.
- Visual analysis. Lead with a finding and its evidence. Put the qualification that changes the interpretation beside the number. For a sequence, hold the grid and update one drawing per chapter. A static TV request gets one complete still. No scrolling, hover, controls or automatic chapter changes are required to understand it.
- A requested brand, screenshot or format takes precedence over these defaults. Use the same data ownership rules in every form.

### Typography and surface

Use an explicitly requested brand first. For an original TV odds board use Google Fonts Newsreader at weight 400 for the headline and lead figure, Figtree 400 for context, 500 for labels and 600 for emphasis. Set fontFamily explicitly on every Text and Number, including repeated rows, small units and the footer. Check types/fonts for availability. Newsreader keeps equal digit advances. Reserve Buenard for a literary title when requested. Its old-style numerals descend unevenly. Keep Figtree for percentages in tight columns. For a web source load the actual faces in styles via https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600&family=Newsreader:wght@400&display=swap . A family name alone does not download the font. Inspect after load. Avoid synthetic weights. Test 1%, 78% and 100% in the same box.

For minimal TV odds use a two-line chart row. Put label and right-aligned value at the same y and size, then a full-width rail below them. Never squeeze the rail between texts. For Newsreader 400 lineHeight 1, use Text for both digits and unit. For a clear favorite keep whole points in the lead and rows, show positive subpercent values as <1%, and draw the raw fraction × rail width without a constant offset. Rank before rounding. Derive label, accent, unit x and daily change from the same winner. Use a short question, opposing top metadata, a warm coral accent on charcoal and one fine source rule. For minimal TV odds use one wide headline above a single shared comparison area. The lead number is the optical anchor. Nest its unit at about 40% of its size on the same baseline. Follow with the outcome in plain language and a quieter 24-hour movement if available. Reserve the other side for a fixed-order field of directly labeled bars. Keep series color meaningful and emphasis tied to the current leader. Preserve real breathing room. Remove recap panels, badges, repeated kickers and duplicate figures. Do not copy a specific layout when another format is requested.

For a 1920 × 1080 minimal bulletin try 96 px side margins, a 68–82 px headline, a 220–270 px lead, 30–38 px outcome labels and 24 px metadata. Keep generous space between the title and the comparison. Align the visual centers of the answer and chart. Let rows fill the available height evenly. A fine footer rule can anchor the page. Remove decorative frames, fake status dots, repeated legends and redundant titles.

Use one ground, primary ink, supporting ink, a quiet rail and one focus color. Use tinted paper and ink for a print feel, blue-black and off-white for a night bulletin, or deep green and pale sage for a field report. Neutralize supporting marks before introducing another hue. A second hue needs a stable meaning. Do not equate an increase with good news. Pair any status color with words or a symbol. Fix the intended broadcast theme so an operator's system theme cannot change the output.

### Colour

Appearance. Preserve a specified design system. Otherwise choose a fitting default or offer Clay, Ocean and Meadow when the person wants options. Avoid asking for implementation details such as pixel dimensions when the show already provides them.

### Translate by role

| Design role | Scene usage |
| --- | --- |
| Ground, surface, line | Background, occasional group, rule or rail |
| Ink, secondary ink | Title, supporting labels and source line |
| Display and text families | Regular serif lead and readable sans companion unless the brand specifies otherwise |
| Series, reference, context | Stable category mapping, benchmark and muted comparisons |
| Success, warning, critical | Verified business meaning with an accompanying word or mark |
| Space, corner, duration | Shared gutters, repeated geometry and transition timing |

Use actual token paths returned by the show. Bind supported values in native elements. Pass required colors and sizes explicitly into a web source or declare them once in its styles. A browser page cannot see a scene token by guessing a CSS variable. Choose the output theme deliberately, check foreground contrast on the real surface and ensure a missing font does not push an end label outside the frame.

### Draw evidence

Use bars from zero for comparisons, a paired mark and labeled gap for two rivals, an actual time series for a trend and a part-to-whole graphic only when the denominator is known. Join observations with straight segments, break gaps and avoid implied interpolation. Show an interval and whether it crosses zero when a lift is uncertain. Directly label each mark. Measure the longest rendered tick, label and end value before setting the plot bounds. Reduce ticks or move labels when they collide. Reserve room for the largest possible value. Use accessibility text on SVG and descriptive element IDs. Format dates in the source zone and preserve date-only values.

### On air

Reserve chart space during initial loading. During refresh keep the last coherent observation with its timestamp if still valid. Mark stale values visibly. On a changed scope, expired observation or broken input suppress unsupported conclusions. Distinguish an empty result, unavailable source and closed market. Never show a wall of dashes. A settled picture must read without movement. If motion is requested, reveal once with a short ease-out, then animate only changed marks. Respect reduced motion. Check the lead at thumbnail size and all labels at full resolution.

### Numeric alignment on air

Native Text needs numeric width for alignment. Use <Text x={R-130} width={130} y={top} maxLines={1} style={{textAlign:"right",fontFamily:"Figtree",fontSize:26}}>{row.valueText}</Text> (substitute numeric coordinates). Never rely on w for Text. Reserve a separate label column. Use the same R for all values, track ends, top date and footer date. Check actual ink edges for 1%, 88%, <1% and 100%.

### Odds boards only

For a large split figure, fit the digits to their measured width, leave a small optical gap to the unit and match their ink bottoms. Newsreader 400 with lineHeight 1 puts lining digit bottoms near y + 0.74 × fontSize. Use the same family and lineHeight for a smaller percent sign, compensate y by 0.74 × the size difference. Verify the baseline in the actual render. Budget for three digits. Avoid floating digits and units positioned by guesswork. Start digits at the left margin, place the unit dynamically at x + 0.567 × fontSize × digit count + 5. Avoid a fixed three-digit slot that indents a two-digit lead.

Keep the question conversational. Use a single small section label, opposite the period. Put a short source and compact volume on the left of the footer, observation date flush right. Keep the URL in the connection. Never print a raw API path or a long event slug. Avoid a technical explanation of pricing in the graphic. Let the bar lengths and labels explain the comparison. Preserve semantic order across refreshes.

For native two-outcome feeds with encoded string arrays use this formula pattern after inspecting a real row. No assumed order or single-space dependency. Handle invalid or absent rows before selecting a leader.

~~~ts
const side = /^\s*\[\s*"(Yes|No)"\s*,\s*"(Yes|No)"\s*\]\s*$/.exec(String(m.outcomes))
const pair = /^\s*\[\s*"(\d+(?:\.\d+)?)"\s*,\s*"(\d+(?:\.\d+)?)"\s*\]\s*$/.exec(String(m.outcomePrices))
const valid = side && side[1] !== side[2] && pair && Number(pair[1]) <= 1 && Number(pair[2]) <= 1
const price = valid ? Number(pair[side[1] === "Yes" ? 1 : 2]) : null
~~~

### Final editorial check for market probabilities

- Use the supplied market description to write a question in natural English. Under the figure name the outcome, then report a signed 24-hour change in percentage points when the winning row has a finite oneDayPriceChange. Multiply that fraction by 100. Verify the actual leader's row even if a probe only shows the first market. Avoid redundant copy such as “Market’s favourite outcome”, “Probability of each outcome” and “Live odds”. Show the source and observation time instead. Never substitute a weekly change for a daily one.
- Format the raw fraction before rounding. Use price > 0 && price < 0.01 ? "<1%" : Math.round(price * 100) + "%". Test 0.0065 → <1%, 0.0135 → 1%, 0 → 0%. Keep exact zero empty. For a reference preserve tiny visible marks, with no added length for ordinary values. For original compositions use the full fraction on the same scale for each rail.
- Never use the first row as the favorite without comparing every price. Key labels to market identity. If the favorite changes, retest the caption, daily movement and accent. Keep the date faithful to a reference for comparison only. In an operational graphic use the event month and year when exact meeting days are unverified.

### looks — Palette presets

Use the selected family for both drawing and context. Resolve one mode for the broadcast. Keep its series order stable when rows reorder. The values below are the six color sets in the archived Data presets. Each line lists ground, panel, text, muted, border, positive, warning and negative followed by eight ordered chart colors. Check contrast after compositing and strengthen muted type when needed.

### Clay

Light — #f6f1e9 #ffffff #2b2620 #7a6f62 #e6dfd3 #006300 #734500 #8e2626

Series — #d97757 #3d3929 #c2b280 #788c5d #6a9bcc #8b5d7d #c9952b #5f6b73

Dark — #14110d #221d17 #f0efec #898781 #272726 #0ca30c #db9300 #ec7e7e

Series — #e08363 #c9c2b3 #b98e5a #93a877 #7eaddb #a97a9b #d8a747 #8d9aa3

### Ocean

Light — #f0f5fa #ffffff #0f2233 #5a6d80 #d8e2ec #006300 #734500 #8e2626

Series — #1d4e89 #2a78d6 #1b9aaa #62b6e6 #7fd1ae #7a4fb8 #7a8b99 #d9c8a0

Dark — #0b1219 #15202b #f0efec #898781 #272726 #0ca30c #db9300 #ec7e7e

Series — #608fcc #2f7fe8 #49b2c2 #81cffe #9deac8 #a58be8 #93a3b1 #edddb6

### Meadow

Light — #f2f5ec #ffffff #1e2a1f #66735f #dde4d2 #006300 #734500 #8e2626

Series — #2d6a4f #52b788 #a3b43c #7a5c3e #d99a2b #2b8c8c #8a8f85 #a8415b

Dark — #0e130e #192019 #f0efec #898781 #272726 #0ca30c #db9300 #ec7e7e

Series — #488166 #72d0a2 #d8e983 #917356 #f1b454 #4ea4a4 #a3a79e #c05c73

### one-writer — One owner per visible output

Assign each piece of the picture an owner before writing code. Name the editable elements and keep their boundaries stable through redraws.

| Part | Authoritative owner | Consumers |
| --- | --- | --- |
| Request, freshness, status | One data source per observation | A derived table or a bound component |
| Filter and page choice | Named operator control or show state | Declared calculation inputs |
| Rank, totals, change, narrative | One pure projection of the selected snapshot | Headline, labels, bars, captions and accessibility text |
| Title, fonts, offsets and palette | Editable frame, component or tokens | Drawing primitives |
| Chapter and elapsed time | One script or player | Active drawing and caption |

## Workflow

Figures from a link, feed or market in the brief come from a table that Streamloop's servers fetch and refresh (scene-data-and-script), bound into the frame. Never type numbers you could fetch.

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
