import datetime as dt
import tempfile
import unittest
from pathlib import Path

from araclar.hafta import (
    cmd_blog,
    cmd_feedback,
    cmd_hayir,
    cmd_publish_en,
    cmd_status,
    cmd_til,
    resolve_private_root,
    run_opsec_and_integrity_check,
)


class TestHaftaCli(unittest.TestCase):
    def test_status_works_without_private_root_and_handles_boundary_dates(self):
        with tempfile.TemporaryDirectory() as tmp:
            pub = Path(tmp) / "2027"
            pub.mkdir()
            out_w00 = cmd_status(pub, None, dt.date(2026, 12, 30))
            self.assertIn("W00", out_w00)
            out_w00_nye = cmd_status(pub, None, dt.date(2026, 12, 31))
            self.assertIn("W00", out_w00_nye)
            out_w52 = cmd_status(pub, None, dt.date(2027, 12, 31))
            self.assertIn("W52", out_w52)
            out_after = cmd_status(pub, None, dt.date(2028, 1, 1))
            self.assertIn("2027", out_after)

    def test_til_is_idempotent_and_never_overwrites(self):
        with tempfile.TemporaryDirectory() as tmp:
            pub = Path(tmp) / "2027"
            p1, created1 = cmd_til(pub, dt.date(2026, 12, 31), "Ilk Gun")
            self.assertTrue(created1)
            p1.write_text("KEEP ME\n", encoding="utf-8")
            p2, created2 = cmd_til(pub, dt.date(2026, 12, 31), "Baska")
            self.assertFalse(created2)
            self.assertEqual(p2.read_text(encoding="utf-8"), "KEEP ME\n")

    def test_blog_validates_slug_and_splits_public_and_private_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            pub, priv = Path(tmp) / "2027", Path(tmp) / "2027-ozel"
            pub.mkdir()
            priv.mkdir()
            with self.assertRaises(ValueError):
                cmd_blog(pub, priv, "Bad Slug!", dt.date(2027, 1, 20))
            files = cmd_blog(pub, priv, "linux-selinux-deep-dive", dt.date(2027, 1, 20), "SELinux")
            tr_file = pub / "icerik/blog/2027-01-20-linux-selinux-deep-dive/tr.md"
            en_draft = priv / "icerik-taslak/blog/2027-01-20-linux-selinux-deep-dive/en-draft.md"
            en_notes = priv / "icerik-taslak/blog/2027-01-20-linux-selinux-deep-dive/en-notes.md"
            self.assertTrue(tr_file.is_file())
            self.assertTrue(en_draft.is_file())
            self.assertTrue(en_notes.is_file())
            self.assertFalse((pub / "icerik/blog/2027-01-20-linux-selinux-deep-dive/en-draft.md").exists())
            self.assertIn("tr", files)
            tr_file.write_text("MY DRAFT\n", encoding="utf-8")
            cmd_blog(pub, priv, "linux-selinux-deep-dive", dt.date(2027, 1, 20), "Other")
            self.assertEqual(tr_file.read_text(encoding="utf-8"), "MY DRAFT\n")

    def test_publish_en_promotes_draft_to_published(self):
        with tempfile.TemporaryDirectory() as tmp:
            pub, priv = Path(tmp) / "2027", Path(tmp) / "2027-ozel"
            pub.mkdir()
            priv.mkdir()
            cmd_blog(pub, priv, "selinux-basics", dt.date(2027, 1, 20), "SELinux Temelleri")
            src = priv / "icerik-taslak/blog/2027-01-20-selinux-basics/en-draft.md"
            src.write_text(
                "---\ntitle: SELinux Basics\ndate: 2027-01-20\nweek: W03\nquarter: Q1\n"
                "tags: linux\nsummary: Basics\nstatus: draft\n---\nEnglish body\n",
                encoding="utf-8",
            )
            out_en = cmd_publish_en(pub, priv, "2027-01-20-selinux-basics", source_en=src)
            self.assertIn("status: published", out_en.read_text(encoding="utf-8"))
            self.assertIn(
                "status: published",
                (pub / "icerik/blog/2027-01-20-selinux-basics/tr.md").read_text(encoding="utf-8"),
            )

    def test_hayir_refuses_without_private_root_and_appends_when_present(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(FileNotFoundError):
                cmd_hayir(None, "Yeni SaaS", "Odak disi", dt.date(2027, 1, 5))
            priv = Path(tmp) / "2027-ozel"
            priv.mkdir()
            log = cmd_hayir(priv, "Yeni SaaS", "Odak disi", dt.date(2027, 1, 5))
            self.assertIn("Yeni SaaS", log.read_text(encoding="utf-8"))

    def test_feedback_renders_5_point_agenda(self):
        with tempfile.TemporaryDirectory() as tmp:
            pub, priv = Path(tmp) / "2027", Path(tmp) / "2027-ozel"
            pub.mkdir()
            priv.mkdir()
            out = cmd_feedback(pub, priv, "W00", dt.date(2026, 12, 31))
            self.assertIn("W00", out)
            self.assertIn("OPSEC", out)

    def test_opsec_check_catches_generic_and_private_denylist_leaks(self):
        with tempfile.TemporaryDirectory() as tmp:
            pub, priv = Path(tmp) / "2027", Path(tmp) / "2027-ozel"
            (pub / "labs").mkdir(parents=True)
            priv.mkdir()
            (priv / "opsec-denylist.txt").write_text("secret-corp-token\n", encoding="utf-8")
            (pub / "labs/leak.md").write_text(
                "Host: example.gov.tr /Users/alice secret-corp-token\n", encoding="utf-8"
            )
            (pub / "labs/.DS_Store").write_bytes(b"junk")
            (pub / "labs/en-draft.md").write_text("draft\n", encoding="utf-8")
            post = pub / "icerik/blog/2027-01-20-broken"
            post.mkdir(parents=True)
            (post / "tr.md").write_text(
                "---\ntitle: Test\ndate: 2027-01-20\nquarter: Q1\nstatus: published\n---\nBody\n",
                encoding="utf-8",
            )
            errors = run_opsec_and_integrity_check(pub, private_root=priv)
            joined = "\n".join(errors)
            self.assertIn("leak.md", joined)
            self.assertIn("gov-domain", joined)
            self.assertIn("abs-home-path", joined)
            self.assertIn("private-denylist", joined)
            self.assertIn(".DS_Store", joined)
            self.assertIn("en-draft.md", joined)
            self.assertIn("en.md", joined)

    def test_publish_en_refuses_overwrite_without_force_and_blocks_traversal(self):
        with tempfile.TemporaryDirectory() as tmp:
            pub, priv = Path(tmp) / "2027", Path(tmp) / "2027-ozel"
            pub.mkdir()
            priv.mkdir()
            cmd_blog(pub, priv, "no-clobber", dt.date(2027, 1, 20), "Baslik")
            src = priv / "icerik-taslak/blog/2027-01-20-no-clobber/en-draft.md"
            src.write_text(
                "---\ntitle: First\ndate: 2027-01-20\nweek: W03\nquarter: Q1\nstatus: draft\n---\nBody1\n",
                encoding="utf-8",
            )
            cmd_publish_en(pub, priv, "2027-01-20-no-clobber", source_en=src)
            with self.assertRaises(FileExistsError):
                cmd_publish_en(pub, priv, "2027-01-20-no-clobber", source_en=src)
            out_en = cmd_publish_en(pub, priv, "2027-01-20-no-clobber", source_en=src, force=True)
            self.assertTrue(out_en.is_file())
            with self.assertRaises(ValueError):
                cmd_publish_en(pub, priv, "../escape", source_en=src)

    def test_opsec_check_catches_status_case_and_en_without_tr_published(self):
        with tempfile.TemporaryDirectory() as tmp:
            pub = Path(tmp) / "2027"
            p1 = pub / "icerik/blog/2027-01-20-upper"
            p1.mkdir(parents=True)
            (p1 / "tr.md").write_text(
                "---\ntitle: U\ndate: 2027-01-20\nquarter: Q1\nstatus: PUBLISHED\n---\nBody\n",
                encoding="utf-8",
            )
            p2 = pub / "icerik/blog/2027-01-21-mismatch"
            p2.mkdir(parents=True)
            (p2 / "tr.md").write_text(
                "---\ntitle: M\ndate: 2027-01-21\nquarter: Q1\nstatus: draft\n---\nBody\n",
                encoding="utf-8",
            )
            (p2 / "en.md").write_text(
                "---\ntitle: M\ndate: 2027-01-21\nquarter: Q1\nstatus: published\n---\nBody\n",
                encoding="utf-8",
            )
            joined = "\n".join(run_opsec_and_integrity_check(pub))
            self.assertIn("2027-01-20-upper", joined)
            self.assertIn("2027-01-21-mismatch", joined)

    def test_opsec_check_scoping_explicit_private_root_and_bad_regex(self):
        import subprocess
        with tempfile.TemporaryDirectory() as tmp:
            pub, priv = Path(tmp) / "2027", Path(tmp) / "2027-ozel"
            (pub / "labs/dist").mkdir(parents=True)
            (pub / "tests").mkdir(parents=True)
            priv.mkdir()
            (pub / "labs/dist/leak.md").write_text("x.gov.tr\n", encoding="utf-8")
            (pub / "tests/rogue.md").write_text("y.gov.tr\n", encoding="utf-8")
            (pub / "labs/opsec-denylist.txt").write_text("secret\n", encoding="utf-8")
            (priv / "opsec-denylist.txt").write_text("[invalid-regex\n", encoding="utf-8")
            # Also initialize a temp git repo with a leaked .gov.tr author email
            subprocess.run(["git", "-C", str(pub), "init", "-q"], check=True)
            subprocess.run(["git", "-C", str(pub), "config", "user.name", "Test"], check=True)
            subprocess.run(["git", "-C", str(pub), "config", "user.email", "u@agency.gov.tr"], check=True)
            (pub / "README.md").write_text("Clean\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(pub), "add", "README.md"], check=True)
            subprocess.run(["git", "-C", str(pub), "commit", "-q", "-m", "init"], check=True)

            with self.assertRaises(FileNotFoundError):
                resolve_private_root(pub, Path(tmp) / "does-not-exist")
            # Unrelated temp public_root should not auto-bind to ~/gravity/projeler/2027-ozel
            with tempfile.TemporaryDirectory() as other_tmp:
                unrelated = Path(other_tmp) / "isolated" / "2027"
                unrelated.mkdir(parents=True)
                self.assertIsNone(resolve_private_root(unrelated))

            joined = "\n".join(run_opsec_and_integrity_check(pub, private_root=priv))
            self.assertIn("labs/dist/leak.md", joined)
            self.assertIn("tests/rogue.md", joined)
            self.assertIn("opsec-denylist.txt", joined)
            self.assertIn("denylist-regex-error", joined)
            self.assertIn("git-author-leak", joined)
