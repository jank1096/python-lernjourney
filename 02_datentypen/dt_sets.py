s = {3,'hi',5.5,3,'hello',3}

#s[0] = 9 # sets are unchangeable so we can't change elements



empty_set = set()

print(type(empty_set))

for ele in s:
    print(ele)

if 'hi' in s:
    print("Found it!")
else:
    print("Not available")

print(len(s))

s.add('maria')
s.remove("hello")
s.discard("6")
deleted_element = s.pop()
#s.clear()
print(s)
print(deleted_element)

a = {1,2,3,4,5}
b = { 3,4,5,6,7,8}

c = a | b #a.union(b)

print(c)

c = a & b #a.intersection(b)
print(c)

c = a-b #a.difference(b)
print(c)

c = a^b #a.symmetric_difference(b)
print(c)

c_copy = c.copy()
c.pop()

print(c_copy)

p={6,7}

print(p.issubset(c_copy))
print(c_copy.issuperset(p))

status = {1,True,1}
b_status = {0,1,True,False,1}

print(all(status))
print(any(b_status))

print(min(c_copy))
print(max(c_copy))

f_set = frozenset(c_copy)

print(f_set)

