# Filters, controls and view state

## Filters

Model operator choices with typed controls. Use a select with explicit options for a bounded dimension, a constrained number for a threshold, a toggle for a binary choice and a button for an event. For choices populated from data use stable row IDs and an understandable display label. Validate choices against the current allowed set. If a selection disappears, use a documented default or show the unavailable scope. Show the selected scope on air when it changes the interpretation.

A control may filter a derived table locally. For example, with observations containing a region field and a region control, use this formula after checking types/derived and the real schema.

    export default derive({ from: ['observations'], controls: ['region'] },
      ({ observations }, { controls }) => observations.rows.filter(row => row.region === controls.region))

Use the resulting rows for every linked headline, annotation and drawing. Controls are shared across the show. Private per-viewer filtering and cross-page URL state require a separate interactive surface. Never rely on a TV viewer hovering or clicking.

## View state

Record the active frame, scope, source timestamps, display period, display language and any meaningful user choices. Restore valid choices on an edit. A deep link into Studio does not itself reproduce a historical dataset. For a point-in-time comparison freeze a separate fixture with the parameters and original as-of date. If a filter requires a server call, use only supported typed request parameters, keeping the host and credentials fixed. For multi-source updates apply the dependent-calls guide.
