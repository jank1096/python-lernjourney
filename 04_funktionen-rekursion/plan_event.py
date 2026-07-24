

# 14.04.2026
# Sagar Jalili

def plane_event(event_name, *args, **kwargs):
    # Eventname groß schreiben
    print(event_name.upper())
    
    # Gäste auflisten
    
    for gast in args:
        print(gast)
    
    # Details ausgeben
    print("Details:")
    for key, value in kwargs.items():
        print(f"{key}: {value}")

# Test
plane_event("Geburtstag", "Alice", "Bob", "Charlie", 
            Ort="Büro", Zeit="18:00", Catering=True)