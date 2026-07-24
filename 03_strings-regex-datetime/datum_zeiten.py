from datetime import datetime , time, date, timedelta, timezone

now = datetime.now()

print(now)

print(now.year)

print(now.month)

print(now.isoformat())

print(now.strftime("%d.%m.%Y %H:%M"))

print(now.strftime("%A, %d. %B %Y"))

datum_text = "24.10.2025"

datum_obj = datetime.strptime(datum_text, "%d.%m.%Y")

print(datum_obj.year)

today = date.today()
print(today)

print(now.date())

uhr =now.time()
print(uhr)

tea_time = time(12,30,30) 
print(tea_time.isoformat())

tea_date = date(2026, 4,10)
print(tea_date.isoformat())

tea_dt = datetime(2026,4,10,12,30,30)
print(tea_dt.isoformat())

zusammen_dt = datetime.combine(today,uhr)
print(zusammen_dt)

# timedelta
heute = datetime.now()
morgen = heute + timedelta(days=1)
print(morgen)
letzte_woche = heute - timedelta(weeks=1)
print(letzte_woche)

bis_weihnachten = datetime(2026,12,24) -heute
print(f"{bis_weihnachten.days} Tage")

utc_zeit = datetime.now(timezone.utc)
print(utc_zeit)

#. Python 3.9 IANA-TZ DB

from zoneinfo import ZoneInfo

berlin_jetzt = datetime.now(ZoneInfo("Europe/Berlin"))
print(f"Berlin: {berlin_jetzt}")

la_jetzt = datetime.now(ZoneInfo("America/Los_Angeles"))
print(f"LA: {la_jetzt}")


termin_koeln = datetime(2026, 4, 20,15,0, tzinfo=ZoneInfo("Europe/Berlin"))

#print(termin_koeln)
termin_ny = termin_koeln.astimezone(ZoneInfo("America/New_York"))

print(f"Meeting Köln: {termin_koeln.strftime('%H:%M')}")
print(f"Meeting NY:   {termin_ny.strftime('%H:%M')}")

utc_jetzt = datetime.now(timezone.utc)

# Stell dir vor , du hast einen Freund in Tokyo (Asia/Tokyo)
# Du möchtest ihn am 24. Dezember 2026 um 10:00 Uhr morgens diner Zeit anufen.
# 1. Erstelle ein aware datetime-Objekt für deine Zeit(Berlin)
# 2. Rechne es in die Zeit von Tokyo um
# 3. Gib mit einem f-String aus, wie spät es bei ihm ist, wenn du anrufst.