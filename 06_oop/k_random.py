import random


print(random.random()) # 0.0 - 1.0 -> gibt float zurück

print(random.randint(1,10)) # gibt int zurück zwischen 1 und 10(inklusive)
print(random.uniform(1,10)) # gibt float zurück zwischen 1 und 10(inklusive)

food = ["Pizza","Burger","Kuskus","Humos","Schawerma","Salat"]

print(random.choice(food)) # Wählt einen element von der liste


random.shuffle(food) # Vermischt die Liste

print(food)