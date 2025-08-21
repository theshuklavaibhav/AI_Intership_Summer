#Practical-14: Indentation

num =int(input("Enter any number to print table: "))

count=1
while(count<=10):
    result = num*count
    print(num, " X ", count, " = ", result)
    count = count+1

    print("Program completed.")