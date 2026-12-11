# Count Even and Odd Numbers
# numbers = [12, 7, 18, 5, 9, 20, 33, 40]

# Using for loop and if-else, count:
# - Total Even numbers
# - Total Odd numbers

numbers = [12, 7, 18, 5, 9, 20, 33, 40]

for i in numbers:
    if  i % 2 == 0:
        print(i,"even number")

    else:
        print(i,"odd number")