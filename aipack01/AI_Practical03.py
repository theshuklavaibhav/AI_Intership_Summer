#Fetching the training data from offline csv resource using numpy

import numpy

filename = open("C:\\AI ML Training\\indians-diabetes.data.csv")

data = numpy.loadtxt(filename, delimiter=",") #numpy will tell no. of rows as well as columns

filename.close()

print("Numpy loadtxt Size = ", data.shape )
print("Data : \n", data)
