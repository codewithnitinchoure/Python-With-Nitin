# Reverse a String
# Given:
# text = "Python"
# Task: Using a for loop, reverse the string without using [::-1]


text = "Python"
reverse = ""
for i in text:
    reverse = i + reverse
print(reverse)

    
