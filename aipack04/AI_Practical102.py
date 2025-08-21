import pandas as pd

dates =pd.date_range('20190101',periods=6, freq="D")

print(dates)                      #It contains 6 dates as array

print("dates[0] = ", dates[0])