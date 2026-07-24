
#import re,datetime,zoneinfo

import re
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

raw_meetings = [
    "MEET: Projekt-Kickoff ; DATE: 2026-05-10 14:00 ; TZ: Europe/Berlin",
    "NOTIZ: Kaffeepause ignorieren",
    "MEET: Update-Call ; DATE: 2026-05-10 10:00 ; TZ: America/New_York",
    "MEET: Tech-Check ; DATE: 2026-05-10 09:00 ; TZ: Asia/Tokyo"
]
# Regex Muster 

pattern = r"MEET: (.+?) ; DATE: (.*?) ; TZ: (.*)"

valid_count = 0
event_details = []
region_counts = {}

for index, line in enumerate(raw_meetings):
    #Regex Matching
    match = re.search(pattern, line)
  
    if match:
        valid_count += 1
        #Datenextraktion
        name = match.group(1)
        date_str = match.group(2)
        tz_str = match.group(3)
        # datetime + timezone
        # String → datetime
        local_dt = datetime.strptime(date_str, "%Y-%m-%d %H:%M")
       
        #Aware datetime (Zeitzone hinzufügen)
        local_dt = local_dt.replace(tzinfo=ZoneInfo(tz_str))
        #Umrechnung in UTC
        utc_dt = local_dt.astimezone(timezone.utc)
        # Region tracking (Europe / Asia / America)  postion 0
        region = tz_str.split("/")[0]
        #Region zählen
        region_counts[region] = region_counts.get(region, 0) + 1   #ja +1 ,nein 0
        
        event_details.append({
            "name": name,
            "local": local_dt,
            "utc": utc_dt,
            "region": region
        })
    #Ungültige Zeile
    else:
        print(f"Zeile {index+1} wird übersprungen: {line}")

print("\n" + "-" * 40)
#%: Für die Anzahl der gefundenen Meetings.
print("Anzahl Meetings: %d" % valid_count)
#.format(): Für eine Liste der beteiligten Zeitzonen
region_list = list(region_counts.keys())
print(region_counts)
print("Beteiligte Regionen: {}".format(region_list))
#f-Strings
print(f"\n{'EVENT':<20} | {'LOKALZEIT':<16} | {'UTC'}")
print("-" * 60)

for event in event_details:
    print(f"{event['name']:<20} | {event['local']:%d.%m %H:%M} | {event['utc']:%H:%M} UTC")