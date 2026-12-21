"""Unit tests for install.py (stdlib unittest; no network, no real $HOME)."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("install", ROOT / "install.py")
inst_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(inst_mod)

BIN = Path("/fake/rustxng")


def make_installer(home: Path, dry_run: bool = False) -> "inst_mod.Installer":
    inst = inst_mod.Installer(dry_run, "standard", BIN)
    inst.home = home
    return inst


class TestJsonc(unittest.TestCase):
    def test_strip_comments_and_trailing_commas(self):
        text = '{\n// comment\n"a": 1,\n/* block */ "b": [1, 2,],\n}'
        self.assertEqual(inst_mod.load_json_flexible(text), {"a": 1, "b": [1, 2]})

    def test_comment_markers_inside_strings_survive(self):
        text = '{"url": "https://example.com/mcp", "note": "// not a comment"}'
        data = inst_mod.load_json_flexible(text)
        self.assertEqual(data["url"], "https://example.com/mcp")
        self.assertEqual(data["note"], "// not a comment")

    def test_invalid_raises(self):
        with self.assertRaises(Exception):
            inst_mod.load_json_flexible("{not json at all")


class TestEmbeddedSkill(unittest.TestCase):
    def test_embedded_matches_template_file(self):
        tpl = ROOT / "templates" / "opencode" / "skills" / "rustxng" / "SKILL.md"
        if tpl.exists():
            self.assertEqual(inst_mod.EMBEDDED_SKILL, tpl.read_text(encoding="utf-8"))


class TestMergeJson(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.home = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_preserves_unrelated_keys_and_backs_up(self):
        cfg = self.home / "opencode.json"
        cfg.write_text(json.dumps({"provider": {"sentinel": 1}}))
        inst = make_installer(self.home)
        ok = inst.merge_json(cfg, lambda d: d.__setitem__("added", True), "test")
        self.assertTrue(ok)
        data = json.loads(cfg.read_text())
        self.assertEqual(data["provider"]["sentinel"], 1)
        self.assertTrue(data["added"])
        self.assertTrue(list(self.home.glob("opencode.json.bak-rustxng-*")))

    def test_invalid_json_is_skipped_untouched(self):
        cfg = self.home / "bad.json"
        cfg.write_text("{oops")
        inst = make_installer(self.home)
        ok = inst.merge_json(cfg, lambda d: d.__setitem__("x", 1), "test")
        self.assertFalse(ok)
        self.assertEqual(cfg.read_text(), "{oops")

    def test_jsonc_file_merged(self):
        cfg = self.home / "opencode.jsonc"
        cfg.write_text('{\n// mine\n"keep": true,\n}\n')
        inst = make_installer(self.home)
        self.assertTrue(inst.merge_json(cfg, lambda d: d.__setitem__("added", 2), "test"))
        data = json.loads(cfg.read_text())
        self.assertEqual((data["keep"], data["added"]), (True, 2))

    def test_remove_json_entry(self):
        cfg = self.home / "c.json"
        cfg.write_text(json.dumps({"mcpServers": {"rustxng": {"command": "x"}, "keep": {}}}))
        inst = make_installer(self.home)
        inst.remove_json_entry(cfg, ("mcpServers", "rustxng"), "test")
        data = json.loads(cfg.read_text())
        self.assertNotIn("rustxng", data["mcpServers"])
        self.assertIn("keep", data["mcpServers"])


class TestCodexSection(unittest.TestCase):
    SECTION = '[mcp_servers.rustxng]\ncommand = "/x"\nargs = ["mcp"]\n'

    def test_replace_preserves_others(self):
        text = 'model = "m"\n\n[mcp_servers.other]\ncommand = "o"\n'
        out = inst_mod.replace_codex_section(text, self.SECTION)
        self.assertIn('model = "m"', out)
        self.assertIn("[mcp_servers.other]", out)
        self.assertIn("[mcp_servers.rustxng]", out)

    def test_replace_is_idempotent(self):
        text = 'model = "m"\n\n[mcp_servers.other]\ncommand = "o"\n'
        once = inst_mod.replace_codex_section(text, self.SECTION)
        twice = inst_mod.replace_codex_section(once, self.SECTION)
        self.assertEqual(once, twice)

    def test_remove(self):
        text = 'model = "m"\n\n' + self.SECTION
        out = inst_mod.remove_codex_section(text)
        self.assertNotIn("rustxng", out)
        self.assertIn('model = "m"', out)


class TestContinueYaml(unittest.TestCase):
    def test_new_file_header(self):
        out = inst_mod.continue_yaml_upsert("", BIN, "standard")
        self.assertIn("schema: v1", out)
        self.assertIn("- name: rustxng", out)
        self.assertIn("type: stdio", out)

    def test_insert_into_existing_list_preserves_other(self):
        text = ("name: Local Config\nversion: 1.0.0\nschema: v1\n"
                "mcpServers:\n  - name: other\n    command: other\n")
        out = inst_mod.continue_yaml_upsert(text, BIN, "standard")
        self.assertIn("- name: other", out)
        self.assertIn("- name: rustxng", out)

    def test_upsert_replaces_not_duplicates(self):
        text = inst_mod.continue_yaml_upsert("", BIN, "standard")
        out = inst_mod.continue_yaml_upsert(text, BIN, "full")
        self.assertEqual(out.count("name: rustxng"), 1)
        self.assertIn("- full", out)

    def test_remove(self):
        text = inst_mod.continue_yaml_upsert("", BIN, "standard")
        out = inst_mod.continue_yaml_remove(text)
        self.assertNotIn("rustxng", out)


class TestMarkedBlock(unittest.TestCase):
    def test_remove_block(self):
        inst = inst_mod
        text = f"before\n{inst.MARK_START}\nbody\n{inst.MARK_END}\nafter\n"
        out = inst.remove_marked_block(text)
        self.assertIn("before", out)
        self.assertIn("after", out)
        self.assertNotIn("body", out)


class TestDetection(unittest.TestCase):
    def test_find_opencode_config_prefers_jsonc(self):
        with tempfile.TemporaryDirectory() as td:
            home = Path(td)
            cfg_dir = home / ".config" / "opencode"
            cfg_dir.mkdir(parents=True)
            (cfg_dir / "opencode.json").write_text("{}")
            self.assertEqual(inst_mod.find_opencode_config(home).name, "opencode.json")
            (cfg_dir / "opencode.jsonc").write_text("{}")
            self.assertEqual(inst_mod.find_opencode_config(home).name, "opencode.jsonc")

    def test_agent_present(self):
        with tempfile.TemporaryDirectory() as td:
            home = Path(td)
            (home / ".cursor").mkdir()
            never = lambda n: None  # noqa: E731
            self.assertTrue(inst_mod.agent_present("cursor", home, which_fn=never))
            self.assertFalse(inst_mod.agent_present("codex", home, which_fn=never))
            self.assertTrue(inst_mod.agent_present(
                "codex", home, which_fn=lambda n: "/usr/bin/codex"))


class TestUninstallAndProject(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.home = Path(self.tmp.name)
        self.inst = make_installer(self.home)

    def tearDown(self):
        self.tmp.cleanup()

    def test_uninstall_opencode(self):
        inst_mod.install_opencode(self.inst, ROOT / "templates")
        cfg = inst_mod.find_opencode_config(self.home)
        data = json.loads(cfg.read_text())
        self.assertIn("rustxng", data["mcp"]["servers"])
        inst_mod.uninstall_agent(self.inst, "opencode")
        data = json.loads(cfg.read_text())
        self.assertNotIn("rustxng", data["mcp"]["servers"])
        skill = self.home / ".config" / "opencode" / "skills" / "rustxng" / "SKILL.md"
        self.assertFalse(skill.exists())
        agents = (self.home / ".config" / "opencode" / "AGENTS.md")
        self.assertFalse(agents.exists())  # only our block was in it

    def test_uninstall_preserves_sentinel(self):
        oc_dir = self.home / ".config" / "opencode"
        oc_dir.mkdir(parents=True)
        (oc_dir / "opencode.json").write_text(json.dumps(
            {"provider": {"sentinel": 1},
             "mcp": {"servers": {"keep": {"type": "remote", "url": "https://x/mcp"}}}}))
        inst_mod.install_opencode(self.inst, ROOT / "templates")
        inst_mod.uninstall_agent(self.inst, "opencode")
        data = json.loads((oc_dir / "opencode.json").read_text())
        self.assertEqual(data["provider"]["sentinel"], 1)
        self.assertIn("keep", data["mcp"]["servers"])

    def test_project_cursor(self):
        proj = self.home / "proj"
        proj.mkdir()
        inst_mod.install_project_agent(self.inst, proj, "cursor", ROOT / "templates")
        cfg = json.loads((proj / ".cursor" / "mcp.json").read_text())
        self.assertIn("rustxng", cfg["mcpServers"])
        self.assertTrue((proj / ".cursor" / "rules" / "rustxng.mdc").exists())

    def test_status_entry_detection(self):
        path, configured = inst_mod._entry_present("cursor", self.home)
        self.assertFalse(configured)
        inst_mod.install_cursor(self.inst)
        _, configured = inst_mod._entry_present("cursor", self.home)
        self.assertTrue(configured)


if __name__ == "__main__":
    unittest.main(verbosity=2)
