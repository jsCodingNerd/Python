class Student:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def display_basic_info():
        print(f"Student Name : {self.name}")
        print(f"Student Age : {self.age}")

class Student_Detail(Student):
    def __init__(self, name, age, grade, school):
        super().__init__(name, age)
        self.grade = grade
        self.school = school

    def Display_full_info(self):
        self.display_basic_info()
        print(f"Grade : {self.grade}")
        print(f"School : {self.school}")

s1 = Student("Alice", 16, "10th Grade", "Greenwood High School")
s1.Display_full_info()