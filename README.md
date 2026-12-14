# Streamloop skills

Skills that teach an AI agent to run [Streamloop](https://streamloop.app): 24/7 video loops, streaming to YouTube, Twitch and any RTMP platform (one stream to up to 5 at once), and live scenes, graphics, data and cameras built and taken to air. They work with the Streamloop MCP server at `https://mcp.streamloop.app/mcp` (OAuth, sign in as yourself) and, for code, the REST and Scenes APIs.

## Install

Any agent that reads skills:

```bash
npx skills add streamloop/plugin
```

Claude Code, which also adds the MCP server:

```text
/plugin marketplace add streamloop/plugin
/plugin install streamloop@streamloop
```

Only the MCP server, no skills: `claude mcp add --transport http streamloop https://mcp.streamloop.app/mcp`, or add `https://mcp.streamloop.app/mcp` as a connector in Claude, ChatGPT or Cursor.

## Skills

Read `streamloop` first: what Streamloop is, which kind of stream fits, the way to live, credits and the connection's workspace, and which skill comes next.

**For an assistant acting for someone with a Streamloop account**, through the MCP:

| Skill | For |
|---|---|
| `streamloop` | the base: the two kinds of stream and which to choose, the way to live, quality, credits, the workspace |
| `running-24-7-loops` | video streams: imports and uploads, playlists, play orders, schedules, live playlist changes, why a stream won't start |
| `streaming-to-destinations` | YouTube (signed in or by key), Twitch and any RTMP platform, multistream, YouTube broadcast settings |

Scenes, the same way (a live show instead of a video loop):

| Skill | For |
|---|---|
| `building-scenes` | a scene from nothing to on air: the scene tools, the way through, publishing, rolling back, what only the studio does |
| `composing-frames`, `animating-frames` | layout, type, colour and motion of each frame (`frame/<id>`) |
| `shaping-data`, `binding-live-data` | tables from URLs, sheets and formulas, and binding them in layers |
| `writing-components` | reusable lower thirds, score bugs, cards |
| `scripting-the-show` | timers, reactions to data and feeds, controls, state |
| `handling-media` | cameras, encoders, files, web pages, fallbacks, sound |
| `coding-web-pages` | a web page written as a layer |

Each skill is in `plugin/skills/<name>/SKILL.md`.

## Editing a live scene

Read `scene_get { sceneId, path: "types" }` to discover the scene’s inputs, frames and components. To edit a frame named `board`, fetch its code and TypeScript declarations together with `scene_get { sceneId, paths: ["frame/board", "types/frame"] }`. Use `values["types/frame"].declarations` for the JSX props, bindings and available helpers. The response includes compiler settings and examples.

For an RTMP input named `studioFeed`, the frame can show a message until the first picture is ready.

```jsx
<Frame>
  {sources.studioFeed.status === "live" ? (
    <Video source="studioFeed" w={1920} h={1080} />
  ) : (
    <Text x={96} y={96}>We’ll be right back</Text>
  )}
</Frame>
```

Use the `links.studio` URL returned with an edit to open the result in Studio. Keep the fragment so the editor selects the resource. If the scene belongs to multiple streams, use the matching entry in `links.studios`.

## Where the skills come from

Eight of the twelve skills come from the same source as Streamloop’s Studio assistant. Four are written for external agents. The release copies `plugin/streamloop` from `streamloop/live-scene` into `plugin/` here. Issues and suggestions are welcome in this repository. We maintain the text in the source repository.

Docs: https://streamloop.app/docs · MCP reference: https://streamloop.app/docs/api-reference/mcp/overview
