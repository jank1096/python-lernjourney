from datetime import datetime
from zoneinfo import ZoneInfo

# aware datetime für Berlin
termin_berlin = datetime(2026, 12, 24, 10, 0, tzinfo=ZoneInfo("Europe/Berlin"))

# Umrechnen in Tokyozeit 
termin_tokyo = termin_berlin.astimezone(ZoneInfo("Asia/Tokyo"))

# Fstring wie spät es bei ihm ist, wenn ich anrufe
print(f"Wenn du am 24. Dezember um {termin_berlin.strftime('%H:%M')} Uhr anrufst, "
      f"ist es in Tokyo bereits {termin_tokyo.strftime('%H:%M')} Uhr.")