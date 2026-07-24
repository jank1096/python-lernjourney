def plane_event(event_name, *args, **kwargs):
# 1.
    print(f"EVENT: {event_name.upper()}")
    print("=" * 30)

# 2.
    print("Gästeliste:")
    if args:
        for gast in args:
            print(f"- {gast}")
    else:
        print("- Keine Gäste auf der Liste.")
    
    print("=" * 30)

# 3.
    print("Details:")
    for schluessel, wert in kwargs.items():
        print(f"{schluessel.capitalize()}: {wert}")

plane_event("Geburtstag", "Alice", "Bob", "Charlie", 
            Ort="Garten", Musik="DJ", Kuchen=True)