#Fetching Offline training data via Pandas

import pandas
pandas.set_option('display.max_rows', None)
pandas.set_option('display.max_column', 5)
#pandas.set_option('display.width', 1000)

filename= "C:\\AI ML Training\\indians-diabetes.data.csv"
hnames = ['preg','plas','pres','skin','test','mass','pedi','age','class']

df = pandas.read_csv(filename, names= hnames)

print("Size of training data = ", df.shape)

print("\n\n" , df.dtypes)

print("\n\n", df.columns)

print("\n\n",df)