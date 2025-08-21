# Fetching the training data from live online resource

import numpy

import urllib.request

web_path = urllib.request.urlopen( "https://goo.gl/QnHW4g" )

dataset = numpy.genfromtxt(web_path, delimiter=",")

print("Shape of Data from Url : ", dataset.shape)
print("format of data dim = ", dataset.ndim) #ndim means no. of dimensions

print(dataset)
print("\n\n\n")
