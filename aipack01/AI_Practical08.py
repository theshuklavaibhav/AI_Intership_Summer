#Practical 8

#2. Tuple (Immutable,Ordered, Allows Duplicates)

#Create a tuple
colors =("red", "green", "blue" , "red" )

print("First color:", colors[0])

try:
    colors[1]= "yellow" #Immutable -> TypeError
except TypeError:
   print("Tuples are immutable! Can't modify.")
