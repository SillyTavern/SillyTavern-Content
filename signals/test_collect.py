"""Run with: python -m unittest discover signals"""
import datetime
import json
import unittest

from collect import get_repository, get_trend, get_version, update

TODAY = datetime.date(2027, 3, 31)
NOW = "2027-03-31T04:00:00Z"


def answer(stars, **more):
    return {"databaseId": 7, "stargazerCount": stars, "isArchived": False, "defaultBranchRef": None, "latestRelease": None, "manifest": None} | more


class CollectTest(unittest.TestCase):
    def test_trend_needs_a_day_about_a_month_ago(self):
        now = {"2027-03-31": 20}
        self.assertIsNone(get_trend(now, TODAY))
        self.assertIsNone(get_trend(now | {"2027-03-20": 5}, TODAY))
        self.assertIsNone(get_trend(now | {"2027-01-01": 5}, TODAY))
        self.assertEqual(get_trend(now | {"2027-03-01": 25}, TODAY), -5)

    def test_trend_uses_the_closest_day_after_a_gap(self):
        self.assertEqual(get_trend({"2027-02-24": 1, "2027-02-26": 4, "2027-03-31": 20}, TODAY), 16)

    def test_unknown_values_are_left_out(self):
        result = update({("Owner", "Repo"): answer(3), ("Gone", "Repo"): None}, {}, TODAY, "now")
        self.assertEqual(result, {"updated": "now", "repositories": {"github.com/owner/repo": {"stars": 3, "archived": False}}})

    def test_dates(self):
        def get_branch(date):
            return {"target": {"committedDate": date}}
        answers = {
            ("a", "b"): answer(0, defaultBranchRef=get_branch("2027-03-01T00:00:00Z"), latestRelease={"publishedAt": "2027-02-01T00:00:00Z"}),
            ("a", "future"): answer(0, defaultBranchRef=get_branch("2030-01-01T00:00:00Z")),
        }
        result = update(answers, {}, TODAY, NOW)
        self.assertEqual(result["repositories"]["github.com/a/b"], {
            "stars": 0, "archived": False, "changed": "2027-03-01T00:00:00Z", "release": {"date": "2027-02-01T00:00:00Z"}})
        self.assertEqual(result["repositories"]["github.com/a/future"], {"stars": 0, "archived": False})

    def test_version(self):
        result = update({("a", "b"): answer(0, manifest={"text": '{"version": "1.2.0"}'})}, {}, TODAY, "now")
        self.assertEqual(result["repositories"]["github.com/a/b"], {"stars": 0, "archived": False, "version": "1.2.0"})
        self.assertEqual(get_version({"text": '\ufeff{"version": "2"}'}), "2")
        for unusable in (None, {}, {"text": None}, {"text": "{"}, {"text": "[]"}, {"text": "{}"}, {"text": '{"version": 2}'}, {"text": '{"version": ""}'}):
            self.assertIsNone(get_version(unusable))

    def test_only_version_numbers_are_taken(self):
        for version in ("1", "1.10.5", "2026.12.20", "2.0.0-beta.1", "1.0-rc2"):
            self.assertEqual(get_version({"text": json.dumps({"version": version})}), version)
        for text in ("Visit example.com", "1.0 see example.com", "1.0-free", "1.0\n", "1.2.3.4.5", "<b>1</b>", "\u0661.0"):
            self.assertIsNone(get_version({"text": json.dumps({"version": text})}))

    def test_history_survives_a_rename(self):
        history = {"7": {"2027-03-01": 1}}
        result = update({("new", "name"): answer(9)}, history, TODAY, "now")
        self.assertEqual(result["repositories"]["github.com/new/name"]["trend"], 8)

    def test_repository_address(self):
        self.assertEqual(get_repository("https://github.com/a/b.git"), ("a", "b"))
        self.assertIsNone(get_repository("https://example.com/a/b"))


if __name__ == "__main__":
    unittest.main()
