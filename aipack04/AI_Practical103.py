import pandas as pd
import numpy as np
print("numpy matrix = \n\n",np.random.randn(6,4))

df =pd.DataFrame(np.random.randn(6,4),
                 index = pd.date_range('20190101',periods =6,freq="D"),
                 columns = ['A','B','C','D']
                 )

print("\n\n pandas dataframe = \n" ,df)

df['E'] = df['A'].apply(lambda y : 1 if(y>= 0) else 0 )
print(df)

df['F'] = df['B'].apply(lambda y : 'PASS' if (y>=0) else 'FAIL')
print(df)

print("\n\n")
print(df.groupby('E').size())

print("\n\n")
print(df.groupby('F').size())

print("df.describe() = \n", df.describe())

print("df.describe() = \n", df.describe(include= "all"))
print("df.describe(include='object') = \n", df.describe(include= "object"))

print(df.dtypes)

print("\n\n df.tail() =\n", df.tail())
print("\n\ndf.tail(3) = \n", df.tail(3))

print("\n\n df.T = \n", df.T)