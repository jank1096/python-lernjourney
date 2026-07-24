l = [2,3.5,'hi', False, [1,2,3]]

print(len(l))

l.append(6)
print(l)
print(l[3])

print(l[-1])
print(l[-6])
print(l[0])

# List slicing

print(l[2:4]) # liste[start_index: end_index: steps]

print(l[:4])

print(l[::2])

print(l[::-1])

print(l[3:]) 

for item in l:
    print(item)

for i in range(0, len(l)):
    print(i,":",l[i])

l.append("Maria")

l.insert(2,"anonym")

mylist = [2,4,6]

l.extend(mylist)

l[1] = 3.14
#l[8:] = [3,5,7]

l.remove('hi') # delete the first found element 
for _ in l:
    #print(l)
    if 6 in l:
        l.remove(6)

l.pop(2)
l.pop() # delete the last element

del l[2:4]
#del l[3:]

#l.clear() # remove all elements

#del l # delete the variable l

print(l.index('Maria'))
print(l)

new_list= l + mylist

#new_l_2 = new_list
new_l_2 = new_list.copy()

new_list.pop()

print(new_list)
print(new_l_2)

num_l = [3,5,1,6,2]
num_l.sort()

print(num_l)

num_l.reverse()
print(num_l)

print(max(num_l))
print(min(num_l))

print(sum(num_l))

print(sum(num_l)/len(num_l))

list_1 = [0,1,True,False]
list_2 = [1,1,True]

print(all(list_1))
print(all(list_2))

print(any(list_1))
print(any(list_2))

n_list = [[1,3,4,2],[5,6,7,8,9]]

print(n_list[1][1])

for i in n_list:
    print(i)
    #print(*i)
    for j in i:
        print(j)

in_list = [4,7,14,13,18,21]

out_list = [ele**2 for ele in in_list if ele%2==0]
print(out_list)


sqr_list = [s**2 for s in range(1,10) if s%2==0]
print(sqr_list) 

hun_list = [i*3 for i in range(100) if i%2==0]
print(hun_list)

h_list=[]
for i in range(100):
    if i%2 ==0:
        h_list.append(i*3)

print(h_list)