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

Smart order requests use credits each time and send the instructions and playlist item details to an AI provider through OpenRouter.

## Use a chat attachment

Attach a logo and ask “Add this logo to my Streamloop scene as a small corner image. Show a preview and keep it in draft.” To use a clip, ask “Save the attached video to Streamloop and add it once to the end of my video playlist.” Name the loop in your message.

When you ask to use the file, Streamloop saves a copy in the selected workspace library. A draft can use the copy after the temporary chat link expires. Workspace members can see it. Remove the copy in the library when it is no longer in use. For design inspiration alone, specify that the picture is a reference.

ChatGPT can pass PNG and JPEG images, compatible WebP and GIF stills, and supported audio and video files. Availability depends on your client and account. Images are limited to 16 megapixels and 32 MiB after conversion. The transfer limit is 128 MiB per file. You can also upload through the [Streamloop library](https://streamloop.app/library) and refer to the saved file by name.

## Data and access

The plugin connects to `https://mcp.streamloop.app/mcp`. The client sends the tool arguments needed for the action you request. Depending on the task, results can include workspace and stream names, playlists, destinations, usage, scene code, data rows and rendered previews. People with access to the workspace can see saved edits.

Use media and data you have permission to use. Streamloop contacts the sources you choose for imports, scene previews and live updates. Live streams send content to the destinations you enable. You can revoke the client’s access in Streamloop’s connected apps settings. Disconnecting a client leaves saved content and scheduled or running streams in the workspace.

[Privacy policy](https://streamloop.app/privacy) · [Terms](https://streamloop.app/terms) · [Support](https://streamloop.app/contact)
