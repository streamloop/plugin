---
name: streaming-to-destinations
description: "Link saved destinations to a Streamloop stream, explain private RTMP setup, connect YouTube with Google, check a broadcast or change its metadata. Use when managing Streamloop outputs. Skip channel-wide analytics, standalone video editing and unrelated platform questions."
---
# Streaming to destinations

A destination is a saved connection with a `dest_…` id. A stream supports up to five destinations, including at most one YouTube channel connected via OAuth. Disabled outputs count toward the limit.

## Find or connect a destination

1. Start with `destination_list { kind?, name? }`. Match the requested name and status. Clarify ambiguous names before editing or linking. For existing outputs, inspect `stream_get { id }` first and skip duplicates.
2. For a new connection, `destination_connection_hints { platform }` gives provider instructions, public ingest endpoints where available and platform limits. Supported names include `youtube`, `twitch`, `facebook`, `x`, `kick`, `tiktok`, `linkedin`, `telegram` and `other`.
3. For YouTube, `destination_create_youtube_oauth {}` returns a consent link and available channels. The user approves in Google. Refresh the list, confirm the intended channel and call `destination_create_youtube_oauth { channelId, name? }` with the returned channel ID. When authorization expires, have the user reconnect through consent.
4. For RTMP, the user opens the loop in the Streamloop dashboard and chooses **Add destination**. They enter or rotate connection details there. Never ask for, repeat, store or send private ingest addresses, passwords or stream keys through chat or MCP. If a key has been shared in chat, recommend rotating it privately. Once saved, find the destination again by name.

## Link and verify

On a stopped stream, use `stream_add_output { streamId, destinationId }` once for each requested destination. Check `stream_get` for the saved outputs and their enabled states. Linking leaves a draft off air. Respect any instruction to keep it that way. A preflight checks configuration and cannot prove that a remote receiver accepts video.

`destination_update { id, name }` renames a saved destination. `stream_remove_output` unlinks one output. `destination_remove { id }` archives the destination in the workspace. Explain the scope and confirm before renaming, unlinking or removing.

During a broadcast, `stream_toggle_output { streamId, destinationId, enabled: false }` takes one of several outputs off air immediately. Disabling the last one is refused. Adding, enabling or unlinking an output requires a stopped stream. Explain any interruption and obtain approval before changing live output, stopping or restarting a broadcast.

## YouTube broadcasts

Use `stream_update_youtube_broadcast_settings` for an OAuth-linked channel. Confirm the title, privacy, audience and any public changes before writing. Ask the user for `madeForKids` when needed. For a thumbnail, use a ready image from the library with `thumbnailSource: "custom"` and `thumbnailObjectID`. See running-24-7-loops for private uploads. `scheduleOnYoutubeWhenScheduled` can make a scheduled broadcast visible as upcoming. After reconnection, `retryMirror: true` retries the mirrored schedule. During a stream, `stream_get` reports `youtubeLiveStats` when available.

Changing `runBackupStream` with `stream_update` can change delivery to YouTube’s backup server while live. Explain the effect and obtain confirmation before changing it. Extra destinations and backup can increase credit usage. Use `account_get` for current usage and balance.
