import unittest

from wbr_openfootball import normalize_openfootball_payload


class OpenFootballNormalizationTests(unittest.TestCase):
    def test_converts_league_local_time_to_utc_with_dst(self):
        payload = {
            "name": "English Premier League 2026/27",
            "matches": [{
                "round": "Matchday 1",
                "date": "2026-08-21",
                "time": "20:00",
                "team1": "Arsenal FC",
                "team2": "Coventry City FC",
                "score": {"ht": [2, 0], "ft": [3, 0]},
            }],
        }
        rows, rejected = normalize_openfootball_payload(payload, "en.1", "2026-08-21")
        self.assertEqual(rejected, 0)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["kickoff_utc"], "2026-08-21T19:00:00+00:00")
        self.assertEqual(rows[0]["status"], "FINISHED")
        self.assertEqual(rows[0]["home_score"], 3)
        self.assertEqual(rows[0]["half_time_away"], 0)

    def test_honors_explicit_utc_offset(self):
        payload = {"matches": [{
            "date": "2026-06-13",
            "time": "21:00 UTC-7",
            "team1": "Australia",
            "team2": "Turkey",
            "score": {},
        }]}
        rows, rejected = normalize_openfootball_payload(payload, "en.1", "2026-06-13")
        self.assertEqual(rejected, 0)
        self.assertEqual(rows[0]["kickoff_utc"], "2026-06-14T04:00:00+00:00")
        self.assertEqual(rows[0]["status"], "UNKNOWN")

    def test_rejects_unknown_timezone_instead_of_guessing(self):
        payload = {"matches": [{
            "date": "2026-06-13",
            "time": "21:00",
            "team1": "Home",
            "team2": "Away",
        }]}
        rows, rejected = normalize_openfootball_payload(payload, "xx.1", "2026-06-13")
        self.assertEqual(rows, [])
        self.assertEqual(rejected, 1)

    def test_ignores_other_dates_and_rejects_missing_teams(self):
        payload = {"matches": [
            {"date": "2026-06-12", "time": "20:00", "team1": "A", "team2": "B"},
            {"date": "2026-06-13", "time": "20:00", "team1": "", "team2": "B"},
        ]}
        rows, rejected = normalize_openfootball_payload(payload, "en.1", "2026-06-13")
        self.assertEqual(rows, [])
        self.assertEqual(rejected, 1)


if __name__ == "__main__":
    unittest.main()
