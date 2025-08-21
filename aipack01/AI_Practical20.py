#Practical 20:

#UnPickle the data from file (=rb)     rb= read binary
#---------------------------------
fh  = open("C:\\AI ML Training\\11_7_2025\\data.pkl","rb")

import pickle
areas = pickle.load(fh)
fh.close()
print( type(areas), areas )