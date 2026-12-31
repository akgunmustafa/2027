import datetime as dt
import tempfile
import unittest
from pathlib import Path

from araclar.plan_data import (
    WEEKS,
    generate_marathon_files,
    get_week_by_code,
    get_week_for_date,
    render_master_plan,
)


class TestPlanData(unittest.TestCase):
    def test_exact_53_contiguous_weeks_from_dec30_to_dec31(self):
        self.assertEqual(len(WEEKS), 53)
        self.assertEqual(WEEKS[0].code, "W00")
        self.assertEqual(WEEKS[0].start_date, dt.date(2026, 12, 30))
        self.assertEqual(WEEKS[-1].code, "W52")
        self.assertEqual(WEEKS[-1].end_date, dt.date(2027, 12, 31))
        for i in range(1, len(WEEKS)):
            self.assertEqual(
                WEEKS[i].start_date,
                WEEKS[i - 1].end_date + dt.timedelta(days=1),
                f"Gap or overlap before {WEEKS[i].code}",
            )
        for w in WEEKS[1:52]:
            self.assertEqual(w.start_date.weekday(), 0, f"{w.code} not Monday")
            self.assertEqual(w.end_date.weekday(), 6, f"{w.code} not Sunday")

    def test_academic_protection_windows_are_pinned(self):
        self.assertEqual(get_week_for_date(dt.date(2026, 12, 31)).code, "W00")
        self.assertEqual(get_week_for_date(dt.date(2027, 1, 12)).mode, "FINAL-SINAV")
        self.assertEqual(get_week_for_date(dt.date(2027, 1, 19)).code, "W03")
        self.assertEqual(get_week_for_date(dt.date(2027, 2, 15)).mode, "OKUL+MARATON")
        self.assertEqual(get_week_for_date(dt.date(2027, 4, 14)).mode, "VIZE-KORUMA")
        self.assertEqual(get_week_for_date(dt.date(2027, 6, 8)).mode, "FINAL-KORUMA")
        self.assertIsNone(get_week_for_date(dt.date(2028, 1, 1)))
        self.assertEqual(get_week_by_code("w13").code, "W13")
        self.assertIsNone(get_week_by_code("W99"))

    def test_all_weeks_have_concrete_non_placeholder_content(self):
        master = render_master_plan()
        self.assertIn("W00", master)
        self.assertIn("W52", master)
        for w in WEEKS:
            self.assertTrue(w.title.strip(), w.code)
            self.assertTrue(w.tech_focus.strip(), w.code)
            self.assertTrue(w.deliverable.strip(), w.code)
            self.assertTrue(w.blog_topic.strip(), w.code)
            self.assertNotIn("TBD", w.title + w.tech_focus + w.deliverable)
            self.assertGreaterEqual(w.linkedin_quota, 1)

    def test_generator_does_not_overwrite_existing_files_without_force(self):
        with tempfile.TemporaryDirectory() as tmp:
            pub = Path(tmp) / "pub"
            priv = Path(tmp) / "priv"
            first = generate_marathon_files(pub, priv, force=False)
            self.assertEqual(first["created"], 107)  # 1 master + 53 pub + 53 priv
            self.assertEqual(first["skipped"], 0)
            w00 = pub / "haftalar" / "Q0" / "W00.md"
            w00.write_text("USER EDITED CONTENT\n", encoding="utf-8")
            second = generate_marathon_files(pub, priv, force=False)
            self.assertEqual(w00.read_text(encoding="utf-8"), "USER EDITED CONTENT\n")
            self.assertEqual(second["created"], 0)
            self.assertEqual(second["skipped"], 107)

    def test_public_plan_contains_no_job_search_or_private_career_terms(self):
        from araclar.plan_data import render_public_week

        forbidden = (
            "baş" + "vuru",
            "mül" + "akat",
            "tek" + "lif",
            "özel " + "kariyer",
            "özel " + "piyasa",
            "(pri" + "vate)",
        )
        master = render_master_plan().lower()
        for term in forbidden:
            self.assertNotIn(term, master, f"Public master plan leaked '{term}'")
        for w in WEEKS:
            rendered = render_public_week(w).lower()
            for term in forbidden:
                self.assertNotIn(term, rendered, f"Public {w.code} leaked '{term}'")
