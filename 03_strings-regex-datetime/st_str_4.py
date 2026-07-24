import re

text = "Python ist super"

print(re.match(r"ist", text))

print(re.match(r"Py", text))


print(re.search(r"ist", text))


daten = "Apfel,Birne;Banana Kirsche"

liste = re.split(r"[,; ]+", daten)

print(liste)

text = "Meine nummer ist 123-4567"

geheim = re.sub(r"\d","X", text)

print(geheim)

email_pattern= r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

test_email = "jan.dus@bbq.de"

if re.match(email_pattern,test_email):
    print("Gültige Email!")
else:
    print("Kein Gültige Email!")

