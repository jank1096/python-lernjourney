import numpy as np

# Start-Daten: 3 Städte, 7 Tage (Temperaturen in °C)
temperatures = np.array([
[12, 15, 18, 14, 11, 9, 10], # Stadt A
[19, 22, 24, 21, 20, 17, 18], # Stadt B
[ 5, 8, 6, 12, 14, 11, 7] # Stadt C
])


# Slicing City B

slice_b = temperatures[1,:4]

print(slice_b)

# WochenendCheck

slice_weekend = temperatures[0:3,5:]

print(slice_weekend)


#Aggregationsfunktionen (Achsen nutzen)

mean_a = np.mean(temperatures[0]) 
print(f"City A: {mean_a}")


mean_b = np.mean(temperatures[1])
print(f"City B: {mean_b}")


mean_c = np.mean(temperatures[2])
print(f"City C: {mean_c}")

mean_all = np.mean(temperatures[:])
print(f"Overall: {mean_all}")

mean_axis= np.mean(temperatures, axis=1) #Whole Week from left to Right
print(f"Axis: {mean_axis}")


max_hot = np.max(temperatures, axis=0) # Checks Every Day from Top to Bottom
print(f"Max: {max_hot}")


# Boolean Mask

bool_mask = temperatures < 10
print(bool_mask)

print(f"Days under 10°: {temperatures[bool_mask]}")

# Manipulation - Copy Method
copy_c = temperatures[2].copy()
print(f"City C:{copy_c}")
copy_c += 5
print(f"City C + 5: {copy_c}")

print(f"Original: {temperatures[2]}")