"""Keep the Grok Build entry point aligned with the portable release."""

import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def read_json(path):
    return json.loads((ROOT / path).read_bytes())


class GrokPluginTest(unittest.TestCase):
    def test_release(self):
        grok = read_json(".cursor-plugin/plugin.json")
        portable = read_json("plugin/plugin.json")
        for field in ("name", "version", "repository", "license"):
            self.assertEqual(grok[field], portable[field], field)
        self.assertEqual(grok["logo"], "plugin/assets/logo.svg")
        self.assertTrue((ROOT / grok["logo"]).is_file())
        skills = (ROOT / "plugin/skills").glob("*/SKILL.md")
        self.assertCountEqual(grok["skills"], [p.parent.relative_to(ROOT).as_posix() for p in skills])

    def test_repository_license(self):
        license_text = (ROOT / "LICENSE").read_bytes()
        self.assertTrue(license_text.startswith(b"MIT License"))
        self.assertEqual(license_text, (ROOT / "plugin/LICENSE").read_bytes())
        self.assertEqual(read_json(".cursor-plugin/plugin.json")["license"], "MIT")

    def test_hosted_connection(self):
        grok = read_json(".cursor-plugin/plugin.json")
        self.assertEqual(grok["mcpServers"], "./plugin/.mcp.json")
        portable = read_json("plugin/mcp.json")["mcpServers"]["streamloop"]
        self.assertEqual(read_json(grok["mcpServers"]), {
            "mcpServers": {"streamloop": {"type": "http", "url": portable["url"]}}
        })
