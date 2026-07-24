


from functools import reduce

lst = [0,1]
i = 1
letzte_zwei = [0,1]
while i < 10:
    letzte_zwei = lst[-2:]
    fibo = reduce(lambda x, y : x + y, letzte_zwei)
    lst.append(fibo)
    i +=1

print(lst)