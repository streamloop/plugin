# Legacy scheduled refresh

The earlier shared-result scheduler is retired. A legacy invocation has no work to perform. Do not create a replacement automation, run a connector, republish a scene or change a schedule from that invocation.

When a person explicitly requests live updates, configure the source's supported refreshSeconds in the draft and inspect its row time and status. A value of zero means fetch once. Pick the interval for the feed's cadence and quota. A frame rotation and a broadcast start schedule are independent from data refresh.
