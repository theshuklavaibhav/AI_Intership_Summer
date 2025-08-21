#Practical 19: Handling data in Pickle fie

#Pickle the data in vfile(=wb)    wb= write binary
#------------------------------
cities =["Lucknow","Noida","Delhi", "Kanpur"]
fh = open("C:\\AI ML Training\\11_7_2025\\data.pkl","wb")

import pickle

pickle.dump(cities, fh)

fh.close()

print("All cities data saved successfully in pickle." )