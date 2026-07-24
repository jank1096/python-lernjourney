import numpy as np

arr = np.array([2,3,4,6,8,6,4])

print(arr)

print(type(arr))


print([1,2,3]*2)

print(np.array([1,2,3])*2)

twoD_arr = np.array([[2,4,6],[6,8,10]])

print(twoD_arr.shape)

print(twoD_arr.ndim)

print(twoD_arr.dtype)

result = []
for i in [1,2,3]:
    result.append(i*2)




data = np.array([10,20,30,40,50,60])

print(np.mean(data)) # Durchschnitt
print(np.sum(data)) # Summe
print(np.min(data)) # Minimum
print(np.max(data)) # Maximum
print(np.std(data)) # Standardabweichung


filtered = data[data >= 30]

print(filtered)

arr_zeros = np.zeros((2,4))
print(arr_zeros)

arr_ones = np.ones((2,))
print(arr_ones)

a = np.array([1,2,3])
result = a*2

print(result)
result = a+10

print(result)

# 1D Array
data = np.array([10,20,30,40,50,60])

print(data[0])

print(data[-1])
print(data[1:4])
print(data[::2])
print(data[::-1])

# 2D Array array[row,column]

matrix = np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
])

print(matrix[1,1])

print(matrix[2,:])

print(matrix[:,1])

print(matrix[0:2,1:3])

b_arr = np.array([1,12,3,22,5,6,9])

mask = b_arr >= 9
print(mask)

print(b_arr[mask])
#my_slice = b_arr[0:4]
my_slice = b_arr[0:4].copy()
print(my_slice)

my_slice[0] = 99
print(my_slice)
print(b_arr)

# Broadcasting
a = np.array([1,2,3,4])
b = np.array([10])

print(a+b)



temp = np.array([22.6,25.3,27.0,30,33,31,38,40])

kritisch = temp[temp > 30]

print("Kritische Werte :",kritisch)
print("Durchschnitt:", np.mean(temp))


print(np.zeros((3,)))
print(np.ones((2,2)))
print(np.arange(0.1,10.5,0.5))
print(np.linspace(0,1,5))


