
# Datum: 14.04.2026
# Author: Sagar Jalili

# 1. Die Quersumme (englisch: digital sum) einer Zahl n ist die Summe der 
# Ziffern, aus denen sie besteht. Schreibe eine rekursive Funktion 
# digitalSum(n), die eine positive Ganzzahl n nimmt und ihre Quersumme 
# ausgibt. Zum Beispiel sollte digitalSum(2019) 12 ausgeben, weil 
# 2+0+1+9=12.


def digitalsum(n):
    
    if n ==1:
        return(n)
    else:
       return(n + digitalsum(n-1))# 0 + digitalsum(3)
                              # 
        
print(digitalsum(9))