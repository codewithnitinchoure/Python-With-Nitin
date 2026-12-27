# Create a Python class named Student.

# Requirements:
# 1. Create a constructor (__init__) with two parameters: name and marks.
# 2. Create a method named calculate_grade().
# 3. Use if, elif, and else conditions to calculate the grade:
#    - Marks greater than or equal to 75 → A Grade
#    - Marks greater than or equal to 60 → B Grade
#    - Marks greater than or equal to 35 → C Grade
#    - Marks below 35 → Fail
# 4. Create another method named display_result() to display the student's name, marks, and grade.




class student():

    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

    def calculate_grade(self):

        if self.marks >= 75:
            self.grade = "A"
        elif self.marks >= 60:
            self.grade = "B"
        elif self.marks >= 35:
            self.grade = "C"
        else:
            self.grade = "You are fail Try next time"

    def display_result(self):
        print("Name:" ,self.name)
        print("Marks:",self.marks)
        print("Grade",self.grade)


s = student("nitin",85)
s.calculate_grade()
s.display_result()


n = student("pavan",34)
n.calculate_grade()
n.display_result()