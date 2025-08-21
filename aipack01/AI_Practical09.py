# Practical 9

# 3. Dictionary(Mutable, Unordered, Key-Value Pairs)
# Create a dictionary
person = {"name": "Alice",
          "age": 30,
          "city": "Paris"
          }

# Modify values
person["age"] = 31  # Update existing key
person["job"] = "Engineer"  # Add newkey-value paor

print("Dictionary")

print(person)

print(list(person.items()))  # ist of tuples

for key in person:
    print(key, "===", person[key])

    print("--------------")
for k, v in person.items():
    print(k, " === ", v)

di = {'A': [111, 122, 133],
      'B': [211, 212, 233],
      'C': [311, 322, 333],
      'D': [411, 422, 433]
      }
print("di= ", list(di.items()))

for ch, arr in di.items():
    print(ch, end="\t")
    for n in arr:
        print(n, end=" ")
    print("\n")
