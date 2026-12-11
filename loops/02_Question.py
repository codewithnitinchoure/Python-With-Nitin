# Question 4 – Find the Largest Number
# Given this list:
# numbers = [12, 45, 23, 67, 34, 89, 10]
# Task: Using a for loop and if condition, find the largest number in the list.
# Condition: Do not use max().


numbers = [12, 45, 23, 67, 34, 89, 10]
largest = numbers[0]

for i in numbers:
    if i > largest:
        largest = i

print(" Largest number:", largest)
