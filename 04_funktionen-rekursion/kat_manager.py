import re

# Unsaubere Produktnamen und Metadaten
products = ["  t-shirt_RED_m  ", "HOODIE_blue_l", 
            "  socken_GREEN_s  ", "JACKE_black_xl"]

# Roh-Strings mit Preisen und Währungen
prices_raw = ["Preis: 19.99 EUR", "Price: 29.50 USD", 
              "Kosten:5.00 EUR", "Price: 89.00 EUR"]

cleaned_data = [
   (p.strip().lower(), float(re.search(r"\d+\.\d+", pr).group())) 
   for p , pr in zip(products, prices_raw)
]

for name, price in cleaned_data:
    base_name = name.split('_')[0]  # [t-shirt, RED, m]

    match base_name:
        case "t-shirt" | "hoodie":
            cat = "Oberteil"
        case "socken":
            cat = "Accessoires"
        case _:
            cat = "Sonstiges"
    
    print(f"Produkt: {name:15} | Kategorie: {cat:12} | Preis: {price:>5.2f}")

catalog = { name:price for name, price in cleaned_data}
# catalog = dict(cleaned_data)
# print(catalog)

print("\n---- Katalog Abfrage ----")

while True:
    query = input("Welches Produkt suchen Sie? (oder 'exit'): ").strip().lower()
    if query == "exit":
        break
    
    found = False
    for item, price in catalog.items():
        if query in item:
            print(f"Gefunden: {item} kostet {price}€")
            found = True

    if not found:
        print("Produkt leider nicht im Katalog!")
