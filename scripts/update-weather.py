#!/usr/bin/env python3
"""산티아고 순례길 주요 6개 거점의 오늘 날씨를 data/weather.json 으로 갱신한다.

사용법:
    python3 scripts/update-weather.py            # 오늘(한국 날짜) 기준
    python3 scripts/update-weather.py 2026-12-22 # 특정 날짜

`weather` 명령(Apple Weather)을 호출한다. 한 곳이 실패해도 나머지는 갱신하고,
실패한 곳은 이전에 저장된 값을 유지한다(초기 생성 시에는 places에 빠짐).
모든 곳이 성공하면 종료코드 0, 하나라도 실패하면 1.
"""
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "weather.json"

PLACES = [
    {
        "id": "sjpdp",
        "name_ko": "생장 피에드포르",
        "name_local": "Saint-Jean-Pied-de-Port",
        "country": "프랑스",
        "region": "피레네~나바라",
        "stage": 1,
        "lat": 43.1631,
        "lon": -1.2372,
        "map_query": "Saint-Jean-Pied-de-Port, France",
    },
    {
        "id": "pamplona",
        "name_ko": "팜플로나",
        "name_local": "Pamplona",
        "country": "스페인",
        "region": "피레네~나바라",
        "stage": 1,
        "lat": 42.8125,
        "lon": -1.6458,
        "map_query": "Pamplona, Spain",
    },
    {
        "id": "logrono",
        "name_ko": "로그로뇨",
        "name_local": "Logroño",
        "country": "스페인",
        "region": "라리오하",
        "stage": 2,
        "lat": 42.4627,
        "lon": -2.4449,
        "map_query": "Logroño, Spain",
    },
    {
        "id": "burgos",
        "name_ko": "부르고스",
        "name_local": "Burgos",
        "country": "스페인",
        "region": "메세타",
        "stage": 3,
        "lat": 42.3439,
        "lon": -3.6969,
        "map_query": "Burgos, Spain",
    },
    {
        "id": "leon",
        "name_ko": "레온",
        "name_local": "León",
        "country": "스페인",
        "region": "레온~엘비에르소",
        "stage": 4,
        "lat": 42.5987,
        "lon": -5.5671,
        "map_query": "León, Spain",
    },
    {
        "id": "santiago",
        "name_ko": "산티아고 데 콤포스텔라",
        "name_local": "Santiago de Compostela",
        "country": "스페인",
        "region": "갈리시아",
        "stage": 5,
        "lat": 42.8782,
        "lon": -8.5448,
        "map_query": "Santiago de Compostela, Spain",
    },
]

CONDITION_KO = {
    "Clear": "맑음",
    "Mostly Clear": "대체로 맑음",
    "Partly Cloudy": "구름 조금",
    "Mostly Cloudy": "대체로 흐림",
    "Cloudy": "흐림",
    "Drizzle": "이슬비",
    "Rain": "비",
    "Heavy Rain": "강한 비",
    "Showers": "소나기",
    "Scattered Showers": "산발적 소나기",
    "Thunderstorms": "뇌우",
    "Scattered Thunderstorms": "산발적 뇌우",
    "Isolated Thunderstorms": "국지성 뇌우",
    "Snow": "눈",
    "Heavy Snow": "강한 눈",
    "Light Snow": "약한 눈",
    "Sleet": "진눈깨비",
    "Freezing Rain": "어는 비",
    "Blizzard": "눈보라",
    "Foggy": "안개",
    "Haze": "연무",
    "Windy": "바람 강함",
    "Breezy": "바람 약간 강함",
    "Hot": "더움",
    "Cold": "추움",
}

ICON = {
    "Clear": "☀️",
    "Mostly Clear": "🌤️",
    "Partly Cloudy": "⛅",
    "Mostly Cloudy": "🌥️",
    "Cloudy": "☁️",
    "Drizzle": "🌦️",
    "Rain": "🌧️",
    "Heavy Rain": "🌧️",
    "Showers": "🌦️",
    "Scattered Showers": "🌦️",
    "Thunderstorms": "⛈️",
    "Scattered Thunderstorms": "⛈️",
    "Isolated Thunderstorms": "⛈️",
    "Snow": "❄️",
    "Heavy Snow": "🌨️",
    "Light Snow": "❄️",
    "Sleet": "🌨️",
    "Freezing Rain": "🧊",
    "Blizzard": "❄️",
    "Foggy": "🌫️",
    "Haze": "🌫️",
    "Windy": "🌬️",
    "Breezy": "🌬️",
    "Hot": "🌡️",
    "Cold": "🥶",
}

WEEKDAY_KO = {"Mon": "월", "Tue": "화", "Wed": "수", "Thu": "목", "Fri": "금", "Sat": "토", "Sun": "일"}

WIND_DIR_KO = {
    "N": "북",
    "NNE": "북북동",
    "NE": "북동",
    "ENE": "동북동",
    "E": "동",
    "ESE": "동남동",
    "SE": "남동",
    "SSE": "남남동",
    "S": "남",
    "SSW": "남남서",
    "SW": "남서",
    "WSW": "서남서",
    "W": "서",
    "WNW": "서북서",
    "NW": "북서",
    "NNW": "북북서",
}

ALERT_KO = {
    "Yellow Warning for Wind": "강풍 주의보(옐로)",
    "Yellow Warning for Thunderstorm": "뇌우 주의보(옐로)",
    "Yellow Warning for Rain-Flood": "호우·홍수 주의보(옐로)",
    "Yellow Warning for Snow or Ice": "눈·결빙 주의보(옐로)",
    "Yellow Warning for Avalanche": "눈사태 주의보(옐로)",
    "Orange Warning for Wind": "강풍 경보(오렌지)",
    "Orange Warning for Rain-Flood": "호우·홍수 경보(오렌지)",
    "Orange Warning for Snow or Ice": "눈·결빙 경보(오렌지)",
    "Red Warning for Wind": "강풍 심각 경보(레드)",
}


def cond_ko(c: str | None) -> str:
    if not c:
        return "-"
    return CONDITION_KO.get(c, c)


def cond_icon(c: str | None) -> str:
    if not c:
        return "🌡️"
    return ICON.get(c, "🌡️")


def alert_ko(name: str) -> str:
    if name in ALERT_KO:
        return ALERT_KO[name]
    return name


def compact_day(d: dict) -> dict:
    return {
        "date": d.get("date"),
        "weekday": d.get("weekday"),
        "weekday_ko": WEEKDAY_KO.get(d.get("weekday", ""), ""),
        "condition": d.get("condition"),
        "condition_ko": cond_ko(d.get("condition")),
        "icon": cond_icon(d.get("condition")),
        "high_c": d.get("high_c"),
        "low_c": d.get("low_c"),
        "precipitation_chance": d.get("precipitation_chance"),
        "sunrise": d.get("sunrise"),
        "sunset": d.get("sunset"),
    }


def fetch_weather(place: dict, day: str) -> dict:
    query = f"{place['lat']}, {place['lon']}"
    proc = subprocess.run(
        ["weather", query, "--date", day],
        capture_output=True,
        text=True,
        timeout=45,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"weather exited {proc.returncode}: {proc.stderr.strip()[:300]}")
    payload = json.loads(proc.stdout)
    if not payload.get("ok") or "data" not in payload:
        raise RuntimeError(f"weather returned not ok: {str(payload)[:300]}")
    return payload["data"]


def build_place(place: dict, data: dict) -> dict:
    now = data.get("now", {})
    days = data.get("days", [])
    today = days[0] if days else {}
    alerts = []
    for a in data.get("alerts", []) or []:
        alerts.append(
            {
                "name": a.get("name"),
                "name_ko": alert_ko(a.get("name", "")),
                "severity": a.get("severity"),
                "source": a.get("source"),
                "start": a.get("start"),
                "expires": a.get("expires"),
                "details_url": a.get("details_url"),
            }
        )
    return {
        "id": place["id"],
        "name_ko": place["name_ko"],
        "name_local": place["name_local"],
        "country": place["country"],
        "region": place["region"],
        "stage": place["stage"],
        "lat": place["lat"],
        "lon": place["lon"],
        "time_zone": data.get("time_zone"),
        "place_resolved": data.get("place"),
        "observed_local": now.get("time"),
        "condition": now.get("condition"),
        "condition_ko": cond_ko(now.get("condition")),
        "icon": cond_icon(now.get("condition")),
        "temperature_c": now.get("temperature_c"),
        "feels_like_c": now.get("feels_like_c"),
        "high_c": today.get("high_c"),
        "low_c": today.get("low_c"),
        "precipitation_chance": today.get("precipitation_chance"),
        "wind_kmh": now.get("wind_kmh"),
        "wind_direction": now.get("wind_direction"),
        "wind_direction_ko": WIND_DIR_KO.get(now.get("wind_direction", ""), now.get("wind_direction") or ""),
        "humidity": now.get("humidity"),
        "uv_index": now.get("uv_index"),
        "sunrise": today.get("sunrise"),
        "sunset": today.get("sunset"),
        "alerts_available": data.get("alerts_available"),
        "alerts": alerts,
        "days": [compact_day(d) for d in days[:7]],
        "map_url": "https://www.google.com/maps/search/?api=1&query=" + place["map_query"].replace(" ", "+").replace(",", "%2C"),
    }


def main() -> int:
    day = sys.argv[1] if len(sys.argv) > 1 else datetime.now(ZoneInfo("Asia/Seoul")).strftime("%Y-%m-%d")
    prev = {}
    if OUT.exists():
        try:
            old = json.loads(OUT.read_text(encoding="utf-8"))
            prev = {p.get("id"): p for p in old.get("places", [])}
        except Exception:
            prev = {}

    places, failures = [], []
    attribution_html = None
    attribution_url = None
    attribution_text = None
    observed_local = None

    for place in PLACES:
        try:
            data = fetch_weather(place, day)
            built = build_place(place, data)
            places.append(built)
            if attribution_html is None:
                raw = data.get("attribution", "")
                attribution_text = raw
                import re

                m = re.match(r"\[(.*?)\]\((.*?)\)", raw)
                if m:
                    attribution_text, attribution_url = m.group(1), m.group(2)
                    attribution_html = (
                        f'<a href="{attribution_url}" target="_blank" rel="noopener noreferrer">{attribution_text}</a>'
                    )
                else:
                    attribution_html = raw
            if observed_local is None:
                observed_local = data.get("now", {}).get("time")
            print(f"ok   {place['id']}: {built['condition_ko']} {built['temperature_c']}°C")
        except Exception as e:  # noqa: BLE001
            failures.append(place["id"])
            print(f"FAIL {place['id']}: {e}", file=sys.stderr)
            if place["id"] in prev:
                places.append(prev[place["id"]])
                print(f"     kept previous data for {place['id']}", file=sys.stderr)

    now_kst = datetime.now(ZoneInfo("Asia/Seoul"))
    payload = {
        "schema_version": 1,
        "date": day,
        "updated_at_kst": now_kst.isoformat(timespec="seconds"),
        "observed_local": observed_local,
        "source": "Apple Weather",
        "attribution_text": attribution_text,
        "attribution_url": attribution_url,
        "attribution_html": attribution_html,
        "unit": {"temperature": "°C", "wind": "km/h", "precipitation_chance": "%"},
        "note": "출처: Apple Weather. 현지 기준 시각은 places[].observed_local. 날씨는 수시로 바뀌므로 출발 전 공식 예보로 다시 확인하세요.",
        "places": places,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    tmp = OUT.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(OUT)
    print(f"wrote {OUT} ({len(places)} places, failures={failures})")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
