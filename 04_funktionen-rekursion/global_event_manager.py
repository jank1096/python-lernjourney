import re
from datetime import datetime
from zoneinfo import ZoneInfo

raw_meetings = [
"MEET: Projekt-Kickoff ; DATE: 2026-05-10 14:00 ; TZ: Europe/Berlin",
"NOTIZ: Kaffeepause ignorieren", # Ungültig
"MEET: Update-Call ; DATE: 2026-05-10 10:00 ; TZ: America/New_York",
"MEET: Tech-Check ; DATE: 2026-05-10 09:00 ; TZ: Asia/Tokyo"
]

pattern = r"MEET: (.+?) ; DATE: (.*?) ; TZ: (.*)"

geplante_events = []
regionen = set()

for i, line in enumerate(raw_meetings):
    match = re.search(pattern, line)

    if match:
        name, dt_str, tz_str = match.groups()

        lokal_zeit = datetime.strptime(dt_str,"%Y-%m-%d %H:%M")
        lokal_zeit = lokal_zeit.replace(tzinfo=ZoneInfo(tz_str))

        utc_zeit = lokal_zeit.astimezone(ZoneInfo("UTC"))

        geplante_events.append({
            "name": name,
            "lokal":lokal_zeit,
            "utc": utc_zeit,
            "tz": tz_str
        })

        regionen.add(tz_str.split("/")[0])

    else:
        print(f"Zeil {i} überspungen (Ungültige Format): {line}")

print("\n" + "="*70)
print("Geplante Events".upper())
print("="*70)

print("Anzahl gefundener Meetings: %d"% len(geplante_events))

print("Beteiligte Regionen: {}".format(regionen))

print("\n{:<20} | {:<25} | {:<15}".format("Name", "Lokalzeit(Zone)", "UTC-Zeit"))
print("-"*70)

for event in geplante_events:
    lokal_str = event["lokal"].strftime("%d.%m. %H:%M")
    zone_kurz = event["tz"].split("/")[-1]
    utc_str = event["utc"].strftime("%H:%M UTC")

    print(f"{event["name"]:<20} | {lokal_str} ({zone_kurz:<10}) | {utc_str}")
