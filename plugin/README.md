# Streamloop

Create a live scene, turn your videos into a 24/7 playlist or check a broadcast in your [Streamloop](https://streamloop.app) workspace. A stream can use up to five saved destinations.

## Connect

Sign in to Streamloop through the OAuth window and select the workspaces you want to share. Review the permissions before choosing **Allow**. Keep passwords, camera credentials and stream keys out of chat. Add RTMP destinations privately in the dashboard.

In Claude Code, run `/plugin marketplace add streamloop/plugin` followed by `/plugin install streamloop@streamloop`. In a client with the plugin installed, open its connection settings to authorize Streamloop.

## Try it

- “List my Streamloop streams and tell me which ones are live.”
- “Check whether my Streamloop stream is ready to go live. Ask me which one if needed.”
- “Help me design a Streamloop scene with a lower third. Show a preview and keep it in draft.”

Ask to see a frame from the draft, the latest publication or an earlier revision. Compatible clients display the original PNG inline. If your client cannot display it, follow the Studio link. In Studio, use **Present** to check motion and timing in the local simulation while your stream stays off air.

Publishing a scene updates every running stream that uses it. Starting a broadcast is a separate action. Streaming and media preparation can use existing credits. The plugin can report usage and cannot purchase credits or change a subscription.

Creating or revising a **Smart order** uses existing credits for each request, including clarifications. Review the current charge and affected playlists before approving. An AI provider through OpenRouter processes the instructions, time zone and any relevant playlist item IDs, names, types and durations. Revisions can include earlier messages about that order and item details from an assigned playlist. Applying, removing or revising a shared order can change live playback.

## Data and access

The plugin connects to `https://mcp.streamloop.app/mcp`. The client sends the tool arguments needed for the action you request. Depending on the task, results can include workspace and stream names, playlists, destinations, usage, scene code, data rows and rendered previews. People with access to the workspace can see saved edits.

Use media and data you have permission to use. Streamloop contacts the sources you choose for imports, scene previews and live updates. Live streams send content to the destinations you enable. You can revoke the client’s access in Streamloop’s connected apps settings. Disconnecting a client leaves saved content and scheduled or running streams in the workspace.

[Privacy policy](https://streamloop.app/privacy) · [Terms](https://streamloop.app/terms) · [Support](https://streamloop.app/contact)

## Graphics

The four skills load design references on demand through building-scenes. Studio and MCP share typography, original and screenshot workflows, and data design. Check each frame once, fix reported issues and stop. Local proof fonts in assets/fonts include Figtree 400–700 and Newsreader 400 with their OFL licenses. Hosted playback uses registered family names.
