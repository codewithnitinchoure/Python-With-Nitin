# Create a list of 5 numbers. Then perform these operations:
# Take a input list from user and then.
# 1. Print the complete list.
# 2. Print the first element.
# 3. Print the last element.
# 4. Print the length of the list.


l1 = []
A = int(input(" enter the frist element:"))
l1.append(A)
B = int(input(" enter the second element:"))
l1.append(B)
C = int(input(" enter the third element:"))
l1.append(C)
D = int(input(" enter the fourth element:"))
l1.append(D)
E = int(input(" enter the fifth element:"))
l1.append(E)
print("full list",l1)
print("print frinst element",l1[0])
print("print last element",l1[-1])
print("print length of list ",len(l1))