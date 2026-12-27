# Create a class named Rectangle.
# Requirements:
# 1. Create a constructor with length and width.
# 2. Create a method calculate_area() that calculates the area.
# 3. Create a method calculate_perimeter() that calculates the perimeter.
# 4. Create an object with:
#    - Length = 10
#    - Width = 5
# 5. Display the area and perimeter.



class Rectangle():

    def __init__(self,Length,width):
        self.Length = Length
        self.width = width

    def calculate_area(self):
        self.area = self.Length * self.width

    def calculate_perimeter(self):
        self.parimeter = 2 * (self.Length+self.width)


a = Rectangle(10,5)
a.calculate_area()
a.calculate_perimeter()
print("Area",a.area)
print("Parimeter",a.parimeter)