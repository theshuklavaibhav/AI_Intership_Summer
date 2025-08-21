#Practical 21:
#Pickle multiple objects
#-----------------------
import pickle
fh  = open("C:\\AI ML Training\\11_7_2025\\data2.pkl","rb")

[s,c] = pickle.load(fh)
print("Student:", s)
print("\n" )
print( "City = " ,c)

arr = (11, 22, 33, 44, 55)



for num in arr:
    res = num * 2
    print(num, " x 2 = ", res)




arr1 = (11,22,33,44,55)

arr2 = (11,22,33,44,55)

arr3= [ ]
for i in range(len(arr1) ):
    arr3.append( arr1[i] * arr2[i] )

print("arr3 = ", arr3)