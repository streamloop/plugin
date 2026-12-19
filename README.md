# Streamloop

Use [Streamloop](https://streamloop.app) to turn a playlist into a 24/7 broadcast or design a scene with changing graphics and live data. The plugin connects your assistant to the hosted Streamloop MCP server and includes four skills. Start with a draft, check the preview and pick the saved destinations you want to use.

The Streamloop plugin is available under the [MIT License](LICENSE).

## Install

### Codex CLI

```sh
codex plugin marketplace add streamloop/plugin
codex plugin add streamloop@streamloop
```

Start a fresh session and connect Streamloop when prompted. Check the installed version with `codex plugin list`.

### Claude Code

```text
/plugin marketplace add streamloop/plugin
/plugin install streamloop@streamloop
```

Open `/mcp`, select Streamloop and sign in.

### Grok Build and Grok Bot

For [Grok Build](https://docs.grok.com/build/overview) in the terminal, review the [plugin files](plugin/) and [manifest](.cursor-plugin/plugin.json), then install the four skills and the hosted MCP connection.

```sh
grok plugin install streamloop/plugin --trust
grok inspect
grok mcp doctor streamloop
```

Start `grok` and open `/mcps` to sign in to Streamloop. In the Grok Build editor, you can also import the repository root from disk under **Customize** if local plugins are enabled. Check for four skills and one Streamloop server. Choose one installation method to avoid duplicate tools.

For [Grok Bot](https://docs.grok.com/grok-bot/computer-and-apps#connect-an-app) on desktop, open **Connect apps → Add a custom connector**. Name it **Streamloop**, choose **Remote HTTPS** and enter `https://mcp.streamloop.app/mcp`. Leave headers and client credentials blank. Choose **Add plugin** and sign in through Streamloop. This connection provides the hosted tools. Apps are available to all Bots on the same account.

Streamloop uses OAuth at `https://auth.streamloop.app`. Choose a test workspace and ask “List my Streamloop streams and tell me which are live.” Compare the answer with the [dashboard](https://streamloop.app/loops). An empty workspace should return no streams. For an existing draft, ask “Check whether this draft is ready to go live. Leave it off air.” Check that the draft and its schedule stay unchanged.

### Other clients

For a remote MCP connection in a compatible client, use `https://mcp.streamloop.app/mcp` and OAuth. In [ChatGPT Plugins](https://chatgpt.com/plugins), accounts with custom MCP access can choose **Add custom MCP server**. Use dynamic client registration if asked. A direct connection gives the client the hosted tools. The plugin also supplies the skills in this repository.

For clients that load skills separately, run `npx skills add streamloop/plugin` and connect the server in the client’s settings.

## Authorize your workspace

Sign in through the Streamloop window. Review the application, permissions and workspace names before choosing **Allow**. Anyone using the same connection in another chat shares its active workspace. Change or revoke access in **Connected Apps** in Streamloop.

- **Read** covers workspaces, streams, scenes, saved destinations, media, playlists, credits and usage. Switching between approved workspaces changes the connection’s selection.
- **Write** includes edits, publication, scheduling, starting and stopping streams. Some writes can replace content or remove a saved destination.
- **Destructive** also permits deleting streams or uploads and unlinking destinations. Confirm the affected items and the consequences before approving a change.

Keep passwords and camera credentials out of chat. To keep a stream key out of chat history, use **Add destination → Connect new destination → Custom RTMP** in the dashboard. In Claude and other clients that offer direct RTMP setup, you can also supply the destination key for Streamloop to save or replace. ChatGPT requires the dashboard for both actions. A stream can have up to five saved destinations, including one managed YouTube channel. Review the destination and visibility before broadcasting. Streaming and media preparation can use existing credits. The plugin can report usage and cannot buy credits or change a subscription.

Creating or revising a **Smart order** uses existing credits for each request, including clarifications. Review the current charge and affected playlists before approving. An AI provider through OpenRouter processes the instructions, time zone and any relevant playlist item IDs, names, types and durations. Revisions can include earlier messages about that order and item details from an assigned playlist. Applying, removing or revising a shared order can change live playback.

## Try it

- “List my Streamloop streams and tell me which ones are live.”
- “Check whether my Streamloop stream is ready to go live. Ask me which one if needed.”
- “Help me design a Streamloop scene with a lower third. Show a preview and keep it in draft.”

A readiness check covers the Streamloop configuration. Confirm that your receiving platform is set up separately. A published scene updates any running stream that uses it. Starting a broadcast requires a separate action. Revoking access leaves saved content and running or scheduled streams in place.

## Use a chat attachment

Attach a logo and ask “Add this logo to my Streamloop scene as a small corner image. Show a preview and keep it in draft.” To use a clip, ask “Save the attached video to Streamloop and add it once to the end of my video playlist.” Name the loop in your message.

When you ask to use the file, Streamloop saves a copy in the selected workspace library. A draft can use the copy after the temporary chat link expires. Workspace members can see it. Remove the copy in the library when it is no longer in use. For design inspiration alone, specify that the picture is a reference.

ChatGPT can pass PNG and JPEG images, compatible WebP and GIF stills, and supported audio and video files. Availability depends on your client and account. Images are limited to 16 megapixels and 32 MiB after conversion. The transfer limit is 128 MiB per file. You can also upload through the [Streamloop library](https://streamloop.app/library) and refer to the saved file by name.

## Skills

| Skill | Use it to |
| --- | --- |
| `streamloop` | Check access, choose a workspace, read credit usage and follow the confirmation rules |
| `running-loops` | Import media, arrange playlists, schedule a loop and link destinations or YouTube |
| `building-scenes` | Build, lay out, animate, preview, publish or roll back a scene |
| `scene-data-and-script` | Bring in data, add controls and a script, and set up feeds and fallbacks |

## Preview a scene

Read `stream_get` to find the scene ID. Use `scene_get` with `path: "types"` for the available bindings. To inspect a draft frame named `board`, request `paths: ["frame/board", "types/frame"]` and read `values["types/frame"].declarations`. For a published revision or an image, request one `path` at a time.

This frame displays a feed named `studioFeed` once it has a picture. The operator sets up the feed privately in Studio.

```jsx
<Frame>
  {sources.studioFeed.status === "live" ? (
    <Video source="studioFeed" w={1920} h={1080} />
  ) : (
    <Text x={96} y={96}>We’ll be right back</Text>
  )}
</Frame>
```

Use `scene_preview` with the scene ID and `path: "frame/board"` to display the original PNG in a compatible chat. Add `state: "published"` for the latest publication or `revision` for an earlier one. Clients can also request an image with `scene_get` and `as: "image"`.

For motion, follow `links.studio` and choose **Present** in Studio. Keep the link fragment to select the resource. If several streams share a scene, choose the matching entry in `links.studios`. Review all affected streams before publishing.

## Source and support

The release copies `plugin/streamloop/` from the Streamloop Live Scene repository into `plugin/` here. When updating the mirror, match the version and skill paths in [the Grok Build manifest](.cursor-plugin/plugin.json) to the release. The skills are written for external clients and rely on the hosted tools for reference detail. The [OpenAI packaging script](tools/package_openai.py) builds the compatibility ZIP with explicit OAuth settings. From the repository root, use Python 3.9 or later.

```sh
python3 -B -m unittest discover -s tools
python3 tools/package_openai.py plugin /tmp/streamloop.zip
```

[Setup guide](https://streamloop.app/docs/use-with-ai) · [MCP tools](https://streamloop.app/docs/api-reference/mcp/tools) · [Privacy](https://streamloop.app/privacy) · [Terms](https://streamloop.app/terms) · [Support](https://streamloop.app/contact)
