#Practical 10

#4. Set (Mutable, Unordered, Unique Elements)

#Create a Set
unique_numbers = {1,2,3,2,4,3}  #Duplicates auto removed

#Modify set
unique_numbers.add(5) #Add Element
unique_numbers.discard(2) #Remove Element

print("Set:", unique_numbers)  #Output: {1,3,4,5}