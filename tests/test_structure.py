import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_PUBLIC_FILES = [
    ".gitignore",
    "README.md",
    "ANAYASA.md",
    "labs/README.md",
    "labs/q1-linux-network-breakfix/README.md",
    "labs/q2-proxmox-ha-migration/README.md",
    "labs/q3-iac-datacenter-automation/README.md",
    "labs/q4-prod-security-showcase/README.md",
]


class TestRepoStructure(unittest.TestCase):
    def test_required_public_files_exist(self):
        missing = [p for p in REQUIRED_PUBLIC_FILES if not (ROOT / p).is_file()]
        self.assertEqual(missing, [], f"Missing files: {missing}")

    def test_public_docs_have_no_absolute_home_paths(self):
        for rel in REQUIRED_PUBLIC_FILES:
            path = ROOT / rel
            if not path.is_file():
                self.fail(f"Missing required public file: {rel}")
            text = path.read_text(encoding="utf-8")
            self.assertNotIn("/Users/", text, rel)
            self.assertNotIn("/home/", text, rel)

    def test_pages_workflow_uses_sha256_compatible_checkout(self):
        wf = (ROOT / ".github" / "workflows" / "deploy-site.yml").read_text(encoding="utf-8")
        self.assertIn("actions/checkout@v6", wf)
        self.assertNotIn("actions/checkout@v4", wf)
