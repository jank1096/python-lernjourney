file = open("readme.txt","w") #r - read  / w- write / + read and write
file.write("Hello, World!")
file.close()


file = open("readme.txt","r")
content = file.read() # Reads the entire file
#line = file.readline() # Reads one line
#lines = file.readLines() # Reads all lines into a list
file.close()
print(content)


import os
if os.path.exists("readme.txt"):
    print("File exists!")
else:
    print("File not found!")

#os.remove("readme.txt")


with open("readme.txt","r", encoding="utf-8") as f:
    for zeile in f:
        print(zeile.strip())


# JSON
    # {
    #     "name":"anonym",
    #     "age":30,
    #     "have_kids":true
    # }

py_dict = {
    'name':'anonym',
    'age':30,
    'have_kids':True
}

import json

with open("config.json","w", encoding="utf-8") as file:
    json.dump(py_dict,file, indent=4)

with open("config.json","r") as file:
    content = json.load(file)
    print(content)


# CSV

import csv

with open("mycsv.csv","r",) as file:
    content = csv.reader(file,delimiter=";")
    for line in content:
        print(line)

with open("mycsv.csv","r") as file:
    content = csv.DictReader(file, delimiter=";")
    for line in content:
        print(line)


data = [["name","age"],["anonym",30],["Ali",40]]

with open("persons.csv","w") as file:
    writer = csv.writer(file)
    writer.writerows(data)

with open("p.csv","w", newline="") as file:
    writer = csv.writer(file, delimiter=";")
    writer.writerows(data)

data = [
    {"Name":"Anna","Age":26},
    {"Name":"Jan","Age":30}
]

with open("person.csv","w",newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file,fieldnames=["Name","Age"],delimiter=";")
    writer.writeheader()
    writer.writerows(data)

# XML 
import xml.etree.ElementTree as ET

tree = ET.parse("person.xml")
root = tree.getroot()

for element in root:
    print(element.tag, element.attrib)
    for kind in element:
        print(f"{kind.tag}: {kind.text}")


# Schreiben
root = ET.Element("personen")

person = ET.SubElement(root,"person")

ET.SubElement(person, "name").text = "Anna"
ET.SubElement(person, "age").text = "25"

tree = ET.ElementTree(root)
tree.write("new.xml", encoding="utf-8", xml_declaration=True)