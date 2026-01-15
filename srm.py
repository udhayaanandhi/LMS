class Student:
    def __init__(self, name, roll_no, department):
        self.name = name
        self.roll_no = roll_no
        self.department = department

    def display_details(self):
        print("Student Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Department:", self.department)


# Testing the updated module
s1 = Student("Arun", 101, "CSE")
s1.display_details()
