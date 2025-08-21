import pandas as pd
import numpy as np
print("numpy matrix = \n\n",np.random.randn(6,4))

df =pd.DataFrame(np.random.randn(6,4),
                 index = pd.date_range('20190101',periods =6,freq="D"),
                 columns = ['A','B','C','D']
                 )

print('\n\n = \n', df)

print("\n\n After rows deletion \n ")
print( df.drop(df.index[2:4], axis =0 ) )

print("\n\n After rows deletion \n ")
print( df.drop(df.index[0:3], axis =0 ) )

print("\n\n After columns deletion \n ")
print( df.drop(df.columns[1:3], axis =1 ) )

print("\n\n After deletion \n")
print(df)
