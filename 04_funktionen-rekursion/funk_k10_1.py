
# 4! = 4 * 3 * 2 * 1
# 10! = 10 * 9 * 8 * 7 * 6 * 5 * 4 * 3 * 2 * 1

def fakultaet(x):
    faku = 1
    for i in range(x,0,-1):
        faku *= i
    print(faku)
    
fakultaet(4)

# Rekursive Funktionen

def fakultaet_rekursive(x):  # 5
    # Basisfall (Base case)
    if x == 1:
        return 1
    else:
        return x * fakultaet_rekursive(x-1)  # 5 * f_r(4)  => 5 * 24 = 120
                                                   #  4 * f_r(3) => 4 * 6 = 24
                                                   #  3 * f_r(2) => 3 * 2 = 6
                                                   #  2 * f_r(1)  => 2 * 1 = 2
                                                        # 1

print(fakultaet_rekursive(5))