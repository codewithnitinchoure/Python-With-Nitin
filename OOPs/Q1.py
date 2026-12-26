# create a class wita a class attribute a , create an object from it and set 'a'
# directly using object.a = o. Dose this change the class attribute ?

class dino():
    a = 4

o = dino()
print(o.a) # prints the class attribute because instance attribute is not present
o.a = 0 # instance atteribute is set
print(o.a) # print the instance attribute because instance attribute is present
print(dino.a) # prints the class attribute