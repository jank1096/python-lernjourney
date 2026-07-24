
#Function 

def plane_event(event_name, *args, **kwargs):
    print("-"*30)
    # Eventname groß 
    print("EVENT:", event_name.upper())
    
    # Gäste auflisten
    print("-"*30)
    print("\nGäste:")
    for i, gast in enumerate(args, start=1):
        print(f"{i}. {gast}")
    
    
    # Zusatz-Details 
    print("-"*30)
    print("\nZusatz Details:")
    for key, value in kwargs.items():
        print(f"{key}: {value}")


# Test
plane_event("Geburtstag", "Alice", "Bob", "Charlie", Ort="Garten", Musik="DJ", Kuchen=True)






