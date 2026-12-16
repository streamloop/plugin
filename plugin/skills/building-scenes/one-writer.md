# One owner per visible output

Assign each piece of the picture an owner before writing code. Name the editable elements and keep their boundaries stable through redraws.

| Part | Authoritative owner | Consumers |
| --- | --- | --- |
| Request, freshness, status | One data source per observation | A derived table or a bound component |
| Filter and page choice | Named operator control or show state | Declared calculation inputs |
| Rank, totals, change, narrative | One pure projection of the selected snapshot | Headline, labels, bars, captions and accessibility text |
| Title, fonts, offsets and palette | Editable frame, component or tokens | Drawing primitives |
| Chapter and elapsed time | One script or player | Active drawing and caption |

## Drawing lifecycle

Use one rendering function per visual region. Inside a web layer, React owns the subtree it renders. A chart owns its marks, value labels, annotation and optional tooltip. Keep unrelated operator copy outside it. Use stable keys for categories. Keep a declarative slot for optional copy and let the calculation return a complete valid phrase or nothing. Avoid appending duplicate marks, setting the same field in two handlers or starting a new request during rendering.

Mount persistent observers and clocks once. On every update resolve the current scope, check source status, calculate and render from the same observation. Cancel timers, observers and outstanding work on disposal. A hidden branch cannot be responsible for showing itself. Keep visibility and navigation in the parent and make a newly visible drawing correct on its first paint.

## Editing

For an older show, identify competing writers before migrating. Preserve the data contract. Move a single region at a time and verify it after a filter change, data update and re-entry. Keep artist edits to layout and copy separate from computed strings. Refresh from the latest draft before applying another edit. Never replace a complete show to change one label.
