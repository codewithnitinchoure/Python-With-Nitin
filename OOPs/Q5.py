# Task: Create a class named Car.

# Requirements:
# 1. Create a class Car.
# 2. Add two attributes: brand and color.
# 3. Create two objects: c1 and c2.
# 4. Print both cars' brand and color.

class car():

    def __init__(self,brand,color):
        self.brand = brand
        self.color = color

    
n = car("bmw M5","black")
print(f"The car colore is{n.color} And The car brand is{n.brand}")

p= car("fortuner","white")
print(p.brand,p.color)