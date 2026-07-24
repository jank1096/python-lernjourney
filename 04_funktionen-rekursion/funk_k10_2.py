def quadrat(x):
    return x**2

#quadrat = lambda x : x**2

zahlen = [1,2,3,4,5,6]

n_liste = list(map(lambda x : x**2, zahlen))

print(n_liste)

def gerade_zahlen(x):
    if x%2 == 0:
        return x

gerade = list(filter(lambda x: x%2==0, zahlen))

print(gerade)

from functools import reduce


zahlen_summe = reduce(lambda x,y : x+y, zahlen)

print(zahlen_summe)


# def make_sum(x,y):
#     def summe(x,y):
#         return x+y
#     return summe

def do_something(callback, value):
    return callback(value)

print(do_something(quadrat,5))

def make_multiplier(factor):
    def multiply(number):
        return number * factor
    return multiply

triple = make_multiplier(3)

print(triple(10))


def f1(x):
    def f2(y):
        return x+y
    return f2

addNums = f1(5)

print(addNums(8))


def debug(func):
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with {args}")
        return func(*args, **kwargs)
    return wrapper

@debug
def add(a,b):
    return a+b

print(add(5,7))


def 