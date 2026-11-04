# Question 2: Grade Calculator
# Write a Python program that accepts a student's marks and displays their grade using if-elif-else.

# Conditions:
# - 90–100 → Grade A
# - 75–89 → Grade B
# - 60–74 → Grade C
# - 40–59 → Grade D
# - Below 40 → Fail
# - Above 100 or below 0 → Invalid marks

marks = int(input("Enter your marks: "))

if marks < 0 or marks > 100:
    print("Invalid marks")

elif 90 <= marks <= 100:
    print("Your Grade is A")

elif 75 <= marks < 90:
    print("Your Grade is B")

elif 60 <= marks < 75:
    print("Your Grade is C")

elif 40 <= marks < 60:
    print("Your Grade is D")