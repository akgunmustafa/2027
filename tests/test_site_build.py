import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from araclar.site_build import build_site, normalize_base_url, render_markdown


class TestSiteBuild(unittest.TestCase):
    def test_markdown_escapes_html_and_blocks_javascript_urls(self):
        md = (
            "# Hi <script>alert(1)</script>\n\n"
            "[click](javascript:alert(1))\n\n"
            "[safe](https://example.com/docs)\n\n"
            "```bash\necho '<b>raw</b>'\n```"
        )
        rendered = render_markdown(md)
        self.assertNotIn("<script>", rendered)
        self.assertNotIn("javascript:", rendered)
        self.assertIn('href="https://example.com/docs"', rendered)
        self.assertIn("&lt;b&gt;raw&lt;/b&gt;", rendered)

    def test_markdown_renders_tables_lists_and_blockquotes(self):
        md = (
            "> Key insight\n\n"
            "- Item **one**\n"
            "- Item `two`\n\n"
            "| Col A | Col B |\n"
            "| :--- | :--- |\n"
            "| val1 | val2 |\n"
        )
        rendered = render_markdown(md)
        self.assertIn("<blockquote>", rendered)
        self.assertIn("<strong>one</strong>", rendered)
        self.assertIn("<code>two</code>", rendered)
        self.assertIn("<table>", rendered)
        self.assertIn("<td>val1</td>", rendered)

    def test_build_skips_draft_and_half_translated_posts_and_prefixes_base_url(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "2027"
            out = Path(tmp) / "dist"
            p_pub = root / "icerik/blog/2027-01-20-proxmox-ha"
            p_pub.mkdir(parents=True)
            (p_pub / "tr.md").write_text(
                "---\ntitle: Proxmox HA\ndate: 2027-01-20\nweek: W03\nquarter: Q1\n"
                "tags: proxmox, linux\nsummary: Ozet\nstatus: published\n---\nMerhaba dunya\n",
                encoding="utf-8",
            )
            (p_pub / "en.md").write_text(
                "---\ntitle: Proxmox HA\ndate: 2027-01-20\nweek: W03\nquarter: Q1\n"
                "tags: proxmox, linux\nsummary: Summary\nstatus: published\n---\nHello world\n",
                encoding="utf-8",
            )
            p_half = root / "icerik/blog/2027-01-27-only-tr"
            p_half.mkdir(parents=True)
            (p_half / "tr.md").write_text(
                "---\ntitle: Yarim\ndate: 2027-01-27\nweek: W04\nquarter: Q1\nstatus: draft\n---\nTaslak\n",
                encoding="utf-8",
            )
            p_pub_missing_en = root / "icerik/blog/2027-02-03-missing-en"
            p_pub_missing_en.mkdir(parents=True)
            (p_pub_missing_en / "tr.md").write_text(
                "---\ntitle: Eksik EN\ndate: 2027-02-03\nweek: W05\nquarter: Q1\nstatus: published\n---\nYalniz TR\n",
                encoding="utf-8",
            )

            stats = build_site(root, out, base_url="/2027")
            self.assertEqual(stats["posts"], 1)
            en_post = (out / "en/posts/2027-01-20-proxmox-ha/index.html").read_text(encoding="utf-8")
            tr_post = (out / "tr/posts/2027-01-20-proxmox-ha/index.html").read_text(encoding="utf-8")
            self.assertIn("/2027/tr/posts/2027-01-20-proxmox-ha/", en_post)
            self.assertIn("/2027/en/posts/2027-01-20-proxmox-ha/", tr_post)
            self.assertIn("/2027/assets/style.css", en_post)
            self.assertNotIn("//assets/", en_post)
            self.assertNotIn("//tr/", en_post)
            self.assertFalse((out / "tr/posts/2027-01-27-only-tr").exists())
            self.assertFalse((out / "tr/posts/2027-02-03-missing-en").exists())
            ET.fromstring((out / "en/rss.xml").read_text(encoding="utf-8"))
            ET.fromstring((out / "tr/rss.xml").read_text(encoding="utf-8"))
            self.assertTrue((out / ".nojekyll").is_file())
            self.assertTrue((out / "en/roadmap/index.html").is_file())
            self.assertTrue((out / "tr/roadmap/index.html").is_file())

    def test_empty_blog_builds_cleanly(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "2027"
            (root / "icerik/blog").mkdir(parents=True)
            out = Path(tmp) / "dist"
            stats = build_site(root, out, base_url=normalize_base_url("/"))
            self.assertEqual(stats["posts"], 0)
            self.assertTrue((out / "en/index.html").is_file())
            self.assertTrue((out / "tr/index.html").is_file())
            self.assertTrue((out / "index.html").is_file())

    def test_markdown_terminates_on_hashtags_extra_hashes_and_dashes(self):
        import subprocess, sys
        for sample in ("----", "#Linux", "##### Five", "****", "---foo"):
            proc = subprocess.run(
                [sys.executable, "-c", "from araclar.site_build import render_markdown; import sys; print(render_markdown(sys.argv[1]))", sample],
                cwd=Path(__file__).resolve().parent.parent,
                capture_output=True,
                text=True,
                timeout=2.0,
                check=True,
            )
            self.assertTrue(proc.stdout.strip(), f"Empty output for {sample!r}")

    def test_markdown_blocks_protocol_relative_and_backslash_urls(self):
        rendered = render_markdown("[a](//evil.example/x) [b](/\\evil.example/y) [c](/2027/en/)")
        self.assertNotIn("evil.example", rendered)
        self.assertIn('href="/2027/en/"', rendered)

    def test_build_site_refuses_destructive_out_dir(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "2027"
            (root / "icerik/blog").mkdir(parents=True)
            with self.assertRaises(ValueError):
                build_site(root, root)
            with self.assertRaises(ValueError):
                build_site(root, root.parent)
            self.assertTrue((root / "icerik/blog").is_dir())
