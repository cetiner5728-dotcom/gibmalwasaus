"""OpenFootball public-domain fixture adapter for the Frankfurt WBR backend.

The upstream JSON contains league-local kickoff times (sometimes with an explicit
UTC offset). This adapter converts known league-local times to UTC and never
labels a naive local time as UTC.
"""
from __future__ import annotations

import json
import re
import urllib.error
import urllib.request
from datetime import date, datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

BASE_URL = "https://raw.githubusercontent.com/openfootball/football.json/master"
DEFAULT_LEAGUES = ("en.1", "en.2", "de.1", "es.1", "fr.1", "it.1", "nl.1", "pt.1")
LEAGUE_TIMEZONES = {
    "en.1": "Europe/London",
    "en.2": "Europe/London",
    "de.1": "Europe/Berlin",
    "es.1": "Europe/Madrid",
    "fr.1": "Europe/Paris",
    "it.1": "Europe/Rome",
    "nl.1": "Europe/Amsterdam",
    "pt.1": "Europe/Lisbon",
}
MAX_RESPONSE_BYTES = 2 * 1024 * 1024
TIME_RE = re.compile(
    r"^(?P<hour>\d{1,2}):(?P<minute>\d{2})"
    r"(?:\s+UTC(?P<sign>[+-])(?P<offset_hour>\d{1,2})(?::?(?P<offset_minute>\d{2}))?)?$",
    re.IGNORECASE,
)


def _score_pair(value):
    if isinstance(value, dict):
        value = value.get("ft")
    if isinstance(value, (list, tuple)) and len(value) >= 2:
        try:
            return int(value[0]), int(value[1])
        except (TypeError, ValueError):
            return None, None
    return None, None


def _parse_kickoff(match, league_code):
    match_date = str(match.get("date") or "").strip()
    if not match_date:
        return None, None, "missing_date"
    try:
        local_date = date.fromisoformat(match_date)
    except ValueError:
        return None, None, "invalid_date"

    raw_time = str(match.get("time") or "").strip()
    if not raw_time:
        return None, None, "missing_time"
    parsed = TIME_RE.fullmatch(raw_time)
    if not parsed:
        return None, None, "unsupported_time_format"

    local_time = time(int(parsed.group("hour")), int(parsed.group("minute")))
    naive = datetime.combine(local_date, local_time)
    if parsed.group("sign"):
        offset_minutes = int(parsed.group("offset_hour")) * 60 + int(parsed.group("offset_minute") or 0)
        if parsed.group("sign") == "-":
            offset_minutes *= -1
        aware = naive.replace(tzinfo=timezone(timedelta(minutes=offset_minutes)))
    else:
        zone_name = LEAGUE_TIMEZONES.get(league_code)
        if not zone_name:
            return None, naive.isoformat(timespec="minutes"), "timezone_not_configured"
        try:
            aware = naive.replace(tzinfo=ZoneInfo(zone_name))
        except ZoneInfoNotFoundError:
            return None, naive.isoformat(timespec="minutes"), "timezone_database_unavailable"

    return aware.astimezone(timezone.utc).isoformat(), naive.isoformat(timespec="minutes"), None


def normalize_openfootball_payload(payload, league_code, target_date):
    """Return WBR fixture records for one league and local calendar date."""
    if not isinstance(payload, dict) or not isinstance(payload.get("matches"), list):
        raise ValueError("Unexpected OpenFootball payload: matches array is missing")

    competition = str(payload.get("name") or league_code)
    normalized, rejected = [], 0
    for match in payload["matches"]:
        if not isinstance(match, dict) or str(match.get("date") or "") != str(target_date):
            continue
        home = str(match.get("team1") or "").strip()
        away = str(match.get("team2") or "").strip()
        if not home or not away:
            rejected += 1
            continue

        kickoff_utc, kickoff_local, kickoff_error = _parse_kickoff(match, league_code)
        if kickoff_utc is None:
            # Do not publish a guessed UTC kickoff. Keep a reportable rejection.
            rejected += 1
            continue

        score = match.get("score")
        home_score, away_score = _score_pair(score)
        half_home = half_away = None
        if isinstance(score, dict):
            half_home, half_away = _score_pair(score.get("ht"))

        native_id = "|".join((league_code, str(target_date), home.casefold(), away.casefold()))
        normalized.append({
            "provider": "OpenFootball",
            "source": "OpenFootball",
            "sport": "football",
            "source_match_id": native_id,
            "provider_match_id": native_id,
            "provider_match_key": "OpenFootball:" + native_id,
            "kickoff_utc": kickoff_utc,
            "kickoff_local": kickoff_local,
            "home_team_original": home,
            "away_team_original": away,
            "competition_name": competition,
            "competition_id": league_code,
            "round": match.get("round"),
            "status": "FINISHED" if home_score is not None and away_score is not None else "UNKNOWN",
            "home_score": home_score,
            "away_score": away_score,
            "half_time_home": half_home,
            "half_time_away": half_away,
            "source_dataset": "openfootball/football.json",
            "raw_provider_fields": match,
            "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
        })
    return normalized, rejected


def fetch_openfootball_day(target_date, season="2026-27", league_codes=None):
    """Fetch a bounded set of current-season league files; no API key required."""
    date.fromisoformat(str(target_date))
    season = str(season).strip()
    if not re.fullmatch(r"\d{4}-\d{2}", season):
        raise ValueError("season must use YYYY-YY format")

    codes = tuple(league_codes or DEFAULT_LEAGUES)
    if not codes or len(codes) > 12:
        raise ValueError("league_codes must contain 1 to 12 league codes")
    batches, reports = [], []
    headers = {"Accept": "application/json", "User-Agent": "WorldBettingRadar/1.0"}

    for code in codes:
        if not re.fullmatch(r"[a-z]{2}\.\d+", str(code)):
            reports.append({"provider": "OpenFootball", "league": str(code), "status": "INVALID_LEAGUE_CODE"})
            continue
        url = f"{BASE_URL}/{season}/{code}.json"
        try:
            request = urllib.request.Request(url, headers=headers, method="GET")
            with urllib.request.urlopen(request, timeout=15) as response:
                raw = response.read(MAX_RESPONSE_BYTES + 1)
            if len(raw) > MAX_RESPONSE_BYTES:
                raise ValueError("OpenFootball response exceeds 2 MiB safety limit")
            payload = json.loads(raw.decode("utf-8"))
            rows, rejected = normalize_openfootball_payload(payload, code, target_date)
            batches.append({"provider": "OpenFootball:" + code, "matches": rows})
            reports.append({
                "provider": "OpenFootball",
                "league": code,
                "competition": payload.get("name") if isinstance(payload, dict) else code,
                "status": "OK" if rows else "EMPTY",
                "fixtures": len(rows),
                "rejected": rejected,
                "query_date": str(target_date),
                "season": season,
                "note": "Public-domain season fixture/results dataset; repository snapshots may refresh daily, but upstream freshness is not guaranteed. Not a live-score or odds feed.",
            })
        except urllib.error.HTTPError as exc:
            reports.append({"provider": "OpenFootball", "league": code, "status": "HTTP_ERROR", "http_status": exc.code})
        except Exception as exc:
            reports.append({"provider": "OpenFootball", "league": code, "status": "ERROR", "message": str(exc)[:180]})

    return batches, reports
