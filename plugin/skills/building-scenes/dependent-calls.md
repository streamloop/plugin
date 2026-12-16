# When one input depends on another

First consider a single authorized request that returns the complete observation. A latest-complete-day query can often include the measures for that day. If separate inputs are necessary, define an acyclic chain and identify what invalidates each downstream result.

Example — find the latest closed reporting day, then display regions for that day. Fetch a table of reporting dates and a bounded table of regional observations independently when possible. A derived table selects the most recent complete day and filters the second input by that exact date. Validate that all required regions are present. Return no comparison until periods agree.

If the second network request truly requires an ID returned by the first, use a connector that explicitly supports this or a trusted upstream adapter. A derived formula cannot make requests. Validate an ID against its allowed type and scope before passing it on. Never construct a new host, credentials or arbitrary query text from a row. Bound fan-out and retries. Discard out-of-order results, retain the previous complete generation with its timestamp only while valid, and explain which dependency is missing.
