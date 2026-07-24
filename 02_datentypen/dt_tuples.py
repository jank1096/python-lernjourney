tup = ("Maria",20,"Köln")

#print(type(tup))

print(tup)

name,age,city = tup

print(name)
print(age)
print(city)

print(len(tup))

for item in tup:
    print(item)

for i in range(len(tup)):
    print(i,":",tup[i])

print(tup[1])
print(tup[-1])

print(tup[:1])

print(tup.index(20))
print(tup.index(20,1,2))

print("Köln" in tup)

#tup[1] = 25
tup_list = list(tup)
tup_list[1]=25
tup=tuple(tup_list)
print(tup_list)

print(tup)
print(tup.count(25))

tup1 = (1,2,3,6)
tup2 = tup1

tup1_list = list(tup1)
tup1_list.append(8)
tup1 = tuple(tup1_list)

print(id(tup1))
print(tup1)
print(id(tup2))
print(tup2)

tup3 = tup + tup1
print(tup3)

print(sum(tup1))

n_tup = ((1,2,3),(6,8,10))

print(n_tup[1][1])

print(min(tup1))
print(max(tup1))

b_tup_1=(1,0,False,True)
b_tup_2=(1,1,True,True)

print(any(b_tup_1))
print(any(b_tup_2))

print(all(b_tup_1))
print(all(b_tup_2))

