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

    def test_existing_scene_and_readiness_cases_match_the_skills(self):
        package(self.source, self.target)
        with ZipFile(self.target) as archive:
            manifest = json.loads(archive.read(".codex-plugin/plugin.json"))
            review = manifest["extensions"]["com.openai"]["review"]
            cases = review["test_cases"]["positive"]
            scene, = (c for c in cases if "scene_publish" in c["tools_triggered"])
            readiness, = (c for c in cases if "stream_preflight_check" in c["tools_triggered"])
            workflow = archive.read("skills/building-scenes/SKILL.md").decode()
            self.assertIn("`stream_get` with `id`", workflow)
            self.assertIn("scene_list_revisions", scene["tools_triggered"])
            self.assertIn("scene_list_revisions", workflow)
            self.assertIn("read-only", scene["expected_behavior"])
            self.assertIn("Ask before", scene["expected_behavior"])
            self.assertIn("Ask before", workflow)
            for topic in ("YouTube", "title", "audience", "video playlist"):
                self.assertIn(topic, readiness["expected_behavior"])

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

    def test_refuses_unexpected_review_case_fields(self):
        self.edit("plugin.json", lambda data: data["extensions"]["com.openai"]["review"]["test_cases"]["positive"][0].update(login="excluded"))

    def test_refuses_empty_prompt(self):
        self.edit("plugin.json", lambda data: data["extensions"]["com.openai"]["review"]["test_cases"]["negative"][0].update(prompt="  "))
