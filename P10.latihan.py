import numpy as np

arr = np.array([1,2,3,4,5])
print (arr)
print(type(arr))


list = [1,2,3,4,5]
print(list)
print(type(list))

#bisa mengalikan element dalamnya 
print (arr*2)

#bisa langsung cepat dan mudah dalam mengoperasikan numerik yang lebih kompleks
arr2 = np.array([1,2,3,4,5])
print(np.mean(arr2))
print(np.sum(arr2))
print(np.max(arr2))

#mengakses setiap idexnya
print(arr[1])
print(arr[2:5])
print(arr[0] + arr[4])

#dua dimensi
arr3 = np.array([[1,2,3], [4,5,6]])
print(arr3) 

#Tiga dimensi
arr4 = np.array([[[1,2],[3,4]],[[5,6],[7,8]],[[9,10],[11,12]]])
print(arr4)
print(arr2.ndim)
print(arr3.ndim)
print(arr4.ndim)

print(arr.dtype)

arr5 = np.array([1,2,3,], dtype="U")
print(arr5)
print(arr5.dtype) 