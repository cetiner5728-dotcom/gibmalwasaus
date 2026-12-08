"""Keyless non-fixture intelligence connectors for WBR.
These datasets are stored separately from canonical match fixtures.
"""
import json
import urllib.request
import urllib.parse
import xml.etree.ElementTree as ET
from datetime import datetime, timezone

UA = "WorldBettingRadar/1.0"

def _get_json(url, timeout=30):
    req = urllib.request.Request(url, headers={"Accept":"application/json", "User-Agent":UA})
    with urllib.request.urlopen(req, timeout=timeout) as response:
        raw = response.read(12 * 1024 * 1024 + 1)
        if len(raw) > 12 * 1024 * 1024:
            raise ValueError("Provider response exceeds 12 MiB safety limit")
        return json.loads(raw.decode("utf-8")), dict(response.headers)

def _get_text(url, timeout=20):
    req = urllib.request.Request(url, headers={"Accept":"application/rss+xml, application/xml, text/xml", "User-Agent":UA})
    with urllib.request.urlopen(req, timeout=timeout) as response:
        raw = response.read(2 * 1024 * 1024 + 1)
        if len(raw) > 2 * 1024 * 1024:
            raise ValueError("RSS response exceeds 2 MiB safety limit")
        return raw.decode("utf-8", "replace"), dict(response.headers)

def fetch_sleeper():
    result = {"provider":"Sleeper", "retrieved_at_utc":datetime.now(timezone.utc).isoformat(), "sports":{}}
    reports = []
    for sport in ("nba", "nfl"):
        try:
            players, headers = _get_json("https://api.sleeper.app/v1/players/" + sport, timeout=45)
            if not isinstance(players, dict):
                raise ValueError("Unexpected player database response")
            result["sports"][sport] = {"players":players, "count":len(players)}
            reports.append({"sport":sport,"status":"OK","players":len(players)})
        except Exception as exc:
            reports.append({"sport":sport,"status":"ERROR","message":str(exc)[:180]})
    result["reports"] = reports
    result["status"] = "OK" if all(x["status"]=="OK" for x in reports) else ("PARTIAL" if any(x["status"]=="OK" for x in reports) else "ERROR")
    return result

def fetch_opendota():
    result = {"provider":"OpenDota", "retrieved_at_utc":datetime.now(timezone.utc).isoformat()}
    reports = []
    endpoints = {"pro_players":"https://api.opendota.com/api/proPlayers",
                 "heroes":"https://api.opendota.com/api/heroes",
                 "leagues":"https://api.opendota.com/api/leagues",
                 "live_matches":"https://api.opendota.com/api/live"}
    for key, url in endpoints.items():
        try:
            payload, _ = _get_json(url)
            if not isinstance(payload, list):
                raise ValueError("Unexpected list response")
            result[key] = payload
            reports.append({"dataset":key,"status":"OK","count":len(payload)})
        except Exception as exc:
            reports.append({"dataset":key,"status":"ERROR","message":str(exc)[:180]})
    result["reports"] = reports
    result["status"] = "OK" if all(x["status"]=="OK" for x in reports) else ("PARTIAL" if any(x["status"]=="OK" for x in reports) else "ERROR")
    return result

def fetch_stadium_weather(latitude, longitude, kickoff, timezone_name="auto"):
    lat, lon = float(latitude), float(longitude)
    if not (-90 <= lat <= 90 and -180 <= lon <= 180):
        raise ValueError("Invalid venue coordinates")
    # Forecast and archive use the same hourly fields. No venue is inferred.
    query = urllib.parse.urlencode({
        "latitude":lat, "longitude":lon, "hourly":"temperature_2m,apparent_temperature,relative_humidity_2m,precipitation,rain,snowfall,wind_speed_10m,wind_gusts_10m,weather_code",
        "start_date":str(kickoff)[:10], "end_date":str(kickoff)[:10], "timezone":timezone_name
    })
    payload, headers = _get_json("https://api.open-meteo.com/v1/forecast?" + query)
    return {"provider":"Open-Meteo","status":"OK","retrieved_at_utc":datetime.now(timezone.utc).isoformat(),
            "coordinates":{"latitude":lat,"longitude":lon},"kickoff":kickoff,"data":payload}

def fetch_transfermarkt_news(country="at", limit=30):
    country = str(country).lower()
    if country not in ("at","de"):
        raise ValueError("country must be at or de")
    limit = min(max(int(limit), 1), 50)
    domain = "www.transfermarkt.at" if country == "at" else "www.transfermarkt.de"
    url = "https://" + domain + "/rss/news"
    xml_text, headers = _get_text(url)
    root = ET.fromstring(xml_text)
    items = []
    for node in root.findall(".//item")[:limit]:
        def val(tag):
            el = node.find(tag)
            return (el.text or "").strip() if el is not None else None
        items.append({"title":val("title"),"link":val("link"),"published_at":val("pubDate"),
                      "description":val("description"),"guid":val("guid"),"source":"Transfermarkt RSS","country":country})
    return {"provider":"Transfermarkt RSS","status":"OK" if items else "EMPTY",
            "retrieved_at_utc":datetime.now(timezone.utc).isoformat(),"country":country,"count":len(items),"items":items}
