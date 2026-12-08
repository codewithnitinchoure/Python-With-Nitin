# Given this list:
# fruits = ["apple", "banana", "mango", "apple"]

# Perform these operations:
# 1. Add "orange" to the end of the list.
# 2. Insert "grapes" at index 1.
# 3. Remove "banana" from the list.
# 4. Count how many times "apple" appears.
# 5. Find the index of "mango".
# 6. Sort the list alphabetically.


fruits = ["apple", "banana", "mango", "apple"]

fruits.append("orange")
print(fruits)
fruits.insert(1,"grapes")
print(fruits)
fruits.remove("banana")
print(fruits)
a = fruits.count("apple")
print(a)
index = fruits.index("mango")
print(index)
fruits.sort()
print(fruits)
