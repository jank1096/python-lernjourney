# String / str

s = ' Hello '
s1 = "Hallo"

multi_line = """This is a multi_line String
and we can write what we want!!
"""

print(s)
print(s1)
print(multi_line)

s = s.strip()
print(s.strip()) 
print(len(s))
print(s[2])
print(s[-1])
print(s[0:2])

print(s.lower())
print(s.upper())

print(s.replace('o','a'))

text = "anonym, anonym,anonym,Ammar"
l = text.split(",")
print(l)
print(l[1].strip())
l[1] = l[1].strip()
print(l)

name = "Ali"
age = 40

print("Hello, I am",name,"i am",age,"years old!")

print(f"Hello, I am {name} i am {age} years old!")

print(f"Hello,\n\tI am \"{name}\" i am {age} years old!")

print("Apple", "Orange","Banana", sep=", ")

print("Hello", end=" ")
print("World!")
