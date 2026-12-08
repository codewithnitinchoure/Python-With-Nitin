# Create a list of 5 students' marks. Use a for loop and if-else to check each student's result.

# Condition:
# - Marks 35 or above → "Pass"
# - Marks below 35 → "Fail"


marks = [80, 25, 60, 30, 90]

for mark in marks:
    if mark < 0 or mark > 100:
        print("Invalid marks")
    elif mark >= 35:
        print("you are pass")
    
    else:
        print("you are fail")
    
