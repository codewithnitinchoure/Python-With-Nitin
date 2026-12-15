# write a program using function to find greatest of three numbers.

def greatest(a,b,c):
    if (a > b and a>c):
        return a
    elif(b > c and b > a):
        return b
    elif(c > b and c > a):
        return c




a = int(input(" enter the frist number:"))
b = int(input(" enter the second number:"))
c = int(input(" enter the thard number:"))

print(greatest(a,b,c))