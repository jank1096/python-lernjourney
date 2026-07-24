# Rekursion 2

# 1.
def digitalSum(n):
    if n < 10:
        return n
    else:
        return (n % 10) + digitalSum(n // 10)

print(digitalSum(2019))  # Ausgabe: 12

# 2.
def hailstone(n):
    print(n)
    
    if n == 1:
        return
    
    if n % 2 == 0:
        hailstone(n // 2)
    else:
        hailstone(3 * n + 1)

hailstone(5)