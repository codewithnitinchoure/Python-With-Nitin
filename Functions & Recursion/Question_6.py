# Question 6: Create a function to check whether a number is even or odd.

# Requirements:
# 1. Create a function named check_number().
# 2. Pass one parameter.
# 3. Use if-else.
# 4. Use return to send back the result.



# def check_number(a):
#     if a % 2 == 0:
#         return(F"Number is even {a}")
#     else:
#         return(F"Number is odd {a}")


# a = int(input("Enter the number:"))
# result = check_number(a)
# print(result)


def find_largest(a,b):
    if a > b :
        return a
    else:
        return b

a = int(input("Enter the frist number:"))
b = int(input("enter the second number:"))

result = find_largest(a,b)
print(f"the largest is {result}")