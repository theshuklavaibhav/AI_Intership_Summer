import pandas as pd
import numpy as np
print("numpy matrix = \n\n",np.random.randn(6,4))

df =pd.DataFrame(np.random.randn(6,4),
                 index = pd.date_range('20190101',periods =6,freq="D"),
                 columns = ['A','B','C','D']
                 )

print('\n\n = \n', df)

print("\n\n r df.A = \n", df.A)

print("\n\n df.A >= 0 = \n", df.A >= 0)

print("\n\n df[ df.A >= 0 ] = \n", df[df.A >= 0])

print(df[(df.A>=0 )& (df.B>=0) ])

print("Task-1 \n")
print("\n\n", df[(df.B < 0) & (df.D < 0)])

print("Task-2 \n")
print("\n", df[df.B > df.B.mean()])

print("Task-3 \n")
print("\n", df['B'][df.B > df.B.mean()])

#print( df['Name'][df.Marks > df.Marks.mean() ] )

print("\n", df["B"][df.B>0])

print("\n", df[df.B >0] )

print("\n\n")
print(df>0)

print("\n\n")
print(df[df>0])