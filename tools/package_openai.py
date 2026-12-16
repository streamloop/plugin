"""Build the OpenAI review ZIP from Streamloop's portable plugin directory."""

import argparse
import hashlib
import json
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


def encode(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()


def package(source, target):
    def read(name):
        path = source / name
        if path.is_symlink() or not path.resolve().is_relative_to(source.resolve()):
            raise ValueError(f"Unexpected link in {name}")
        return path.read_bytes()

    manifest = json.loads(read("plugin.json"))
    claude = json.loads(read(".claude-plugin/plugin.json"))
    if manifest["version"] != claude["version"] or not re.fullmatch(r"[0-9]+[.][0-9]+[.][0-9]+", manifest["version"]):
        raise ValueError("Set the same release version on both manifests")
    review = manifest["extensions"]["com.openai"]["review"]
    if review.keys() - {"test_cases", "commerce", "commerce_description"}:
        raise ValueError("Keep private reviewer access and instructions in the dashboard")
    cases = review["test_cases"]
    if set(cases) != {"positive", "negative"}:
        raise ValueError("Only positive and negative review cases belong in the package")
    for kind, count in [("positive", 5), ("negative", 3)]:
        fields = ["description", "prompt", "expected_behavior"]
        if kind == "positive":
            fields.append("tools_triggered")
        if len(cases[kind]) != count or not all(
            set(case) == set(fields) and all(isinstance(value, str) and value.strip() for value in case.values())
            for case in cases[kind]
        ):
            raise ValueError(f"Expected {count} completed {kind} cases")
    server = {"type": "streamable-http", "url": "https://mcp.streamloop.app/mcp"}
    if json.loads(read("mcp.json"))["mcpServers"] != {"streamloop": server}:
        raise ValueError("Check the Streamloop server URL and OAuth settings before packaging")
    # Codex CLI 0.177.4 rejects extensions on portable MCP entries. OpenAI's
    # compatibility format accepts the OAuth metadata required for review.
    del manifest["$schema"]
    manifest["interface"] = manifest["extensions"]["com.openai"].pop("interface")
    manifest["skills"] = "./skills/"
    manifest["mcpServers"] = "./.mcp.json"
    auth = {
        "type": "oauth",
        "client": {"mode": "dcr"},
        "authorizationUrl": "https://auth.streamloop.app/api/auth/oauth2/authorize",
        "tokenUrl": "https://auth.streamloop.app/api/auth/oauth2/token",
        "registrationUrl": "https://auth.streamloop.app/api/auth/oauth2/register",
        "resource": server["url"],
        "defaultScopes": ["streamloop:read", "streamloop:write", "streamloop:destructive", "offline_access"],
    }
    http = {"url": server["url"], "extensions": {"com.openai": {"auth": auth}}}
    files = {
        ".codex-plugin/plugin.json": encode(manifest),
        ".mcp.json": encode({"mcpServers": {"streamloop": http}}),
    }
    for name in ["README.md", "LICENSE", "assets/logo.svg"]:
        files[name] = read(name)
    for filename in ("Figtree400.ttf", "Figtree500.ttf", "Figtree600.ttf", "Figtree700.ttf", "Newsreader400.ttf", "figtree-OFL.txt", "newsreader-OFL.txt"):
        name = f"assets/fonts/{filename}"
        files[name] = read(name)
    skills = source / "skills"
    entries = set(skills.glob("*/SKILL.md"))
    if len(entries) != 4:
        raise ValueError("Expected all 4 Streamloop skills")
    references = (
        "admin-setup",
        "brief",
        "dependent-calls",
        "design-defaults",
        "design-system",
        "designing-data",
        "exporting",
        "features",
        "layouts",
        "looks",
        "match",
        "one-writer",
        "questions",
        "read-aloud",
        "remix",
        "scheduled-refresh-routine",
        "sources",
        "typography",
        "visual-short",
        "visual-short-script",
        "visual-short-skeleton",
    )
    entries.update(skills / "building-scenes" / f"{name}.md" for name in references)
    if set(skills.rglob("*.md")) != entries:
        raise ValueError("Check for missing references or extra Markdown files in skills")
    for path in entries:
        name = path.relative_to(source).as_posix()
        files[name] = read(name)
    interface = manifest["interface"]
    onboarding = manifest["extensions"]["com.openai"]["onboardingSkill"]
    for name in (onboarding, interface["logo"], interface["composerIcon"]):
        if name.removeprefix("./") not in files:
            raise ValueError(f"Missing plugin file {name}")
    # Stable paths, compression settings, permissions and timestamps.
    with ZipFile(target, "w") as archive:
        for name, data in sorted(files.items()):
            entry = ZipInfo(name)
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, data, compress_type=ZIP_DEFLATED, compresslevel=9)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("target", type=Path)
    args = parser.parse_args()
    package(args.source, args.target)
    print(hashlib.sha256(args.target.read_bytes()).hexdigest(), args.target.name, sep="  ")
