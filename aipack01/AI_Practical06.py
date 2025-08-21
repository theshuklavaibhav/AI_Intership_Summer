import pandas
pandas.set_option('display.max_rows', None)
pandas.set_option('display.max_column', 5)
import urllib.request

hnames = ['sepal- length','sepal-width','petal-length','petal-width','class']

web_path = urllib.request.urlopen("https://goo.gl/QnHW4g" )

dataframe = pandas.read_csv(web_path, names=hnames)

print("shape= ", dataframe.shape)
print(dataframe) #Data + column heading(=columns)+ row heading(=index)

print("\n\n\n")
print(dataframe.values)

print("\n\n\n")
print(dataframe.columns)

print("\n\n\n")
print(dataframe.dtypes)


#to export or save the data permanently in excel
dataframe.to_excel("C:\\AI ML Training\\Iris\\GNIOT_Sheet1.xlsx",
                   sheet_name='Sheet1',
                   index=True )

print("All data backup exported to excel file.\n\n")


#Data collectionfrom excel
import pandas
pandas.set_option('display.max_rows', None)
pandas.set_option('display.max_column', None)

dataframe2= pandas.read_excel("C:\\AI ML Training\\Iris\\GNIOT_Sheet1.xlsx",
                   sheet_name='Sheet1')

print('Data from Excel = \n')

print(dataframe2)
