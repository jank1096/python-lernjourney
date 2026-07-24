name = "Lina"
age = 18

print("Hallo, mein Name ist %s und ich bin %d Jahre alt." %(name,age))

PI = 3.141592
print("Pi : %f"%PI)
print("Pi auf zwei stellen: %.2f"%PI)

#print(f"Pi : {PI}")

print("%-10s | %5d" %("anonym",30))
print("%-10s | %5d" %("anonym",20))

daten={"stadt":"Koeln", "temp":22.5}
print("In %(stadt)s sind gerade %(temp).1f Grad." % daten)

zahl = 255

print("Hexadezimal : %x" % zahl)
print("Hexadezimal : %X" % zahl)
# 0xff

print("Wert: 0x%x" % 255)

print("Wert: %#x" % 255)
print("Wert: %#X" % 255) # FF

print("Farbe-Rot: %02x" % 10) # 0a

r,g,b = 255, 165, 0
print("Farbe: #%02X%02X%02X "%(r,g,b)) # FF A5 00

print("Octal: %o" % 255)

