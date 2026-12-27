# 1. Create a class variable college = "JSPM University".
# 2. Create a constructor with name and roll_no.
# 3. Store name and roll_no using self.
# 4. Create two student objects.
# 5. Print each student's name, roll number, and college.

class student():
    college = "Jspm University"

    def __init__(self,name,roll_no):
        self.name = name
        self.roll_no = roll_no


n = student("nitin",35)
print(f"The student name is {n.name} and roll no is {n.roll_no} college name {n.college}")

p = student("komal",5)
print(f"The student name is {p.name} and roll no is {p.roll_no} college name {p.college}")