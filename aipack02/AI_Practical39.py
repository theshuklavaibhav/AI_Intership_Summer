import numpy as np

print( " --- Sum by rows and by columns: --- ")
x = np.array([ [1, 2], [3, 4] ] )

print( "x=\n", x )
#array( [ [1, 2],
#         [3, 4] ] )

print( "x.sum()=",x.sum() )

print("x.sum(axis=0) column wise sum = ", x.sum(axis=0))
# array([4, 6])

print( x[:, 0].sum() ,x[:, 1].sum() )
# 4, 6

print("x.sum(axis=1) row wise sum=",x.sum(axis=1))

print( x[0, :].sum() ,x[1, :].sum() )