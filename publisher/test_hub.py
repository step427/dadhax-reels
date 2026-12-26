import importlib.util
import json
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

# The script inspects argv while it is imported.
sys.argv = ["hub.py"]
_spec = importlib.util.spec_from_file_location("hub_under_test", Path(__file__).parent / "hub.py")
hub = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(hub)

CT = timezone(timedelta(hours=-6))


def reel(permalink, file, title, posted_at, views, ratio):
    return {"permalink": permalink, "file": file, "title": title,
            "posted_at": posted_at, "views": views, "reach": views + 10,
            "saves": 3, "awt_s": 8, "ratio_pct": ratio}


class HubTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name)
        (self.repo / "stats").mkdir()
        hub.REPO = self.repo
        hub.OUT = self.repo / "out.html"
        today = datetime.now(CT).date()
        self.date_recent = (today - timedelta(days=1)).isoformat()
        self.date_old = (today - timedelta(days=9)).isoformat()
        parent = reel("https://fake.test/parent", "parent.mp4", "Parent Reel",
                      self.date_old + "T09:00:00", 100, 40)
        child = reel("https://fake.test/child", "child.mp4", "<b>x</b>",
                     self.date_recent + "T09:00:00", 85, 46)
        (self.repo / "stats/retention.json").write_text(json.dumps({
            "written": "2026-12-20", "reels": [parent, child]}), encoding="utf-8")
        insights = [
            {"permalink": r["permalink"], "file": r["file"], "day": self.date_recent,
             "views": r["views"], "reach": r["reach"], "saves": r["saves"],
             "awt_s": (9 if r["file"] == "child.mp4" else 8), "shares": 2, "dur_s": 20}
            for r in (parent, child)]
        (self.repo / "stats/insights.jsonl").write_text(
            "\n".join(json.dumps(x) for x in insights) + "\n", encoding="utf-8")
        (self.repo / "queue.json").write_text(json.dumps({"items": [
            {"status": "posted", "recut_of": "parent.mp4",
             "permalink": "https://fake.test/child", "posted_at": child["posted_at"],
             "title": "<b>x</b>"}]}), encoding="utf-8")
        (self.repo / "stats/crossposts.json").write_text(json.dumps([
            {"platform": "FakeSite", "url": "https://fake.test/cross",
             "file": "child.mp4", "date": self.date_recent}]), encoding="utf-8")

    def test_full_page_has_titles_verdict_and_escaped_html(self):
        hub.main()
        page = hub.OUT.read_text(encoding="utf-8")
        self.assertIn("Parent Reel", page)
        self.assertIn("&lt;b&gt;x&lt;/b&gt;", page)
        self.assertIn("WIN", page)
        self.assertNotIn("<b>x</b>", page)

    def _build_without(self, missing):
        stats = self.repo / "stats"
        for p in stats.iterdir():
            p.unlink()
        (stats / "retention.json").write_text(json.dumps({"written": "?", "reels": []}), encoding="utf-8")
        (stats / "insights.jsonl").write_text("", encoding="utf-8")
        (stats / "crossposts.json").write_text("[]", encoding="utf-8")
        (self.repo / "queue.json").write_text('{"items": []}', encoding="utf-8")
        if missing == "all":
            for p in stats.iterdir():
                p.unlink()
            (self.repo / "queue.json").unlink()
        else:
            (stats / missing).unlink()
        hub.main()
        self.assertTrue(hub.OUT.is_file())

    def test_missing_retention_still_writes_page(self):
        self._build_without("retention.json")

    def test_missing_crossposts_still_writes_page(self):
        self._build_without("crossposts.json")

    # EXPECTED-FAIL (script bug, reported 2026-12-26): main() reads stats/insights.jsonl outside the guarded load(), so a missing file crashes the page build.
    @unittest.expectedFailure
    def test_missing_insights_still_writes_page(self):
        self._build_without("insights.jsonl")

    # EXPECTED-FAIL: same line, with every stats file and queue.json absent.
    @unittest.expectedFailure
    def test_missing_everything_still_writes_page(self):
        self._build_without("all")

    def test_malformed_insights_line_is_skipped(self):
        path = self.repo / "stats/insights.jsonl"
        valid = json.loads(path.read_text(encoding="utf-8").splitlines()[0])
        path.write_text("{bad json}\n" + json.dumps(valid) + "\n", encoding="utf-8")
        hub.main()
        page = hub.OUT.read_text(encoding="utf-8")
        self.assertIn("Parent Reel", page)

    def test_verdict_boundaries_and_missing_data(self):
        p = {"ratio_pct": 40, "views": 100}
        self.assertEqual(hub.verdict({"ratio_pct": 45, "views": 80}, p), "WIN")
        self.assertEqual(hub.verdict({"ratio_pct": 34, "views": 100}, p), "LOSS")
        self.assertEqual(hub.verdict({"ratio_pct": 40, "views": 49}, p), "LOSS")
        self.assertEqual(hub.verdict({"ratio_pct": 44, "views": 79}, p), "TIE")
        self.assertEqual(hub.verdict(None, p), "")
        self.assertEqual(hub.verdict({"ratio_pct": 40, "views": 100}, None), "")

    def test_previous_week_delta_when_no_prior_reels(self):
        # Keep only a recent post; dates are derived from the current local date.
        data = json.loads((self.repo / "stats/retention.json").read_text(encoding="utf-8"))
        data["reels"] = [r for r in data["reels"] if r["posted_at"].startswith(self.date_recent)]
        (self.repo / "stats/retention.json").write_text(json.dumps(data), encoding="utf-8")
        hub.main()
        self.assertIn("no prior week to compare", hub.OUT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()

