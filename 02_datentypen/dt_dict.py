d = {}
d2 = dict()

person_alex = {
    "name" : "Alex",
    "age" : 30,
    "isMarried": True,
    "Kids": ["Max", "Lina"]
}


print(person_alex["name"])

print(person_alex.get("age"))
print(person_alex["age"])

print(person_alex.keys())
print(type(person_alex.values()))
print(person_alex.values())

print(person_alex.items())

for key in person_alex:
    print(key, ":", person_alex[key])

for key_value in person_alex.items():
    print(key_value[0], key_value[1])

person_alex["job"] = "Manager"
person_alex.update({"weight":85})

person_alex.update({"weight":82, "city":"cologne"})

person_alex.pop("job")
person_alex.popitem()

#person_alex.clear()

del person_alex["isMarried"]
person_alex["age"] = 32

if "job" in person_alex.keys():
    print(person_alex["job"])
else:
    print("Key not found!")

p_alex = person_alex.copy()

print(person_alex)

mitarbeiter = {
    "0": {
    "name" : "Alex",
    "age" : 30,
    "isMarried": True,
    "Kids": ["Max", "Lina"]
},
"1": {
    "name" : "Mary",
    "age" : 35,
    "isMarried": True,
    "job": "SW Developer",
    "Kids": ["Robin", "Alena"]
}
}

mitarbeiter_1 = {
     "data":[{
    "name" : "Alex",
    "age" : 30,
    "isMarried": True,
    "Kids": ["Max", "Lina"]
},
 {
    "name" : "Mary",
    "age" : 35,
    "isMarried": True,
    "Kids": ["Robin", "Alena"]
}]
}

mitarbeiter_2 = [{
    "name" : "Alex",
    "age" : 30,
    "isMarried": True,
    "Kids": ["Max", "Lina"]
},
 {
    "name" : "Mary",
    "age" : 35,
    "isMarried": True,
    "Kids": ["Robin", "Alena"]
}]

print(mitarbeiter_2[0]["Kids"][1])