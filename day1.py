# import numpy as np

#general creation of the arrays
# a1D=np.array([1,2,3,4])
# a2D=np.array([[1,2],[3,4]])
# a3D=np.array([[[1,2],[3,4]],[[5,6],[7,8]]])

# print(a1D[0:4:1])
# print(a1D[1:4:2])
# print(a1D[0:])
# print(a1D[3:-1:-1])


#np.zeroes,np.onesand np.arange

#nparange at least require two inputs start and stop
# example  arange prints like 10 0-9
# a=np.arange(10)
# print(a)

# b=np.arange(2,10)
# print(b)

# c=np.arange(2,3,0.1)
# print(c)

#np.zeroes(use to cerate the matrix or list with the zeroes)

# a=np.zeros(5)
# print(a)

# b=np.zeros((2,3))
# print(b)

# c=np.zeros((2,3,4))
# print(c)


#np.ones(identical to np.ones)



#np.asarray vs np.array
# lst=[1,2,3]
# a=np.array(lst)
# b=np.asarray(lst)

# //No difference here because given input is list

#but here we will see the difference
#np.asarray converts the input data into the numpy array without copying data if its already a numpy array
# x=np.array([1,23])
# c=np.array(x)
# d=np.asarray(c)
# print(d)

#means it is fast (np.asarray>np.array)

#shaping of the array
# a=np.array([[1,2,3],[4,5,6]])
# print(a.shape)

# b=np.array([1,2,3,4])
# print(b.shape) 


#reshaping of the array(conversion of array from one form to another)
#reshaping the array from 1d to 2d

# arr=np.array([1,2,3,4,5,6,7,8,9,10,11,12])
# newarr=arr.reshape(4,3)
# print(newarr)

#reshaping the array from 1d to 3d
# arr=np.array([1,2,3,4,5,6,7,8,9,10,11,12])
# newarr=arr.reshape(2,3,2)
# print(newarr)

#lets say we are given with n elements n=8 then we can only reshape the array in the factors of n elements

#for example
# arr=np.array([1,2,3,4,5,6,7,8])
# newarr=arr.reshape(3,3)
# print(newarr)

#will give an error

#unknown dimension

#example
# convert 1d array with 8 elemnts to 3d array with 2x2 elements

#in this we will pass the -1 value and the numpy will calculate this number for you

# arr=np.array([1,2,3,4,5,6,7,8])
# newarr=arr.reshape(2,2,-1)
# print(newarr)


#concatination of the array(1d)
# arr1=np.array([1,2,3])
# arr2=np.array([4,5,6])
# result=np.concatenate((arr1,arr2))
# print(result)

#concatination of 2d arrays along rows
# arr1=np.array([[1,2,3],[4,5,6]])
# arr2=np.array([[6,7,8]])
# result=np.concatenate((arr1,arr2),axis=0)
# print(result)


#mean / sd and  variance of the array
# array=np.arange(10)
# a=np.mean(array)
# b=np.std(array)
# c=np.var(array)
# print(a,b,c)




