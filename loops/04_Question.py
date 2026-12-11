# Write a Python program to print the multiplication table of a number entered by the user (1 to 10)

number = int(input(" Enter the number:"))

for i in range(1,11):
        total = number * i

        print(number," x",i,"=",total)
