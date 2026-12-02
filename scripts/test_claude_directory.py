import json
import unittest
from pathlib import Path


class ClaudeDirectoryTests(unittest.TestCase):
    def test_published_tree_matches_the_scoped_connector(self):
        tree = Path(__file__).resolve().parents[1] / "distributions/claude-directory"
        entry, = json.loads((tree / ".claude-plugin/marketplace.json").read_text())["plugins"]
        self.assertEqual(entry["source"], "./plugins/lead-scorer-outreach")
        plugin = tree / entry["source"]
        manifest = json.loads((plugin / ".claude-plugin/plugin.json").read_text())
        self.assertEqual(entry["version"], manifest["version"])
        servers = json.loads((plugin / ".mcp.json").read_text())["mcpServers"]
        self.assertEqual(set(servers), {"lead-scorer"})
        self.assertEqual(servers["lead-scorer"]["url"], "https://mcp.lead-scorer.com/mcp/claude")
        self.assertEqual(servers["lead-scorer"]["type"], "http")
        self.assertNotIn("mcpServers", manifest)
        self.assertNotIn("hooks", manifest)
        self.assertEqual(
            {p.parent.name for p in (plugin / "skills").glob("*/SKILL.md")},
            {"company-shortlist", "product-scoring-rubric"},
        )
