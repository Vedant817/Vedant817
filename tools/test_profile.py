import profile as route
import unittest
from datetime import datetime, timedelta
from unittest.mock import patch
from xml.etree import ElementTree


class RouteTests(unittest.TestCase):
    def test_calendar(self):
        date = datetime(2026, 12, 31, 19, tzinfo=route.UTC)
        self.assertTrue(route.world(date)["festival"])
        self.assertEqual(route.world(date)["phase"], "night")
        self.assertEqual(route.world(date.replace(month=7, day=4))["season"], "monsoon")
        for hour, phase in [(6, "dawn"), (9, "day"), (17, "dusk"), (20, "night")]:
            self.assertEqual(
                route.world(date.replace(hour=hour, tzinfo=route.IST))["phase"], phase
            )
        visitors = [route.world(date + timedelta(days=i))["friend"] for i in range(17)]
        self.assertEqual(visitors.count("nova"), 1)
        self.assertEqual(len(set(visitors)), 4)

    def test_calendar_rollover_and_level(self):
        now = datetime(2026, 1, 1, 1, tzinfo=route.IST)
        days = [
            {
                "date": str((now.astimezone(route.UTC) - timedelta(days=i)).date()),
                "contributionCount": i,
            }
            for i in range(56)
        ]
        user = {
            "owned": {
                "nodes": [{"stargazerCount": 4}],
                "pageInfo": {"hasNextPage": False},
            },
            "contributions": {"repositoryContributions": {"totalCount": 7}},
            "repositories": {
                "nodes": [{"name": "project", "isArchived": False, "pushedAt": "today"}]
            },
            "contributionsCollection": {
                "contributionCalendar": {"weeks": [{"contributionDays": days}]}
            },
        }
        for y in range(2015, 2026):
            user[f"y{y}"] = {
                "totalCommitContributions": 3,
                "totalPullRequestContributions": 1,
                "totalIssueContributions": 2,
                "contributionCalendar": {"totalContributions": 250 if y == 2025 else 0},
            }
        result = {
            "user": user,
            "merged": {"issueCount": 0, "nodes": []},
            "active": {"nodes": []},
        }
        with patch.object(route, "graphql", return_value=result):
            data = route.activity(now)
            self.assertEqual(
                data["trainer"],
                {"Commit": 33, "PullRequest": 11, "Issue": 22, "repos": 7, "stars": 4},
            )
            ElementTree.fromstring(route.trainer_card(data))
            self.assertEqual((data["level"], data["remaining"]), (2, 250))
            self.assertEqual(data["weeks"][-1], 21)
            self.assertEqual(sum(data["weeks"]), sum(range(56)))
            self.assertIsNone(data["quest"])
            result["active"]["nodes"] = [{"repository": {"isPrivate": True}}]
            self.assertIsNone(route.activity(now)["quest"])
            days.pop()
            with self.assertRaises(KeyError):
                route.activity(now)

    def test_static_artifacts(self):
        for month in (1, 4, 7, 10):
            state = route.world(datetime(2026, month, 25, 22, tzinfo=route.IST))
            art = route.banner(state)
            ElementTree.fromstring(art)
            self.assertIn("prefers-reduced-motion", art)
            self.assertNotIn("https:", art)
        for compact in (True, False):
            card = route.report(
                {
                    "weeks": [0] * 8,
                    "xp": 0,
                    "remaining": 250,
                    "level": 1,
                    "merged": 0,
                    "trainer": {
                        "Commit": 1234,
                        "PullRequest": 100,
                        "Issue": 50,
                        "repos": 8,
                        "stars": 3,
                    },
                },
                compact,
            )
            ElementTree.fromstring(card)
            self.assertNotIn("hover", card)
            self.assertIn("1,234", card)
            self.assertEqual(card.count("TRAINER 0817"), 1)
            self.assertNotIn(" IST", card)
            self.assertIn("XP earned", card)
            for old_label in ("Weekly XP", "Last 7 days", "1 yr"):
                self.assertNotIn(old_label, card)
