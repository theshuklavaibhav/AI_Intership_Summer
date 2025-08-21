import pandas as pd
import numpy as np
print("numpy matrix = \n\n",np.random.randn(6,4))

df =pd.DataFrame(np.random.randn(6,4),
                 index = pd.date_range('20190101',periods =6,freq="D"),
                 columns = ['A','B','C','D']
                 )

print("\n\n", df.loc['2019-01-06'])

dates = pd.date_range('20190101', periods =6, freq="D")
print("\n\n", df.loc[ dates[0] ] )

print( df.loc[ : , ['A','D'] ] )

print( df.loc['20190102' : '20190104', ['A','D'] ] )

dates = pd.date_range('20190101', periods =6, freq="D")
print(df.loc[dates[0], 'A'])

print(df.at[dates[0], 'A'])
