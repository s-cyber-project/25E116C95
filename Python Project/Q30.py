import numpy as np
# n=np.array([1,2,3,4,5,])
# print(n)
# print(type(n))
# n1=np.array((6,7,8,9,10))
# print(n1)
# n2=np.array(range(1,18))
# print(n2.shape)
# n3=np.array([[1,2,3],
#             [4,5,6],
#             [7,8,9]])
# print(n3)

# n2=np.array(range(1,100001))
# t1=time.time()
# print(sum(n2))
# t2=time.time()
# print("total time taken",t2-t1)

# a=np.linspace(1,10,100)
# print(a)
# b=np.linspace(0,np.pi,100)
# print(b)
# arr=np.arange(1,11)
# print(arr)
# arr1=arr.copy()
# arr[0]=11
# print(arr,arr1)
# https://deadshot.io/?party=vkrz3g
# def generate(i):
#     return i+1
# arr=np.fromfunction(generate,(10,))
# print(arr)
#Write a program to create a numpy array using from function thge numbers are filled eith index square +1
# def generate(i):
#     return (i**2)+1
# arr1=np.fromfunction(generate,(10,))
# print(arr1)
# def generate(i,j):
#     return((i+1)*(j+1))
# arr1=np.fromfunction(generate,(5,5))
# print(arr1)
# maximum=np.max(arr1)
# print(maximum)
# variance=np.var(arr1)
# print(variance)
# arr1=np.random.randint(1,20,10)
# print(arr1)
# print(arr1+5)
# print(arr1-10)
# print(arr1*2)
# print(arr1/3)
# print(arr1**2)
# sd=np.std(arr1)
# print(sd)
# arr1=np.random.randint(1,10,(3,3))
# print(arr1)
# print(arr1[0:2,0:2])
# print(arr1[:,2:])
# arr1=np.array([1,2,3,4,5,6,7,8,9,10])
# mask=arr1>5
# print(mask)
# print(arr1[mask])
# mask1=arr1%2==0
# mask2=arr1%2!=0
# arr1[mask1]=0
# arr1[mask2]=1
# print(arr1)
# arr1=np.array([1,2,3,4,5,6])
# print(arr1)
# m=np.random.randint(1,50,(4,4))
# print(m)
# arr=m.flatten()
# print(arr)
# s=np.sum(arr,axis=1)
# print(s)
# mean=(np.sum(arr,axis=1))/4
# print(mean)



#question -01
arr=np.random.randint(10,100,(20))
print(arr)
print("Array ",arr)
print("Array shape",arr.shape)
print("Array size",arr.size)
print("Array type",arr.dtype)
reshaped_array=arr.reshape(4,5)
print(reshaped_array)
print("Sum",np.sum(arr))
print("Mean",np.mean(arr))
print("Median",np.median(arr))
print("Standard deviation",round(np.std(arr),2))
print("Ascending",np.sort(arr))
print("Descending",np.sort(arr)[::-1])
arr_copy=arr.copy()
arr_copy+=10
print("Modified",arr_copy)
print("original",arr)



#question-02


# a. Generate an array from 10 to 50 with a step size of 5

arr_a = np.arange(10, 51, 5)
print("a. Array using arange(10, 51, 5):")
print(arr_a, "\n")

# b. Generate 10 equally spaced values between 0 and 100
arr_b = np.linspace(0, 100, 10)
print("b. 10 equally spaced values using linspace(0, 100, 10):")
print(arr_b, "\n")

# c. Create a 4 x 4 identity matrix
arr_c = np.eye(4)
print("c. 4x4 Identity Matrix:")
print(arr_c, "\n")

# d. Create 3x4 arrays filled with zeros, ones, and a constant value of 7
zeros_arr = np.zeros((3, 4))
ones_arr = np.ones((3, 4))
sevens_arr = np.full((3, 4), 7)

print("d. 3x4 Arrays:")
print("Zeros:\n", zeros_arr)
print("Ones:\n", ones_arr)
print("Constant (7):\n", sevens_arr, "\n")

# e. Generate a 3 x 3 array where each element is row_index + col_index
arr_e = np.fromfunction(lambda i, j: i + j, (3, 3), dtype=int)
print("e. 3x3 Array using fromfunction() (row + col):")
print(arr_e)



 #question -4

# Create a 5x5 array
arr = np.arange(1, 26).reshape(5, 5)

print("Original Matrix:")
print(arr)

# a. Extract second row and fourth column
print("\nSecond Row:", arr[1, :])
print("Fourth Column:", arr[:, 3])

# b. Extract submatrix (rows 2-4, columns 2-4)
print("\nSubmatrix:")
print(arr[1:4, 1:4])

# c. Extract all even numbers
print("\nEven Numbers:")
print(arr[arr % 2 == 0])

# d. Sort elements in descending order
arr = np.sort(arr, axis=None)[::-1].reshape(5, 5)
print("\nDescending Order:")
print(arr)

# e. Add 100 to first and last rows
arr[[0, -1]] += 100
print("\nAfter Adding 100:")
print(arr)

# f. Display all zero elements
print("\nZero Elements:")
print(arr[arr == 0])



#question ---05


print("question number ---05->")
np.random.seed(10)
arr = np.random.randint(1, 101, 30)

print("Original Array:")
print(arr)


print("\na. Numbers greater than 50:")
print(arr[arr > 50])


print("\nb. Numbers divisible by 3:")
print(arr[arr % 3 == 0])


print("\nc. Numbers between 25 and 75:")
print(arr[(arr > 25) & (arr < 75)])


arr[arr < 20] = 0
print("\nd. Modified Array:")
print(arr)

print("\ne. Numbers divisible by 5 or greater than 80:")
print(arr[(arr % 5 == 0) | (arr > 80)])


print("\nf. Counts:")
print("Greater than 50:", np.sum(arr > 50))
print("Divisible by 3:", np.sum(arr % 3 == 0))
print("Between 25 and 75:", np.sum((arr > 25) & (arr < 75)))
print("Equal to zero:", np.sum(arr == 0))
print("Divisible by 5 or greater than 80:",
      np.sum((arr % 5 == 0) | (arr > 80)))