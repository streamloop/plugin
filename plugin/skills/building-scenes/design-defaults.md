# Data design defaults for television

Assume the viewer joins mid-sentence with the sound off. What can they learn in one glance? What specific mark proves it? Write that takeaway using current data. The words must remain true when the next observation reverses the story.

## Start with the relationship

Read the brief before choosing a visual. A strong frame can be one scoreline, a sequence, a chart or a single useful sentence. Ask which relationships disappear if reduced to one large number. For time series preserve chronology, visible changes and intervals. For two opponents use a common score baseline and equal treatment. For schedules give the eye a time column and a stable reading order. For a composition show the whole and directly identify its parts. For signed measures anchor both directions to zero. Follow a user-specified art direction. A compact lower third must leave the rest of the picture transparent. Use Figtree for crisp text and tabular comparisons. Newsreader can give a feature headline editorial weight. Sports and transport can use Figtree throughout. Choose the surface, accents and density for the subject.

## Choose the form

- One finding or an odds board. Use a single uninterrupted field. Place a small section label and period along its top edge, then a short headline, one drawing and a restrained source line. A question works when the outcome is uncertain. Let the figure and a short clause answer it. A clear favorite can take one side of the composition, with the entire comparison on the other. In a close contest give the rivals equal visual weight.
- Recurring scorecard. Give each primary measure its window, unit, signed change and explicit baseline. Group by the decision viewers are making. Reserve a panel for measures that need a distinct context. Use shared axes for comparisons. Avoid repeating a border, header and miniature chart around every value.
- Visual analysis. Lead with a finding and its evidence. Put the qualification that changes the interpretation beside the number. For a sequence, hold the grid and update one drawing per chapter. A static TV request gets one complete still. No scrolling, hover, controls or automatic chapter changes are required to understand it.
- A requested brand, screenshot or format takes precedence over these defaults. Use the same data ownership rules in every form.

## Typography and surface

Use an explicitly requested brand first. For an original TV odds board use Google Fonts Newsreader at weight 400 for the headline and lead figure, Figtree 400 for context, 500 for labels and 600 for emphasis. Set fontFamily explicitly on every Text and Number, including repeated rows, small units and the footer. Check types/fonts for availability. Newsreader keeps equal digit advances. Reserve Buenard for a literary title when requested. Its old-style numerals descend unevenly. Keep Figtree for percentages in tight columns. For a web source load the actual faces in styles via https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600&family=Newsreader:wght@400&display=swap or licensed local assets. A family name alone does not download the font. Inspect after load. Avoid synthetic weights. Test 1%, 78% and 100% in the same box.

For minimal TV odds use one wide headline above a single shared comparison area. The lead number is the optical anchor. Nest its unit at about 40% of its size on the same baseline. Follow with the outcome in plain language and a quieter 24-hour movement if available. Reserve the other side for a fixed-order field of directly labeled bars. Keep series color meaningful and emphasis tied to the current leader. Preserve real breathing room. Remove recap panels, badges, repeated kickers and duplicate figures. Do not copy a specific layout when another format is requested.

For a 1920 × 1080 minimal bulletin try 96 px side margins, a 68–82 px headline, a 220–270 px lead, 30–38 px outcome labels and 24 px metadata. Keep generous space between the title and the comparison. Align the visual centers of the answer and chart. Let rows fill the available height evenly. A fine footer rule can anchor the page. Remove decorative frames, fake status dots, repeated legends and redundant titles.

Use one ground, primary ink, supporting ink, a quiet rail and one focus color. Use tinted paper and ink for a print feel, blue-black and off-white for a night bulletin, or deep green and pale sage for a field report. Neutralize supporting marks before introducing another hue. A second hue needs a stable meaning. Do not equate an increase with good news. Pair any status color with words or a symbol. Fix the intended broadcast theme so an operator's system theme cannot change the output.

## Draw evidence

Use bars from zero for comparisons, a paired mark and labeled gap for two rivals, an actual time series for a trend and a part-to-whole graphic only when the denominator is known. Join observations with straight segments, break gaps and avoid implied interpolation. Show an interval and whether it crosses zero when a lift is uncertain. Directly label each mark. Measure the longest rendered tick, label and end value before setting the plot bounds. Reduce ticks or move labels when they collide. Reserve room for the largest possible value. Use accessibility text on SVG and descriptive element IDs. Format dates in the source zone and preserve date-only values.

## On air

Reserve chart space during initial loading. During refresh keep the last coherent observation with its timestamp if still valid. Mark stale values visibly. On a changed scope, expired observation or broken input suppress unsupported conclusions. Distinguish an empty result, unavailable source and closed market. Never show a wall of dashes. A settled picture must read without movement. If motion is requested, reveal once with a short ease-out, then animate only changed marks. Respect reduced motion. Check the lead at thumbnail size and all labels at full resolution.

## Numeric alignment on air

Native Text needs numeric width for alignment. Use <Text x={R-130} width={130} y={top} maxLines={1} style={{textAlign:"right",fontFamily:"Figtree",fontSize:26}}>{row.valueText}</Text> (substitute numeric coordinates). Never rely on w for Text. Reserve a separate label column. Use the same R for all values, track ends, top date and footer date. Check actual ink edges for 1%, 88%, <1% and 100%.

### Odds boards only

Skip the rest of this guide for other stories. The following measurements apply to a five-outcome odds graphic only.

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

### Final editorial check for market probabilities

- Use the supplied market description to write a question in natural English. Under the figure name the outcome, then report a signed 24-hour change in percentage points when the winning row has a finite oneDayPriceChange. Multiply that fraction by 100. Verify the actual leader's row even if a probe only shows the first market. Avoid redundant copy such as “Market’s favourite outcome”, “Probability of each outcome” and “Live odds”. Show the source and observation time instead. Never substitute a weekly change for a daily one.
- Format the raw fraction before rounding. Use price > 0 && price < 0.01 ? "<1%" : Math.round(price * 100) + "%". Test 0.0065 → <1%, 0.0135 → 1%, 0 → 0%. Keep exact zero empty. For a reference preserve tiny visible marks, with no added length for ordinary values. For original compositions use the full fraction on the same scale for each rail.
- Never use the first row as the favorite without comparing every price. Key labels to market identity. If the favorite changes, retest the caption, daily movement and accent. Keep the date faithful to a reference for comparison only. In an operational graphic use the event month and year when exact meeting days are unverified.
