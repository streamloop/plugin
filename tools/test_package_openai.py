import json
import shutil
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

from package_openai import package


class OpenAIPackageTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.source = self.folder / "streamloop"
        shutil.copytree(Path(__file__).resolve().parents[1] / "plugin", self.source)
        self.target = self.folder / "streamloop.zip"

    def edit(self, name, change):
        path = self.source / name
        data = json.loads(path.read_bytes())
        change(data)
        path.write_text(json.dumps(data))
        with self.assertRaises(ValueError):
            package(self.source, self.target)

    def test_artifact(self):
        (self.source / ".env").write_text("excluded")
        (self.source / "skills" / "streamloop" / "debug.log").write_text("excluded")
        package(self.source, self.target)
        original = self.target.read_bytes()
        package(self.source, self.target)
        self.assertEqual(self.target.read_bytes(), original)
        with ZipFile(self.target) as archive:
            self.assertIsNone(archive.testzip())
            contents = archive.namelist()
            self.assertEqual(contents, sorted(set(contents)))
            self.assertEqual(sum(name.endswith("/SKILL.md") for name in contents), 4)
            self.assertIn("skills/building-scenes/layouts.md", contents)
            for filename in ("Figtree400.ttf", "Figtree500.ttf", "Figtree600.ttf", "Figtree700.ttf", "Newsreader400.ttf", "figtree-OFL.txt", "newsreader-OFL.txt"):
                key = "assets/fonts/" + filename
                self.assertEqual(archive.read(key), (self.source / key).read_bytes())
            self.assertNotIn("plugin.json", contents)
            self.assertNotIn(".env", contents)
            self.assertNotIn("skills/streamloop/debug.log", contents)
            manifest = json.loads(archive.read(".codex-plugin/plugin.json"))
            interface = manifest["interface"]
            ext = manifest["extensions"]["com.openai"]
            self.assertNotIn("interface", ext)
            for path in [interface["logo"], interface["composerIcon"], ext["onboardingSkill"]]:
                self.assertIn(path.removeprefix("./"), contents)
            mcp = json.loads(archive.read(manifest["mcpServers"].removeprefix("./")))
            server = mcp["mcpServers"]["streamloop"]
            auth = server["extensions"]["com.openai"]["auth"]
            self.assertEqual(auth["resource"], server["url"])
            self.assertEqual(auth["client"], {"mode": "dcr"})
            for key in ["authorizationUrl", "tokenUrl", "registrationUrl"]:
                self.assertTrue(auth[key].startswith("https://auth.streamloop.app/"))
            cases = ext["review"]["test_cases"]
            self.assertEqual([len(cases[k]) for k in ("positive", "negative")], [5, 3])
            self.assertFalse(ext["review"]["commerce"])

    def test_smart_order_charges_and_sharing_are_visible_before_approval(self):
        package(self.source, self.target)
        with ZipFile(self.target) as archive:
            manifest = json.loads(archive.read(".codex-plugin/plugin.json"))
            self.assertIn("Smart order", manifest["interface"]["longDescription"])
            self.assertIn("Smart order", manifest["extensions"]["com.openai"]["review"]["commerce_description"])
            for name in ("streamloop", "running-loops"):
                skill = archive.read(f"skills/{name}/SKILL.md").decode()
                self.assertIn("customOrderCreditsPerTurn", skill)
                self.assertIn("OpenRouter", skill)
                self.assertIn("live playback", skill)
            self.assertIn("playlistsCount", skill)
            self.assertIn("Never retry a paid request automatically", skill)
            self.assertIn("OpenRouter", archive.read("README.md").decode())

    def test_first_publication_checks_for_a_revision_before_comparing(self):
        package(self.source, self.target)
        with ZipFile(self.target) as archive:
            scene = archive.read("skills/building-scenes/SKILL.md").decode()
            self.assertLess(scene.index("scene_list_revisions"), scene.index('state: "published"'))
            onboarding = archive.read("skills/streamloop/SKILL.md").decode()
            self.assertIn("offline and unscheduled", onboarding)
            self.assertIn("Publishing never authorizes a broadcast", onboarding)

    def test_refuses_unexpected_server(self):
        self.edit("mcp.json", lambda data: data["mcpServers"].update(extra={}))

    def test_refuses_different_versions(self):
        self.edit(".claude-plugin/plugin.json", lambda data: data.update(version="0.0.0"))

    def test_refuses_incomplete_review(self):
        self.edit("plugin.json", lambda data: data["extensions"]["com.openai"]["review"]["test_cases"]["positive"].pop())

    def test_refuses_private_review_fields(self):
        self.edit("plugin.json", lambda data: data["extensions"]["com.openai"]["review"].update(test_credentials={}))

    def test_refuses_missing_skill(self):
        (self.source / "skills" / "running-loops" / "SKILL.md").unlink()
        with self.assertRaises(ValueError):
            package(self.source, self.target)

    def test_refuses_symlink(self):
        (self.source / "skills" / "streamloop" / "external.md").symlink_to(__file__)
        with self.assertRaises(ValueError):
            package(self.source, self.target)

    def test_refuses_unexpected_markdown(self):
        (self.source / "skills" / "streamloop" / "private-notes.md").write_text("excluded")
        with self.assertRaises(ValueError):
            package(self.source, self.target)

    def test_all_visual_guides_are_required(self):
        for name in ("typography", "designing-data", "design-defaults", "one-writer", "brief", "match"):
            path = self.source / "skills" / "building-scenes" / (name + ".md")
            value = path.read_bytes()
            path.unlink()
            with self.assertRaises(ValueError):
                package(self.source, self.target)
            path.write_bytes(value)

    def test_refuses_missing_reference(self):
        (self.source / "skills" / "building-scenes" / "layouts.md").unlink()
        with self.assertRaises(ValueError):
            package(self.source, self.target)

    def test_refuses_unexpected_review_case_fields(self):
        self.edit("plugin.json", lambda data: data["extensions"]["com.openai"]["review"]["test_cases"]["positive"][0].update(login="excluded"))

    def test_refuses_empty_prompt(self):
        self.edit("plugin.json", lambda data: data["extensions"]["com.openai"]["review"]["test_cases"]["negative"][0].update(prompt="  "))
